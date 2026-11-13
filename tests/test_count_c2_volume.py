# -*- coding: utf-8 -*-
"""`C2` 부피의 자 — 표면 검토가 받지 않는 문서는 분모 · 분자에 들지 않는다 (2026-11-13 · Q-416).

🔴 이 시험이 막는 것은 «자가 검토 범위와 갈리는 것» 이다.
   종전 자는 변경이력 · 용어집까지 셌다. 표면 검토는 그 문서를 받지 않는데,
   변경이력은 줄마다 날짜가 있어 `C2` 후보율이 높다. 누적이 쌓이자 재료를 그대로 두고도
   상한을 넘었다(2026-11-13 · 넘은 몫이 전부 변경이력이었다).

🔴 거르는 기준은 표면 검토의 것 하나다 — 계측기가 따로 목록을 두면 둘이 갈린다.
   그래서 «검토가 거르는 `type`» 이면 계측기도 거르는지를 본다.

세는 규칙은 `scripts/measure/count_c2_volume.py` 가 갖는다 · 설계는 감시 설계 `010` 의 «자» 단.
"""

from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path

import helpers  # noqa: F401 — `scripts/` 를 sys.path 에 넣는다

from check_surface import EXCLUDE_TYPE

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location(
    "count_c2_volume", ROOT / "scripts" / "measure" / "count_c2_volume.py")
cv = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cv)

SDD = """---
type: sdd
---

# 설계

첫 줄은 평범한 규범이다.
지금 이 기능은 세 단계로 돈다.
"""

LOG = """---
type: changelog
---

# 감시 설계 — 바뀐 것

- 2026-11-01 — 지금 하나를 고쳤다.
- 2026-11-02 — 지금 둘을 고쳤다.
- 2026-11-03 — 지금 셋을 고쳤다.
"""


class TestRuler(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        d = self.root / "documents" / "SDD"
        d.mkdir(parents=True)
        (d / "010_design.md").write_bytes(SDD.encode("utf-8"))
        (d / "CHANGELOG.md").write_bytes(LOG.encode("utf-8"))

    def tearDown(self):
        self._tmp.cleanup()

    def test_changelog_is_out_of_the_new_ruler(self):
        new = cv.measure(self.root)
        old = cv.measure(self.root, reviewed=False)
        self.assertEqual(new["files"], 1, "새 자는 표면 검토가 받는 설계 문서 하나만 센다")
        self.assertEqual(old["files"], 2, "옛 자는 변경이력까지 센다 — 비교 갈래")
        self.assertLess(new["den"], old["den"])
        self.assertLess(new["num"], old["num"], "변경이력의 날짜 줄이 분자에서 빠진다")

    def test_filter_is_the_surface_review_one(self):
        """`changelog` 가 표면 검토의 제외 목록에 있어야 이 자가 성립한다 — 두 벌이 아니다."""
        self.assertIn("changelog", EXCLUDE_TYPE)

    def test_cap_moved_with_the_ruler(self):
        """자와 상한은 짝이다 — 자를 좁혔으면 상한도 옛 값보다 낮다."""
        self.assertLess(cv.CAP, cv.CAP_OLD)


if __name__ == "__main__":
    unittest.main()
