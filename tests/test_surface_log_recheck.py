# -*- coding: utf-8 -*-
"""표면 검토기의 기록과 재검토 (`Q-369` · 2026-11-07).

🔴 이 시험이 지키는 것.

  건너뜀 행     — «다른 검토가 도는 중» 은 실패 행이 아니다. 답 행에도 시각이 있다.
  회전          — 답 · 실패 행을 건너뜀 행보다 먼저 지킨다. 옛 꼴의 행도 건너뜀으로 안다.
  줄 목록       — 이번 편집이 있으면 그 줄을 싣는다. 없으면 파일 순서다. 상한을 지킨다.
  지적 낸 줄    — 다시 묻지 않고 세어 적는다. 고치면 빠진다. 물음 집합이 바뀌면 없다.
  지운 줄       — 부르지 않고 세어 적는다. 옮긴 줄은 안 센다.
"""

from __future__ import annotations

import io
import json
import re
import subprocess
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

import helpers  # noqa: F401 — `scripts/` 를 sys.path 에 넣는다

import check_surface as S
import message_assert as MA  # noqa: E402

REL = "documents/SyRS/000_SyRS_x.md"
HEAD = "---\ntype: syrs\nentrypoint: file\nupdated: 2026-11-07\nstatus: reviewed\n---\n\n# 시험\n\n"
ANS_NO = "ITEM C1\nJUDGE No\nLINES -\nWHY 없다\n"


def _rows(f: Path) -> list[dict]:
    return [json.loads(x) for x in f.read_text(encoding="utf-8").splitlines() if x.strip()]


def _doc(n: int, extra: str = "") -> str:
    return HEAD + "".join(f"문장 {i} (2026-11-07).\n\n" for i in range(1, n + 1)) + extra


def _git(root: Path, *args: str) -> None:
    subprocess.run(["git", "-C", str(root), "-c", "user.name=t", "-c", "user.email=t@example.invalid",
                    "-c", "core.autocrlf=false", *args],
                   check=True, capture_output=True)


class Base(unittest.TestCase):
    def setUp(self) -> None:
        self._d = tempfile.TemporaryDirectory()
        self.addCleanup(self._d.cleanup)
        self.root = Path(self._d.name) / "repo"
        (self.root / "documents" / "SyRS").mkdir(parents=True)
        self.doc = self.root / REL

    def write(self, text: str) -> None:
        self.doc.write_bytes(text.encode("utf-8"))

    def commit(self) -> None:
        if not (self.root / ".git").exists():
            _git(self.root, "init", "-q")
        _git(self.root, "add", "-A")
        _git(self.root, "commit", "-q", "-m", "x")

    def run_once(self, answer: str | None = None) -> tuple[str, list]:
        """`answer` 가 있으면 검토자 대신 그 답을 낸다. 부른 횟수를 함께 준다."""
        called: list = []

        def fake(cmd, prompt, timeout, cwd=None, log_arg=None):
            called.append(prompt)
            return True, answer

        buf = io.StringIO()
        with mock.patch.object(S, "run_external", fake), \
                mock.patch.object(S, "reviewing_now", lambda r: False), \
                mock.patch.object(S, "quota_until", lambda c: 0), \
                redirect_stdout(buf):
            S.run_one(self.root, REL, "agy", 30, False)
        return buf.getvalue(), called

    def state(self) -> dict:
        return S.load_state(self.root).get(REL, {})

    def spot(self) -> list[int]:
        """`dry` 로 프롬프트를 받아 줄 목록을 읽는다."""
        buf = io.StringIO()
        with redirect_stdout(buf):
            S.run_one(self.root, REL, None, 30, True)
        m = re.search(r"## 이번에 바뀐 자리\s+.*?줄 \[([^\]]*)\]", buf.getvalue(), re.S)
        self.assertIsNotNone(m, "줄 목록이 없다")
        return [int(x) for x in m.group(1).split(",")]

    def line_of(self, needle: str) -> int:
        lines = self.doc.read_text(encoding="utf-8").split("\n")
        return next(i for i, line in enumerate(lines, 1) if needle in line)

    def yes(self, *nums: int) -> str:
        return "ITEM C1\nJUDGE Yes\nLINES " + ", ".join(f"L{n}" for n in nums) + "\nWHY 있다\n"


class SkippedRow(Base):
    """«다른 검토가 도는 중» 은 실패가 아니다."""

    def test_reviewing_row_is_skipped_not_failure(self):
        self.write(_doc(2))
        log = self.root.parent / "log.jsonl"
        with mock.patch.object(S, "reviewing_now", lambda r: True), \
                mock.patch.object(S, "run_external", side_effect=AssertionError("불렀다")), \
                redirect_stdout(io.StringIO()):
            S.run_one(self.root, REL, "agy", 30, False, log=str(log))
        row = _rows(log)[0]
        self.assertNotIn("failure", row)
        self.assertIn("다른 검토가 도는 중", row["skipped"])
        self.assertIn("at", row)

    def test_real_failure_stays_failure(self):
        log = self.root.parent / "log.jsonl"
        S.keep_failure(str(log), "a.md", "a.md", "시간 초과", 1, 1)
        row = _rows(log)[0]
        self.assertEqual(row["failure"], "시간 초과")
        self.assertNotIn("skipped", row)

    def test_answer_row_has_time(self):
        log = self.root.parent / "log.jsonl"
        S.keep_answer(str(log), "a.md", "a.md", [("C1", "통과", "Yes")], "ITEM C1", "본문")
        self.assertRegex(_rows(log)[0]["at"], r"^\d{4}-\d\d-\d\dT")


class ReasonName(Base):
    """실패 · 건너뜀 행의 까닭 이름 — 표시 언어가 달라도 같은 이름 · 옛 행은 글로도(DD-RM-93 · IT-47 · Q-509 3-3)."""

    def _skip_row(self, lang: str) -> dict:
        import display_language as DL
        (self.root / ".doccheck.json").write_text('{"display_language": "%s"}' % lang, encoding="utf-8")
        DL.bind(self.root)
        self.addCleanup(DL.unbind)
        self.write(_doc(2))
        log = self.root.parent / f"log_{lang}.jsonl"
        with mock.patch.object(S, "reviewing_now", lambda r: True),                 mock.patch.object(S, "run_external", side_effect=AssertionError("불렀다")),                 redirect_stdout(io.StringIO()):
            S.run_one(self.root, REL, "agy", 30, False, log=str(log))
        return _rows(log)[0]

    def test_표시_언어가_달라도_같은_이름(self):
        ko, en = self._skip_row("ko"), self._skip_row("en")
        self.assertEqual(ko[S.REASON_KEY], S.REVIEWING_NAME)
        self.assertEqual(en[S.REASON_KEY], S.REVIEWING_NAME)
        self.assertNotEqual(ko["skipped"], en["skipped"])       # 글만 표시 언어를 따른다

    def test_다시_읽기는_이름으로_옛_행은_글로도(self):
        new_en = json.dumps({"failure": "another review is running", S.REASON_KEY: S.REVIEWING_NAME})
        old_ko = json.dumps({"failure": "다른 검토가 도는 중 — 검토자 안의 hook 일 수 있다"})
        real = json.dumps({"failure": "시간 초과", S.REASON_KEY: "check_surface.fail.reviewer_failed"})
        self.assertTrue(S._is_skipped_row(new_en))
        self.assertTrue(S._is_skipped_row(old_ko))
        self.assertFalse(S._is_skipped_row(real))

    def test_실패_행에도_이름(self):
        log = self.root.parent / "log.jsonl"
        S.keep_failure(str(log), "a.md", "a.md", "글", 1, 1, name="check_surface.fail.no_reviewer")
        self.assertEqual(_rows(log)[0][S.REASON_KEY], "check_surface.fail.no_reviewer")


class Rotation(Base):
    """회전은 답과 실패를 건너뜀 행보다 먼저 지킨다."""

    def _rotate(self, rows: list[dict]) -> list[dict]:
        f = self.root.parent / "log.jsonl"
        f.write_bytes(("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n").encode("utf-8"))
        with mock.patch.object(S, "LOG_CHECK_BYTES", 0):
            S.rotate_log(f)
        return _rows(f)

    def test_answers_and_failures_survive(self):
        """🔴 옛 결함 — 뒤에서 자르면 앞의 답과 실패가 건너뜀 행에 밀려 사라진다."""
        rows = [{"verdict": [], "n": 1}, {"failure": "시간 초과", "n": 2}]
        rows += [{"skipped": "다른 검토가 도는 중", "n": i} for i in range(3, 400)]
        kept = self._rotate(rows)
        self.assertEqual([r["n"] for r in kept[:2]], [1, 2])
        self.assertEqual(sum("skipped" in r for r in kept), S.LOG_SKIPPED_MAX)

    def test_old_form_counts_as_skipped(self):
        """옛 행은 고치지 않는다 — `failure` 글로 건너뜀 행임을 안다."""
        rows = [{"failure": "시간 초과", "n": 0}]
        rows += [{"failure": "다른 검토가 도는 중 — 검토자 안의 hook 일 수 있다", "n": i}
                 for i in range(1, 400)]
        kept = self._rotate(rows)
        self.assertEqual(kept[0]["n"], 0)
        self.assertEqual(len(kept), 1 + S.LOG_SKIPPED_MAX)

    def test_order_is_kept(self):
        rows = []
        for i in range(400):
            rows.append({"skipped": "x", "n": i} if i % 2 else {"verdict": [], "n": i})
        nums = [r["n"] for r in self._rotate(rows)]
        self.assertEqual(nums, sorted(nums))

    def test_answers_are_still_capped(self):
        kept = self._rotate([{"verdict": [], "n": i} for i in range(S.LOG_MAX + 50)])
        self.assertEqual(len(kept), S.LOG_MAX)
        self.assertEqual(kept[-1]["n"], S.LOG_MAX + 49)

    def test_broken_row_is_not_thrown_first(self):
        self.assertFalse(S._is_skipped_row("{깨진 줄"))
        self.assertFalse(S._is_skipped_row("[1, 2]"))

    def test_no_write_when_nothing_to_drop(self):
        """🔴 버릴 것이 없으면 쓰지 않는다 — 전체 쓰기는 경합의 창이다."""
        f = self.root.parent / "log.jsonl"
        rows = [{"verdict": []}] * 190 + [{"skipped": "x"}] * 40
        f.write_bytes(("\n".join(json.dumps(r) for r in rows) + "\n").encode("utf-8"))
        with mock.patch.object(S, "LOG_CHECK_BYTES", 0), \
                mock.patch.object(Path, "write_bytes", side_effect=AssertionError("썼다")):
            S.rotate_log(f)


class ChangedLines(Base):
    """줄 목록은 이번 편집이 있으면 그 줄을 싣는다."""

    def test_edit_comes_first_on_first_round(self):
        """🔴 옛 결함 — 전 줄이 새것인 회차에 앞머리만 가리켜 뒤쪽 편집이 안 보였다."""
        self.write(_doc(40))
        self.commit()
        self.write(_doc(40, "이번 편집 하나 (2026-11-07).\n\n이번 편집 둘 (2026-11-07).\n"))
        self.assertEqual(self.spot(), [self.line_of("이번 편집 하나"), self.line_of("이번 편집 둘")])

    def test_only_new_lines_are_listed(self):
        """찍어 둔 줄은 편집 안에 있어도 안 싣는다 — 새 줄과의 교집합이다."""
        self.write(_doc(5))
        self.commit()
        self.write(_doc(5, "이미 본 줄 (2026-11-07).\n\n새 줄 (2026-11-07).\n"))
        state: dict = {}
        S.mark_seen(self.root, REL, state, S.item_digest(S.rules_root(), "SyRS"))
        S.save_state(self.root, state)
        self.write(_doc(5, "이미 본 줄 (2026-11-07).\n\n새 줄 (2026-11-07).\n\n또 새 줄 (2026-11-07).\n"))
        self.assertEqual(self.spot(), [self.line_of("또 새 줄")])

    def test_no_edit_falls_back_to_file_order(self):
        self.write(_doc(3))
        self.commit()
        first = self.line_of("문장 1 ")
        self.assertEqual(self.spot()[self.spot().index(first):][:3],
                         [first, self.line_of("문장 2 "), self.line_of("문장 3 ")])

    def test_no_git_falls_back_to_file_order(self):
        self.write(_doc(3))
        self.assertEqual(S.edited_lines(self.root, REL), set())
        self.assertIn(self.line_of("문장 1 "), self.spot())

    def test_untracked_file_falls_back(self):
        self.write(_doc(1))
        self.commit()
        rel = "documents/SyRS/new.md"
        (self.root / rel).write_bytes(_doc(2).encode("utf-8"))
        self.assertEqual(S.edited_lines(self.root, rel), set())

    def test_cap_holds(self):
        self.write(_doc(1))
        self.commit()
        self.write(_doc(1, "".join(f"더한 줄 {i} (2026-11-07).\n" for i in range(S.SPOT_MAX + 10))))
        self.assertEqual(len(self.spot()), S.SPOT_MAX)

    def test_hunks_read_new_side_and_ignore_pure_deletions(self):
        self.write("a\nb\nc\nd\n")
        self.commit()
        self.write("a\nc\nX\nY\nd\n")
        self.assertEqual(S.edited_lines(self.root, REL), {3, 4})


class FlaggedLines(Base):
    """지적 낸 줄은 다시 묻지 않고 세어 적는다."""

    def setUp(self) -> None:
        super().setUp()
        self.write(_doc(3))

    def flag_first(self) -> None:
        self.run_once(self.yes(self.line_of("문장 1 ")))

    def test_answer_marks_the_line(self):
        self.flag_first()
        self.assertEqual(len(self.state()["flagged"]), 1)

    def test_clean_answer_leaves_old_shape(self):
        """🔴 지적이 없으면 키를 안 둔다 — 옛 꼴 그대로다."""
        self.run_once(ANS_NO)
        self.assertEqual(sorted(self.state()), ["digest", "lines"])

    def test_skip_line_counts_without_calling(self):
        self.flag_first()
        out, called = self.run_once(ANS_NO)
        self.assertEqual(called, [], "다시 불렀다")
        self.assertIn("건너뛴다", out, "이 낱말이 없으면 hook 이 Stop 을 막는다")
        self.assertIn("앞서 지적한 줄 1 이 그대로다", out)

    def test_round_line_counts_old_ones(self):
        self.flag_first()
        self.write(_doc(4))
        out, called = self.run_once(ANS_NO)
        self.assertEqual(len(called), 1)
        self.assertRegex(out, r"물음 \d+ · 지적 \d+ · 앞서 지적한 줄 1 이 그대로다")

    def test_flagged_line_is_not_asked_again(self):
        self.flag_first()
        self.write(_doc(4))
        self.assertNotIn(self.line_of("문장 1 "), self.spot())

    def test_fixed_line_drops_out(self):
        self.flag_first()
        self.write(_doc(3).replace("문장 1 ", "고친 문장 "))
        out, _ = self.run_once(ANS_NO)
        self.assertNotIn("앞서 지적한", out)
        self.assertNotIn("flagged", self.state())

    def test_new_questions_drop_it(self):
        """물음 집합이 바뀌면 전 줄을 다시 묻는다 — 옛 지적을 세지 않는다."""
        self.flag_first()
        e = S._entry(S.load_state(self.root), REL)
        text = self.doc.read_text(encoding="utf-8")
        self.assertEqual(S.still_flagged(text, e, "다른-지문"), set())

    def test_missing_or_invalid_lines_are_not_marked(self):
        text = self.doc.read_text(encoding="utf-8")
        self.assertEqual(S.answer_flagged(text, self.yes(9999)), set())
        self.assertEqual(S.answer_flagged(text, ANS_NO), set())

    def test_old_state_forms_are_read(self):
        text = self.doc.read_text(encoding="utf-8")
        self.assertEqual(S.still_flagged(text, S._entry({REL: ["abc"]}, REL)), set())
        self.assertEqual(S.still_flagged(text, S._entry({REL: {"digest": "d", "lines": []}}, REL), "d"), set())

    def test_deferred_child_hands_the_keys_over(self):
        """전수의 자식은 상태를 안 쓴다 — 표지 줄의 탭 뒤로 넘긴다."""
        buf = io.StringIO()
        ans = self.yes(self.line_of("문장 1 "))
        with mock.patch.object(S, "run_external", lambda *a, **k: (True, ans)), \
                mock.patch.object(S, "reviewing_now", lambda r: False), \
                mock.patch.object(S, "quota_until", lambda c: 0), \
                redirect_stdout(buf):
            S.run_one(self.root, REL, "agy", 30, False, sweep=True, defer_state=True)
        mark = next(x for x in buf.getvalue().splitlines() if x.startswith(S.STATE_MARK))
        self.assertRegex(mark, r"\t[0-9a-f]{12}$")
        self.assertEqual(self.state(), {})


class DeletedLines(Base):
    """지운 줄은 부르지 않고 세어 적는다."""

    def setUp(self) -> None:
        super().setUp()
        self.write(_doc(3))
        self.run_once(ANS_NO)

    def test_deletion_only_is_named_without_calling(self):
        before = self.state()
        self.write(_doc(3).replace("문장 2 (2026-11-07).\n\n", ""))
        out, called = self.run_once(ANS_NO)
        self.assertEqual(called, [], "불렀다")
        self.assertIn("건너뛴다", out, "이 낱말이 없으면 hook 이 Stop 을 막는다")
        self.assertIn("지운 줄 1 은 표면 검토가 안 본다", out)
        self.assertEqual(self.state(), before, "건너뛴 회차는 상태를 안 찍는다")

    def test_moved_line_is_not_deleted(self):
        text = _doc(3)
        self.write(text.replace("문장 1 (2026-11-07).", "@@").replace("문장 3 (2026-11-07).", "문장 1 (2026-11-07).")
                   .replace("@@", "문장 3 (2026-11-07)."))
        out, _ = self.run_once(ANS_NO)
        self.assertNotIn("지운 줄", out)

    def test_nothing_to_say_is_the_old_line(self):
        out, _ = self.run_once(ANS_NO)
        self.assertEqual(out.strip(), MA.rendered("check_surface.nothing_new", rel=REL) + "  " + S.SKIP_TAG)


if __name__ == "__main__":
    unittest.main()
