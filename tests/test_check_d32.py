# -*- coding: utf-8 -*-
"""`검사 D32` — 폴더가 된 문서 안에서 절 번호가 겹쳤나 (체계 §4.15 · v8.161).

🔴 이 검사의 전부는 «대상을 좁히는 것» 이다 — 문서마다 독립인 `Analysis/`·`Decisions/`
   를 함께 세면 각 문서의 §1~§7 이 전부 걸려 실측 3건이 **1,248건**이 된다(2026-08-30).
   그래서 아래 「범위 밖」 묶음이 그 좁힘을 지킨다.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import check_docs as C  # noqa: E402

HEAD = """---
type: {t}
updated: 2026-08-30
status: reviewed
---

# 제목

"""


def _mk(root: Path, rel: str, kind: str, body: str, entry: bool = True) -> None:
    p = root / "documents" / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes((HEAD.format(t=kind) + body).encode("utf-8"))
    if entry:
        _entry(root, p.parent)


def _entry(root: Path, folder: Path) -> None:
    """🔴 분모가 «선언» 이다 (v8.181) — 진입점이 없으면 그 폴더는 절 노드가 아니다.

    🔴 대응표 행은 첫 칸이 `§N` 이고 **그 폴더의 조각으로 가는 링크**를 가져야 한다 —
       첫 칸만 보면 `SDD_Top` 의 점검 표가 걸려 독립 설계를 한 공간으로 묶는다
       (2026-09-06 · `triangle_game` 오탐 2건).
    """
    e = folder.parent / (folder.name + ".md")
    if e.exists():
        return
    e.write_bytes(("---\ntype: sdd\nupdated: 2026-01-01\nstatus: draft\n"
                   "entrypoint: directory\n---\n\n"
                   "| 절 | 파일 |\n|---|---|\n| §1 | [a]({f}/a.md) |\n"
                   ).format(f=folder.name).encode("utf-8"))


def _codes(root: Path) -> list[str]:
    return [f.code for f in C.check_section_numbers(root, root / "documents")]


def test_같은_폴더의_다른_파일이_겹치면_잡는다(tmp_path: Path) -> None:
    _mk(tmp_path, "x/01_a.md", "rule_file", "### 3.11 앞\n")
    _mk(tmp_path, "x/02_b.md", "rule_file", "### 3.11 뒤\n")
    assert _codes(tmp_path) == ["D32"]


def test_한_파일_안에서_겹쳐도_잡는다(tmp_path: Path) -> None:
    """실측 3건 중 «둘» 이 이 꼴이었다 — 문서가 길면 한 파일 안도 안 보인다."""
    _mk(tmp_path, "x/01_a.md", "rule_file", "### 10.5 앞\n\n### 10.4 사이\n\n### 10.5 뒤\n")
    assert _codes(tmp_path) == ["D32"]


def test_번호가_다르면_조용하다(tmp_path: Path) -> None:
    _mk(tmp_path, "x/01_a.md", "rule_file", "### 3.11 앞\n")
    _mk(tmp_path, "x/02_b.md", "rule_file", "### 3.13 뒤\n")
    assert _codes(tmp_path) == []


def test_폴더가_다르면_겹친_것이_아니다(tmp_path: Path) -> None:
    """절 번호 공간의 «단위» 가 문서다(맨 바깥 짝 폴더) — 다른 설계가 같은 §3.11 을 갖는 것은 정상이다."""
    _mk(tmp_path, "x/01_a.md", "rule_file", "### 3.11 이쪽\n")
    _mk(tmp_path, "y/01_a.md", "rule_file", "### 3.11 저쪽\n")
    assert _codes(tmp_path) == []


def test_절_노드가_아니면_보지_않는다(tmp_path: Path) -> None:
    """🔴 이 좁힘이 없으면 ADR·분석이 저마다 갖는 §1~§7 이 전부 걸린다.

    🔴 좁히는 축이 «선언» 으로 바뀌었다 (v8.181) — 종전에는 `type: rule_file` 이었다.
       그 값이 규칙서와 설계 «두 종류» 를 덮어 조각의 종류를 지웠다.
    """
    for rel, kind in (("Decisions/0001_a.md", "decision"), ("Decisions/0002_b.md", "decision"),
                      ("Analysis/a.md", "analysis"), ("Analysis/b.md", "analysis")):
        _mk(tmp_path, rel, kind, "## 1. 배경" + chr(92) + "n", entry=False)
    assert _codes(tmp_path) == []


def test_코드_펜스_안은_예시라_세지_않는다(tmp_path: Path) -> None:
    _mk(tmp_path, "x/01_a.md", "rule_file",
        "### 3.11 진짜\n\n```markdown\n### 3.11 예시\n```\n")
    assert _codes(tmp_path) == []


def test_문서가_없으면_조용하다(tmp_path: Path) -> None:
    """이 검사기는 다른 저장소에도 배포된다 — 그쪽에 폴더가 된 문서가 없다."""
    (tmp_path / "documents").mkdir()
    assert _codes(tmp_path) == []


def test_등재가_끝났다() -> None:
    """🔴 코드를 늘리고 목록을 안 고치면 «조용히» 검사 밖으로 나간다(`검사 D3` 와 같다)."""
    assert "D32" in C.CODE_ORDER
    assert "D32" in C.CODE_DESC
    assert C._code_types()["D32"] == frozenset({"rule_file", "sdd"})
