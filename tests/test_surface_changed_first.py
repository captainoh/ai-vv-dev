# -*- coding: utf-8 -*-
"""「바뀐 자리」를 좌표 없는 문서에도 보내고 «먼저» 보게 한다 (Phase 14 · 2026-08-28).

🔴 종전에는 그 블록이 `if coord:` 안에 있었다. 좌표는 머리글 「이 파일」 행에서 오는데
   그 행은 «폴더가 된 문서의 조각» 만 갖는다. `000_SyRS_ai_agent_skills.md` 는 폴더가 아니라 그 행이 없고,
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
entrypoint: file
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


def _root(tmp: Path, body: str, rel: str = "documents/SyRS/000_SyRS_ai_agent_skills.md") -> Path:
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
    out = _prompt(root, "documents/SyRS/000_SyRS_ai_agent_skills.md", capsys)
    assert "## 이번에 바뀐 자리" in out
    assert "줄 [" in out


def test_coordinate_is_kept_when_present(tmp_path: Path, capsys) -> None:
    """V2 — 좌표가 있으면 종전처럼 앞에 붙는다."""
    root = _root(tmp_path, WITH_COORD)
    out = _prompt(root, "documents/SyRS/000_SyRS_ai_agent_skills.md", capsys)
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


def test_reads_the_piece_itself_not_the_entry_point(tmp_path: Path, capsys) -> None:
    """🔴 «읽을 파일» 은 그 조각이다 (2026-08-30 · `Q-169`).

    종전에는 판정 단위(진입점)를 읽게 해서, 폴더가 된 설계의 조각이 통째로
    검토를 안 받았다 — 실측 4,980줄로 사슬 전체의 **57%** 였다.
    접기는 «보고» 에만 쓴다.
    """
    root = _root(tmp_path, ENTRY_DOC, "documents/SDD/entry.md")
    _root(root, PART_DOC, "documents/SDD/pack/03_part.md")
    out = _prompt(root, "documents/SDD/pack/03_part.md", capsys)
    assert "대상 파일: documents/SDD/pack/03_part.md" in out
    # 🔴 줄 번호와 읽을 파일이 «같은 파일» 이라 그 안내는 없어야 한다
    assert "의 것이다" not in out

# ── 전수 회차 (2026-08-28) ─────────────────────────────────────────
def test_sweep_does_not_fold(tmp_path: Path) -> None:
    """🔴 전수는 «접지 않는다» (2026-08-30 · `Q-169`).

    2026-08-28 에는 판정 대상으로 접었다 — 그때는 읽을 파일도 진입점이라
    열네 번이 «같은 프롬프트» 였기 때문이다. 지금은 조각을 각자 읽으므로
    열네 번이 «다른 것» 을 묻는 것이라 되풀이가 아니다.

    🔴 접는 것과 접지 «않는» 것의 차이가 곧 «안 읽히는 분량» 이다.
    """
    docs = S.chain_docs(REPO)
    # 🔴 조각이 «그대로» 든다 — 접던 함수(`resolve_document`)는 `Q-304` 에 걷었다
    pieces = [rel for rel in docs if len(Path(rel).parts) >= 4]
    assert pieces, "폴더가 된 설계의 조각이 전수에 들어야 한다 — 빠지면 그 분량이 검토를 못 받는다"
    src = Path(S.__file__).read_text(encoding="utf-8")
    body = src.split("if a.all:", 1)[1].split("if not a.file:", 1)[0]
    assert "for rel in files:" in body, "전수가 파일 전수를 돌아야 한다"


def test_sweep_sends_no_changed_lines(tmp_path: Path, capsys) -> None:
    """🔴 전수에서는 「바뀐 자리」를 안 보낸다.

    상태를 비우면 «모든 줄» 이 새것이라 앞머리 20줄만 실리는데,
    프롬프트가 「바뀐 자리 먼저」를 말하므로 검토자가 그쪽으로 쏠린다.
    증분의 «최근 편집을 먼저» 가 전수에서는 «앞부분을 먼저» 로 뒤집힌다.
    """
    root = _root(tmp_path, NO_COORD)
    S.run_one(root, "documents/SyRS/000_SyRS_ai_agent_skills.md", cmd=None, timeout=10, dry=True, sweep=True)
    out = capsys.readouterr().out
    # 🔴 블록만 없다 — 출력 규칙의 문구는 남는다. 그 규칙이
    #    「없거나 모자라면 파일 순서로 채운다」 로 이어져 스스로 물러선다.
    assert "## 이번에 바뀐 자리" not in out
    assert "대상 파일: documents/SyRS/000_SyRS_ai_agent_skills.md" in out   # 프롬프트 자체는 갔다


def test_incremental_still_sends_them(tmp_path: Path, capsys) -> None:
    """증분 회차는 종전 그대로다 — 전수만 다르다."""
    root = _root(tmp_path, NO_COORD)
    S.run_one(root, "documents/SyRS/000_SyRS_ai_agent_skills.md", cmd=None, timeout=10, dry=True)
    assert "이번에 바뀐 자리" in capsys.readouterr().out
