# -*- coding: utf-8 -*-
"""접두형 참조를 «별명 내포형» 으로 옮긴다 (체계 §4.3.1 · v8.105).

🔴 지우는 작업이라 위험이 «덜 옮겼나» 가 아니라 **«더 옮겼나»** 다.
   그래서 대조군 둘(기록 행 · 코드 span)이 본 시험만큼 중요하다.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

NUM = "478213905566"
GEN = Path(__file__).resolve().parent.parent / "scripts" / "gen_tags.py"
FM = "---\ntype: reference\nupdated: 2026-08-22\nstatus: draft\n---\n\n# 문서\n\n"


def _repo(tmp: Path, body: str) -> Path:
    docs = tmp / "documents"
    (docs / "documentation_system").mkdir(parents=True)
    (docs / "documentation_system" / "03b.md").write_bytes(
        f"## 9.9 새 이름 [체계 §9.9]<!--t{NUM}-->\n".encode("utf-8"))
    f = docs / "a.md"
    f.write_bytes((FM + body).encode("utf-8"))
    return f


def _sync(root: Path) -> None:
    subprocess.run([sys.executable, str(GEN), "--root", str(root), "--sync-refs"],
                   capture_output=True, text=True, encoding="utf-8")


def test_prefix_form_moves_into_the_alias(tmp_path: Path) -> None:
    """본 시험 — 접두를 떼고 별명 안으로 옮긴다."""
    f = _repo(tmp_path, f"본문: 체계 §1.1[옛이름]<!--r{NUM}--> 다\n")
    _sync(tmp_path)
    got = f.read_text(encoding="utf-8")
    assert f"[체계 §9.9]<!--r{NUM}-->" in got, got
    assert "체계 §9.9[" not in got, got          # 접두가 남지 않았다


def test_record_row_is_left_alone(tmp_path: Path) -> None:
    """🔴 대조군 — 「대상」 기록 행은 «그때 무엇을 고쳤나» 다. 손대지 않는다."""
    row = f"| **변경 대상** | 체계 §1.1[옛이름]<!--r{NUM}--> |\n"
    f = _repo(tmp_path, row)
    _sync(tmp_path)
    assert row.strip() in f.read_text(encoding="utf-8")


def test_code_span_branch_still_runs(tmp_path: Path) -> None:
    """🔴 대조군 — 백틱 «안» 의 절 번호는 여전히 맞춰야 한다."""
    f = _repo(tmp_path, f"span: `체계 §1.1 참조`[옛이름]<!--r{NUM}--> 다\n")
    _sync(tmp_path)
    got = f.read_text(encoding="utf-8")
    assert "`체계 §9.9 참조`" in got, got


def test_migration_is_idempotent(tmp_path: Path) -> None:
    """두 번째 실행이 아무것도 안 바꾼다."""
    f = _repo(tmp_path, f"본문: 체계 §1.1[옛이름]<!--r{NUM}--> 다\n")
    _sync(tmp_path)
    once = f.read_text(encoding="utf-8")
    _sync(tmp_path)
    assert f.read_text(encoding="utf-8") == once
