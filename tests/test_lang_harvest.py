# -*- coding: utf-8 -*-
"""심볼은 «그 파일의 언어» 규칙으로만 거둔다 (Phase 100 · 2026-09-01).

🔴 이 시험이 지키는 것 셋.

  언어별로 갈린다 — 종전에는 모든 언어의 정규식을 «모든 파일에» 적용했다.
                    지금 두 언어는 서로 배타적이라 결과가 같지만(실측 차이 0),
                    언어가 늘면 서로의 문법을 잡기 시작한다.

  모르는 확장자는 건너뛴다 — 거두는 것이 없으면 그 파일은 안 읽는다.
                             그 사실은 `check_lang_coverage` 가 잰다.

  🔴 «수» 를 박지 않는다 — 코드가 늘 때마다 낡는다([WP-21]).
                            「전후가 같다」와 「언어가 갈린다」를 잰다.
"""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

import helpers  # noqa: F401 — `scripts/` 를 sys.path 에 넣는다

import check_docs as C


class TestHarvestIsPerLanguage(unittest.TestCase):
    def _repo(self, d, files):
        root = Path(d)
        (root / "documents").mkdir(parents=True, exist_ok=True)
        (root / "scripts").mkdir(parents=True, exist_ok=True)
        for name, body in files.items():
            (root / "scripts" / name).write_bytes(body.encode("utf-8"))
        return root

    def test_python_rules_apply_to_python(self):
        with tempfile.TemporaryDirectory() as d:
            root = self._repo(d, {"a.py": "def alpha():" + chr(10) + "beta = 1" + chr(10)})
            got = C._declared_symbols(root)
        self.assertIn("alpha", got)
        self.assertIn("beta", got)

    def test_other_language_rules_do_not_leak(self):
        """🔴 이 변경의 요지 — ps1 파일에 파이썬 문법이 있어도 파이썬 규칙은 안 쓴다."""
        with tempfile.TemporaryDirectory() as d:
            root = self._repo(d, {"a.ps1": "def gamma():" + chr(10) + "$delta = 1" + chr(10)})
            got = C._declared_symbols(root)
        self.assertNotIn("gamma", got)      # 파이썬 `def` 는 ps1 에서 안 잡힌다
        self.assertIn("delta", got)         # powershell `$x =` 는 잡힌다

    def test_unknown_extension_is_skipped(self):
        with tempfile.TemporaryDirectory() as d:
            root = self._repo(d, {"a.rb": "def epsilon" + chr(10)})
            self.assertEqual(C._declared_symbols(root), set())


class TestStructure(unittest.TestCase):
    """🔴 «평평하게 모은» 목록이 남아 있으면 되돌아간 것이다."""

    def test_flat_pattern_list_is_gone(self):
        src = Path(C.__file__).read_text(encoding="utf-8")
        self.assertNotIn("LANG_DECL", src)
        self.assertIn("HARVEST_BY_EXT", src)

    def test_every_known_ext_has_a_harvester(self):
        for e in C.LANG_EXTS:
            self.assertIn(e, C.HARVEST_BY_EXT, e)


if __name__ == "__main__":
    unittest.main()
