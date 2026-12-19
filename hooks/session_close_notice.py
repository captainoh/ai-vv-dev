#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Stop / SessionEnd hook — 이번 세션에 무엇을 고쳤는지 보고 다음 할 일을 짚는다.

  --mode stop   H3. 문서 아닌 편집이 문턱을 넘으면 «관련 문서를 검토하라» 고 되먹인다 (SR-31)
  --mode end    H4. 세션을 닫을 때 handoff 필요 판정 조건을 제시 ([체계 §2.4]<!--r531007037728--> (2))

🔴 둘의 «형태»가 다르다 (2026-08-04 · [SDD_RM §3.4]<!--r656240867854--> · [SDD_RM §3.5]<!--r205802159187-->).
   H3 은 «되먹임형»이다 — exit 2 로 stderr 를 모델에게 넘긴다.
     도달이 SR-31 의 요구 «자체»이고, exit 0 출력은 모델 맥락에 닿지 않는다([SDD_RM §3.2]<!--r198367223677-->).
     Stop 의 exit 2 는 편집을 되돌리지 «않는다» — 턴을 끝내지 못하게 하고 이어서 판단하게 한다.
     PostToolUse(H2)의 exit 2 와 뜻이 다르므로 섞지 말 것.
   H4 는 «알림형»이다 — SessionEnd 에서 되먹여도 «이어서 할 턴이 없다».

🔴 이 층은 «지적»이 아니라 «환기»다. 검토 결과가 「고칠 것 없음」이어도 정상이며,
   그래서 "틀린 알림"이라는 것이 원리적으로 성립하지 않는다.
   어느 문서인지는 기계가 고르지 않는다 — 고르는 것은 판정이라 SR-28 을 넘는다.

🔴 «반복»은 두 장치가 나눠 막는다. 하나로 뭉뚱그리면 틀린다.
   stop_hook_active  — 같은 Stop 체인의 재진입. 무한루프를 막는다.
   since_last_user   — 다음 턴에 같은 편집을 다시 세는 것. 턴마다 그 턴의 편집만 본다.
   🔴 둘째가 없으면 첫째만으로 부족하다 — stop_hook_active 는 턴 경계에서 리셋되므로
      코드를 한 번 고친 세션이 «그 뒤 모든 턴에» 발화한다(2026-08-04 실측).

🔴 스스로 죽을 때는 «판정과 무관하게» exit 0 이다 (파일 끝 except).
   판정으로서의 종료 코드와 예외 폴백은 다른 것이다.

이번 세션에 무엇을 고쳤는지는 **대화 기록의 도구 호출**에서 읽는다.
git 을 쓰지 않는 이유가 있다 — 미커밋 변경은 «이번 세션» 것인지 알 수 없다(작업 원칙 WP-32).
🔴 «둘째» 이유였던 *"작업공간 루트는 git 이 아니다"* 는 v8.169 에 사라졌다 —
   재개 문서가 저장소 안으로 왔다. 그래도 첫째 이유만으로 git 을 쓰지 않는다.
"""

from __future__ import annotations

import argparse
import datetime as _dt
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import harness  # noqa: E402  harness 어댑터 — 되먹임 사상은 [SDD_RM §18.3]<!--r684526218737--> 이 갖는다

# 알림 문장은 표시 언어 사전에서 이름으로 꺼낸다([DD-RM-89]<!--r100471352443-->) — 그 루트의 차례는 main 이 bind 한다.
# 🔴 사전을 못 읽어도 hook 은 멈추지 않는다 — 이름 자체를 낸다.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
try:
    import display_language as DL  # noqa: E402
except Exception:
    DL = None
# 흡수한 module 의 작업을 품은 상위에서도 찾는다([DD-RM-106]<!--r830442507092-->) — 표준 라이브러리만 쓰는 가벼운 모듈이다.
# 🔴 못 읽으면 흡수 상태를 모르는 것이라 제 맞추기로 물러선다 — hook 은 멈추지 않는다.
try:
    import enclosing_root as ER  # noqa: E402
except Exception:
    ER = None


def _m(name: str, /, **values: object) -> str:
    """알림 문장 — 못 꺼내면 이름 자체."""
    try:
        return DL.t(name, **values) if DL is not None else name
    except Exception:
        return name


EDIT_TOOLS = {"Write", "Edit", "MultiEdit", "NotebookEdit"}

# ── H7 (SR-41) — 폴더 신설 환기의 «이행» 을 되짚는 표지들 ─────────────────────
#    🔴 세 문자열 모두 «다른 파일» 이 내는 것을 여기서 읽는다. 결합이 생기는 자리다 —
#       doc_check_notice.new_doc_notice() 의 문구가 바뀌면 여기도 바뀌어야 한다.
#       변경 계약에 걸어 둘 짝이다(2026-08-06 의 `검사 W9` 가 문구 결합으로 조용히 깨졌다).
# 🔴 다시 찾기는 «표지» 로 한다(설계 «남의 문자열 셋에 묶여 있다») — 표지는 harness 한 자리에 있다.
#    `*_OLD` 는 표지를 달기 전(2026-11-20 전)의 한국어 머리다 — 그때 쓴 대본이 있는 세션이 다시 울지 않게 함께 받는다.
NEW_DIR_MARK = harness.MARK_NEW_DIR              # ← doc_check_notice.new_doc_notice()
NEW_DIR_MARK_OLD = "이 폴더의 첫 문서다"
# 🔴 실물은 «줄 머리» 에 온다 — 인용은 문장 «중간» 이다 (2026-08-13 실오탐).
#    문서 본문에 이 문구를 인용했더니 검사 W9 가 그 줄을 뽑아 hook 출력에 실었고,
#    같은 항목 안에 있던 «다른» 문서의 [doc_check] 알림과 잘못 짝지어졌다.
#    싼 선별은 위 문자열로 하고, 판정은 아래 정규식이 «줄 머리» 로 확인한다.
NEW_DIR_LINE = re.compile(r"^\s*🔴 (?:" + re.escape(NEW_DIR_MARK) + "|" + NEW_DIR_MARK_OLD + ")", re.M)
SKILL_MARK = "ai-vv-dev:doc-place"        # ← Skill 도구 호출
H7_HEAD = harness.MARK_H7                          # ← 우리 자신의 출력 — 사람이 읽는 문장은 사전(H7.unfollowed)
H7_HEAD_OLD = "[H7] 폴더의 첫 문서를 두고 `doc-place` 를 부르지 않았다"
#   ↑ 🔴 «폴더를 새로 만들었다» 로 말하지 않는다 — 판정이 «첫 `.md`» 라 하위 폴더만 있던 자리도 든다
#     (2026-11-12 · `Q-401` · [H7이행되짚기]<!--r499634772542-->). 이 문자열을 글자로 다시 적지 않는다 — 재발화 방지가 이 상수로 찾는다
H11_HEAD = harness.MARK_H11                        # ← 우리 자신의 출력 (SR-47) — 문장은 사전(H11.no_entry)
H11_HEAD_OLD = "[H11] 작업을 닫았는데 완료 등재가 없다"
CLOSING_UNIT = re.compile(r"(?:work_task|feature_task)(?:\.md|/phase_[^/]+\.md)$")
#   ↑ 🔴 `check_docs.CLOSING_UNIT` 과 «같은 것» 이다. import 하지 않은 이유는 그 모듈이
#     무겁고 Stop 은 턴마다 도는 자리이기 때문이다(`is_real_user_turn` 과 같은 판단).
#     기준이 바뀌면 «둘 다» 본다.
# 🔴 `.md` 로 끝나는 것만 받는다 (2026-08-08 실전 확인에서 난 결함).
#    이 hook 의 «소스 코드» 에 `f"[doc_check] {rel} — 새 문서다"` 가 있어,
#    그 파일을 고친 세션에서 「{rel}」이 문서 경로로 잡혔다.
#    합성 시험은 못 잡는다 — fixture 가 실물 형식만 흉내 내고 «주변 소음» 은 담지 않기 때문이다.
NOTICE_RE = re.compile(re.escape(harness.MARK_NEW_DOC) + r" (\S+?\.md) —")
NOTICE_RE_OLD = re.compile(r"\[doc_check\] (\S+?\.md) — 새 문서다")
NOTICE_RE_MARK = harness.MARK_NEW_DOC           # 값싼 선별 — H13 이 새 문서 알림을 찾는다
# 🔴 «Bash 로 스크립트를 돌려 고친 파일» 은 여기 안 잡힌다([SDD_RM §3.1]<!--r538582104184--> 사각지대 2 · [SDD_RM §3.4]<!--r656240867854-->).
#    실측 2026-08-04 — 문서 94개가 바뀐 날 이 집합이 본 것은 8개였다.
#    Bash 를 더할 수 없다: 그 도구는 «명령 문자열» 만 주고 대상 파일을 말하지 않으며,
#    해석하면 판정이 되어 SR-28 을 넘는다. 그 자리는 «커밋 전 수동 검사» 가 맡는다.
MAX_BYTES = 60 * 1024 * 1024        # 이보다 큰 기록은 뒤에서 TAIL_BYTES 만 읽는다 — 세션 종료를 늦추지 않는다
MIN_NONDOC_EDITS = 1                # 문서 아닌 파일을 «하나라도» 고치면 발화한다
                                    # 🔴 「코드」라 부르지 않는다 — .yaml·.json 등 Source Code
                                    #    아닌 것이 섞인다([SDD_RM §3.4]<!--r656240867854--> · 작업 원칙 WP-30)
                                    #
                                    # 값의 근거 (2026-08-04 · 사용자 결정 · 43세션 1,698턴 실측):
                                    #   문턱 1 → 20.6% · 2 → 10.4% · 3 → 6.7% · 5 → 2.7%
                                    #   3 이던 값에 «근거가 없었다» — 설계도 SyRS 도 "코드의 몫"
                                    #   이라 넘겼고 여기엔 이유가 안 적혀 있었다. 그래서 적어 둔다.
                                    # 🔴 1 이어도 침묵 조건은 남는다 — 문서만 고친 턴 · 편집 없는 턴
                                    #    (실측 1,698턴 중 1,348턴 = 79% 가 그쪽이다).
                                    # 🔴 대상을 Source Code 로 좁혀도 20.6 → 17.8% 뿐이라
                                    #    「좁혀서 문턱을 내린다」는 절충은 성립하지 않았다.
                                    # 되돌리기 — 소음이 크면 2(10.4%)가 중간값이다.

# 작업 산출물이 아닌 경로 — 세지 않는다
IGNORE_PARTS = (
    "scratchpad", "/tmp/", "\\temp\\", "AppData/Local/Temp", ".bak-pre-aiskills",
    "/assets/generated/",           # 생성물 — 손으로 고친 것이 아니다
    "/.doc_provenance.json",        # 신선도 기준선 — 도구가 쓴다
    "/__pycache__/",
)


def is_real_user_turn(entry: dict) -> bool:
    """진짜 사용자 발언인가 — 🔴 도구 결과도 `type: user` 로 기록된다.

    🔴 판정 기준의 정본은 `scripts/check_answer.py` 의 같은 이름 함수다([SDD_RM §3.4]<!--r656240867854-->).
       import 하지 않고 옮겨 적은 이유는 그쪽이 `check_docs` 를 끌고 오기 때문이며,
       Stop hook 은 턴마다 도는 자리라 무거운 의존을 두지 않는다.
       기준이 바뀌면 «둘 다» 본다 — 실측(2026-07-31)에서 user 항목 209건 중 192건이 도구 결과였다.
    """
    c = entry.get("message", {}).get("content")
    if isinstance(c, str):
        return True
    if isinstance(c, list):
        return not any(isinstance(b, dict) and b.get("type") == "tool_result" for b in c)
    return False


TAIL_BYTES = 8 * 1024 * 1024        # 상한을 넘으면 «뒤에서» 이만큼만 읽는다


def is_truncated(transcript: Path) -> bool:
    """이 기록을 «다 읽지 못했나» — 세션 전체를 보는 판정(H4·H7)이 이것을 알려야 한다.

    🔴 판정을 막지 않는다. tail 로 최근 구간은 그대로 보므로 «부분 판정» 은 선다.
       알리는 이유는 «조용한 실패» 를 없애기 위해서다 — 안 알리면 «통과» 와 구별되지 않는다.
    """
    return transcript.is_file() and transcript.stat().st_size > MAX_BYTES


def _iter_lines(transcript: Path):
    """기록을 줄 단위로 흘린다. 상한을 넘으면 «뒤에서» TAIL_BYTES 만 읽는다 (SR-47 · Phase 150).

    🔴 종전에는 상한을 넘으면 «통째로» 건너뛰었다(빈 목록). 그 세션에서는 H3·H7 이
       한 번도 발화하지 않았고 «건너뛴 사실조차» 남지 않았다.
       실측(2026-08-30): 세션 50개 중 1개(2%)가 60MB 를 넘었고 중앙값은 5.5MB 였다.
    🔴 H3 은 이것으로 «완전해진다» — 보는 범위가 「마지막 사용자 발언 이후」라 파일 끝에 있다.
       H4·H7 은 세션 전체라 부분 판정이 되며, 그 사실을 is_truncated 가 알린다.
    🔴 첫 줄은 버린다 — 바이트로 잘라 읽으므로 JSON 이 중간에서 끊긴다.
    """
    if not transcript.is_file():
        return
    size = transcript.stat().st_size
    if size <= MAX_BYTES:
        with transcript.open(encoding="utf-8", errors="replace") as fh:
            yield from fh
        return
    start = max(0, size - TAIL_BYTES)      # 🔴 음수 seek 을 막는다 — 설정이 뒤집혀도 돈다
    with transcript.open("rb") as fh:
        fh.seek(start)
        raw = fh.read()
    lines = raw.decode("utf-8", errors="replace").splitlines()
    # 첫 줄은 바이트 경계에서 잘려 있다 — 자르지 «않았으면» 온전하므로 버리지 않는다
    yield from (lines if start == 0 else lines[1:])


def edited_paths(transcript: Path, since_last_user: bool = False) -> list[str]:
    """편집 도구가 건드린 경로를 순서대로 모은다 — `edited_calls` 에서 경로만 남긴다."""
    return [p for _, p in edited_calls(transcript, since_last_user)]


def edited_calls(transcript: Path, since_last_user: bool = False) -> list[tuple[str, str]]:
    """편집 도구 호출을 `(호출 번호, 경로)` 로 순서대로 모은다.

    호출 번호는 `H2` 의 `already_touched()` 가 «지금 이 호출» 을 가려내는 데 쓴다.
    since_last_user=True 면 **마지막 «진짜» 사용자 발언 이후**만 남긴다 — H3 발화의 범위다.
    🔴 이 인자가 없으면 코드를 한 번 고친 세션이 «그 뒤 모든 턴에» 발화한다.
       stop_hook_active 는 같은 Stop 체인의 재진입만 막고 턴 경계에서 리셋되기 때문이다
       (2026-08-04 실측 — 두 턴 전의 편집 3건을 다시 세고 있었다 · [SDD_RM §3.4]<!--r656240867854--> 「반복」).
    H4 는 세션 전체를 봐야 하므로 기본값 False 를 쓴다.
    """
    out: list[tuple[str, str]] = []
    for line in _iter_lines(transcript):
        # 값싼 선별 — 편집도 턴 경계도 아닌 줄은 파싱하지 않는다
        if '"tool_use"' not in line and '"user"' not in line:
            continue
        try:
            d = json.loads(line)
        except Exception:
            continue
        t = d.get("type")
        if t == "user":
            if since_last_user and is_real_user_turn(d):
                out.clear()                        # 새 턴이 시작됐다 — 앞엣것은 이미 알렸다
            continue
        if t != "assistant":
            continue
        for b in d.get("message", {}).get("content", []):
            if not isinstance(b, dict) or b.get("type") != "tool_use":
                continue
            if b.get("name") not in EDIT_TOOLS:
                continue
            fp = (b.get("input") or {}).get("file_path")
            if fp:
                out.append((str(b.get("id") or ""), str(fp).replace("\\", "/")))
    return out


def classify(paths: list[str]) -> dict[str, list[str]]:
    docs, handoff, other = [], [], []
    for p in paths:
        if any(k.replace("\\", "/") in p for k in IGNORE_PARTS):
            continue
        if "/session_handoff/" in p:
            handoff.append(p)
        elif p.endswith(".md"):
            docs.append(p)                          # 🔴 documents/ 밖이어도 .md 는 문서다([SDD_RM §3.4]<!--r656240867854-->)
        else:
            other.append(p)
    uniq = lambda xs: list(dict.fromkeys(xs))       # noqa: E731 — 순서를 지키며 중복만 제거
    return {"docs": uniq(docs), "handoff": uniq(handoff), "other": uniq(other)}


# 활성 재개 문서 — 이름이 고정이다 ([체계 §2.4]<!--r531007037728--> v8.169)
ACTIVE_HANDOFF = "/session_handoff/session_handoff.md"


def handoff_is_new(paths: list[str], today: str) -> bool:
    """편집한 handoff 중 «활성 파일» 이 있나 — `done/` 로 옮긴 것만으로는 아니다.

    🔴 판정 근거가 «파일명 날짜» 에서 «어느 파일인가» 로 바뀌었다 (v8.169).
       활성 파일 이름이 `session_handoff.md` 로 고정돼 날짜가 사라졌기 때문이다.

    🔴 «새로 썼나» 와 «고쳤나» 는 이제 «구별되지 않는다» — 잃은 것을 적어 둔다.
       종전에는 파일명 날짜가 만든 날에 고정돼 둘을 갈랐고, 그래서 한 파일이
       완료와 진행 중을 함께 안은 채 닫히지 못하는 것을 이 층이 잡을 수 있었다.
       그 몫은 «상태의 나이» 가 대신 받는다 — `hook H1` 이 세션 «시작» 에
       「N일 됐다」를 띄우고, 요구 SR-48·`검사 W15` 가 같은 축을 굴린다.
       충분한지는 관측한 뒤 정한다([체계 §5.6.2]<!--r502275761147-->).

    `today` 는 규격을 유지하려고 받되 쓰지 않는다 — 부르는 쪽을 고치지 않는다.
    """
    return any(p.replace(chr(92), "/").endswith(ACTIVE_HANDOFF) for p in paths)


# 🔴 «앞 문서화» 로 세는 type — 2026-08-06 에 plan 하나에서 셋으로 넓혔다([SDD_RM §3.3]<!--r164206202099-->).
#    실발화 오탐: SyRS → SDD → 코드 순으로 간 세션이 위반으로 읽혔다.
#    앞의 둘이 .md 인데 plan 이 아니라 셈에 들지 않고 그대로 지나쳤기 때문이다.
#    작업 원칙 WP-27 (1) 이 묻는 것은 «먼저 적었나» 이지 «계획서를 고쳤나» 가 아니다 —
#    요구를 등재하고 설계를 쓰는 것은 계획서보다 «위쪽» 앞 문서화다.
#    되돌리기 — 이 집합을 {"plan"} 으로 되돌린다.
#    mrs·ocd 는 넣지 않았다 — 코드 작업의 앞 문서화로 쓰인 실측이 없다.
# 🔴 phase 를 더했다 (2026-08-27 · Phase 83). 같은 판정의 연장이다 —
#    Implementation/ 은 계획서가 «갱신형» 이고 «끝나는 것은 Phase» 라([doc-work §1.1]<!--r750537206792-->),
#    그 Feature 의 앞 문서화는 Phase 파일이다. 목록 밖이라 그것을 먼저 쓴 세션이
#    «앞 문서화가 하나도 없다» 로 읽혔다 — 이 줄을 고친 세션 자신이 그 사례다.
#    실측(세션 49 · 턴 2607 · 고치기 «전» 에 잼): 순서 위반 18 -> 16 (2건) ·
#    H3 발화 149 그대로. «한쪽만» 줄어 판정선을 다시 세울 필요가 없다.
#    🔴 예비 표본(세션 19)에서는 7 -> 5 로 22% 였다 — 줄어든 절대수는 «같은 2건» 이다.
#       비율은 표본이 정한다. 절대수 없이 비율만 남기면 되짚을 수 없다.
#    되돌리기 — phase 를 빼면 그때로 돌아간다. 그때 볼 것은 «Phase 마감만 한 세션이
#    면제되나» 인데, syrs·sdd 도 같은 성질이다(2026-08-06 에 순서를 이미 버렸다).
UPFRONT_TYPES = {"plan", "syrs", "sdd", "phase"}


def is_upfront_doc(path: str) -> bool:
    """«앞 문서화» 문서인가 — 이름 규칙이 먼저고, 아니면 frontmatter 의 type 을 본다([SDD_RM §3.3]<!--r164206202099-->)."""
    if path.endswith(("feature_plan.md", "work_plan.md")):
        return True
    if not path.endswith(".md"):
        return False
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            if fh.readline().strip() != "---":
                return False
            for _ in range(20):                    # frontmatter 는 앞쪽 몇 줄이다
                line = fh.readline()
                if not line or line.strip() == "---":
                    return False
                v = line.strip().replace(" ", "")
                if v.startswith("type:") and v[5:] in UPFRONT_TYPES:
                    return True
    except OSError:
        pass
    return False


def missing_upfront_doc(paths: list[str]) -> bool:
    """이 세션에 앞 문서화가 «하나도» 없는가 — 있으면 False (SR-33).

    🔴 2026-08-06 에 «순서» 를 버렸다([SDD_RM §3.3]<!--r164206202099-->). 종전은 "첫 문서 아닌 편집 이전에 있었나" 였다.
       실측에서 한 세션 166건 중 첫 코드 편집이 50번째였고 그 앞 49건은 «다른 작업» 이었다 —
       한 대화에 작업이 여럿 이어지면 「첫 편집」은 몇 시간 전 일이라 판정이 성립하지 않는다.
       잡으려는 것(앞 문서화가 «전혀 없이» 코드부터 간 세션)은 그대로 잡힌다.
       되돌리기 — 순서를 다시 보려면 이 루프를 "upfront 면 False / non-md 면 True" 로 되돌린다.
    🔴 범위는 «세션 전체» 다 — 발화 여부(문턱)를 재는 «이 턴» 범위와 다르다([SDD_RM §3.3]<!--r164206202099-->).
    """
    for p in paths:
        if any(k.replace("\\", "/") in p for k in IGNORE_PARTS):
            continue
        if is_upfront_doc(p):
            return False                           # 어디서든 적었다 — 이 규칙의 대상이 아니다
    return True


def _exists(rel: str, cwd: str | None) -> bool:
    """그 문서가 «실재하나» — 못 판정하면 True (관대) (2026-08-08 실동작 결함).

    🔴 hook 을 «실행해 본» 출력이 실제 환기로 오인됐다.
       `documents/Works/x/plan.md` 같은 시험용 경로는 `.md` 로 끝나고 도구 결과로 오므로
       종전 두 조건(`.md` · `assistant` 아님)을 모두 통과한다.
       실재 여부는 그것을 가르는 세 번째 축이다.

    🔴 못 판정하면 «받는다» — 침묵보다 시끄러운 쪽이 안전하다(`SR-27`).
       파일이 나중에 지워진 경우도 pending 에서 빠지지만, 그때는 판정할 폴더도 없다.
    """
    if not cwd:
        return True
    try:
        return (Path(cwd) / rel).is_file()
    except Exception:
        return True


def _called_skill(entry: dict) -> bool:
    """`doc-place` 를 «불렀나» — 이름을 «적은 것» 과 가른다 (2026-08-08).

    🔴 문자열만 보면 둘이 같다. 이 설계를 쓰는 세션이 곧 그 skill 이름을
       문서에 적는 세션이라, 적기만 해도 판정이 꺼졌다.
       도구 이름(`Skill`)까지 봐야 «호출» 이 된다.
    """
    if entry.get("type") != "assistant":
        return False
    for b in entry.get("message", {}).get("content", []):
        if not isinstance(b, dict) or b.get("type") != "tool_use":
            continue
        if b.get("name") != "Skill":
            continue
        if SKILL_MARK in json.dumps(b.get("input") or {}, ensure_ascii=False):
            return True
    return False


def _texts(node) -> list[str]:
    """항목 안의 문자열을 전부 모은다 — 판정은 «한 덩어리» 안에서만 한다.

    🔴 원본 줄이 아니라 «디코드된» 문자열을 본다. 줄바꿈이 실제 개행이라
       「줄 머리」 판정이 성립하고, harness 가 담는 형태가 바뀌어도 견딘다.
    """
    if isinstance(node, str):
        return [node]
    if isinstance(node, dict):
        return [s for v in node.values() for s in _texts(v)]
    if isinstance(node, list):
        return [s for v in node for s in _texts(v)]
    return []


def _placement_unit(rel: str) -> str:
    """새 문서 경로 → 되짚는 단위 — 그 문서가 놓인 폴더([H7이행되짚기]<!--r499634772542--> «되짚는 단위»).

    🔴 `H2` 의 «폴더 첫 문서» 환기는 문서가 아니라 «폴더» 의 자리를 묻는다. 문서로 세면 작업 폴더의
       문서 셋이 셋으로 세어져 `doc-place` 를 부른 뒤에도 되짚었다(2026-11-27 · 대기열 Q-530).
    """
    p = rel.replace("\\", "/")
    return p[:p.rindex("/")] if "/" in p else "."


def _add_placement_unit(pending: dict[str, str], unit: str, rel: str) -> None:
    """단위를 더한다 — 이미 단위가 된 폴더의 하위 폴더는 그 폴더 몫이다(같은 세션).

    값은 그 단위를 처음 알린 문서다 — 되짚는 문구가 문서 경로로 말한다(문구 사전은 그대로).
    🔴 쓰는 차례는 정해져 있지 않다 — 하위 폴더가 먼저 들어왔으면 윗폴더가 들어올 때 그것을 거둔다.
       Feature 를 열면 `<F>/` 와 `<F>/feature_task/` 가 함께 생긴다 — 윗폴더의 자리가 정해지면 아래도 정해진다.
    """
    if unit in pending or any(unit.startswith(k + "/") for k in pending):
        return
    for k in [k for k in pending if k.startswith(unit + "/")]:
        del pending[k]
    pending[unit] = rel


def _starts_turn(entry: dict) -> bool:
    """다음 차례를 여는 줄인가 — 사용자의 말 · 다른 세션의 메시지 · 부모 세션이 하위 agent 에 보낸 지시.

    🔴 `isMeta` 만으로 못 가른다 — hook 되먹임 · skill 펼침도 `isMeta` 다. 앞의 둘에는 `origin` 이 있다.
    """
    if entry.get("type") != "user" or not is_real_user_turn(entry):
        return False
    return not entry.get("isMeta") or (entry.get("origin") or {}).get("kind") in ("peer", "coordinator")


def _is_stop_feedback(entry: dict) -> bool:
    """`Stop` 되먹임이 남기는 두 줄의 꼴인가 — 표지를 «인용» 한 줄(도구 결과 · 첨부 · 다른 세션의 메시지)과 가른다."""
    if entry.get("type") == "system":
        return entry.get("subtype") == "stop_hook_summary"
    return entry.get("type") == "user" and bool(entry.get("isMeta")) and not entry.get("origin")


def unfollowed_placement(transcript: Path) -> list[str]:
    """H7 — 「폴더 첫 문서」 환기를 받고 `doc-place` 를 부르지 않은 문서 (SR-41 · [SDD_RM §3.8]<!--r499634772542-->).

    🔴 이것은 «도달» 이 아니라 «이행» 을 잰다. SR-40 의 환기는 이미 100% 도달하고 있다 —
       2026-08-08 실측에서 55회 발화 중 이행은 7회(12.7%)였고, 폴더 신설로 좁혀도 38.5% 였다.
       그 격차의 자리가 «안 했을 때 아무 흔적이 없다» 는 것이었다. 여기가 그 흔적이다.

    🔴 보는 범위는 «세션 전체» 다 — 환기는 앞 턴에 왔을 수 있다(H3 의 «이 턴» 과 다르다).

    🔴 그래서 재발화를 «스스로» 막아야 한다. stop_hook_active 는 턴 경계에서 리셋되므로
       세션 범위 판정에는 듣지 않는다(2026-08-04 에 H3 이 같은 결함을 겪었다).
       이미 말한 것은 우리 «자신의 출력» 을 기록에서 찾아 지운다.

    🔴 자기 출력은 «그 앞의 호출» 도 함께 닫는다 (2026-12-19 · Mac 회차). 앞 호출과 그 말에 답한
       첫 호출은 이미 말한 폴더의 몫이라, 셈에 남기면 뒤에 연 폴더를 조용히 상쇄한다.
       자기 출력은 «줄의 꼴» 과 «대기가 호출보다 많은가» 를 함께 봐서 가린다 — 꼴은 인용을, 수는 되풀이된 줄을 거른다.

    🔴 «누가 낸 줄인가» 를 함께 본다 (2026-08-08 실전 확인). 문자열만 보면
       이 hook 의 소스 코드와 그것이 실제로 낸 출력을 구별하지 못한다.
       우리가 «쓴» 것은 assistant 의 tool_use 라 환기로 세지 않는다.

       🔴 hook 출력은 `type: "attachment"` 로 기록된다 — `user` 가 «아니다».
          실전 확인에서 이것을 몰라 `t == "user"` 로 좁혔다가 «정탐을 죽였다».
          오탐을 고치려다 침묵을 만든 것이라, 남기는 쪽으로 되돌렸다.
          **`attachment` 만 받지 않는 이유**: harness 가 형식을 바꾸면 조용히 멎는다.
          `assistant` 만 빼면 형식이 바뀌어도 «시끄러워질» 뿐 침묵하지 않는다(SR-27).

       🔴 완벽하지는 않다 — 그 코드를 «읽으면» 결과가 도구 결과로 온다.
          남는 오탐의 결과는 «불필요한 환기» 이지 침묵이 아니라 안전한 방향이다.

    🔴 «순서» 를 버렸다 (2026-08-08 · 같은 날 두 번 고친 끝에).
       묻는 것은 **"이 세션에 그 절차를 밟았나"** 이지 "언제 밟았나" 가 아니다.

       | 시도 | 무엇이 틀렸나 |
       |---|---|
       | (1) 환기 «뒤» 의 호출만 인정 | `doc-place` 가 **판정을 먼저** 두므로 정석을 벌한다 |
       | (2) 같은 «턴» 이면 인정 | **skill 결과가 `type: user` 로 와서** 스스로 턴 경계를 만든다 |
       | **(3) 세션에 한 번이라도** | 채택 — H3 가 2026-08-06 에 간 길과 같다([SDD_RM §3.3]<!--r164206202099-->) |

       H3 도 같은 이유로 순서를 버렸다 — 한 세션에 작업이 여럿이면 순서가 성립하지 않는다.
       **느슨해지는 만큼 오탐이 사라진다.** 오탐이 잦으면 그 줄은 통째로 무시된다([체계 §5.6.3]<!--r384691331686-->).
    """
    pending: dict[str, str] = {}                   # 환기를 받은 폴더 → 처음 알린 문서 — 순서와 무관하게 모은다
    noticed: dict[str, str] = {}                   # 알린 폴더 «모두» — 자기 출력을 알아볼 때만 쓴다(알린 뒤 지운 것도 든다)
    calls = 0                                      # 자기 출력 «뒤» 의 skill 호출 «횟수»
    answering = False                              # 다음 호출이 자기 출력에 «답한» 것인가 — 다음 차례가 오면 꺼진다
    marks = (NEW_DIR_MARK, NEW_DIR_MARK_OLD, SKILL_MARK, H7_HEAD, H7_HEAD_OLD)
    for line in _iter_lines(transcript):
        # 값싼 선별 — 표지가 없는 줄은 파싱하지 않는다. 차례 줄은 «답한 호출» 을 기다릴 때만 본다
        if not (answering and '"user"' in line) and not any(m in line for m in marks):
            continue
        try:
            d = json.loads(line)
        except Exception:
            continue
        t = d.get("type")
        if t == "api-request-blob":
            continue                               # 요청 사본 — 앞의 환기와 자기 출력을 다시 담은 줄이다
        if _starts_turn(d):
            answering = False
        if _called_skill(d):
            if answering:
                answering = False                  # 이미 말한 폴더의 몫이다 — 세지 않는다
            else:
                calls += 1                         # 🔴 «세었다» — 앞엣것을 지우지 않는다(아래)
        elif (H7_HEAD in line or H7_HEAD_OLD in line) and _is_stop_feedback(d) and len(noticed) > calls:
            pending.clear()                        # 이미 말했다 — 앞 호출도 함께 닫는다
            noticed.clear()
            calls, answering = 0, True
        if (NEW_DIR_MARK in line or NEW_DIR_MARK_OLD in line) and t != "assistant":
            cwd = d.get("cwd")
            # 🔴 «그 문구가 줄 머리에 있는 덩어리» 안에서만 경로를 뽑는다.
            #    한 항목에 여러 덩어리가 섞이므로(hook 출력 + 검사기 인용)
            #    항목 전체에서 findall 하면 남의 경로를 집는다(2026-08-13 실오탐).
            for text in _texts(d):
                if not NEW_DIR_LINE.search(text):
                    continue
                for rel in NOTICE_RE.findall(text) + NOTICE_RE_OLD.findall(text):
                    unit = _placement_unit(rel)
                    _add_placement_unit(noticed, unit, rel)
                    if _exists(rel, cwd):
                        _add_placement_unit(pending, unit, rel)
    # 🔴 «개수» 로 가른다 (2026-08-14) — 종전에는 «세션에 한 번이라도» 부르면 전부 해소했다.
    #    그 판정은 «한 세션 = 한 작업» 을 전제한다. 여섯 작업을 한 세션에 하면
    #    둘째부터 무조건 면제된다(2026-08-14 실측: 폴더 5 · 호출 1 · 발화 0).
    #    순서는 여전히 안 쓴다 — 2026-08-08 에 「환기 뒤」와 「같은 턴」이 둘 다 실패했다.
    #    남기는 쪽은 «나중 것» 이다: 앞엣것은 이미 절차를 밟았을 수 있다.
    #    세는 것은 «폴더» 다(2026-11-27 · Q-530) — 낸 값은 그 폴더를 처음 알린 문서다.
    rest = list(pending.values())
    return rest[calls:] if calls else rest


# ── H13 (SR-248 · DD-RM-95) — 작업 단위를 열고 `doc-work` 를 밟았나 ─────────────────
H13_HEAD = harness.MARK_H13                          # ← 우리 자신의 출력 — 문장은 사전(H13.not_followed)
WORK_SKILL_MARK = "ai-vv-dev:doc-work"               # ← Skill 도구 호출
# 작업 단위가 되는 새 문서 — Works 작업 폴더의 계획 · 진척 · Feature 의 Phase 파일
WORK_UNIT_DOC = re.compile(r"(?:^|/)(Works/[^/]+)/(?:work_plan|work_task)\.md$|(?:^|/)feature_task/phase_[^/]+\.md$")
PLAN_PHASE = re.compile(r"[\w./-]*feature_task/phase_[^/\s`|)]+\.md")


def _called_work_skill(entry: dict) -> bool:
    """`doc-work` 를 «불렀나» — 이름을 적은 것과 가른다(`_called_skill` 과 같은 수법)."""
    if entry.get("type") != "assistant":
        return False
    for b in entry.get("message", {}).get("content", []):
        if isinstance(b, dict) and b.get("type") == "tool_use" and b.get("name") == "Skill" \
                and WORK_SKILL_MARK in json.dumps(b.get("input") or {}, ensure_ascii=False):
            return True
    return False


def _unit_of(rel: str) -> str | None:
    """새 문서 경로 → 작업 단위 열쇠 — 작업 폴더는 폴더째 · Phase 는 파일 하나(DD-RM-95)."""
    p = rel.replace("\\", "/")
    m = WORK_UNIT_DOC.search(p)
    if not m:
        return None
    if m.group(1):
        return p[:p.rindex("/")]                     # 작업 폴더 — 문서 몇이든 단위 하나
    return p


def unfollowed_work_start(transcript: Path) -> list[str]:
    """H13 — 이 세션에서 작업 단위를 열고 `doc-work` 를 부르지 않은 것 ([SR-248]<!--r695011476019--> · [DD-RM-95]<!--r232346746849-->).

    🔴 `H7`(`unfollowed_placement`)과 같은 «세션 · 개수» 판정이다 — «턴» · «순서» 를 쓰지 않는다.
       skill 결과가 사용자 차례로 기록돼 스스로 턴 경계를 만든다(2026-08-08).
    🔴 연 단위는 «문서» 가 아니라 «작업 폴더 · Phase 파일» 로 묶어 센다 — 작업 폴더의 문서 셋을 한꺼번에 쓰면
       새 문서 알림이 셋 와도 단위는 하나다(2026-11-27 · `H7` 이 문서로 세어 헛 발화했다 · 대기열 Q-530).
    🔴 이 세션에서 연 작업 폴더의 계획서가 경로를 적은 Phase 는 그 계획 몫이라 세지 않는다(사람 «권고대로»).
    """
    units: dict[str, str | None] = {}                # 단위 열쇠 → 그 알림의 cwd
    calls = 0
    for line in _iter_lines(transcript):
        if not any(m in line for m in (NOTICE_RE_MARK, WORK_SKILL_MARK, H13_HEAD)):
            continue
        try:
            d = json.loads(line)
        except Exception:
            continue
        t = d.get("type")
        if _called_work_skill(d):
            calls += 1
        elif H13_HEAD in line and t != "assistant":
            units.clear()                              # 이미 말했다
        if NOTICE_RE_MARK in line and t != "assistant":
            cwd = d.get("cwd")
            for text in _texts(d):
                for rel in NOTICE_RE.findall(text):
                    key = _unit_of(rel)
                    if key and key not in units and _exists(rel, cwd):
                        units[key] = cwd
    # 계획 몫 Phase 를 뺀다 — 이 세션에서 연 작업 폴더의 계획서가 그 경로를 적었나
    planned: set[str] = set()
    for key, cwd in units.items():
        if key.endswith(".md") or not cwd:
            continue
        try:
            text = (Path(cwd) / key / "work_plan.md").read_text(encoding="utf-8")
        except OSError:
            continue
        planned |= {m.lstrip("./") for m in PLAN_PHASE.findall(text)}
    rest = [k for k in units if not (k.endswith(".md") and any(k.endswith(p) or p.endswith(k) for p in planned))]
    return rest[calls:] if calls else rest


def _said_before(transcript: Path, head: str) -> bool:
    """이 세션에서 그 말을 «이미 냈나» — 세션 범위 판정의 재발화 방지 (H7 과 같은 수법).

    🔴 `stop_hook_active` 는 같은 Stop 체인의 재진입만 막고 «턴 경계에서 리셋된다».
       세션 전체를 보는 판정은 스스로 막아야 한다.
    🔴 «누가 낸 줄인가» 를 본다 — 우리가 «쓴» 것(assistant 의 tool_use)은 세지 않는다.
       그러지 않으면 이 코드를 편집하는 세션에서 판정이 스스로 꺼진다.
    """
    for line in _iter_lines(transcript):
        if head not in line:
            continue
        try:
            d = json.loads(line)
        except Exception:
            continue
        if d.get("type") != "assistant":
            return True
    return False


def _closed_unit(path: str) -> bool:
    """이 경로가 «닫힌» 단위인가 — 이름이 닫히는 단위이고 `status: closed` 다.

    🔴 판정은 `doc_check_notice.is_closing` 을 쓴다 — 공용은 한 곳에 둔다([체계 §5.5.5]<!--r569348331303--> (6)).
       그쪽은 `walkthrough.md` 도 참이지만, 여기는 이름으로 먼저 걸러 그 갈래를 안 탄다.
    """
    if not CLOSING_UNIT.search(path.replace("\\", "/")):
        return False
    try:                                           # 못 부르면 관여하지 않는다
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import doc_check_notice as D               # noqa: PLC0415 — 경로 주입 뒤에야 보인다
    except Exception:
        return False
    try:
        return D.is_closing(Path(path))
    except Exception:
        return False


def _registered(root: Path, unit: str) -> bool:
    """완료 아카이브 어디에 이 단위를 가리키는 링크가 있나 ([SDD_RM §3.13]<!--r768867648912-->).

    🔴 **열쇠가 갈린다** — 경위 링크가 «닫히는 단위» 를 가리키지 않는다(2026-08-30 실측).
       `Works/` 는 `walkthrough.md` 를 걸므로 **그 폴더** 로 맞추고,
       `Implementation/` 은 Phase 파일을 걸므로 **그 파일** 로 맞춘다.
       폴더로 맞추면 다른 Phase 의 등재를 자기 것으로 «오인» 한다.
    """
    key = unit.split("documents/", 1)[-1]
    if key.endswith("work_task.md"):
        key = key.rsplit("/", 1)[0] + "/"
    arch = root / "documents" / "Project_Task"
    if not arch.is_dir():
        # 🔴 «없다» 는 «등재됐다» 가 아니다 (2026-08-30 · 시험이 잡았다).
        #    진입점이 있는 것은 호출자가 이미 확인했다 — 그런데 완료 아카이브가 없으면
        #    등재된 것이 하나도 없다는 뜻이다. True 로 두면 잡아야 할 쪽에서 침묵한다.
        return False
    texts = []
    for f in arch.rglob("*.md"):
        try:
            text = f.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        if ER is not None:
            text = ER.strip_module_links(text, f, root)   # 흡수 상태 (2) — module 로 풀리는 링크는 글자로 맞추지 않는다(DD-RM-106)
        if key in text:
            return True
        texts.append(text)
    # 🔴 상위 조율형이 등재됐으면 그 아래 닫힌 Phase 도 등재된 것이다 (2026-09-14 · [DD-RM-22]<!--r768867648912-->).
    #    조율형 마감 항목은 walkthrough 만 걸어, 진행 중 면제가 풀리는 순간 Phase 가 «사라졌다» 로 보였다.
    #    실측: 한 세션에서 닫은 조율형 셋의 Phase 10개가 한꺼번에 짚혔다.
    parents = _parent_works(unit)
    return any(f"Works/{p}/" in t for p in parents for t in texts)


def _parent_works(unit_path: str) -> list[str]:
    """이 단위의 머리가 가리키는 조율형 `Works/<이름>` — 등재를 물려받을 수 있는 상위.

    🔴 `Works/` 폴더로만 친다 — Feature 진입점 같은 다른 링크를 상위로 치면 남의 등재를 제 것으로 삼는다.
    🔴 머리만 읽는다 — 본문의 참고 링크까지 보면 상관없는 작업의 등재에 기댄다.
    """
    try:
        head = Path(unit_path).read_text(encoding="utf-8", errors="replace")[:2000]
    except OSError:
        return []
    out = []
    for m in re.finditer(r"\]\(([^)]+\.md)\)", head):
        w = re.search(r"(?:^|/)Works/([^/]+)/", m.group(1).replace("\\", "/"))
        if w and w.group(1) not in out:
            out.append(w.group(1))
    return out


def _covered_by_parent(unit_path: str, running: str) -> bool:
    """이 단위의 «경위» 가 가리키는 상위가 진행 중에 있나 (2026-08-30 실오탐).

    🔴 **조율형은 `§1` 에 «조율형 work_task» 하나만 건다**([체계 §4.8.8]<!--r135776853986-->) — 개별 Phase 는
       걸지 않고, 등재도 작업 «전체» 가 끝날 때 한다. 그 사이 닫힌 Phase 를
       「사라졌다」로 보면 조율형 작업마다 오탐이 쏟아진다.
       실측(2026-08-30): 이 Phase 를 만든 세션에서 곧바로 2건이 났다.

    🔴 **경로를 정규화하지 않고 «폴더 이름» 으로 맞춘다** — 경위 링크의 깊이가 제각각이고
       가리키는 파일도 갈린다(`work_plan.md` · Feature 진입점). 거칠지만 **침묵 쪽으로**
       기울이는 실수라 안전하다 — 오탐이 잦으면 그 줄은 통째로 무시된다([체계 §5.6.3]<!--r384691331686-->).
    """
    try:
        head = Path(unit_path).read_text(encoding="utf-8", errors="replace")[:2000]
    except OSError:
        return False
    for m in re.finditer(r"\]\(([^)]+\.md)\)", head):
        target = m.group(1).split("#")[0]
        if "/" not in target:
            continue
        parent = target.rsplit("/", 2)[-2]
        if parent and parent not in ("..", ".") and f"/{parent}/" in running:
            return True
    return False


def unregistered_closures(root: Path, paths: list[str]) -> list[str]:
    """H11 — 닫았는데 «진행 중에도 완료에도» 없는 단위 (SR-47 · [SDD_RM §3.13]<!--r768867648912-->).

    🔴 `검사 W11` 과 «반대» 조건이다 — 저쪽은 `§1` 에 «남아» 있는데 닫힌 것을 잡는다.
       여기는 `§1` 에서 «빠졌는데» 등재도 안 된 것, 곧 «사라진» 작업이다.
       한쪽이 발화하면 다른 쪽은 침묵하므로 겹쳐 울지 않는다.

    🔴 `hook H8` 이 이 자리를 못 채운다 — 그쪽 문턱은 «`Project_Task` 를 고쳤나» 라
       **등재를 안 하면 애초에 돌지 않는다.** 트리거가 준수자 쪽에 있다.
    """
    pt = root / "documents" / "Project_Task.md"
    try:
        running = pt.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return []                                  # 진입점이 없으면 판정하지 않는다
    top = ER.enclosing_task_root(root) if ER is not None else None
    text = ER.strip_module_links(running, pt, root) if ER is not None else running
    places: list | None = None
    out: list[str] = []
    seen: set[str] = set()
    for p in paths:
        rel = p.replace("\\", "/")
        if rel in seen or not _closed_unit(p):
            continue
        seen.add(rel)
        if ER is not None and (top is not None or ER.in_absorbed_module(root, rel)):
            # 🔴 흡수한 module 안의 단위 — 넷 모두 자리로만, 품은 상위 먼저 그 루트 자신 다음(DD-RM-106)
            if places is None:
                places = _places(root, top)
            if not _absorbed_silent(rel, places):
                out.append(_absorbed_key(root, rel))
            continue
        key = rel.split("documents/", 1)[-1]
        if key in text:                            # 아직 진행 중에 있다 — W11 의 몫이다
            continue
        if _covered_by_parent(rel, text):          # 상위(조율형·Feature)가 진행 중이다
            continue
        if not _registered(root, rel):
            out.append(key)
    return out


def _places(root: Path, top: Path | None) -> list[tuple[Path, str, list[tuple[Path, str]]]]:
    """재는 자리 — (진입점, 그 글, [(완료 아카이브 파일, 그 글)]) · 품은 상위 먼저, 그 루트 자신 다음([DD-RM-106]<!--r830442507092-->)."""
    out = []
    for r in ([top] if top is not None else []) + [root]:
        pt = r / "documents" / "Project_Task.md"
        try:
            running = pt.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        arch = []
        a = r / "documents" / "Project_Task"
        if a.is_dir():
            for f in a.rglob("*.md"):
                try:
                    arch.append((f, f.read_text(encoding="utf-8", errors="replace")))
                except OSError:
                    continue
        out.append((pt, running, arch))
    return out


def _absorbed_parents(rel: str) -> tuple[list[str], list[str]]:
    """그 단위 머리(앞 2,000자)의 링크가 풀리는 폴더 — (진행 중 상위, 등재 상위).

    🔴 진행 중 상위는 조율형 `Works/<이름>/` 과 Feature 진입점(`feature_task.md`)을 바로 아래에 가진 폴더만 —
       `Works/README.md` · `Project_Task.md` 를 가리키면 `Works/` · `documents/` 전체가 되어 아무 줄에나 걸린다.
    🔴 등재 상위는 조율형 `Works/<이름>/` 만 — Feature 를 넣으면 같은 Feature 의 다른 Phase 등재로 침묵한다.
    """
    try:
        head = Path(rel).read_text(encoding="utf-8", errors="replace")[:2000]
    except OSError:
        return [], []
    prog: list[str] = []
    reg: list[str] = []
    for link in ER.md_links(head):
        folder = os.path.dirname(ER.join_link(link, rel))
        works = os.path.basename(os.path.dirname(folder)) == "Works"
        feature = os.path.isfile(os.path.join(folder, "feature_task.md"))
        f = ER.norm(folder)
        if (works or feature) and f not in prog:
            prog.append(f)
        if works and f not in reg:
            reg.append(f)
    return prog, reg


def _absorbed_silent(rel: str, places: list) -> bool:
    """흡수한 module 안의 단위 — 침묵 조건 넷을 자리로 잰다([DD-RM-106]<!--r830442507092--> · [DD-RM-22]<!--r768867648912-->).

    진행 중은 그 단위 파일 · 등재는 작업 폴더면 그 폴더(`walkthrough.md` 를 건다), Phase 면 그 파일.
    한 조건이 두 자리 중 한쪽에서라도 서면 선 것이고, 넷 중 하나라도 서면 침묵한다.
    """
    unit = ER.norm(rel)
    folder_unit = ER.norm(os.path.dirname(rel)) if rel.endswith("work_task.md") else None
    prog, reg = _absorbed_parents(rel)
    for pt, running, arch in places:
        for link in ER.md_links(running):
            t = ER.resolves_to(link, pt)
            if t == unit or any(ER.inside(t, d) for d in prog):
                return True
        for f, text in arch:
            for link in ER.md_links(text):
                t = ER.resolves_to(link, f)
                if (ER.inside(t, folder_unit) if folder_unit else t == unit):
                    return True
                if any(ER.inside(t, d) for d in reg):
                    return True
    return False


def _absorbed_key(root: Path, rel: str) -> str:
    """알림에 낼 이름 — 그 루트의 문서 폴더 안이면 종전 꼴, 흡수한 module 안이면 루트 기준 경로(같은 이름이 갈리게)."""
    try:
        r = Path(os.path.abspath(rel)).relative_to(Path(os.path.abspath(root))).as_posix()
    except ValueError:
        return rel.split("documents/", 1)[-1]
    return r.split("documents/", 1)[-1] if r.startswith("documents/") else r


TASK_PREFIX = "documents/Project_Task"     # 진입점 + 완료 아카이브

# ── 어느 저장소를 보나 — 편집 «경로» 가 정한다 ([SDD_RM §3.14]<!--r988452663054--> · `DD-RM-55`) ──
#   🔴 cwd 를 쓰지 않는다 — 작업공간에 저장소가 여럿이라 한 턴에 두 곳을 오가면
#      엉뚱한 저장소를 열어 «없는 문제를 외치고 정말 사라진 작업은 놓친다»(2026-09-16 실측).
#   🔴 무거운 모듈을 새로 부르지 않는다 — Stop 은 턴마다 도는 자리다.
_ROOT_CACHE: dict[str, Path | None] = {}


def repo_root_of(path: str) -> Path | None:
    """그 경로가 속한 저장소 루트 — `documents/Project_Task.md` 를 가진 첫 조상.

    🔴 못 찾으면 `None` 이다. cwd 로 «되돌아가지» 않는다 —
       되돌아가면 지금과 같은 오판이 조용히 남는다.
    """
    key = path.replace("\\", "/")
    if key in _ROOT_CACHE:
        return _ROOT_CACHE[key]
    found: Path | None = None
    try:
        here = Path(key)
        for cand in (here, *here.parents):
            if (cand / "documents" / "Project_Task.md").is_file():
                found = cand
                break
    except OSError:
        found = None
    _ROOT_CACHE[key] = found
    return found


def by_repo(paths: list[str]) -> dict[Path, list[str]]:
    """편집 경로를 저장소별로 묶는다. 값은 **절대경로 그대로** 다.

    🔴 상대로 바꾸지 «않는다» — 뒤 판정이 그 경로로 파일을 «읽는다»(`_closed_unit`).
       상대로 넘기면 읽기가 다시 cwd 에 매여 고치려던 것이 되돌아온다(2026-09-16 시험이 잡았다).
       상대가 필요한 자리는 문턱뿐이라 거기서만 `rel_in()` 으로 만든다.
    """
    out: dict[Path, list[str]] = {}
    for p in paths:
        root = repo_root_of(p)
        if root is None:
            continue                               # 어느 저장소도 아니다 — 판정하지 않는다
        out.setdefault(root, []).append(p.replace("\\", "/"))
    return out


def rel_in(root: Path, path: str) -> str:
    """그 루트 기준 상대경로 — 문턱(`TASK_PREFIX`)이 상대를 전제한다.

    🔴 편집 경로는 절대다(2026-09-16 실측 1,021건 전수). 그래서 종전 문턱은
       **아예 안 걸렸다** — `H8` 이 돌지 않는 상태였다.
    """
    try:
        return Path(path.replace("\\", "/")).relative_to(root).as_posix()
    except ValueError:
        return ""


def queue_regressions(root: Path) -> list[str]:
    """H8 — `Project_Task` 검사가 «기준선보다 늘었나» (SR-32 · 착수 동기는 SR-41 · 2026-08-14).

    🔴 이 검사들(`W8`·`W11`·`D5`·`D6`)은 **저장소 단위** 라 `H2` 경로에서 안 돈다.
       `Project_Task.md` 를 고쳐도 그 양식 검사는 **편집 순간에 뜨지 않고**,
       사람이 `check_all` 을 돌려야 안다. 그 사이가 이 hook 의 자리다.

    🔴 «늘어난 것만» 낸다. 그대로 내면 **매번** 뜬다 — 2026-08-14 에 37건(`D5` 26 · `W8` 11)이었다 —
       그것은 노이즈이고 [체계 §5.6.3]<!--r384691331686--> 이 경고하는 상태다. 기준선은 검사기의 것을 그대로 쓴다.

    🔴 «되먹임» 인 근거는 «시점» 이다. 같은 `W8` 이 평소엔 삼킬 것인데
       마감 순간에는 **한 문장 다듬기**로 끝난다 — 그 자리를 지나면 커밋되고 박제가 된다.
       실측(2026-08-14): 완료 등재 두 건이 327자·304자였고 손으로 돌려서야 알았다.
    """
    try:                                           # 검사기를 못 찾으면 관여하지 않는다
        sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
        import check_docs as C                     # noqa: PLC0415 — 경로 주입 뒤에야 보인다
    except Exception:
        return []
    docs = root / "documents"
    if not docs.is_dir():
        return []
    try:
        # 🔴 문서 언어를 «먼저» 묶는다 — 안 묶으면 «완료» 절 이름이 import 때의 한국어로 남는다([DD-RM-91]<!--r358318052856--> · Mac 회차 R1)
        C.bind_languages(root)
        # 🔴 안 밟은 판의 코드는 «늘었다» 로 세지 않는다([SDD_RM §5.9]<!--r731524318750-->).
        found = C.split_held(root, C.check_project_task(root, docs, C.Thresholds.load(root, {})))[0]
        base = C.load_baseline(root, "documents")
    except Exception:
        return []
    if base is None:
        return []                                  # 🔴 기준선이 «없다» 와 «0건» 은 다르다
    now: dict[str, int] = {}
    for f in found:
        now[f.code] = now.get(f.code, 0) + 1
    out = []
    for code, n in sorted(now.items()):
        was = int(base.get(code, 0))
        if n > was:
            out.append(f"{code} {was} → {n} (+{n - was})")
    return out



# ── H9 (SR-32) — 저장소 단위 검사가 늘었나 · Stop ─────────────────────────────
#    🔴 `check_all` 을 통째로 부르지 않는다. 그 출력은 824줄·60,692자이고(2026-08-22 실측)
#       `exit 2` 의 짝은 stderr 라 «전부 모델 맥락으로» 간다. 대부분은 기준선이 이미
#       흡수한 옛 경고다 — 매 턴 실어 보내면 [체계 §5.6.3]<!--r384691331686--> 이 경고한 상태가 그대로 된다.
#    🔴 그래서 «값싼 저장소 단위 검사» 만 고른다. `check_source_refs` 는 종전 0.01초였고,
#       2026-09-14 에 문서 쪽 판독기의 소스 입구로 넓힌 뒤 이 저장소에서 약 1.3초다([DD-RM-52]<!--r118656983546-->).
#       숨은번호 없음(`D52`)은 넣지 않는다 — 기준선이 흡수한 누적이라 늘 때만 울어도 턴마다 판독을 한 번 더 치른다.
def repo_regressions(root: Path) -> list[str]:
    """H9 — 저장소 단위 검사가 «기준선보다 늘었나» (SR-32 · [SDD_RM §3.10]<!--r376157824924-->).

    지금 보는 것은 `R3`(소스의 절 참조) 하나다. 그 검사에는 hook 경로가 «없었다» —
    `H2` 의 run_one 은 문서 단위만 부르고, `H8` 은 Project_Task 만 본다.

    🔴 참조가 죽는 순간은 `.md` 에서 «절을 옮길 때» 인데 그때 도는 것은 H2 다.
       그 사이를 메우는 것이 이 판정의 자리이며, H8 과 같은 논거다.
    """
    try:                                           # 검사기를 못 찾으면 관여하지 않는다
        sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
        import check_docs as C                     # noqa: PLC0415 — 경로 주입 뒤에야 보인다
    except Exception:
        return []
    if not (root / "documents").is_dir():
        return []
    try:
        C.bind_languages(root)                     # 문서 언어 — H8 과 같은 차례(Mac 회차 R1)
        found = C.split_held(root, C.check_source_refs(root))[0]
        base = C.load_baseline(root, "documents")
    except Exception:
        return []
    if base is None:
        return []                                  # 🔴 기준선이 «없다» 와 «0건» 은 다르다
    now: dict[str, int] = {}
    for f in found:
        now[f.code] = now.get(f.code, 0) + 1
    out = []
    for code, n in sorted(now.items()):
        was = int(base.get(code, 0))
        if n > was:
            out.append(f"{code} {was} → {n} (+{n - was})")
    return out


def mode_stop(g: dict, payload: dict, all_paths: list[str] | None = None,
              transcript: Path | None = None) -> int:
    """`Stop` 시점의 판정 «여섯» 을 담는다 — H3(문서 검토) · H7(배치 이행) · H13(작업 시작 이행) ·
       H8(마감 규격) · H9(저장소 단위) · H11(닫힌 시점 등재).

    🔴 문턱이 «저마다 다르다». H3 은 문서 아닌 편집이 있어야 돌지만, H7 은 문서만 고친
       턴에도 돌아야 한다 — 폴더의 첫 문서는 문서 작업이라 H3 의 문턱을 영영 넘지 않는다.
       실제로 2026-08-08 세션이 그랬다: 문서만 고쳐 H3 은 한 번도 안 떴고,
       그 사이 환기를 건너뛴 것을 아무도 짚지 않았다. 그래서 «독립» 으로 둔다.
    """
    if harness.reentered(payload):
        return 0                                   # 이미 한 번 말했다. 되풀이하지 않는다
    # 🔴 바로 찍지 «않고» 모은다 — 되먹임 «꼴» 이 harness 마다 다르다([SDD_RM §18.3]<!--r684526218737-->).
    #    Claude 는 stderr+exit 2 이고 Codex 는 stdout JSON 이다. 그 갈래는 어댑터가 안다.
    _lines: list[str] = []
    say = _lines.append
    said = False

    # H3 — 문서 아닌 편집이 문턱을 넘었나 («이 턴»)
    #    🔴 「문서를 하나라도 고쳤으면 침묵」은 조건이 아니다(2026-08-03 개정) —
    #       SDD 를 고쳤다고 Guide/install.md 검토가 끝난 것은 아니기 때문이다.
    n = len(g["other"])
    if n >= MIN_NONDOC_EDITS:
        said = True
        say(_m("H3.head", count=n))
        say(_m("H3.not_machine"))
        # 🔴 «찾는 방법» 은 준다 (2026-08-08 · SR-36). 실측에서 이 알림이 90회 발화하는 동안
        #    doc-trace 호출은 1회였다 — 이름이 없어 «떠오를 수가 없었다».
        #    이것은 SR-28 을 넘지 않는다: 주는 것은 «절차» 이지 «어느 문서» 가 아니다.
        say(_m("H3.procedure"))
        say(_m("H3.nothing_ok"))
        # SR-33 — 순서는 «세션 전체» 로 본다. 어긋났으면 한 줄만 덧붙인다([SDD_RM §3.3]<!--r164206202099-->)
        if all_paths and missing_upfront_doc(all_paths):
            # 🔴 「시작했다」로 쓰지 않는다 — 순서를 버렸으므로 그 낱말은 이제 사실이 아니다
            say(_m("H3.no_upfront_doc"))

    # H7 — 폴더의 첫 문서 환기를 받고 skill 을 부르지 않았나 (« 세션 전체»)
    if transcript is not None:
        left = unfollowed_placement(transcript)
        if left:
            said = True
            head = ", ".join(left[:3]) + (" " + _m("H7.and_more") if len(left) > 3 else "")
            say(f"{H7_HEAD} " + _m("H7.unfollowed", docs=head))
            say(_m("H7.scope"))
            say(_m("H7.in_place_ok"))

    # H13 — 작업 단위를 열고 doc-work 를 부르지 않았나 («세션 전체» · H3 문턱과 독립 · DD-RM-95)
    if transcript is not None:
        left13 = unfollowed_work_start(transcript)
        if left13:
            said = True
            head = ", ".join(left13[:3]) + (" " + _m("H13.and_more") if len(left13) > 3 else "")
            say(f"{H13_HEAD} " + _m("H13.not_followed", units=head))
            say(_m("H13.scope"))
            say(_m("H13.result_free"))

    # H8 — 마감 규격이 «기준선보다 늘었나» (« 세션 전체»)
    #    🔴 문턱은 «이 세션에 Project_Task 계열을 고쳤나» 다. 안 고쳤으면 볼 이유가 없다.
    by_root = by_repo(all_paths or [])
    touched = {r: [p for p in ps if rel_in(r, p).startswith(TASK_PREFIX)]
               for r, ps in by_root.items()}
    for root, ps in touched.items():
        if not ps:
            continue
        grew = queue_regressions(root)
        if grew:
            said = True
            say(_m("H8.head", grew=' · '.join(grew)))
            say(_m("H8.now_cheapest"))
            say(_m("H8.after_commit"))
            say(_m("H8.procedure"))
    # H9 — 저장소 단위 검사가 «기준선보다 늘었나» ([SDD_RM §3.10]<!--r376157824924-->)
    #    🔴 문턱은 «이 턴에 .md 를 고쳤나» 다. 소스 참조가 죽는 계기가 절 이동이기 때문이다.
    for root in (by_root if g["docs"] else {}):
        grew_repo = repo_regressions(root)
        if grew_repo:
            said = True
            say(_m("H9.head", grew=' · '.join(grew_repo)))
            say(_m("H9.now_cheapest"))
            say(_m("H9.list"))
    # H11 — 닫았는데 완료 등재가 없나 (SR-47 · [SDD_RM §3.13]<!--r768867648912--> · « 세션 전체»)
    #    🔴 문턱이 H8 과 «독립» 이다 — 저쪽은 「Project_Task 를 고쳤나」라
    #       등재를 안 하면 애초에 돌지 않는다. 잡아야 할 쪽에서 침묵하는 것이 신설 근거다.
    for root, ps in (by_root.items() if (all_paths and transcript is not None) else []):
        gone = unregistered_closures(root, ps)
        if gone and not (_said_before(transcript, H11_HEAD) or _said_before(transcript, H11_HEAD_OLD)):
            said = True
            head = " · ".join(gone[:3]) + (" " + _m("H7.and_more") if len(gone) > 3 else "")
            say(f"{H11_HEAD} " + _m("H11.no_entry", docs=head))
            say(_m("H11.gone"))
            say(_m("H11.procedure"))
            say(_m("H11.not_done_yet"))

    # 🔴 기록을 다 못 읽었으면 그 사실을 남긴다 (Phase 150) — «조용한 실패» 를 없앤다.
    #    H3 은 «이 턴» 범위라 tail 로 완전하지만, H7 은 «세션 전체» 라 부분 판정이 된다.
    #    🔴 조용한 턴은 깨뜨리지 않는다 — 이미 말하는 김에 덧붙인다. 60MB 초과 세션에서
    #       매 턴 뜨면 그것이 곧 소음이고, 소음이 되면 통째로 무시된다([체계 §5.6.3]<!--r384691331686-->).
    if said and transcript is not None and is_truncated(transcript):
        say(_m("session.truncated_partial"))

    # 되먹임 — 턴을 끝내지 않고 판단하게 한다.
    # 🔴 Codex 는 «말하지 않을 때도» 유효 JSON 을 내야 한다 — `silent()` 가 그 자리다.
    h = harness.which(payload)
    if said:
        return harness.feedback(chr(10).join(_lines), block=True, harness=h, payload=payload)
    return harness.silent(harness=h, payload=payload)


def mode_end(g: dict, today: str | None = None, truncated: bool = False) -> None:
    """H4 — 세션을 닫을 때 handoff 가 필요한가 ([체계 §2.4]<!--r531007037728--> (2)).

    today 는 «시험이 날짜를 고정하기 위한» 인자다. 실행 시에는 넘기지 않는다.

    🔴 «두 열» 을 다 제시한다 (2026-08-04 정정). 종전에는 「쓴다」 쪽만 옮겨 적어
       *"미완료가 남았으니 무조건 써야 한다"* 로 읽혔다 — 정본은 그렇지 않다.
       «미완료» 는 거의 늘 남으므로 왼쪽만 보면 handoff 가 «항상 필요» 해지고,
       그러면 [체계 §2.4]<!--r531007037728--> 가 *"필요할 때만 쓴다"* 로 절을 시작한 뜻이 사라진다.
       정본에서 옮겨 적을 때 «그럼에도 안 하는 조건» 을 빠뜨리면 판정이 한쪽으로 기운다.
    """
    n_doc, n_other, n_ho = len(g["docs"]), len(g["other"]), len(g["handoff"])
    if truncated:
        # 🔴 세션당 «한 번» 도는 자리라 조건을 걸지 않는다 — 여기서 안 알리면
        #    「편집이 없었다」와 「못 읽었다」가 구별되지 않는다(Phase 150).
        print(_m("session.truncated"))
    if not (n_doc or n_other or n_ho):
        return                                     # 아무것도 안 고쳤다 — 물을 것이 없다
    print(_m("session.edits", docs=n_doc, other=n_other, handoff=n_ho))
    if n_ho:
        if handoff_is_new(g["handoff"], today or _dt.date.today().isoformat()):
            print(_m("session.handoff_new"))
            return
        for key in ("handoff_updated", "handoff_continued", "handoff_other_work",
                    "handoff_promote", "handoff_cannot_close"):
            print(_m("session." + key))
        return
    for key in ("handoff_compare", "handoff_write_when", "handoff_skip_when", "handoff_right_wins",
                "handoff_unfinished", "handoff_none_empty"):
        print(_m("session." + key))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=("stop", "end"), required=True)
    args = ap.parse_args()

    raw = "" if sys.stdin.isatty() else sys.stdin.read()
    try:
        payload = json.loads(raw) if raw.strip() else {}
    except Exception:
        return 0
    tp = harness.transcript_path(payload)
    if not tp:
        return 0
    try:                                           # 표시 언어 — 그 project 루트의 차례([DD-RM-88]<!--r640568254027-->)
        if DL is not None:
            DL.bind(Path(harness.project_root(payload) or os.getcwd()))
    except Exception:
        pass

    # 🔴 범위가 모드마다 다르다 — H3 발화는 «이 턴», H4 와 순서 판정은 «이 세션»
    #    ([SDD_RM §3.4]<!--r656240867854--> 「반복」 · [SDD_RM §3.3]<!--r164206202099--> 「보는 범위」)
    h = harness.which(payload)
    # 🔴 문서 체계 밖이면 아무것도 하지 않는다([DD-RM-68]<!--r529845604762--> · [SR-194]).
    #    판정할 루트는 «고친 파일» 에서 찾는다 — 한 세션이 체계 안팎을 함께 고칠 수 있어 파일마다 가른다.
    here_marked = harness.doc_system_root(harness.project_root(payload) or os.getcwd()) is not None
    marked = lambda ps: [p for p in ps if harness.doc_system_root(p) is not None]  # noqa: E731
    paths, state = harness.edits(Path(tp), harness=h, claude_reader=edited_paths,
                                 since_last_user=(args.mode == "stop"))
    if state != harness.OK and not here_marked:
        return 0
    paths = marked(paths)
    if state == harness.OK and not paths and not here_marked:
        return 0
    if state != harness.OK:
        # 🔴 «못 읽었다» 를 «편집이 없었다» 로 삼키지 않는다([SDD_RM §18.4.1]<!--r309114811332-->).
        #    삼키면 그 harness 에서 감시가 «조용히» 꺼진다 — [SR-45] 가 막는 자리다.
        return harness.feedback(
            _m("session.harness_unread"),
            block=False, harness=h, payload=payload)
    g = classify(paths)
    if args.mode == "stop":
        # 🔴 H7 은 기록을 «직접» 읽는다 — 편집 경로가 아니라 hook 출력과 skill 호출을 보기 때문이다
        return mode_stop(g, payload, marked(edited_paths(Path(tp))), Path(tp))   # 0(침묵) 또는 2(되먹임)
    mode_end(g, truncated=is_truncated(Path(tp)))
    return 0                                       # H4 는 늘 알림형이다


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:                          # 🔴 세션 마무리를 어떤 이유로도 막지 않는다
        print(_m("session.hook_failed", error=e), file=sys.stderr)
        sys.exit(0)
