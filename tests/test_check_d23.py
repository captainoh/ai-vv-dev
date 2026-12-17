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


# ── 넘겨준 번호는 「대기열」 칸 밖 행에 적는다 (Q-610 · 2026-12-17) ──────────────
#   실물: `energy_tower` 의 닫힌 계획서 «대기열» 칸 *«… 사슬 문서까지로 닫고, 구현은 예정 `Q-27` 이 받는다»* 가
#   앞으로 할 `Q-27` 을 지우라는 경고를 받았다(2026-12-14) — 그 문장을 「넘겨줌」 행으로 옮겨 풀었다.
def test_handed_number_in_its_own_row_is_silent(tmp_path: Path) -> None:
    """칸 밖 행의 번호는 재지 않는다 — 닫은 번호(98)만 운다."""
    out = _plan(tmp_path, "`예정 98` — 사슬 문서까지로 닫는다 |\n| **넘겨줌** | 구현은 `예정 99` 가 받는다")
    assert [f.name for f in out] == ["D23.closed_work_item_left"], out
    assert out[0].line == _line_of(TASK, "| **98**")


def test_handed_number_left_in_the_cell_still_counts(tmp_path: Path) -> None:
    """🔴 칸 안의 말은 가르지 않는다 — 규칙은 «칸은 닫는 번호만 갖는다» 이고 길은 경고 문구가 알린다.

    낱말로 거르면 «셋 다 이어받는다»(이 작업이 닫음 · 실물 둘)까지 놓친다 — 같은 «받는다» 다.
    """
    out = _plan(tmp_path, "`예정 98` — 사슬 문서까지로 닫고, 구현은 `예정 99` 가 받는다")
    assert sorted(f.line for f in out) == [_line_of(TASK, "| **98**"), _line_of(TASK, "| **99**")], out
    assert {f.name for f in out} == {"D23.closed_work_item_left"}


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


# ── 머리글 표가 밝힌 관계 · «진행 중» 의 보고 자리 (Q-290 · 2026-09-30) ──
#   실물: `triangle_game` ADR-0008 이 «장치 하나» 를 «두지 않는다» 고 판정했는데
#   머리글 표 「대기열」 행의 «진행 중» 번호가 1행에 «예정에 남았다» 로 보고됐다.
RUNNING_ROW = "| **체험판을 끝낸다** ([Q-97]<!--t111111111111-->) | 착수 |"
TASK_RUNNING = TASK.replace("| 없다 | — |", RUNNING_ROW)


def _line_of(text: str, needle: str) -> int:
    return next(i for i, l in enumerate(text.splitlines(), 1) if l.startswith(needle))


def _codes_running(tmp: Path, adr: str) -> list:
    docs = tmp / "documents"
    (docs / "Decisions").mkdir(parents=True, exist_ok=True)
    (docs / "Project_Task.md").write_bytes(TASK_RUNNING.encode("utf-8"))
    (docs / "Decisions" / "0008_x.md").write_bytes(adr.encode("utf-8"))
    return C.check_closed_queue_rows(tmp, docs)


def _adr_with(row: str) -> str:
    """ADR-0008 의 꼴 — 판정 낱말은 제목에, 번호는 머리글 표의 한 행에."""
    return (HEAD + "# 0008 — 두 번째 확인 경로를 두지 않는다\n\n"
            "| 항목 | 내용 |\n|---|---|\n| **결정** | 원격 설정 하나로 판정한다 |\n" + row + "\n")


def test_running_item_is_reported_on_its_own_row(tmp_path: Path) -> None:
    """🔴 «진행 중» 번호가 1행에 «예정에 남았다» 로 떨어졌다 — 그 행의 줄에, 구역을 밝혀 낸다."""
    out = _codes_running(tmp_path, _adr_with("| **결정 근거** | `Q-97` 을 닫는다 |"))
    assert len(out) == 1 and out[0].code == "D23", out
    assert out[0].line == _line_of(TASK_RUNNING, RUNNING_ROW)
    assert out[0].name == "D23.adr_closed_item_left"
    assert "진행 중" in out[0].message and "97" in out[0].message   # 구역 이름은 문서의 절 낱말(값)이다


def test_queued_item_is_reported_on_its_own_row(tmp_path: Path) -> None:
    adr = HEAD + "# 0020 — 검사를 두지 않는다\n\n| **결정** | **두지 않는다.** 예정 98 |\n"
    out = _codes(tmp_path, adr)
    assert out[0].line == _line_of(TASK, "| **98**")
    assert out[0].name == "D23.adr_closed_item_left" and "예정" in out[0].message


def test_origin_row_is_silent(tmp_path: Path) -> None:
    """「계기」 — 이 ADR 이 그 항목에서 «나왔다». 닫는 것은 그 작업이다(실측 넷이 이 꼴)."""
    assert _codes_running(tmp_path, _adr_with("| **계기** | `Q-97` — 작업 중에 정했다 |")) == []


def test_background_row_is_silent(tmp_path: Path) -> None:
    assert _codes_running(tmp_path, _adr_with("| **경위** | 대기열 `Q-97` 의 작업에서 |")) == []


def test_partial_queue_row_is_silent(tmp_path: Path) -> None:
    """「대기열 … 일부」 — 계획서 갈래와 «같은 규칙» 이다."""
    assert _codes_running(tmp_path, _adr_with("| **대기열** | `Q-97` 의 일부 |")) == []


def test_bare_queue_row_still_counts(tmp_path: Path) -> None:
    """🔴 표시가 없으면 «닫는 번호» 다 — 계획서의 「대기열」 행과 같은 뜻(ADR-0042).

    넓히면 `md_to_video` ADR-0010(「대기열」 행으로 닫았다)을 놓친다.
    """
    out = _codes_running(tmp_path, _adr_with("| **대기열** | `Q-97` |"))
    assert len(out) == 1 and out[0].code == "D23", out


def test_closed_plan_reports_running_row(tmp_path: Path) -> None:
    """계획서 갈래도 같은 두 변수를 쓴다 — 같은 결함이 있었다."""
    docs = tmp_path / "documents"
    (docs / "Works" / "x").mkdir(parents=True, exist_ok=True)
    (docs / "Project_Task.md").write_bytes(TASK_RUNNING.encode("utf-8"))
    (docs / "Works" / "x" / "work_plan.md").write_bytes(
        PLAN.format(status="closed", cell="`Q-97` — 이 작업으로 닫는다").encode("utf-8"))
    out = C.check_closed_queue_rows(tmp_path, docs)
    assert len(out) == 1 and out[0].line == _line_of(TASK_RUNNING, RUNNING_ROW), out
    assert out[0].name == "D23.closed_work_item_left" and "진행 중" in out[0].message


# ── 밖 저장소의 번호를 뗀다 — 세 자리 모두 (Q-292 · 2026-10-08) ─────────────────
#   실물: `triangle_game` 의 닫힌 계획서 «대기열» 칸 *«발원은 `ai_agent_skills` 의 `Q-288`»* 이
#   그 저장소의 `Q-288` 을 «닫힌 작업이 남긴 항목» 으로 짚었다(2026-10-05).
#   🔴 작업공간을 `tmp_path` «안» 에 만든다 — 부모를 쓰면 다른 시험의 폴더가 형제로 잡힌다.
def _ws(tmp: Path) -> tuple[Path, Path]:
    root = tmp / "this_repo"
    docs = root / "documents"
    (tmp / "triangle_game" / "documents").mkdir(parents=True)   # 나란한 저장소
    (tmp / "not_a_repo").mkdir()                                # documents/ 가 없다
    (docs / "Works" / "x").mkdir(parents=True)
    (docs / "Decisions").mkdir(parents=True)
    (docs / "Project_Task.md").write_bytes(TASK.encode("utf-8"))
    return root, docs


def _ws_plan(tmp: Path, cell: str) -> list:
    root, docs = _ws(tmp)
    (docs / "Works" / "x" / "work_plan.md").write_bytes(
        PLAN.format(status="closed", cell=cell).encode("utf-8"))
    return C.check_closed_queue_rows(root, docs)


def _ws_adr(tmp: Path, adr: str) -> list:
    root, docs = _ws(tmp)
    (docs / "Decisions" / "0041_x.md").write_bytes(adr.encode("utf-8"))
    return C.check_closed_queue_rows(root, docs)


def test_sibling_repo_number_in_closed_plan_is_silent(tmp_path: Path) -> None:
    """★ Q-292 원문 — 둘째 근거(닫힌 계획서 «대기열» 칸)."""
    assert _ws_plan(tmp_path, "없다 — 판 이행이다. 발원은 `triangle_game` 의 `Q-98`") == []


def test_sibling_repo_number_in_adr_head_is_silent(tmp_path: Path) -> None:
    """첫째 근거(ADR 머리) — 대기열 원문이 «보지 않았다» 고 한 자리. 실물은 ADR-0041 의 꼴이다."""
    adr = (HEAD + "# 0041 — 장치를 두지 않는다\n\n"
           "| **결정** | **두지 않는다.** `triangle_game` 의 `Q-98` 이 쓴 방식과 같다 |\n")
    assert _ws_adr(tmp_path, adr) == []


def test_sibling_number_in_origin_row_does_not_hide_own_number(tmp_path: Path) -> None:
    """🔴 반대 방향 — 「계기」 행의 밖 번호가 이 저장소의 같은 번호를 판정에서 «빼 버렸다»."""
    adr = (HEAD + "# 0020 — 검사를 두지 않는다\n\n| 항목 | 내용 |\n|---|---|\n"
           "| **계기** | `triangle_game` 의 `Q-98` 에서 본 일 |\n"
           "| **결정** | **두지 않는다.** 예정 98 이 낸 후보를 만들지 않는다 |\n")
    out = _ws_adr(tmp_path, adr)
    assert len(out) == 1 and out[0].code == "D23" and "98" in out[0].message, out


def test_own_repo_name_still_counts(tmp_path: Path) -> None:
    """자기 이름을 밝혀도 자기 번호다 — `검사 D6` 과 같은 규칙."""
    out = _ws_plan(tmp_path, "`this_repo` 의 `Q-98` — 이 작업으로 닫는다")
    assert len(out) == 1 and out[0].code == "D23", out


def test_unknown_repo_name_still_counts(tmp_path: Path) -> None:
    """재료가 없을 때 조용해지는 쪽을 고르지 않는다 — 작업공간에 없는 이름 · `documents/` 없는 폴더."""
    assert len(_ws_plan(tmp_path, "`nowhere` 의 `Q-98` — 이 작업으로 닫는다")) == 1
