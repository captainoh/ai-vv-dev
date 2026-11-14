#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SessionStart hook — 세션을 시작할 때 `session_handoff/` 를 보여 준다.

[체계 §2.4]<!--r531007037728--> (1) 은 *"세션을 시작하면 session_handoff/ 를 읽고 · 판정하고 · 닫는다"* 로 정한다.
🔴 그런데 2026-07-31 세션에서 그 절차가 발동하지 않았다 —
   규칙은 작업공간 CLAUDE.md WP-3.6 에 적혀 있었는데도 지켜지지 않았다.

  왜 hook 인가 — 같은 세션의 실측이 답을 준다.
  CLAUDE.md 는 세션 시작에 '한 번' 주입되고 그 규칙은 누락됐다.
  출력 스타일 지시는 harness 가 '매 턴' 되돌려주고 한 번도 새지 않았다.
  차이는 규칙의 중요도가 아니라 재주입 여부였다.
  hook 은 그보다 강하다 — 사람도 모델도 빠뜨릴 수 없는 자리에서 harness 가 실행한다.

설계 원칙
  🔴 판정하지 않는다. 목록을 보여 줄 뿐이다.
     그래서 오탐이 '원리적으로' 불가능하다 — 이것이 이 hook 을 가장 먼저 거는 근거다.
  🔴 막지 않는다. 무슨 일이 있어도 exit 0 이다.
     hook 이 세션 시작을 막으면 그 순간 이 장치는 우회 대상이 된다.

입출력
  stdin   Claude Code 가 주는 JSON (cwd · session_id · source …)
  stdout  SessionStart 에서는 '컨텍스트에 주입'된다 — 그래서 여기에 쓴다
  exit    항상 0
"""

from __future__ import annotations

import json
import os
import re
import stat
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import harness  # noqa: E402  harness 어댑터 — 되먹임 사상은 [SDD_RM §18.3]<!--r684526218737--> 이 갖는다

NL = chr(10)                   # 줄 잇기 — 소스에 «진짜 개행» 을 넣지 않는다
_lines: list[str] = []
say = _lines.append            # 🔴 바로 찍지 «않고» 모은다 — 꼴이 harness 마다 다르다

DOCS_DIR = "documents"
HANDOFF_DIR = "session_handoff"      # <project>/documents/session_handoff/
ACTIVE_FILE = "session_handoff.md"   # 활성 파일 — 이름이 고정이다 ([체계 §2.4]<!--r531007037728--> v8.169)
MAX_SHOW = 10          # 이보다 많으면 접는다. 목록이 길면 그것대로 안 읽힌다

# 이만큼 지난 활성 파일은 «오래됐다» 고 덧붙인다 ([체계 §2.4]<!--r531007037728--> v8.47).
#   🔴 여전히 판정하지 않는다 — 「N일 됐다」 만 적고 «닫으라고 하지 않는다».
#      [체계 §2.4]<!--r531007037728--> (1) 은 «자기 프로젝트» 것만 판정하게 하므로, 다른 프로젝트 것은
#      이 hook 도 사람도 닫을 «권한이 없다». 알리는 것이 할 수 있는 전부다.
#   실측(2026-08-14): 닫힌 9건은 평균 1.8일 살았는데 활성 3건 중 둘이 31일·15일이었다.
#      31일짜리는 그 프로젝트를 안 열어서 «판정 대상이 된 적이 없다».
#   🔴 14 는 첫 값이라 근거가 얇다. 관측한 뒤 조정한다([체계 §5.6.2]<!--r502275761147-->).
STALE_DAYS = 14                        # 기본값 — `.doccheck.json` 의 `handoff_stale_days` 가 덮는다


def stale_days(proj) -> int:
    """이 저장소의 문턱 — 없거나 못 읽으면 기본값 (Q-227 · 2026-09-09).

    🔴 «지연 import» 다 — `check_docs` 를 읽는 데 56ms 가 든다(실측).
       이 hook 은 재개 문서가 «없으면» 두 번 일찍 돌아가므로, 그 뒤에 부르면
       대부분의 세션에서 비용이 0 이다. `session_close_notice` 가 같은 꼴이다.
    🔴 «어느 루트인가» 는 `find_project()` 가 이미 답했다 — 재개 문서를 가진
       저장소가 곧 `.doccheck.json` 이 사는 자리다(체계 v8.169).
    🔴 어떤 이유로도 세션 시작을 막지 않는다 — 실패하면 기본값으로 간다.
    """
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
        from check_docs import Thresholds            # noqa: PLC0415 — 경로 주입 뒤에야 보인다
        return int(Thresholds.load(proj, {}).handoff_stale_days)
    except Exception:
        return STALE_DAYS
DATE_RE = re.compile(r"(\d{4})-(\d{2})-(\d{2})")


def age_days(fm: dict[str, str], name: str, today: date) -> int | None:
    """활성 파일이 며칠 됐나. `updated:` 를 먼저 보고 없으면 파일명 앞머리를 쓴다.

    둘 다 못 읽으면 None 이다 — 🔴 «모르면 아무 말도 하지 않는다».
    """
    for src in (fm.get("updated", ""), name):
        m = DATE_RE.search(src)
        if not m:
            continue
        try:
            return (today - date(*map(int, m.groups()))).days
        except ValueError:
            continue
    return None


REPARSE = getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400)


def link_state(p: Path) -> str:
    """그 자리가 «무엇인가» — 넷으로 가른다 ([SDD_RM §15.2.2]<!--r948360216037--> · DD-RM-33).

    🔴 `exists()`·`is_dir()`·`is_symlink()` 로는 «못» 가른다 — 끊어진 junction 에서
       셋 다 거짓이고, **junction 은 symlink 가 아니다**. reparse 비트만 「링크였다」를 남긴다.
    🔴 POSIX 는 그 비트가 없어 `S_ISLNK` 로 떨어진다 — 링크를 «재는» 쪽은 그것으로 족하다.
       «만드는» 쪽은 `install.ps1` 이 POSIX 에서 `SymbolicLink` 로 만든다(2026-09-18 · [SDD_RM §15.3.1]<!--r403815880246-->).
    """
    try:
        st = os.lstat(p)
    except OSError:
        return "없다"
    attrs = getattr(st, "st_file_attributes", None)
    linked = bool(attrs & REPARSE) if attrs is not None else stat.S_ISLNK(st.st_mode)
    if not linked:
        return "실물"
    return "산 링크" if p.exists() else "끊긴 링크"


def dead_links(start: Path) -> list[Path]:
    """작업공간의 «끊긴 링크» — 조용히 「없음」으로 읽히는 것을 짚는다 ([SDD_RM §15.2]<!--r705461800697-->).

    🔴 훑는 자리는 «두 층» 이다 — 세션이 작업공간 루트에 있을 수도, 그 아래
       project 에 있을 수도 있다. 깊이 들어가지 않는다 — 링크는 project 층에 선다.
    🔴 이름 목록을 선언하지 않는다([체계 §5.3.1]<!--r813540782699-->) — 끊긴 링크는 무엇이든 짚는다.
    """
    seen: dict[Path, None] = {}
    for base in (start, start.parent):
        try:
            children = sorted(base.iterdir())
        except OSError:
            continue
        for c in children:
            if link_state(c) == "끊긴 링크":
                seen[c] = None
    return list(seen)


def find_project(start: Path) -> Path | None:
    """`documents/session_handoff/` 를 가진 가장 가까운 상위 디렉터리를 찾는다.

    🔴 경로를 하드코딩하지 않는다 — 장치마다 작업공간 위치가 다르다(요구 SR-10).
    🔴 v8.169 전에는 «작업공간» 을 찾았다. 재개 문서가 저장소 안으로 오면서
       찾는 대상이 «그 프로젝트» 로 바뀌었다 — 남의 것은 애초에 보이지 않는다.
    """
    for d in [start, *start.parents]:
        if (d / DOCS_DIR / HANDOFF_DIR).is_dir():
            return d
    return None


def read_frontmatter(path: Path) -> dict[str, str]:
    fm: dict[str, str] = {}
    try:
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    except Exception:
        return fm
    if not lines or lines[0].strip() != "---":
        return fm
    for line in lines[1:]:
        if line.strip() == "---":
            break
        if ":" in line:
            k, _, v = line.partition(":")
            fm[k.strip()] = v.strip()
    return fm


def ledger_lines(start: Path) -> list[str]:
    """번호 장부가 있으면 한 덩어리로 알린다 — 없으면 빈 목록([SDD_RM §25]<!--r220421373998--> 25.5).

    🔴 한 번 실리는 지침은 빠진다 — 이 hook 이 선 까닭과 같다. 새 AI 세션 무리가 사람 없이 알아차리게 한다.
    🔴 판정하지 않는다 · 막지 않는다 — 막는 것은 들이기 검사다.
    """
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
        import number_ledger as L  # noqa: PLC0415
        orig = L.original_root(start)
        if orig is None or not (orig / L.LEDGER).is_dir():
            return []
        own = L.read_json(L.pend(orig) / L.OWNER).get("owner", "없다")
        pend_n = len(L.entries(orig, committed=False))
        b = L.current_branch(start)
        par = (L.pend(orig) / L.BRANCHES / f"{L.safe_branch(b)}.json").is_file()
        mine = [f.stem for f, d in L.entries(orig, committed=False) if d.get("branch") == b]
        out = [f"[ledger] 이 저장소에 번호 장부가 있다 — 주인 조정자 {own} · 커밋 전 발급 {pend_n}건",
               f"  이 가지({b})는 " + ("병렬 가지다 — 사슬 안 번호(Q · SR · OC · DD · Phase)를 손으로 고르지 않는다"
                                      if par else "병렬 가지가 아니다")]
        if mine:
            out.append(f"  이 가지 몫 번호: {', '.join(mine)}")
        # 🔴 함께 열 수 상한 · 물결 · 들이기 순서도 여기서 알린다 — 새 AI 세션 무리가 사람 없이 알아차린다(DD-RM-79 25.5 · W21)
        n_open = len(L.open_branches(orig))
        lim = L.read_limit(orig)
        out.append(f"  열린 가지 {n_open} · " + (
            f"이 장치의 함께 열 수 상한 {lim['value']}(정함 {lim.get('at')} · «{lim.get('by')}») — "
            f"저장 자리 {L.config_path(orig)} · 바꾸려면 사람의 결정을 받아 limit --set"
            if lim else f"함께 열 수 상한을 정하지 않았다 — {L.limit_hint(orig)}"))
        if par:
            d = L.read_json(L.pend(orig) / L.BRANCHES / f"{L.safe_branch(b)}.json")
            sched = L.read_json(L.pend(orig) / L.SCHEDULE)
            order = sched.get("merge_order", [])
            if d.get("wave"):
                pos = order.index(d["plan"]) + 1 if d.get("plan") in order else "?"
                out.append(f"  마지막 스케줄: 이 가지는 물결 {d['wave']} · 들이기 순서 {pos}/{len(order)} — "
                           f"차례는 조정자의 «들이기 단계 시작» 으로만 넘어온다")
            else:
                out.append(f"  이 가지는 스케줄 밖에서 열렸다 — 사유: {d.get('allow_unscheduled') or '없음'}")
            out.append("  작업 중: 계획서 «변경 대상» 밖 파일을 고치게 되면 먼저 멈추고 조정자에게 알린다 · "
                       "앞 묶음이 들어가면 제 가지에 main 을 합쳐 회귀를 돈다")
            out.append("  들이기 때: 커밋 직전에 한 번 number_ledger.py land → «Ledger: …» 커밋 → check_all 20단계 · "
                       "부딪힘은 등급(L0 ~ L4)대로 풀고 진척 «부딪힘 풀이» 에 남긴다")
        return out
    except Exception:                               # 🔴 알림이 세션 시작을 막지 않는다
        return []


def _emit(payload: dict) -> int:
    """모은 것을 그 harness 의 꼴로 낸다 — 알림형이라 막지 않는다."""
    return harness.feedback(NL.join(_lines), block=False, payload=payload)


def main() -> int:
    raw = ""
    if not sys.stdin.isatty():
        try:
            raw = sys.stdin.read()
        except Exception:
            raw = ""
    try:
        payload = json.loads(raw) if raw.strip() else {}
    except Exception:
        payload = {}

    # 🔴 그 harness 는 hook 을 «hooks.json 이 있는 폴더» 에서 돌린다 — `cwd` 를 곧바로 못 쓴다
    start = Path(harness.project_root(payload)
                 or os.environ.get("CLAUDE_PROJECT_DIR") or ".").resolve()

    # 🔴 문서 체계 밖이면 아무것도 하지 않는다([DD-RM-68]<!--r529845604762--> · [SR-194]) — 끊긴 링크 환기보다도 먼저다
    if harness.doc_system_root(start) is None:
        return harness.silent(payload=payload)

    # 🔴 Antigravity 에는 `SessionStart` 가 «없다» — `PreInvocation` 의 «첫 호출» 로 근사한다.
    #    안 거르면 모델을 부를 때마다 발화해 소음이 된다([SDD_RM §18.7]<!--r182485228233-->).
    if harness.which(payload) == harness.ANTIGRAVITY and payload.get("invocationNum"):
        return harness.silent(payload=payload)

    # 🔴 재개 문서보다 «먼저» 본다 — 링크가 죽으면 그 뒤 판정이 전부 조용해진다.
    #    재개 문서가 없는 프로젝트에서도 돌아야 하므로 아래 이른 반환보다 위에 둔다.
    for d in dead_links(start):
        say(f"[link] 끊긴 링크가 있다 — {d}")
        say("  가리키던 곳이 사라졌다. 「이 저장소에 해당 없음」과 «다르다»(SR-101).")
        say("  규격 저장소로 가는 링크라면 검사기·사전이 이 작업공간에서 «없는 것» 이 된다.")
        say("  새 자리로 다시 걸거나, 안 쓰는 것이면 링크만 지운다 —")
        say("    🔴 지울 때 -Recurse 를 쓰지 않는다. 가리키던 원본까지 지운다.")

    for line in ledger_lines(start):
        say(line)

    proj = find_project(start)
    if proj is None:
        return _emit(payload)                                   # 이 프로젝트에는 재개 문서가 없다

    active = proj / DOCS_DIR / HANDOFF_DIR / ACTIVE_FILE
    if not active.is_file():
        return _emit(payload)                                   # 남은 것이 없으면 아무 말도 하지 않는다

    fm = read_frontmatter(active)
    limit = stale_days(proj)                       # 여기서야 부른다 — 위 두 갈래는 이미 돌아갔다
    say("[session_handoff] 열려 있는 재개 문서가 있다 — 체계 §2.4 (1) 을 밟을 것")
    say("  세션 시작 절차: 읽는다 → Project_Task 로 완료를 판정한다 → 전부 완료면 done/ 으로 옮긴다")
    say("    · 그 §3 이 «색인 표» 면 Project_Task/ 아카이브를 연다 — 최근 것이 가장 높은 구간 위쪽에 있다")
    bits = [f"{k}: {fm[k]}" for k in ("status", "updated") if k in fm]
    n = age_days(fm, active.name, date.today())
    if n is not None and n >= limit:
        bits.append(f"{n}일 됐다")
    tail = f"   ({' · '.join(bits)})" if bits else ""
    say(f"  - {DOCS_DIR}/{HANDOFF_DIR}/{ACTIVE_FILE}{tail}")
    say("  🔴 이 저장소의 것이다 — 판정도 마감도 이 세션의 몫이다(체계 §2.4).")
    if n is not None and n >= limit:
        say(f"  {limit}일이 넘었다 — 작업을 시작하기 «전» 에 판정할 것.")
        say("    닫으라는 뜻이 아니다. 판정은 Project_Task 가 근거를 준다.")
    return _emit(payload)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:                          # 🔴 어떤 이유로도 세션 시작을 막지 않는다
        print(f"[session_handoff] 훅이 실패했으나 넘어간다: {e}", file=sys.stderr)
        sys.exit(0)
