# -*- coding: utf-8 -*-
"""`검사 D23` — ADR 이 닫은 예정 항목이 §2 에 남았나 (예정 98 · 2026-08-25).

🔴 이 검사는 `ADR-0020` 이 세운 판정 축을 그대로 쓴다 — *"막으려는 경로가 도는가"*.
   그 항목이 낸 검사는 경로가 안 돌아 기각됐고, 이것은 **ADR 로 닫을 때마다** 돈다
   (실측 2026-08-25: 다섯 중 하나가 남아 있었다).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402

TASK = """---
type: project_task
updated: 2026-08-25
status: reviewed
---

# 진척

## 1. 진행 중

| 작업 | 상태 |
|---|---|
| 없다 | — |

## 2. 예정

| 번호 | 항목 | 상태 |
|---|---|---|
| **98** | 골격 완료 보고를 잴 것인가 | 판정 |
| **99** | 살아 있는 항목 | 착수 가능 |

## 3. 완료

- **2026-08-23** 무엇을 했다
"""


def _codes(tmp: Path, adr: str) -> list:
    docs = tmp / "documents"
    (docs / "Decisions").mkdir(parents=True, exist_ok=True)
    (docs / "Project_Task.md").write_bytes(TASK.encode("utf-8"))
    (docs / "Decisions" / "0020_x.md").write_bytes(adr.encode("utf-8"))
    return C.check_closed_queue_rows(tmp, docs)


HEAD = "---\ntype: decision\nupdated: 2026-08-23\nstatus: accepted\n---\n\n"


def test_rejected_item_still_in_queue_is_caught(tmp_path: Path) -> None:
    adr = HEAD + "# 0020 — 검사를 두지 않는다\n\n| **결정** | **두지 않는다.** 예정 98 이 낸 후보를 만들지 않는다 |\n"
    out = _codes(tmp_path, adr)
    assert len(out) == 1 and out[0].code == "D23", out
    assert "98" in out[0].message


def test_live_item_named_without_a_verdict_is_silent(tmp_path: Path) -> None:
    """🔴 그냥 «가리키는» ADR 은 대상이 아니다 — 기각형 낱말이 있어야 한다."""
    adr = HEAD + "# 0021 — 무엇을 정했다\n\n| **경위** | 예정 98 에서 왔다 |\n"
    assert _codes(tmp_path, adr) == []


def test_item_already_removed_is_silent(tmp_path: Path) -> None:
    adr = HEAD + "# 0013 — 예정 18 을 **지운다**\n\n| **결정** | 닫는다 |\n"
    assert _codes(tmp_path, adr) == []


def test_verdict_below_the_head_window_is_silent(tmp_path: Path) -> None:
    """머리글 밖의 회고 서술까지 세면 오탐이 난다."""
    adr = HEAD + "# 0022 — 다른 결정\n\n| **결정** | 무엇 |\n" + "\n" * 30 + "예정 98 을 기각했다\n"
    assert _codes(tmp_path, adr) == []


def test_fenced_example_is_ignored(tmp_path: Path) -> None:
    adr = HEAD + "# 0023 — 예시\n\n```markdown\n| **결정** | 예정 98 을 기각한다 |\n```\n"
    assert _codes(tmp_path, adr) == []


# ── 근거 둘째 — 닫힌 작업 계획서가 부른 번호 (2026-08-25) ────────────────
PLAN = """---
type: work_plan
updated: 2026-08-25
status: {status}
---

# 무엇을 한다

| 항목 | 내용 |
|------|------|
| **대기열** | {cell} |
"""


def _plan(tmp: Path, cell: str, status: str = "closed") -> list:
    docs = tmp / "documents"
    (docs / "Works" / "x").mkdir(parents=True, exist_ok=True)
    (docs / "Project_Task.md").write_bytes(TASK.encode("utf-8"))
    (docs / "Works" / "x" / "work_plan.md").write_bytes(
        PLAN.format(status=status, cell=cell).encode("utf-8"))
    return C.check_closed_queue_rows(tmp, docs)


def test_closed_plan_leaves_the_row_behind(tmp_path: Path) -> None:
    """🔴 심은 결함 — 실물이 0건이라 이 시험이 «잡는다» 를 보이는 유일한 자리다."""
    out = _plan(tmp_path, "`예정 98` — 새 번호를 내지 않는다")
    assert len(out) == 1 and out[0].code == "D23", out
    assert "98" in out[0].message


def test_open_plan_is_silent(tmp_path: Path) -> None:
    """아직 닫히지 않았으면 그 항목은 살아 있는 것이 맞다."""
    assert _plan(tmp_path, "`예정 98` — 새 번호를 내지 않는다", status="draft") == []


def test_partial_work_is_silent(tmp_path: Path) -> None:
    """한 항목이 여러 작업으로 나뉘면 계획서가 «먼저» 닫힌다 — 실물 1건(2026-08-25 스냅샷)."""
    assert _plan(tmp_path, "`예정 98` 의 **선행 실측** — 새 번호를 내지 않는다") == []


def test_plan_without_a_queue_row_is_silent(tmp_path: Path) -> None:
    assert _plan(tmp_path, "없다 — 사용자 지시(2026-08-25)") == []


# ── ADR 갈래의 창을 frontmatter «뒤» 부터 센다 (Q-226 · 2026-09-08) ──
LONG_FM = "---\n" + "".join(f"k{i}: v\n" for i in range(24)) + "---\n\n"


def test_verdict_survives_a_long_frontmatter(tmp_path: Path) -> None:
    """🔴 종전에는 원시 줄 30개라 frontmatter 가 자라면 판정이 창 밖으로 밀렸다.

    그러면 그 ADR 이 «기각이 아닌 것» 으로 조용히 분류되어 지적이 «사라진다».
    """
    adr = LONG_FM + "# 0020 — 검사를 두지 않는다\n\n| **결정** | **두지 않는다.** 예정 98 |\n"
    out = _codes(tmp_path, adr)
    assert len(out) == 1 and out[0].code == "D23", out
    assert "98" in out[0].message


def test_verdict_in_prose_is_still_caught(tmp_path: Path) -> None:
    """🔴 «좁아지지 않았나» 를 재는 자리다 — 이것이 이 변경의 진짜 방어다.

    461차는 같은 병을 «머리글 표 구역» 으로 고쳤는데 여기 그 처방을 쓰면
    `## 결정` 절의 산문을 놓쳐 탐지가 좁아진다(실측 12건). 표로 좁히면 이 시험이 운다.
    """
    adr = (HEAD + "# 0020 — 어떤 결정\n\n| 항목 | 내용 |\n|---|---|\n| **성격** | 박제 |\n"
           "\n## 결정\n\n예정 98 이 낸 후보를 **만들지 않는다**.\n")
    out = _codes(tmp_path, adr)
    assert len(out) == 1 and out[0].code == "D23", out
    assert "98" in out[0].message
