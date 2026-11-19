# -*- coding: utf-8 -*-
"""hook `H3`·`H4` 회귀 시험 — `hooks/session_close_notice.py`.

🔴 여기 있는 시험은 대부분 «실제로 났던 결함» 이다. 날짜를 docstring 에 적어 둔다 —
   무엇을 막고 있는지 모르면 나중에 «쓸데없어 보이는» 시험이 되어 지워진다.

이 hook 은 «매 턴» 도는 자리라 조용히 깨지면 세션 전체가 영향을 받는다.
2026-08-04 에 실제로 그런 결함이 났고, 잡은 것은 시험이 아니라 hook 자신의 오작동이었다.
"""

from __future__ import annotations

import contextlib
import io
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from helpers import (TempRepo, edit_turn, tool_result_turn, user_turn,
                     write_transcript)

import session_close_notice as H


class TestRealUserTurn(unittest.TestCase):
    """`is_real_user_turn` — 도구 결과를 사용자 발언으로 세면 턴 경계가 무너진다."""

    def test_string_content_is_user(self):
        self.assertTrue(H.is_real_user_turn(user_turn("안녕")))

    def test_tool_result_is_not_user(self):
        """🔴 2026-07-31 실측 — `type: user` 209건 중 192건이 도구 결과였다."""
        self.assertFalse(H.is_real_user_turn(tool_result_turn()))

    def test_block_list_without_tool_result_is_user(self):
        entry = {"type": "user", "message": {"content": [{"type": "text", "text": "hi"}]}}
        self.assertTrue(H.is_real_user_turn(entry))


class TestClassify(unittest.TestCase):
    """분류 — 환기형에서는 «분류가 곧 발화 조건 전부» 다(SDD §3.4)."""

    def test_md_outside_documents_is_a_doc(self):
        """🔴 2026-08-03 결함 — `documents/` 밖의 `.md` 를 «코드» 로 세고 있었다.

        과거 44세션 재생에서 발화 2건이 둘 다 이것 때문이었다
        (`wiki/*.md` · 루트 `CLAUDE.md`).
        """
        g = H.classify(["/x/CLAUDE.md", "/x/wiki/note.md", "/x/documents/a.md"])
        self.assertEqual(g["other"], [])
        self.assertEqual(len(g["docs"]), 3)

    def test_generated_assets_are_ignored(self):
        """🔴 같은 날 결함 — 자동 생성물을 «손으로 고친 편집» 으로 셌다."""
        g = H.classify(["/x/assets/generated/a.png", "/x/src/a.py"])
        self.assertEqual(g["other"], ["/x/src/a.py"])

    def test_provenance_baseline_is_ignored(self):
        """기준선은 도구가 쓴다 — 사람의 편집이 아니다."""
        g = H.classify(["/x/documents/.doc_provenance.json", "/x/src/a.py"])
        self.assertEqual(g["other"], ["/x/src/a.py"])

    def test_scratchpad_is_ignored(self):
        g = H.classify(["/x/scratchpad/tmp.py", "/x/src/a.py"])
        self.assertEqual(g["other"], ["/x/src/a.py"])

    def test_handoff_is_its_own_bucket(self):
        g = H.classify(["/x/session_handoff/a.md"])
        self.assertEqual(len(g["handoff"]), 1)
        self.assertEqual(g["docs"], [])

    def test_duplicates_collapse_but_order_holds(self):
        g = H.classify(["/x/b.py", "/x/a.py", "/x/b.py"])
        self.assertEqual(g["other"], ["/x/b.py", "/x/a.py"])


class TestTurnScope(unittest.TestCase):
    """수집 범위 — 🔴 2026-08-04 (20차) 결함의 본체다."""

    def test_since_last_user_keeps_only_current_turn(self):
        """`H3` 가 «그 뒤 모든 턴에» 발화하던 결함.

        `stop_hook_active` 는 같은 `Stop` 체인만 막고 **턴 경계에서 리셋**되므로,
        기록 전체를 읽으면 두 턴 전의 편집을 다시 센다.
        """
        with TemporaryDirectory() as td:
            t = write_transcript(
                Path(td),
                user_turn(), edit_turn("/x/a.py", "/x/b.py", "/x/c.py"),
                user_turn(), edit_turn("/x/doc.md"),
            )
            self.assertEqual(H.edited_paths(t, since_last_user=True), ["/x/doc.md"])
            self.assertEqual(len(H.edited_paths(t)), 4)

    def test_tool_result_does_not_reset_the_turn(self):
        """도구 결과가 턴을 끊으면 같은 턴의 앞 편집이 사라진다."""
        with TemporaryDirectory() as td:
            t = write_transcript(
                Path(td),
                user_turn(), edit_turn("/x/a.py"),
                tool_result_turn(), edit_turn("/x/b.py"),
            )
            self.assertEqual(H.edited_paths(t, since_last_user=True),
                             ["/x/a.py", "/x/b.py"])

    def test_missing_transcript_is_silent(self):
        self.assertEqual(H.edited_paths(Path("/does/not/exist.jsonl")), [])


class TestBigTranscript(unittest.TestCase):
    """큰 기록을 «통째로 건너뛰지» 않는다 (Phase 150 · SR-31·SR-41).

    🔴 종전에는 `MAX_BYTES` 를 넘으면 빈 목록을 돌려줬다. 그 세션에서는 H3·H7 이
       한 번도 발화하지 않았고 «건너뛴 사실조차» 남지 않았다 — 통과와 구별되지 않는
       «조용한 실패» 다. 실측(2026-08-30): 세션 50개 중 1개(2%)가 60MB 를 넘었다.
    """

    @contextlib.contextmanager
    def _small_limits(self, max_bytes: int, tail: int):
        """상한을 임시로 줄인다 — 시험에서 60MB 파일을 만들 수 없다."""
        keep = (H.MAX_BYTES, H.TAIL_BYTES)
        H.MAX_BYTES, H.TAIL_BYTES = max_bytes, tail
        try:
            yield
        finally:
            H.MAX_BYTES, H.TAIL_BYTES = keep

    def test_under_limit_reads_all(self):
        """상한 이하면 전량 — 기존 동작이 그대로다."""
        with TemporaryDirectory() as td:
            t = write_transcript(Path(td), user_turn(), edit_turn("/x/a.py", "/x/b.py"))
            self.assertEqual(len(H.edited_paths(t)), 2)
            self.assertFalse(H.is_truncated(t))

    def test_over_limit_still_sees_the_tail(self):
        """🔴 상한을 넘어도 «빈 목록이 아니다» — 이것이 이 Phase 의 핵심이다."""
        with TemporaryDirectory() as td:
            t = write_transcript(
                Path(td),
                user_turn(), edit_turn("/x/old.py"),
                user_turn(), edit_turn("/x/new.py"),
            )
            with self._small_limits(max_bytes=10, tail=200):
                self.assertTrue(H.is_truncated(t))
                got = H.edited_paths(t)
                self.assertIn("/x/new.py", got)     # 뒤쪽은 보인다
                self.assertNotEqual(got, [])        # 종전에는 [] 였다

    def test_truncated_drops_the_broken_first_line(self):
        """바이트로 자르면 첫 줄이 깨진다 — 버려야 파싱이 안 죽는다."""
        with TemporaryDirectory() as td:
            t = write_transcript(Path(td), user_turn(), edit_turn("/x/tail.py"))
            size = t.stat().st_size
            with self._small_limits(max_bytes=1, tail=size // 2):
                got = H.edited_paths(t)             # 깨진 JSON 이 섞여도 예외가 없다
                self.assertIsInstance(got, list)

    def test_tail_larger_than_file_does_not_seek_negative(self):
        """🔴 `TAIL_BYTES` 가 파일보다 커도 돈다 — 설정이 뒤집혀도 죽지 않는다."""
        with TemporaryDirectory() as td:
            t = write_transcript(Path(td), user_turn(), edit_turn("/x/a.py"))
            with self._small_limits(max_bytes=1, tail=10 * 1024 * 1024):
                self.assertEqual(H.edited_paths(t), ["/x/a.py"])   # 첫 줄도 살아 있다

    def test_empty_and_missing_are_silent(self):
        with TemporaryDirectory() as td:
            empty = Path(td) / "e.jsonl"
            empty.write_text("", encoding="utf-8")
            self.assertEqual(H.edited_paths(empty), [])
            self.assertFalse(H.is_truncated(empty))
            self.assertFalse(H.is_truncated(Path("/does/not/exist.jsonl")))

    def test_mode_end_says_it_read_only_the_tail(self):
        """🔴 «조용히» 지나가지 않는다 — 안 알리면 「편집이 없었다」와 구별되지 않는다."""
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            H.mode_end({"docs": [], "other": ["/x/a.py"], "handoff": []}, truncated=True)
        self.assertIn("뒤쪽만", buf.getvalue())


class TestUpfrontDoc(unittest.TestCase):
    """앞 문서화 판정 — 이름 규칙이 먼저, 없으면 frontmatter (SDD §3.3)."""

    def test_by_name(self):
        self.assertTrue(H.is_upfront_doc("/x/documents/Works/a/work_plan.md"))

    def test_by_frontmatter_type(self):
        with TempRepo() as r:
            f = r.doc("documents/x.md", "본문\n", type_="plan", status="draft")
            self.assertTrue(H.is_upfront_doc(str(f)))

    def test_syrs_and_sdd_count(self):
        """🔴 2026-08-06 실발화 오탐 — `plan` 만 세다가 «위쪽» 앞 문서화를 0점으로 봤다.

        `WP-27` (1)이 묻는 것은 «먼저 적었나» 이지 «계획서를 고쳤나» 가 아니다.
        """
        for t in ("syrs", "sdd"):
            with self.subTest(type=t), TempRepo() as r:
                f = r.doc("documents/x.md", "본문\n", type_=t, status="draft")
                self.assertTrue(H.is_upfront_doc(str(f)))

    def test_phase_counts(self):
        """🔴 2026-08-27 실발화 오탐 — `Implementation/` 에서 닫히는 단위가 Phase 다.

        그 층은 계획서가 «갱신형» 이라 Phase 파일이 곧 앞 문서화인데(`doc-work` §1.1),
        목록 밖이라 그것을 먼저 쓴 세션이 «앞 문서화가 하나도 없다» 로 읽혔다.
        실측(세션 49): 순서 위반 18 → 16 · `H3` 발화 149 그대로 — 한쪽만 줄었다.
        """
        with TempRepo() as r:
            f = r.doc("documents/Implementation/a/feature_task/phase_01.md",
                      "본문\n", type_="phase", status="draft")
            self.assertTrue(H.is_upfront_doc(str(f)))

    def test_plain_doc_is_not_upfront(self):
        """넓힌 것이 «아무 문서나» 로 새지 않았는가 — 넓힘의 값을 지키는 시험이다."""
        for t in ("guide", "reference", "log", "decision"):
            with self.subTest(type=t), TempRepo() as r:
                f = r.doc("documents/x.md", "본문\n", type_=t)
                self.assertFalse(H.is_upfront_doc(str(f)))

    def test_non_md_is_not_upfront(self):
        self.assertFalse(H.is_upfront_doc("/x/src/work_plan.py"))


class TestMissingUpfrontDoc(unittest.TestCase):
    """앞 문서화 판정 (`SR-33`) — 범위는 «세션 전체» 다.

    🔴 2026-08-06 에 «순서» 를 버렸다(SDD §3.3). 아래 두 시험이 그 전환을 굳힌다 —
       `test_plan_after_code_is_fine` 은 종전 규칙에서 «위반» 이던 것이다.
    """

    def test_no_upfront_doc_at_all(self):
        self.assertTrue(H.missing_upfront_doc(["/x/src/a.py", "/x/documents/a.md"]))

    def test_plan_first_is_fine(self):
        self.assertFalse(
            H.missing_upfront_doc(["/x/documents/p/work_plan.md", "/x/src/a.py"]))

    def test_plan_after_code_is_fine(self):
        """🔴 종전 규칙에서는 «위반» 이었다 — 순서를 버린 것이 여기서 드러난다."""
        self.assertFalse(
            H.missing_upfront_doc(["/x/src/a.py", "/x/documents/p/work_plan.md"]))

    def test_docs_only_is_not_the_target(self):
        """앞 문서화가 없으면 True 지만, `mode_stop` 이 문턱에서 먼저 침묵시킨다."""
        self.assertTrue(H.missing_upfront_doc(["/x/documents/a.md", "/x/documents/b.md"]))

    def test_syrs_and_sdd_count(self):
        """🔴 2026-08-06 실발화 ① 재현 — 요구 → 설계 → 코드가 위반으로 읽혔다."""
        with TempRepo() as r:
            syrs = r.doc("documents/SyRS/000_SyRS_ai_agent_skills.md", "본문\n", type_="syrs")
            sdd = r.doc("documents/SDD/d.md", "본문\n", type_="sdd")
            self.assertFalse(H.missing_upfront_doc([str(syrs), str(sdd), "/x/hooks/a.py"]))

    def test_long_session_with_several_works(self):
        """🔴 2026-08-06 실발화 ② 재현 — 한 세션에 작업이 여럿이었다.

        실측 166건 중 **첫 코드 편집이 50번째**였고 그 앞 49건은 «다른 작업» 의 문서였다.
        합성 fixture 가 3건이라 잡히지 않았던 결함이다 — 길이가 만드는 것은 짧은 목록에
        재현되지 않는다.
        """
        with TempRepo() as r:
            plain = r.doc("documents/Guide/g.md", "본문\n", type_="guide")
            plan = r.doc("documents/W/work_plan.md", "본문\n", type_="plan")
            paths = [str(plain)] * 49 + ["/x/scripts/a.py"] + [str(plan)] + ["/x/hooks/b.py"]
            self.assertFalse(H.missing_upfront_doc(paths))

    def test_non_upfront_doc_alone_is_not_enough(self):
        """«아무 문서나» 로는 면제되지 않는다 — 이 시험이 넓힘의 값을 지킨다."""
        with TempRepo() as r:
            g = r.doc("documents/Guide/g.md", "본문\n", type_="guide")
            self.assertTrue(H.missing_upfront_doc([str(g), "/x/hooks/a.py"]))

    def test_ignored_paths_do_not_count(self):
        """🔴 2026-08-04 시험 fixture 결함 — `scratchpad` 를 계획서 자리로 썼다가
        `IGNORE_PARTS` 에 걸려 «계획서 먼저» 시나리오가 거짓 실패했다."""
        self.assertFalse(H.missing_upfront_doc(["/x/scratchpad/t.py",
                                                "/x/documents/p/work_plan.md"]))


class TestModeStop(unittest.TestCase):
    """발화 판정 — 문턱 · 재진입 · 되먹임 코드."""

    def _g(self, n: int) -> dict:
        return H.classify([f"/x/src/f{i}.py" for i in range(n)])

    def _stop(self, g: dict, payload: dict, all_paths=None) -> tuple[int, str]:
        """발화문은 stderr 로 나간다 — 시험 출력을 더럽히지 않게 받아 둔다."""
        buf = io.StringIO()
        with contextlib.redirect_stderr(buf):
            rc = H.mode_stop(g, payload, all_paths)
        return rc, buf.getvalue()

    def test_docs_only_turn_is_silent(self):
        """문서만 고친 턴 — 문턱 1 에서 침묵이 «실제로» 성립하는 자리다.

        🔴 `MIN_NONDOC_EDITS - 1` 로 시험하면 문턱 1 에서 «편집 0건» 이 되어
           시험이 얇아진다. 침묵 조건은 «문서만 고쳤나» 이지 «몇 건이냐» 가 아니다.
        """
        g = H.classify(["/x/documents/a.md", "/x/documents/b.md"])
        rc, out = self._stop(g, {})
        self.assertEqual(rc, 0)
        self.assertEqual(out, "")

    def test_no_edit_turn_is_silent(self):
        rc, out = self._stop(H.classify([]), {})
        self.assertEqual(rc, 0)
        self.assertEqual(out, "")

    def test_names_doc_trace(self):
        """🔴 «찾는 방법» 을 준다 (2026-08-08 · SR-36).

        실측 45세션에서 이 알림이 **90회 발화하는 동안 `doc-trace` 호출은 1회**였다.
        이름이 없어 «떠오를 수가 없었다» — 이행 실패가 아니라 «지목» 이 빈 것이다.
        """
        _, out = self._stop(self._g(1), {})
        self.assertIn("doc-trace", out)

    def test_still_does_not_name_the_document(self):
        """🔴 `SR-28` 은 그대로다 — 주는 것은 «절차» 이지 «어느 문서» 가 아니다."""
        _, out = self._stop(self._g(1), {})
        self.assertIn("기계가 고르지 않는다", out)
        for verdict in ("이 문서를 고쳐라", "틀렸다", "누락됐다"):
            self.assertNotIn(verdict, out)

    def test_single_nondoc_edit_feeds_back(self):
        """🔴 2026-08-04 사용자 결정 — 코드 «한 건» 이면 발화한다.

        종전 값 3 에는 근거가 없었다. 43세션 실측: 문턱 1 → 20.6% · 3 → 6.7%.
        `exit 2` 여야 한다 — 도달이 `SR-31` 의 요구 «자체» 다.
        """
        rc, out = self._stop(H.classify(["/x/src/a.py"]), {})
        self.assertEqual(rc, 2)
        self.assertIn("[H3]", out)

    def test_at_threshold_feeds_back(self):
        """문턱 경계 — 상수를 어떤 값으로 바꿔도 그 자리에서는 발화해야 한다."""
        rc, out = self._stop(self._g(H.MIN_NONDOC_EDITS), {})
        self.assertEqual(rc, 2)
        self.assertIn("[H3]", out)

    def test_reentry_is_silent(self):
        """`stop_hook_active` — 무한루프를 막는다."""
        rc, out = self._stop(self._g(H.MIN_NONDOC_EDITS + 5), {"stop_hook_active": True})
        self.assertEqual(rc, 0)
        self.assertEqual(out, "")

    def test_docs_edited_does_not_silence(self):
        """🔴 2026-08-03 개정 — 「문서를 하나라도 고쳤으면 침묵」은 조건이 «아니다».

        `SDD` 를 고쳤다고 `Guide/install.md` 검토가 끝난 것은 아니다.
        """
        g = H.classify([f"/x/src/f{i}.py" for i in range(H.MIN_NONDOC_EDITS)]
                       + ["/x/documents/a.md"])
        self.assertEqual(self._stop(g, {})[0], 2)

    def test_upfront_line_is_added_only_when_missing(self):
        """앞 문서화 한 줄은 «세션 전체» 로 판정한다(SDD §3.3).

        🔴 2026-08-06 에 순서를 버렸다 — `code_first` 는 이제 **덧붙지 않는다.**
           종전 시험은 그것을 «위반» 으로 굳히고 있었다.
        """
        g = self._g(H.MIN_NONDOC_EDITS)
        none_at_all = ["/x/src/a.py", "/x/documents/plain.md"]
        code_first = ["/x/src/a.py", "/x/documents/p/work_plan.md"]
        plan_first = ["/x/documents/p/work_plan.md", "/x/src/a.py"]
        self.assertIn("WP-27", self._stop(g, {}, none_at_all)[1])
        self.assertNotIn("WP-27", self._stop(g, {}, code_first)[1])
        self.assertNotIn("WP-27", self._stop(g, {}, plan_first)[1])


class TestModeEnd(unittest.TestCase):
    """`H4` — 세션 종료 판정 조건 제시 (`SR-38` · 체계 §2.4 (2))."""

    def _end(self, g: dict, today: str = "2026-08-14") -> str:
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            H.mode_end(g, today=today)
        return buf.getvalue()

    def test_no_edit_is_silent(self):
        """아무것도 안 고친 세션에는 물을 것이 없다."""
        self.assertEqual(self._end(H.classify([])), "")

    def test_shows_both_columns(self):
        """🔴 2026-08-04 정정 — «두 열» 을 다 제시해야 한다.

        종전에는 「쓴다」 쪽만 옮겨 적어 *"미완료가 남았으니 무조건 써라"* 로 읽혔다.
        «미완료» 는 거의 늘 남으므로 왼쪽만 보면 handoff 가 «항상 필요» 해진다.
        """
        out = self._end(H.classify(["/x/src/a.py"]))
        self.assertIn("[쓴다]", out)
        self.assertIn("[안 쓴다]", out)
        self.assertIn("Project_Task", out)          # 오른쪽 열의 핵심 예외
        self.assertIn("오른쪽이 켜져 있으면", out)

    def test_new_handoff_short_circuits(self):
        """활성 파일을 썼으면 규격 확인만 안내한다.

        🔴 판정 근거가 «파일명 날짜» 에서 «어느 파일인가» 로 바뀌었다(v8.169) —
           활성 이름이 `session_handoff.md` 로 고정돼 날짜가 사라졌다.
        """
        out = self._end(H.classify(
            ["/x/documents/session_handoff/session_handoff.md"]))
        self.assertIn("새로 썼다", out)
        self.assertNotIn("[안 쓴다]", out)
        # 🔴 `session:` 키는 회수됐다(체계 `v8.169`) — 안내가 그 낱말을 규격으로 부르지 않는다(Q-483).
        self.assertNotIn("session·", out)

    def test_done_move_alone_gets_the_other_branch(self):
        """`done/` 로 치우기만 한 것은 «쓴 것» 이 아니다 — 갈래와 승격을 안내한다."""
        out = self._end(H.classify(
            ["/x/documents/session_handoff/done/2026-08-13_topic.md"]))
        self.assertIn("갱신했다", out)
        self.assertIn("승격", out)
        self.assertNotIn("[안 쓴다]", out)


if __name__ == "__main__":
    unittest.main()
