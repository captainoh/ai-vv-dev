# -*- coding: utf-8 -*-
"""`검사 D47` — 배포되는 자산의 «파일» 지목 (SR-106 · SDD §16.4 · DD-RM-37).

🔴 `검사 D22` 와 «축이 다르다» — 저쪽은 «절» 지목, 이쪽은 «파일» 지목이다.
   겹쳐 재면 같은 자리가 두 번 울어 사람이 하나를 오탐으로 판정한다.

침묵해야 하는 자리 넷을 «각각» 잰다 — 넷을 안 거르면 검사가 그 자리에서 죽는다.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402

TARGET = """---
type: reference
updated: 2026-09-09
status: reviewed
tag: t111222333444
---

# 대상
"""


def _run(tmp: Path, body: str, *, target: str = TARGET) -> list[str]:
    (tmp / "documents").mkdir(parents=True, exist_ok=True)
    if target:
        (tmp / "documents" / "target.md").write_text(target, encoding="utf-8")
    d = tmp / "skills" / "probe"
    d.mkdir(parents=True, exist_ok=True)
    f = d / "SKILL.md"
    f.write_text("---\nname: probe\ndescription: x\n---\n\n# probe\n\n" + body,
                 encoding="utf-8")
    doc = C.load(f, tmp)
    return [x.message for x in C.check_asset_doc_paths(doc, tmp)]


def test_열쇠_없는_파일_지목을_짚는다(tmp_path: Path) -> None:
    out = _run(tmp_path, "정본은 `documents/target.md` 다\n")
    assert out and "열쇠 없이" in out[0]


def test_열쇠가_있으면_조용하다(tmp_path: Path) -> None:
    assert not _run(tmp_path, "정본은 `documents/target.md`<!--r111222333444--> 다\n")


def test_죽은_이름을_짚는다(tmp_path: Path) -> None:
    out = _run(tmp_path, "정본은 `documents/없다.md` 다\n")
    assert out and "실물이 없다" in out[0]


def test_작업공간_기준_경로도_읽는다(tmp_path: Path) -> None:
    """🔴 실물이 그 꼴로 적혀 있었다 — 저장소 기준만 보면 통째로 못 본다."""
    out = _run(tmp_path, f"정본은 `{tmp_path.name}/documents/target.md` 다\n")
    assert out and "열쇠 없이" in out[0]


def test_폴더_지목은_침묵한다(tmp_path: Path) -> None:
    assert not _run(tmp_path, "그 자리는 `documents/` 아래다\n")


def test_플레이스홀더는_침묵한다(tmp_path: Path) -> None:
    assert not _run(tmp_path, "`documents/<project>/x.md` 처럼 적는다\n")


def test_밖_저장소는_침묵한다(tmp_path: Path) -> None:
    """이 루트가 판정할 수 없다 — 없는 것을 결함으로 보고하면 곧 무시된다."""
    assert not _run(tmp_path, "`Dev_Wiki/documents/target.md` 를 본다\n")


def test_닻_없는_파일은_침묵한다(tmp_path: Path) -> None:
    """붙일 번호가 없다."""
    assert not _run(tmp_path, "정본은 `documents/target.md` 다\n",
                    target="---\ntype: reference\nupdated: 2026-09-09\n"
                           "status: reviewed\n---\n\n# 대상\n")


def test_배포되지_않는_자리는_대상이_아니다(tmp_path: Path) -> None:
    """🔴 `documents/` 안끼리는 도구가 이미 고친다 — 여기가 맡을 자리가 아니다."""
    (tmp_path / "documents").mkdir(parents=True, exist_ok=True)
    (tmp_path / "documents" / "target.md").write_text(TARGET, encoding="utf-8")
    f = tmp_path / "documents" / "other.md"
    f.write_text("---\ntype: reference\nupdated: 2026-09-09\nstatus: reviewed\n"
                 "---\n\n# 다른 문서\n\n정본은 `documents/target.md` 다\n",
                 encoding="utf-8")
    assert not C.check_asset_doc_paths(C.load(f, tmp_path), tmp_path)
