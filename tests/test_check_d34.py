# -*- coding: utf-8 -*-
"""D34 「제외」 행의 규격 (`Q-116` · 2026-09-01).

🔴 이 시험이 지키는 것 넷.

  성격      — 정의상·범위상·조건부 중 하나를 밝혔나.
  트리거    — 조건부인데 «무엇이 차면 뒤집히나» 가 없으면 영영 안 뒤집힌다.
  실재      — 제외했다는 경로가 «실재하면» 그 선언은 거짓이다.
  침묵      — 「제외」 행이 «없는» 저장소에서는 조용하다. 제외할 것이 없는 곳이 있다.

🔴 규격보다 «먼저» 만들지 않았다 — 정본을 정하기 전에 재면 네 곳을 다 재게 되어
   하나를 고칠 때 나머지 셋이 운다(체계 §4.1.1 · `Q-116`).
"""

from __future__ import annotations

import unittest
from pathlib import Path

import helpers  # noqa: F401 — `scripts/` 를 sys.path 에 넣는다

import check_docs as C

MAP = """---
type: moc
updated: 2026-09-01
status: reviewed
tag: t111111111111
---

# 문서 지도

| 항목 | 내용 |
|------|------|
| **진입점** | 없다 — 시험용이다 |
| **성격** | 시험용이다 |
{row}

## 1. 본문

한 줄.
"""

NO_ROW = MAP.format(row="")


def _doc(tmp: Path, row: str) -> tuple[C.Doc, Path]:
    docs = tmp / "documents"
    docs.mkdir(parents=True, exist_ok=True)
    f = docs / "README.md"
    f.write_bytes(MAP.format(row=row).encode("utf-8"))
    return C.load(f, docs), tmp


class TestExclusionRow(unittest.TestCase):
    def _run(self, tmp: Path, row: str) -> list:
        doc, root = _doc(tmp, row)
        return [f.message for f in C.check_exclusion_row(doc, root)]

    def test_missing_character_is_reported(self):
        with helpers.TempRepo() as r:
            out = self._run(r.root, "| **제외** | `MRS/` — 시장이 없다 |")
        self.assertTrue(any("성격" in m for m in out), out)

    def test_definitional_is_silent(self):
        with helpers.TempRepo() as r:
            out = self._run(r.root, "| **제외** | **`MRS/` — 정의상**(시장이 없다) |")
        self.assertEqual(out, [])

    def test_conditional_without_trigger_is_reported(self):
        """🔴 뒤집히는 유일한 값이다 — 트리거가 없으면 물을 자리가 없다."""
        with helpers.TempRepo() as r:
            out = self._run(r.root, "| **제외** | **`MRS/` — 조건부**(아직 필요가 없다) |")
        self.assertTrue(any("트리거" in m for m in out), out)

    def test_conditional_with_trigger_is_silent(self):
        with helpers.TempRepo() as r:
            out = self._run(
                r.root,
                "| **제외** | **`MRS/` — 조건부**. 트리거: 시장 요구가 생기면 |")
        self.assertEqual(out, [])

    def test_declared_but_present_is_reported(self):
        """🔴 실재하면 그 선언은 «거짓» 이다 — 2026-08-24 에 실제로 갈라졌다."""
        with helpers.TempRepo() as r:
            (r.root / "documents" / "MRS").mkdir(parents=True, exist_ok=True)
            out = self._run(r.root, "| **제외** | **`MRS/` — 정의상**(시장이 없다) |")
        self.assertTrue(any("실재" in m for m in out), out)

    def test_other_series_is_silent(self):
        """🔴 「…제외」 라는 «다른 뜻» 의 행이 실물에 있다 (2026-09-01 실측 3건).

        규격이 정하는 자리는 **문서 지도의 행 하나뿐**이라 계열로 가른다 —
        낱말로만 보면 `| 백틱 제외 | … |` 같은 표 행을 문다.
        """
        with helpers.TempRepo() as r:
            docs = r.root / "documents"
            docs.mkdir(parents=True, exist_ok=True)
            f = docs / "walkthrough.md"
            f.write_bytes(MAP.format(row="| **백틱 제외** | 자리 판정이 거른다 |")
                          .replace("type: moc", "type: walkthrough").encode("utf-8"))
            out = [x.message for x in C.check_exclusion_row(C.load(f, docs), r.root)]
        self.assertEqual(out, [])

    def test_no_exclusion_row_is_silent(self):
        """🔴 제외할 것이 없는 저장소가 있다 — 거기서는 조용하다."""
        with helpers.TempRepo() as r:
            out = self._run(r.root, "")
        self.assertEqual(out, [])


if __name__ == "__main__":
    unittest.main()
