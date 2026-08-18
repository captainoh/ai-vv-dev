# -*- coding: utf-8 -*-
"""`gen_tags.py` — Tag 사전이 실물을 그대로 비추는가 (체계 §4.3.2).

🔴 재는 것은 «표가 예쁜가» 가 아니라 **무엇을 세고 무엇을 안 세는가** 다.
   코드 펜스 안 예시를 세면 체계 문서가 자기 규격을 적을 때마다 사전이 오염된다.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
GEN = REPO / "scripts" / "gen_tags.py"

ANCHOR = "[구성]<!--t478213905566-->"
REF = "[구성]<!--r478213905566-->"
EMPTY = "아직 심은 Tag 가 없다"


def _repo(tmp: Path, files: dict[str, str]) -> Path:
    docs = tmp / "documents"
    for rel, body in files.items():
        p = docs / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(body.encode("utf-8"))
    return tmp


def _run(root: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(GEN), "--root", str(root), *args],
                          capture_output=True, text=True, encoding="utf-8")


def _dict_of(root: Path) -> Path:
    return root / "documents" / "Tag.md"


def test_repo_without_tags_gets_no_dictionary(tmp_path: Path) -> None:
    """Tag 를 안 쓰는 저장소에 사전을 «만들어 주지» 않는다 — 빈 골격이 된다."""
    root = _repo(tmp_path, {"a.md": "# 없다\n"})
    assert _run(root).returncode == 0
    assert not _dict_of(root).exists()


def test_existing_dictionary_empties_when_anchors_go(tmp_path: Path) -> None:
    """한 번 생긴 사전은 «빈 표» 로 남는다 — 지우면 그 자리가 사라진다."""
    root = _repo(tmp_path, {"a.md": "# 문서\n\n## 절 " + ANCHOR + "\n"})
    _run(root)
    (root / "documents" / "a.md").write_bytes("# 문서\n".encode("utf-8"))
    _run(root)
    assert EMPTY in _dict_of(root).read_text(encoding="utf-8")


def test_anchor_is_collected(tmp_path: Path) -> None:
    root = _repo(tmp_path, {"a.md": "# 문서\n\n## 어떤 절 " + ANCHOR + "\n\n본문.\n"})
    _run(root)
    out = _dict_of(root).read_text(encoding="utf-8")
    assert "478213905566" in out and "구성" in out


def test_fenced_example_is_not_collected(tmp_path: Path) -> None:
    """코드 펜스 안은 «예시» 다 — 세면 규격 문서가 자기를 오염시킨다."""
    body = "# 문서\n\n```markdown\n## 예시 " + ANCHOR + "\n```\n"
    root = _repo(tmp_path, {"a.md": body})
    _run(root)
    assert not _dict_of(root).exists()


def test_reference_count(tmp_path: Path) -> None:
    root = _repo(tmp_path, {
        "a.md": "# 원문\n\n## 절 " + ANCHOR + "\n",
        "b.md": "# 참조\n\n하나 " + REF + "\n\n둘 " + REF + "\n",
    })
    _run(root)
    assert "| 2 |" in _dict_of(root).read_text(encoding="utf-8")


def test_check_is_quiet_when_current(tmp_path: Path) -> None:
    root = _repo(tmp_path, {"a.md": "# 문서\n\n## 절 " + ANCHOR + "\n"})
    _run(root)
    assert _run(root, "--check").returncode == 0


def test_check_fails_when_stale(tmp_path: Path) -> None:
    """시험이 성립하는지 — 어긋나면 «실제로» 1 로 죽어야 한다."""
    root = _repo(tmp_path, {"a.md": "# 문서\n\n## 절 " + ANCHOR + "\n"})
    _run(root)
    (root / "documents" / "b.md").write_bytes(
        "# 둘\n\n## 다른 절 [마감]<!--t903117264480-->\n".encode("utf-8"))
    assert _run(root, "--check").returncode == 1


def test_rename_propagates_the_alias(tmp_path: Path) -> None:
    root = _repo(tmp_path, {
        "a.md": "# 원문\n\n## 절 " + ANCHOR + "\n",
        "b.md": "# 참조\n\n[틀린별명]<!--r478213905566-->\n",
    })
    assert _run(root, "--rename").returncode == 0
    assert REF in (root / "documents" / "b.md").read_text(encoding="utf-8")


def test_short_or_hyphenated_numbers_are_ignored(tmp_path: Path) -> None:
    """규격 밖 표기는 사전에 들이지 않는다 — 검사 D15 가 따로 잡는다."""
    root = _repo(tmp_path, {
        "a.md": "# 문서\n\n## 짧다 [x]<!--t47821390556-->\n\n## 하이픈 [y]<!--t478213-905566-->\n",
    })
    _run(root)
    assert not _dict_of(root).exists()


def test_written_as_lf(tmp_path: Path) -> None:
    """Windows 에서 CRLF 로 되쓰면 매번 «갱신» 이 된다."""
    root = _repo(tmp_path, {"a.md": "# 문서\n\n## 절 " + ANCHOR + "\n"})
    _run(root)
    assert b"\r\n" not in _dict_of(root).read_bytes()


def test_section_title_is_recorded(tmp_path: Path) -> None:
    """어느 «절» 에 있는지 사전이 밝힌다 — 파일만으로는 못 찾는다."""
    root = _repo(tmp_path, {"a.md": "# 문서\n\n## 3.7.3 문서 구성 " + ANCHOR + "\n\n본문.\n"})
    _run(root)
    assert "3.7.3 문서 구성" in _dict_of(root).read_text(encoding="utf-8")


def test_anchor_markup_is_stripped_from_the_section_cell(tmp_path: Path) -> None:
    """절 칸에 닻 표기를 그대로 두면 별명이 두 번 보인다."""
    root = _repo(tmp_path, {"a.md": "# 문서\n\n## 3.7.3 문서 구성 " + ANCHOR + "\n"})
    _run(root)
    assert "<!--t478213905566-->" not in _dict_of(root).read_text(encoding="utf-8")


def test_section_falls_back_when_no_heading(tmp_path: Path) -> None:
    """제목 없이 문장에 붙은 닻도 사전에 든다."""
    root = _repo(tmp_path, {"a.md": "닻만 있는 문장 " + ANCHOR + "\n"})
    _run(root)
    assert "478213905566" in _dict_of(root).read_text(encoding="utf-8")
