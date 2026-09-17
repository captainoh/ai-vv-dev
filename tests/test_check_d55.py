# -*- coding: utf-8 -*-
"""`검사 D55` — 새 대기열 번호는 «이 저장소가 발급한» 것 다음이다 (SyRS SR-125 · SDD_RM §21).

🔴 [SR-125] 의 검증 첫 줄을 그대로 시험한다 — «밖 저장소의 번호만 담은 문서를 더해도
   다음 번호가 그대로인가». 그것이 2026-09-17 오염 사고의 역이다.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402

LF = chr(10)


def _git(root: Path, *args: str) -> None:
    subprocess.run(["git", *args], cwd=str(root), capture_output=True, check=False)


def _task(rows: str) -> str:
    return LF.join((
        "---", "type: task_queue", "updated: 2026-09-17", "status: reviewed", "---", "",
        "# 대기열", "", "## 1. 진행 중", "", "## 2. 예정", "",
        "| 항목 | 목적 | 차단 요소 |", "|---|---|---|",
    )) + LF + rows + LF + LF + "## 3. 완료" + LF


def _row(n: int, num: str) -> str:
    return f"| [Q-{n}]<!--t{num}--> | 무엇을 한다 | **차단 없음** |"


def _seed(root: Path, rows: str) -> Path:
    """커밋된 판을 만든다 — «새로 쓴 줄» 판정의 바탕이다."""
    docs = root / "documents"
    docs.mkdir(parents=True, exist_ok=True)
    task = docs / "Project_Task.md"
    task.write_bytes(_task(rows).encode("utf-8"))
    _git(root, "init", "-q")
    _git(root, "config", "user.email", "t@t")
    _git(root, "config", "user.name", "t")
    _git(root, "add", "-A")
    _git(root, "commit", "-qm", "seed")
    return task


def _run(root: Path):
    return C.check_queue_issue(root, root / "documents")


def _add(task: Path, row: str) -> None:
    s = task.read_bytes().decode("utf-8")
    i = s.rindex("## 3. 완료")
    task.write_bytes((s[:i] + row + LF + LF + s[i:]).encode("utf-8"))


BASE = _row(10, "111111111111") + LF + _row(11, "222222222222")


def test_발급한_것_다음이면_조용하다(tmp_path):
    task = _seed(tmp_path, BASE)
    _add(task, _row(12, "333333333333"))
    assert _run(tmp_path) == []


def test_건너뛴_번호는_뜬다(tmp_path):
    task = _seed(tmp_path, BASE)
    _add(task, _row(257, "333333333333"))
    out = _run(tmp_path)
    assert len(out) == 1 and out[0].code == "D55"
    assert "건너뛰었다" in out[0].message and "Q-11" in out[0].message


def test_되돌아간_번호도_뜬다(tmp_path):
    task = _seed(tmp_path, BASE)
    _add(task, _row(3, "333333333333"))
    out = _run(tmp_path)
    assert len(out) == 1 and "되돌아갔다" in out[0].message


def test_이미_적혀_있던_번호에서는_침묵한다(tmp_path):
    """소급하지 않는다 — 그때의 사실이다(작업 원칙 WP-21)."""
    _seed(tmp_path, _row(10, "111111111111") + LF + _row(99, "222222222222"))
    assert _run(tmp_path) == []


def test_밖_저장소의_맨_번호는_최대를_올리지_않는다(tmp_path):
    """[SR-125] 의 검증 첫 줄 — 그것이 2026-09-17 사고의 원인이다."""
    task = _seed(tmp_path, BASE)
    (tmp_path / "documents" / "transfer.md").write_bytes(
        ("밖 저장소로 이관했다 — 그쪽 Q-999 가 받는다." + LF).encode("utf-8"))
    _add(task, _row(12, "333333333333"))
    assert _run(tmp_path) == []          # 맨 번호 Q-999 를 세었다면 여기서 뜬다


def test_git_이_답하지_못하면_판정하지_않는다(tmp_path):
    docs = tmp_path / "documents"
    docs.mkdir(parents=True)
    (docs / "Project_Task.md").write_bytes(_task(_row(500, "111111111111")).encode("utf-8"))
    assert _run(tmp_path) == []          # git 저장소가 아니다


def test_대기열_파일이_없으면_조용하다(tmp_path):
    (tmp_path / "documents").mkdir(parents=True)
    assert _run(tmp_path) == []
