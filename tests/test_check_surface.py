# -*- coding: utf-8 -*-
"""표면 검사기 — 층·문서·절 판정과 증분·대조 (2026-08-25).

🔴 이 시험이 지키는 것 넷.

  층 판정   — «경로» 가 정한다. `type` 은 문서 종류이지 층이 아니다(SDD §3.11.1).
              실측(2026-08-19 스냅샷): `documents/SDD/` 20개 중 `type: sdd` 는 5개뿐이고 13개가 `rule_file`.
              `type` 으로 걸렀으면 감시 층 설계가 통째로 대상 밖이 된다.

  판정 단위 — 폴더가 된 문서의 조각은 «진입점» 을 따라 문서로 올라간다.
              파일 하나만 보면 「그 절이 없다」가 되어 **없는 위반을 짓는다**.

  증분      — 숨은 번호만 바뀐 줄은 다시 묻지 않는다. 닻을 심으면 전 파일이 «바뀐» 것이 된다.

  대조      — 후보 밖은 «표시» 이지 기각이 아니다(ADR-0021 §2.1).
              기각하면 정규식이 못 본 것이 전부 탈락해 부른 이유가 사라진다.
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

import helpers  # noqa: F401 — `scripts/` 를 sys.path 에 넣는다

from check_surface import (chain_docs, item_digest, mark_seen, new_lines,
                           resolve_document, resolve_layer, run_external,
                           section_coord, verify)

ROOT = Path(__file__).resolve().parent.parent


class TestResolve(unittest.TestCase):
    def test_layer_from_path(self):
        self.assertEqual(resolve_layer("documents/OCD/OCD.md"), "OCD")
        self.assertEqual(resolve_layer("documents/SyRS/SyRS.md"), "SyRS")
        self.assertEqual(resolve_layer("documents/SDD/rule_monitoring/02_overview.md"), "SDD")

    def test_non_chain_is_none(self):
        """사슬이 아닌 것은 건너뛴다 — 체계 규칙서도 사슬이 아니다."""
        self.assertIsNone(resolve_layer("documents/Works/x/work_task.md"))
        self.assertIsNone(resolve_layer("documents/documentation_system/04_format.md"))
        self.assertIsNone(resolve_layer("scripts/check_docs.py"))

    def test_type_excludes_inside_chain_folder(self):
        """🔴 사슬 폴더 «안» 이라도 변경이력·용어집은 사슬 문서가 아니다.

        층은 경로가 정하고 `type` 이 제외를 정한다(SDD §3.11.1).
        변경이력의 날짜는 «그때의 사실» 이라 시점 서술로 물으면 전량 오탐이다.
        """
        self.assertIsNone(resolve_layer("documents/SyRS/CHANGELOG.md", ROOT))
        self.assertEqual(resolve_layer("documents/SyRS/SyRS.md", ROOT), "SyRS")

    def test_chain_docs_excludes_changelog(self):
        docs = chain_docs(ROOT)
        self.assertTrue(docs)
        self.assertFalse([d for d in docs if d.endswith("CHANGELOG.md")])

    def test_folder_piece_resolves_to_entry(self):
        rel = "documents/SDD/rule_monitoring/02_overview.md"
        self.assertEqual(resolve_document(ROOT, rel),
                         "documents/SDD/rule_monitoring_design.md")

    def test_single_file_resolves_to_itself(self):
        rel = "documents/SyRS/SyRS.md"
        self.assertEqual(resolve_document(ROOT, rel), rel)

    def test_section_coordinate(self):
        rel = "documents/SDD/rule_monitoring/02_overview.md"
        self.assertEqual(section_coord(ROOT, rel), "SDD §2")


class TestIncremental(unittest.TestCase):
    def setUp(self):
        self.rel = "documents/OCD/OCD.md"
        self.digest = item_digest(ROOT, "OCD")

    def test_everything_new_when_state_empty(self):
        self.assertTrue(new_lines(ROOT, self.rel, {}))

    def test_nothing_new_after_marking(self):
        state: dict = {}
        mark_seen(ROOT, self.rel, state, self.digest)
        self.assertEqual(new_lines(ROOT, self.rel, state, self.digest), [])

    def test_rule_change_makes_everything_new(self):
        """🔴 항목이 늘면 안 바뀐 문서도 다시 봐야 한다.

        `Stop` 은 «문서가 바뀔 때» 도는데, 규칙이 늘면 문서는 그대로다.
        지문이 없으면 기존 문서 전부가 그 항목으로 «미검토» 인 채 남는다.
        """
        state: dict = {}
        mark_seen(ROOT, self.rel, state, self.digest)
        self.assertTrue(new_lines(ROOT, self.rel, state, "다른-지문"))

    def test_old_state_format_is_accepted(self):
        """옛 형태(줄 목록)는 지문이 없으니 전부 새것이 된다."""
        state = {self.rel: ["deadbeef"]}
        self.assertTrue(new_lines(ROOT, self.rel, state, self.digest))

    def test_tag_only_change_is_not_new(self):
        """숨은 번호만 붙은 줄은 «내용» 이 그대로다 — 다시 묻지 않는다."""
        from check_surface import _key
        plain = "**전제**: 문서 체계가 이미 적용돼 있다."
        tagged = plain + "<!--r123456789012-->"
        self.assertEqual(_key(plain), _key(tagged))


class TestVerify(unittest.TestCase):
    REL = "documents/OCD/OCD.md"

    def test_invented_line_is_error(self):
        ans = "ITEM C1\nJUDGE Yes\nLINES L99999\nWHY x"
        r = verify(ROOT, self.REL, "OCD", ["C1"], ans)
        self.assertEqual(r[0][1], "오류")

    def test_missing_answer_is_error(self):
        r = verify(ROOT, self.REL, "OCD", ["C1"], "")
        self.assertEqual(r[0][1], "오류")

    def test_yes_without_lines_is_error(self):
        ans = "ITEM C1\nJUDGE Yes\nLINES -\nWHY x"
        r = verify(ROOT, self.REL, "OCD", ["C1"], ans)
        self.assertEqual(r[0][1], "오류")

    def test_off_candidate_is_flag_not_reject(self):
        """🔴 후보 밖은 «표시» 다 — 버리면 부른 이유가 사라진다."""
        from surface_candidates import candidates, live_lines
        from check_surface import _norm
        text = (ROOT / self.REL).read_text(encoding="utf-8")
        cand = set(candidates(text, "OCD")["C1"])
        # 🔴 «물을 수 있는» 줄에서 고른다 (2026-08-26) — 종전에는 `live_lines` 전부에서
        #    골라 **빈 줄**이 뽑혔다. 좌표 실재가 집합 판정으로 조여지자 그 표본이
        #    「오류」로 떨어졌다. 이 시험이 지키는 것은 «후보 밖은 표시다» 이지
        #    «빈 줄도 받는다» 가 아니다 — 표본만 고친다.
        inside = {n for n, l in live_lines(text) if _norm(l)}
        off = next(n for n in sorted(inside) if n not in cand)
        ans = f"ITEM C1\nJUDGE Yes\nLINES L{off}\nWHY x"
        r = verify(ROOT, self.REL, "OCD", ["C1"], ans)
        self.assertEqual(r[0][1], "표시")

    def test_good_answer_passes(self):
        from surface_candidates import candidates
        text = (ROOT / self.REL).read_text(encoding="utf-8")
        good = candidates(text, "OCD")["C1"][0]
        ans = f"ITEM C1\nJUDGE Yes\nLINES L{good}\nWHY x"
        r = verify(ROOT, self.REL, "OCD", ["C1"], ans)
        self.assertEqual(r[0][1], "통과")


class TestExternal(unittest.TestCase):
    """🔴 «빈 출력» 은 성공이 아니다 (2026-08-25 실측).

    검토자가 `exit 0` 인데 아무 말도 안 하는 경우가 실제로 있었다 —
    저장소 읽기 권한이 없어 도구가 막혔고, 그 사실이 stderr 에만 있었다.
    성공으로 넘기면 항목마다 「답이 없다」로 흩어져 **원인이 사라진다**.
    """

    def test_empty_output_is_failure(self):
        ok, why = run_external([sys.executable, "-c", "pass"], "x", 30)
        self.assertFalse(ok)
        self.assertIn("아무것도 답하지 않았다", why)

    def test_nonzero_exit_is_failure(self):
        ok, why = run_external([sys.executable, "-c", "raise SystemExit(3)"], "x", 30)
        self.assertFalse(ok)
        self.assertIn("실패했다", why)

    def test_missing_binary_is_failure(self):
        ok, why = run_external(["definitely-not-a-real-binary-xyz"], "x", 30)
        self.assertFalse(ok)
        self.assertIn("부르지 못했다", why)


if __name__ == "__main__":
    unittest.main()
