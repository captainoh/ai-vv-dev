# -*- coding: utf-8 -*-
"""닻이 «겹친» 동안 생성기가 무엇을 하나 (2026-09-02 · Q-192).

🔴 닻 승계 중에는 예정 줄과 항목 파일이 «잠깐» 같은 번호를 갖는다.
   그때 사전을 「마지막이 이긴다」로 만들면 파일 정렬상 예정 줄이 이겨,
   색인 행의 별명과 경로가 그쪽으로 끌려간다 — 실측에서 «링크가 부서졌다».

🔴 재는 것은 「고쳐 주나」가 아니라 **「안 건드리나」** 다.
   어느 닻이 옳은지는 맥락이라 기계가 못 고른다([SR-28]) — 자리는 `검사 D15` 가 짚는다.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import message_assert as MA  # noqa: E402

NL = chr(10)
REPO = Path(__file__).resolve().parent.parent
GEN = REPO / "scripts" / "gen_tags.py"
N = "999999999999"
ROW = "| 1 | 2026-09-02 | [무언가를 정했다](completed_001_030/entry_a.md)<!--r" + N + "--> | — |"
QUEUE = "| [Q-999]<!--t" + N + "--> | **무언가를 정한다** | 차단 없음 |"


def _seed(tmp: Path, queue: bool) -> Path:
    d = tmp / "documents"
    (d / "Project_Task" / "completed_001_030").mkdir(parents=True, exist_ok=True)
    task = ["---", "type: project_task", "updated: 2026-09-02", "status: reviewed",
            "tag: t111111111111", "---", "", "# 진척", "", "| 항목 | 내용 |", "|---|---|",
            "| 성격 | 시험 |", "", "## 2. 예정", "", "| 항목 | 목적 | 상태 |", "|---|---|---|"]
    if queue:
        task.append(QUEUE)
    task += ["", "## 변경이력", "", "- **2026-09-02** — 만들었다", ""]
    (d / "Project_Task.md").write_bytes(NL.join(task).encode("utf-8"))
    (d / "Project_Task" / "completed_001_030.md").write_bytes(NL.join([
        "---", "type: completed", "updated: 2026-09-02", "status: reviewed",
        "tag: t222222222222", "---", "", "# 완료 색인", "", "| 항목 | 내용 |", "|---|---|",
        "| 성격 | 색인 |", "", "| 차수 | 날짜 | 항목 | module |", "|---:|---|---|---|",
        ROW, "", "## 변경이력", "", "- **2026-09-02** — 만들었다", ""]).encode("utf-8"))
    (d / "Project_Task" / "completed_001_030" / "entry_a.md").write_bytes(NL.join([
        "---", "type: completed_entry", "updated: 2026-09-02", "status: reviewed",
        "tag: t" + N, "---", "", "# 1차 — 무언가를 정했다 (2026-09-02)", "",
        "| 항목 | 내용 |", "|---|---|", "| 성격 | 그때의 사실 |", "", "## 무엇을 했나", "",
        "정했다.", ""]).encode("utf-8"))
    return tmp


def _run(root: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(GEN), "--root", str(root), *args],
                          capture_output=True, text=True, encoding="utf-8")


def _row(root: Path) -> str:
    p = root / "documents" / "Project_Task" / "completed_001_030.md"
    return [l for l in p.read_text(encoding="utf-8").split(NL) if l.startswith("| 1 |")][0]


def test_겹친_동안_색인_행을_안_건드린다(tmp_path: Path) -> None:
    root = _seed(tmp_path, queue=True)
    _run(root, "--sync-refs")
    assert _row(root) == ROW


def test_겹친_것을_알린다(tmp_path: Path) -> None:
    root = _seed(tmp_path, queue=True)
    err = _run(root, "--sync-refs").stderr
    assert MA.has_parts(err, "gen_tags.dup_untouched"), err


def test_죽은_열쇠로_오보하지_않는다(tmp_path: Path) -> None:
    """🔴 이 «고침» 이 스스로 만든 곁가지를 가둔다 — 고치기 전에는 안 물었다.

    번호를 사전에서 빼면 참조가 «못 찾은» 것이 되어 「그 절이 사라졌다」로 적힌다.
    죽은 것이 아니라 «모호한» 것이고, 자리는 `검사 D15` 가 짚는다.
    """
    root = _seed(tmp_path, queue=True)
    err = _run(root, "--sync-refs").stderr
    assert MA.message_head("gen_tags.dead") not in err


def test_겹침이_풀리면_경로를_다시_채운다(tmp_path: Path) -> None:
    root = _seed(tmp_path, queue=False)
    p = root / "documents" / "Project_Task" / "completed_001_030.md"
    t = p.read_text(encoding="utf-8").replace("completed_001_030/entry_a.md", "낡은/자리.md")
    p.write_bytes(t.encode("utf-8"))
    _run(root, "--sync-refs")
    assert "completed_001_030/entry_a.md" in _row(root)


def test_겹치지_않으면_그대로_통과한다(tmp_path: Path) -> None:
    root = _seed(tmp_path, queue=False)
    _run(root, "--sync-refs")
    assert _row(root) == ROW
