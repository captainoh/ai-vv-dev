# -*- coding: utf-8 -*-
"""hook `H2` 신설 환기 회귀 시험 — `SR-40` · SDD §3.7.

🔴 이 층의 위험은 «안 뜨는 것» 이 아니라 «너무 뜨는 것» 이다.
   결함이 없어도 뜨는 유일한 발화라, 조건이 헐거우면 매 편집마다 울려
   곧 무시된다(체계 §5.6.3). 그래서 침묵 조건에 시험을 더 많이 걸었다.

`is_tracked` 는 실제 git 을 부른다 — 없으면 그 시험만 건너뛴다.
"""

from __future__ import annotations

import contextlib
import io
import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

from helpers import TempRepo, edit_turn, tool_result_turn, user_turn, write_transcript

import doc_check_notice as H

HAS_GIT = shutil.which("git") is not None


def git(repo: Path, *args: str) -> None:
    subprocess.run(["git", *args], cwd=str(repo), capture_output=True, check=True)


class TestIsTracked(unittest.TestCase):
    """🔴 «판정할 수 없음» 은 False 가 아니라 None 이다 — 섞으면 git 밖에서 늘 발화한다."""

    def test_not_a_repository_is_none(self):
        with TempRepo() as r:
            f = r.doc("documents/Guide/a.md", "본문\n")
            self.assertIsNone(H.is_tracked(r.root, f))

    @unittest.skipUnless(HAS_GIT, "git 이 없다")
    def test_untracked_file_is_false(self):
        with TempRepo() as r:
            git(r.root, "init", "-q")
            f = r.doc("documents/Guide/a.md", "본문\n")
            self.assertIs(H.is_tracked(r.root, f), False)

    @unittest.skipUnless(HAS_GIT, "git 이 없다")
    def test_tracked_file_is_true(self):
        with TempRepo() as r:
            git(r.root, "init", "-q")
            f = r.doc("documents/Guide/a.md", "본문\n")
            git(r.root, "add", "documents/Guide/a.md")
            self.assertIs(H.is_tracked(r.root, f), True)


class TestAlreadyTouched(unittest.TestCase):
    """세션 안에서 되풀이 말하지 않는다.

    🔴 이것이 없으면 «커밋 전» 문서를 고칠 때마다 환기가 다시 뜬다 —
       git 은 «추적되지 않는다» 만 알 뿐 «방금 만들었다» 를 모른다.
    """

    def test_first_edit_is_not_touched(self):
        with TempRepo() as r:
            f = r.doc("documents/Guide/a.md", "본문\n")
            tp = write_transcript(r.root, user_turn(), edit_turn(str(f)))
            self.assertFalse(H.already_touched({"transcript_path": str(tp)}, f))

    def test_second_edit_is_touched(self):
        with TempRepo() as r:
            f = r.doc("documents/Guide/a.md", "본문\n")
            tp = write_transcript(r.root, user_turn(),
                                  edit_turn(str(f)), edit_turn(str(f)))
            self.assertTrue(H.already_touched({"transcript_path": str(tp)}, f))

    def test_other_file_does_not_count(self):
        """다른 파일을 여러 번 고친 것이 이 파일의 «두 번째» 가 되면 안 된다."""
        with TempRepo() as r:
            f = r.doc("documents/Guide/a.md", "본문\n")
            g = r.doc("documents/Guide/b.md", "본문\n")
            tp = write_transcript(r.root, user_turn(),
                                  edit_turn(str(g)), edit_turn(str(g)), edit_turn(str(f)))
            self.assertFalse(H.already_touched({"transcript_path": str(tp)}, f))

    def test_current_call_not_yet_recorded(self):
        """🔴 병렬 호출 — hook 이 돌 때 «지금 이 호출» 이 아직 전사에 없다 (2026-10-27 실측).
        번호로 빼고 세므로 앞선 Write 한 건만으로 «이미 건드림» 이다."""
        with TempRepo() as r:
            f = r.doc("documents/Guide/a.md", "본문\n")
            tp = write_transcript(r.root, user_turn(), edit_turn(str(f), ids=("toolu_a",)))
            self.assertTrue(H.already_touched(
                {"transcript_path": str(tp), "tool_use_id": "toolu_b"}, f))

    def test_current_call_recorded_is_not_counted(self):
        """전사에 «지금 이 호출» 만 있으면 첫 편집이다 — 번호가 같아 세지 않는다."""
        with TempRepo() as r:
            f = r.doc("documents/Guide/a.md", "본문\n")
            tp = write_transcript(r.root, user_turn(), edit_turn(str(f), ids=("toolu_a",)))
            self.assertFalse(H.already_touched(
                {"transcript_path": str(tp), "tool_use_id": "toolu_a"}, f))

    def test_no_transcript_speaks(self):
        """읽을 것이 없으면 «한 번 더 말하는» 쪽이 안전하다."""
        with TempRepo() as r:
            f = r.doc("documents/Guide/a.md", "본문\n")
            self.assertFalse(H.already_touched({}, f))


class TestIsNewDir(unittest.TestCase):
    """디렉터리 전용 도구가 없어 «첫 `.md`» 로 대신 잡는다(SDD §3.7)."""

    def test_only_doc_in_folder(self):
        with TempRepo() as r:
            f = r.doc("documents/Works/new_issue/plan.md", "본문\n", type_="plan")
            self.assertTrue(H.is_new_dir(f))

    def test_second_doc_in_folder(self):
        with TempRepo() as r:
            r.doc("documents/Works/new_issue/plan.md", "본문\n", type_="plan")
            f = r.doc("documents/Works/new_issue/task.md", "본문\n", type_="plan")
            self.assertFalse(H.is_new_dir(f))


class TestNotice(unittest.TestCase):
    """🔴 환기는 «판정하지 않는다» — 이 시험이 SR-28 의 boundary 를 지킨다."""

    def test_names_the_skill(self):
        """이름을 «지정» 한다 — 고르게 두면 SR-36 이 진단한 문제가 그대로 남는다."""
        out = "\n".join(H.new_doc_notice("documents/Guide/a.md", Path("x/a.md")))
        self.assertIn("doc-place", out)

    def test_does_not_name_doc_verify(self):
        """🔴 `doc-verify` 는 «빼는» 것이 판정이다 (2026-08-08 · Project_Task 예정 20).

        실측 45세션에서 이 줄은 **40회 지목되고 0회 호출**됐다.
        이행 실패가 아니라 «중복» 이다 — 양식은 이 hook 자신이 검사해 같은 출력에 되먹인다.
        **40회 발화하고 아무도 안 쓰는 줄은 소음이며, 그 옆의 `doc-place` 까지 함께 묻는다.**
        """
        out = "\n".join(H.new_doc_notice("documents/Guide/a.md", Path("x/a.md")))
        self.assertNotIn("doc-verify", out)

    def test_does_not_judge(self):
        for bad in ("맞지 않는다", "틀렸다", "옮겨라", "잘못"):
            with self.subTest(bad=bad):
                out = "\n".join(H.new_doc_notice("documents/Guide/a.md", Path("x/a.md")))
                self.assertNotIn(bad, out)


class TestMain(unittest.TestCase):
    """통합 — stdin 으로 실물과 같은 payload 를 넣는다."""

    def run_hook(self, payload: dict) -> tuple[int, str]:
        buf, old = io.StringIO(), sys.stdin
        sys.stdin = io.StringIO(json.dumps(payload))
        try:
            with contextlib.redirect_stderr(buf):
                rc = H.main()
        finally:
            sys.stdin = old
        return rc, buf.getvalue()

    @unittest.skipUnless(HAS_GIT, "git 이 없다")
    def test_new_document_speaks(self):
        with TempRepo(marked=True) as r:
            git(r.root, "init", "-q")
            f = r.doc("documents/Guide/a.md", "본문\n")
            rc, err = self.run_hook({"tool_name": "Write", "cwd": str(r.root),
                                     "tool_input": {"file_path": str(f)}})
            self.assertEqual(rc, 2)
            self.assertIn("새 문서다", err)

    @unittest.skipUnless(HAS_GIT, "git 이 없다")
    def test_tracked_document_is_silent(self):
        """🔴 기존 문서를 고친 턴에서 침묵하는가 — `SR-40` 검증의 둘째 항이다."""
        with TempRepo(marked=True) as r:
            git(r.root, "init", "-q")
            f = r.doc("documents/Guide/a.md", "본문\n")
            git(r.root, "add", "documents/Guide/a.md")
            rc, err = self.run_hook({"tool_name": "Edit", "cwd": str(r.root),
                                     "tool_input": {"file_path": str(f)}})
            self.assertEqual(rc, 0)
            self.assertEqual(err, "")

    def test_outside_git_is_silent(self):
        """git 이 없거나 저장소가 아니면 판정할 수 없다 — 관여하지 않는다."""
        with TempRepo(marked=True) as r:
            f = r.doc("documents/Guide/a.md", "본문\n")
            rc, err = self.run_hook({"tool_name": "Write", "cwd": str(r.root),
                                     "tool_input": {"file_path": str(f)}})
            self.assertEqual(rc, 0)
            self.assertEqual(err, "")

    def test_non_markdown_is_silent(self):
        with TempRepo(marked=True) as r:
            p = r.root / "documents" / "x.png"
            p.write_bytes(b"\x89PNG")
            rc, err = self.run_hook({"tool_name": "Write", "cwd": str(r.root),
                                     "tool_input": {"file_path": str(p)}})
            self.assertEqual(rc, 0)
            self.assertEqual(err, "")

    @unittest.skipUnless(HAS_GIT, "git 이 없다")
    def test_new_frozen_doc_gets_format_warnings(self):
        """🔴 2026-08-06 — 박제 문서는 `W2`·`W9` 를 통째로 면제받는다.

        갓 만든 `ADR-0008`(`type: decision`)이 「문제 없음」이었는데 원문자가 11건 있었다.
        면제 논리(*"고칠 수 없으니 소음"*)가 **신설에는 성립하지 않는다**(SDD §2.3).
        """
        with TempRepo(marked=True) as r:
            git(r.root, "init", "-q")
            f = r.doc("documents/Decisions/0001_x.md", "① 첫 단계\n", type_="decision")
            rc, err = self.run_hook({"tool_name": "Write", "cwd": str(r.root),
                                     "tool_input": {"file_path": str(f)}})
            self.assertEqual(rc, 2)
            self.assertIn("W2", err)

    @unittest.skipUnless(HAS_GIT, "git 이 없다")
    def test_tracked_frozen_doc_stays_exempt(self):
        """🔴 면제를 «없앤» 것이 아니라 신설에만 끈 것이다 — 이 시험이 그 선을 지킨다."""
        with TempRepo(marked=True) as r:
            git(r.root, "init", "-q")
            f = r.doc("documents/Decisions/0001_x.md", "① 첫 단계\n", type_="decision")
            git(r.root, "add", "documents/Decisions/0001_x.md")
            rc, err = self.run_hook({"tool_name": "Edit", "cwd": str(r.root),
                                     "tool_input": {"file_path": str(f)}})
            self.assertEqual(rc, 0)
            self.assertEqual(err, "")

    @unittest.skipUnless(HAS_GIT, "git 이 없다")
    def test_new_doc_does_not_get_density_warnings(self):
        """`W5`~`W7`·`R1` 은 신설이어도 내지 않는다 — 좁게 시작한다(체계 §5.6.2)."""
        with TempRepo(marked=True) as r:
            git(r.root, "init", "-q")
            body = "**아주** **강조가** **많은** **줄이다** — §4 를 본다\n" * 6
            f = r.doc("documents/Guide/dense.md", body)
            _, err = self.run_hook({"tool_name": "Write", "cwd": str(r.root),
                                    "tool_input": {"file_path": str(f)}})
            for code in ("W5", "W6", "W7", "R1"):
                with self.subTest(code=code):
                    self.assertNotIn(f"[{code}]", err)

    @unittest.skipUnless(HAS_GIT, "git 이 없다")
    def test_notice_and_findings_come_together(self):
        """🔴 같은 파일이다 — 두 번 말하지 않는다."""
        with TempRepo(marked=True) as r:
            git(r.root, "init", "-q")
            f = r.root / "documents" / "Guide" / "b.md"
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text("frontmatter 가 없다\n", encoding="utf-8")   # F* 를 부른다
            rc, err = self.run_hook({"tool_name": "Write", "cwd": str(r.root),
                                     "tool_input": {"file_path": str(f)}})
            self.assertEqual(rc, 2)
            self.assertIn("새 문서다", err)
            self.assertIn("손볼 것", err)


class TestClosingNotice(unittest.TestCase):
    """마감 환기 — `doc-work` §2 를 그 자리에서 상기시킨다 (예정 38).

    🔴 겨냥하는 것은 **기계가 못 보는 넷**이다
       (`documents/Analysis/doc_work_uncheckable_rules.md`).
       검사로 올릴 수 없으므로 «상기» 가 유일한 수단이고, 그래서 오탐보다 **소음**이 위험이다.
    """

    def _doc(self, root: Path, rel: str, status: str = "closed") -> Path:
        f = root / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(f"---\ntype: log\nupdated: 2026-08-13\nstatus: {status}\n---\n\n# 제목\n",
                     encoding="utf-8")
        return f

    def test_closed_status_speaks(self):
        with TempRepo() as r:
            f = self._doc(r.root, "documents/Works/a/work_task.md")
            self.assertTrue(H.is_closing(f))

    def test_walkthrough_speaks_regardless_of_status(self):
        """`Works/` 의 완료 보고는 그 자체가 마감 흔적이다."""
        with TempRepo() as r:
            f = self._doc(r.root, "documents/Works/a/walkthrough.md", status="draft")
            self.assertTrue(H.is_closing(f))

    def test_skeleton_walkthrough_is_silent(self):
        """🔴 **형식 골격은 마감이 아니다** — `doc-work` 가 착수 때 골격으로 만든다(SDD §3.7.1 · 2026-10-27)."""
        with TempRepo() as r:
            f = self._doc(r.root, "documents/Works/a/walkthrough.md", status="skeleton")
            self.assertFalse(H.is_closing(f))

    def test_skeleton_then_close_in_one_session_speaks(self):
        """🔴 같은 세션의 «골격 → 마감» — 골격을 쓴 편집이 마감 환기를 누르면 안 된다 (2026-10-27 재검증).
        억제는 «편집했나» 가 아니라 «이 파일에 [마감] 을 이미 냈나» 로 센다(SDD §3.7.1)."""
        with TempRepo() as r:
            rel = "documents/Works/a/walkthrough.md"
            tp = write_transcript(r.root, user_turn(), edit_turn(str(r.root / rel)))
            self.assertFalse(H.closing_said({"transcript_path": str(tp)}, rel))

    def test_closing_said_once_is_silent(self):
        """한 번 낸 뒤에는 침묵한다 — 파일당 1회."""
        with TempRepo() as r:
            rel = "documents/Works/a/walkthrough.md"
            said = "\n".join(H.closing_notice(rel))
            tp = write_transcript(r.root, user_turn(), tool_result_turn(said))
            self.assertTrue(H.closing_said({"transcript_path": str(tp)}, rel))
            self.assertFalse(H.closing_said({"transcript_path": str(tp)}, "documents/Works/b/walkthrough.md"))

    def test_closing_said_ignores_our_own_writing(self):
        """우리가 «쓴» 줄(assistant)은 세지 않는다 — 이 문구를 편집하는 세션에서 판정이 꺼지지 않게."""
        with TempRepo() as r:
            rel = "documents/Works/a/walkthrough.md"
            mine = {"type": "assistant", "message": {"role": "assistant", "content": [
                {"type": "text", "text": "\n".join(H.closing_notice(rel))}]}}
            tp = write_transcript(r.root, user_turn(), mine)
            self.assertFalse(H.closing_said({"transcript_path": str(tp)}, rel))

    def test_notice_path_is_placeholder(self):
        """Analysis 경로는 규격 저장소의 것이다 — 따르는 저장소 안 경로로 읽히지 않게 자리표를 붙인다."""
        out = "\n".join(H.closing_notice("documents/Works/a/walkthrough.md"))
        self.assertIn("<ai_agent_skills>/documents/Analysis/doc_work_uncheckable_rules.md", out)

    def test_completed_archive_is_excluded(self):
        """🔴 **완료 등재는 트리거가 아니다** — `검사 D5` 가 사후에 대조하고,
        등재는 마감의 «마지막» 조각이라 그때 상기시켜도 앞 단계는 지나갔다."""
        with TempRepo() as r:
            f = self._doc(r.root, "documents/Project_Task/completed_091_120.md", status="reviewed")
            self.assertFalse(H.is_closing(f))

    def test_ordinary_document_is_silent(self):
        with TempRepo() as r:
            f = self._doc(r.root, "documents/Guide/x.md", status="reviewed")
            self.assertFalse(H.is_closing(f))

    def test_notice_names_the_four(self):
        """상기 목록이 넷이고 **규칙 전문이 아니라 이름**인지 본다(SR-36)."""
        out = "\n".join(H.closing_notice("documents/Works/a/walkthrough.md"))
        for key in ("§2 예정", "§1 상태 칸", "번호를 재사용", "지우기 전"):
            with self.subTest(key=key):
                self.assertIn(key, out)
        self.assertIn("환기", out)


if __name__ == "__main__":
    unittest.main()
