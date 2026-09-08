# -*- coding: utf-8 -*-
"""머리글 표를 «줄 수» 가 아니라 «구역» 으로 찾는다 (예정 `Q-225` · 2026-09-08).

🔴 **두 몫을 «둘 다» 재는 것이 이 시험의 요지다.** 종전 30줄 창은
   *«못 찾는 것을 막는»* 몫만이 아니라 *«잘못 무는 것을 막는»* 몫도 겸했다.
   앞의 것만 재면 «창을 걷은 것» 과 구별되지 않는다 — 그래서 오탐 방어 표본을 함께 둔다.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402
from check_surface import resolve_document, section_coord  # noqa: E402

FM = "---\n" + "".join(f"key{i}: v\n" for i in range(30)) + "---\n"


def _doc(body: str) -> C.Doc:
    lines = (FM + body).splitlines()
    return C.Doc(path=Path("x.md"), rel="x.md", lines=lines,
                 in_fence=[False] * len(lines))


BODY = """
# 제목

| 항목 | 내용 |
|---|---|
| **대기열** | 예정 98 |

## 1. 본문

## 용어 요약표

| 용어 | 설명 |
|---|---|
| **대기열** | 예정 99 — 이것은 머리글 표가 아니다 |
"""


class TestSpan:
    def test_finds_table_pushed_past_thirty_lines(self) -> None:
        lines = (FM + BODY).splitlines()
        span = C.head_table_span(lines)
        assert span is not None and span[0] > 30
        assert any("예정 98" in lines[i] for i in range(*span))

    def test_glossary_row_stays_outside(self) -> None:
        """🔴 오탐 방어 — 같은 라벨이 첫 `## ` 뒤에 또 있다."""
        lines = (FM + BODY).splitlines()
        span = C.head_table_span(lines)
        assert not any("예정 99" in lines[i] for i in range(*span))

    def test_no_title_returns_none(self) -> None:
        assert C.head_table_span(["본문뿐이다", "| a | b |"]) is None

    def test_lines_are_empty_without_a_head_table(self) -> None:
        """🔴 종전에는 30줄 창으로 떨어졌다 — 그 창이 본문 표를 집어 누락을 가렸다.

        「머리글 표가 없다」가 답인 자리이므로 감추지 않는다(Q-228 · 실물 25건).
        """
        doc = _doc("\n본문뿐이고 표가 없다\n")
        assert C.head_table_lines(doc) == []


TASK = """---
type: project_task
updated: 2026-09-08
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
| **98** | 창 밖으로 밀린 항목 | 착수 가능 |
| **99** | 용어 요약표에만 있는 항목 | 착수 가능 |

## 3. 완료

- **2026-09-08** 무엇을 했다
"""

PLAN = "---\ntype: work_plan\nupdated: 2026-09-08\nstatus: closed\n---\n" + BODY


def _run(tmp: Path) -> list:
    docs = tmp / "documents"
    (docs / "Works" / "w").mkdir(parents=True, exist_ok=True)
    (docs / "Project_Task.md").write_bytes(TASK.encode("utf-8"))
    (docs / "Works" / "w" / "work_plan.md").write_bytes(PLAN.encode("utf-8"))
    return C.check_closed_queue_rows(tmp, docs)


class TestD23:
    def test_queue_row_past_thirty_lines_is_seen(self, tmp_path: Path) -> None:
        out = _run(tmp_path)
        assert [f.code for f in out] == ["D23"], out
        assert "98" in out[0].message

    def test_glossary_row_is_not_mistaken(self, tmp_path: Path) -> None:
        """🔴 99 는 용어 요약표에만 있다 — 물면 창을 걷은 것과 같다."""
        assert all("99" not in f.message for f in _run(tmp_path))


ROOT = Path(__file__).resolve().parent.parent


class TestSurface:
    def test_resolve_document_still_follows_entrypoint(self) -> None:
        rel = "documents/SDD/020_SDD_rule_monitoring/020_overview.md"
        assert resolve_document(ROOT, rel) == "documents/SDD/020_SDD_rule_monitoring.md"

    def test_section_coord_still_reads_this_file_row(self) -> None:
        rel = "documents/SDD/020_SDD_rule_monitoring/020_overview.md"
        assert section_coord(ROOT, rel) == "SDD §2"


# ── 규칙을 «제목 구역» 으로 넓혔다 (Q-228 · 2026-09-09) ──────────────
class TestHeadingBlock:
    def test_finds_table_under_a_level_two_title(self) -> None:
        """🔴 `## Phase 16` 처럼 «두 단계» 로 시작하는 문서가 235건이다.

        종전 규칙은 `# ` 만 시작점으로 삼아 그 전부에서 `None` 을 냈다.
        fallback 이 덮고 있어 아무것도 «안 깨진 채로» 절반만 고쳐져 있었다.
        """
        doc = _doc("\n## Phase 16 — 어떤 일 (2026-08-22)\n\n"
                   "| 항목 | 내용 |\n|---|---|\n| **경위** | 조율형 어디 |\n")
        span = C.head_table_span(doc.lines, doc.in_fence)
        assert span is not None
        assert any("경위" in doc.lines[i] for i in range(*span))

    def test_body_table_is_not_mistaken(self) -> None:
        """🔴 오인 방어 — 본문이 «목록으로» 시작하면 그 아래 표는 본문의 것이다.

        「첫 제목 ~ 다음 제목」으로만 끊으면 제목이 안 나와 목록 안까지 내려간다.
        실물이 `phase_19.md` 다 — 머리글 표가 «없고» 첫 표가 목록 항목 안에 있다.
        이 표본이 없으면 그 규칙도 초록으로 통과한다.
        """
        doc = _doc("\n## Phase 19 — 어떤 일\n\n"
                   "- [x] **무엇을 했다**\n"
                   "  - 잔가지\n\n"
                   "  | 무엇 | 왜 |\n  |---|---|\n  | 가 | 나 |\n")
        assert C.head_table_span(doc.lines, doc.in_fence) is None

    def test_quote_banner_is_passed_over(self) -> None:
        """`> [!WARNING]` 배너가 제목과 표 사이에 흔하다 — 인용은 본문 시작이 아니다."""
        doc = _doc("\n# 제목\n\n> [!WARNING]\n> **형식 골격이다.**\n\n"
                   "| 항목 | 내용 |\n|---|---|\n| **상태** | 미작성 |\n")
        assert C.head_table_span(doc.lines, doc.in_fence) is not None
