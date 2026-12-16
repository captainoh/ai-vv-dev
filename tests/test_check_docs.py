# -*- coding: utf-8 -*-
"""문서 검사기 회귀 시험 — `scripts/check_docs.py`.

**검사기의 가장 큰 위험은 못 찾는 것이 아니라 오탐이다**(`doc-verify` §2).
그래서 시험도 «잡는가» 와 «안 잡는가» 를 짝으로 둔다 —
한쪽만 두면 검사를 넓히다가 오탐이 늘어도 초록이다.
"""

from __future__ import annotations

import contextlib
import datetime
import io
import sys
import unittest
from unittest import mock

from helpers import TempRepo, codes, move_impl_tables

import check_docs as C
import message_assert as MA  # noqa: E402 — 출력은 «이름» 으로 단언한다


class Base(unittest.TestCase):
    def find(self, body: str, rel: str = "documents/x.md", **kw) -> list[str]:
        with TempRepo() as r:
            f = r.doc(rel, body, **kw)
            return codes(C.run_one(r.root, f))


class TestTables(Base):
    """`E1` 고아 표 행 · `W1` 칸 수 불일치."""

    def test_orphan_row_is_caught(self):
        """구분행이 없으면 파이프가 «글자로» 찍힌다."""
        self.assertIn("E1", self.find("| a | b |\n| c | d |\n"))

    def test_blank_line_breaking_a_table(self):
        """🔴 2026-08-04 실측 — 표 «중간» 에 인용을 끼워 표가 끊겼다.

        hook `H2` 가 되먹임으로 그 자리에서 잡았다.
        """
        body = "| a | b |\n|---|---|\n| 1 | 2 |\n\n> 노트\n\n| 3 | 4 |\n"
        self.assertIn("E1", self.find(body))

    def test_proper_table_is_clean(self):
        self.assertNotIn("E1", self.find("| a | b |\n|---|---|\n| 1 | 2 |\n"))

    def test_escaped_pipe_is_a_character(self):
        """🔴 표 안의 `\\|` 는 칸 구분이 아니라 «글자» 다 — 오탐이 나던 자리."""
        body = "| a | b |\n|---|---|\n| x \\| y | 2 |\n"
        self.assertNotIn("W1", self.find(body))

    def test_cell_count_mismatch(self):
        body = "| a | b |\n|---|---|\n| 1 | 2 | 3 |\n"
        self.assertIn("W1", self.find(body))


class TestFence(Base):
    """`E2` 안 닫힌 코드블록 — 뒷부분이 통째로 코드로 렌더된다."""

    def test_unclosed_fence(self):
        self.assertIn("E2", self.find("```python\nx = 1\n"))

    def test_closed_fence(self):
        self.assertNotIn("E2", self.find("```python\nx = 1\n```\n"))


class TestCircleEmphasis(Base):
    """`W9` 색 원이 줄 머리에 — 2026-08-04 신설. 오탐 3건을 겪고 고친 검사다."""

    def test_line_leading_circle_in_sentence(self):
        self.assertIn("W9", self.find("🔴 **중요하다** 는 뜻이다.\n"))

    def test_bullet_and_heading_and_quote(self):
        for body in ("- 🔴 **중요**\n", "## 🔴 제목\n", "> 🔴 **주의**\n"):
            self.assertIn("W9", self.find(body), body)

    def test_inside_table_is_not_reported(self):
        """🔴 표는 «사람이 판정한다» — 실측 43건에서 오판이 셋 나왔다(2026-08-04)."""
        body = "| 요구 | 상태 |\n|---|---|\n| SR-01 | 🔴 |\n"
        self.assertNotIn("W9", self.find(body))

    def test_mid_sentence_mention_is_not_reported(self):
        """*"`SR-34` 는 🟢 다"* — 지우면 문장이 뜻을 잃는다."""
        self.assertNotIn("W9", self.find("이 요구는 🟢 다.\n"))

    def test_symbol_definition_block_is_exempt(self):
        """🔴 오탐 3건의 원인 — 기호 «정의» 는 그 문구의 «다음 줄» 에 온다."""
        body = "이 문서가 쓰는 기호\n\n🔴 안 되고 있는 것\n🟢 되고 있는 것\n"
        self.assertNotIn("W9", self.find(body))

    def test_symbol_definition_exemption_ignores_the_subject(self):
        """🔴 2026-08-06 실사고 — 예외가 «주어» 에 결합돼 있었다.

        키가 `"이 문서가 쓰는 기호"` 여서, SDD 분할 때 한 파일이 스스로를
        「이 설계」라 부르도록 고치자 **예외가 조용히 깨졌다**(`W9` +1).
        같은 자리인데 주어만 다른 것이므로 셋 다 면제여야 한다.
        """
        for subject in ("이 문서가", "이 설계가", "이 파일이"):
            body = f"{subject} 쓰는 기호\n\n🔴 안 되고 있는 것\n🟢 되고 있는 것\n"
            self.assertNotIn("W9", self.find(body), subject)

    def test_code_fence_is_exempt(self):
        """트리 다이어그램은 색 원이 «열 정렬의 일부» 라 지우면 어긋난다."""
        self.assertNotIn("W9", self.find("```text\n🔴 갈래\n```\n"))


class TestClosedWhileRunning(unittest.TestCase):
    """`W11` §1 진행 중인데 그 작업이 끝나 있다 — 2026-08-07 신설 (체계 §4.13).

    🔴 실사고를 그대로 옮긴 것이다 — 감시 층 `SDD` 분할이 끝났는데
       `Project_Task` §1 에 「⬜ 2단계 미착수」로 남아 있었다.
       변경 계약은 **초록불을 켰다** — `Project_Task.md` 를 함께 고치기는 했기 때문이다.
    """

    ROW = ("| **작업** | 상태 |"
           " [진척](Works/x/work_task.md) |\n")

    def codes(self, row: str, status: str = "closed") -> list[str]:
        with TempRepo() as r:
            r.doc("documents/Works/x/work_task.md", "본문\n", type_="plan", status=status)
            body = "## 1. 진행 중\n\n| 작업 | 상태 | 링크 |\n|---|---|---|\n" + row
            r.doc("documents/Project_Task.md", body)
            return codes(C.check_project_task(r.root, r.root / "documents", C.Thresholds()))

    def test_closed_work_in_running_section(self):
        """사고 형태 — 진척서가 `closed` 인데 §1 에 있다."""
        self.assertIn("W11", self.codes(self.ROW))

    def test_open_work_is_clean(self):
        """정상 — 아직 진행 중이면 아무 말도 하지 않는다."""
        self.assertNotIn("W11", self.codes(self.ROW, status="draft"))

    def test_root_reached_through_a_directory_link(self):
        """🔴 루트가 링크를 거친 경로여도 죽지 않는다(2026-10-28 Mac 회차 — macOS `/var` 는 `/private/var` 의 symlink).
        종전에는 링크 쪽만 `resolve()` 해서 `load()` 의 상대경로가 «루트 밖» 으로 `ValueError` 였다."""
        import os
        import subprocess
        import sys
        with TempRepo() as r:
            r.doc("documents/Works/x/work_task.md", "본문\n", type_="plan", status="closed")
            body = "## 1. 진행 중\n\n| 작업 | 상태 | 링크 |\n|---|---|---|\n" + self.ROW
            r.doc("documents/Project_Task.md", body)
            link = r.root.parent / (r.root.name + "_via_link")
            if sys.platform == "win32":
                ok = subprocess.run(["cmd", "/c", "mklink", "/J", str(link), str(r.root)],
                                    capture_output=True).returncode == 0
            else:
                try:
                    os.symlink(r.root, link, target_is_directory=True)
                    ok = True
                except OSError:
                    ok = False
            if not ok:
                self.skipTest("이 장치에서 디렉터리 링크를 만들 수 없다")
            try:
                found = codes(C.check_project_task(link, link / "documents", C.Thresholds()))
                self.assertIn("W11", found)
            finally:
                os.rmdir(link) if sys.platform == "win32" else os.unlink(link)

    def test_completed_section_is_not_checked(self):
        """🔴 §3 완료 구역은 «끝난 것이 있는 자리» 다 — 여기서 잡으면 전부 오탐이다."""
        with TempRepo() as r:
            r.doc("documents/Works/x/work_task.md", "본문\n", type_="plan", status="closed")
            body = ("## 3. 완료\n\n"
                    "- **2026-08-07** 끝냈다 → [진척](Works/x/work_task.md)\n")
            r.doc("documents/Project_Task.md", body)
            found = codes(C.check_project_task(r.root, r.root / "documents", C.Thresholds()))
            self.assertNotIn("W11", found)

    def test_broken_link_is_left_to_e3(self):
        """대상 파일이 없으면 침묵한다 — 깨진 링크는 `E3` 의 몫이다."""
        row = "| **작업** | 상태 | [진척](Works/none/work_task.md) |\n"
        with TempRepo() as r:
            body = "## 1. 진행 중\n\n| 작업 | 상태 | 링크 |\n|---|---|---|\n" + row
            r.doc("documents/Project_Task.md", body)
            found = codes(C.check_project_task(r.root, r.root / "documents", C.Thresholds()))
            self.assertNotIn("W11", found)

    # ── Phase 파일도 «닫히는 단위» 다 (2026-08-16 · 체계 v8.57) ──────────
    # 🔴 종전 판정은 `endswith("Work_Task.md")`(옛 이름) 라 Phase 링크를 «건너뛰었다».
    #    그래서 규칙만 넓히면 감시가 여전히 0 이 된다 — 조건이 성립할 수 없는
    #    검사는 실패하지 않는다(v8.56 이 그 형태로 났다).

    PHASE_ROW = ("| **작업** | 상태 |"
                 " [진척](Implementation/u/f/feature_task/phase_07.md) |\n")

    def phase_codes(self, status: str) -> list[str]:
        with TempRepo() as r:
            r.doc("documents/Implementation/u/f/feature_task/phase_07.md",
                  "본문\n", type_="log", status=status)
            body = ("## 1. 진행 중\n\n| 작업 | 상태 | 링크 |\n|---|---|---|\n"
                    + self.PHASE_ROW)
            r.doc("documents/Project_Task.md", body)
            return codes(C.check_project_task(r.root, r.root / "documents", C.Thresholds()))

    def test_closed_phase_in_running_section(self):
        """정탐 — 닫힌 Phase 가 §1 에 남아 있다."""
        self.assertIn("W11", self.phase_codes("closed"))

    def test_open_phase_is_clean(self):
        """침묵 — 도는 Phase 는 §1 에 «있어야» 한다. 잡으면 전건 오탐이다."""
        self.assertNotIn("W11", self.phase_codes("draft"))




class TestStaleWhileRunning(unittest.TestCase):
    """`W15` §1 진행 중인데 «열린 채 오래됐다» — 2026-08-30 신설 (SR-48 · SDD §2.3).

    🔴 `W11` 과 «같은 줄에서» 갈린다 — 저쪽은 `closed`, 이쪽은 «그 밖» 이다.
       둘이 겹쳐 울면 마감 직전에 같은 행이 두 번 지적된다.
    🔴 착수 전 실측(2026-08-30) — `triangle_game`·`md_to_video` 에서 각 1건이 **31일째**였다.
       `hook H1` 이 `session_handoff` 에 던지는 물음인데 진행 중 구역에는 장치가 없었다.
    """

    ROW = ("| **작업** | 상태 |"
           " [진척](Works/x/work_task.md) |\n")

    @contextlib.contextmanager
    def _fixed_today(self, iso: str):
        """오늘을 고정한다 — 안 하면 시험이 «날짜가 지나면» 깨진다."""
        keep = C._today
        C._today = lambda: datetime.date.fromisoformat(iso)
        try:
            yield
        finally:
            C._today = keep

    def codes(self, updated: str, status: str = "draft", days: int = 7,
              today: str = "2026-08-30") -> list[str]:
        with TempRepo() as r:
            d = r.root / "documents" / "Works" / "x"
            d.mkdir(parents=True, exist_ok=True)
            fm = "---\ntype: work_task\nstatus: " + status + "\n"
            if updated:
                fm += "updated: " + updated + "\n"
            (d / "work_task.md").write_text(fm + "---\n\n본문\n", encoding="utf-8")
            body = "## 1. 진행 중\n\n| 작업 | 상태 | 링크 |\n|---|---|---|\n" + self.ROW
            r.doc("documents/Project_Task.md", body)
            th = C.Thresholds(task_stale_days=days)
            with self._fixed_today(today):
                return codes(C.check_project_task(r.root, r.root / "documents", th))

    def test_over_threshold_is_reported(self):
        """사고 형태 — 31일째 열려 있다."""
        self.assertIn("W15", self.codes("2026-07-30"))

    def test_under_threshold_is_silent(self):
        """정상 — 어제 손댔다."""
        self.assertNotIn("W15", self.codes("2026-08-29"))

    def test_exactly_at_threshold_is_reported(self):
        """경계 — 문턱과 «같으면» 잡는다."""
        self.assertIn("W15", self.codes("2026-08-23"))

    def test_missing_updated_is_silent(self):
        """🔴 「없는 것」과 「오래된 것」은 다르다 — 없는 것은 `F1` 이 본다."""
        self.assertNotIn("W15", self.codes(""))

    def test_unparsable_updated_is_silent(self):
        """날짜가 아니면 묻지 않는다 — 추측해서 세지 않는다."""
        self.assertNotIn("W15", self.codes("2026년 7월"))

    def test_closed_is_left_to_w11(self):
        """🔴 닫힌 것은 `W11` 의 몫이다 — 한쪽이 울면 다른 쪽은 침묵한다."""
        got = self.codes("2026-07-30", status="closed")
        self.assertIn("W11", got)
        self.assertNotIn("W15", got)

    def test_threshold_is_configurable(self):
        """저장소마다 작업 호흡이 다르다 — 값을 검사기에 박지 않는다."""
        self.assertNotIn("W15", self.codes("2026-07-30", days=60))
        self.assertIn("W15", self.codes("2026-08-29", days=1))

    def test_empty_running_section_is_silent(self):
        with TempRepo() as r:
            r.doc("documents/Project_Task.md",
                  "## 1. 진행 중\n\n| 작업 | 상태 | 링크 |\n|---|---|---|\n")
            found = codes(C.check_project_task(r.root, r.root / "documents", C.Thresholds()))
            self.assertNotIn("W15", found)


class TestDeadQueueReference(unittest.TestCase):
    """`D6` — §1·§2 가 «닫힌» 예정 번호를 가리킨다 (2026-08-14).

    🔴 침묵 쪽이 더 중요하다. §3 완료에는 죽은 번호가 **정상으로** 쌓이므로
       거기서 뜨면 저장소가 통째로 붉어진다(실측: 저장소 전체 48건 중 대부분).
    """

    HEAD = "## 1. 진행 중\n\n| 작업 | 상태 | 링크 |\n|---|---|---|\n"
    QUEUE = "\n## 2. 예정\n\n| 우선 | 항목 | 차단 |\n|---|---|---|\n| 14 | 살아 있다 | 없음 |\n"

    def _run(self, body: str) -> list[str]:
        with TempRepo() as r:
            r.doc("documents/Project_Task.md", body, type_="log")
            return codes(C.check_project_task(r.root, r.root / "documents", C.Thresholds()))

    def test_dead_number_in_queue_is_caught(self):
        body = self.HEAD + self.QUEUE + "| 20 | 예정 6 과 같은 방식 | 없음 |\n"
        self.assertIn("D6", self._run(body))

    def test_live_number_is_silent(self):
        body = self.HEAD + self.QUEUE + "| 20 | 예정 14 를 따른다 | 없음 |\n"
        self.assertNotIn("D6", self._run(body))

    def test_running_section_is_checked(self):
        body = self.HEAD + "| 무엇 | 예정 6 잔여 | [x](work_task.md) |\n" + self.QUEUE
        self.assertIn("D6", self._run(body))

    def test_number_taken_over_into_running_is_live(self):
        """🔴 §1 로 «올라간» 번호는 죽은 것이 아니다 (v8.73).

        착수하면 §2 에서 줄을 지우고 §1 에 한 줄을 쓴다 — §2 만 읽으면
        **진행 중인 번호가 닫힌 것으로 보인다.** 실측: 예정 57 을 올리자 3곳이 붉어졌다.
        """
        body = (self.HEAD + "| 사슬을 잇는다 (예정 6) | 진행 중 | [x](work_task.md) |\n"
                + self.QUEUE)
        self.assertNotIn("D6", self._run(body))

    def test_taken_over_number_must_be_in_the_first_cell(self):
        """면제는 «첫 칸» 에서만 — 규격이 그 자리를 「작업」 으로 정한다(체계 §4.13.1).

        행 전체를 보면 §1 이 «남의» 죽은 번호를 가리켜도 스스로 면제된다.
        """
        body = self.HEAD + "| 무엇 | 예정 6 을 따른다 | [x](work_task.md) |\n" + self.QUEUE
        self.assertIn("D6", self._run(body))

    def test_completed_section_is_silent(self):
        """🔴 판정선 — §3 완료의 죽은 번호는 «그때의 사실» 이다."""
        body = (self.HEAD + self.QUEUE
                + "\n## 3. 완료\n\n- **2026-08-14 (99차)** 예정 6 닫음 [경위](x.md)\n")
        self.assertNotIn("D6", self._run(body))


class TestCrossRepoQueueReference(unittest.TestCase):
    """`D6` — 밖 저장소의 대기열 번호는 건너뛴다 (체계 §4.13.1 「항목닻」 · v8.236 · Q-274).

    🔴 번호는 저장소마다 따로 센다(SR-125). 종전에는 `Q-숫자` 를 전역으로 읽어
       `triangle_game` 의 *«`ai_agent_skills` 의 `Q-218`»* 이 «닫힌 번호» 로 울었다(2026-09-22 실물).
    🔴 이름은 «루트의 부모» 에서 발견한다 — 그래서 작업공간 폴더 안에 저장소 둘을 세운다.
    """

    HEAD = "## 1. 진행 중\n\n| 작업 | 상태 | 링크 |\n|---|---|---|\n"
    QUEUE = "\n## 2. 예정\n\n| 우선 | 항목 | 차단 |\n|---|---|---|\n| 14 | 살아 있다 | 없음 |\n"

    def _run(self, line: str) -> list:
        import tempfile
        from pathlib import Path
        from helpers import write_doc
        with tempfile.TemporaryDirectory() as td:
            ws = Path(td)
            root = ws / "this_repo"
            (root / "documents").mkdir(parents=True)
            (ws / "triangle_game" / "documents").mkdir(parents=True)   # 나란한 저장소
            (ws / "not_a_repo").mkdir()                                # documents/ 가 없다
            write_doc(root, "documents/Project_Task.md",
                      self.HEAD + self.QUEUE + line + "\n", type_="log")
            return [f for f in C.check_project_task(root, root / "documents", C.Thresholds())
                    if f.code == "D6"]

    def test_sibling_repo_number_is_silent(self):
        self.assertEqual(self._run("| 20 | `triangle_game` 의 `Q-218` 에서 옮겨 왔다 | 없음 |"), [])

    def test_backticks_are_optional(self):
        self.assertEqual(self._run("| 20 | triangle_game 의 Q-218 에서 옮겨 왔다 | 없음 |"), [])

    def test_unknown_name_is_skipped_without_a_sibling_folder(self):
        """🔴 곁 폴더에 그 저장소가 없어도 뗀다(2026-12-01 · Q-373 · [상태검사집합]<!--r132571989905-->) —
        이름을 밝혀 적은 것이 «이 저장소의 번호가 아니다» 라는 선언이다. 곁 저장소가 없는 clone 에서 울던 자리다."""
        self.assertEqual(self._run("| 20 | `nowhere` 의 `Q-218` 을 따른다 | 없음 |"), [])
        self.assertEqual(self._run("| 20 | `not_a_repo` 의 `Q-218` 을 따른다 | 없음 |"), [])

    def test_own_name_still_fires(self):
        """자기 이름을 밝혀도 자기 번호다 — 닫혔으면 운다."""
        self.assertEqual(len(self._run("| 20 | `this_repo` 의 `Q-6` 을 따른다 | 없음 |")), 1)

    def test_only_the_outside_occurrence_is_skipped(self):
        """한 줄에 밖 번호와 이 저장소의 닫힌 번호가 함께 있으면 «이쪽 것만» 운다."""
        out = self._run("| 20 | `triangle_game` 의 `Q-218` 과 Q-6 을 따른다 | 없음 |")
        self.assertEqual(len(out), 1)
        self.assertEqual(out[0].name, "D6.closed_queue_ref")
        self.assertIn("예정 6", out[0].message)   # 문서의 번호 표기(값)다
        self.assertNotIn("218", out[0].message)

    def test_other_particle_is_not_the_notation(self):
        """표기는 «의» 하나다 — 기계가 확실히 가르게 좁힌다."""
        self.assertEqual(len(self._run("| 20 | `triangle_game` 쪽 `Q-218` 을 따른다 | 없음 |")), 1)


class TestProjectTaskFolder(unittest.TestCase):
    """`Project_Task` 가 «폴더로 나뉘어도» 세 검사가 온전한가 (2026-08-08 · 체계 §4.14).

    🔴 이 셋은 파일명에 묶여 있어, 나누는 «순간» 조용히 반쪽만 보게 된다.
       그중 `W4` 는 오탐이 아니라 **침묵** 쪽으로 깨진다 — 가장 나쁜 방향이다.
    """

    ARCHIVE = "documents/Project_Task/completed_001_030.md"

    def test_no_folder_yields_entry_only(self):
        """🔴 선행 배포가 무해해야 한다 — 문서가 아직 안 나뉜 상태."""
        with TempRepo() as r:
            r.doc("documents/Project_Task.md", "## 3. 완료\n")
            found = C.project_task_files(r.root / "documents")
            self.assertEqual([p.name for p in found], ["Project_Task.md"])

    def test_folder_is_picked_up_in_order(self):
        with TempRepo() as r:
            r.doc("documents/Project_Task.md", "## 3. 완료\n")
            r.doc("documents/Project_Task/completed_031_060.md", "- 항목\n", type_="log")
            r.doc(self.ARCHIVE, "- 항목\n", type_="log")
            names = [p.name for p in C.project_task_files(r.root / "documents")]
            self.assertEqual(names, ["Project_Task.md",
                                     "completed_001_030.md", "completed_031_060.md"])

    def test_w4_finds_closure_in_archive(self):
        """🔴 완료 등재가 아카이브로 옮겨져도 `W4` 가 찾아야 한다.

        못 찾으면 종료된 issue 를 **영영 짚지 않는다** — 경보의 부재가 결함의 부재로 읽힌다.
        """
        with TempRepo() as r:
            # 🔴 fixture 의 `type` 은 «규격 목록에서» 고른다 — 회수된 값을 쓰면
            #    검사가 죽어도 시험이 초록이다(2026-08-21 · 예정 97 의 원인).
            r.doc("documents/Works/x/work_plan.md", "본문\n",
                  type_="work_plan", status="draft")
            r.doc("documents/Project_Task.md", "## 3. 완료\n\n(색인은 아래 폴더에)\n")
            r.doc(self.ARCHIVE,
                  "- **2026-08-07** 끝냈다 → [진척](../Works/x/work_task.md)\n", type_="log")
            found = codes(C.check_closed_issues(r.root, r.root / "documents"))
            self.assertIn("W4", found)

    def test_archive_is_wholly_a_completed_zone(self):
        """아카이브는 절 머리가 없다 — 전체가 면제 구역이어야 한다(체계 §6.2)."""
        with TempRepo() as r:
            p = r.doc(self.ARCHIVE, "- **2026-08-07** 옛 항목 W2 ①\n", type_="log")
            doc = C.load(p, r.root)
            self.assertTrue(all(C._completed_zone(doc)))

    def test_archive_item_rules_still_apply(self):
        """규칙은 그대로이고 «대상» 만 옮겨 갔다 — 링크 없음 · 길이 상한."""
        with TempRepo() as r:
            r.doc("documents/Project_Task.md", "## 3. 완료\n")
            r.doc(self.ARCHIVE, "- **2026-08-07** 링크가 없다\n", type_="log")
            found = codes(C.check_project_task(r.root, r.root / "documents", C.Thresholds()))
            self.assertIn("W8", found)

    def test_entry_section_rules_do_not_apply_to_archive(self):
        """아카이브에 날짜 목록이 있는 것은 «정상» 이다 — §1·§2 규칙을 적용하면 전량 오탐이다."""
        with TempRepo() as r:
            r.doc("documents/Project_Task.md", "## 1. 진행 중\n\n| 작업 | 상태 |\n|---|---|\n")
            r.doc(self.ARCHIVE,
                  "- **2026-08-07** 끝 → [x](../Works/x/work_task.md)\n", type_="log")
            found = codes(C.check_project_task(r.root, r.root / "documents", C.Thresholds()))
            self.assertNotIn("W8", found)

    def test_item_length_counts_body_not_url(self):
        """W8 길이는 «본문» 이다 — 링크 URL 은 세지 않는다 (2026-08-15).

        🔴 침묵 쪽이 판정선이다. 원문으로 세면 긴 파일 이름에 벌점이 붙어
           «뜻이 드러나는 이름» 을 요구하는 체계 §5.7.1 과 반대로 민다.
        """
        with TempRepo() as r:
            r.doc("documents/Project_Task.md", "## 3. 완료\n")
            url = "../Works/" + "a" * 120 + "/work_task.md"      # 원문만 400자대로 민다
            r.doc(self.ARCHIVE,
                  f"- **2026-08-07** {'가' * 250} → [진척]({url})\n", type_="log")
            found = codes(C.check_project_task(r.root, r.root / "documents", C.Thresholds()))
            self.assertNotIn("W8", found)

    def test_long_body_is_still_caught(self):
        """정탐 — 본문 자체가 길면 그대로 잡는다. 계측만 바꿨고 규칙은 그대로다."""
        with TempRepo() as r:
            r.doc("documents/Project_Task.md", "## 3. 완료\n")
            r.doc(self.ARCHIVE,
                  f"- **2026-08-07** {'가' * 320} → [진척](../Works/x/work_task.md)\n",
                  type_="log")
            found = codes(C.check_project_task(r.root, r.root / "documents", C.Thresholds()))
            self.assertIn("W8", found)


# 🔴 `TestUnitProjection`(검사 D7)을 뺐다 (2026-08-16 · 체계 §4.13.2 v8.63).
#    그 검사는 «사람이 옮겼나» 를 물었는데, 옮기는 일 자체를 생성기가 맡으면서
#    물음이 «생성물이 최신인가» 로 바뀌었다 — 시험은 tests/test_gen_module_task.py 다.
#    🔴 순서를 지켰다: 생성기가 check_all 9단계에 «들어간 뒤» 지웠다.
#       먼저 지웠으면 그 사이 아무도 안 보는 창이 열린다.


class TestW4OpenBundle(unittest.TestCase):
    """`W4` 는 «진행 중» 표가 가리키는 묶음을 종료로 읽지 않는다 (Q-566 · [DD-RM-14]<!--r566646774720--> · Phase 323).

    🔴 완료 구역의 링크가 열린 묶음의 폴더를 가리킬 수 있다 — 앞 항목이 넘긴 번호를 경로 꼴로 적고
       착수 때 닻이 새 계획서로 옮기면 경로가 따라 바뀐다(2026-12-05 · 완료 852차 착수).
    🔴 빼는 데 쓰는 것은 `Project_Task.md` 의 «진행 중» 표 하나다 — `module_task.md` 는
       완료 행만 담는 발췌본이라(체계 §4.14.2) 그 완료 행은 종전대로 거둔다.
    """

    ARCHIVE = "documents/Project_Task/completed_001_030.md"
    OPEN_ROW = ("## 1. 진행 중\n\n| 작업 | 상태 | 링크 |\n|------|------|------|\n"
                "| 열린 묶음 | 하는 중 | [진척](Works/{issue}/work_task.md) |\n\n")
    DONE = "## 3. 완료\n\n- **2026-12-05** 앞 묶음 — 남은 것 [Q-1](Works/x/work_plan.md)\n"

    def _w4(self, r) -> list[str]:
        return codes(C.check_closed_issues(r.root, r.root / "documents"))

    def _plan(self, r, issue: str = "x") -> None:
        r.doc(f"documents/Works/{issue}/work_plan.md", "본문\n", type_="work_plan", status="draft")

    def test_open_bundle_is_not_read_as_closed(self):
        with TempRepo() as r:
            self._plan(r)
            r.doc("documents/Project_Task.md", self.OPEN_ROW.format(issue="x") + self.DONE)
            self.assertNotIn("W4", self._w4(r))

    def test_without_in_progress_row_it_still_fires(self):
        """돌연변이 — 같은 완료 링크에서 진행 행만 빼면 종전대로 운다."""
        with TempRepo() as r:
            self._plan(r)
            r.doc("documents/Project_Task.md", self.DONE)
            self.assertIn("W4", self._w4(r))

    def test_other_folder_in_progress_does_not_hide(self):
        """진행 행이 «다른» 폴더를 가리키면 이 폴더는 빼지 않는다."""
        with TempRepo() as r:
            self._plan(r)
            self._plan(r, "y")
            r.doc("documents/Project_Task.md", self.OPEN_ROW.format(issue="y") + self.DONE)
            self.assertIn("W4", self._w4(r))

    def test_archive_link_to_open_bundle(self):
        """완료 링크가 아카이브에 있어도 진입점의 진행 행이 뺀다."""
        with TempRepo() as r:
            self._plan(r)
            r.doc("documents/Project_Task.md", self.OPEN_ROW.format(issue="x") + "## 3. 완료\n")
            r.doc(self.ARCHIVE, "- **2026-12-05** 남은 것 → [Q-1](../Works/x/work_plan.md)\n", type_="log")
            self.assertNotIn("W4", self._w4(r))

    def test_module_task_completed_row_still_fires(self):
        """`module_task.md` 는 빼는 데 쓰지 않는다 — 그 완료 행이 가리키는 열린 폴더는 종전대로 운다."""
        with TempRepo() as r:
            self._plan(r)
            r.doc("documents/Project_Task.md", "## 3. 완료\n")
            r.doc("documents/module_task.md", "## 완료\n\n- **2026-12-05** 끝 → [계획](Works/x/work_plan.md)\n",
                  type_="project_task")
            self.assertIn("W4", self._w4(r))


class TestW4ByPlace(unittest.TestCase):
    """`W4` 는 완료 링크를 이름이 아니라 «자리» 로 거둔다 (Q-616 · Q-617 · [DD-RM-14]<!--r566646774720--> · Phase 335).

    🔴 이름으로 거두면 흡수한 module · 다른 저장소의 같은 이름 폴더가 이 루트의 판정으로 읽힌다 —
       2026-12-16 `triangle_game` 사본에서 거짓 warning(사례 F)과 거짓 침묵(사례 E)을 재현했다.
    🔴 자리가 흡수 module 안이면 그 module 에 진입점(`project_task_files`)이 있을 때 그 module 이, 없을 때 이 루트가 판정한다.
    """

    MOD = "backend"
    UP = "../backend/documents/Works/x/work_plan.md"    # 맨 위 `documents/` 에서 module 폴더로
    OPEN = "## 1. 진행 중\n\n| 작업 | 상태 | 링크 |\n|------|------|------|\n| 열린 일 | 하는 중 | [진척]({link}) |\n\n"

    def _w4(self, root: Path) -> list:
        return C.check_closed_issues(root, root / "documents")

    def _plan(self, r, rel: str) -> None:
        r.doc(rel, "본문\n", type_="work_plan", status="draft")

    def _done(self, link: str) -> str:
        return f"## 3. 완료\n\n- **2026-12-16** 끝 → [계획]({link})\n"

    def test_module_same_name_is_not_read_as_top(self):
        """사례 F — 맨 위 완료 링크가 module 의 `x` 를 가리킨다 · 맨 위 자기 `x` 는 열려 있다 → 맨 위 `x` 를 짚지 않는다."""
        with TempRepo() as r:
            self._plan(r, "documents/Works/x/work_plan.md")
            self._plan(r, f"{self.MOD}/documents/Works/x/work_plan.md")
            r.doc(f"{self.MOD}/documents/Project_Task.md", "## 3. 완료\n")
            r.doc("documents/Project_Task.md", self._done(self.UP))
            self.assertEqual(self._w4(r.root), [])

    def test_module_without_entry_is_judged_by_top(self):
        """사례 E — 자기 진입점이 없는 module 의 폴더는 맨 위가 판정한다(종전에는 맨 위 `Works/x` 만 찾아 침묵했다)."""
        with TempRepo() as r:
            self._plan(r, f"{self.MOD}/documents/Works/x/work_plan.md")
            r.doc("documents/Project_Task.md", self._done(self.UP))
            found = self._w4(r.root)
            self.assertEqual([f.path for f in found], [f"{self.MOD}/documents/Works/x/work_plan.md"])

    def test_module_with_entry_is_judged_once_by_module(self):
        """진입점이 있는 module 은 그 module 루트만 판정한다 — 같은 계획서가 두 루트에서 두 번 울지 않는다."""
        with TempRepo() as r:
            self._plan(r, f"{self.MOD}/documents/Works/x/work_plan.md")
            r.doc(f"{self.MOD}/documents/module_task.md", "## 완료\n\n- **2026-12-16** 끝 → [계획](Works/x/work_plan.md)\n",
                  type_="project_task")
            r.doc("documents/Project_Task.md", self._done(self.UP))
            self.assertEqual(self._w4(r.root), [])
            self.assertEqual(codes(self._w4(r.root / self.MOD)), ["W4"])

    def test_other_repo_and_url_links_are_not_collected(self):
        """다른 저장소 · URL 의 `Works/x/` 는 이 루트의 `x` 가 아니다."""
        with TempRepo() as r:
            self._plan(r, "documents/Works/x/work_plan.md")
            r.doc("documents/Project_Task.md",
                  "## 3. 완료\n\n- 밖 → [계획](../../other/documents/Works/x/work_plan.md)"
                  " · [웹](https://example.com/documents/Works/x/work_plan.md)\n")
            self.assertEqual(self._w4(r.root), [])

    def test_folder_link_without_slash_is_collected_and_file_is_not(self):
        """꼬리 `/` 없는 폴더 링크도 거둔다 · `Works/` 바로 아래가 파일이면 거두지 않는다."""
        with TempRepo() as r:
            self._plan(r, "documents/Works/x/work_plan.md")
            r.doc("documents/Works/README.md", "색인\n", type_="reference")
            r.doc("documents/Project_Task.md", "## 3. 완료\n\n- [폴더](Works/x) · [색인](Works/README.md)\n")
            self.assertEqual(codes(self._w4(r.root)), ["W4"])

    def test_enclosing_parent_in_progress_is_excluded(self):
        """5(a) — module 루트의 판정에서 품은 상위의 «진행 중» 표가 가리키는 자리도 뺀다."""
        with TempRepo() as r:
            (r.root / ".git").mkdir()
            self._plan(r, f"{self.MOD}/documents/Works/x/work_plan.md")
            r.doc(f"{self.MOD}/documents/module_task.md", "## 완료\n\n- **2026-12-16** 끝 → [계획](Works/x/work_plan.md)\n",
                  type_="project_task")
            r.doc("documents/Project_Task.md", self.OPEN.format(link="../backend/documents/Works/x/work_task.md"))
            self.assertEqual(self._w4(r.root / self.MOD), [])

    def test_without_parent_row_module_still_fires(self):
        """돌연변이 — 상위의 진행 행만 빼면 module 루트가 종전대로 운다."""
        with TempRepo() as r:
            (r.root / ".git").mkdir()
            self._plan(r, f"{self.MOD}/documents/Works/x/work_plan.md")
            r.doc(f"{self.MOD}/documents/module_task.md", "## 완료\n\n- **2026-12-16** 끝 → [계획](Works/x/work_plan.md)\n",
                  type_="project_task")
            r.doc("documents/Project_Task.md", "## 3. 완료\n")
            self.assertEqual(codes(self._w4(r.root / self.MOD)), ["W4"])

    def test_in_progress_module_same_name_does_not_hide_top(self):
        """맨 위 «진행 중» 행이 module 의 같은 이름 `x` 를 가리켜도 맨 위 자기 완료 `x` 는 운다 — 이름으로 빼면 침묵한다."""
        with TempRepo() as r:
            self._plan(r, "documents/Works/x/work_plan.md")
            self._plan(r, f"{self.MOD}/documents/Works/x/work_plan.md")
            r.doc("documents/Project_Task.md",
                  self.OPEN.format(link="../backend/documents/Works/x/work_task.md") + self._done("Works/x/work_plan.md"))
            self.assertEqual([f.path for f in self._w4(r.root)], ["documents/Works/x/work_plan.md"])

    def test_archive_entry_depth_resolves_to_same_place(self):
        """완료 아카이브 깊이 — `completed_*/entry_*.md` 의 `../../` 링크가 같은 자리로 풀린다."""
        with TempRepo() as r:
            self._plan(r, "documents/Works/x/work_plan.md")
            r.doc("documents/Project_Task.md", "## 3. 완료\n")
            r.doc("documents/Project_Task/completed_001_030/entry_2026-12-16_x.md",
                  "- 끝 → [계획](../../Works/x/work_plan.md)\n", type_="log")
            self.assertEqual(codes(self._w4(r.root)), ["W4"])

    def test_section_and_angle_links_are_collected(self):
        """`#절` 을 단 링크와 `<…>` 꼴 링크도 같은 자리로 거둔다."""
        for link in ("Works/x/work_plan.md#2", "<Works/x/work_plan.md>"):
            with self.subTest(link=link), TempRepo() as r:
                self._plan(r, "documents/Works/x/work_plan.md")
                r.doc("documents/Project_Task.md", self._done(link))
                self.assertEqual(codes(self._w4(r.root)), ["W4"])

    def test_case_mismatched_link_is_silent(self):
        """대소문자가 어긋난 링크는 거두지 않는다(침묵) — 견주는 두 쪽은 접지 않는다."""
        with TempRepo() as r:
            self._plan(r, "documents/Works/x/work_plan.md")
            r.doc("documents/Project_Task.md", self._done("works/X/work_plan.md"))
            self.assertEqual(self._w4(r.root), [])

    def test_module_root_does_not_collect_parent_completed(self):
        """5(b) — module 루트는 제 task 파일의 완료 구역만 거둔다 · 상위에만 등재된 module 일은 거두지 않는다."""
        with TempRepo() as r:
            (r.root / ".git").mkdir()
            self._plan(r, f"{self.MOD}/documents/Works/x/work_plan.md")
            r.doc(f"{self.MOD}/documents/module_task.md", "## 완료\n", type_="project_task")
            r.doc("documents/Project_Task.md", self._done(self.UP))
            self.assertEqual(self._w4(r.root / self.MOD), [])


class TestUnitTaskAxis(unittest.TestCase):
    """`module_task` 는 `Project_Task` 와 «같은 규격» 을 받는다 (체계 §4.13.2 · v8.51).

    🔴 **침묵 쪽이 더 위험하다.** 규격만 정하고 검사기를 안 고치면
       `W8`·`D5`·`W4`·`W11`·`D6` 여섯이 그 파일에서 **통째로 안 돈다** —
       경고가 느는 것이 아니라 **아무 일도 일어나지 않는다.**

    🔴 면제 구역은 반대로 «즉시» 드러난다 — 안 걸면 누적 항목이
       `R1`·`W2` 로 한꺼번에 붉어진다(`_completed_zone` docstring).
    """

    ENTRY = "documents/module_task.md"
    ARCHIVE = "documents/module_task/completed_001_030.md"

    def test_entry_gets_w8(self):
        """정탐 — 완료 항목에 링크가 없으면 잡는다."""
        with TempRepo() as r:
            r.doc(self.ENTRY, "## 3. 완료\n\n- **2026-08-07** 링크가 없다\n", type_="log")
            found = codes(C.check_project_task(r.root, r.root / "documents", C.Thresholds()))
            self.assertIn("W8", found, "module_task 가 양식 검사를 받지 않는다")

    def test_archive_item_rules_apply(self):
        """정탐 — 아카이브 항목도 `Project_Task/` 와 같은 잣대다."""
        with TempRepo() as r:
            r.doc(self.ENTRY, "## 3. 완료\n", type_="log")
            r.doc(self.ARCHIVE, "- **2026-08-07** 링크가 없다\n", type_="log")
            found = codes(C.check_project_task(r.root, r.root / "documents", C.Thresholds()))
            self.assertIn("W8", found)

    def test_archive_is_a_completed_zone(self):
        """🔴 면제 — 아카이브는 «전체가» 누적 구역이라 옛 표기를 벌하지 않는다."""
        with TempRepo() as r:
            p = r.doc(self.ARCHIVE, "- **2026-08-07** 옛 항목 W2 ①\n", type_="log")
            self.assertTrue(all(C._completed_zone(C.load(p, r.root))),
                            "module_task 아카이브가 면제를 못 받는다 — 옛 항목이 한꺼번에 붉어진다")

    def test_entry_completed_section_is_exempt(self):
        """진입점의 «완료» 절도 면제 구역이다."""
        with TempRepo() as r:
            p = r.doc(self.ENTRY, "## 1. 진행 중\n\n본문\n\n## 3. 완료\n\n- **2026-08-07** ①\n",
                      type_="log")
            flags = C._completed_zone(C.load(p, r.root))
            self.assertTrue(any(flags), "완료 절이 면제되지 않는다")

    def test_project_task_unchanged(self):
        """🔴 회귀 — 기존 `Project_Task` 동작이 그대로다. 이것이 판정선이다."""
        with TempRepo() as r:
            r.doc("documents/Project_Task.md", "## 3. 완료\n\n- **2026-08-07** 링크가 없다\n")
            found = codes(C.check_project_task(r.root, r.root / "documents", C.Thresholds()))
            self.assertIn("W8", found)


class TestAsciiNames(Base):
    """`W10` 파일명·폴더명은 영문으로 — 2026-08-07 신설 (체계 §5.7.1)."""

    def test_korean_file_name(self):
        self.assertIn("W10", self.find("본문\n", rel="documents/타당성_분석.md"))

    def test_one_korean_word_is_enough(self):
        """🔴 실물 위반 3건이 이 꼴이었다 — 영문 이름에 한 낱말만 한글이다."""
        rel = "documents/change_log_2026-08-04_2차_apply_rule.md"
        self.assertIn("W10", self.find("본문\n", rel=rel))

    def test_ascii_name_is_clean(self):
        self.assertNotIn("W10", self.find("본문\n", rel="documents/feasibility.md"))

    def test_korean_body_is_not_a_violation(self):
        """🔴 본문은 한국어가 기본이다 — 이 검사는 «이름만» 본다."""
        self.assertNotIn("W10", self.find("한국어 본문이다.\n", rel="documents/ok.md"))

    def test_korean_folder_name(self):
        """폴더도 대상이다 — 실물 1건을 `triangle_game` 에서 찾았다."""
        with TempRepo() as r:
            r.doc("documents/Works/보류/x.md", "본문\n")
            self.assertIn("W10", codes(C.run(r.root, "documents")))

    # ── 꼴 판정 (체계 §5.7.3~6 · v8.170) ──────────────────────────────
    def test_pascal_unit_folder_is_flagged(self):
        """🔴 본 시험 — 지도에 없는 이름은 소문자다. `Deploy` 가 이렇게 태어났다."""
        with TempRepo() as r:
            r.doc("documents/Implementation/Deploy/x/feature_plan.md", "본문\n")
            self.assertIn("W10", codes(C.run(r.root, "documents")))

    def test_lowercase_unit_folder_is_clean(self):
        with TempRepo() as r:
            r.doc("documents/Implementation/deploy/x/feature_plan.md", "본문\n")
            self.assertNotIn("W10", codes(C.run(r.root, "documents")))

    def test_map_vocabulary_keeps_its_own_spelling(self):
        """지도가 열거한 이름은 대문자라도 통과한다 — 꼴이 아니라 «조회» 다."""
        with TempRepo() as r:
            r.doc("documents/Integration_Test/x.md", "본문\n")
            self.assertNotIn("W10", codes(C.run(r.root, "documents")))

    def test_date_and_version_in_a_filename_are_allowed(self):
        """🔴 초안이 여기서 깨졌다 — 「소문자 + 밑줄」로는 실물 472건이 걸렸다."""
        rel = "documents/change_log_2026-07-28_v7.1_glossary.md"
        self.assertNotIn("W10", self.find("본문\n", rel=rel))

    def test_entry_point_is_exempt_by_declaration(self):
        """🔴 이름이 아니라 «선언» 이 면제를 준다 (v8.181 · ADR-DS-0028).

        종전에는 「파일 이름 == 폴더 이름」이 열쇠였는데, 실측(2026-09-06)에서
        그 유도가 파일 둘 이상인 폴더 **325개 중 32개**만 덮었다.
        """
        with TempRepo() as r:
            r.doc("documents/OCD/000_OCD_ai_agent_skills.md", "본문" + chr(10), entrypoint="file")
            self.assertNotIn("W10", codes(C.run(r.root, "documents")))

    def test_registered_abbreviation_passes(self):
        """🔴 본 시험 — 검사기를 «안 고치고» 저장소가 연다 (체계 §5.7.6)."""
        with TempRepo() as r:
            (r.root / ".doccheck.json").write_text(
                '{"names": {"abbr": ["API"]}}', encoding="utf-8")
            r.doc("documents/Guide/API_guide.md", "본문\n")
            self.assertNotIn("W10", codes(C.run(r.root, "documents")))

    def test_unregistered_abbreviation_is_flagged(self):
        """등록이 «있어야» 열린다 — 모양만으로는 안 열린다."""
        with TempRepo() as r:
            r.doc("documents/Guide/API_guide.md", "본문\n")
            self.assertIn("W10", codes(C.run(r.root, "documents")))

    def test_cli_spec_name_is_out_of_shape_scope(self):
        """🔴 `SKILL.md` 는 «남이 정한 이름» 이다 — 꼴 판정은 문서 축에만 든다."""
        with TempRepo() as r:
            d = r.root / "skills" / "doc-work"
            d.mkdir(parents=True, exist_ok=True)
            (d / "SKILL.md").write_text("본문\n", encoding="utf-8")
            self.assertNotIn("W10", codes(C.run(r.root, "skills")))

    def test_non_ascii_still_caught_outside_the_doc_axis(self):
        """🔴 «영문인가» 는 축을 가리지 않는다 — git·URL 은 어디서나 깨진다."""
        with TempRepo() as r:
            d = r.root / "skills" / "doc-work"
            d.mkdir(parents=True, exist_ok=True)
            (d / "한글.md").write_text("본문\n", encoding="utf-8")
            self.assertIn("W10", codes(C.run(r.root, "skills")))

    def test_pycache_is_not_a_document(self):
        """🔴 꼴 판정을 넓히자 그 자리에서 8건이 떴다 — git 도 무시하는 폴더다."""
        with TempRepo() as r:
            r.doc("documents/Works/x/work_plan.md", "본문\n")
            (r.root / "documents/Works/x/__pycache__").mkdir(parents=True, exist_ok=True)
            self.assertNotIn("W10", codes(C.run(r.root, "documents")))

    def test_two_digit_code_is_read_whole(self):
        """🔴 `D3` 의 표 대조는 «두 자리» 를 통째로 읽어야 한다.

        `[EFWLDR]\\d` 였다면 표의 「W10」을 「W1」로 읽어,
        **등재해 두고도 «빠졌다» 고 보고한다.** W10 이 첫 두 자리 코드다.
        """
        self.assertIn("W10", C.CELL_CODE.findall("| **W10** | 파일명이 영문이 아니다 |"))


class TestReferences(Base):
    """`R1` 표지 없는 지칭어 — 예외를 넣기 전 73건, 넣은 뒤 14건이었다."""

    def test_bare_section_reference(self):
        self.assertIn("R1", self.find("자세한 것은 §4.6 을 보라.\n"))

    def test_labelled_reference_is_clean(self):
        self.assertNotIn("R1", self.find("자세한 것은 체계 §5.6 을 보라.\n"))

    def test_own_section_is_exempt(self):
        """자기 절 참조 — 문맥이 종류를 정하므로 표지가 필요 없다."""
        self.assertNotIn("R1", self.find("## 4.6 검사\n\n위 §4.6 을 보라.\n"))

    def test_label_inside_backticks_counts(self):
        """🔴 2026-08-04 — 백틱 «안» 의 표지도 표지다. 종전에는 걸렸다.

        원인은 오탐이 아니라 **부작용**이었다 — 「백틱 안은 지칭이 아니다」 규칙이
        한 문자열로 처리되어 **표지까지 함께 지웠다.** 한 세션에서 세 번 걸린 뒤 찾았다.
        """
        self.assertNotIn("R1", self.find("근거는 `SDD` §3.4 다.\n"))

    def test_reference_inside_backticks_is_not_checked(self):
        """반대쪽 — 백틱 «안» 의 지칭어는 여전히 검사 대상이 아니다(표기 예시다).

        이 시험이 없으면 위 수정이 「백틱 제외」를 통째로 없애도 통과한다.
        """
        self.assertNotIn("R1", self.find("이 문서는 `§4.6` 을 예시로 든다.\n"))

    def test_label_after_backtick_block_still_needed(self):
        """백틱이 있다고 표지가 «생기지» 는 않는다 — 무관한 코드 뒤의 절 참조는 걸린다."""
        self.assertIn("R1", self.find("`check_docs.py` 를 돌린 뒤 §4.6 을 보라.\n"))


class TestSectionRefs(Base):
    """`R2` 가리키는 절이 그 문서에 없다.

    🔴 `E3` 는 «그 경로에 파일이 있나» 까지만 본다 — 절이 옮겨지면 링크는 살아 있는 채로
       엉뚱한 곳을 가리킨다. 2026-08-06 에 잔여 참조 5건이 그렇게 남았고 검사 4종이 전부 통과했다.
    """

    ENTRY = (
        "| 절 | 무엇을 정하나 | 파일 |\n"
        "|---|---|---|\n"
        "| §4 | 공통 형식 | [`04_format.md`](04_format.md) |\n"
        "| §8 | 설계 근거 | [`Decisions/README.md`](Decisions/README.md) |\n"
    )

    def probe(self, body: str) -> list[str]:
        with TempRepo() as r:
            ds = "documents/documentation_system/"
            r.doc(ds + "README.md", self.ENTRY)
            r.doc(ds + "04_format.md", "## 4. 공통 형식\n\n### 4.6 서식 검사\n")
            r.doc(ds + "Decisions/README.md", "## 1. ADR 목록\n")
            return codes(C.run_one(r.root, r.doc("documents/x.md", body)))

    def test_dead_section_is_caught(self):
        """옮겨진 절을 «옛 번호» 로 가리키면 잡는다 — 이 검사의 존재 이유다."""
        self.assertIn("R2", self.probe("규격은 체계 §4.1.99 가 갖는다.\n"))

    def test_live_section_is_clean(self):
        """살아 있는 절은 잡지 않는다 — 한쪽만 두면 넓히다가 오탐이 늘어도 초록이다."""
        self.assertNotIn("R2", self.probe("규격은 체계 §5.6 이 갖는다.\n"))

    def test_top_level_number_is_not_judged(self):
        """🔴 「§N = 그 파일 전체」는 «지도» 가 정한다 — 제목 번호를 요구하면 오탐이다.

        체계 §9 은 `Decisions/README.md` 전체를 뜻하고 그 파일은 번호 없는 제목을 쓴다.
        첫 실행에서 실제로 이 오탐이 났다(2026-08-06).
        """
        self.assertNotIn("R2", self.probe("근거는 체계 §9 이 갖는다.\n"))

    def test_backtick_is_not_checked(self):
        """백틱 안은 «옛 번호를 밝히는» 표기다 — 판정하지 않는다."""
        self.assertNotIn("R2", self.probe("v8.10 이전에는 `체계 §5.1.1` 이었다.\n"))

    def test_unmapped_number_is_not_judged(self):
        """지도에 없는 최상위 번호는 판정하지 않는다.

        체계 문서가 없는 저장소에서 전량 경고를 내면 체계 §5.6.3 (2) 가 막는
        «해당 없는 것에 우는 경보» 가 되어 곧 무시된다.
        """
        self.assertNotIn("R2", self.probe("체계 §99.1 을 보라.\n"))


class TestFrontmatter(Base):
    """`F1`~`F4` — `type` 에서 수명주기를 유도하므로 값이 틀리면 판정이 뒤집힌다."""

    def test_missing_frontmatter(self):
        with TempRepo() as r:
            f = r.root / "documents" / "x.md"
            f.write_text("# 제목\n본문\n", encoding="utf-8")
            self.assertIn("F1", codes(C.run_one(r.root, f)))

    def test_bad_status(self):
        self.assertIn("F2", self.find("본문\n", status="아무거나"))

    def test_bad_type(self):
        self.assertIn("F4", self.find("본문\n", type_="없는종류"))

    def test_valid_frontmatter_is_clean(self):
        got = self.find("본문\n")
        self.assertNotIn("F1", got)
        self.assertNotIn("F2", got)
        self.assertNotIn("F4", got)

    def test_index_type_is_valid(self):
        """색인 문서의 type — `index` 는 `changelog_index` 로 갈렸다(2026-08-16 회수)."""
        self.assertNotIn("F4", self.find("본문\n", type_="changelog_index"))
        self.assertIn("F4", self.find("본문\n", type_="index"))

    def test_index_is_not_exempt_from_frozen_line_checks(self):
        """색인은 «갱신» 이라 기존 줄 검사를 받는다 — `log` 였을 때는 면제였다.

        누적·박제는 «기존 줄 불변» 이라 면제를 받는다(frozen_lines).
        색인은 생성물이라 **매번 통째로 덮어써지므로** 그 면제가 성립하지 않는다.
        이 짝이 v8.18 이 실제로 바꾼 동작이다.

        🔴 재던 검사를 `W2` 에서 `W9` 로 옮겼다 (v8.128 · 2026-08-24).
           `W2` 는 그 뒤 «다른 근거» 로 색인을 면제했다 — 아래 시험이 그것을 잰다.
           v8.18 이 세운 «누적 면제가 없다» 는 그대로이고, 그것을 재는 자리만 바뀌었다.
        """
        self.assertIn("W9", self.find("🟢 되고 있다\n", type_="changelog_index"))
        self.assertNotIn("W9", self.find("🟢 되고 있다\n", type_="changelog"))

    def test_generated_index_is_exempt_from_ambiguous_width(self):
        """생성 색인은 `W2` 를 받지 않는다 — 고칠 자리가 없다 (v8.128).

        🔴 v8.18 의 판정을 «좁힌다». 저쪽은 *"누적이 아니다"* 를 근거로 면제를 걷었고
           그 판단은 맞다. 다만 **«사람이 그 줄을 고칠 수 있나» 는 묻지 않았다.**

        색인의 모호 폭 문자는 **언제나 원본에서 온다** — 생성기는 그런 문자를 만들지 않는다.
        원본이 갱신형이면 **거기서** `W2` 가 잡히고, 박제면 어느 쪽도 못 고친다.
        실측: `v7.5` 「단계 번호에서 원문자(`①`)를 뺐다」가 색인에서 울었는데
        그 `①` 은 **무엇을 뺐는지 가리키는 글자**라 바꾸면 제목이 뜻을 잃는다.
        """
        self.assertNotIn("W2", self.find("① 단계\n", type_="changelog_index"))
        self.assertIn("W2", self.find("① 단계\n", type_="rule_file"))


class TestLinks(Base):
    """`E3` 깨진 상대 링크 — 이동·개명 뒤에 «반드시» 난다."""

    def test_broken_relative_link(self):
        self.assertIn("E3", self.find("[없는 것](./nope.md) 참조\n"))

    def test_existing_link_is_clean(self):
        with TempRepo() as r:
            r.doc("documents/target.md", "본문\n")
            f = r.doc("documents/x.md", "[대상](./target.md)\n")
            self.assertNotIn("E3", codes(C.run_one(r.root, f)))

    def test_link_inside_fence_is_not_a_link(self):
        """코드 펜스 안의 링크는 렌더되지 않는다 — 오탐 자리."""
        self.assertNotIn("E3", self.find("```md\n[예시](./nope.md)\n```\n"))

    def test_anchor_link_is_caught(self):
        """🔴 앵커는 «파일이 살아 있어도» 잡는다 — 제목이 바뀌면 조용히 깨진다(체계 §5.3.1)."""
        with TempRepo() as r:
            r.doc("documents/target.md", "## 3. 어떤 절\n")
            f = r.doc("documents/x.md", "[대상](./target.md#3-어떤-절)\n")
            self.assertIn("E3", codes(C.run_one(r.root, f)))

    def test_same_file_anchor_is_caught(self):
        """파일 이름 없이 `](#제목)` 만 적어도 앵커다 — 「깨진 링크」 경로로는 안 잡혔다."""
        self.assertIn("E3", self.find("[위로](#머리말)\n"))

    def test_external_url_fragment_is_clean(self):
        """외부 URL 의 조각은 우리 규칙 밖이다 — 그 문서의 제목은 우리가 안 옮긴다."""
        self.assertNotIn("E3", self.find("[규격](https://example.com/a#frag)\n"))

    def test_anchor_inside_fence_is_not_a_link(self):
        """🔴 규격 문서가 «금지된 형태» 를 예시로 적는다 — 그 자리가 오탐 자리다."""
        self.assertNotIn("E3", self.find("```md\n[예시](./target.md#제목)\n```\n"))
        self.assertNotIn("E3", self.find("금지 형태는 `](파일.md#앵커)` 다\n"))


class TestAmbiguousWidth(Base):
    """`W2` 모호 폭 문자 — 터미널이 반칸만 배정해 계층이 눌린다."""

    def test_circled_number_is_caught(self):
        self.assertIn("W2", self.find("### ① 첫째\n"))

    def test_frozen_document_is_exempt(self):
        """🔴 박제·누적은 «이미 쓴 줄을 고치지 않는» 문서라 보고하지 않는다."""
        self.assertNotIn("W2", self.find("### ① 첫째\n", rel="documents/Works/x/work_plan.md",
                                         type_="work_plan", status="closed"))


class TestCodeRegistry(unittest.TestCase):
    """`D3` 검사 코드 전수 목록 — 「목록이 낡는 것」을 잡는다(`SR-35` 가 비워 둔 자리).

    🔴 **정본을 주입한다** (Q-141 · 2026-08-27) — 전수의 정본이 «소스» 로 바뀌었는데
       `TempRepo` 에는 `scripts/` 가 없다. 주입하지 않으면 검사가 «판정을 건너뛰어»
       시험이 아무것도 재지 않은 채 통과한다(거짓 통과).
    """

    def setUp(self) -> None:
        self._patch = mock.patch.object(C, "source_codes", lambda root: set(C.CODE_ORDER))
        self._patch.start()
        self.addCleanup(self._patch.stop)

    def _write(self, root, rel: str, codes) -> None:
        rows = "\n".join(f"| **{c}** 설명 | 왜 | 어떻게 |" for c in codes)
        f = root / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text("| 코드 | 왜 | 어떻게 |\n|---|---|---|\n" + rows + "\n", encoding="utf-8")

    def test_all_registered_is_clean(self):
        with TempRepo() as r:
            for rel, _, _mode in C.CODE_REGISTRIES:
                self._write(r.root, rel, C.CODE_ORDER)
            self.assertEqual(codes(C.check_code_registry(r.root)), [])

    def test_missing_code_is_caught(self):
        """🔴 2026-08-04 실사고 — `W9` 를 신설하고 두 skill 표에 넣지 않아
        세 목록이 **22·21·20** 으로 갈렸다. 계획서가 *"되풀이하지 않는다"* 고
        적어 둔 자리에서 났다."""
        with TempRepo() as r:
            for rel, _, _mode in C.CODE_REGISTRIES:
                self._write(r.root, rel, C.CODE_ORDER)
            self._write(r.root, C.CODE_REGISTRIES[1][0], [c for c in C.CODE_ORDER if c != "W9"])
            found = C.check_code_registry(r.root)
            self.assertEqual(codes(found), ["D3"])
            self.assertIn("W9", found[0].message)

    def test_grouped_cell_counts_all(self):
        """`| **E1·E2·E3** |` 처럼 묶인 칸도 셋 다 등재로 센다 — `doc-work` 가 그렇게 쓴다."""
        with TempRepo() as r:
            rest = [c for c in C.CODE_ORDER if c not in ("E1", "E2", "E3")]
            for rel, _, _mode in C.CODE_REGISTRIES:
                f = r.root / rel
                f.parent.mkdir(parents=True, exist_ok=True)
                rows = "\n".join(f"| **{c}** | 왜 | 어떻게 |" for c in rest)
                f.write_text("| 코드 | 왜 | 어떻게 |\n|---|---|---|\n"
                             "| **E1·E2·E3** | 오류 | 즉시 |\n" + rows + "\n", encoding="utf-8")
            self.assertEqual(codes(C.check_code_registry(r.root)), [])

    def test_missing_file_is_skipped(self):
        """🔴 이 검사기는 다른 저장소에도 배포된다 — 그쪽에는 skill 이 없다."""
        with TempRepo() as r:
            self.assertEqual(codes(C.check_code_registry(r.root)), [])

    def test_body_mention_is_not_registration(self):
        """본문에 코드가 나오는 것은 등재가 아니다 — `cell1` 은 표의 «첫 칸» 만 본다.

        🔴 `line` 자리는 세지 «않는다» (Q-141) — 그 모드는 줄 전체를 보므로 본문
           언급을 가릴 수 «없다». 범위 표기를 읽으려고 일부러 치른 값이며,
           아래 시험이 그 한계를 못 박는다.
        """
        cell1 = [rel for rel, _lab, mode in C.CODE_REGISTRIES if mode == "cell1"]
        with TempRepo() as r:
            for rel in cell1:
                self._write(r.root, rel, [c for c in C.CODE_ORDER if c != "W9"])
                (r.root / rel).write_text(
                    (r.root / rel).read_text(encoding="utf-8") + "\n본문에서 W9 를 언급한다.\n",
                    encoding="utf-8")
            self.assertEqual(len(C.check_code_registry(r.root)), len(cell1))

    def test_line_mode_cannot_tell_body_from_table(self):
        """알려진 한계 — `line` 모드는 본문 언급도 등재로 센다."""
        line_mode = [rel for rel, _lab, mode in C.CODE_REGISTRIES if mode == "line"]
        self.assertTrue(line_mode, "`line` 자리가 하나는 있어야 이 시험이 성립한다")
        with TempRepo() as r:
            for rel in line_mode:
                self._write(r.root, rel, [c for c in C.CODE_ORDER if c != "W9"])
                (r.root / rel).write_text(
                    (r.root / rel).read_text(encoding="utf-8") + "\n본문에서 W9 를 언급한다.\n",
                    encoding="utf-8")
            self.assertEqual(codes(C.check_code_registry(r.root)), [])


class TestCompletedTrace(unittest.TestCase):
    """`D5` — 완료 등재가 «경위» 를 가리키는가.

    🔴 계기(2026-08-13 · 112차): 작업 폴더 없이 끝낸 작업이 **등재에만** 흔적을 남겼다.
       만들지 «않은» 폴더는 `D2`·`W4`·`hook H7` 어느 쪽의 대상도 아니다.
    """

    ARCHIVE = "documents/Project_Task/completed_001_030.md"

    def _find(self, item: str) -> list[str]:
        with TempRepo() as r:
            r.doc("documents/Project_Task.md", "## 1. 진행 중\n\n## 2. 예정\n\n## 3. 완료\n", type_="log")
            r.doc(self.ARCHIVE, f"# 완료 이력\n\n{item}\n", type_="log")
            return codes(C.check_project_task(r.root, r.root / "documents", C.Thresholds()))

    def test_artifact_only_is_caught(self):
        """산출물만 가리키면 걸린다 — 실사고 형태 그대로다."""
        self.assertIn("D5", self._find(
            "- **2026-08-13 (112차)** 안내서를 냈다 — [`Guide/x`](../Guide/x.md)"))

    def test_work_doc_is_clean(self):
        """작업 문서를 가리키면 침묵한다."""
        for target in ("../Works/a/walkthrough.md", "../Works/a/work_task.md",
                       "../Implementation/u/f/feature_task/phase_63.md"):
            with self.subTest(target=target):
                self.assertNotIn("D5", self._find(f"- **2026-08-13** 했다 — [경위]({target})"))

    def test_trace_dirs_are_exempt(self):
        """🔴 변경이력·ADR·조사는 «경위» 다 — 예외가 살아 있나.

        특히 `Analysis/` 는 [체계 §4.8.3]<!--r478213905566--> 이 **폴더를 금지**하므로 걸리면 안 된다.
        """
        for target in ("../documentation_system/Changelog/change_log_x.md",
                       "../Decisions/0009_x.md", "../Analysis/x.md"):
            with self.subTest(target=target):
                self.assertNotIn("D5", self._find(f"- **2026-08-13** 했다 — [근거]({target})"))

    def test_single_file_changelog_is_exempt(self):
        """🔴 변경이력이 «한 파일» 인 계열도 경위다 (2026-08-28 · 317차).

        폴더형(`/Changelog/`)만 보던 탓에 `SDD/rule_monitoring/CHANGELOG.md` 를
        가리킨 항목이 «산출물만 링크됐다» 로 잘못 걸렸다.
        """
        for target in ("../../SDD/rule_monitoring/CHANGELOG.md",
                       "../CHANGELOG.md"):
            with self.subTest(target=target):
                self.assertNotIn("D5", self._find(f"- **2026-08-28** 했다 — [경위]({target})"))

    def test_slug_suffixed_phase_is_a_trace(self):
        """🔴 Phase 파일 이름의 «slug 변종» 도 경위다 (2026-08-28 · 319차).

        실측: `feature_task/` 아래 324개 중 **16개**가 `phase_14_changed_first.md` 꼴이다.
        숫자로 끝나는 꼴만 보면 그 Feature 의 완료 항목이 통째로 «경위 없음» 이 된다.
        """
        for target in ("../../Implementation/u/f/feature_task/phase_14_changed_first.md",
                       "../../Works/a/work_task/phase_07_skeleton.md"):
            with self.subTest(target=target):
                self.assertNotIn("D5", self._find(f"- **2026-08-28** 했다 — [경위]({target})"))

    def test_second_link_rescues(self):
        """링크가 둘이면 «하나라도» 경위면 통과한다 — 오늘 112차를 고친 방식이다."""
        self.assertNotIn("D5", self._find(
            "- **2026-08-13** 냈다 — [산출물](../Guide/x.md) → [경위](../Works/a/walkthrough.md)"))


class TestStepRegistry(unittest.TestCase):
    """`D4` — `check_all` 의 «단계» 가 skill 의 그 절에서 빠졌다.

    🔴 `D3` 와 다른 축이다 — 저쪽은 검사 «코드» 를 세고 이것은 «단계» 를 본다.
    """

    @staticmethod
    def _steps() -> list[str]:
        from check_all import CHECKS
        return [script for _, script, _ in CHECKS]

    @classmethod
    def _unique_step(cls) -> str:
        """🔴 «한 번만 쓰이는» 단계를 골라 뺀다 (2026-08-13).

        `check_all` 이 같은 스크립트를 손잡이만 바꿔 두 번 쓰기 시작하면서
        「마지막 것을 뺀다」가 통하지 않게 됐다 — 이름이 다른 단계에 남아 있어
        `D4` 가 못 본다. **그 한계 자체가 계획서 §7.6 에 적혀 있다.**
        """
        steps = cls._steps()
        return next(s for s in reversed(steps) if steps.count(s) == 1)

    def _write(self, root, rel: str, marker: str, steps) -> None:
        f = root / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        cmds = "\n".join(f"python scripts/{s} --root <루트>" for s in steps)
        f.write_text(f"{marker} 검사 실행\n\n```bash\n{cmds}\n```\n\n## 9. 다른 절\n",
                     encoding="utf-8")

    def _write_all(self, root, steps=None) -> None:
        for rel, marker, _ in C.STEP_REGISTRIES:
            self._write(root, rel, marker, steps or self._steps())

    def test_all_steps_registered_is_clean(self):
        with TempRepo() as r:
            self._write_all(r.root)
            self.assertEqual(codes(C.check_step_registry(r.root)), [])

    def test_missing_step_is_caught(self):
        """🔴 2026-08-09 실사고 — `check_all` 에 5단계를 넣고 `doc-work` 를 안 고쳤는데
        **아무 경보도 없었다.** 변경 계약은 그 뒤에 생겨 «이미 커밋된 낡음» 에는
        영영 발화하지 않는다. 그래서 «현재 상태» 를 보는 대조가 필요하다."""
        with TempRepo() as r:
            self._write_all(r.root)
            rel, marker, _ = C.STEP_REGISTRIES[1]
            gone = self._unique_step()
            self._write(r.root, rel, marker, [s for s in self._steps() if s != gone])
            found = C.check_step_registry(r.root)
            self.assertEqual(codes(found), ["D4"])
            self.assertIn(gone, found[0].message)

    def test_mention_in_other_section_is_not_registration(self):
        """🔴 절 «밖» 의 언급은 등재가 아니다 — 이것이 «절 범위» 를 고른 이유다.
        실물 `doc-work` 는 `gen_work_task_index` 를 색인 생성 절에서 이미 두 번 쓴다.
        문서 전체를 보면 그것이 등재로 읽혀 낡음을 통과시킨다."""
        with TempRepo() as r:
            self._write_all(r.root)
            rel, marker, _ = C.STEP_REGISTRIES[1]
            gone = self._unique_step()
            self._write(r.root, rel, marker, [s for s in self._steps() if s != gone])
            f = r.root / rel
            f.write_text(f.read_text(encoding="utf-8") + f"\n다른 절에서 {gone} 를 쓴다.\n",
                         encoding="utf-8")
            self.assertEqual(codes(C.check_step_registry(r.root)), ["D4"])

    def test_renamed_section_is_reported_not_silent(self):
        """🔴 절 제목이 바뀌었을 때 **조용히 꺼지는 것**이 가장 나쁘다.
        `D3` 가 `04_공통형식.md` → `04_format.md` 개명 때 겪은 자리다 —
        경보의 부재가 결함의 부재로 읽힌다."""
        with TempRepo() as r:
            self._write_all(r.root)
            rel, _, _ = C.STEP_REGISTRIES[1]
            self._write(r.root, rel, "### 9.9", self._steps())
            found = C.check_step_registry(r.root)
            self.assertEqual(codes(found), ["D4"])
            self.assertEqual(found[0].name, "D4.section_marker_not_found")

    def test_missing_file_is_skipped(self):
        """🔴 이 검사기는 다른 저장소에도 배포된다 — 그쪽에는 `skills/` 가 없다."""
        with TempRepo() as r:
            self.assertEqual(codes(C.check_step_registry(r.root)), [])


class TestWarningBaseline(unittest.TestCase):
    """경고 기준선 — 「늘었는가」를 잡는다 (SDD §5.2).

    🔴 계기는 2026-08-06 의 두 번 놓침이다 — `W9` 27→33 과 `W8` 9→10 이
       요약에서 「통과」로 접혀 보이지 않았다. 경고를 «막지 않는» 등급으로 둔 결과,
       *"무시해도 되는 경고"* 와 *"방금 늘어난 경고"* 가 같은 화면이 됐다.
    """

    def f(self, code: str, n: int = 1) -> list:
        return [C.Finding(code, "documents/x.md", i + 1, "m") for i in range(n)]

    # 🔴 출력을 삼킨다 — 시험 로그에 섞이면 «실패» 가 그 속에 묻힌다
    def delta(self, root, findings) -> int:
        with contextlib.redirect_stdout(io.StringIO()):
            return C.report_delta(root, "documents", findings)

    def write(self, root, findings, stamp="2026-08-06") -> None:
        with contextlib.redirect_stdout(io.StringIO()):
            C.write_baseline(root, "documents", findings, stamp)

    def test_errors_are_not_counted(self):
        """오류는 이미 exit 1 이라 기준선이 할 일이 없다."""
        counts = C.count_warnings(self.f("E1", 3) + self.f("W9", 2))
        self.assertEqual(counts, {"W9": 2})

    def test_missing_baseline_is_not_a_growth(self):
        """🔴 «기준선이 없다» 와 «0건이다» 는 다르다 — 없으면 판정하지 않는다."""
        with TempRepo() as r:
            self.assertIsNone(C.load_baseline(r.root, "documents"))
            self.assertEqual(self.delta(r.root, self.f("W9", 5)), 0)

    def test_growth_returns_one(self):
        with TempRepo() as r:
            self.write(r.root, self.f("W9", 3))
            self.assertEqual(self.delta(r.root, self.f("W9", 4)), 1)

    def test_same_or_fewer_returns_zero(self):
        """줄어든 것은 알려 주되 실패로 보지 않는다 — 갱신을 «유도» 할 뿐이다."""
        with TempRepo() as r:
            self.write(r.root, self.f("W9", 3))
            self.assertEqual(self.delta(r.root, self.f("W9", 3)), 0)
            self.assertEqual(self.delta(r.root, self.f("W9", 1)), 0)

    def test_new_code_counts_as_growth(self):
        """기준선에 없던 코드가 나타나면 0 → n 이다."""
        with TempRepo() as r:
            self.write(r.root, self.f("W9", 3))
            self.assertEqual(
                self.delta(r.root, self.f("W9", 3) + self.f("W2", 1)), 1)

    def test_broken_baseline_does_not_block(self):
        """🔴 깨진 파일이 작업을 막지 않는다 — 없는 것으로 본다."""
        with TempRepo() as r:
            C.baseline_path(r.root, "documents").write_text("{ 깨짐", encoding="utf-8")
            self.assertIsNone(C.load_baseline(r.root, "documents"))

    def test_broken_baseline_is_told_apart_from_none(self):
        """🔴 깨진 것과 없는 것을 화면에서 가른다 — 할 일이 다르다(2026-11-12 `W4` · SDD §5.2).
        종료 코드는 같다 — 막지 않는다."""
        with TempRepo() as r:
            C.baseline_path(r.root, "documents").write_text("{ 깨짐", encoding="utf-8")
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                rc = C.report_delta(r.root, "documents", self.f("W9", 1))
        self.assertEqual(rc, 0)
        self.assertTrue(MA.has_parts(buf.getvalue(), "check_docs.baseline_broken"), buf.getvalue())

    def test_update_request_in_all_roots_and_json_is_told(self):
        """🔴 루트 전부 · `--json` 은 기준선을 재지 않는다 — 갱신 요청을 말없이 버리지 않는다
        (2026-11-12 사람의 답 «3 (다)» · SDD §5.2). 종료 코드는 그대로 · 출력은 표준 오류."""
        for mode in (["--all-roots"], ["--json"]):
            with TempRepo() as r:
                err = io.StringIO()
                with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(err):
                    old = sys.argv
                    sys.argv = ["check_docs.py", "--root", str(r.root), "--update-baseline", *mode]
                    try:
                        C.main()
                    finally:
                        sys.argv = old
                self.assertIn(MA.rendered("check_docs.baseline_not_here", mode=mode[0]), err.getvalue(), mode)
                self.assertFalse(C.baseline_path(r.root, "documents").exists(), mode)

    def test_roundtrip(self):
        with TempRepo() as r:
            self.write(r.root, self.f("W9", 2) + self.f("W2", 7))
            self.assertEqual(C.load_baseline(r.root, "documents"), {"W9": 2, "W2": 7})

    # ── 장치 설정의 «빠짐» 은 세지 않는다 (2026-10-27 · public_release 새 clone 재현) ──
    #   🔴 `.surface_check.json` 은 장치마다 두는 git 밖 설정이다 — 새 clone 이면 어느 장치든 빠져 있다.
    #      세면 새 clone 의 `check_all` 이 «늘었다» 로 실패한다. 알림([SR-76])은 그대로 낸다.
    def test_device_config_absence_is_not_counted(self):
        counts = C.count_warnings([C.Finding("D35", ".surface_check.json", 0, "m")])
        self.assertEqual(counts, {})

    def test_committed_config_absence_still_counts(self):
        """대조군 — 커밋되는 설정이 사라진 것은 «늘었다» 로 잡혀야 한다."""
        counts = C.count_warnings([C.Finding("D35", ".gitattributes", 0, "m")])
        self.assertEqual(counts, {"D35": 1})

    def test_device_config_absence_is_still_reported(self):
        """[SR-76] — 갖추지 않은 저장소에서 «알린다» 는 그대로다."""
        with TempRepo() as r:
            (r.root / "documents" / "SyRS").mkdir(parents=True, exist_ok=True)
            paths = [f.path for f in C.check_config_presence(r.root) if f.code == "D35"]
            self.assertIn(".surface_check.json", paths)

    # ── 게이트는 «표면 검토 대상» 의 폴더다 — `MRS` 도 든다 (체계 v8.264 · 2026-10-28) ──
    def test_mrs_alone_asks_for_surface_config(self):
        with TempRepo() as r:
            (r.root / "documents" / "MRS").mkdir(parents=True, exist_ok=True)
            paths = [f.path for f in C.check_config_presence(r.root) if f.code == "D35"]
            self.assertIn(".surface_check.json", paths)

    def test_test_folder_alone_does_not_ask(self):
        """대조군 — 시험 문서는 표면 검토 대상이 아니다."""
        with TempRepo() as r:
            (r.root / "documents" / "Integration_Test").mkdir(parents=True, exist_ok=True)
            paths = [f.path for f in C.check_config_presence(r.root) if f.code == "D35"]
            self.assertNotIn(".surface_check.json", paths)

    # ── 경고 기준선의 «빠짐» — 알리되 세지 않는다 ([SR-264] · Q-589 · 2026-12-11) ──
    #   🔴 skill 길로 심은 project 에 기준선이 서지 않아 «늘었나» 판정이 조용히 멎었다(2026-12-11 재현).
    def test_missing_warning_baseline_is_reported(self):
        with TempRepo() as r:
            (r.root / "documents").mkdir(parents=True, exist_ok=True)
            names = {f.path: f.name for f in C.check_config_presence(r.root) if f.code == "D35"}
            self.assertEqual(names.get(C.WARNING_BASELINE), "D35.missing_baseline")

    def test_present_warning_baseline_is_silent(self):
        with TempRepo() as r:
            (r.root / "documents").mkdir(parents=True, exist_ok=True)
            C.baseline_path(r.root, "documents").write_text("{}", encoding="utf-8")
            paths = [f.path for f in C.check_config_presence(r.root) if f.code == "D35"]
            self.assertNotIn(C.WARNING_BASELINE, paths)

    def test_warning_baseline_absence_is_not_counted(self):
        """세면 기준선을 쓰는 순간 한 건이 굳고, 쓴 뒤에는 «줄었다» 가 뜬다."""
        counts = C.count_warnings([C.Finding("D35", C.WARNING_BASELINE, 0, "m")])
        self.assertEqual(counts, {})

    def test_writing_the_baseline_does_not_change_counts(self):
        """기준선을 쓰기 «전» 과 «뒤» 의 계수가 같다 — 쓴 직후 «줄었다» 가 뜨지 않는다."""
        with TempRepo() as r:
            (r.root / "documents").mkdir(parents=True, exist_ok=True)
            before = C.count_warnings(C.check_config_presence(r.root))
            C.baseline_path(r.root, "documents").write_text("{}", encoding="utf-8")
            after = C.count_warnings(C.check_config_presence(r.root))
            self.assertEqual(before, after)

    def test_warning_baseline_is_not_asked_on_other_axes(self):
        """축마다 재면 같은 지적이 세 번 뜬다."""
        with TempRepo() as r:
            self.assertEqual(C.check_config_presence(r.root, docs="skills"), [])


class TestCliSpecExempt(unittest.TestCase):
    """CLI 규격 frontmatter 를 쓰는 파일은 면제다 (2026-08-08 · Phase 58).

    🔴 규격이 «둘» 인 것이지 위반이 아니다 — `name`·`description` 은
       AI CLI 로더가 읽는다. 실측에서 오탐 63건(전체의 45%)이었고,
       그 탓에 `--docs skills` 손잡이가 있어도 **쓸 수 없는 상태**였다.

    🔴 판정이 «이름» 에서 «모양» 으로 바뀌었다 (2026-09-02 · Q-81) —
       같은 규격을 쓰는 `profiles/` 의 출력 스타일 파일이 이름으로는 못 들어왔다.
    """

    # 🔴 `version:` 은 2026-08-29 에 회수됐다(`ADR-0024`) — 그래도 «고정물에는 남긴다».
    #    면제가 «파일 이름» 으로 걸리는지를 재는 시험이라, 회수된 키가 섞여도 통과해야 한다.
    #    실물이 아니라 «면제의 폭» 을 재는 자리다.
    CLI_FM = ("---\nname: doc-work\ndescription: 문서 절차\nversion: 0.3.0\n---\n\n"
              "# doc-work\n")

    def _run(self, rel: str, text: str) -> list[str]:
        with TempRepo() as r:
            f = r.root / rel
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(text, encoding="utf-8")
            return codes(C.run_one(r.root, f))

    def test_skill_md_is_exempt(self):
        found = self._run("skills/doc-work/SKILL.md", self.CLI_FM)
        self.assertNotIn("F1", found)
        self.assertNotIn("F3", found)

    def test_sibling_md_is_not_exempt(self):
        """🔴 면제는 «모양» 이지 «폴더» 가 아니다.

        폴더로 면제하면 `references/` 아래 문서까지 통째로 빠져 **침묵**이 된다.
        같은 폴더라도 CLI 규격을 «안 쓰면» 그대로 검사한다.
        """
        self.assertIn("F1", self._run("skills/doc-work/notes.md", "# 메모\n"))
        self.assertIn("F1", self._run("skills/doc-work/ref.md",
                                      "---\ntype: reference\n---\n\n# 참고\n"))

    def test_shape_exempts_beyond_skill_md(self):
        """🔴 Q-81 의 본체 — 이름이 `SKILL.md` 가 아니어도 모양이면 면제다."""
        found = self._run("profiles/claude/output-styles/readable.md", self.CLI_FM)
        self.assertNotIn("F1", found)
        self.assertNotIn("F3", found)

    def test_documents_is_never_exempt(self):
        """🔴 `documents/` 안에서는 모양이 맞아도 면제하지 «않는다».

        면제에 폴더 구분이 없으면 문서가 `type` 을 빼는 것만으로 조용해진다 —
        검사가 지키려던 바로 그 자리다.
        """
        found = self._run("documents/Analysis/x.md", self.CLI_FM)
        self.assertIn("F1", found)
        self.assertIn("F3", found)

    def test_body_checks_still_run(self):
        """면제는 frontmatter 검사에만 걸린다 — 표·링크는 그대로 본다."""
        body = self.CLI_FM + "\n| a | b |\n| c | d |\n"
        self.assertIn("E1", self._run("skills/x/SKILL.md", body))


class FoldedWorkTask(Base):
    """`feature_task` 가 폴더로 나뉘어도 골격 예외가 따라가나 — 체계 §4.13.3 (v8.38).

    🔴 예외가 **이름**으로 걸려 있으면 분할 순간 골격이 오탐으로 뜬다.
       그러면 71개를 만드는 동안 `W3` 이 계속 울려 **아무도 안 보게 된다.**
    """

    BASE = "documents/Implementation/rule_monitoring/hooks"

    def test_phase_skeleton_is_exempt(self):
        """`feature_task/phase_NN_….md` 의 골격은 `W3` 을 내지 않는다."""
        got = self.find("# Phase 1\n", f"{self.BASE}/feature_task/phase_01_skeleton.md",
                        type_="log", status="skeleton")
        self.assertNotIn("W3", got, "폴더로 내려간 골격이 오탐으로 잡혔다")

    def test_entry_skeleton_still_exempt(self):
        """🔴 시험 자신을 확인한다 — 나뉘기 «전» 형태도 여전히 면제여야 한다."""
        got = self.find("# 진척\n", f"{self.BASE}/feature_task.md",
                        type_="log", status="skeleton")
        self.assertNotIn("W3", got, "진입점 골격이 예외에서 빠졌다")

    def test_other_skeleton_still_caught(self):
        """면제가 넓어지지 않았는가 — 사슬 «안» 의 골격은 그대로 잡는다.

        폴더 이름이 `feature_task` 인 것만 빠진다. 옆 폴더까지 빠지면 침묵이 된다.
        """
        got = self.find("# 계획\n", f"{self.BASE}/feature_plan.md",
                        type_="plan", status="skeleton")
        self.assertIn("W3", got, "골격 예외가 너무 넓어졌다")


class ExtraWalkthrough(unittest.TestCase):
    """D8 — `Implementation/` 에 완료 보고를 두지 않는다 ([체계 §4.8.3]<!--r478213905566-->).

    🔴 **`D2` 와 방향이 반대다.** `D2` 는 «빠진 것» 을 세고 이것은 «있으면 안 되는 것» 을 본다.
       그 틈으로 `triangle_game` 의 9건이 조용히 살아남았다(2026-08-15 실측) —
       `L4`(파일명 ↔ `type`)도 **`Works/` 안만** 보아 둘 다 침묵했다.

    🔴 «금지된 이름» 으로 잡는다. 「규격에 없는 것 전부」로 넓히면
       `README.md` 처럼 **어디에나 허용되는 것**이 걸린다(실측 `triangle_game` 7건).
       체계가 실제로 *"두지 않는다"* 고 쓴 이름은 `walkthrough` 하나다.
    """

    FEAT = "documents/Implementation/Core/some_feature"
    ISSUE = "documents/Works/some_issue"

    def _codes(self, r):
        return codes(C.check_work_set(r.root, r.root / "documents"))

    def _feature(self, r):
        for n in (g[0] for g in C.WORK_SET[:2]):
            r.doc(f"{self.FEAT}/{n}", "# x\n")

    def test_walkthrough_in_feature_is_caught(self):
        """정탐 — Feature 는 종료되지 않으므로 완료 보고가 그 자리에 없다."""
        with TempRepo() as r:
            self._feature(r)
            r.doc(f"{self.FEAT}/walkthrough.md", "# 보고\n", type_="report")
            self.assertIn("D8", self._codes(r))

    def test_variant_name_is_caught(self):
        """변종도 잡는다 — 실측에서 `walkthrough_scene_badge.md` 로 남아 있었다."""
        with TempRepo() as r:
            self._feature(r)
            r.doc(f"{self.FEAT}/walkthrough_scene_badge.md", "# 보고\n", type_="report")
            self.assertIn("D8", self._codes(r))

    def test_works_walkthrough_is_silent(self):
        """🔴 `Works/` 는 대상이 «아니다» — 거기서는 3종에 들어 있다."""
        with TempRepo() as r:
            for n in (g[0] for g in C.WORK_SET):
                r.doc(f"{self.ISSUE}/{n}", "# x\n")
            self.assertNotIn("D8", self._codes(r), "Works/ 의 완료 보고를 결함으로 잡았다")

    def test_clean_feature_is_silent(self):
        """🔴 침묵이 기본이다 — 짝이 없으면 조건을 넓혀도 초록이 된다."""
        with TempRepo() as r:
            self._feature(r)
            self.assertNotIn("D8", self._codes(r))

    def test_d2_still_works(self):
        """회귀 — 「빠진 것」 쪽이 그대로 도는가."""
        with TempRepo() as r:
            r.doc(f"{self.FEAT}/feature_plan.md", "# x\n")
            self.assertIn("D2", self._codes(r), "feature_task 누락을 D2 가 놓쳤다")


class PhaseDirIsNotAWorkFolder(unittest.TestCase):
    """`feature_task/` 를 작업 폴더로 세지 않는가 — 체계 §4.13.3 (v8.38).

    🔴 **두 방향으로 깨진다.** 실측(2026-08-09 분할 직후) `D2` 가 0 → 14 로 뛰었고,
       동시에 부모 Feature 가 «묶음 폴더» 로 오인되어 **그쪽 3종 검사가 사라졌다.**
       뒤쪽이 더 나쁘다 — 경보가 아니라 **침묵** 이다.
    """

    FEAT = "documents/Implementation/rule_monitoring/hooks"

    def _folders(self, r):
        return {p.name for p in C._work_folders(r.root / "documents")}

    def test_phase_dir_is_skipped(self):
        with TempRepo() as r:
            for n in (g[0] for g in C.WORK_SET):
                r.doc(f"{self.FEAT}/{n}", "# x\n")
            r.doc(f"{self.FEAT}/feature_task/phase_01.md", "# Phase 1\n", type_="log")
            self.assertNotIn("feature_task", self._folders(r),
                             "Phase 조각 폴더가 작업 폴더로 잡혔다")

    def test_parent_feature_still_counted(self):
        """🔴 침묵 쪽 — 부모 Feature 는 여전히 3종 검사를 받아야 한다."""
        with TempRepo() as r:
            for n in (g[0] for g in C.WORK_SET):
                r.doc(f"{self.FEAT}/{n}", "# x\n")
            r.doc(f"{self.FEAT}/feature_task/phase_01.md", "# Phase 1\n", type_="log")
            self.assertIn("hooks", self._folders(r),
                          "Phase 폴더 때문에 부모가 «묶음» 으로 오인됐다")

    def test_real_subfolder_still_makes_parent_a_group(self):
        """면제가 넓어지지 않았는가 — 진짜 하위 작업 폴더는 그대로 묶음으로 만든다."""
        with TempRepo() as r:
            r.doc("documents/Implementation/Skills/doc_procedure/feature_plan.md", "# x\n")
            self.assertNotIn("skills", self._folders(r))



class TestAdrLabel(Base):
    """`ADR` 을 표지로 인정한다 (작업 원칙 `WP-29` · 2026-08-18).

    🔴 없을 때는 **링크 면제로 우회**할 수밖에 없었다 — `](….md)` 가 앞에 오면 통과한다.
       그래서 제목·코드 펜스처럼 링크를 못 쓰는 자리에서는 쓰지 못했다.
    """

    def test_adr_label_is_accepted(self):
        self.assertNotIn("R1", self.find("걷어내는 순서는 ADR-DS-0001 §9.5 가 갖는다.\n"))

    def test_bare_section_still_caught(self):
        """표지를 열어도 «홀로 선» 절 번호는 여전히 걸린다 — 넓히기만 하면 초록이 된다."""
        self.assertIn("R1", self.find("걷어내는 순서는 §9.5 가 갖는다.\n"))


class TestSectionRefsAxis(unittest.TestCase):
    """`R2` 가 «다른 축» 에서도 도는가 (2026-08-18).

    🔴 진입점을 `root/<축>/documentation_system/README.md` 로 찾는데 `skills/` 에는 없어
       *"대상을 못 찾으면 판정하지 않는다"* 는 방침대로 **조용히 꺼져 있었다.**
       실측에서 `SKILL.md` 의 체계 절 참조 126건이 이 검사를 전혀 못 받았다.
    """

    ENTRY = (
        "| 절 | 무엇을 정하나 | 파일 |\n"
        "|---|---|---|\n"
        "| §4 | 공통 형식 | [`04_format.md`](04_format.md) |\n"
    )

    def probe(self, body: str, with_system: bool = True) -> list[str]:
        with TempRepo() as r:
            if with_system:
                ds = "documents/documentation_system/"
                r.doc(ds + "README.md", self.ENTRY)
                r.doc(ds + "04_format.md", "## 4. 공통 형식\n\n### 4.6 서식 검사\n")
            f = r.doc("skills/x/SKILL.md", body)
            return codes(C.check_section_refs(C.load(f, r.root), r.root, "skills"))

    def test_dead_section_is_caught_on_another_axis(self):
        """skills 축에서도 없는 절을 잡는다 — fallback 이 하는 일이다."""
        self.assertIn("R2", self.probe("규격은 체계 §4.1.99 가 갖는다.\n"))

    def test_live_section_is_clean_on_another_axis(self):
        self.assertNotIn("R2", self.probe("규격은 체계 §5.6 이 갖는다.\n"))

    def test_repo_without_the_system_stays_quiet(self):
        """🔴 체계를 «안 쓰는» 저장소는 조용해야 한다 — 여기서 울면 경보 피로다(체계 §5.6.3).

        이 시험이 없으면 fallback 을 무조건 켜는 수정도 통과한다.
        """
        self.assertNotIn("R2", self.probe("규격은 체계 §4.1.99 가 갖는다.\n", with_system=False))


if __name__ == "__main__":
    unittest.main()


class TestFilenameType(Base):
    """`L4` 파일명 ↔ type — `L1` 이 «폴더» 로만 보는 자리를 «이름» 으로 좁힌다.

    계기(2026-08-14): `templates.md` 의 walkthrough 예시가 `type: plan` 이라
    **하루에 6건이 같은 값으로 복제**됐다. `L1` 은 `Works` 가 넷을 다 받아 못 잡았다.
    """

    def test_walkthrough_with_plan_is_caught(self):
        self.assertIn("L4", self.find(
            "본문\n", rel="documents/Works/x/walkthrough.md", type_="plan"))

    def test_walkthrough_with_report_is_clean(self):
        self.assertNotIn("L4", self.find(
            "본문\n", rel="documents/Works/x/walkthrough.md", type_="walkthrough"))

    def test_plan_and_task_keep_their_own_names(self):
        """형제 둘은 규격이 다르다 — 한 값으로 뭉뚱그리면 106건이 오탐이 된다."""
        self.assertNotIn("L4", self.find(
            "본문\n", rel="documents/Works/x/work_plan.md", type_="work_plan"))
        self.assertNotIn("L4", self.find(
            "본문\n", rel="documents/Works/x/work_task.md", type_="work_task"))
        self.assertIn("L4", self.find(
            "본문\n", rel="documents/Works/x/work_task.md", type_="work_plan"))

    def test_unknown_filename_is_not_judged(self):
        """이름이 규격에 없으면 판정하지 않는다 — 좁게 시작한다(체계 §5.6.2)."""
        self.assertNotIn("L4", self.find(
            "본문\n", rel="documents/Works/x/notes.md", type_="report"))

    def test_walkthrough_outside_works_is_exempt(self):
        """🔴 `Implementation/` 아래는 «면제» 다 — 고치면 `L1` 이 걸린다.

        `FOLDER_TYPES["Implementation"]` 이 `{plan, log}` 라 `report` 로 바꾸는 순간
        두 검사가 **서로 반대를 요구**한다. 실측(2026-08-14 `triangle_game`): 9건.
        그 배치가 옳은가는 다른 판단이므로 여기서는 손대지 않는다.
        """
        self.assertNotIn("L4", self.find(
            "본문\n", rel="documents/Implementation/A/f/walkthrough.md", type_="plan"))


class TestClosedHandoffExcluded(Base):
    """`documents/session_handoff/done/` 은 검사하지 않는다 (v8.169 · 체계 §2.4).

    🔴 닫으면서 한 단계 아래로 옮기므로 그 파일의 «상대 링크가 깨진다» —
       박제라 고칠 수도 없다. 넣으면 이 축이 통째로 붉게 남아 죽는다.
    🔴 실측(2026-09-03 이관): 제외를 걷으면 이 저장소에서 `E3` 가
       **1 → 44건**이 되고 다른 코드는 «하나도» 바뀌지 않는다.
    """

    def _run(self, r):
        return [f.code for f in C.run(r.root, "documents")]

    def test_active_is_checked(self):
        with TempRepo() as r:
            r.doc("documents/session_handoff/session_handoff.md",
                  "# 제목\n\n[깨진](../없는곳/a.md)\n", type_="runbook")
            self.assertIn("E3", self._run(r))

    def test_done_is_not_checked(self):
        with TempRepo() as r:
            r.doc("documents/session_handoff/done/2026-08-01_x.md",
                  "# 제목\n\n[깨진](../없는곳/a.md)\n", type_="runbook")
            self.assertNotIn("E3", self._run(r))

    def test_folder_type_accepts_runbook(self):
        """🔴 새 자리가 `L1` 을 통과한다 — 안 그러면 옮긴 문서가 통째로 운다."""
        with TempRepo() as r:
            r.doc("documents/session_handoff/session_handoff.md",
                  "# 제목\n\n본문이다.\n", type_="runbook")
            self.assertNotIn("L1", self._run(r))

    def test_filename_is_locked(self):
        """🔴 심은 결함 — 활성 파일 이름은 고정이다(`검사 L4`)."""
        with TempRepo() as r:
            r.doc("documents/session_handoff/session_handoff.md",
                  "# 제목\n\n본문이다.\n", type_="work_plan")
            self.assertIn("L4", self._run(r))


class TestRenameWithdrawn(Base):
    """개명 «회수» — 옛 이름은 이제 지적된다 (Phase 90 · 3단).

    🔴 **관용을 걷을 때 이름을 그냥 지우면 «검사 없는 자리» 가 된다.**
       `L4` 는 규격에 없는 이름을 판정하지 않고 통과시키므로, 옛 이름이
       조용히 되살아난다. 되살아나는 경로가 실재한다 —
       `subtree pull` 이 하위 저장소의 옛 파일을 «추가» 로 되돌려 놓았다(실측 2건).
       그래서 지우지 않고 `LEGACY_NAMES` 로 «옮겼다».
    """

    # ── V6 마감선 — 옛 이름을 넣으면 잡는다 ──────────────────
    def test_legacy_names_are_caught(self):
        for name in ("implementation_plan.md", "Work_Task.md", "Unit_Task.md"):
            with self.subTest(name=name):
                self.assertIn("L4", self.find(
                    "본문\n", rel=f"documents/Works/a/{name}", type_="plan"))

    def test_legacy_name_is_caught_whatever_the_type(self):
        """type 을 바꿔 빠져나갈 수 없다 — 이름 자체가 폐기됐다."""
        self.assertIn("L4", self.find(
            "본문\n", rel="documents/Works/a/Work_Task.md", type_="log"))

    # ── 새 이름은 그대로 통과한다 ────────────────────────────
    def test_new_names_pass(self):
        for name, t in (("feature_plan.md", "feature_plan"), ("work_plan.md", "work_plan"),
                        ("feature_task.md", "feature_task"), ("work_task.md", "work_task")):
            with self.subTest(name=name):
                self.assertNotIn("L4", self.find(
                    "본문\n", rel=f"documents/Works/a/{name}", type_=t))

    def test_new_plan_name_still_rejects_wrong_type(self):
        """넓혔다고 아무 type 이나 받지 않는다 — 오탐의 반대쪽."""
        self.assertIn("L4", self.find(
            "본문\n", rel="documents/Works/a/work_plan.md", type_="work_task"))

    # ── W11 닫히는 단위 ─────────────────────────────────────
    def test_closed_phase_in_running_section(self):
        """`feature_task/phase_NN.md` 를 W11 이 본다."""
        with TempRepo() as r:
            r.doc("documents/Implementation/A/f/feature_task/phase_07.md",
                  "## Phase 7\n", type_="log", status="closed")
            r.doc("documents/Project_Task.md",
                  "## 1. 진행 중\n\n| 작업 | 링크 |\n|---|---|\n"
                  "| x | [p](Implementation/A/f/feature_task/phase_07.md) |\n",
                  type_="log")
            self.assertIn("W11", [f.code for f in C.run(r.root, "documents")])

    # ── 폴더·상수 ───────────────────────────────────────────
    def test_sdd_folder_takes_sdd_type(self):
        self.assertNotIn("L1", self.find(
            "본문\n", rel="documents/SDD/x.md", type_="sdd"))

    def test_module_task_replaced_unit_task(self):
        self.assertIn("module_task.md", C.TASK_FILES)
        self.assertNotIn("Unit_Task.md", C.TASK_FILES)


class TestCompletedEntry(Base):
    """완료 항목이 «파일 하나» 일 때 (체계 §4.13.2 · v8.63).

    🔴 **`W4` 는 「침묵」 쪽으로 깨진다** — 완료 등재를 못 찾으면 종료된 issue 를
       영영 짚지 않는다. 그래서 「잡는다」쪽 시험을 반드시 함께 둔다.
    """

    ENTRY = ("documents/Project_Task/completed_151_180/"
             "entry_2026-08-16_x.md")

    def test_new_types_are_valid(self):
        self.assertIn("completed", C.VALID_TYPE)
        self.assertIn("completed_entry", C.VALID_TYPE)

    def test_entry_file_takes_completed_entry(self):
        self.assertNotIn("L4", self.find("본문\n", rel=self.ENTRY,
                                         type_="completed_entry"))

    def test_section_file_takes_completed(self):
        self.assertNotIn("L4", self.find(
            "본문\n", rel="documents/Project_Task/completed_151_180.md",
            type_="completed"))

    def test_entry_rejects_wrong_type(self):
        """넓혔다고 아무 type 이나 받지 않는다 — 오탐의 반대쪽."""
        self.assertIn("L4", self.find("본문\n", rel=self.ENTRY, type_="plan"))

    # ── 🔴 침묵 쪽 — W4 가 구간 폴더 안의 등재를 찾아야 한다 ──
    def test_w4_finds_entry_in_section_folder(self):
        with TempRepo() as r:
            r.doc("documents/Works/x/work_plan.md", "본문\n",
                  type_="work_plan", status="draft")
            r.doc("documents/Project_Task.md", "## 3. 완료\n", type_="log")
            r.doc(self.ENTRY,
                  "# 항목\n\n끝냈다 → [경위](../../Works/x/work_plan.md)\n",
                  type_="completed_entry")
            found = [f.code for f in C.run(r.root, "documents")]
            self.assertIn("W4", found,
                          "구간 폴더 안의 완료 등재를 W4 가 못 찾았다")

    def test_task_files_walks_section_folders(self):
        with TempRepo() as r:
            r.doc("documents/Project_Task.md", "## 3. 완료\n", type_="log")
            r.doc(self.ENTRY, "# 항목\n", type_="completed_entry")
            got = {p.name for p in C.project_task_files(r.root / "documents")}
            self.assertIn("entry_2026-08-16_x.md", got)


class TestSectionRollover(Base):
    """`W12` 구간이 찼다 — 파일 이름이 상한을 말한다 (체계 §4.13.2).

    🔴 **문서 단위에 둔다.** 판정에 «대조» 가 필요 없으므로 `run_one` 에서 돌고,
       그래야 `hook H2` 가 **항목을 적는 그 자리에서** 잡는다.
       실측: 규격은 있고 장치가 없어 **16건이 밀렸다**(121~150 파일에 166차까지).
    """

    REL = "documents/Project_Task/completed_121_150.md"

    def test_overflow_is_caught(self):
        body = "- **2026-08-15 (151차)** 넘친 항목 → [x](../Works/a/work_task.md)\n"
        self.assertIn("W12", self.find(body, rel=self.REL, type_="completed"))

    def test_within_range_is_silent(self):
        body = "- **2026-08-15 (150차)** 마지막 항목 → [x](../Works/a/work_task.md)\n"
        self.assertNotIn("W12", self.find(body, rel=self.REL, type_="completed"))

    EARLY = "documents/Project_Task/completed_000_early.md"
    EARLY_BODY = "- **2026-07-01** 옛 항목 → [x](../Works/a/work_task.md)\n"

    def _early(self, rel: str, *siblings: str) -> list[str]:
        """초기 구간 파일을 형제 파일과 함께 두고 그 파일 하나를 잰다."""
        with TempRepo() as r:
            for s in siblings:
                r.doc(s, "", type_="completed")
            f = r.doc(rel, self.EARLY_BODY, type_="completed")
            return codes(C.run_one(r.root, f))

    def test_early_alone_is_caught(self):
        """🔴 초기 구간은 «나누는 날» 닫힌다 (체계 §4.13.2 · v8.247).

        폭이 없어 «찼다» 가 되지 않으므로, 옆에 번호 구간이 없으면 새 항목이 거기로 간다.
        실측(2026-10-11): `triangle_game` 에서 나눈 뒤의 항목 160건이 그렇게 쌓였다.
        """
        self.assertIn("W12", self._early(self.EARLY))

    def test_early_beside_numbered_is_silent(self):
        """번호 구간이 «비어» 있어도 열려 있으면 된다 — 오늘의 세 저장소가 이 꼴이다."""
        self.assertNotIn("W12", self._early(
            self.EARLY, "documents/Project_Task/completed_001_030.md"))

    def test_module_task_early_is_exempt(self):
        """`module_task/` 의 구간은 경계를 상위에서 물려받는다 — 번호 구간을 스스로 열지 않는다."""
        self.assertNotIn("W12", self._early("documents/module_task/completed_000_early.md"))

    def test_other_files_are_ignored(self):
        """이름이 구간이 아니면 보지 않는다 — 오탐의 반대쪽."""
        body = "- **2026-08-15 (151차)** 항목 → [x](Works/a/work_task.md)\n"
        self.assertNotIn("W12", self.find(body, rel="documents/Project_Task.md",
                                          type_="project_task"))

    def test_runs_in_run_one(self):
        """🔴 마감선 — `hook H2` 가 그 자리에서 잡으려면 문서 단위여야 한다."""
        self.assertIn("W12", C.CHECK_CODES)

    def test_index_cell_is_read(self):
        """🔴 항목이 «파일» 로 빠지면 차수가 색인 표의 첫 칸에만 남는다.

        종전에는 괄호 표기만 읽어, 폴더로 옮기는 순간 이 검사가 눈을 감았다 —
        **자기가 권고한 이행을 마치는 자리에서 죽는** 모양이었다.
        """
        body = ("| 차수 | 날짜 | 항목 |\n|---:|---|---|\n"
                "| 151 | 2026-08-16 | [넘친 항목](completed_121_150/entry_a.md) |\n")
        self.assertIn("W12", self.find(body, rel=self.REL, type_="completed"))

    def test_index_cell_within_range_is_silent(self):
        body = ("| 차수 | 날짜 | 항목 |\n|---:|---|---|\n"
                "| 150 | 2026-08-16 | [마지막](completed_121_150/entry_a.md) |\n")
        self.assertNotIn("W12", self.find(body, rel=self.REL, type_="completed"))

    def test_fence_is_not_counted(self):
        """작성예시가 차수를 담고 있어, 코드블록을 세면 예시가 그대로 걸린다."""
        body = "```markdown\n| 151 | 2026-08-16 | 예시 |\n```\n"
        self.assertNotIn("W12", self.find(body, rel=self.REL, type_="completed"))


class TestStatusSet(Base):
    """`status` 목록 표기 (체계 §5.2.1 축 4 · 2026-08-16).

    🔴 규격이 `[closed, corrected]` 를 허용하는데 코드가 **등호로 비교**해
       열 자리가 전부 어긋나 있었다. 파서가 아니라 **읽는 쪽**을 고쳤다.
    """

    BODY = "| 항목 | 내용 |\n|---|---|\n| x | y |\n\n## 변경이력\n\n- 2026-08-16\n"

    def test_list_passes_f2(self):
        found = self.find(self.BODY, rel="documents/Works/a/work_plan.md",
                          type_="plan", status="[closed, corrected]")
        self.assertNotIn("F2", found)

    def test_scalar_still_works(self):
        self.assertNotIn("F2", self.find(self.BODY, status="closed", type_="plan",
                                         rel="documents/Works/a/work_plan.md"))

    def test_unknown_element_is_caught(self):
        found = self.find(self.BODY, rel="documents/Works/a/work_plan.md",
                          type_="plan", status="[closed, bogus]")
        self.assertIn("F2", found)

    def test_withdrawn_is_retired(self):
        self.assertNotIn("withdrawn", C.VALID_STATUS)

    def test_closed_in_list_freezes(self):
        """🔴 판정선 — 목록이면 박제로 안 읽혀 «기존 줄» 검사가 되살아난다."""
        with TempRepo() as r:
            f = r.doc("documents/Works/a/work_plan.md", self.BODY,
                      type_="work_plan", status="[closed, corrected]")
            self.assertEqual(C.FROZEN, C.load(f, r.root).lifecycle)


class TestTypeStatus(Base):
    """`F5` type × status (체계 §5.2.3).

    🔴 «모르는 것은 판정하지 않는다» — 옛 값은 건너뛴다. `log` 하나가 다섯 종류를
       덮으므로 그 문서가 작업 문서인지 알 수 없다(병행 수용 · 2026-08-16).
    """

    BODY = "| 항목 | 내용 |\n|---|---|\n| x | y |\n\n## 변경이력\n\n- 2026-08-16\n"

    def test_closed_on_analysis_is_caught(self):
        self.assertIn("F5", self.find(self.BODY, rel="documents/Analysis/x.md",
                                      type_="analysis", status="closed"))

    def test_closed_on_work_doc_is_silent(self):
        self.assertNotIn("F5", self.find(self.BODY, rel="documents/Works/a/work_plan.md",
                                         type_="work_plan", status="closed"))

    def test_legacy_type_is_skipped(self):
        """🔴 옛 값에서 울면 병행 수용이 그 자리에서 깨진다."""
        self.assertNotIn("F5", self.find(self.BODY, rel="documents/Works/a/work_task.md",
                                         type_="log", status="closed"))

    def test_same_axis_twice_is_caught(self):
        found = self.find(self.BODY, rel="documents/Analysis/x.md",
                          type_="analysis", status="[draft, reviewed]")
        self.assertIn("F5", found)

    def test_decision_status_elsewhere_is_caught(self):
        self.assertIn("F5", self.find(self.BODY, rel="documents/Analysis/x.md",
                                      type_="analysis", status="accepted"))

    def test_decision_status_on_adr_is_silent(self):
        self.assertNotIn("F5", self.find(self.BODY, rel="documents/Decisions/x.md",
                                         type_="decision", status="accepted"))


class TestZones(Base):
    """`W14` 최상위 구역 (체계 §5.2.4) — **래칫**이라 새 임계값을 만들지 않는다."""

    # 🔴 제목이 있어야 머리글 표다 (Q-228) — 종전 fixture 는 제목을 뺐다
    HEAD = "# 제목\n\n| 항목 | 내용 |\n|---|---|\n| x | y |\n"

    def test_missing_changelog_is_caught(self):
        self.assertIn("W14", self.find(self.HEAD, rel="documents/SDD/x.md",
                                       type_="sdd", status="reviewed"))

    def test_full_document_is_silent(self):
        body = self.HEAD + "\n## 변경이력\n\n- 2026-08-16\n\n## 용어 요약표\n\n| a | b |\n"
        self.assertNotIn("W14", self.find(body, rel="documents/SDD/x.md",
                                          type_="sdd", status="reviewed"))

    def test_pointer_section_is_silent(self):
        """한 곳에 모으는 계열은 «구역 + 색인 포인터» 다 (체계 §5.2.4 · v8.58).

        구역 제목이 있어야 `grep '^## 변경이력'` 이 찾는다(체계 §5.1).
        """
        body = (self.HEAD + "\n## 변경이력\n\n"
                "**이 절의 이력은 [`CHANGELOG.md`](CHANGELOG.md) 가 갖는다**\n")
        found = self.find(body, rel="documents/SDD/02_x.md",
                          type_="rule_file", status="reviewed")
        self.assertNotIn("W14", found)

    def test_header_row_alone_does_not_exempt(self):
        """🔴 머리글 행만으로는 빠지지 «않는다» (2026-08-17 되돌림).

        그렇게 빼면 **검사가 규격보다 느슨해져** 진짜 누락이 숨는다.
        실측 10건은 오탐이 아니라 **미이행**이었다.
        """
        head = ("| 항목 | 내용 |\n|---|---|\n"
                "| **변경이력** | [`CHANGELOG.md`](CHANGELOG.md) — 이 파일은 갖지 않는다 |\n")
        found = self.find(head, rel="documents/SDD/02_x.md",
                          type_="rule_file", status="reviewed")
        self.assertIn("W14", found)

    def test_missing_head_table_is_caught(self):
        body = "- **작성일**: 2026-08-16\n\n## 변경이력\n\n- x\n\n## 용어 요약표\n\n| a | b |\n"
        self.assertIn("W14", self.find(body, rel="documents/SDD/x.md",
                                       type_="sdd", status="reviewed"))

    def test_legacy_type_is_skipped(self):
        self.assertNotIn("W14", self.find(self.HEAD, rel="documents/Works/a/work_task.md",
                                          type_="log", status="draft"))

    def test_stub_is_exempt(self):
        self.assertNotIn("W14", self.find("옮겼다\n", rel="documents/Works/a/x.md",
                                          type_="stub", status="draft"))

    def test_phase_needs_no_changelog(self):
        """그 자체가 이력이라 구역을 요구하지 않는다(체계 §5.2.4)."""
        found = self.find(self.HEAD,
                          rel="documents/Implementation/U/F/feature_task/phase_01.md",
                          type_="phase", status="closed")
        self.assertNotIn("W14", found)


class TestNewTypeValues(Base):
    """새 12개가 «세 자리» 에 다 들어갔나 (ADR-DS-0010 · 병행 수용)."""

    NEW = ("feature_plan", "feature_task", "phase", "work_plan", "work_task",
           "walkthrough", "rule_file", "glossary", "metrics",
           "changelog", "changelog_index", "changelog_entry",
           "template")          # 체계 v8.69 — 「폴더가 된 문서」의 짝 문서

    def test_all_accepted(self):
        for t in self.NEW:
            self.assertIn(t, C.VALID_TYPE, t)

    def test_lifecycle_registered(self):
        """🔴 빠뜨리면 `.get(t, UPDATE)` 가 누적·박제를 «갱신» 으로 뒤집는다."""
        for t in self.NEW:
            with self.subTest(t=t):
                self.assertTrue(t in C.TYPE_LIFECYCLE or t in C.TRANSITIONAL)

    def test_legacy_is_retired(self):
        """🔴 회수했다 (2026-08-16 · 예정 51) — 부착이 «끝난 뒤에» 걷었다.

        순서가 뒤집혔다면 실물 695건이 그 자리에서 `검사 F4` 가 됐다.
        회수 뒤에는 옛 값이 «침묵» 이 아니라 **«지적»** 이어야 한다 —
        안 그러면 `subtree pull` 이 옛 파일을 되살려도 아무도 모른다(개명 때 실측 2건).
        """
        for t in ("index", "log", "plan", "report"):
            with self.subTest(t=t):
                self.assertNotIn(t, C.VALID_TYPE)
                self.assertIn("F4", self.find("본문\n", type_=t))
        self.assertEqual(set(), C.LEGACY_TYPE, "옛 값 회피 집합은 비어 있어야 한다")
        self.assertEqual({}, C.NAME_LIFECYCLE, "`glossary` 값이 이름 예외를 없앴다")

    def test_new_names_pass_l4(self):
        body = "| 항목 | 내용 |\n|---|---|\n| x | y |\n\n## 변경이력\n\n- x\n\n## 용어 요약표\n\n| a | b |\n"
        for name, t in (("work_plan.md", "work_plan"), ("work_task.md", "work_task"),
                        ("walkthrough.md", "walkthrough")):
            with self.subTest(name=name):
                found = self.find(body, rel=f"documents/Works/a/{name}",
                                  type_=t, status="closed")
                self.assertNotIn("L4", found)
                self.assertNotIn("L1", found)


class TestEntryFileChecks(unittest.TestCase):
    """항목 파일 계열 — `D5` 「경위」 행 · `D9` 색인 대조 (체계 §4.13.2 · 2026-08-17)."""

    ENTRY = ("---\ntype: completed_entry\nupdated: 2026-08-17\nstatus: reviewed\n---\n\n"
             "# 2026-08-17 — 무엇\n\n| 항목 | 내용 |\n|---|---|\n"
             "| **구간** | [초기](../completed_000_early.md) |\n{trace}"
             "| **성격** | 그때의 사실이다 |\n")

    INDEX = ("---\ntype: completed\nupdated: 2026-08-17\nstatus: reviewed\n---\n\n"
             "| 항목 | 내용 |\n|---|---|\n| x | y |\n\n")
    ROW = "| 2026-08-17 | [무엇](completed_000_early/entry_2026-08-17_x.md) |\n"

    def codes(self, trace: str, in_index: bool = True, task_dir: str = "Project_Task") -> set:
        with TempRepo() as r:
            docs = r.root / "documents"
            sec = docs / task_dir / "completed_000_early"
            sec.mkdir(parents=True)
            (sec.parent / "completed_000_early.md").write_text(
                self.INDEX + (self.ROW if in_index else ""), encoding="utf-8")
            (sec / "entry_2026-08-17_x.md").write_text(
                self.ENTRY.format(trace=trace), encoding="utf-8")
            return ({f.code for f in C._completed_archive(r.root, docs, C.Thresholds())}
                    | {f.code for f in C.check_entry_index(r.root, docs)})

    def test_missing_trace_row(self):
        self.assertIn("D5", self.codes(""))

    def test_trace_row_passes(self):
        self.assertNotIn("D5", self.codes("| **경위** | [w](../../Works/a/walkthrough.md) |\n"))

    def test_none_is_allowed(self):
        """🔴 «없음 + 이유» 를 허용한다 — 빈 칸은 «안 적었다» 와 구별되지 않는다."""
        self.assertNotIn("D5", self.codes("| **경위** | 없음 — 그때 폴더를 안 만들었다 |\n"))

    def test_single_file_changelog_row_passes(self):
        """항목 파일의 「경위」 행도 한 파일형 변경이력을 받는다 (317차)."""
        self.assertNotIn("D5", self.codes(
            "| **경위** | [c](../../SDD/rule_monitoring/CHANGELOG.md) |\n"))

    def test_product_only_link_fails(self):
        self.assertIn("D5", self.codes("| **경위** | [산출물](../../Reference/x.md) |\n"))

    # `gen_module_task` 가 상위 밖을 가리키는 경위를 낮춘 꼴 그대로다(체계 §4.14.2).
    DEMOTED = "| **경위** | w (`documents/Works/a/walkthrough.md` — 상위 제품) |\n"

    def test_module_task_projection_is_exempt(self):
        """🔴 발췌본은 대상이 아니다 (2026-10-11 · v8.248) — 경위는 상위 원본이 갖는다.

        생성기가 저장소 밖 링크를 «평문» 으로 낮추므로(설계대로), 발췌본에서 이 검사를 돌리면
        상위 작업 문서를 가리키던 경위가 전부 «산출물만 링크됐다» 로 뜬다 — `backend` 18건이 그것이었다.
        """
        self.assertNotIn("D5", self.codes(self.DEMOTED, task_dir="module_task"))

    def test_demoted_trace_still_fails_in_project_task(self):
        """반대쪽 — 손으로 쓰는 원본이 평문 경위만 가지면 여전히 운다."""
        self.assertIn("D5", self.codes(self.DEMOTED))

    def test_d9_missing_index_row(self):
        row = "| **경위** | [w](../../Works/a/walkthrough.md) |\n"
        self.assertIn("D9", self.codes(row, in_index=False))
        self.assertNotIn("D9", self.codes(row, in_index=True))


class TestNumberlessCompleted(Base):
    """`module_task.md` 의 «번호 없는» `## 완료` 를 구역 3 으로 읽는가 (2026-08-17).

    🔴 규격은 *"`module_task.md` 도 대상이다"* 라고 적는데 `sec == 3` 이
       **참이 될 수 없어** `W13`·`W8` 이 그 파일에서 영영 침묵했다.
       조건이 성립할 수 없는 검사는 실패하지 않고 «일하는 것처럼» 보인다(체계 §4.13.1).
    """

    HEAD = "| 항목 | 내용 |\n|---|---|\n| x | y |\n\n"

    def test_reader_maps_headings(self):
        self.assertEqual(3, C.task_section_of("## 완료"))
        self.assertEqual(3, C.task_section_of("## 3. 완료"))
        self.assertEqual(2, C.task_section_of("## 2. 예정"))
        self.assertIsNone(C.task_section_of("## 변경이력"))

    def test_w13_fires_on_module_task(self):
        body = self.HEAD + "## 완료\n\n- **2026-08-17 (1차)** 무엇 → [경위](Works/a/walkthrough.md)\n"
        found = self.find(body, rel="documents/module_task.md", type_="module_task")
        self.assertIn("W13", found)

    def test_index_table_stays_silent(self):
        body = (self.HEAD + "## 완료\n\n| 구간 | 기간 | 항목 | 파일 |\n|---|---|---:|---|\n"
                "| 초기 | ~ | 2 | [c](module_task/completed_000_early.md) |\n")
        found = self.find(body, rel="documents/module_task.md", type_="module_task")
        self.assertNotIn("W13", found)


class TestTemplateType(Base):
    """짝 문서 `template` — 자리는 열고 이름은 잠근다 (체계 v8.69).

    🔴 두 축이라 시험도 둘이다 — `L1` 은 «어디에 있나», `L4` 는 «무슨 이름인가».
       하나만 두면 다른 쪽이 조용히 빈다.
    """

    BODY = "| 항목 | 내용 |\n|---|---|\n| x | y |\n\n## 변경이력\n\n- x\n"

    def test_l1_exempts_template_anywhere(self):
        """「폴더가 된 문서」는 «등록된 폴더 안» 에도 선다 — `SDD/rule_monitoring/` 이 실물이다."""
        found = self.find(self.BODY, rel="documents/SDD/sync/templates.md",
                          type_="template")
        self.assertNotIn("L1", found)

    def test_l4_locks_the_name(self):
        """이 자리가 비어 있어 짝 문서가 `guide` 인 채로 살았다(2026-08-17 감사)."""
        found = self.find(self.BODY, rel="documents/Works/a/templates.md",
                          type_="guide")
        self.assertIn("L4", found)

    def test_lifecycle_is_update(self):
        """규칙이 바뀌면 예시도 바뀐다 — 박제로 유도되면 「기존 줄」 검사가 꺼진다."""
        self.assertEqual(C.UPDATE, C.TYPE_LIFECYCLE["template"])


class TestCompletedSplit(Base):
    """`W13` 완료 구역을 «안 나눴다» (체계 §4.13.2).

    🔴 규격은 *"만들 때부터 · 조건이 없다"* 인데 **「나누었는가」를 묻는 자리가 없었다.**
       `W8` 은 항목의 «링크와 길이» 만 보므로 진입점에 그대로 쌓아도 조용했다(실측).
    """

    SPLIT = ("## 3. 완료\n\n| 구간 | 항목 수 |\n|---|---|\n"
             "| [1~30차](Project_Task/completed_001_030.md) | 30 |\n")
    INLINE = ("## 3. 완료\n\n"
              "- **2026-08-16** 무엇을 했다 → [경위](Works/a/work_task.md)\n")

    def test_inline_items_are_caught(self):
        self.assertIn("W13", self.find(self.INLINE, rel="documents/Project_Task.md",
                                       type_="project_task"))

    def test_index_table_is_silent(self):
        self.assertNotIn("W13", self.find(self.SPLIT, rel="documents/Project_Task.md",
                                          type_="project_task"))

    def test_module_task_is_also_subject(self):
        """부모 구간이 하나여도 진입점은 «색인» 이다 (체계 §4.13.2)."""
        self.assertIn("W13", self.find(self.INLINE, rel="documents/module_task.md",
                                       type_="module_task"))

    def test_other_sections_are_ignored(self):
        """§1·§2 의 날짜 항목은 `W8` 이 본다 — 여기서 겹쳐 내지 않는다."""
        body = "## 1. 진행 중\n\n- **2026-08-16** 무엇 → [x](Works/a/work_task.md)\n"
        self.assertNotIn("W13", self.find(body, rel="documents/Project_Task.md",
                                          type_="project_task"))

    def test_reported_once_per_document(self):
        """항목마다 내면 안 나눈 문서에서 수십 건이 쏟아져 나머지를 덮는다."""
        body = self.INLINE + "- **2026-08-15** 또 → [경위](Works/a/work_task.md)\n"
        found = self.find(body, rel="documents/Project_Task.md", type_="project_task")
        self.assertEqual(1, found.count("W13"))

    def test_runs_in_run_one(self):
        self.assertIn("W13", C.CHECK_CODES)


class TestTaskEntryTypes(Base):
    """진입점 `type` 이 규격에 등록돼 있나 (체계 §5.2.0).

    🔴 **규격에 값을 더한 것과 코드가 그 값을 받는 것은 다른 일이다.**
       `v8.63` 이 `project_task`·`module_task` 를 정했는데 `VALID_TYPE` 에 없어
       실물에 붙이자 `F4` 가 울었다(실측 2건). 시험이 그 자리를 지킨다.
    """

    def test_entry_types_are_valid(self):
        for t in ("project_task", "module_task"):
            with self.subTest(type=t):
                self.assertIn(t, C.VALID_TYPE)

    def test_entry_types_have_lifecycle(self):
        """🔴 `TYPE_LIFECYCLE` 에 없으면 `.get(t, UPDATE)` 로 «갱신형» 이 된다.

        누적 구역(§3 완료)이 갱신형으로 판정되면 `W2` 같은 「기존 줄」 검사가
        옛 항목에까지 걸린다 — 고칠 수 없는 것에 경고가 붙는다.
        """
        for t in ("project_task", "module_task"):
            with self.subTest(type=t):
                self.assertIn(t, C.TYPE_LIFECYCLE)

    def test_project_task_name_takes_its_type(self):
        self.assertNotIn("L4", self.find("본문\n", rel="documents/Project_Task.md",
                                         type_="project_task"))

    def test_project_task_name_rejects_other_type(self):
        """이름이 규격을 정한다 — `log` 로 두면 잡힌다."""
        self.assertIn("L4", self.find("본문\n", rel="documents/Project_Task.md",
                                      type_="analysis"))


class TestChainSeries(Base):
    """`D10` — `implements` 가 «한 칸 위» 를 가리키나 (체계 §5.2.5 · v8.73).

    🔴 두 갈래를 함께 시험한다 — 계열 대조는 «값이 있을 때» 만 돌고,
       형태 대조는 «값이 없을 때» 만 돈다. 하나만 두면 다른 쪽이 조용히 빈다.
    """

    HEAD = "| 항목 | 내용 |\n|---|---|\n| 무엇 | x |\n"
    HIST = "\n## 변경이력\n\n- x\n"

    def chain(self, kind: str, implements: "str | None",
              body: str = "", rel: str = "documents/SDD/000_SDD_ai_agent_skills.md",
              entry: bool = True) -> list:
        fm = f"---{chr(10)}type: {kind}{chr(10)}updated: 2026-08-17{chr(10)}status: reviewed{chr(10)}"
        # 🔴 「형태」와 사슬 판정은 «진입점 선언» 이 연다 (v8.184)
        if entry:
            fm += "entrypoint: file" + chr(10)
        if implements is not None:
            fm += f"implements: {implements}" + chr(10)
        
        with TempRepo() as r:
            f = r.root / rel
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(fm + "---\n\n# 제목\n\n" + (body or self.HEAD) + self.HIST,
                         encoding="utf-8")
            # 🔴 이행 선언은 `Traceability.md` §4 가 갖는다 (2026-08-28 이동)
            move_impl_tables(r.root / "documents")
            return codes(C.run_one(r.root, f))

    def test_feature_plan_pointing_at_a_requirement_is_caught(self):
        """방사형의 자취 — 실측에서 `feature_plan` **6건**이 `SR-` 을 직접 가리켰다."""
        found = self.chain("feature_plan", "[SR-32]",
                           rel="documents/Implementation/a/b/feature_plan.md")
        self.assertIn("D10", found)

    def test_feature_plan_pointing_at_a_design_item_id_is_clean(self):
        """설계 항목 ID 가 정본 표기다 (v8.74 · `ADR-DS-0014`)."""
        found = self.chain("feature_plan", "[DD-RM-04]",
                           rel="documents/Implementation/a/b/feature_plan.md")
        self.assertNotIn("D10", found)

    def test_transitional_section_form_is_no_longer_allowed(self):
        """5단에서 좁혔다 (v8.74) — 실물 10건이 붙은 «뒤» 다.

        🔴 이 시험은 3단에서 «통과» 를 주장하다 5단에서 뒤집혔다.
           순서를 뒤집으면(좁히기를 먼저) `feature_plan` 6건이 그 자리에서 운다.
        """
        found = self.chain("feature_plan", "[SDD/rule_monitoring_design §2]",
                           rel="documents/Implementation/a/b/feature_plan.md")
        self.assertIn("D10", found)

    def test_sdd_pointing_at_a_design_is_caught(self):
        """🔴 «위» 로 한 칸이 아니라 옆을 가리킨 경우 — 설계가 설계를 가리켰다."""
        self.assertIn("D10", self.chain("sdd", "[SDD §2]",
                                        rel="documents/SDD/x_design.md"))

    # 🔴 이행표를 함께 둔다 (2026-08-26 · 체계 v8.144) — `D10` 이 「상위를 선언했는데
    #    이행표가 없다」도 보게 되어, 없이 두면 «계열 대조» 가 아닌 이유로 울어
    #    이 시험이 무엇을 재는지 흐려진다. 그 축은 `test_check_d25.py` 가 따로 잰다.
    # 🔴 `implements` 와 «같은 집합» 이어야 한다 (체계 §4.4.2 · v8.145) —
    #    종전에는 `SR-50` 한 행만 두었는데, 집합 대조가 서면서 그것이 어긋남이 됐다.
    IMPL_TABLE = ("\n## 0. 어느 절이 어느 요구를 이행하나\n\n| 요구 | 절 | 이행물 |\n|---|---|---|\n| SR-50 | **§2** | 무엇 |\n| SR-52 | **§3** | 다른 것 |\n")

    def test_sdd_pointing_at_a_requirement_is_clean(self):
        self.assertNotIn("D10", self.chain("sdd", "[SR-50, SR-52]",
                                           body=self.HEAD + self.IMPL_TABLE,
                                           rel="documents/SDD/x_design.md"))

    def test_chain_form_without_implements_is_caught(self):
        """형태 행이 근거다 — `sub/` 유무로 유도하지 «않는다»(v8.58 기각)."""
        body = self.HEAD + "| **형태** | **사슬형** — `sub/` 4개로 쪼갰다 |\n"
        self.assertIn("D10", self.chain("sdd", None, body=body))

    def test_map_form_without_implements_is_clean(self):
        """지도형은 요구를 «직접 받지 않는다» — 「없으면 지적」이면 오탐이 된다."""
        body = self.HEAD + "| **형태** | **지도형** — 있던 설계들 위에 얹었다 |\n"
        self.assertNotIn("D10", self.chain("sdd_top", None, body=body))

    def test_sdd_top_name_no_longer_locks_the_type(self):
        """🔴 이름 잠금을 «회수했다» (v8.183 · ADR-DS-0028).

        그 잠금이 막던 것(«그 자리에 다른 설계가 오는 것»)은 `검사 D38` 이 받는다 —
        폴더마다 진입점은 하나라는 규칙이 이름보다 넓게 덮는다.
        """
        self.assertNotIn("L4", self.chain("sdd", "[SR-01]"))

    def test_sdd_top_value_is_retired(self):
        """🔴 `sdd_top` 을 회수했다 (v8.184) — 하던 일 셋을 `entrypoint` 가 받는다."""
        self.assertNotIn("sdd_top", C.VALID_TYPE)
        self.assertEqual(C.UPDATE, C.TYPE_LIFECYCLE["sdd"])


class TestVersionEntries(unittest.TestCase):
    """`D14` 본문이 쓴 판 번호에 변경로그가 없다 (2026-08-17).

    🔴 실측에서 `v8.77`·`v8.79` 가 규격 본문에만 있었다 — **「한 구절 추가」에서 빠졌다.**
    """

    FM = "---\ntype: {k}\nupdated: 2026-08-17\nstatus: reviewed\n---\n\n"
    BODY = "| 항목 | 내용 |\n|---|---|\n| x | y |\n\n## 변경이력\n\n- x\n"

    def build(self, r, body: str, logs=()):
        d = r.root / "documents/spec"
        (d / "Changelog").mkdir(parents=True, exist_ok=True)
        (d / "01_rule.md").write_text(self.FM.format(k="rule_file") + body + self.BODY,
                                      encoding="utf-8")
        for name in logs:
            (d / "Changelog" / name).write_text(
                self.FM.format(k="changelog_entry") + "# x\n\n" + self.BODY, encoding="utf-8")
        return codes(C.check_version_entries(r.root, r.root / "documents"))

    def test_missing_entry_is_caught(self):
        with TempRepo() as r:
            self.assertIn("D14", self.build(r, "규격을 고쳤다(이 문서 v9.1).\n"))

    def test_present_entry_is_silent(self):
        with TempRepo() as r:
            found = self.build(r, "규격을 고쳤다(이 문서 v9.1).\n",
                               logs=("change_log_2026-08-17_v9.1_x.md",))
            self.assertNotIn("D14", found)

    def test_example_inside_a_fence_is_ignored(self):
        """🔴 짝 문서의 «예시» 가 걸렸다 — 코드 펜스 안은 판이 아니다(실측 1건)."""
        body = "````markdown\n> **확정일**: 2026-07-27(**이 문서 v3.2**)\n````\n\n"
        with TempRepo() as r:
            self.assertNotIn("D14", self.build(r, body))

    def test_no_changelog_folder_is_silent(self):
        """한 파일(`CHANGELOG.md`)에 모으는 계열은 대상이 아니다."""
        with TempRepo() as r:
            d = r.root / "documents/plain"
            d.mkdir(parents=True, exist_ok=True)
            (d / "01_rule.md").write_text(self.FM.format(k="rule_file")
                                          + "규격(이 문서 v9.9).\n" + self.BODY, encoding="utf-8")
            self.assertNotIn("D14", codes(
                C.check_version_entries(r.root, r.root / "documents")))


class TestChainConsistency(unittest.TestCase):
    """`D13` 시험의 «선언» 과 사슬 «계산값» (`SR-42` · `SDD` §10 · v8.78).

    🔴 저장소 단위다 — 요구·설계·구현·시험 넷을 세워야 판정된다.
    """

    FM = "---\ntype: {k}\nupdated: 2026-08-17\nstatus: reviewed\n{extra}---\n\n"
    BODY = "| 항목 | 내용 |\n|---|---|\n| x | y |\n\n## 변경이력\n\n- x\n"

    def build(self, r, *, design_reqs="[SR-01]", plan_items="[DD-XX-01]",
              verifies="[SR-01]", it_reqs="SR-01", boundary=""):
        def w(rel, kind, extra="", body=None):
            f = r.root / rel
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(self.FM.format(k=kind, extra=extra) + (body or self.BODY),
                         encoding="utf-8")
        w("documents/SyRS/000_SyRS_ai_agent_skills.md", "syrs",
              "entrypoint: file" + chr(10),
          body="# 요구\n\n## 3. `boundary` — 하지 않는 것\n\n| ID | 요구 |\n|---|---|\n"
               f"| {boundary or 'SR-99'} | x |\n" + self.BODY)
        w("documents/SDD/x_design.md", "sdd", f"implements: {design_reqs}\n",
          body="# 설계\n\n## 2. 무엇 (DD-XX-01)\n\n" + self.BODY)
        w("documents/Implementation/a/b/feature_plan.md", "feature_plan",
          f"implements: {plan_items}\n")
        w("documents/Integration_Test/Integration_Test.md", "test",
          f"implements: [Implementation/a/b]\nverifies: {verifies}\n",
          body="# 시험\n\n| ID | 검증 대상 | 요구 | 방법 | 기준 |\n|---|---|---|---|---|\n"
               f"| **IT-01** | x | {it_reqs} | y | z |\n" + self.BODY)
        return codes(C.check_chain_consistency(r.root, r.root / "documents"))

    def test_matching_declaration_is_silent(self):
        with TempRepo() as r:
            self.assertNotIn("D13", self.build(r))

    def test_declaration_without_a_chain_is_caught(self):
        """시험이 주장하는데 되짚어 닿지 않는다 — 둘 중 하나가 틀렸다."""
        with TempRepo() as r:
            self.assertIn("D13", self.build(r, verifies="[SR-01, SR-07]"))

    def test_boundary_requirement_is_silent(self):
        """🔴 `boundary` 는 설계·시험이 없는 것이 «정상» 이다(실측 13건)."""
        with TempRepo() as r:
            found = self.build(r, verifies="[SR-01, SR-20]", boundary="SR-20")
            self.assertNotIn("D13", found)

    def test_coverage_direction_is_not_reported(self):
        """반대 방향(사슬에만 있는 요구)은 커버리지이고 `SR-52` 의 몫이다."""
        with TempRepo() as r:
            found = self.build(r, design_reqs="[SR-01, SR-02]", verifies="[SR-01]",
                               it_reqs="SR-01")
            self.assertNotIn("D13", found)

    def test_item_column_counts_as_a_declaration(self):
        """선언은 둘이다 — frontmatter `verifies` 와 항목 표 「요구」 칸."""
        with TempRepo() as r:
            found = self.build(r, verifies="[SR-01]", it_reqs="SR-01·SR-07")
            self.assertIn("D13", found)

    def test_mapping_table_sets_the_granularity(self):
        """계산값의 입도는 «이행표» 가 정한다 (체계 §4.3.2 · v8.79).

        🔴 표가 없으면 한 설계의 모든 항목이 그 문서의 요구 «전체» 를 물려받아
           `DD-XX-01` 과 `DD-XX-02` 가 같은 집합이 된다 — 놓치는 방향이다.
        """
        with TempRepo() as r:
            f = r.root / "documents/SDD/x_design.md"
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(self.FM.format(k="sdd", extra="implements: [SR-01, SR-02]\n")
                         + "# 설계\n\n## 0. 이행표\n\n| 요구 | 절 | 이행물 |\n|---|---|---|\n"
                           "| `SR-01` 하나 | **§2** | x |\n"
                           "| `SR-02` 둘 | **§3.4** | y |\n\n"
                           "## 2. 첫째 (DD-XX-01)\n\n## 3. 둘째 (DD-XX-02)\n\n" + self.BODY,
                         encoding="utf-8")
            g = r.root / "documents/Implementation/a/b/feature_plan.md"
            g.parent.mkdir(parents=True, exist_ok=True)
            g.write_text(self.FM.format(k="feature_plan", extra="implements: [DD-XX-01]\n")
                         + self.BODY, encoding="utf-8")
            move_impl_tables(r.root / "documents")   # 선언은 §4 가 갖는다
            up = C._chain_up(r.root, r.root / "documents")
            self.assertEqual({"SR-01"}, up.get("Implementation/a/b"))

    def test_subsection_folds_into_the_id_bearing_section(self):
        """접두 접기 — `§3.4` 는 ID 가 붙은 `§3` 으로 올려 본다."""
        with TempRepo() as r:
            f = r.root / "documents/SDD/x_design.md"
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(self.FM.format(k="sdd", extra="implements: [SR-02]\n")
                         + "# 설계\n\n## 0. 이행표\n\n| 요구 | 절 | 이행물 |\n|---|---|---|\n"
                           "| `SR-02` 둘 | **§3.4** | y |\n\n"
                           "## 3. 셋째 (DD-XX-02)\n\n" + self.BODY, encoding="utf-8")
            g = r.root / "documents/Implementation/a/b/feature_plan.md"
            g.parent.mkdir(parents=True, exist_ok=True)
            g.write_text(self.FM.format(k="feature_plan", extra="implements: [DD-XX-02]\n")
                         + self.BODY, encoding="utf-8")
            move_impl_tables(r.root / "documents")   # 선언은 §4 가 갖는다
            up = C._chain_up(r.root, r.root / "documents")
            self.assertEqual({"SR-02"}, up.get("Implementation/a/b"))

    def test_unmet_row_gives_no_requirement(self):
        """「미충족」 행은 절이 없다 — 계산값에 들어가지 않는다."""
        with TempRepo() as r:
            f = r.root / "documents/SDD/x_design.md"
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(self.FM.format(k="sdd", extra="implements: [SR-01, SR-09]\n")
                         + "# 설계\n\n## 0. 이행표\n\n| 요구 | 절 | 이행물 |\n|---|---|---|\n"
                           "| `SR-01` 하나 | **§2** | x |\n"
                           "| `SR-09` 아홉 | **절이 없다** — 미충족 | — |\n\n"
                           "## 2. 첫째 (DD-XX-01)\n\n" + self.BODY, encoding="utf-8")
            g = r.root / "documents/Implementation/a/b/feature_plan.md"
            g.parent.mkdir(parents=True, exist_ok=True)
            g.write_text(self.FM.format(k="feature_plan", extra="implements: [DD-XX-01]\n")
                         + self.BODY, encoding="utf-8")
            move_impl_tables(r.root / "documents")   # 선언은 §4 가 갖는다
            up = C._chain_up(r.root, r.root / "documents")
            self.assertEqual({"SR-01"}, up.get("Implementation/a/b"))

    def test_no_table_falls_back_to_document_scope(self):
        """🔴 fallback 을 «조용» 으로 두지 않는다 — 넓지만 살아 있다."""
        with TempRepo() as r:
            f = r.root / "documents/SDD/x_design.md"
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(self.FM.format(k="sdd", extra="implements: [SR-01, SR-02]\n")
                         + "# 설계\n\n## 2. 첫째 (DD-XX-01)\n\n" + self.BODY, encoding="utf-8")
            g = r.root / "documents/Implementation/a/b/feature_plan.md"
            g.parent.mkdir(parents=True, exist_ok=True)
            g.write_text(self.FM.format(k="feature_plan", extra="implements: [DD-XX-01]\n")
                         + self.BODY, encoding="utf-8")
            move_impl_tables(r.root / "documents")   # 선언은 §4 가 갖는다
            up = C._chain_up(r.root, r.root / "documents")
            self.assertEqual({"SR-01", "SR-02"}, up.get("Implementation/a/b"))

    def test_multiline_list_is_read_whole(self):
        """🔴 여러 줄 목록의 뒷줄을 잃으면 이 검사가 조용해진다(실측 7건 중 2건만 읽혔다)."""
        with TempRepo() as r:
            f = r.root / "documents/x.md"
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text("---\ntype: test\nupdated: 2026-08-17\nstatus: reviewed\n"
                         "verifies: [SR-01, SR-02,\n           SR-03]\n---\n\n" + self.BODY,
                         encoding="utf-8")
            self.assertEqual(["SR-01", "SR-02", "SR-03"],
                             C.fm_list(C.load(f, r.root), "verifies"))


class TestHeaderRows(Base):
    """`D12` 계열별 «필수 행» (체계 §5.1.1 · v8.77).

    🔴 라벨은 «낱말 포함» 으로 본다 — 실측(2026-08-17)에서 같은 `rule_file` 계열이
       「이 절의 변경 이력」 **12** · 「변경이력」 **10** 으로 갈려 있었다.
       완전 일치로 켰다면 한쪽 12건이 전건 오탐이 된다.
    """

    HIST = "\n## 변경이력\n\n- x\n\n## 용어 요약표\n\n| a | b |\n|---|---|\n| x | y |\n"

    def head(self, *rows: str) -> str:
        body = "# 제목\n\n| 항목 | 내용 |\n|---|---|\n"
        for r in rows:
            body += f"| **{r}** | x |\n"
        return body + self.HIST

    def test_missing_row_is_caught(self):
        found = self.find(self.head("진입점"), rel="documents/x/entry.md",
                          type_="changelog_entry", status="reviewed")
        self.assertIn("D12", found)

    def test_all_rows_present_is_silent(self):
        found = self.find(self.head("대상", "색인", "성격"), rel="documents/x/entry.md",
                          type_="changelog_entry", status="reviewed")
        self.assertNotIn("D12", found)

    def test_label_with_a_modifier_counts(self):
        """「이 절의 변경 이력」도 「변경」 행이다 — 수식어는 정보를 더한다."""
        head = self.head("진입점", "이 파일", "용어", "이 절의 변경 이력")
        self.assertNotIn("D12", self.find(head, rel="documents/x/02_y.md",
                                          type_="rule_file", status="reviewed"))

    def test_id_prefix_is_conditional(self):
        """🔴 항목 ID 가 «없는» 설계에는 「ID 접두」를 요구하지 않는다.

        조건 없이 걸면 빈 선언을 유도한다 — `ADR-DS-0014` 가 금한다.
        """
        found = self.find(self.head("진입점", "상위"), rel="documents/SDD/x_design.md",
                          type_="sdd", status="reviewed")
        self.assertNotIn("D12", found)

    def test_entry_row_is_required_for_sdd(self):
        """🔴 설계 계열은 「진입점」이 필수다 (체계 §5.1.1 · 2026-08-26).

        종전에는 `HEADER_ROWS["sdd"]` 가 빈 튜플이라 이 자리가 조용했다 —
        실측: 설계 6건 중 그 행을 가진 것이 1건뿐이었다.
        """
        found = self.find(self.head("상위"), rel="documents/SDD/x_design.md",
                          type_="sdd", status="reviewed")
        self.assertIn("D12", found)

    def test_id_prefix_required_once_an_item_exists(self):
        body = ("| 항목 | 내용 |\n|---|---|\n| **진입점** | x |\n| **상위** | x |\n"
                "\n## 2. 무엇 (DD-XX-01)\n" + self.HIST)
        found = self.find(body, rel="documents/SDD/x_design.md",
                          type_="sdd", status="reviewed")
        self.assertIn("D12", found)

    def test_form_row_is_required_for_the_series_entry(self):
        """🔴 「형태」는 «계열의 진입점» 이 밝힌다 (v8.184) — 종전에는 `type: sdd_top` 이었다."""
        found = self.find(self.head("상위"), rel="documents/SDD/000_SDD_ai_agent_skills.md",
                          type_="sdd", status="reviewed", entrypoint="file")
        self.assertIn("D12", found)

    # ── Implementation 계열 (체계 v8.158 · 2026-08-30) ──────────────────
    #    이 검사를 만들게 한 계기가 그 계열이었는데 신설이 그것을 빼고 닫혔다.
    IMPL_PLAN = "documents/Implementation/U/F/feature_plan.md"
    IMPL_TASK = "documents/Implementation/U/F/feature_task.md"

    def test_feature_plan_requires_progress_row(self):
        """계획서에서 진척서로 «내려가는 길» 이 없으면 운다."""
        found = self.find(self.head("상위"), rel=self.IMPL_PLAN,
                          type_="feature_plan", status="draft")
        self.assertIn("D12", found)

    def test_feature_plan_with_progress_row_is_silent(self):
        found = self.find(self.head("상위", "진척"), rel=self.IMPL_PLAN,
                          type_="feature_plan", status="draft")
        self.assertNotIn("D12", found)

    def test_feature_plan_does_not_require_entry_row(self):
        """🔴 그 자리를 「상위」가 대신하는 계열이다 — 「진입점」을 요구하지 않는다.

        요구하면 실측 16건이 «전건» 위반이 된다(2026-08-30: 「진입점」 0/16).
        """
        found = self.find(self.head("진척"), rel=self.IMPL_PLAN,
                          type_="feature_plan", status="draft")
        self.assertNotIn("D12", found)

    def test_feature_task_requires_entry_row(self):
        """진척 진입점에서 계획서로 «올라가는 길» 이 없으면 운다.

        실물은 「계획」 8 · 「진입점」 5 로 갈려 있었다 — 「진입점」으로 통일했다.
        """
        found = self.find(self.head("성격"), rel=self.IMPL_TASK,
                          type_="feature_task", status="draft")
        self.assertIn("D12", found)

    def test_feature_task_with_entry_row_is_silent(self):
        found = self.find(self.head("진입점", "성격"), rel=self.IMPL_TASK,
                          type_="feature_task", status="draft")
        self.assertNotIn("D12", found)

    def test_phase_is_deliberately_not_measured(self):
        """🔴 `phase` 는 «일부러» 등재하지 않았다 — 근거는 «AND» 다 (체계 v8.160).

        그 계열은 「상위」와 「변경 대상」이 «둘 다 옳다». `HEADER_ROWS` 는 AND 로 요구하므로
        한쪽만 쓴 문서가 오탐이 된다 — 실측(2026-08-30): 상위 52 · 변경 대상 224.
        셋 중 하나를 받는 `검사 L2` 가 그 자리이며, 2026-08-30 에 그쪽을 `phase` 까지 넓혔다.

        🔴 `v8.158` 은 여기 「`검사 L2` 가 이미 잰다」로 적었고 «거짓» 이었다 —
           그때 L2 는 그 계열을 한 건도 보지 않았다. 갈래는 `test_chain_header_checks.py` 가 잰다.
        """
        found = self.find(self.head("계기"),
                          rel="documents/Implementation/U/F/feature_task/phase_01.md",
                          type_="phase", status="closed")
        self.assertNotIn("D12", found)

    def test_unlisted_family_is_silent(self):
        """표에 없는 계열은 조용하다 — 「어느 문서든」으로 넓히지 않았다."""
        found = self.find(self.head("무엇"), rel="documents/Works/a/work_plan.md",
                          type_="work_plan", status="draft")
        self.assertNotIn("D12", found)


class TestDesignItemIds(unittest.TestCase):
    """`D11` — 설계 항목 ID 가 «있는가» · «유일한가» (체계 §5.2.5 · v8.74).

    🔴 저장소 «단위» 라 `run_one` 이 아니라 폴더를 짓고 부른다 — 상대 설계 문서를 읽어야
       판정된다. `D10` 과 갈라 둔 근거가 이것이다.
    """

    FM = "---\ntype: {k}\nupdated: 2026-08-17\nstatus: reviewed\n{extra}---\n\n"
    HIST = "\n## 변경이력\n\n- x\n"

    def run_ids(self, design: str, plan_implements: str,
                design_type: str = "sdd", design_rel: str = "documents/SDD/x_design.md"):
        with TempRepo() as r:
            d = r.root / design_rel
            d.parent.mkdir(parents=True, exist_ok=True)
            d.write_text(self.FM.format(k=design_type, extra="") + "# 설계\n\n" + design + self.HIST,
                         encoding="utf-8")
            f = r.root / "documents/Implementation/a/b/feature_plan.md"
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(self.FM.format(k="feature_plan", extra=f"implements: {plan_implements}\n")
                         + "# 계획\n\n| 항목 | 내용 |\n|---|---|\n| 상위 | x |\n" + self.HIST,
                         encoding="utf-8")
            return codes(C.check_design_ids(r.root, r.root / "documents"))

    def test_missing_id_is_caught(self):
        """가리켰는데 그 설계에 없다 — 베낀 값이 이렇게 드러난다."""
        self.assertIn("D11", self.run_ids("## 2. 무엇 (DD-XX-01)\n", "[DD-XX-99]"))

    def test_present_id_is_clean(self):
        self.assertNotIn("D11", self.run_ids("## 2. 무엇 (DD-XX-01)\n", "[DD-XX-01]"))

    def test_duplicate_id_is_caught(self):
        """한 설계 안에서 유일하다 — 둘이면 어느 쪽을 가리킨 것인지 알 수 없다."""
        design = "## 2. 무엇 (DD-XX-01)\n\n## 3. 다른 것 (DD-XX-01)\n"
        self.assertIn("D11", self.run_ids(design, "[DD-XX-01]"))

    def test_id_in_body_is_not_an_assignment(self):
        """🔴 «절 제목» 에서만 거둔다 — 본문에 적은 것은 부여가 아니다."""
        design = "## 2. 무엇\n\n`DD-XX-01` 을 여기서 설명만 한다.\n"
        self.assertIn("D11", self.run_ids(design, "[DD-XX-01]"))

    def test_section_file_in_the_design_folder_counts(self):
        """«폴더가 된 설계» 의 절 파일도 `type: sdd` 다 — 값 하나로 판정된다.

        🔴 종전에는 그 조각이 `rule_file` 이라 종류가 지워졌고, 그것을 되찾으려고
           «경로» 를 함께 봤다. `v8.181` 에 그 경로 의존을 걷었다(ADR-DS-0028 §5).
        실측(2026-08-17): `DD-RM-01`~`07` 이 전부 그 자리다.
        """
        found = self.run_ids("## 2. 무엇 (DD-RM-01)" + chr(10), "[DD-RM-01]",
                             design_type="sdd",
                             design_rel="documents/SDD/SDD_rm/02_overview.md")
        self.assertNotIn("D11", found)

    def test_no_ids_at_all_is_silent(self):
        """아직 도입하지 않은 저장소에서 조용하다 — 소급하지 않는다(체계 §1.1)."""
        self.assertNotIn("D11", self.run_ids("## 2. 무엇\n", "[SR-01]"))


class DeployTagsTest(unittest.TestCase):
    """D15 배포된 자리의 닻 — 국소 판정 (SDD §13 · DD-RM-11).

    🔴 «후검증» 이라 배포 자리를 «주지 않으면» 아무 말도 하지 않아야 한다.
       조용함이 결함처럼 보이면 다음 사람이 배포 전에도 재게 고친다.
    """

    ANCHOR = "1. **WP-20 쉬운 언어**[WP-20]<!--t971675815917-->: 어쩌고\n"
    REF = "2. **WP-26 원어 표기**[WP-26]<!--r217174809785--> 를 따른다\n"

    def _run(self, body, give_root=True):
        with TempRepo() as r:
            # 🔴 이름에 이 실행의 임시 저장소 이름을 붙인다 — 고정 이름이면 동시에 도는 두 시험(공개본 자체 관문의
            #    기준 사본 · 정리 사본)이 임시 폴더 바로 아래 같은 폴더를 다툰다(2026-10-27 · 공개본 내보내기 Phase 7).
            ws = r.root.parent / f"ws_probe_{r.root.name}"
            ws.mkdir(exist_ok=True)
            (ws / "CLAUDE.md").write_text("# 규약\n\n" + body, encoding="utf-8")
            try:
                out = C.check_deploy_tags(r.root, ws if give_root else None)
            finally:
                for f in ws.glob("*.md"):
                    f.unlink()
                ws.rmdir()
            return out

    def test_anchor_in_the_copy_is_caught(self):
        """사본이 원문 행세를 한다 — 그것을 고친 수정은 다음 배포에 사라진다."""
        out = self._run(self.ANCHOR)
        self.assertEqual([f.code for f in out], ["D15"])
        self.assertIn("971675815917", out[0].message)

    def test_reference_in_the_copy_is_clean(self):
        """참조는 사본에서도 «가리킴» 이라 유효하다."""
        self.assertEqual(self._run(self.REF), [])

    def _run_skill(self, body):
        """배포된 `skills/` «아래» 에 둔다 — 종전에는 범위 밖이었다(SDD §16.3.2)."""
        with TempRepo() as r:
            ws = r.root.parent / f"ws_probe_skill_{r.root.name}"   # 위 _run 과 같은 까닭으로 실행마다 다른 이름
            d = ws / "skills" / "doc-work"
            d.mkdir(parents=True, exist_ok=True)
            (d / "SKILL.md").write_text("# skill\n\n" + body, encoding="utf-8")
            try:
                return C.check_deploy_tags(r.root, ws)
            finally:
                (d / "SKILL.md").unlink()
                d.rmdir()
                (ws / "skills").rmdir()
                ws.rmdir()

    def test_anchor_in_a_deployed_skill_is_caught(self):
        """🔴 배포 루트만 보면 skill 사본이 통째로 «범위 밖» 이다."""
        out = self._run_skill(self.ANCHOR)
        self.assertEqual([f.code for f in out], ["D15"])
        self.assertIn("971675815917", out[0].message)

    def test_reference_in_a_deployed_skill_is_clean(self):
        """넓힌 범위가 «참조» 까지 물면 배포마다 운다."""
        self.assertEqual(self._run_skill(self.REF), [])

    def test_without_the_deploy_root_it_is_silent(self):
        """안 주면 조용하다 — 배포하지 않은 자리에서 우는 것이 오히려 결함이다."""
        self.assertEqual(self._run(self.ANCHOR, give_root=False), [])

    def test_missing_directory_is_silent(self):
        """준 자리가 없다 — 배포는 선택이다."""
        with TempRepo() as r:
            self.assertEqual(C.check_deploy_tags(r.root, r.root.parent / "없는자리"), [])

    def test_fenced_anchor_is_an_example(self):
        """펜스 안은 예시다 — 규약이 자기 표기를 적을 수 있다."""
        self.assertEqual(self._run("```markdown\n" + self.ANCHOR + "```\n"), [])


class AliasCollisionIsInfoTest(unittest.TestCase):
    """D15 별명 겹침은 «알림» 이다 — 위반이 아니다 (체계 §5.3.1 · v8.109).

    🔴 `subtree` 합류로 추적 ID 가 겹치는 것은 «정상 상황» 이다. 가르라고 둔 것이
       숨은 번호이므로 겹침 자체는 결함이 아니다(ADR-DS-0020).
       그래도 «알리기는» 한다 — 사람이 볼 자리를 모르면 판정할 기회가 없다(SR-56).
    """

    TWO = ("| [SR-53]<!--t500305489772--> | 이쪽 저장소의 것 |\n"
           "| [SR-53]<!--t614829375061--> | 합류해 온 것 |\n")

    def _run(self, body):
        with TempRepo() as r:
            r.doc("documents/SyRS/000_SyRS_ai_agent_skills.md", body, type_="syrs", entrypoint="file")
            return C.check_tags(r.root, r.root / "documents")

    def test_collision_is_reported(self):
        """겹치면 알린다 — 조용하면 사람이 판정할 자리를 모른다."""
        out = [f for f in self._run(self.TWO) if "SR-53" in f.message]
        self.assertEqual(len(out), 1)
        self.assertEqual(out[0].code, "D15")

    def test_collision_is_not_an_error(self):
        """🔴 «알림» 이라 멈추지 않는다 — 등급이 오류로 올라가면 합류가 막힌다."""
        out = [f for f in self._run(self.TWO) if "SR-53" in f.message]
        self.assertFalse(out[0].is_error)

    def test_message_does_not_call_it_a_violation(self):
        """문구가 «유일하다» 로 돌아가면 다음 사람이 규칙으로 읽는다."""
        out = [f for f in self._run(self.TWO) if "SR-53" in f.message]
        self.assertEqual(out[0].name, "D15.alias_multiple_numbers")
        self.assertTrue(MA.has_parts(out[0].note, "D15.overlap_not_violation"), out[0].note)
        self.assertFalse(MA.has_parts(out[0].note, "D11.unique_in_document"), out[0].note)

    def test_distinct_aliases_stay_silent(self):
        """겹치지 않으면 아무 말도 하지 않는다 — 오탐이 나면 이 알림이 죽는다."""
        body = ("| [SR-53]<!--t500305489772--> | 하나 |\n"
                "| [SR-61]<!--t614829375061--> | 둘 |\n")
        self.assertEqual([f for f in self._run(body) if f.name == "D15.alias_multiple_numbers"], [])


class GeneratedIndexKeyTest(unittest.TestCase):
    """D15 생성 색인도 «열쇠» 규칙을 받는다 (체계 §5.3.1 · v8.128).

    🔴 종전에는 `type` 으로 통째 면제했다 — 근거는 *"원본이 박제라 못 고친다"* 였는데
       「대상」 열에만 맞았다. 제목 열은 생성기가 «만드는» 값이라 고칠 자리가
       생성기 안에 있다. 그 사이 168행이 열쇠 없이 쌓였고 아무도 몰랐다.
    🔴 판정 조건은 «목적지에 닻이 있는가» 다 — 생성기도 같은 사실을 보므로
       둘이 저절로 맞는다. 닻 없는 목적지는 규격상 「바닥」이라 조용하다.
    """

    TAGGED = ("---\ntype: changelog_entry\nstatus: reviewed\n"
              "updated: 2026-08-24\ntag: t123456789012\n---\n\n# 로그\n")

    def _run(self, row: str, target_has_anchor: bool = True):
        with TempRepo() as r:
            d = r.root / "documents" / "x"
            (d / "Changelog").mkdir(parents=True)
            body = self.TAGGED if target_has_anchor else self.TAGGED.replace(
                "tag: t123456789012\n", "")
            (d / "Changelog" / "log.md").write_text(body, encoding="utf-8")
            r.doc("documents/x/CHANGELOG.md", row, type_="changelog_index")
            return [f for f in C.check_tags(r.root, r.root / "documents")
                    if f.code == "D15"]

    def test_missing_key_is_caught(self):
        """열쇠 없는 링크 — 종전에는 면제라 조용했다."""
        out = self._run("| [제목](Changelog/log.md) |\n")
        self.assertEqual(len(out), 1)
        self.assertEqual(out[0].name, "D15.md_link_without_key")

    def test_key_present_is_silent(self):
        """생성기가 붙인 형태 — 경로는 링크 «안», 열쇠는 «밖»."""
        self.assertEqual(
            self._run("| [제목](Changelog/log.md)<!--r123456789012--> |\n"), [])

    def test_target_without_anchor_is_silent(self):
        """🔴 닻이 «없는» 목적지는 대상이 아니다 — 그것이 규격상 「바닥」이다."""
        self.assertEqual(
            self._run("| [제목](Changelog/log.md) |\n",
                      target_has_anchor=False), [])


class SupplementAxisTest(unittest.TestCase):
    """D15 보충 축 — 수집 시점과 «자기 중복» (예정 95 · Phase 132).

    🔴 보충 축은 «닻만» 거두는 자리라 판정을 받지 않는다. 그래서 언제 거두느냐가
       판정 범위를 정한다 — 판정 뒤에 거두면 그 판정은 축을 넘지 못한다.
    """

    ANCHOR = "## 절 하나 [별명]<!--t500305489772-->\n"

    def _run(self):
        with TempRepo() as r:
            r.doc("documents/SyRS/000_SyRS_ai_agent_skills.md", self.ANCHOR, type_="syrs", entrypoint="file")
            (r.root / "profiles").mkdir()
            (r.root / "profiles" / "rule.md").write_text(
                "# 규약\n\n" + self.ANCHOR, encoding="utf-8")
            return C.check_tags(r.root, r.root / "documents")

    def test_duplicate_anchor_crosses_the_axis(self):
        """🔴 축을 걸친 닻 중복 — 종전에는 수집이 판정보다 늦어 통째로 빠졌다."""
        out = [f for f in self._run() if f.name == "D15.duplicate_anchor"]
        self.assertEqual(len(out), 1)
        self.assertIn("500305489772", out[0].message)

    def test_a_place_is_not_scanned_twice(self):
        """🔴 «판정 범위» 와 «닻 보충» 이 겹치면 자기 중복 오탐이 난다(실측 33건).

        주 축은 `profiles/` 를 판정에 넣고(SR-64) 닻 보충에도 넣는다.
        같은 파일을 두 번 세면 그 자리의 닻마다 «2곳에 있다» 가 뜬다.
        """
        with TempRepo() as r:
            r.doc("documents/x.md", "본문뿐이다\n")
            (r.root / "profiles").mkdir()
            (r.root / "profiles" / "rule.md").write_text(
                "# 규약\n\n" + self.ANCHOR, encoding="utf-8")
            out = C.check_tags(r.root, r.root / "documents")
        self.assertEqual([f for f in out if f.name == "D15.duplicate_anchor"], [])

    def test_a_place_without_its_own_axis_is_judged(self):
        """🔴 `profiles/` 는 «자기 축» 이 없어 판정을 못 받고 있었다 (SR-64).

        결함을 넷 심어 보니 넷 다 통과했다(2026-08-21). 주 축이 그 자리를 맡는다.
        """
        with TempRepo() as r:
            r.doc("documents/x.md", "본문뿐이다\n")
            (r.root / "profiles").mkdir()
            (r.root / "profiles" / "rule.md").write_text(
                "# 규약\n\n[짧은번호]<!--t12345-->\n", encoding="utf-8")
            out = C.check_tags(r.root, r.root / "documents")
        self.assertEqual([f.code for f in out], ["D15"])
        self.assertIn("profiles/rule.md", out[0].path)

    def test_a_secondary_axis_does_not_judge_that_place(self):
        """🔴 «모든» 축에 붙이면 같은 위반이 축마다 뜬다 — 기준선이 축마다 따로다."""
        with TempRepo() as r:
            r.doc("documents/x.md", "본문뿐이다\n")
            (r.root / "profiles").mkdir()
            (r.root / "profiles" / "rule.md").write_text(
                "# 규약\n\n[짧은번호]<!--t12345-->\n", encoding="utf-8")
            (r.root / "skills").mkdir()
            (r.root / "skills" / "s.md").write_text("# s\n", encoding="utf-8")
            side = C.check_tags(r.root, r.root / "skills")
        self.assertEqual(side, [])

    def test_anchor_relations_are_judged_on_the_main_axis_only(self):
        """🔴 닻 사이의 관계는 «주» 축만 낸다 — 축마다 내면 같은 위반이 두 번 뜬다.

        `skills` 축에서 내면 그 자리 중 어느 것도 그 축에 없는데도 보고된다.
        """
        with TempRepo() as r:
            r.doc("documents/SyRS/000_SyRS_ai_agent_skills.md", self.ANCHOR, type_="syrs", entrypoint="file")
            (r.root / "profiles").mkdir()
            (r.root / "profiles" / "rule.md").write_text(
                "# 규약\n\n" + self.ANCHOR, encoding="utf-8")
            (r.root / "skills").mkdir()
            (r.root / "skills" / "s.md").write_text("# s\n", encoding="utf-8")
            main = C.check_tags(r.root, r.root / "documents")
            side = C.check_tags(r.root, r.root / "skills")
        self.assertEqual(len([f for f in main if f.name == "D15.duplicate_anchor"]), 1)
        self.assertEqual([f for f in side if f.name == "D15.duplicate_anchor"], [])

    def test_an_opened_axis_is_dropped_from_the_main_axis(self):
        """🔴 Q-200 의 본체 — 그 폴더가 «자기 축» 을 얻으면 주 축은 안 맡는다.

        축마다 기준선이 따로라, 굳히면 같은 위반이 두 곳에 남는다.
        """
        with TempRepo() as r:
            r.doc("documents/x.md", "본문뿐이다\n")
            (r.root / "profiles").mkdir()
            (r.root / "profiles" / "rule.md").write_text(
                "# 규약\n\n[짧은번호]<!--t12345-->\n", encoding="utf-8")
            main = C.check_tags(r.root, r.root / "documents",
                                axis_dirs=("profiles",))
            own = C.check_tags(r.root, r.root / "profiles",
                               axis_dirs=("profiles",))
        self.assertEqual(main, [], "축이 열린 자리를 주 축이 또 판정했다")
        self.assertEqual([f.code for f in own], ["D15"], "자기 축이 그 자리를 놓쳤다")

    def test_a_place_without_an_opened_axis_is_still_judged(self):
        """🔴 SR-64 회귀 — 목록에 없는 보충 자리는 «여전히» 주 축이 맡는다.

        여기가 새면 사각지대가 생긴다. 중복을 없애려다 «침묵» 을 만드는 것이
        이 변경의 유일한 위험이다.
        """
        with TempRepo() as r:
            r.doc("documents/x.md", "본문뿐이다\n")
            (r.root / "profiles").mkdir()
            (r.root / "profiles" / "rule.md").write_text(
                "# 규약\n\n[짧은번호]<!--t12345-->\n", encoding="utf-8")
            out = C.check_tags(r.root, r.root / "documents",
                               axis_dirs=("directives",))
        self.assertEqual([f.code for f in out], ["D15"])
        self.assertIn("profiles/rule.md", out[0].path)

    def test_anchors_are_still_collected_from_a_dropped_place(self):
        """🔴 «판정» 만 뺀다 — 닻 «수집» 은 그대로다.

        빼는 것을 잘못 잡으면 그 자리의 닻을 가리키는 참조가 전량
        「닻이 없다」로 뜬다(2026-08-18 실측 127건과 같은 형태).
        """
        with TempRepo() as r:
            r.doc("documents/x.md", "[가리킴]<!--r500305489772--> 를 본다\n")
            (r.root / "profiles").mkdir()
            (r.root / "profiles" / "rule.md").write_text(
                "# 규약\n\n" + self.ANCHOR, encoding="utf-8")
            out = C.check_tags(r.root, r.root / "documents",
                               axis_dirs=("profiles",))
        self.assertEqual([f for f in out if f.name == "D37.unresolved_ref"], [])

    def test_supplement_anchor_still_resolves_references(self):
        """보충 축을 앞으로 옮겨도 «미해소 참조» 판정은 그대로 선다."""
        with TempRepo() as r:
            r.doc("documents/x.md", "[가리킴]<!--r500305489772--> 를 본다\n")
            (r.root / "profiles").mkdir()
            (r.root / "profiles" / "rule.md").write_text(
                "# 규약\n\n" + self.ANCHOR, encoding="utf-8")
            out = C.check_tags(r.root, r.root / "documents")
        self.assertEqual([f for f in out if f.name == "D37.unresolved_ref"], [])

class AnchorlessAxisTest(unittest.TestCase):
    """D15 닻을 «거둘 자리» 가 없는 축 (SR-65 · DD-RM-13 · Phase 134).

    🔴 `session_handoff/` 처럼 저장소 «밖» 을 검사하면 닻이 사는 폴더가 함께 오지 않는다.
       그때 해소를 판정하면 그 축의 참조가 «전량» 고아로 뜬다 — 첫 목격자는
       검사가 고장 난 줄 알고 그 축을 끈다.
    """

    # 🔴 «어디에도 없는» 번호여야 한다 — 실재하는 번호는 1층(규격 사전)이 푼다(v8.174).
    REF = "[가리킴]<!--r999000999000--> 를 본다\n"

    def _outside(self, body):
        """닻이 사는 폴더가 «하나도 없는» 루트 — 작업공간 축이 그 모양이다."""
        with TempRepo() as r:
            outside = r.root / "handoff"
            outside.mkdir()
            (outside / "note.md").write_text("# 재개\n\n" + body, encoding="utf-8")
            (r.root / "documents").rmdir()          # 닻이 사는 자리를 없앤다
            return C.check_tags(r.root, outside)

    def test_orphans_are_not_declared_when_nothing_can_be_collected(self):
        """🔴 «없다» 가 아니라 «여기서는 안 보인다» 다 — 단정하지 않는다."""
        out = self._outside(self.REF)
        self.assertEqual([f for f in out if f.name == "D37.unresolved_ref"], [])

    def test_the_skip_is_said_out_loud(self):
        """침묵은 통과가 아니다 — 재지 «않았다» 는 것을 한 줄로 알린다."""
        out = self._outside(self.REF)
        self.assertEqual(len(out), 1)
        self.assertEqual(out[0].name, "D15.no_anchor_root")

    def test_it_stays_quiet_when_there_is_nothing_to_judge(self):
        """참조가 없으면 그 한 줄도 내지 않는다 — 늘 우는 축이 되면 무시된다."""
        self.assertEqual(self._outside("본문뿐이다\n"), [])

    def test_a_repo_without_anchors_still_catches_a_typo(self):
        """🔴 «닻이 0 인가» 로 재면 안 된다 — 아직 닻을 안 심은 저장소가 조용해진다.

        판정 기준은 «거둘 자리가 있었나» 다. `documents/` 가 있으면 잰다.
        """
        with TempRepo() as r:
            r.doc("documents/x.md", self.REF)
            (r.root / "documents" / "Tag_external.md").write_bytes(b"")   # 캐시가 있을 때의 판정을 잰다(Q-373)
            out = C.check_tags(r.root, r.root / "documents")
        self.assertEqual([f.code for f in out], ["D37"])
        self.assertEqual(out[0].name, "D37.unresolved_ref")


class TestTypeSetsAreWithinSpec(unittest.TestCase):
    """🔴 «조건이 성립하는가» — type 으로 대상을 좁히는 상수가 규격 안에 있나.

    2026-08-21 실사고(예정 97): `W4` 가 판정 대상을 **회수된 type 값**으로 좁히고 있었다.
    그 값이 실물에 0건이라 **한 건도 판정하지 않는데 아무도 몰랐다** —
    실패하지 않는 검사는 「일하고 있는 것처럼」 보인다(체계 §4.13.1).

    🔴 **시험도 그 죽음을 가렸다** — fixture 가 같은 화석 값을 써서 초록이었다.
       그래서 이 시험은 fixture 를 쓰지 «않는다». 상수와 규격 목록만 맞댄다.

    **넓히는 법**: type 으로 대상을 좁히는 상수를 새로 만들면 아래 `GROUPS` 에 더한다.
    """

    def _groups(self) -> dict:
        flat = lambda d: {v for s in d.values() for v in s}   # noqa: E731
        return {
            "CLOSURE_TYPES": set(C.CLOSURE_TYPES),
            "TRANSITIONAL": set(C.TRANSITIONAL),
            "CHAIN_TYPES": set(C.CHAIN_TYPES),
            "NEEDS_CHANGELOG": set(C.NEEDS_CHANGELOG),
            "NEEDS_GLOSSARY": set(C.NEEDS_GLOSSARY),
            "CLOSED_TYPES": set(C.CLOSED_TYPES),
            "DECISION_TYPES": set(C.DECISION_TYPES),
            "ROOT_TYPES": set(C.ROOT_TYPES),
            "GENERATED_INDEX_TYPES": set(C.GENERATED_INDEX_TYPES),
            "DESIGN_TYPES": set(C.DESIGN_TYPES),
            "TYPE_LIFECYCLE": set(C.TYPE_LIFECYCLE),
            "HEADER_ROWS": set(C.HEADER_ROWS),
            "FOLDER_TYPES": flat(C.FOLDER_TYPES),
            "FILENAME_TYPES": flat(C.FILENAME_TYPES),
            "PREFIX_TYPES": flat(C.PREFIX_TYPES),
        }

    def test_every_type_set_is_within_valid_type(self):
        """규격 목록 밖의 값으로 대상을 좁히면 그 검사는 «영영 조용하다»."""
        for name, values in self._groups().items():
            with self.subTest(constant=name):
                self.assertEqual(
                    sorted(values - C.VALID_TYPE), [],
                    f"{name} 이 체계 §5.2 목록 밖의 type 을 가리킨다 — "
                    "그 값이 회수됐다면 이 상수도 함께 고친다")

    def test_w4_target_type_exists_in_the_repo_spec(self):
        """🔴 «부분집합» 만으로는 모자란다 — 비어 있어도 부분집합은 성립한다."""
        self.assertTrue(C.CLOSURE_TYPES, "CLOSURE_TYPES 가 비면 W4 는 아무것도 판정하지 않는다")

    def test_w4_actually_fires_for_its_target_type(self):
        """상수와 실행을 함께 묶는다 — 값만 맞고 코드가 안 보면 여전히 죽은 검사다."""
        for kind in C.CLOSURE_TYPES:
            with self.subTest(type=kind), TempRepo() as r:
                r.doc("documents/Works/x/work_plan.md", "본문\n",
                      type_=kind, status="draft")
                r.doc("documents/Project_Task.md",
                      "## 3. 완료\n\n- **2026-08-07** 끝 → "
                      "[계획](Works/x/work_plan.md)\n")
                found = codes(C.check_closed_issues(r.root, r.root / "documents"))
                self.assertIn("W4", found, f"type: {kind} 에서 W4 가 침묵한다")

class TestLineEndings(unittest.TestCase):
    """`E5` — 문서에 CR 바이트가 있나 (체계 §5.6 v8.151 · Q-148 · 2026-08-28).

    🔴 `load()` 를 안 쓴다 — `read_text()` 가 CRLF 를 조용히 접어 «안 보이게» 한다.
       그래서 이 시험은 바이트로 파일을 만든다.
    """

    BODY = "---\ntype: reference\nupdated: 2026-08-28\nstatus: draft\n---\n\n# 문서\n\n본문\n"

    def _codes(self, raw: bytes) -> list[str]:
        with TempRepo() as r:
            p = r.root / "documents" / "x.md"
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(raw)
            return codes(C.check_line_endings(p, "documents/x.md"))

    def test_lf_is_silent(self):
        """V1 — 순수 LF 는 침묵한다."""
        self.assertEqual(self._codes(self.BODY.encode("utf-8")), [])

    def test_crlf_is_caught(self):
        """V2 — 전량 CRLF."""
        raw = self.BODY.replace("\n", "\r\n").encode("utf-8")
        self.assertEqual(self._codes(raw), ["E5"])

    def test_mixed_is_caught(self):
        """V3 — 🔴 «혼합» 도 잡는다. 실물이 125줄 중 2줄만 CRLF 였다."""
        raw = self.BODY.encode("utf-8").replace(b"# ", b"\r# ", 1)
        self.assertEqual(self._codes(raw), ["E5"])

    def test_counts_and_points_at_the_first_line(self):
        """개수와 «첫 자리» 를 낸다 — 전량 훑지 않고 그 줄부터 본다."""
        raw = self.BODY.replace("\n", "\r\n").encode("utf-8")
        with TempRepo() as r:
            p = r.root / "documents" / "x.md"
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(raw)
            f = C.check_line_endings(p, "documents/x.md")[0]
        self.assertEqual(f.line, 1)
        self.assertIn(str(raw.count(bytes([13]))), f.message)



class ModulesField(unittest.TestCase):
    """`modules:` 가 규격 필드인가 — 체계 §5.2 (v8.167).

    🔴 등재 전에는 **딜레마**였다 — 쓰면 `F3` 이 울고,
       안 쓰면 `gen_module_task.py` 가 그 항목을 옮기지 못한다.
       실측(2026-09-02): `triangle_game` 에서 11건이 그 상태로 쌓여 있었다.
    """

    REL = "documents/Project_Task/completed_000_early/entry_x.md"
    FM = ("---\n"
          "type: completed_entry\n"
          "updated: 2026-09-02\n"
          "status: reviewed\n"
          "{field}: [backend]\n"
          "---\n\n# 항목\n")

    def _codes(self, field: str) -> list[str]:
        with TempRepo() as r:
            f = r.root / self.REL
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(self.FM.format(field=field), encoding="utf-8")
            return codes(C.run_one(r.root, f))

    def test_modules_is_accepted(self):
        self.assertNotIn("F3", self._codes("modules"))

    def test_unknown_field_still_caught(self):
        """면제가 넓어지지 않았나 — 규격 밖 키는 그대로 잡힌다."""
        self.assertIn("F3", self._codes("moduls"))

    def test_retired_session_is_caught(self):
        """`session:` 은 회수됐다 — 체계 §2.4 (v8.169). 남기면 규격 밖 필드다."""
        self.assertIn("F3", self._codes("session"))
