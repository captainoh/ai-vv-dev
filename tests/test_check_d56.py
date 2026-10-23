# -*- coding: utf-8 -*-
"""`검사 D56` — 이행 선언 «절» 칸의 보이는 번호가 열쇠와 갈렸다 ([SDD_RM §10.10] · Q-317).

🔴 «심은 결함» 으로 잰다 — 2026-10-23 git worktree 재현의 두 꼴(번호가 사라짐 · 맞바뀜)을 그대로 옮겼다.
   그날 두 꼴 모두 다른 검사의 지적이 전후로 같았다(조용히 틀린다).
🔴 대조군을 함께 둔다 — 번호가 맞을 때 · 열쇠가 없을 때 · `§4.2` 밖 · 번호 없는 제목은 조용해야 한다.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import check_docs as C  # noqa: E402
from helpers import C_clear  # noqa: E402

K16, K17 = "111111111116", "111111111117"
DESIGN_FM = "---\ntype: sdd\nupdated: 2026-10-23\nstatus: draft\n---\n\n# 설계\n\n"
TRACE_HEAD = ("---\ntype: traceability\nupdated: 2026-10-23\nstatus: reviewed\n---\n\n"
              "# 사슬 집계\n\n## 4. 이행 선언\n\n")
DECL_HEAD = "| 요구 | 어느 설계 | 절 | 이행물 |\n|---|---|---|---|\n"


def _repo(tmp: Path, headings: str, decl: str) -> list:
    """설계 하나 · 사슬 집계 하나 — 판정만 부른다."""
    docs = tmp / "documents"
    (docs / "SDD").mkdir(parents=True, exist_ok=True)
    (docs / "SDD" / "x_design.md").write_bytes((DESIGN_FM + headings).encode("utf-8"))
    (docs / "Traceability.md").write_bytes((TRACE_HEAD + decl).encode("utf-8"))
    C_clear()
    return [f for f in C.check_decl_section_numbers(tmp) if f.code == "D56"]


def _row(req: str, shown: str, key: str) -> str:
    return f"| {req} | `x_design` | **[§{shown}](SDD/x_design.md)<!--r{key}-->** | 무엇 |\n"


HEADS = (f"## 3.16 앞 절 (DD-XX-19) [DD-XX-19]<!--t{K16}-->\n\n본문\n\n"
         f"## 3.17 뒤 절 (DD-XX-20) [DD-XX-20]<!--t{K17}-->\n\n본문\n")


def test_matching_number_is_quiet(tmp_path: Path) -> None:
    """대조군 — 보이는 번호가 지금 번호와 같으면 조용하다."""
    decl = "### 4.2 요구 → 설계\n\n" + DECL_HEAD + _row("SR-92", "3.16", K16) + _row("SR-93", "3.17", K17)
    assert _repo(tmp_path, HEADS, decl) == []


def test_vanished_number_is_caught(tmp_path: Path) -> None:
    """경우 A — `§3.17` 이 `§3.99` 가 됐다. 상위 절로 접혀 사슬이 엉뚱한 Feature 에 붙던 꼴이다."""
    heads = HEADS.replace("## 3.17 뒤 절", "## 3.99 뒤 절")
    decl = "### 4.2 요구 → 설계\n\n" + DECL_HEAD + _row("SR-93", "3.17", K17)
    out = _repo(tmp_path, heads, decl)
    assert len(out) == 1, out
    assert "§3.17" in out[0].message and "§3.99" in out[0].message, out[0].message


def test_swapped_numbers_are_both_caught(tmp_path: Path) -> None:
    """경우 B — 두 절이 번호를 맞바꿨다. 같은 Feature 면 사슬로는 안 보이던 꼴이다."""
    heads = (f"## 3.17 앞 절 (DD-XX-19) [DD-XX-19]<!--t{K16}-->\n\n본문\n\n"
             f"## 3.16 뒤 절 (DD-XX-20) [DD-XX-20]<!--t{K17}-->\n\n본문\n")
    decl = "### 4.2 요구 → 설계\n\n" + DECL_HEAD + _row("SR-92", "3.16", K16) + _row("SR-93", "3.17", K17)
    assert len(_repo(tmp_path, heads, decl)) == 2


def test_plain_number_without_key_is_quiet(tmp_path: Path) -> None:
    """열쇠 없는 평문 `§N` 은 견줄 것이 없다 — 따르는 저장소 둘의 꼴이다."""
    heads = HEADS.replace("## 3.17 뒤 절", "## 3.99 뒤 절")
    decl = "### 4.2 요구 → 설계\n\n" + DECL_HEAD + "| SR-93 | `x_design` | **§3.17** | 무엇 |\n"
    assert _repo(tmp_path, heads, decl) == []


def test_outside_the_declaration_is_quiet(tmp_path: Path) -> None:
    """`§4.2` 밖은 보지 않는다 — 판단 구역의 같은 링크는 `--sync-refs` 가 다루지 않아도 이 검사의 몫이 아니다."""
    heads = HEADS.replace("## 3.17 뒤 절", "## 3.99 뒤 절")
    decl = "### 4.1 운용 → 요구\n\n" + DECL_HEAD + _row("SR-93", "3.17", K17)
    assert _repo(tmp_path, heads, decl) == []


def test_anchor_on_unnumbered_heading_is_quiet(tmp_path: Path) -> None:
    """열쇠의 닻이 번호 없는 제목에 섰으면 견줄 번호가 없다."""
    heads = f"## 번호 없는 절 [DD-XX-20]<!--t{K17}-->\n\n본문\n"
    decl = "### 4.2 요구 → 설계\n\n" + DECL_HEAD + _row("SR-93", "3.17", K17)
    assert _repo(tmp_path, heads, decl) == []
