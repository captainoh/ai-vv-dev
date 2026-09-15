# -*- coding: utf-8 -*-
"""닻 자리는 파일 하나여도 된다 (Q-261 · 2026-09-15 · SDD §13.3.1 · SyRS SR-64).

🔴 읽는 쪽이 셋이다 — Tag 판정(`D15`·`D37`) · 판독기의 닻 수집 · 사전 생성기의 훑기.
   한쪽만 파일 칸을 읽으면 같은 번호가 사전에는 있고 판정에서는 «닻이 없다» 가 된다.
   그래서 셋을 «따로» 잰다.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402
import gen_tags as G  # noqa: E402

NUM = "444444444444"
README = f"# 도구\n\n## 6 함정 [README §6]<!--t{NUM}-->\n\n본문\n"


def _repo(tmp: Path, entry: bool, extra: list | None = None) -> Path:
    """루트 `README.md` 의 절에 닻이 있는 저장소 — `entry` 면 그 파일을 닻 자리로 밝힌다."""
    (tmp / "documents").mkdir(parents=True, exist_ok=True)
    (tmp / "documents" / "a.md").write_bytes("# A\n\n본문\n".encode("utf-8"))
    (tmp / "README.md").write_bytes(README.encode("utf-8"))
    if entry or extra is not None:
        cfg = {"anchor_extra": extra if extra is not None else ["README.md"]}
        (tmp / ".doccheck.json").write_bytes(json.dumps(cfg).encode("utf-8"))
    for fn in vars(C).values():
        if callable(getattr(fn, "cache_clear", None)):
            fn.cache_clear()
    return tmp


def _source(root: Path, line: str) -> list:
    d = root / "scripts"
    d.mkdir(parents=True, exist_ok=True)
    (d / "tool.py").write_bytes(line.encode("utf-8"))
    return C.check_source_refs(root)


def _doc_ref(root: Path, body: str) -> list:
    (root / "documents" / "b.md").write_bytes(body.encode("utf-8"))
    return [f for f in C.check_tags(root, root / "documents") if f.code == "D37"]


# ── 소스 — `검사 R3` ──────────────────────────────────────────────────
def test_source_key_to_root_readme_is_r3_without_entry(tmp_path):
    """재현 — 루트 문서의 닻은 닻 자리 밖이라, 밝히지 않으면 안 풀린다."""
    f = _source(_repo(tmp_path, entry=False), f"# [README §6]<!--r{NUM}--> 함정\n")
    assert [x.code for x in f] == ["R3"]


def test_source_key_to_root_readme_is_silent_with_entry(tmp_path):
    """대조군 — 그 파일을 닻 자리로 밝히면 풀린다."""
    assert _source(_repo(tmp_path, entry=True), f"# [README §6]<!--r{NUM}--> 함정\n") == []


# ── 문서 — `검사 D37` ─────────────────────────────────────────────────
def test_doc_ref_to_root_readme_resolves_with_entry(tmp_path):
    """재현(SR-64 검증) — 파일 칸의 닻이 판정에 들고 그것을 가리키는 참조가 풀린다."""
    assert _doc_ref(_repo(tmp_path, entry=True), f"# B\n\n[README §6]<!--r{NUM}--> 를 본다\n") == []


def test_doc_ref_to_root_readme_is_d37_without_entry(tmp_path):
    """대조군 — 밝히지 않으면 어느 층에서도 못 푼다."""
    f = _doc_ref(_repo(tmp_path, entry=False), f"# B\n\n[README §6]<!--r{NUM}--> 를 본다\n")
    assert len(f) == 1


def test_file_entry_is_judged_by_the_main_axis(tmp_path):
    """재현 — 파일 칸도 폴더 칸과 같이 주 축의 Tag 판정을 받는다."""
    root = _repo(tmp_path, entry=True)
    (root / "README.md").write_bytes((README + "[없는 곳]<!--r777777777777-->\n").encode("utf-8"))
    f = [x for x in C.check_tags(root, root / "documents") if x.code == "D37"]
    assert [x.path for x in f] == ["README.md"]


# ── 판독기의 닻 수집 ──────────────────────────────────────────────────
def test_reader_anchor_collection_reads_file_entry(tmp_path):
    """재현 — 판독기가 파일 칸의 절 닻을 거둔다."""
    root = _repo(tmp_path, entry=True)
    assert NUM in C._anchor_files(str(root))


def test_reader_anchor_collection_follows_config(tmp_path):
    """재현 — 코드에 적힌 폴더가 아니라 설정의 목록을 쓴다. 설정 밖 폴더는 거두지 않는다."""
    root = _repo(tmp_path, entry=True)
    (root / "directives").mkdir()
    (root / "directives" / "d.md").write_bytes("# D\n\n## 1 규칙 <!--t555555555555-->\n".encode("utf-8"))
    assert "555555555555" not in C._anchor_files(str(root))


def test_missing_or_non_md_entry_is_skipped(tmp_path):
    """대조군 — 없는 칸 · `.md` 가 아닌 칸은 건너뛴다. 멈추지 않는다."""
    root = _repo(tmp_path, entry=False, extra=["nope.md", "notes.txt"])
    (root / "notes.txt").write_bytes("<!--t666666666666-->\n".encode("utf-8"))
    assert "666666666666" not in C._anchor_files(str(root))
    assert C.check_tags(root, root / "documents") == []


# ── 사전 생성기 ───────────────────────────────────────────────────────
def test_gen_tags_scan_reads_file_entry(tmp_path):
    """재현 — 사전이 파일 칸의 닻을 담아야 `--resolve` 가 푼다."""
    anchors, _ = G.scan(_repo(tmp_path, entry=True))
    assert NUM in {a["num"] for a in anchors}


def test_plant_does_not_touch_file_entry(tmp_path):
    """대조군 — 파일 칸에 파일 닻을 심지 않는다. 심기는 `documents/` 만 돈다."""
    root = _repo(tmp_path, entry=True)
    G.plant_all(root / "documents", root, set())
    assert (root / "README.md").read_bytes() == README.encode("utf-8")
