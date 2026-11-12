# -*- coding: utf-8 -*-
"""D33 이행표와 설계의 `implements` 가 갈렸다 (`Q-174` · 2026-09-01).

🔴 이 시험이 지키는 것 셋.

  두 방향   — 이행표에만 있는 것과 선언에만 있는 것은 «성격이 다르다».
              앞엣것은 사슬이 조용히 줄고, 뒤엣것은 이행표가 자리를 안 적은 것이다.

  침묵      — 이행표가 «없는» 저장소에서는 조용하다. 그 절을 아직 안 들인 프로젝트가 있다.

  왜 필요한가 — 갈리면 `_chain_up` 이 그 행을 버려 지적이 «시험 문서» 에 찍힌다.
              실증(2026-09-01): `SR-17` 하나를 빼자 사슬이 12 → 11 로 줄고
              `D13` 이 `Integration_Test.md` 를 짚었다. 고칠 자리는 설계인데도 그렇다.
"""

from __future__ import annotations

import unittest
from pathlib import Path

import helpers  # noqa: F401 — `scripts/` 를 sys.path 에 넣는다

import check_docs as C

DESIGN = """---
type: sdd
updated: 2026-09-01
status: reviewed
tag: t111111111111
implements: [{reqs}]
---

# 설계 하나

| 항목 | 내용 |
|------|------|
| **진입점** | 없다 — 시험용이다 |

## 1. 첫 절 (DD-X-01) [첫절]<!--t222222222222-->

한 줄.
"""

TRACE = """---
type: traceability
updated: 2026-09-01
status: reviewed
tag: t333333333333
---

# 사슬 집계

| 항목 | 내용 |
|------|------|
| **성격** | 시험용이다 |
| **생성** | 사람이 썼다 |

## 4. 이행 선언 — 어느 상위를 어느 아래가 받나

### 4.2 요구 → 설계

| 요구 | 어느 설계 | 절 | 이행물 |
|---|---|---|---|
{rows}
"""


SYRS = """---
type: syrs
entrypoint: file
updated: 2026-11-12
status: draft
---

# SyRS

| 항목 | 내용 |
|------|------|
| **상위** | 없다 |

## 1. 기능 요구

| ID | 요구 | 검증 |
|---|---|---|
| **SR-01** | 무엇을 한다 | 관찰 조건 |

## 3. `boundary` — 하지 않는 것

| ID | 하지 않는 것 | 왜 |
|---|---|---|
| **SR-90** | 안 한다 | 범위 밖 |
"""


def _repo(tmp: Path, declared: str, table: list) -> tuple[Path, Path]:
    docs = tmp / "documents"
    (docs / "SDD").mkdir(parents=True, exist_ok=True)
    (docs / "SDD" / "SDD_x.md").write_bytes(
        DESIGN.format(reqs=declared).encode("utf-8"))
    if table is not None:
        rows = "\n".join(f"| {r} | SDD_x | §1 | `DD-X-01` |" for r in table)
        (docs / "Traceability.md").write_bytes(
            TRACE.format(rows=rows).encode("utf-8"))
    C.C_clear() if hasattr(C, "C_clear") else None
    return tmp, docs


class TestDeclarationMismatch(unittest.TestCase):
    def _run(self, tmp: Path, declared: str, table) -> list:
        root, docs = _repo(tmp, declared, table)
        return [f.message for f in C.check_declaration_mismatch(root, docs)]

    def test_table_only_is_reported(self):
        """🔴 사슬이 «조용히» 주는 갈래다 — 이 검사가 없으면 시험 문서가 대신 운다."""
        with helpers.TempRepo() as r:
            out = self._run(r.root, "SR-01", ["SR-01", "SR-02"])
        self.assertTrue(any("이행표에만" in m and "SR-02" in m for m in out), out)

    def test_declaration_only_is_reported(self):
        """선언에만 있으면 이행표가 «어느 절이 받는지» 를 안 적은 것이다."""
        with helpers.TempRepo() as r:
            out = self._run(r.root, "SR-01, SR-09", ["SR-01"])
        self.assertTrue(any("선언에만" in m and "SR-09" in m for m in out), out)

    def test_matching_pair_is_silent(self):
        with helpers.TempRepo() as r:
            out = self._run(r.root, "SR-01", ["SR-01"])
        self.assertEqual(out, [])

    def test_no_table_is_silent(self):
        """🔴 이행표를 아직 안 들인 저장소가 있다 — 거기서는 조용하다."""
        with helpers.TempRepo() as r:
            out = self._run(r.root, "SR-01", None)
        self.assertEqual(out, [])

    def test_boundary_requirement_is_left_out_both_ways(self):
        """🔴 `boundary` 요구는 이행 선언에 안 오르는 것이 정상이다 — 어느 쪽에만 있어도 조용하다
        (규격 `D33` 행 · 감시 설계 [선언대조] · 2026-11-12 `W4` — 종전 코드는 차집합에서 빼지 않았다)."""
        with helpers.TempRepo() as r:
            root, docs = _repo(r.root, "SR-01, SR-90", ["SR-01"])
            (docs / "SyRS").mkdir(parents=True, exist_ok=True)
            (docs / "SyRS" / "SyRS.md").write_bytes(SYRS.encode("utf-8"))
            out = [f.message for f in C.check_declaration_mismatch(root, docs)]
            self.assertEqual(out, [])
            _repo(r.root, "SR-01", ["SR-01", "SR-90"])
            out = [f.message for f in C.check_declaration_mismatch(root, docs)]
        self.assertEqual(out, [])


if __name__ == "__main__":
    unittest.main()
