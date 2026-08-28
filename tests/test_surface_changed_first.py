# -*- coding: utf-8 -*-
"""「바뀐 자리」를 좌표 없는 문서에도 보내고 «먼저» 보게 한다 (Phase 14 · 2026-08-28).

🔴 종전에는 그 블록이 `if coord:` 안에 있었다. 좌표는 머리글 「이 파일」 행에서 오는데
   그 행은 «폴더가 된 문서의 조각» 만 갖는다. `SyRS.md` 는 폴더가 아니라 그 행이 없고,
   그래서 검토자에게 «줄 목록까지» 안 갔다.

🔴 실해는 «순서» 다 — 남는 규칙이 「파일 순서로 최대 3개」뿐이라
   방금 고친 뒷부분이 앞선 셋에 밀려 구조적으로 안 뜬다.

🔴 `run_one` 을 «그대로» 부른다 — 로직을 시험 안에 다시 적으면 코드가 바뀌어도 초록이다.
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))

import check_surface as S  # noqa: E402
import gen_surface_prompt as G  # noqa: E402

NO_COORD = """---
type: syrs
updated: 2026-08-28
status: reviewed
---

# 시험용 요구 명세

| 항목 | 내용 |
|------|------|
| **상위** | 없다 |

## 1. 기능 요구

| ID | 요구 | 검증 |
|---|---|---|
| **SR-01** | 무엇을 지킨다 | 관찰 가능한 것 |
"""

WITH_COORD = NO_COORD.replace(
    "| **상위** | 없다 |",
    "| **상위** | 없다 |\n| **이 파일** | `SyRS §1` — 기능 요구 |")


def _root(tmp: Path, body: str, rel: str = "documents/SyRS/SyRS.md") -> Path:
    p = tmp / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(body.encode("utf-8"))
    for layer in ("doc-syrs", "doc-sdd"):
        d = tmp / "skills" / layer
        d.mkdir(parents=True, exist_ok=True)
        shutil.copy(REPO / "skills" / layer / "SKILL.md", d / "SKILL.md")
    return tmp


def _prompt(tmp: Path, rel: str, capsys) -> str:
    S.run_one(tmp, rel, cmd=None, timeout=10, dry=True)
    return capsys.readouterr().out


def test_block_goes_even_without_a_coordinate(tmp_path: Path, capsys) -> None:
    """V1 — 🔴 좌표가 없어도 «줄 목록» 은 간다."""
    root = _root(tmp_path, NO_COORD)
    out = _prompt(root, "documents/SyRS/SyRS.md", capsys)
    assert "## 이번에 바뀐 자리" in out
    assert "줄 [" in out


def test_coordinate_is_kept_when_present(tmp_path: Path, capsys) -> None:
    """V2 — 좌표가 있으면 종전처럼 앞에 붙는다."""
    root = _root(tmp_path, WITH_COORD)
    out = _prompt(root, "documents/SyRS/SyRS.md", capsys)
    assert "SyRS §1" in out and "줄 [" in out


def test_prompt_puts_changed_lines_first() -> None:
    """V3 — 출력 규칙이 «바뀐 자리 먼저» 를 말한다.

    🔴 「파일 순서」만 남으면 갱신형 문서의 «새로 붙은» 위반이 늘 뒤로 밀린다.
    """
    assert "이번에 바뀐 자리" in G.FORMAT
    assert G.FORMAT.index("«먼저»") < G.FORMAT.index("파일에서 먼저 나오는 순서로")

ENTRY_DOC = """---
type: sdd
updated: 2026-08-28
status: reviewed
---

# 시험용 설계 — 진입점

| 항목 | 내용 |
|------|------|
| **이 파일** | 진입점이다 |

## 0. 어느 절이 어느 요구를 이행하나

| 요구 | 절 | 이행물 |
|---|---|---|
| SR-01 | §3 | 그 절이 내놓는 것의 이름 |
"""

PART_DOC = """---
type: sdd
updated: 2026-08-28
status: reviewed
---

# 시험용 설계 — §3

| 항목 | 내용 |
|------|------|
| **진입점** | [entry](../entry.md) |
| **이 파일** | `SDD §3` — 한 절이다 |

## 3. 무엇을 하나

본문 한 줄이다.
"""


def test_says_so_when_the_line_numbers_come_from_another_file(tmp_path: Path, capsys) -> None:
    """V4 — 🔴 판정 대상과 줄 출처가 다르면 그 사실을 적는다.

    `SDD` §3.11 이 «바뀐 줄은 파일에서 오고 판정 범위는 문서에서 온다» 로 정한다.
    말하지 않으면 검토자가 «판정 대상의 줄 번호» 로 읽는다.
    """
    root = _root(tmp_path, ENTRY_DOC, "documents/SDD/entry.md")
    _root(root, PART_DOC, "documents/SDD/pack/03_part.md")
    out = _prompt(root, "documents/SDD/pack/03_part.md", capsys)
    assert "대상 파일: documents/SDD/entry.md" in out
    assert "03_part.md` 의 것이다" in out

# ── 전수 회차 (2026-08-28) ─────────────────────────────────────────
def test_sweep_folds_to_judgement_targets() -> None:
    """🔴 «판정 대상» 단위로 접는다 — 파일 단위로 돌면 같은 문서를 여러 번 묻는다.

    실측(2026-08-28): 사슬 파일 21 → 판정 대상 7. 그중 하나가 **14회** 였다.
    """
    docs = S.chain_docs(REPO)
    seen: dict[str, str] = {}
    for rel in docs:
        seen.setdefault(S.resolve_document(REPO, rel), rel)
    assert len(seen) < len(docs)
    assert len(set(seen)) == len(seen)


def test_sweep_sends_no_changed_lines(tmp_path: Path, capsys) -> None:
    """🔴 전수에서는 「바뀐 자리」를 안 보낸다.

    상태를 비우면 «모든 줄» 이 새것이라 앞머리 20줄만 실리는데,
    프롬프트가 「바뀐 자리 먼저」를 말하므로 검토자가 그쪽으로 쏠린다.
    증분의 «최근 편집을 먼저» 가 전수에서는 «앞부분을 먼저» 로 뒤집힌다.
    """
    root = _root(tmp_path, NO_COORD)
    S.run_one(root, "documents/SyRS/SyRS.md", cmd=None, timeout=10, dry=True, sweep=True)
    out = capsys.readouterr().out
    # 🔴 블록만 없다 — 출력 규칙의 문구는 남는다. 그 규칙이
    #    「없거나 모자라면 파일 순서로 채운다」 로 이어져 스스로 물러선다.
    assert "## 이번에 바뀐 자리" not in out
    assert "대상 파일: documents/SyRS/SyRS.md" in out   # 프롬프트 자체는 갔다


def test_incremental_still_sends_them(tmp_path: Path, capsys) -> None:
    """증분 회차는 종전 그대로다 — 전수만 다르다."""
    root = _root(tmp_path, NO_COORD)
    S.run_one(root, "documents/SyRS/SyRS.md", cmd=None, timeout=10, dry=True)
    assert "이번에 바뀐 자리" in capsys.readouterr().out
