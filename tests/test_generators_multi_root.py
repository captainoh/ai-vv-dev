# -*- coding: utf-8 -*-
"""생성기 넷이 «루트마다» 돈다 (`Q-125` · 2026-08-27).

🔴 종전에는 `<root>/documents` **하나**만 훑아, subtree 로 흡수한 module 의
   색인·발췌가 **통째로 빠졌다.** `gen_tags` 는 279차에 맞췄고 **넷만 남아 있었다.**

🔴 **발견 경로가 없었다** — `check_all` 8단계는 `check_docs --all-roots` 뿐이라
   흡수 뒤에도 «넷이 못 본다» 를 아무도 알리지 않는다.

🔴 판정을 **베끼지 않는다** — 다섯이 `check_docs.doc_roots_or_self` 하나를 부른다.
   사본을 두면 도구마다 «다른 루트 집합» 을 본다.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import check_docs as C  # noqa: E402
import gen_changelog_index as GC  # noqa: E402
import gen_module_task as GM  # noqa: E402
import gen_tags as GT  # noqa: E402
import gen_work_task_index as GW  # noqa: E402
import gen_works_index as GI  # noqa: E402

FIVE = (GC, GM, GT, GW, GI)


def _two_roots(tmp: Path) -> Path:
    (tmp / "documents").mkdir(parents=True)
    (tmp / "sub" / "documents").mkdir(parents=True)
    (tmp / "documents" / "a.md").write_text("# 최상위\n", encoding="utf-8")
    (tmp / "sub" / "documents" / "b.md").write_text("# 흡수한 module\n", encoding="utf-8")
    for c in (["init", "-q", "."], ["add", "-A"],
              ["-c", "user.email=t@t", "-c", "user.name=t", "commit", "-qm", "x"]):
        subprocess.run(["git", *c], cwd=str(tmp), capture_output=True)
    return tmp


def test_every_generator_sees_both_roots(tmp_path: Path) -> None:
    """🔴 이 시험이 막는 실제 결함 — 흡수한 module 이 통째로 안 보이던 것."""
    root = _two_roots(tmp_path)
    for mod in FIVE:
        got = mod._doc_roots(root)
        assert len(got) == 2, f"{mod.__name__} 이 루트 하나만 봤다: {got}"


def test_single_root_is_unchanged(tmp_path: Path) -> None:
    """루트가 하나면 그것 하나 — 종전 동작과 같아야 한다."""
    (tmp_path / "documents").mkdir()
    (tmp_path / "documents" / "a.md").write_text("# 하나\n", encoding="utf-8")
    for mod in FIVE:
        assert mod._doc_roots(tmp_path) == [tmp_path], mod.__name__


def test_discovery_never_blocks(tmp_path: Path) -> None:
    """🔴 판정을 못 하면 «막지 않고» 루트 하나로 물러선다 ([SR-27])."""
    for mod in FIVE:
        assert mod._doc_roots(tmp_path) == [tmp_path], mod.__name__


def test_no_copy_of_the_judgement(tmp_path: Path) -> None:
    """다섯이 **같은 자리**를 부른다 — 사본을 두면 서로 다른 루트 집합을 본다."""
    root = _two_roots(tmp_path)
    common = C.doc_roots_or_self(root)
    for mod in FIVE:
        assert mod._doc_roots(root) == common, mod.__name__
