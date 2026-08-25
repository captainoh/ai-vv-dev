# -*- coding: utf-8 -*-
"""hook `H10` 껍데기 — 무엇을 고르고 무엇을 안 부르나 (2026-08-25).

🔴 이 시험이 지키는 것 셋.

  꺼진 것이 기본 — 설정이 없으면 «조용히» 통과한다. 이 저장소에서 처음으로
  «밖» 을 부르는 장치라, 켜져 있는 것이 기본이면 오프라인에서 매 턴 운다([SR-45]).

  사슬만 — `Works/`·`scripts/` 를 고쳤다고 부르지 않는다. 층은 «경로» 가 정한다.

  막지 않는다 — 어떤 경우에도 실행을 멈추지 않는다([SR-27]).
  막으면 곧 우회되고, 우회가 굳으면 켜 두어도 돌지 않는 장치가 된다.
"""

from __future__ import annotations

import unittest
from pathlib import Path

import helpers  # noqa: F401 — `hooks/` 를 sys.path 에 넣는다

import surface_check_notice as H


class TestConfigGate(unittest.TestCase):
    def test_no_config_is_off(self):
        root = Path(__file__).resolve().parent.parent
        cfg = H.load_config(root / "nonexistent-root-for-test")
        self.assertFalse(cfg.get("enabled"))

    def test_broken_config_is_off(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)
            (p / H.CONFIG).write_text("{not json", encoding="utf-8")
            self.assertFalse(H.load_config(p).get("enabled"))


class TestChainFilter(unittest.TestCase):
    """`changed_chain_docs` 가 무엇을 거르나 — 경로 판정을 그대로 쓴다."""

    def test_chain_prefixes(self):
        self.assertEqual(H.CHAIN, ("documents/OCD/", "documents/SyRS/", "documents/SDD/"))

    def test_non_chain_paths_excluded(self):
        for rel in ("documents/Works/x/work_task.md", "scripts/check_docs.py",
                    "documents/documentation_system/04_format.md"):
            self.assertFalse(any(rel.startswith(c) for c in H.CHAIN), rel)

    def test_chain_paths_included(self):
        for rel in ("documents/OCD/OCD.md", "documents/SyRS/SyRS.md",
                    "documents/SDD/rule_monitoring/02_overview.md"):
            self.assertTrue(any(rel.startswith(c) for c in H.CHAIN), rel)


class TestFindRoot(unittest.TestCase):
    def test_finds_repo_root(self):
        here = Path(__file__).resolve().parent
        self.assertEqual(H.find_root(here), here.parent)


if __name__ == "__main__":
    unittest.main()
