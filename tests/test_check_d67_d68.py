# -*- coding: utf-8 -*-
"""D67 이행 선언 «이행물» 빈칸 · D68 설계 제목에만 있는 요구 (`Q-443` · 2026-11-16).

🔴 이 시험이 지키는 것 ([DD-RM-83] · [DD-RM-84] · [SR-216]).

  D67 — `Traceability.md` §4.2 행이 «절» 을 적고 «이행물» 을 비우거나 «—» 로 두면 운다.
        «미충족» 행은 침묵한다(그 «—» 는 규격이 보인 꼴이다).
  D68 — 설계 진입 파일과 짝 폴더 조각의 소제목에 병기한 요구가 `implements` 나
        §4.2 의 그 설계 행에 없으면 빠진 자리마다 운다. 펜스 · 취소선 · `boundary` 는 침묵.
  판   — 둘 다 `CODE_SINCE` 에 판이 있다(따르는 저장소는 그 판 전에 거른다).

재현(2026-11-16 계획 단계 · 읽기만): 이 저장소에서 D67 10 건(Tag 도구 설계 행) ·
D68 1 건(배포 설계 §13.9 제목의 `SR-45`) · 따르는 일곱 루트 0 건.
"""

from __future__ import annotations

import unittest
from pathlib import Path

import helpers  # noqa: F401 — `scripts/` 를 sys.path 에 넣는다

import check_docs as C

DESIGN = """---
type: sdd
updated: 2026-11-16
status: reviewed
tag: t111111111111
implements: [{reqs}]
---

# 설계 하나

| 항목 | 내용 |
|------|------|
| **진입점** | 없다 — 시험용이다 |

## 1. 첫 절 ([SR-01] · DD-X-01) [첫절]<!--t222222222222-->

한 줄.

{extra}
"""

TRACE = """---
type: traceability
updated: 2026-11-16
status: reviewed
tag: t333333333333
---

# 사슬 집계

| 항목 | 내용 |
|------|------|
| **성격** | 시험용이다 |

## 4. 이행 선언 — 어느 상위를 어느 아래가 받나

### 4.2 요구 → 설계

| 요구 | 어느 설계 | 절 | 이행물 |
|---|---|---|---|
{rows}

### 4.3 그 아래는 표를 두지 않는다

| 요구 | 어느 설계 | 절 | 이행물 |
|---|---|---|---|
| SR-77 | SDD_x | §9 |  |
"""

SYRS = """---
type: syrs
entrypoint: file
updated: 2026-11-16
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


def _repo(tmp: Path, rows: list[str], reqs: str = "SR-01", extra: str = "",
          piece: str | None = None) -> tuple[Path, Path]:
    docs = tmp / "documents"
    (docs / "SDD").mkdir(parents=True, exist_ok=True)
    (docs / "SyRS").mkdir(parents=True, exist_ok=True)
    (docs / "SyRS" / "000_SyRS_x.md").write_bytes(SYRS.encode("utf-8"))
    (docs / "SDD" / "SDD_x.md").write_bytes(DESIGN.format(reqs=reqs, extra=extra).encode("utf-8"))
    if piece is not None:
        (docs / "SDD" / "SDD_x").mkdir(exist_ok=True)
        (docs / "SDD" / "SDD_x" / "010_part.md").write_bytes(piece.encode("utf-8"))
    (docs / "Traceability.md").write_bytes(TRACE.format(rows="\n".join(rows)).encode("utf-8"))
    C.C_clear() if hasattr(C, "C_clear") else None
    return tmp, docs


class TestBlankProduct(unittest.TestCase):
    """D67 — 이행 선언 «이행물» 빈칸."""

    def _run(self, rows: list[str]) -> list:
        with helpers.TempRepo() as r:
            root, _ = _repo(r.root, rows)
            return [(f.code, f.line, f.message) for f in C.check_decl_blank_products(root)]

    def test_blank_and_dash_are_reported(self):
        out = self._run(["| SR-01 | SDD_x | §1 |  |", "| SR-02 | SDD_x | §1 | — |", "| SR-03 | SDD_x | §1 | 검사기 |"])
        self.assertEqual([c for c, _, _ in out], ["D67", "D67"], out)
        self.assertTrue(any("SR-01" in m for _, _, m in out) and any("SR-02" in m for _, _, m in out), out)

    def test_not_met_row_is_silent(self):
        self.assertEqual(self._run(["| SR-01 | SDD_x | 🔴 **미충족** | — |"]), [])

    def test_only_section_4_2_is_read(self):
        """§4.3 의 표는 이행 선언이 아니다 — 그 빈칸은 세지 않는다."""
        self.assertEqual(self._run(["| SR-01 | SDD_x | §1 | 검사기 |"]), [])

    def test_no_declaration_is_silent(self):
        with helpers.TempRepo() as r:
            self.assertEqual(C.check_decl_blank_products(r.root), [])


class TestHeadingRequirement(unittest.TestCase):
    """D68 — 설계 제목에만 있는 요구."""

    def _run(self, reqs: str, rows: list[str], extra: str = "", piece: str | None = None) -> list:
        with helpers.TempRepo() as r:
            root, docs = _repo(r.root, rows, reqs=reqs, extra=extra, piece=piece)
            return [f.message for f in C.check_heading_reqs(root, docs)]

    def test_heading_only_requirement_is_reported_both_ways(self):
        out = self._run("SR-01", ["| SR-01 | SDD_x | §1 | 검사기 |"], extra="## 2. 둘째 절 ([SR-02] · DD-X-02)")
        self.assertEqual(len(out), 1, out)
        self.assertIn("SR-02", out[0])
        self.assertIn("implements", out[0])
        self.assertIn("이행 선언", out[0])

    def test_in_implements_but_not_declaration(self):
        out = self._run("SR-01, SR-02", ["| SR-01 | SDD_x | §1 | 검사기 |"], extra="## 2. 둘째 절 ([SR-02] · DD-X-02)")
        self.assertEqual(len(out), 1, out)
        self.assertIn("이행 선언", out[0])
        self.assertNotIn("implements ·", out[0])

    def test_both_places_are_silent(self):
        out = self._run("SR-01, SR-02", ["| SR-01 | SDD_x | §1 | 검사기 |", "| SR-02 | SDD_x | §2 | 검사기 |"],
                        extra="## 2. 둘째 절 ([SR-02] · DD-X-02)")
        self.assertEqual(out, [])

    def test_fence_strike_and_boundary_are_silent(self):
        extra = ("```text\n## 예시 ([SR-07])\n```\n\n## 2. 걷은 절 (~~SR-08~~)\n\n## 3. 경계 ([SR-90])")
        self.assertEqual(self._run("SR-01", ["| SR-01 | SDD_x | §1 | 검사기 |"], extra=extra), [])

    def test_piece_heading_counts_for_its_entry(self):
        piece = "---\ntype: sdd\nupdated: 2026-11-16\nstatus: reviewed\n---\n\n# 조각\n\n### 1.1 조각 절 ([SR-03])\n"
        out = self._run("SR-01", ["| SR-01 | SDD_x | §1 | 검사기 |"], piece=piece)
        self.assertEqual(len(out), 1, out)
        self.assertIn("SR-03", out[0])
        self.assertIn("010_part.md", out[0])


class TestCodeTables(unittest.TestCase):
    def test_codes_are_registered_and_gated(self):
        for code in ("D67", "D68"):
            self.assertIn(code, C.CODE_ORDER)
            self.assertIn(code, C.CODE_DESC)
            self.assertIn(code, C.CODE_SINCE)


if __name__ == "__main__":
    unittest.main()
