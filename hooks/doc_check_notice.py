#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PostToolUse hook — 문서를 고친 직후 그 파일만 검사한다.

[체계 §5.5.4]<!--r179541641369--> 는 검사를 «작업 직후 → 커밋 전 → CI» 순서로 조이라고 정한다.
이것이 첫 칸이다 — 방금 고친 파일 하나만, 그 자리에서.

  왜 «그 자리»인가 — 결함을 나중에 발견하면 왜 그렇게 썼는지 맥락이 사라진다.
  frontmatter 를 빠뜨린 것은 쓴 직후에는 3초면 고치지만,
  하루 뒤에는 그 문서를 다시 열어 읽어야 한다.

🔴 무엇을 되먹이고 무엇을 삼키는가 — 이 선택이 이 hook 의 전부다.
  되먹인다: E*(렌더가 깨진다) · F*(frontmatter) · L*(배치·수명주기·상위 링크)
            → 방금 «생긴» 결함이고 그 자리에서 고치는 비용이 작다.
  삼킨다:   W*(밀도·폭·모호 폭 문자) · R1(지칭어 표지)
            → 밀도와 문체는 그 순간에 고칠 것이 아니다. [체계 §6.4]<!--r612884306329--> 의
              «미뤄도 되는 경우» 에 맡기고, 모아 보는 것은 doc-verify 가 한다.
  🔴 전부 되먹이면 문서를 고칠 때마다 경고가 쏟아져 곧 무시된다([체계 §5.6.3]<!--r384691331686-->).

파일을 되돌리지 않는다 — PostToolUse 는 도구가 «이미 실행된 뒤»에 돈다.
exit 2 는 차단이 아니라 **고쳐 달라는 되먹임**이다.

🔴 두 번째 일이 있다 — 문서가 «새로» 생기면 배치·양식을 환기한다(SR-40 · [SDD_RM §3.7]<!--r624051512088-->).
  위의 검사와 성질이 다르다 — 저쪽은 «결함» 을 말하고 이쪽은 «볼 것» 을 말한다.
  그래서 결함이 «없어도» 뜬다.
  🔴 적합 여부를 판정하지 «않는다» — 「내용 ↔ 폴더」는 본문을 읽어야 갈리고(SR-28),
     그 절차는 skill 이 갖는다(SR-36). 여기는 «부르게» 할 뿐이다.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import harness  # noqa: E402  harness 어댑터 — 도구 이름·경로 꼴은 [SDD_RM §18.5.2]<!--r109758860175--> 가 갖는다

SEP = chr(10)                  # 줄 잇기 — 소스에 «진짜 개행» 을 넣지 않는다

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
sys.path.insert(0, str(HERE))          # session_close_notice 를 재사용한다(SR-40)

# 알림 문장은 표시 언어 사전에서 이름으로 꺼낸다([DD-RM-89]<!--r100471352443-->) — 그 루트의 차례는 main 이 bind 한다.
# 🔴 사전을 못 읽어도 hook 은 멈추지 않는다 — 이름 자체를 낸다.
try:
    import display_language as DL  # noqa: E402
except Exception:                                             # 사전이 없는 자리에서도 편집을 붙잡지 않는다
    DL = None


def _m(name: str, /, **values: object) -> str:
    """알림 문장 — 못 꺼내면 이름 자체."""
    try:
        return DL.t(name, **values) if DL is not None else name
    except Exception:
        return name


try:
    from check_docs import (LANG_EXTS, Thresholds, bind_languages, load, run_one,  # noqa: E402
                            source_file_keys, source_file_refs, split_held, split_pending, src_dirs,
                            testing_dirs)
except Exception as e:                                        # 검사기를 못 찾으면 관여하지 않는다
    print(_m("H2.engine_load_failed", error=e), file=sys.stderr)
    sys.exit(0)


def bind_root_languages(root: Path) -> None:
    """검사를 부르기 «전» 에 그 루트의 표시 언어와 문서 언어를 묶는다([DD-RM-91]<!--r358318052856-->).

    🔴 표시 언어만 묶으면 구조 낱말 정규식이 import 때의 한국어로 남는다 — 영어 문서 루트의
       편집마다 `W14` · `L2` · `D12` 거짓 지적이 났다(2026-12-10 Mac 회차 R1). 검사기 진입과 같은 함수를 부른다.
    """
    try:
        bind_languages(root)
    except Exception:
        pass

WATCHED_TOOLS = {"Write", "Edit", "MultiEdit", "NotebookEdit"}
DOCS_DIR = "documents"

# 🔴 이 hook 이 보는 «트리» — `check_all` 이 검사하는 축과 같아야 한다 (2026-08-14).
#    `skills/` 를 넣기 전에는 그 트리를 고치는 동안 되먹임이 «한 번도» 없었고,
#    그래서 경고가 2026-08-08 81건 → 08-13 92건으로 늘었다(예정 14(d)).
#    다른 저장소에는 `skills/` 가 없어 동작이 그대로다(2026-08-14 실측 5곳).
WATCHED_TREES = (DOCS_DIR, "skills")

# 되먹일 코드 — 위 docstring 의 판단을 여기 한 곳에 둔다
#
# 🔴 `W9` 는 2026-08-14 에 «신설 문서만» 에서 «전부» 로 올렸다 (예정 14(d)).
#    W 계열을 삼키는 근거는 *"밀도·문체는 그 순간에 고칠 것이 아니다"* 인데
#    `W9`(색 원이 줄 머리에)는 밀도가 아니라 **원 하나를 지우면 끝나는 것**이다.
#    올릴 수 있게 된 조건은 «누적이 0» 이다 — 같은 날 두 축을 다 비웠다
#    (`documents/` 31 · `skills/` 54). 누적이 남아 있으면 편집마다 그것이 먼저
#    쏟아져 곧 무시된다([체계 §5.6.3]<!--r384691331686-->). **다시 쌓이면 이 값을 내리는 것이 아니라 비운다.**
#
# 🔴 `D70` 도 경고이지만 되먹인다 (2026-12-03 · [DD-RM-100]<!--r209476241043-->) — `W9` 를 올린 조건과 같다.
#    분류 번호는 새 project 에서만 켜므로 쌓인 어김이 없다(누적이 0). 번호를 쓴 그 순간이 고치는 값이 가장 작다 —
#    커밋 전까지 기다리면 그사이 다른 문서가 그 번호를 인용한다. 꺼진 project 에서는 `D70` 이 돌지 않아 낼 것이 없다.
FEEDBACK_PREFIX = ("E", "F", "L", "W9", "D70")

# 🔴 신설일 때만 더 내는 것 (2026-08-06 · [SDD_RM §3.7]<!--r624051512088-->).
#    평소에는 W* 를 통째로 삼키지만, 방금 만든 문서는 셋이 다르다 —
#    (1) 방금 쓴 줄이라 그 자리에서 3초면 고친다
#    (2) 그 문서 «전체가 손대는 중» 이라 「손댈 때 함께」의 미룰 「나중」이 없다
#    (3) 저장소에 W9 27건·W2 29건이 이미 있어 새것이 기준선에 묻힌다
#    W5~W7(밀도·폭)은 넣지 않는다 — 글을 다 쓴 뒤에야 판정이 뜻을 갖는다.
#    R1(지칭어)도 뺐다 — 건수가 많아 한 번에 고치려다 문서 쓰기가 멈춘다.
#    🔴 `W9` 는 2026-08-14 에 위 `FEEDBACK_PREFIX` 로 올라가 여기서는 «중복» 이다.
#       그래도 남겨 둔다 — 이 묶음이 «신설일 때 더 본다» 는 판단의 기록이고,
#       `W9` 를 되돌릴 때 이 줄까지 함께 지우면 신설 문서까지 조용해진다.
# 🔴 2026-08-26 — 머리글·구역 계열 넷을 «신설 문서에만» 더했다 (체계 v8.143).
#    `run_one` 이 이미 계산해 놓고 이 필터에서 버리고 있었다 — 값을 치르고 안 쓴 셈이다.
#    🔴 `FEEDBACK_PREFIX` 는 «건드리지 않는다» — 위 주석의 판단(W 를 삼키는 근거)이 그대로 선다.
#    고르는 축은 «접두» 가 아니라 «고치는 데 드는 시간» 이다. 넷 다 표에 한 줄을
#    넣거나 빼면 끝나는 것이라 `W5`(밀도)와 같은 부류가 아니다.
#    [doc-sdd §0]<!--r164541692029--> 이 *"태어날 때 틀린 자리는 소급하지 않는다"* 로 신설을 가장 위험한 순간이라 못 박는다.
NEW_DOC_EXTRA = ("W2", "W9", "D10", "D12", "D24", "W14")

# 🔴 평문 절 참조(`R2`·`D22`)는 «새로 쓴 줄» 에 걸린 것만 되먹인다 (2026-09-13 · [SDD_RM §19.7]<!--r247489389278--> · DD-RM-50).
#    `D` 계열을 삼킨 근거는 *«누적이 편집마다 쏟아져 곧 무시된다»* 였다 — 새로 쓴 줄만 보면
#    누적이 정의상 0 이라 그 근거가 서지 않는다(`W9` 를 올린 조건과 같은 자리).
#    «새로 쓴 줄» 은 «커밋된 판에 같은 글자의 줄이 없는 줄» 이다 — 편집 도구가 넘기는 글자는
#    harness 마다 모양이 달라 쓰지 않는다(SR-112). git 이 답하지 못하면 되먹이지 않는다.
#    오탐률은 먼저 쟀다 — 저장소 셋 표본 114건에서 약 14%, 그 절반 가까이가 표지를 빠뜨린 진짜 결함이다.
REF_CODES = ("R2", "D22")

# 🔴 소스를 고쳤을 때도 같은 판정으로 되먹인다 (2026-09-14 · [DD-RM-53]<!--r840607828503-->).
#    `.md` 가 아니면 멈추던 자리라 쓰는 순간 되먹임이 없었고, 숨은번호 없는 참조가 새로 쓴 소스에 되풀이됐다.
#    돌리는 것은 둘뿐이다 — 문서용 검사를 소스에 돌리면 뜻이 없다.
#    오탐률은 먼저 쟀다 — `D52` 표본 36건에서 5건(갈래 크기로 가중하면 약 11%).
SOURCE_REF_CODES = ("R3", "D52")

GIT_TIMEOUT = 5          # git 이 느려도 편집을 붙잡지 않는다


def find_root(target: Path) -> Path | None:
    """`documents/` 를 품은 가장 가까운 상위 디렉터리 = 그 프로젝트 루트.

    🔴 대상은 `documents/` «안» 만이 아니다 (2026-08-14) — `WATCHED_TREES` 에 든
       트리면 받는다. 종전에는 이 함수가 `documents/` 밖을 전부 None 으로 돌려보내
       **`skills/` 를 고치는 동안 되먹임이 한 번도 없었다.**
       2026-08-13 에 `check_all` 이 `skills/` 축을 6단계로 넣었으므로
       «검사하는 축» 과 «편집 순간에 말해 주는 축» 을 여기서 맞춘다.

    루트 밖·감시 트리 밖은 여전히 None 이다 — 저장소 루트의 `README.md` 나
    `install/*.md` 는 이 체계의 대상이 아니다.
    """
    for d in target.parents:
        if (d / DOCS_DIR).is_dir():
            head = target.relative_to(d).parts[0]
            return d if head in WATCHED_TREES else None
    return None


def find_source_root(target: Path) -> Path | None:
    """소스 파일이면 그 프로젝트 루트 — 검사 설정의 소스 폴더 안 · 아는 언어만([DD-RM-53]<!--r840607828503-->).

    🔴 «읽는 곳이 하나» 다 — 폴더는 `src_dirs()`, 언어는 `SOURCE_LANGS` 가 갖는다.
       여기서 목록을 따로 두면 저장소 검사와 쓰는 순간 되먹임이 다른 파일을 본다.
       🔴 시험 폴더(`testing_dirs()`)도 받는다 (2026-09-15 · Q-262 · [SDD_RM §20.4.1]<!--r408728618760-->) —
       주석 · 문서 문자열은 시험 자산이 아니다. 무엇을 도는지는 `source_notice` 가 가른다.
    """
    if target.suffix not in LANG_EXTS:
        return None
    for d in target.parents:
        if (d / DOCS_DIR).is_dir():
            top = target.relative_to(d).parts[0]
            return d if top in src_dirs(d) or top in testing_dirs(d) else None
    return None


def source_notice(payload: dict, target: Path) -> int:
    """소스를 고쳤으면 «새로 쓴 줄» 에 걸린 `R3`·`D52` 만 되먹인다([DD-RM-53]<!--r840607828503-->).

    🔴 기계는 소스를 고치지 않는다 — 알리고 붙일 숨은번호를 보여 줄 뿐이다([SR-118]<!--r253011835071-->).
    """
    root = find_source_root(target) if target.is_file() else None
    if root is not None:
        bind_root_languages(root)
    if root is None:
        return 0
    try:
        lines = target.read_text(encoding="utf-8", errors="replace").split(SEP)
        old = committed_lines(root, target, is_tracked(root, target))
        if old is None:
            return harness.silent(payload=payload)  # git 이 모르면 되먹이지 않는다
        # 🔴 새로 쓴 줄만 읽는다 — 판독은 줄 안에서 닫혀 결과가 같고, 큰 소스(7천 줄)도 붙잡지 않는다
        # 🔴 `§` 가 없어도 숨은번호가 든 줄은 읽는다 (2026-09-15 · Q-262) — 설계 이름만 가리킨 줄의
        #    안 풀리는 숨은번호([SDD_RM §20.3.1]<!--r244029596230-->)가 `§` 로만 고르던 탓에 편집 순간에 조용했다.
        fresh = {i for i, line in enumerate(lines, 1)
                 if ("§" in line or "<!--r" in line) and line.strip() not in old}
        if not fresh:
            return harness.silent(payload=payload)
        # 🔴 시험 파일은 `R3` 만 · 주석 · 문서 문자열만 (SR-118 — 시험 주석에는 숨은번호를 요구하지 않는다)
        top = target.relative_to(root).parts[0]
        is_test = top in testing_dirs(root) and top not in src_dirs(root)
        found = source_file_refs(root, target, only=fresh, notes_only=is_test)
        if not is_test:
            found += source_file_keys(root, target, only=fresh)
        hits = new_line_refs(found, lines, old, SOURCE_REF_CODES)
    except Exception as e:                         # 🔴 어떤 이유로도 편집을 붙잡지 않는다
        print(_m("H2.source_refs_failed", error=e), file=sys.stderr)
        return 0
    if not hits:
        return harness.silent(payload=payload)
    rel = target.relative_to(root).as_posix()
    out = [_m("H2.source_refs_head", rel=rel, count=len(hits))]
    for f in hits:
        out.append(f"  [{f.code}] {rel}:{f.line} — {f.message}")
        if f.note:
            out.append(f"           {f.note}")
    out.append(_m("H2.source_refs_tail"))
    h = harness.which(payload)
    text = SEP.join(out)
    if h == harness.ANTIGRAVITY:
        return harness.defer(text, payload=payload)
    return harness.feedback(text, block=True, harness=h, payload=payload)


# ── SR-40 — 문서 신설 환기 ([SDD_RM §3.7]<!--r624051512088-->) ────────────────────────────────────────

def is_tracked(root: Path, target: Path) -> bool | None:
    """git 이 이 파일을 추적하나. 🔴 «판정할 수 없음» 은 False 가 아니라 None 이다.

    `tool_name` 으로는 갈리지 않는다 — PostToolUse 는 도구 실행 «뒤» 에 돌아
    그 시점엔 파일이 이미 있고, Write 는 덮어쓰기에도 쓰인다.
    """
    try:
        r = subprocess.run(["git", "ls-files", "--error-unmatch", "--", str(target)],
                           cwd=str(root), capture_output=True, timeout=GIT_TIMEOUT)
    except Exception:
        return None                                # git 이 없거나 멈췄다 — 관여하지 않는다
    if r.returncode == 0:
        return True
    if r.returncode == 1:
        return False                               # 추적되지 않는다 = 신규
    return None                                    # 128(저장소가 아니다) 등


def committed_lines(root: Path, target: Path, tracked: bool | None) -> set[str] | None:
    """커밋된 판의 줄 글자(앞뒤 공백을 걷은 것). 새 파일이면 빈 집합, 판정할 수 없으면 None.

    🔴 `HEAD:./경로` 로 묻는다 — `root` 가 subtree 안이어도 그 자리 기준으로 풀린다.
    """
    if tracked is None:
        return None
    if tracked is False:
        return set()                               # 추적되지 않는다 — 줄 전부가 새로 쓴 줄이다
    try:
        rel = os.path.relpath(str(target), str(root)).replace(os.sep, "/")
        r = subprocess.run(["git", "show", f"HEAD:./{rel}"], cwd=str(root),
                           capture_output=True, timeout=GIT_TIMEOUT)
    except Exception:
        return None
    if r.returncode != 0:
        return set()                               # 추적되지만 HEAD 에 없다 — 방금 add 만 한 파일이다
    text = r.stdout.decode("utf-8", "replace").replace("\r\n", "\n")
    return {line.strip() for line in text.split("\n") if line.strip()}


def new_line_refs(findings: list, lines: list[str], old: set[str] | None,
                  codes: tuple = REF_CODES) -> list:
    """`codes` 가운데 «새로 쓴 줄» 에 걸린 것만. 판정할 수 없으면 아무것도 내지 않는다."""
    if old is None:
        return []
    out = []
    for f in findings:
        if f.code not in codes or not f.line or f.line > len(lines):
            continue
        if lines[f.line - 1].strip() in old:
            continue                               # 커밋된 판에 같은 글자가 있다 — 옮기기만 한 줄이다
        out.append(f)
    return out


def already_touched(payload: dict, target: Path) -> bool:
    """이 세션에서 «이미» 이 파일을 건드렸나 — 두 번째부터는 침묵한다.

    🔴 없으면 커밋 전 문서를 고칠 때마다 환기가 되풀이된다.
       git 은 «추적되지 않는다» 만 알 뿐 «방금 만들었다» 를 모르기 때문이다.
    transcript 를 못 읽으면 False 를 준다 — 한 번 더 말하는 쪽이 안전하다.
    🔴 **«지금 이 호출» 은 번호(`tool_use_id`)로 빼고 센다** (2026-10-27).
       종전에는 «방금 이 편집이 전사에 1건으로 들어 있다» 고 보고 두 건부터 세었다.
       편집 셋을 한 번에(병렬로) 보낸 턴에서는 hook 이 돌 때 그 호출이 «아직» 전사에 없어,
       두 번째 Write 에도 신설 환기가 다시 떴다(공개본을 처음 받은 세션의 실측).
       번호가 없는 harness 는 종전 규칙으로 센다.
    """
    tp = harness.transcript_path(payload)
    if not tp:
        return False
    try:
        from session_close_notice import edited_calls     # 같은 폴더 · 세는 방식을 공유한다
    except Exception:
        return False
    base = Path(payload.get("cwd") or os.getcwd())
    key = os.path.normcase(str(target))
    cur = harness.tool_use_id(payload)
    seen = 0
    for tid, p in edited_calls(Path(tp)):
        q = Path(p)
        if not q.is_absolute():
            q = base / q
        if os.path.normcase(os.path.normpath(str(q))) != key:
            continue
        if cur and tid == cur:
            continue                               # 지금 이 호출 — 전사에 벌써 있든 없든 세지 않는다
        seen += 1
    return seen >= 1 if cur else seen > 1


def is_new_dir(target: Path) -> bool:
    """그 폴더의 `.md` 가 이 파일뿐이면 «폴더의 첫 문서» 로 본다([SDD_RM §3.7]<!--r624051512088-->).

    디렉터리 전용 도구가 없어 폴더 신설을 직접 잡을 수 없다. 빈 폴더는 [체계 §2.1]<!--r675127520621--> 이 금지하므로
    폴더 신설은 늘 여기 든다 — 🔴 그러나 같은 사건은 아니다. 하위 폴더만 있고 `.md` 가 없던 자리
    (`Works/` 등)에 바로 놓인 문서도 든다. 그 자리도 자리 판정이 값져 넓은 채로 둔다(2026-11-12 · `Q-401`).
    """
    try:
        return sum(1 for _ in target.parent.glob("*.md")) <= 1
    except Exception:
        return False


CLOSING_NAME = "walkthrough.md"
CLOSED_STATUS = re.compile(r"^status:\s*closed\s*$", re.M)
SKELETON_STATUS = re.compile(r"^status:\s*skeleton\s*$", re.M)


def is_closing(target: Path) -> bool:
    """«마감 흔적» 인가 — `walkthrough` 작성 또는 `status: closed` (예정 38).

    🔴 **완료 등재는 트리거에서 뺐다.** 이유가 둘이다 —
       (1) `검사 D5` 가 «등재된 뒤» 를 이미 대조한다.
       (2) 등재는 마감의 **마지막** 조각이라, 그때 상기시켜도 앞 단계는 이미 지나갔다.
       **상기는 «앞에서» 해야 값이 있다.** 실측(2026-08-13): 넣으면 발화가 두 배가 된다.

    🔴 `tool_input` 을 파싱하지 «않는다» — Write·Edit·MultiEdit 마다 필드가 다르다.
       `PostToolUse` 시점에는 파일이 이미 디스크에 있으므로 그것을 읽는 편이 견고하다.
    🔴 **형식 골격 `walkthrough`(`status: skeleton`)는 마감이 아니다** (2026-10-27 · [SDD_RM §3.7.1]<!--r928192092251-->).
       `doc-work` 가 착수 때 골격으로 만들게 하므로, 이름만 보면 모든 착수가 마감으로 읽혔다.
    """
    try:
        head = target.read_text(encoding="utf-8", errors="replace")[:400]
    except OSError:
        return target.name == CLOSING_NAME
    parts = head.split("---", 2)
    fm = parts[1] if len(parts) >= 3 else ""
    if target.name == CLOSING_NAME:
        return not SKELETON_STATUS.search(fm)
    return bool(CLOSED_STATUS.search(fm))


# 🔴 «이미 냈나» 는 표지로 찾는다 — 사람이 읽는 머리 문장은 사전에서 온다(설계 «남의 문자열 셋에 묶여 있다»).
CLOSING_HEAD = harness.MARK_CLOSING + " {rel} —"
CLOSING_HEAD_OLD = "[마감] {rel} —"                 # 표지를 달기 전의 대본(2026-11-20 전) — 그 세션이 다시 울지 않게


def closing_said(payload: dict, rel: str) -> bool:
    """이 세션에서 이 파일에 «[마감]» 을 이미 냈나 — 마감 환기의 억제 (2026-10-27 · [SDD_RM §3.7.1]<!--r928192092251-->).

    🔴 신설 환기의 `already_touched()`(편집했나)를 나눠 쓰지 «않는다».
       착수 때 형식 골격을 쓴 편집이 마감 편집을 눌러, 같은 세션의 «골격 → 마감» 차례에서
       환기가 끝내 안 떴다(공개본을 처음 받은 세션의 재검증 실측). 마감의 사건은 «말했나» 로 센다.
    전사를 못 읽으면 False 를 준다 — 한 번 더 말하는 쪽이 안전하다.
    """
    tp = harness.transcript_path(payload)
    if not tp:
        return False
    try:
        from session_close_notice import _said_before     # H7 의 재발화 방지와 같은 수법 — 우리가 쓴 줄은 안 센다
    except Exception:
        return False
    return (_said_before(Path(tp), CLOSING_HEAD.format(rel=rel))
            or _said_before(Path(tp), CLOSING_HEAD_OLD.format(rel=rel)))


def closing_notice(rel: str) -> list[str]:
    """마감 흔적을 보고 [doc-work §2]<!--r333211666110--> 를 상기시킨다 (예정 38 · SR-36).

    🔴 **규칙 전문을 베끼지 않는다** — 넷은 «항목 이름» 이고 근거는 링크가 갖는다.
    🔴 **지적이 아니라 환기다** — 밟았으면 그대로 두면 된다(SR-28).
    """
    return [CLOSING_HEAD.format(rel=rel) + " " + _m("H2.closing"),
            _m("H2.closing_four"),
            _m("H2.closing_drop_done"),
            _m("H2.closing_status_now"),
            _m("H2.closing_no_reuse"),
            _m("H2.closing_check_elsewhere"),
            _m("H2.closing_exempt")]


EDITION_RULES = ("spec-changed-edition-judgment", "code-changed-edition")
#   절차를 «가진» skill 을 이름으로 부른다 (2026-09-10 · [SDD_skills §5.3]<!--r130866439225-->).
#   절 번호만 주면 밟을 것을 그 자리에서 조립하게 되고, 그러면 조회가 여러 번 붙는다
#   (실측: v8.197 을 올리며 조회 다섯 번 · 생성기 차례를 어겨 한 바퀴 재실행).
#   H3 이 doc-trace 에 쓴 것과 같은 선이다 — 알림 90회 발화에 호출 1회였고
#   진단은 「이름이 없어 떠오를 수가 없었다」였다([SDD_RM §3.8]<!--r499634772542-->).
#   SR-28 을 넘지 않는다 — 주는 것은 «절차» 이지 «어느 판정» 이 아니다.
EDITION_SKILL = "doc-edition"


def edition_notice(root: Path) -> list[str]:
    """마감 흔적을 보고 «판을 올릴지 정했나» 를 묻는다 (SR-110 · [SDD_RM §3.7.1]<!--r928192092251-->).

    🔴 `check_all` 을 부르지 «않는다». 계약 두 규칙만 in-process 로 본다 —
       `H9` 가 `check_docs` 에 쓴 것과 같은 수법이다([SDD_RM §3.10]<!--r376157824924-->).
    🔴 출력이 «한 줄» 인 이유: `exit 2` 의 짝은 stderr 라 전부 모델 맥락으로 간다.
       계약 출력 전문은 규칙 하나에 29줄이다(2026-09-10 실측). 근거는 `check_all` 1단계가 갖는다.
    🔴 침묵 조건 둘은 «엔진» 이 판정한다 — 이행표를 함께 고쳤거나(then) 안 올린다고
       적었거나(answered_by). 여기서 다시 판정하면 두 벌이 되어 갈라진다.
    """
    try:                                           # 검사기를 못 찾으면 관여하지 않는다
        import check_change_contract as CC         # noqa: PLC0415 — 경로 주입 뒤에야 보인다
    except Exception:
        return []
    paths = [q for q in (CC.COMMON_CONTRACT, root / CC.DEFAULT_CONTRACT) if q.is_file()]
    if not paths:
        return []
    try:
        contract = CC.load_rules(paths)
        files = CC.changed_files(root, None)
        hit = [r for r in CC.evaluate(root, contract, files, None)
               if r.get("id") in EDITION_RULES and not all(i["done"] for i in r["items"])]
    except Exception:
        return []                                  # 판정할 수 없으면 조용히 물러난다
    if not hit:
        return []
    ids = " · ".join(r["id"] for r in hit)
    return [_m("H2.edition_head", ids=ids),
            _m("H2.edition_skill", skill=EDITION_SKILL),
            _m("H2.edition_criteria"),
            _m("H2.edition_if_bump"),
            _m("H2.edition_not_bump"),
            _m("H2.edition_basis")]


def new_doc_notice(rel: str, target: Path) -> list[str]:
    """환기 문구. 🔴 적합 «여부» 를 말하지 않는다 — 볼 곳과 부를 것만 말한다.

    🔴 폴더 신설일 때는 «당위형» 으로 말하고 면제구를 «조건부» 로 바꾼다 (2026-08-08 · SR-41).
       종전 문구는 「함께 본다」(서술) + 「제자리면 그대로 두면 된다」(무조건 면제)였다.
       실측 이행률이 그 자리에서 38.5% 였고, 건너뛴 쪽이 근거로 삼은 것이 «면제구» 였다 —
       규칙을 어긴 것이 아니라 규칙이 열어 둔 경로를 탄 것이다.

       🔴 판정은 여전히 사람이 한다(SR-28). 바뀐 것은 «판정 전에 무엇을 하는가» 뿐이다 —
          「보라」에서 「skill 로 목록을 밟으라」로 좁혔다. 적합 여부는 여전히 말하지 않는다.

       🔴 폴더 신설이 «아닌» 신설 문서는 종전 그대로다. 넓히면 새 문서마다 skill 호출을
          요구하게 되어 곧 무시된다([체계 §5.6.3]<!--r384691331686-->). 폴더 신설은 드물어 비용이 작다.
    """
    # 🔴 `doc-verify` 지목을 뺐다 (2026-08-08 · Project_Task 예정 20).
    #    실측 45세션에서 이 줄은 «40회 지목되고 0회 호출» 됐다.
    #    이행 실패가 아니라 «중복» 이다 — 양식은 이 hook 자신이 F*·E*·W* 로 검사해
    #    같은 출력에 되먹이고, 삼킨 경고는 아래 «모아 보려면 doc-verify» 가 이미 가리킨다.
    #    🔴 40회 발화하고 아무도 안 쓰는 줄은 소음이며, 그 옆의 doc-place 까지 함께 묻는다.
    #    「양식을 확인하라」는 남긴다 — 그것은 SR-40 의 정의이고, 검사 결과가 그 자리를 맡는다.
    # 🔴 머리는 표지다 — `H7` 이 대본에서 다시 찾는다(설계 «남의 문자열 셋에 묶여 있다»). 문장은 사전에서.
    out = [f"{harness.MARK_NEW_DOC} {rel} — " + _m("H2.new_doc"),
           _m("H2.new_doc_where"),
           _m("H2.new_doc_form")]
    first_in_dir = is_new_dir(target)
    if first_in_dir:
        out.append(f"  🔴 {harness.MARK_NEW_DIR} " + _m("H2.new_dir"))
        out.append(_m("H2.new_dir_detail"))
        out.append(_m("H2.new_dir_exempt"))
    else:
        out.append(_m("H2.new_doc_exempt"))
    return out


def main() -> int:
    raw = "" if sys.stdin.isatty() else sys.stdin.read()
    try:
        payload = json.loads(raw) if raw.strip() else {}
    except Exception:
        return 0

    # 🔴 도구 이름과 «경로가 어디 있나» 가 harness 마다 다르다([SDD_RM §18.5.2]<!--r109758860175-->).
    #    Claude 이름을 그대로 두면 Codex 에서 조용히 침묵한다 — 그런 도구가 없다.
    paths = harness.tool_paths(payload)
    if not paths:
        return harness.silent(payload=payload)
    fp = paths[0]                                  # 🔴 여럿이면 첫 것만 — 아래가 «한 파일» 검사다
    try:                                           # 표시 언어 — 그 project 루트의 차례([DD-RM-88]<!--r640568254027-->)
        if DL is not None:
            DL.bind(Path(harness.project_root(payload) or os.getcwd()))
    except Exception:
        pass

    target = Path(fp)
    if not target.is_absolute():
        target = Path(harness.project_root(payload) or os.getcwd()) / target
    target = target.resolve()

    # 🔴 문서 체계 밖의 파일이면 아무것도 하지 않는다([DD-RM-68]<!--r529845604762--> · [SR-194]) — 소스 갈래도 같다
    if harness.doc_system_root(target) is None:
        return harness.silent(payload=payload)

    if target.suffix != ".md":
        return source_notice(payload, target)      # 소스 갈래 — 아니면 그 안에서 조용히 나간다
    if not target.is_file():
        return 0
    root = find_root(target)
    if root is None:
        return 0                                   # `documents/` 밖이면 이 체계의 대상이 아니다
    bind_root_languages(root)                      # 문서 언어 — 검사 «전» 에(Mac 회차 R1)

    # SR-40 — 추적되지 «않고» 이 세션에서 처음 건드린 파일만. 나머지는 침묵한다
    #    🔴 검사보다 «먼저» 구한다 — 신설이면 검사 집합 자체가 달라진다([SDD_RM §2.3]<!--r132571989905-->)
    touched = already_touched(payload, target)     # 신설 환기의 억제 — 마감 환기는 따로 센다(아래)
    tracked = is_tracked(root, target)
    is_new = tracked is False and not touched

    try:
        findings = run_one(root, target, Thresholds.load(root, {}), is_new=is_new)
        # 🔴 안 밟은 판의 규칙을 편집마다 조르지 않는다([SDD_RM §5.9]<!--r731524318750-->). 표지는 `check_all` · `check_docs` 가 낸다.
        findings = split_held(root, findings)[0]
        # 🔴 알림 · 판정 보류는 되먹이지 않는다 — 세는 지적이 아니다(`E3` 의 밖 갈래 · [SDD_tag_tool §11.5]<!--r877519856652-->).
        #    `FEEDBACK_PREFIX` 가 «E» 를 담아 거르지 않으면 «다른 저장소의 문서» 알림이 «손볼 것» 으로 나간다.
        findings = split_pending(findings)[0]
    except Exception as e:
        print(_m("H2.check_failed", error=e), file=sys.stderr)
        findings = []                              # 🔴 환기는 검사와 «따로» 선다(SR-40)

    wanted = FEEDBACK_PREFIX + (NEW_DOC_EXTRA if is_new else ())
    hits = [f for f in findings if f.code.startswith(wanted)]
    if any(f.code in REF_CODES for f in findings):
        try:
            hits += new_line_refs(findings, load(target, root).lines,
                                  committed_lines(root, target, tracked))
        except Exception as e:                     # 🔴 이 갈래가 실패해도 나머지 되먹임은 선다
            print(_m("H2.new_lines_failed", error=e), file=sys.stderr)
    rel = target.relative_to(root).as_posix()
    closing = is_closing(target) and not closing_said(payload, rel)    # 예정 38 — 파일당 1회
    if not hits and not is_new and not closing:
        return harness.silent(payload=payload)

    # 🔴 바로 찍지 «않고» 모은다 — 되먹임 «꼴» 이 harness 마다 다르다([SDD_RM §18.3]<!--r684526218737-->).
    lines: list[str] = []
    say = lines.append
    if is_new:
        for line in new_doc_notice(rel, target):
            say(line)
    if closing:
        for line in closing_notice(rel):
            say(line)
        for line in edition_notice(root):          # SR-110 — 판을 올릴지 정했나
            say(line)
    if hits:
        say(_m("H2.fix_head", rel=rel, count=len(hits)))
        for f in hits:
            loc = f":{f.line}" if f.line else ""
            say(f"  [{f.code}] {rel}{loc} — {f.message}")
            if f.note:
                say(f"           {f.note}")
        say(_m("H2.not_here_new" if is_new else "H2.not_here"))

    h = harness.which(payload)
    text = SEP.join(lines)
    if h == harness.ANTIGRAVITY:
        # 🔴 그 harness 는 이 자리에서 «말하면 도구가 깨진다» — 미뤘다가 같은 invocation 끝에 낸다
        return harness.defer(text, payload=payload)
    return harness.feedback(text, block=True, harness=h, payload=payload)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:                          # 🔴 어떤 이유로도 작업을 멈추지 않는다
        print(_m("H2.hook_failed", error=e), file=sys.stderr)
        sys.exit(0)
