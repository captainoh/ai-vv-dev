#!/usr/bin/env python
"""표면 후보 규칙 — 「이 항목의 위반이라면 이런 표기가 있다」를 미리 뽑는다.

설계: [SDD_RM §1]<!--r199595199472-->(범주 `D`) · [SDD_RM §3.11]<!--r286005509756--> · [SDD_RM §3.11.1]<!--r507957193423--> — `documents/SDD/020_SDD_rule_monitoring/`

무엇을 하나
  바뀐 사슬 문서에서 항목별 «후보 줄» 을 낸다. 외부 검토자가 답한 좌표를
  이 집합과 맞대어 **표시**한다 — 🔴 기각하지 않는다(`ADR-0021`).
  정규식이 못 본 것을 보게 하려고 부른 것이라, 기각하면 부른 이유가 사라진다.

🔴 모든 항목에 후보가 있지는 않다
  「버린 대안이 남았나」·「설계가 요구로 들어왔나」·「요구끼리 겹치나」는
  위반에 표기가 없어 정규식이 후보를 못 만든다. 그 항목은 키를 두지 않는다 —
  **없는 것을 있는 척하면 「대조 통과」가 두 가지 뜻을 갖는다.**

층은 «경로» 가 정한다 — `type` 은 문서 종류이지 층이 아니다([SDD_RM §3.11.1]<!--r507957193423-->).
  실측(2026-08-25): `documents/SDD/` 20개 중 `type: sdd` 는 5개뿐이고 13개가 `rule_file` 이다.
"""
from __future__ import annotations

import re

# ── 축별 정규식 ──────────────────────────────────────────────────
# 🔴 「지금」을 «조사 없이» 도 문다 (2026-08-26) — 종전에는 `지금은`·`지금까지` 만 보아
#    *"**지금** 부여된 것은 …"* 을 놓쳤다(검토자가 실동작에서 짚었다).
#    두 옛 낱말은 `지금` 에 포함되므로 **지웠다** — 남기면 두 벌이 된다.
#    실측(2026-08-26): C2 후보 363 → 405.
# 🔴 «과거» 낱말을 뺐다 (2026-08-28 · `Q-160`) — 「종전에는」·「이전에는」이다.
#    340차가 고친 `doc-* §7` 이 **과거 서술을 「낡지 않는다」로 못 박았다** —
#    *"종전에는 …"* 은 대상이 바뀌어도 참이라 물을 자리가 아니다.
#    남겨 두면 **규칙과 기계가 다른 말을 한다.**
#    실측(2026-08-28 · 박은 자): C2 후보 **740 → 728** · 상한까지 여유 **18 → 31줄**.
#    세는 규칙은 `scripts/measure/count_c2_volume.py` 가 갖는다.
#    🔴 값은 부피가 아니라 «같은 말을 하는 것» 에 있다.
# 🔴 «여전히» 를 넣었다 (2026-08-28 · `Q-160`) — 검토자가 `000_SyRS_ai_agent_skills.md` L17 을 「후보 밖」으로 짚었다.
#    census 에서 때 부사 열여섯을 전수로 셌고 **표본을 읽어 하나만 남겼다** —
#    「이미」(78)·「막」(53)은 상한을 넘고, 「곧」·「새로」·「이번」·「방금」은 실물이
#    *"곧 우회된다"* · *"이번에 바뀐"* 처럼 **때를 말하지 않는다**(줄 수로는 통과했다).
#    실측(2026-08-28 · 박은 자): C2 후보 **728 → 745** · 9.59% → **9.81%**(상한 10% 안).
# 🔴 «이미» 를 넣었다 (2026-09-08 · `Q-214`) — 검토자가 «후보 밖» 으로 **두 회차**에 걸쳐
#    `140_path_integrity.md` 의 여덟 줄을 짚었다. 전부 «이미 있다/낸다/본다» 꼴의
#    **코드 상태 관측** 이었다.
#    🔴 «낱말 전부» 로 넣지 않았다 — 2026-08-28 census 가 「이미」(78)를 «상한을 넘는다» 로
#    뺐고, 오늘 재니 낱말 전부는 **+133 → 10.78%(상한 밖)** 다.
#    «이미 + 서술어» 로 좁힌 근거는 실물이다 — 짚힌 여덟 줄이 모두 그 꼴이고,
#    *"이미 있는 폴더"* 처럼 **때를 말하지 않는** 「이미」가 나머지를 차지한다.
TIME = re.compile(r"지금|현재|아직|이제|최근|여전히|20\d\d-\d\d-\d\d"
                  r"|이미\s+\S{0,6}(?:있다|있었|없다|없었|한다|했|낸다|냈|본다|봤"
                  r"|푼다|풀었|쓴다|썼|간다|갔|된다|됐)")
HEADDATE = re.compile(r"^#{2,6}\s.*20\d\d-\d\d-\d\d")
QUEUE = re.compile(r"예정\s*\d+")

# 🔴 «검사 코드» 를 넣은 것이 2026-08-25 의 넓히기다 (4단 실측).
#    `검사 L2` 인용이 하위층(구현) 식별자인데 ID 계열만 보고 놓쳤다.
# 🔴 `Phase N` 을 2026-08-26 에 넣었다 — 검토자가 **세 번 연속** 「후보 밖」으로
#    같은 줄을 짚었다(`tag_tool_design` L21·88·133). `Phase` 는 «구현 층» 식별자인데
#    ID 계열도 검사 코드도 아니라 어느 재료에도 안 걸렸다.
#    🔴 **후보 대조는 «표시» 라 오탐이 경고가 되지 않는다** — 지시형인지 역사 서술인지는
#       읽는 주체가 가른다([SR-28]). 그래서 「예정 N」 때와 판정이 갈린다.
#    실측(2026-08-26): 후보 136 → 152 · 7문서. 소급은 하지 않는다.
CHECK_CODE = re.compile(r"검사\s+[EFWLRD]\d+|hook\s+`?H\d+|`?Phase\s+\d+")
# 🔴 «폴더 접두» 요구를 2026-08-26 에 뗐다 (Q-128) — 종전 `PATH` 는 접두를 요구해
#    **`check_docs.py` 처럼 접두 없이 적은 이름**을 못 봤다.
#    검토자가 `rule_monitoring_design` L36~L38(이행표의 「이행물」 칸)을 「후보 밖」으로 짚었다.
#    🔴 **278차의 `tests/` 넓히기가 반쪽이었던 이유가 이것이다** — `tests/` 만 적힌 줄(L49)은
#       파일 이름이 없어 여전히 안 걸린다. 접두 «목록» 은 계속 새는 자리다.
#    옛 `PATH` 는 **지웠다** — 실측에서 그것만 잡는 줄이 **0** 이라 두 벌이 된다(274차와 같은 판단).
#    실측(2026-08-26): C1 후보 178 → 268 · 검토자 좌표 재현율 50% → 80%. 소급은 하지 않는다.
SCRIPT_FILE = re.compile(r"[\w.-]+\.(py|ps1)\b")
# 🔴 SDD 층에서는 코드 · 시험 «파일» 이 하위층이 아니다 (2026-10-28 · Q-322) — 체계 v8.254 의
#    «SDD 칸 갈래» 가 코드 자리와 시험 파일 경로를 허용했다. 그 층에서 막는 것은 하위층 «문서» 경로와
#    시험 ID 다. 그래서 SDD 의 `C1` 후보는 파일 이름 대신 이 경로를 본다(OCD · SyRS 는 그대로 파일 이름).
#    실측(2026-10-28 · 답변 로그): SDD `C1` 지적 10회차 중 7회차가 코드 · 시험 파일, 3회차가 이 꼴이었다.
LOWER_DOC = re.compile(r"(?<![\w-])(?:\.\./)*(?:Implementation|Integration_Test)/")

# 🔴 «수치» 를 2026-08-26 에 넣었다 (Q-122) — 검토자가 «날짜 없는 실측 수치» 를 되풀이 짚는데
#    `TIME` 은 «낱말» 만 본다. 관측이 문서 «둘» 에서 쌓여 한 문서의 버릇이 아님이 드러났다.
#    🔴 **단위를 요구한다** — 숫자만 보면 절 번호·판 번호까지 딸려 와 후보가 부푼다.
#    🔴 **날짜로 가르지 않는다** — `TIME` 이 ISO 날짜를 이미 물어 **합집합이 같다**(실측 689 = 689).
#       항목이 적어 둔 「날짜 없는 것만」 갈래는 그래서 효과가 0 이다.
#    실측(2026-08-26): C2 후보 517 → 689(본문 줄의 7.1% → 9.5%) · 재현율 33% → 97%.
MEASURE_NUM = re.compile(r"[0-9][0-9,]*\s*(건|개|곳|줄|자|%|배|초|분|ms)")

# 🔴 «분수·비» 를 2026-08-26 에 넣었다 (Q-132 · 293차) — 「3 / 10」 꼴이다.
#    단위가 없어 `MEASURE_NUM` 이 못 봤다. 검토자가 `skill_layer_design` L83 을 「후보 밖」으로 짚었다.
#    실측: C2 후보 **+2** (9.6% → 9.6%) — 거의 공짜다.
#    🔴 «한글 수사» 는 그때 «넣지 않았다» — 변종 셋을 다 재도 부피 상한 10% 를 못 맞췄다.
#       전부 +591(17.6%) · 볼드 안만 +229(12.7%) · 단정 서술어와 결합 +143(11.5%).
#       가장 좁은 것조차 넘고, 그것은 표본 하나(L72)를 놓친다.
#       🔴 **2026-09-11 에 «축을 바꿔» 들였다** — 아래 `HANGUL_COUNT` 가 그것이다.
#    🔴 상한을 올리지 «않은» 근거 — 이 항목 자신이 「후보 밖」 신호의 산물이다(여섯 번째).
#       부피를 키우면 그 신호가 죽고, 그러면 «다음 빈자리를 찾을 길» 이 사라진다.
#    🔴 「N 대 M」 은 «안 넣었다» — 실물이 0줄이다. 상상으로 미리 넣지 않는다.
#    세는 규칙: `scripts/measure/count_unitless.py`
#    🔴 그 계측기가 `\b` 를 «안» 쓴다 — 한글에는 낱말 경계가 서지 않아 절반만 세어진다.
FRACTION = re.compile(r"\d+\s*/\s*\d+")

# 🔴 «한글 수사» 를 2026-09-11 에 넣었다 (Q-239) — 「hook 다섯」처럼 개수를 한글로 적은 자리다.
#    계기: 2026-09-10 에 검토자가 「후보 밖」으로 짚었고 **실제 결함이었다** —
#    「hook 다섯」이 낡아 실제 열하나였는데, 고치며 숫자만 갱신하고
#    **애초에 적으면 안 되는 자리**라는 것을 못 봤다(작업 원칙 WP-21).
#
#    🔴 «축이 바뀌었다» — 2026-08-26 에 기각된 셋은 전부 「수사가 있나」를 물어 상한을 넘었다.
#       이것은 **「세는 «대상» 이 시스템 재고인가」** 를 묻는다. `hook`·검사 코드는
#       그 문서 «밖» 에 실물이 살아 **세면 낡지만**, 「함정 다섯」·「걸음 일곱」은
#       그 문서가 스스로 열거하므로 낡지 않는다.
#    🔴 «「N 의」 를 뺀다» — 「hook 하나의 동작」은 개수가 아니라 **단수 지시**다.
#       이 한 조각이 오탐 표본 하나를 통째로 지웠다.
#    🔴 «낱말 경계 표기를 안 쓴다» — 한글에는 그 경계가 서지 않아 절반만 세어진다.
#    실측(2026-09-11): C2 후보 **+22** → 9.07%(상한 10% 안) · 재현 3/4 · 오탐 0/4.
#       놓치는 하나는 「부르는 쪽이 «둘»」 — 「쪽」은 재고가 아니다. 넓히면 상한을 넘는다.
#    🔴 상한은 **그대로 둔다** — 올리면 「후보 밖」 신호가 죽는다(위 Q-132 주석과 같은 근거).
#    세는 규칙: `scripts/measure/count_unitless.py`
HANGUL_COUNT = re.compile(
    r"(hook|검사 코드|검사기|요구|시험|생성기|skill|단계|규칙)"
    r"\s*(?:은|는|이|가)?\s*"
    r"(하나|둘|셋|넷|다섯|여섯|일곱|여덟|아홉|열하나|열둘|열|스물|서른|마흔|쉰|예순|일흔|여든|아흔)"
    r"(?!의)")

#   층마다 «아래» 가 다르다 — 자기 층 ID 는 혼입이 아니다.
LOWER = {
    "MRS":  re.compile(r"\b(OC|SR|DD|IT)-\d"),   # 체계 v8.264 — 사슬의 꼭대기라 아래가 넷이다
    "OCD":  re.compile(r"\b(SR|DD|IT)-\d"),
    "SyRS": re.compile(r"\b(DD|IT)-\d"),
    "SDD":  re.compile(r"\bIT-\d"),
}


# ── 문법 셋 — [체계 §4.2.1]<!--r405384134579--> · [체계 §4.3.2]<!--r659516901937--> · [체계 §4.3.3]<!--r489388981619--> (2026-08-25) ──
#   🔴 «좁히는» 규칙이다. 넓히면 오탐이 늘어 검사가 죽는다(ADR-0021).
FLOW = re.compile(r"^\d+\.\s")                      # 번호 매긴 흐름
import struct_words as SW  # noqa: E402 — 줄머리 낱말은 낱말표가 갖는다(DD-RM-91 · SR-231)
PREMISE = re.compile(r"^\*\*" + SW.alt_any("line.scenario.precondition", "line.scenario.when_off") + r"\*\*")   # 전제 · 어긋날 때
HEADING = re.compile(r"^#{2,6}\s")
#   흐름 줄도 «갈래·기준» 을 안으면 그 줄이 위반이다 ([체계 §4.2.1]<!--r405384134579-->).
CRIT = re.compile(r"[,·]|이면|경우|이내|이상|이하|아니면|둘 다|각각")

MEASURE = re.compile(r"\d.*(≤|<|>|=|이하|이상|미만|초과|건|ms|초|분|%|배|자)")
REPRO = re.compile(r"(면|시|때)\s")
LINKED = re.compile(r"\]\(")
VAGUE = re.compile(r"적절히|잘\s|충분히|가능한\s한|되도록")
TEST_ID = re.compile(r"\bIT-\d")
WORD = re.compile(r"[가-힣]{2,}")
SR_ROW = re.compile(r"\bSR-(\d+)")
# 🔴 아래 둘은 `Y3` 회수(2026-09-10)로 «쓰이지 않는다» — 지우지 않고 남긴다.
#    되살릴 때 그때의 값을 알아야 하고, 값이 사라지면 무엇이 바뀌었는지 못 잰다.
BAND = 10          # 대역 폭 — 「대역이 주제를 지킨다」([체계 §4.3.3]<!--r489388981619-->)
SHARE = 3          # 낱말을 이만큼 나눠 가지면 겹쳐 «보인다»


def _cells(line: str) -> list[str]:
    return [c.replace("*", "").strip() for c in line.strip().strip("|").split("|")]


def live_lines(text: str) -> list[tuple[int, str]]:
    """본문 줄만 — frontmatter · 코드 펜스 · 변경이력 구역을 뺀다."""
    out: list[tuple[int, str]] = []
    fm = fence = inch = False
    for i, raw in enumerate(text.splitlines(), 1):
        line = raw.rstrip()
        if i == 1 and line.strip() == "---":
            fm = True
            continue
        if fm:
            if line.strip() == "---":
                fm = False
            continue
        if line.lstrip().startswith("```"):
            fence = not fence
            continue
        if fence:
            continue
        # 여는 쪽은 «##» 이하 — 문서 제목은 구역을 열지 않는다(2026-12-03 · Q-549) · 닫는 쪽은 H1 에서도 닫힌다
        if re.match(r"^#{2,3}\s*(변경\s?이력|📝)", line):
            inch = True
        elif re.match(r"^#{1,3}\s", line):
            inch = False
        if inch:
            continue
        out.append((i, re.sub(r"<!--.*?-->", "", line)))
    return out


def sections(text: str) -> dict[str, tuple[int, int]]:
    """절 제목 → (시작, 끝). 하위 절을 «품는다» — 같거나 더 높은 수준에서 끝난다."""
    lines = live_lines(text)
    marks = [(i, len(re.match(r"^(#+)", l).group(1)), l.strip())
             for i, l in lines if re.match(r"^#{2,6}\s", l)]
    out: dict[str, tuple[int, int]] = {}
    last = lines[-1][0] if lines else 0
    for n, (i, lv, title) in enumerate(marks):
        end = last
        for j, lv2, _ in marks[n + 1:]:
            if lv2 <= lv:
                end = j - 1
                break
        out[title] = (i, end)
    return out


#: `Y1` — 요구에 «설계» 가 들어온 자리. 수단을 말하는 낱말로 좁힌다.
#: 🔴 **판정 자체는 사람이 한다** — 이것은 «그럴 만한 자리» 를 고르는 그물일 뿐이다.
MEANS_WORD = re.compile(r"junction|copy|merge-block|스크립트|정규식|파일로|경로로|"
                        r"방식은|로 구현|를 써서|알고리즘|자료구조")


def candidates(text: str, layer: str) -> dict[str, list[int]]:
    """항목별 후보 줄. 🔴 후보 규칙이 없는 항목은 키를 두지 않는다."""
    lines = live_lines(text)
    secs = sections(text)
    lower = LOWER[layer]

    def sec_lines(key: str) -> list[int]:
        for title, (a, b) in secs.items():
            if key in title:
                return [i for i, _ in lines if a <= i <= b]
        return []

    c: dict[str, list[int]] = {}
    lower_file = LOWER_DOC if layer == "SDD" else SCRIPT_FILE   # 🔴 SDD 는 «문서» 경로만 (Q-322)
    c["C1"] = sorted({i for i, l in lines
                      if lower.search(l) or CHECK_CODE.search(l) or lower_file.search(l)})
    c["C2"] = sorted({i for i, l in lines
                      if TIME.search(l) or HEADDATE.match(l.strip()) or QUEUE.search(l)
                      or MEASURE_NUM.search(l) or FRACTION.search(l)
                      or HANGUL_COUNT.search(l)})

    if layer == "SyRS":
        # 🔴 표 행 «전부» 가 아니라 «셋 중 아무것도 아닌 칸» 이다 ([체계 §4.3.2]<!--r659516901937-->).
        # 🔴 `Y1` — 요구에 «설계» 가 들어온 자리 (Q-145 · 2026-08-27).
        #    수단을 말하는 낱말이 있는 줄로 좁힌다. 요구 표 «전부» 를 후보로 두면
        #    어디를 짚어도 후보 안이 되어 후보가 없는 것과 같다.
        c["Y1"] = [i for i, l in lines if MEANS_WORD.search(l)]
        c["Y2"] = sorted({v for _, _, _, v, chk in _syrs_items(lines) if _y2_bad(chk)})
        # 🔴 `Y3` 는 후보를 두지 «않는다» (2026-09-10 회수 · 사용자 판정).
        #    겹침은 «뜻» 이라 글자로 못 잰다 — 사람·AI 가 문맥으로 판정한다.
        #    실측(2026-09-10 · SyRS 110건): 사람이 「~와 다르다」로 밝힌 24쌍을
        #    정답지로 삼으면 **정밀도 4% · 재현율 29%** 였고, 겹침을 만든 낱말
        #    1위가 「않는다」 2위가 「다르다」 3위가 「저쪽은」 이었다 —
        #    🔴 «가르는 문장» 을 쓴 요구들이 그 낱말로 서로를 짚었다(자기부정).
        #    사람 쌍 24 중 17 이 «대역 밖» 이라 대역 제한도 재현율을 깎았다.
        #    되살리려면 «낱말» 이 아닌 축이 필요하다 — 경위는 Phase 28.
        c["Y4"] = sec_lines("미작성")
        c["Y5"] = [i for i, l in lines if "충족" in "".join(
            t for t, (a, b) in secs.items() if a <= i <= b) and any(ch.isdigit() for ch in l)]
    if layer == "OCD":
        # 🔴 절 «전체» 가 아니라 «넷이 아닌 줄» 이다 ([체계 §4.2.1]<!--r405384134579--> · 2026-08-25).
        #    종전에는 229줄이라 어디를 짚어도 되었고 좌표 일치가 0.25 였다.
        scene = sec_lines("운용 시나리오") or sec_lines("시나리오")
        text_of = {i: l for i, l in lines}
        def _o1(i: int) -> bool:
            t = text_of[i].strip()
            if not t or HEADING.match(t) or PREMISE.match(t):
                return False
            if FLOW.match(t):
                return "—" in t and bool(CRIT.search(t))
            return True

        c["O1"] = [i for i in scene if _o1(i)]
        c["O2"] = sec_lines("운용 범위")
        # 🔴 물음이 「역할 절 «밖» 에 있나」다 — 후보도 «밖» 이어야 한다 (2026-08-25 뒤집기).
        role = set(sec_lines("사용자 역할") or sec_lines("역할"))
        c["O3"] = [i for i, l in lines if i not in role and l.startswith("|")]

    return {k: v for k, v in c.items() if v}


# ── `SyRS` 요구 한 건 — 표 행과 «소제목» 을 둘 다 받는다 (체계 v8.193) ──────
#   🔴 이 helper 를 안 두면 소제목으로 옮긴 저장소에서 `Y2`·`Y3` 후보가 «0» 이 된다.
#      오류가 아니라 침묵이라, 검토자만 보고 기계는 눈이 먼 채로 돈다.
#      실제로 그렇게 됐다(2026-09-09) — `check_docs.py` 의 파서 셋은 고치고 이쪽을 놓쳤다.
#   🔴 표 갈래를 회수하지 «않는다» — 따르는 저장소가 아직 표 꼴이다.
ITEM_HEAD = re.compile(r"^#{3,4}\s+(?:~~)?\*{0,2}(SR-(\d+))")
# 줄머리 낱말은 낱말표가 갖는다(DD-RM-91 · SR-231) — 어느 언어로 적었든 받는다
REQ_LABEL = re.compile(r"^\*\*" + SW.alt_any("line.requirement.requirement") + r"\*\*")
VER_LABEL = re.compile(r"^\*\*" + SW.alt_any("line.requirement.verification", "line.requirement.rationale") + r"\*\*")


def _syrs_items(lines: list[tuple[int, str]]) -> list[tuple]:
    """요구 한 건 — `(닻 줄, 번호, 요구 글, 검증 줄, 검증 글)`.

    🔴 라벨 «다음 줄» 들도 그 칸에 담는다 — 표 셀이 `<br>` 로 품던 문단이
       소제목에서는 별개 줄이 된다. 첫 줄만 담으면 `Y3` 의 낱말 집합이 얕아져
       이행 전후로 값이 갈린다(실측: 74 → 68).
    """
    out: list[list] = []
    cur: list | None = None
    slot: int | None = None
    for i, l in lines:
        m = ITEM_HEAD.match(l)
        if m:
            if cur is not None:
                out.append(cur)
            cur, slot = [i, int(m.group(2)), "", i, ""], None
            continue
        if cur is None:
            continue
        if REQ_LABEL.match(l):
            slot = 2
        elif VER_LABEL.match(l):
            slot, cur[3] = 4, i
        elif l.startswith("#"):          # 다른 제목 — 이 항목 밖이다
            slot = None
        if slot is not None:
            cur[slot] += " " + l
    if cur is not None:
        out.append(cur)
    for i, l in lines:                   # 표 꼴 — 아직 그렇게 적은 저장소가 있다
        if not l.startswith("|") or l.count("|") < 3:
            continue
        cells = _cells(l)
        m = SR_ROW.search(cells[0]) if cells else None
        if not m or len(cells) < 2:
            continue
        out.append([i, int(m.group(1)), cells[1], i, cells[-1] if len(cells) > 2 else ""])
    return [tuple(x) for x in out]


def _y2_bad(check: str) -> bool:
    """검증이 «측정값 · 재현 절차 · 분석 링크» 셋 중 아무것도 아닌가."""
    check = check.strip()
    if not check or check == "—":
        return True
    if VAGUE.search(check) or TEST_ID.search(check):
        return True
    return not (MEASURE.search(check) or REPRO.search(check) or LINKED.search(check))
