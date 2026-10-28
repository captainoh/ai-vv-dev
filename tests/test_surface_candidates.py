# -*- coding: utf-8 -*-
"""표면 후보 규칙 — 4단이 실물로 잡은 결함 둘을 지킨다 (2026-08-25).

🔴 이 시험이 지키는 것은 «넓힌 것» 과 «뒤집은 것» 이다.

  C1  하위층 혼입 — 4단에서 `검사 L2` 인용(L112)을 후보가 못 봤다.
      정규식이 `SR-`·`DD-`·`IT-` 만 보고 «검사 코드» 를 빼먹었기 때문이다.
      좁히면 조용히 놓치고, 넓히면 남의 층까지 잡는다 — 둘 다 지킨다.

  O3  역할 배치 — 물음이 *"역할 절 «밖» 에 있나"* 인데 후보를 «안» 으로 줬다.
      논리가 뒤집혀 있어서 진짜 발견(시나리오 절의 역할 표)이 「후보 밖」으로 떨어졌다.

두 결함 다 «실물을 열어» 찾았다. 규칙만 짜고 수치를 안 봤으면 넷 다 남았다
(1단 둘 · 3단 둘 · 4단 둘 — 여섯 번 같은 모양이었다).
"""

from __future__ import annotations

import unittest

import helpers  # noqa: F401 — `scripts/` 를 sys.path 에 넣는다

from surface_candidates import candidates, sections, live_lines


DOC = """---
type: ocd
updated: 2026-08-25
---

# 시험용 문서

| 항목 | 내용 |
|------|------|
| **상위** | 없다 |

## 1. 사용자 역할

| 무엇을 정하나 | 누가 |
|---|---|
| 정책 | 사람 |

## 2. 운용 시나리오

### OC-0001 · 무언가

1. 사람이 한다
2. 지금은 그렇게 돈다

| 무엇을 할 것인가 | 사람 |
|---|---|
| 우선순위 | 사람 |

전제는 [체계 §5.9] · `검사 L2` 가 지킨다.
요구는 [SR-28] 이 갖는다.

## 변경이력

- **2026-08-01** — 지금은 이렇게 되어 있다.
"""


class TestLiveLines(unittest.TestCase):
    def test_frontmatter_excluded(self):
        """frontmatter 는 본문이 아니다 — 1단에서 `updated:` 가 후보로 잡혔다."""
        nums = [n for n, _ in live_lines(DOC)]
        self.assertNotIn(3, nums)          # updated: 줄

    def test_changelog_excluded(self):
        """변경이력의 날짜는 그때의 사실이라 위반이 아니다."""
        text = {n: l for n, l in live_lines(DOC)}
        self.assertFalse(any("2026-08-01" in l for l in text.values()))


class TestC1Widened(unittest.TestCase):
    """C1 — 검사 코드도 하위층 식별자다."""

    def test_catches_check_code(self):
        c = candidates(DOC, "OCD")
        text = {n: l for n, l in live_lines(DOC)}
        hit = [n for n in c["C1"] if "검사 L2" in text[n]]
        self.assertTrue(hit, "`검사 L2` 인용을 C1 후보가 잡아야 한다")

    def test_still_catches_sr_id(self):
        c = candidates(DOC, "OCD")
        text = {n: l for n, l in live_lines(DOC)}
        self.assertTrue([n for n in c["C1"] if "SR-28" in text[n]])

    def test_does_not_catch_own_layer(self):
        """SyRS 에서 `SR-` 은 자기 층이라 하위층 혼입이 아니다."""
        c = candidates(DOC.replace("type: ocd", "type: syrs"), "SyRS")
        text = {n: l for n, l in live_lines(DOC)}
        self.assertFalse([n for n in c["C1"] if "SR-28" in text.get(n, "")])


class TestO3Inverted(unittest.TestCase):
    """O3 — 물음이 「밖」이면 후보도 「밖」이어야 한다."""

    def test_candidate_is_outside_role_section(self):
        c = candidates(DOC, "OCD")
        sec = sections(DOC)
        lo, hi = next(v for k, v in sec.items() if "사용자 역할" in k)
        inside = [n for n in c["O3"] if lo <= n <= hi]
        self.assertFalse(inside, "역할 절 «안» 은 O3 후보가 아니다")

    def test_catches_role_table_in_scenario(self):
        """4단의 진짜 발견 — 시나리오 절 안의 역할 표."""
        c = candidates(DOC, "OCD")
        text = {n: l for n, l in live_lines(DOC)}
        hit = [n for n in c["O3"] if "무엇을 할 것인가" in text[n]]
        self.assertTrue(hit, "시나리오 절의 역할 표를 O3 후보가 잡아야 한다")


MATERIAL_DOC = """---
type: sdd
updated: 2026-08-26
---

# 시험용 설계

| 항목 | 내용 |
|------|------|
| **상위** | 없다 |

## 1. 이행표

| 요구 | 어디 | 이행물 |
|---|---|---|
| SR-30 문서 사이의 연쇄 | §4 | `check_change_contract.py` · 공통 규칙 |
| SR-17 회귀 점검 | §9 | `tests/` · `mutate.py` (2026-08-1x) |
| SR-99 아무것도 아닌 행 | §1 | 개념 이름만 적었다 |

## 2. 수치

경로는 그대로 두었다 — 바깥에서 이 경로를 문서 85곳·코드 54곳이 가리킨다.
절 사이 참조가 111건이다.
이 절은 §3.4 를 가리키고 판 번호는 v8.144 다.
아무 수치도 없는 문장이다.

## 변경이력

- **2026-08-26** — 문서 12곳을 고쳤다.
"""


class TestScriptFileMaterial(unittest.TestCase):
    """C1 — 폴더 접두가 없어도 스크립트 파일명은 하위층 인용이다 (Q-128).

    🔴 2026-10-28(Q-322)부터 **SyRS · OCD 층의 것**이다 — SDD 는 코드 파일을 가리켜도 된다(체계 v8.254).
       SDD 쪽은 아래 `TestSddLowerIsDocuments` 가 반대를 지킨다.
    """

    def _lines(self):
        c = candidates(MATERIAL_DOC, "SyRS")
        return c["C1"], {n: l for n, l in live_lines(MATERIAL_DOC)}

    def test_catches_bare_filename(self):
        """종전 `PATH` 가 못 보던 자리 — 접두 없는 `check_change_contract.py`."""
        c1, text = self._lines()
        hit = [n for n in c1 if "check_change_contract.py" in text.get(n, "")]
        self.assertTrue(hit, "접두 없는 파일명을 C1 후보가 잡아야 한다")

    def test_catches_filename_next_to_bare_folder(self):
        """278차의 `tests/` 넓히기가 반쪽이던 자리 — 폴더만 적히고 파일은 접두가 없다."""
        c1, text = self._lines()
        hit = [n for n in c1 if "mutate.py" in text.get(n, "")]
        self.assertTrue(hit, "`tests/` 옆의 접두 없는 파일명을 잡아야 한다")

    def test_does_not_catch_concept_only_row(self):
        c1, text = self._lines()
        hit = [n for n in c1 if "개념 이름만" in text.get(n, "")]
        self.assertFalse(hit, "파일명이 없는 행은 C1 후보가 아니다")


SDD_LOWER_DOC = """# 설계

| 무엇 | 어디 |
|---|---|
| 코드 자리 | `check_surface.py` 의 `resolve_layer` |
| 재는 시험 | `tests/test_surface_candidates.py` · `match_page_test.dart` |
| 설계 메모 | [메모](../Implementation/Match/call/feature_plan.md) |
| 회차 기록 | `Integration_Test/results/2026-10-01.md` |
| 시험 번호 | IT-12 가 잰다 |
"""


class TestSddLowerIsDocuments(unittest.TestCase):
    """SDD 의 C1 후보는 하위층 «문서» 경로와 시험 ID 다 — 코드 · 시험 «파일» 이 아니다 (2026-10-28 · Q-322).

    🔴 체계 v8.254 의 «SDD 칸 갈래» 가 코드 자리와 시험 파일 경로를 허용했다.
       종전 후보가 파일 이름을 짚어 검토자의 오탐이 «후보 안» 으로 그럴듯하게 보였다.
    """

    def _hits(self, layer):
        c = candidates(SDD_LOWER_DOC, layer)
        text = {n: l for n, l in live_lines(SDD_LOWER_DOC)}
        return {k for k in ("check_surface.py", "match_page_test.dart", "Implementation/",
                            "Integration_Test/", "IT-12")
                if any(k in text.get(n, "") for n in c["C1"])}

    def test_sdd_takes_document_paths_and_test_ids_only(self):
        self.assertEqual(self._hits("SDD"), {"Implementation/", "Integration_Test/", "IT-12"})

    def test_syrs_still_takes_script_files(self):
        """대조군 — SyRS 에서는 코드 파일 이름이 «어떻게» 로 내려온 하위층 내용이다."""
        self.assertIn("check_surface.py", self._hits("SyRS"))


class TestMeasureNumMaterial(unittest.TestCase):
    """C2 — 날짜 없는 실측 수치도 시점 표기다 (Q-122)."""

    def _lines(self):
        c = candidates(MATERIAL_DOC, "SDD")
        return c["C2"], {n: l for n, l in live_lines(MATERIAL_DOC)}

    def test_catches_count_without_date(self):
        c2, text = self._lines()
        hit = [n for n in c2 if "문서 85곳" in text.get(n, "")]
        self.assertTrue(hit, "날짜 없는 실측 수치를 C2 후보가 잡아야 한다")

    def test_catches_count_with_unit_geon(self):
        c2, text = self._lines()
        hit = [n for n in c2 if "111건" in text.get(n, "")]
        self.assertTrue(hit, "「N건」을 C2 후보가 잡아야 한다")

    def test_does_not_catch_section_or_version_number(self):
        """🔴 단위를 요구하는 근거 — 절 번호·판 번호는 수치가 아니다."""
        c2, text = self._lines()
        hit = [n for n in c2 if "판 번호는" in text.get(n, "")]
        self.assertFalse(hit, "절 번호·판 번호는 C2 후보가 아니다")

    def test_changelog_section_still_excluded(self):
        """변경이력 구역의 수치는 그때의 사실이라 후보가 아니다."""
        c2, text = self._lines()
        hit = [n for n in c2 if "문서 12곳" in text.get(n, "")]
        self.assertFalse(hit, "변경이력 구역은 본문이 아니다")

FRACTION_DOC = """---
type: sdd
updated: 2026-08-26
---

# 시험용 설계

| 항목 | 내용 |
|------|------|
| **상위** | 없다 |

## 1. 수치

실측에서 배너는 3 / 10, 용어 요약표는 7 / 10 이다.
부속 셋은 다섯 스킬만 갖는다.
그러므로 분모는 열이 아니라 아홉이다.
이 절은 3.4 를 가리키고 판 번호는 v8.146 이다.
"""


class TestFractionMaterial(unittest.TestCase):
    """C2 — 단위 없는 «분수·비» 도 시점 표기다 (Q-132)."""

    def _lines(self):
        c = candidates(FRACTION_DOC, "SDD")
        return c["C2"], {n: l for n, l in live_lines(FRACTION_DOC)}

    def test_catches_slash_fraction(self):
        c2, text = self._lines()
        hit = [n for n in c2 if "3 / 10" in text.get(n, "")]
        self.assertTrue(hit, "「3 / 10」을 C2 후보가 잡아야 한다")

    def test_catches_fraction_in_table(self):
        c2, text = self._lines()
        hit = [n for n in c2 if "7 / 10" in text.get(n, "")]
        self.assertTrue(hit, "한 줄에 분수가 둘이어도 잡아야 한다")

    def test_does_not_catch_hangul_numeral(self):
        """🔴 «대상 없는» 한글 수사는 여전히 안 넣는다 — 부피 상한 10% 를 못 맞춘다.

        2026-09-11 에 `HANGUL_COUNT` 가 들어왔으나 그것은 «세는 대상이 시스템
        재고일 때» 만 본다(Q-239). 「부속 셋」의 「부속」은 재고가 아니다 —
        이 시험은 그 «좁힘» 이 살아 있는지를 지킨다.
        """
        c2, text = self._lines()
        hit = [n for n in c2 if "부속 셋은 다섯" in text.get(n, "")]
        self.assertFalse(hit, "대상 없는 한글 수사는 C2 후보가 아니다 (Q-132·Q-239)")

    def test_does_not_catch_section_or_version_number(self):
        """단위를 요구하는 근거 — 절 번호·판 번호는 수치가 아니다."""
        c2, text = self._lines()
        hit = [n for n in c2 if "판 번호는" in text.get(n, "")]
        self.assertFalse(hit, "절 번호·판 번호는 C2 후보가 아니다")

class TestY1Candidates(unittest.TestCase):
    """`Y1` 후보 규칙 (`Q-145` · 2026-08-27).

    🔴 종전에는 이 항목이 후보가 «없어» 늘 「통과」였다 — 검토자가 엉뚱한 자리를
       짚어도 기계가 «그럴 만한 자리인가» 를 말할 수 없었다.

    🔴 `S1` 은 **폐기됐다**(2026-09-02 · `ADR-0033`) — 짝이던 시험도 함께 지웠다.
       정밀도가 세 회차 0 이었고, 후보 규칙(`ALT_WORD`)이 실측이 아니라 «역산» 이었다.
    """

    SYRS = ("---\ntype: syrs\nupdated: 2026-08-27\nstatus: draft\n---\n\n"
            "# 요구\n\n"
            "| SR-01 | 스킬을 배포한다 |\n"
            "| SR-02 | 배포 방식은 CLI 별로 다를 수 있다(junction·copy) |\n")

    def test_y1_picks_only_means_lines(self):
        c = candidates(self.SYRS, "SyRS")
        lines = self.SYRS.splitlines()
        picked = [lines[i - 1] for i in sorted(c.get("Y1", []))]
        self.assertTrue(any("junction" in l for l in picked), "수단 줄을 못 골랐다")
        self.assertFalse(any("스킬을 배포한다" in l for l in picked),
                         "약속만 적은 요구를 후보로 잡았다")

    def test_item_still_has_candidates(self):
        """🔴 이 시험이 막는 것 — 다시 후보가 사라지는 것."""
        self.assertIn("Y1", candidates(self.SYRS, "SyRS"))

    def test_sdd_no_longer_yields_s1(self):
        """🔴 `S1` 폐기가 되돌아오지 않는지 본다 (`ADR-0033` · 2026-09-02)."""
        sdd = ("---\ntype: sdd\nupdated: 2026-09-02\nstatus: draft\n---\n\n"
               "# 설계\n\n## 1. 설계 근거 — 고려한 대안\n\n"
               "| 대안 | 판정 |\n|---|---|\n| A 갈래마다 막는다 | 버린다 |\n")
        self.assertNotIn("S1", candidates(sdd, "SDD"))


HANGUL_DOC = """---
type: sdd
updated: 2026-09-11
---

# 시험용 설계

| 항목 | 내용 |
|------|------|
| **상위** | 없다 |

## 1. 재고를 센 자리

hook 열하나는 성질이 넷으로 갈린다.
그 층은 hook 다섯이 이룬다.
이 저장소의 검사 코드는 여든이다.

## 2. 세면 안 되는 자리

넷으로 갈린다 — 알림형 · 되먹임형 · 차단형 · 보류.
hook 하나의 동작을 알려면 그 파일 하나를 연다.
그 함정 다섯은 지어내지 않았다.
한 층을 건너뛰지 않는다.
"""


class TestHangulCountMaterial(unittest.TestCase):
    """`C2` — «시스템 재고» 를 한글 수사로 센 자리 (Q-239 · 2026-09-11).

    🔴 축이 「수사가 있나」가 아니라 **「세는 대상이 시스템 재고인가」** 다.
       2026-08-26 에 앞의 축으로 세 변종을 재 보고 전부 기각했다 — 부피 상한을 넘었다.
    """

    def _lines(self):
        c = candidates(HANGUL_DOC, "SDD")
        return c["C2"], {n: l for n, l in live_lines(HANGUL_DOC)}

    def _hit(self, frag):
        c2, text = self._lines()
        return [n for n in c2 if frag in text.get(n, "")]

    # ── 재현 — 실제로 낡았던 꼴이다 ──────────────────────────────

    def test_catches_stale_hook_count(self):
        """🔴 본 시험 — 2026-09-10 의 실사고다. 「hook 다섯」이 낡아 열하나였다."""
        self.assertTrue(self._hit("hook 다섯이 이룬다"), "「hook 다섯」을 잡아야 한다")

    def test_catches_updated_but_still_wrong(self):
        """숫자만 갱신한 것도 잡는다 — 애초에 적으면 안 되는 자리다(WP-21)."""
        self.assertTrue(self._hit("hook 열하나는"), "「hook 열하나」를 잡아야 한다")

    def test_catches_wide_numeral(self):
        """수사를 «아흔» 까지 넓혔다 — 종전 계측기는 스물에서 끊겼다."""
        self.assertTrue(self._hit("검사 코드는 여든"), "「검사 코드는 여든」을 잡아야 한다")

    # ── 오탐 — 넓히면 «어디를 짚어도 후보 안» 이 된다 ─────────────

    def test_silent_when_list_is_on_the_line(self):
        """세는 대상이 «그 줄에» 있으면 낡지 않는다."""
        self.assertFalse(self._hit("알림형 · 되먹임형"), "같은 줄의 목록은 후보가 아니다")

    def test_silent_on_singular_reference(self):
        """🔴 「hook 하나의 동작」은 개수가 아니라 «단수 지시» 다."""
        self.assertFalse(self._hit("hook 하나의 동작"), "「N 의」는 후보가 아니다")

    def test_silent_when_countee_is_doc_local(self):
        """「함정」은 그 문서가 스스로 열거한다 — 밖에 실물이 없다."""
        self.assertFalse(self._hit("함정 다섯은"), "문서가 여는 목록은 후보가 아니다")

    def test_silent_on_plain_prose(self):
        """대조군 — 수사가 없으면 조용하다."""
        self.assertFalse(self._hit("한 층을 건너뛰지"), "수사가 없으면 후보가 아니다")


if __name__ == "__main__":
    unittest.main()
