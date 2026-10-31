# -*- coding: utf-8 -*-
"""나뉜 문서의 조각까지 절을 찾고 · git 이 무시하는 소스를 읽지 않는다 (doc_checker Phase 266 · 대기열 Q-345).

🔴 셋 다 «검사가 조용히 틀리는» 갈래다 — 고치기 전에는 오류 없이 엉뚱한 답을 냈다.
   1. 대응표 첫 칸을 백틱으로 싼 진입점(`` `§3 · §9` ``)이 절 노드로 안 잡혀, 조각에만 있는 절이 «없는 절» 이 됐다.
   2. 표지 뒤 참조(`SyRS §N`)가 진입 파일 하나만 봤다 — 파일 링크 · 이름 갈래는 이미 조각까지 펼쳤다.
   3. 소스 목록이 `.gitignore` 에 든 파일까지 읽었다 — `R6` 만 «git 이 보는 파일» 을 썼다.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402

SPEC = "# 체계\n\n## 4.3 SSOT\n\n#### 4.3.1 Tag\n"
SYS_ENTRY = ("| 절 | 무엇 | 파일 |\n|---|---|---|\n"
             "| §4.3 | 가리킴 | [04b_reference.md](04b_reference.md) |\n")

# triangle_game 의 나뉜 설계 꼴 — 첫 칸을 백틱으로 쌌다(2026-10-31 · `main2` `2543c7cc`)
AUTH_ENTRY = ("---\ntype: sdd\nstatus: draft\nentrypoint: directory\n---\n\n# SDD_Auth\n\n"
              "## 1. 개요\n\n"
              "| 절 | 무엇 | 파일 |\n|---|---|---|\n"
              "| `§3 · §9` | Apple 연동 | [030_apple](020_SDD_Auth/030_apple.md) |\n")
AUTH_PIECE = "---\ntype: sdd\nstatus: draft\n---\n\n## 3. Apple 연동\n\n### 3.1 바깥 브라우저\n"

# 이 저장소의 나뉜 요구 문서 꼴 — 표지 `SyRS` 가 진입 파일을 가리킨다
SYRS_ENTRY = ("---\ntype: syrs\nstatus: draft\nentrypoint: directory\n---\n\n# SyRS\n\n"
              "## 1. 개요\n\n"
              "| 절 | 무엇 | 파일 |\n|---|---|---|\n"
              "| §3 | 경계 | [030_boundary](000_SyRS_x/030_boundary.md) |\n")
SYRS_PIECE = "---\ntype: syrs\nstatus: draft\n---\n\n## 3. 경계\n\n### 3.2 하지 않는 것\n"


def _put(root: Path, rel: str, text: str) -> Path:
    f = root / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_bytes(text.encode("utf-8"))
    return f


def _clear() -> None:
    for fn in (C._ref_targets, C._section_index, C._name_index, C._anchored_nums, C._label_tail,
               C._node_folders, C._doc_type, C._anchor_files):
        fn.cache_clear()
    C._ENTRY_CACHE.clear()


def _repo(tmp: Path, docs: dict, src: str = "", src_rel: str = "scripts/tool.py") -> Path:
    _put(tmp, "documents/documentation_system/04b_reference.md", SPEC)
    _put(tmp, "documents/documentation_system/README.md", SYS_ENTRY)
    for rel, text in docs.items():
        _put(tmp, rel, text)
    if src:
        _put(tmp, src_rel, src)
    _clear()
    return tmp


AUTH = {"documents/SDD/020_SDD_Auth.md": AUTH_ENTRY,
        "documents/SDD/020_SDD_Auth/030_apple.md": AUTH_PIECE}
SYRS = {"documents/SyRS/000_SyRS_x.md": SYRS_ENTRY,
        "documents/SyRS/000_SyRS_x/030_boundary.md": SYRS_PIECE}


# ── 1. 백틱으로 싼 첫 칸도 절 노드다 ─────────────────────────────────

def test_backticked_first_cell_makes_a_section_node(tmp_path):
    root = _repo(tmp_path, AUTH)
    nodes = C.section_node_dirs(root, root / "documents")
    assert root / "documents" / "SDD" / "020_SDD_Auth" in nodes


def test_name_ref_finds_section_in_backticked_split_design(tmp_path):
    """본 시험 — 표본 `SDD_Auth §3.1` 은 조각에만 있다. 살아 있다."""
    root = _repo(tmp_path, AUTH, "# 데스크톱 로그인 통로(SDD_Auth §3.1)\n")
    assert C.check_source_refs(root) == []


def test_name_ref_to_missing_section_still_alerts(tmp_path):
    """대조군 — 어디에도 없는 절은 여전히 운다."""
    root = _repo(tmp_path, AUTH, "# 데스크톱 로그인 통로(SDD_Auth §3.7)\n")
    assert [x.code for x in C.check_source_refs(root)] == ["R3"]


def test_table_row_without_section_mark_is_not_a_node(tmp_path):
    """대조군 — 첫 칸이 `§N` 꼴이 아니면(목록 노드) 백틱이 있어도 절 노드가 아니다."""
    entry = AUTH_ENTRY.replace("`§3 · §9`", "`apple`")
    root = _repo(tmp_path, {"documents/SDD/020_SDD_Auth.md": entry,
                            "documents/SDD/020_SDD_Auth/030_apple.md": AUTH_PIECE})
    assert root / "documents" / "SDD" / "020_SDD_Auth" not in C.section_node_dirs(root, root / "documents")


# ── 2. 표지 뒤도 진입점이면 조각까지 본다 ───────────────────────────

def test_label_ref_in_source_finds_section_in_piece(tmp_path):
    root = _repo(tmp_path, SYRS, "# 경계는 SyRS §3.2 가 갖는다\n")
    assert C.check_source_refs(root) == []


def test_label_ref_in_source_to_missing_section_still_alerts(tmp_path):
    root = _repo(tmp_path, SYRS, "# 경계는 SyRS §3.9 가 갖는다\n")
    assert [x.code for x in C.check_source_refs(root)] == ["R3"]


def test_label_ref_in_document_finds_section_in_piece(tmp_path):
    """문서 입구도 같은 핵심을 쓴다 — `R2` 가 조각의 절을 산 것으로 본다."""
    doc = "---\ntype: work_plan\nstatus: draft\nupdated: 2026-10-31\n---\n\n# 계획\n\n경계는 SyRS §3.2 가 갖는다.\n"
    root = _repo(tmp_path, {**SYRS, "documents/plan.md": doc})
    assert C.check_section_refs(C.load(root / "documents" / "plan.md", root), root) == []


def test_label_ref_in_document_to_missing_section_still_alerts(tmp_path):
    doc = "---\ntype: work_plan\nstatus: draft\nupdated: 2026-10-31\n---\n\n# 계획\n\n경계는 SyRS §3.9 가 갖는다.\n"
    root = _repo(tmp_path, {**SYRS, "documents/plan.md": doc})
    assert [x.code for x in C.check_section_refs(C.load(root / "documents" / "plan.md", root), root)] == ["R2"]


# ── 3. 소스 목록은 git 이 보는 파일만 ────────────────────────────────

def _git(root: Path, *args: str) -> None:
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *args],
                   cwd=str(root), check=True, capture_output=True)


def _git_repo(tmp: Path) -> Path:
    root = _repo(tmp, {}, "# 규격은 체계 §4.3.1 이 갖는다\n")
    _put(root, "scripts/dump/old.py", "# 규격은 체계 §4.3.9 가 갖는다\n")    # 무시된 덤프 — 죽은 참조
    _put(root, ".gitignore", "scripts/dump/\n")
    _git(root, "init", "-q")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    return root


def test_ignored_source_is_not_listed(tmp_path):
    root = _git_repo(tmp_path)
    names = [f.relative_to(root).as_posix() for f in C.source_files(root)]
    assert names == ["scripts/tool.py"]


def test_ignored_source_is_not_checked(tmp_path):
    """부르는 쪽 하나로 본다 — 무시된 파일의 죽은 참조는 `R3` 가 읽지 않는다."""
    assert C.check_source_refs(_git_repo(tmp_path)) == []


def test_new_untracked_source_is_still_listed(tmp_path):
    """대조군 — 새로 만들었지만 무시되지 않은 파일은 «git 이 보는 파일» 이다."""
    root = _git_repo(tmp_path)
    _put(root, "scripts/new.py", "# 규격은 체계 §4.3.9 가 갖는다\n")
    assert [x.code for x in C.check_source_refs(root)] == ["R3"]


def test_outside_git_lists_every_source(tmp_path):
    """git 밖이면 지금처럼 다 읽는다 — 거를 근거가 없다."""
    root = _repo(tmp_path, {}, "# 규격은 체계 §4.3.1 이 갖는다\n")
    _put(root, "scripts/dump/old.py", "# 규격은 체계 §4.3.9 가 갖는다\n")
    _put(root, ".gitignore", "scripts/dump/\n")
    if C._git_visible(root) is not None:
        return                          # 임시 폴더가 어떤 git 작업 트리 안에 있다 — 이 장치에서는 잴 수 없다
    assert len(C.source_files(root)) == 2
