# -*- coding: utf-8 -*-
"""H7 — 폴더 신설 환기의 «이행» 을 되짚는다 (SR-41 · SDD §3.8).

🔴 여기서 재는 것은 «도달» 이 아니라 «이행» 이다.
   SR-40 의 환기는 이미 100% 도달하고 있었고, 실측 이행률이 38.5% 였다.

🔴 가장 중요한 시험은 `TestIndependentOfH3` 다 —
   폴더 신설은 «문서 작업» 이라 H3 의 문턱(문서 아닌 편집)을 영영 넘지 않는다.
   두 판정을 한 문턱에 묶으면 H7 이 발화할 일이 사라진다.
"""

from __future__ import annotations

import contextlib
import io
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from helpers import (hook_attachment_turn, new_dir_notice_turn, relayed_turn,
                     request_copy_turn, skill_turn, stop_feedback_turns,
                     tool_result_turn, user_turn, write_transcript)

import session_close_notice as H

REL = "documents/Works/new_thing/work_plan.md"


class _Base(unittest.TestCase):

    @contextlib.contextmanager
    def transcript(self, *entries):
        with TemporaryDirectory() as td:
            yield write_transcript(Path(td), *entries)

    def stop(self, tp: Path, n_other: int = 0, payload: dict | None = None):
        """mode_stop 을 돌려 (종료코드, stderr) 를 준다."""
        g = {"docs": [], "handoff": [], "other": [f"x{i}.py" for i in range(n_other)]}
        buf = io.StringIO()
        with contextlib.redirect_stderr(buf):
            rc = H.mode_stop(g, payload or {}, [], tp)
        return rc, buf.getvalue()


class TestUnfollowedPlacement(_Base):
    """판정 함수 자체."""

    def test_notice_without_skill_is_pending(self):
        with self.transcript(user_turn(), new_dir_notice_turn(REL)) as tp:
            self.assertEqual(H.unfollowed_placement(tp), [REL])

    def test_skill_after_notice_clears(self):
        with self.transcript(user_turn(), new_dir_notice_turn(REL), skill_turn()) as tp:
            self.assertEqual(H.unfollowed_placement(tp), [])

    def test_skill_before_notice_clears(self):
        """🔴 순서를 «버렸다» (2026-08-08 · 같은 날 두 번 고친 끝에).

        `doc-place` 가 *"판정 후 → 골격을 만든다"* 로 **판정을 먼저** 두므로,
        앞뒤를 따지면 **정석대로 한 경우를 벌한다.**
        """
        with self.transcript(user_turn(), skill_turn(), new_dir_notice_turn(REL)) as tp:
            self.assertEqual(H.unfollowed_placement(tp), [])

    def test_skill_in_previous_turn_also_clears(self):
        """🔴 «턴» 으로 좁히는 것도 안 된다 — skill 결과가 `type: user` 로 와서

        **스스로 턴 경계를 만든다.** 즉 skill 을 부르는 행위가 리셋을 유발했다.
        묻는 것은 *"이 세션에 밟았나"* 이지 *"언제 밟았나"* 가 아니다.
        """
        with self.transcript(user_turn(), skill_turn(),
                             user_turn("다른 일을 해줘"), new_dir_notice_turn(REL)) as tp:
            self.assertEqual(H.unfollowed_placement(tp), [])

    def test_other_skill_does_not_clear(self):
        with self.transcript(new_dir_notice_turn(REL),
                             skill_turn("ai-vv-dev:doc-verify")) as tp:
            self.assertEqual(H.unfollowed_placement(tp), [REL])

    def test_plain_new_doc_notice_is_ignored(self):
        """폴더 신설이 «아닌» 신설 문서는 대상이 아니다 — 넓히면 곧 무시된다(체계 §5.6.3)."""
        plain = tool_result_turn(f"[doc_check] {REL} — 새 문서다. **배치와 양식을 확인하라.**")
        with self.transcript(plain) as tp:
            self.assertEqual(H.unfollowed_placement(tp), [])

    def test_multiple_docs_all_listed(self):
        b = "documents/Works/other/work_task.md"
        with self.transcript(new_dir_notice_turn(REL), new_dir_notice_turn(b)) as tp:
            self.assertEqual(H.unfollowed_placement(tp), [REL, b])

    def test_one_folder_three_docs_one_call_is_silent(self):
        """작업 폴더의 문서 셋을 한꺼번에 써도 단위는 폴더 하나다(2026-11-27 · Q-530)."""
        docs = [f"documents/Works/new_thing/{n}.md" for n in ("work_plan", "work_task", "walkthrough")]
        with self.transcript(*[new_dir_notice_turn(d) for d in docs], skill_turn()) as tp:
            self.assertEqual(H.unfollowed_placement(tp), [])

    def test_two_folders_one_call_recalls_one(self):
        """폴더 둘 · 호출 하나 — 남는 하나(나중 것)를 되짚는다 · 낸 값은 그 폴더를 처음 알린 문서다."""
        b1, b2 = "documents/Works/second/work_plan.md", "documents/Works/second/work_task.md"
        with self.transcript(new_dir_notice_turn(REL), new_dir_notice_turn(b1),
                             new_dir_notice_turn(b2), skill_turn()) as tp:
            self.assertEqual(H.unfollowed_placement(tp), [b1])

    def test_subfolder_belongs_to_unit_folder(self):
        """`<F>/` 와 `<F>/feature_task/` 는 단위 하나 — 하위 폴더가 먼저 와도 윗폴더가 거둔다."""
        f = "documents/Implementation/U/F"
        phase, plan = f"{f}/feature_task/phase_01.md", f"{f}/feature_plan.md"
        with self.transcript(new_dir_notice_turn(phase), new_dir_notice_turn(plan)) as tp:
            self.assertEqual(H.unfollowed_placement(tp), [plan])
        with self.transcript(new_dir_notice_turn(plan), new_dir_notice_turn(phase), skill_turn()) as tp:
            self.assertEqual(H.unfollowed_placement(tp), [])

    def test_same_doc_not_duplicated(self):
        with self.transcript(new_dir_notice_turn(REL), new_dir_notice_turn(REL)) as tp:
            self.assertEqual(H.unfollowed_placement(tp), [REL])

    def test_missing_file(self):
        self.assertEqual(H.unfollowed_placement(Path("/does/not/exist.jsonl")), [])

    def test_real_attachment_format_is_caught(self):
        """🔴 실물 형식이다 — hook 출력은 `type: "attachment"` 이고 `user` 가 «아니다».

        2026-08-08 실전 확인에서 `t == "user"` 로 좁혔다가 **정탐을 죽였다.**
        합성 fixture 가 `tool_result` 형식만 흉내 내고 있어 시험은 전부 초록이었다.
        """
        with self.transcript(hook_attachment_turn(REL)) as tp:
            self.assertEqual(H.unfollowed_placement(tp), [REL])

    def test_real_attachment_cleared_by_skill(self):
        with self.transcript(hook_attachment_turn(REL), skill_turn()) as tp:
            self.assertEqual(H.unfollowed_placement(tp), [])

    def test_own_source_code_is_not_a_notice(self):
        """🔴 실전 확인(2026-08-08)에서 «실제로» 난 결함이다.

        이 hook 의 소스에 `f"[doc_check] {rel} — 새 문서다"` 가 있어,
        그 파일을 고친 세션에서 **「{rel}」이 문서 경로로 잡혔다.**
        합성 시험만으로는 안 나온다 — fixture 는 실물 형식을 흉내 낼 뿐
        «주변 소음»(우리가 읽고 쓴 소스 코드)을 담지 않기 때문이다.
        """
        code = {"type": "assistant", "message": {"role": "assistant", "content": [
            {"type": "tool_use", "name": "Write", "input": {
                "file_path": "hooks/doc_check_notice.py",
                "content": ('out.append("  🔴 이 폴더의 첫 문서다 — ...")\n'
                            'return [f"[doc_check] {rel} — 새 문서다."]')}}]}}
        with self.transcript(code) as tp:
            self.assertEqual(H.unfollowed_placement(tp), [])

    def test_quoted_mark_in_document_is_not_a_notice(self):
        """🔴 실동작에서 «네 번째로» 난 오탐이다 (2026-08-13).

        문서 본문에 그 문구를 **인용**했더니 `검사 W9` 가 그 줄을 뽑아 hook 출력에 실었고,
        같은 항목 안에 있던 **다른 문서**의 `[doc_check]` 알림과 짝지어졌다.
        실물 환기는 «줄 머리» 에 오고 인용은 문장 «중간» 에 온다 — 그것으로 가른다.
        """
        blob = (f"[doc_check] {REL} — 새 문서다. **배치와 양식을 확인하라.**\n"
                f"  · 어디에 둘까 — `doc-place`\n"
                f"[doc_check] {REL} — 방금 고친 문서에 손볼 것 1건\n"
                f"  [W9] {REL}:214 — 색 원이 줄 머리에 있다\n"
                '           🔴 **문자열 결합이 여기 있다.** `H7` 은 *"이 폴더의 첫 문서다"* 를\n')
        with self.transcript(tool_result_turn(blob)) as tp:
            self.assertEqual(H.unfollowed_placement(tp), [])

    def test_real_notice_beside_a_quote_still_fires(self):
        """🔴 좁힌 뒤에도 «정탐» 이 살아 있는지 본다 — 침묵 쪽으로 깨지면 최악이다."""
        blob = (f"[doc_check] {REL} — 새 문서다. **배치와 양식을 확인하라.**\n"
                "  🔴 이 폴더의 첫 문서다 — `doc-place` 로 검토 목록을 밟아야 한다(체계 §2.1).\n"
                '  (본문 인용: *"이 폴더의 첫 문서다"* 는 문장 중간이다)\n')
        with self.transcript(tool_result_turn(blob)) as tp:
            self.assertEqual(H.unfollowed_placement(tp), [REL])

    def test_nonexistent_path_is_ignored(self):
        """🔴 실동작에서 «세 번째로» 난 오탐이다 (2026-08-08).

        이 hook 을 «실행해 본» 출력이 실제 환기로 오인됐다.
        시험용 경로(`documents/Works/x/plan.md`)는 `.md` 로 끝나고 도구 결과로 오므로
        앞의 두 조건을 모두 통과한다. **실재 여부가 그것을 가르는 세 번째 축이다.**
        """
        turn = new_dir_notice_turn("documents/Works/does_not_exist/plan.md")
        turn["cwd"] = str(Path(__file__).resolve().parent.parent)
        with self.transcript(turn) as tp:
            self.assertEqual(H.unfollowed_placement(tp), [])

    def test_missing_cwd_is_permissive(self):
        """못 판정하면 «받는다» — 침묵보다 시끄러운 쪽이 안전하다(`SR-27`)."""
        with self.transcript(new_dir_notice_turn(REL)) as tp:      # cwd 없음
            self.assertEqual(H.unfollowed_placement(tp), [REL])

    def test_non_md_target_is_ignored(self):
        """`{rel}` 같은 placeholder 는 «경로» 가 아니다 — `.md` 로 끝나야 받는다."""
        junk = tool_result_turn("[doc_check] {rel} — 새 문서다.\n  🔴 이 폴더의 첫 문서다 — ...")
        with self.transcript(junk) as tp:
            self.assertEqual(H.unfollowed_placement(tp), [])

    def test_skill_mention_in_document_does_not_clear(self):
        """문서에 skill 이름을 «적는 것» 은 «부르는 것» 이 아니다.

        이 설계를 쓰는 세션이 곧 `doc-place` 를 문서에 적는 세션이다.
        """
        writing = {"type": "assistant", "message": {"role": "assistant", "content": [
            {"type": "tool_use", "name": "Write", "input": {
                "file_path": "documents/x.md",
                "content": "환기가 `ai-vv-dev:doc-place` 를 지목한다"}}]}}
        with self.transcript(new_dir_notice_turn(REL), writing) as tp:
            self.assertEqual(H.unfollowed_placement(tp), [REL])

    def test_oversized_reads_the_tail(self):
        """큰 기록도 «뒤쪽은» 본다 (2026-08-30 · Phase 150 에 뒤집혔다).

        🔴 종전 이름은 `test_oversized_is_skipped` 였고 빈 목록을 기대했다.
           그 동작이 «조용한 실패» 였다 — 60MB 를 넘는 세션에서 이 판정이 한 번도
           돌지 않았는데 건너뛴 사실조차 남지 않아 «통과» 와 구별되지 않았다.
           실측(2026-08-30): 세션 50개 중 1개(2%)가 그 상태였다.
        **세션을 늦추지 않는 몫은 이제 `TAIL_BYTES` 가 진다** — 읽는 양에 상한이 있다.
        """
        with self.transcript(new_dir_notice_turn(REL)) as tp:
            original, H.MAX_BYTES = H.MAX_BYTES, 1
            try:
                self.assertTrue(H.is_truncated(tp))          # 다 못 읽었음을 «알린다»
                self.assertEqual(H.unfollowed_placement(tp), [REL])   # 그래도 본다
            finally:
                H.MAX_BYTES = original


class TestNoRefire(_Base):
    """🔴 세션 범위 판정이라 stop_hook_active 로는 못 막는다 — 스스로 막아야 한다.

    🔴 여기 시험은 `H.H7_HEAD` 를 «참조하지 않는다». 참조하면 그 상수가 틀려도
       시험이 함께 틀려 통과한다 — 2026-08-08 뮤테이션이 실제로 그 구멍을 찾아냈다.
       대신 실물 출력을 «왕복» 시키고, 표지가 좁은지를 따로 잰다.
    """

    def _fire(self, *entries) -> str:
        """실제로 발화시켜 그 stderr 를 얻는다 — 리터럴을 베끼지 않는다."""
        with self.transcript(*entries) as tp:
            _, err = self.stop(tp)
        return err

    def test_own_output_clears(self):
        err = self._fire(new_dir_notice_turn(REL))
        self.assertIn("[H7:unfollowed_placement]", err)                      # 발화는 했다
        with self.transcript(new_dir_notice_turn(REL), *stop_feedback_turns(err)) as tp:
            self.assertEqual(H.unfollowed_placement(tp), [])

    def test_head_says_first_document_and_still_clears(self):
        """머리는 «폴더의 첫 문서» 로 말하고, 바꾼 머리로도 자기 출력으로 알아본다 (Q-401 · 2026-11-12).

        🔴 새 폴더가 없는 자리(하위 폴더만 있던 `Works/` 바로 아래 파일)에서도 이 판정이 선다 —
           «폴더를 새로 만들었다» 로 말하면 없는 폴더를 찾게 된다.
        """
        err = self._fire(new_dir_notice_turn(REL))
        self.assertIn("폴더의 첫 문서", err)
        self.assertNotIn("폴더를 새로 만들고", err)
        with self.transcript(new_dir_notice_turn(REL), *stop_feedback_turns(err)) as tp:
            self.assertEqual(H.unfollowed_placement(tp), [])

    def test_notice_after_own_output_fires_again(self):
        """이미 말한 «뒤» 새 폴더를 또 만들면 다시 말한다."""
        err = self._fire(new_dir_notice_turn(REL))
        b = "documents/Works/second/work_plan.md"
        with self.transcript(new_dir_notice_turn(REL), *stop_feedback_turns(err),
                             new_dir_notice_turn(b)) as tp:
            self.assertEqual(H.unfollowed_placement(tp), [b])

    def test_mere_mention_does_not_clear(self):
        """🔴 표지가 짧으면 «언급» 이 «해소» 로 오인된다.

        이 문서를 쓰는 세션이 곧 `H7` 을 글로 언급하는 세션이다 —
        표지가 `[H7]` 처럼 짧으면 그 언급만으로 판정이 꺼진다.
        """
        mention = user_turn("[H7] 이 뭐야? H7 판정을 설명해줘")
        with self.transcript(new_dir_notice_turn(REL), mention) as tp:
            self.assertEqual(H.unfollowed_placement(tp), [REL])


class TestNewFolderAfterOwnNotice(_Base):
    """한 번 되짚은 뒤에 연 폴더가 앞 호출 · 답한 호출로 면제되지 않는다 (2026-12-19 · Mac 회차 지적 F3).

    차례마다 «무엇이 되짚이나» 를 적는다. 실재하는 문서는 `A2` · `B` · `C2` 뿐이고
    `GONE` 은 알린 뒤 지운 문서, `FAKE` 는 시험 출력에만 있는 경로다.
    """
    W = "documents/Works/"
    A2, B, C2 = W + "a2/plan.md", W + "b/plan.md", W + "c2/plan.md"
    GONE, FAKE = W + "gone/plan.md", W + "fake/plan.md"

    def setUp(self):
        td = TemporaryDirectory()
        self.addCleanup(td.cleanup)
        self.root = Path(td.name)
        for rel in (self.A2, self.B, self.C2):
            (self.root / rel).parent.mkdir(parents=True)
            (self.root / rel).write_text("x", encoding="utf-8")
        # 자기 출력은 실제로 내 보고 쓴다 — 리터럴을 베끼지 않는다
        with self.transcript(new_dir_notice_turn(REL)) as tp:
            self.own = self.stop(tp)[1]
        self.said = stop_feedback_turns(self.own)

    def note(self, rel: str) -> dict:
        return {**hook_attachment_turn(rel), "cwd": str(self.root)}

    def output(self, rel: str) -> dict:
        return {**new_dir_notice_turn(rel), "cwd": str(self.root)}

    def check(self, want: list[str], *entries: dict):
        with self.transcript(*entries) as tp:
            self.assertEqual(H.unfollowed_placement(tp), want)

    # ── Mac 시험 세션의 실제 차례 ────────────────────────────────────
    def mac_run(self, *after_answer: dict) -> tuple[list[dict], list[str]]:
        docs = [self.W + "running_checks_guide/work_plan.md",
                "documents/Guide/running_checks.md", "documents/Project_Task/completed_001_030.md"]
        for rel in (*docs, self.W + "round_test/work_plan.md"):
            (self.root / rel).parent.mkdir(parents=True, exist_ok=True)
            (self.root / rel).write_text("x", encoding="utf-8")
        first = [user_turn(), self.note(docs[0]), skill_turn(), self.note(docs[1]), self.note(docs[2])]
        with self.transcript(*first) as tp:
            self.assertEqual(H.unfollowed_placement(tp), docs[1:])      # 첫 되짚기 — 뒤의 둘
            said = stop_feedback_turns(self.stop(tp)[1])
        return [*first, *said, skill_turn(), *after_answer], [self.W + "round_test/work_plan.md"]

    def test_mac_sequence_recalls_the_later_folder(self):
        run, later = self.mac_run()
        self.check([], *run)                                            # 그 말에 답한 뒤 — 조용하다
        run += [user_turn("확인"), user_turn("계속")]
        self.check([], *run)                                            # 새 폴더 없는 턴 둘
        self.check(later, *run, user_turn("새 작업"), self.note(later[0]))

    def test_mac_sequence_with_request_copies(self):
        """요청 사본이 앞의 환기와 자기 출력을 다시 담아도 이미 말한 폴더가 돌아오지 않는다."""
        run, later = self.mac_run()
        copy = request_copy_turn(*run)
        self.check([], *run, copy, user_turn("확인"), copy)
        self.check(later, *run, copy, user_turn("새 작업"), self.note(later[0]), copy)

    # ── 되짚어야 하는 차례 ───────────────────────────────────────────
    def test_recalls_the_later_folder(self):
        call, turn = skill_turn(), user_turn("다음")
        cases = {
            "앞 호출이 남아 있다": (self.note(self.A2), call, self.note(self.C2), *self.said, turn, self.note(self.B)),
            "답한 호출이 있다": (self.note(self.A2), *self.said, call, turn, self.note(self.B)),
            "답하지 않았다": (self.note(self.A2), *self.said, turn, self.note(self.B)),
            "되먹임 줄이 답한 뒤 되풀이된다": (self.note(self.A2), *self.said, call, turn, *self.said, self.note(self.B)),
            "알린 뒤 첫 폴더를 지웠다": (self.note(self.GONE), *self.said, call, turn, self.note(self.B)),
        }
        for name, entries in cases.items():
            with self.subTest(name):
                self.check([self.B], *entries)

    # ── 조용해야 하는 차례 ───────────────────────────────────────────
    def test_followed_procedure_stays_silent(self):
        call, turn = skill_turn(), user_turn("다음")
        quoted = tool_result_turn(self.own)
        pasted = {"type": "attachment", "attachment": {"content": self.own}}
        cases = {
            "시험 출력의 가짜 경로 · 문구 인용 · 호출": (self.output(self.FAKE), quoted, call, self.note(self.B)),
            "지운 폴더 · 문구 인용 · 호출": (self.note(self.GONE), quoted, call, self.note(self.B)),
            "지운 폴더 · 첨부 인용 · 호출": (self.note(self.GONE), turn, pasted, turn, call, self.note(self.B)),
            "남은 호출 · 첨부 인용": (self.note(self.GONE), call, turn, pasted, self.note(self.B)),
            "되먹임이 되풀이된 뒤 정석": (self.note(self.A2), *self.said, call, turn, *self.said, call, self.note(self.B)),
            "다른 세션의 메시지가 문구를 인용": (self.note(self.A2), call, relayed_turn("peer", self.own), call,
                                     self.note(self.B)),
            "부모 세션의 새 지시 뒤 정석": (self.note(self.A2), *self.said, relayed_turn("coordinator"), call,
                                  self.note(self.B)),
            "다른 세션의 새 지시 뒤 정석": (self.note(self.A2), *self.said, relayed_turn("peer"), call,
                                  self.note(self.B)),
            "지운 폴더 뒤 새 폴더도 정석": (self.note(self.GONE), *self.said, call, turn, call, self.note(self.B)),
            "시험 출력의 가짜 경로 · 호출": (self.output(self.FAKE), call, self.note(self.B)),
            "부르기 전에 지운 탐침 · 호출": (self.note(self.GONE), turn, call, self.note(self.B)),
            "지운 폴더뿐이다": (self.note(self.GONE),),
            "다음 차례의 정석 호출": (self.note(self.A2), *self.said, turn, call, self.note(self.B)),
        }
        for name, entries in cases.items():
            with self.subTest(name):
                self.check([], *entries)

    def test_call_for_a_removed_folder_still_covers_the_next(self):
        """아는 한계 — 부른 뒤 지운 폴더의 호출은 남아 다음 폴더 하나를 넘긴다(설계 «판정»)."""
        self.check([], self.note(self.GONE), skill_turn(), user_turn("다음"), self.note(self.B))


class TestIndependentOfH3(_Base):
    """🔴 이 시험이 이 Phase 의 핵심이다.

    2026-08-08 세션이 실패한 방식 그대로다 — 문서만 고쳐 H3 이 한 번도 안 떴고,
    그 사이 환기를 건너뛴 것을 아무도 짚지 않았다.
    """

    def test_fires_when_only_docs_edited(self):
        with self.transcript(new_dir_notice_turn(REL)) as tp:
            rc, err = self.stop(tp, n_other=0)          # H3 문턱 미만
        self.assertEqual(rc, 2)
        self.assertIn("[H7:unfollowed_placement]", err)
        self.assertNotIn("[H3]", err)

    def test_both_can_fire(self):
        with self.transcript(new_dir_notice_turn(REL)) as tp:
            rc, err = self.stop(tp, n_other=3)
        self.assertEqual(rc, 2)
        self.assertIn("[H3]", err)
        self.assertIn("[H7:unfollowed_placement]", err)

    def test_silent_when_neither(self):
        with self.transcript(user_turn()) as tp:
            rc, err = self.stop(tp, n_other=0)
        self.assertEqual(rc, 0)
        self.assertEqual(err, "")

    def test_stop_hook_active_silences_both(self):
        with self.transcript(new_dir_notice_turn(REL)) as tp:
            rc, err = self.stop(tp, n_other=3, payload={"stop_hook_active": True})
        self.assertEqual(rc, 0)
        self.assertEqual(err, "")

    def test_no_transcript_keeps_h3(self):
        """transcript 를 안 넘겨도 H3 는 종전대로 돈다 — 호출부 호환."""
        g = {"docs": [], "handoff": [], "other": ["a.py"]}
        buf = io.StringIO()
        with contextlib.redirect_stderr(buf):
            rc = H.mode_stop(g, {}, [])
        self.assertEqual(rc, 2)
        self.assertIn("[H3]", buf.getvalue())


class TestMessage(_Base):
    """문구 — 결론이 아니라 «밟았는가» 를 묻는다(SR-28 을 넘지 않는다)."""

    def test_mentions_path_and_is_not_a_verdict(self):
        with self.transcript(new_dir_notice_turn(REL)) as tp:
            _, err = self.stop(tp)
        self.assertIn(REL, err)
        self.assertIn("밟았는가", err)
        self.assertIn("체계 §2.1", err)

    def test_truncates_long_list(self):
        turns = [new_dir_notice_turn(f"documents/Works/w{i}/plan.md") for i in range(5)]
        with self.transcript(*turns) as tp:
            _, err = self.stop(tp)
        self.assertIn("외", err)


if __name__ == "__main__":
    unittest.main()
