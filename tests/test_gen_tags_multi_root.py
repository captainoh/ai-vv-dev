# -*- coding: utf-8 -*-
"""`gen_tags` 가 «루트마다» 돈다 ([SR-53] · 2026-08-26).

🔴 종전에는 `<root>/documents` **하나**만 훑어, subtree 로 흡수한 module 의 닻·참조가
   사전에서 **통째로 빠졌다.** 짝 도구(`check_docs`·`check_doc_staleness`)는 이미
   `--all-roots` 를 갖고 있어 **`gen_tags` 만 축이 달랐다.**

🔴 루트마다 **독립적으로** 돈다 — 흡수한 module 은 단독으로도 서야 하므로
   사전도 자기 것을 갖는다(체계 §1.2).
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import gen_tags as G  # noqa: E402

DOC = """---
type: reference
updated: 2026-08-26
status: reviewed
tag: t{num}
---

# {title}

{body}
"""


def _mk(tmp: Path) -> Path:
    (tmp / "documents").mkdir(parents=True)
    (tmp / "sub" / "documents").mkdir(parents=True)
    (tmp / "documents" / "a.md").write_text(
        DOC.format(num="111111111111", title="최상위", body="본문이다."), encoding="utf-8")
    (tmp / "sub" / "documents" / "b.md").write_text(
        DOC.format(num="222222222222", title="흡수한 module", body="본문이다."), encoding="utf-8")
    for c in (["init", "-q", "."], ["add", "-A"],
              ["-c", "user.email=t@t", "-c", "user.name=t", "commit", "-qm", "x"]):
        subprocess.run(["git", *c], cwd=str(tmp), capture_output=True)
    return tmp


def test_finds_every_root(tmp_path: Path) -> None:
    """🔴 이 시험이 막는 실제 결함 — 흡수한 module 이 통째로 안 보이던 것."""
    root = _mk(tmp_path)
    assert len(G._doc_roots(root)) == 2


def test_single_root_is_unchanged(tmp_path: Path) -> None:
    """루트가 하나면 그것 하나 — 종전 동작과 같아야 한다."""
    (tmp_path / "documents").mkdir()
    (tmp_path / "documents" / "a.md").write_text(
        DOC.format(num="111111111111", title="하나", body="본문."), encoding="utf-8")
    assert G._doc_roots(tmp_path) == [tmp_path]


def test_dictionary_per_root(tmp_path: Path) -> None:
    """루트마다 «자기» 사전을 갖는다 — 흡수한 것이 단독으로도 서야 한다."""
    root = _mk(tmp_path)
    subprocess.run([sys.executable, str(ROOT / "scripts" / "gen_tags.py"),
                    "--root", str(root)], capture_output=True)
    assert (root / "documents" / "Tag.md").is_file()
    assert (root / "sub" / "documents" / "Tag.md").is_file()


def test_root_discovery_never_blocks(tmp_path: Path) -> None:
    """🔴 판정을 못 하면 «막지 않고» 루트 하나로 물러선다 ([SR-27])."""
    assert G._doc_roots(tmp_path) == [tmp_path]     # `documents/` 조차 없다
