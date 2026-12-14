# -*- coding: utf-8 -*-
"""hook `H10` 껍데기 — 무엇을 고르고 무엇을 안 부르나 (2026-08-25).

🔴 이 시험이 지키는 것 셋.

  스위치가 없다 — «부를 것이 설정되어 있으면» 돈다([SR-44]).
  🔴 켜고 끄는 값을 두면 꺼 둔 채로 굳어 「매 문서마다」가 무너진다(2026-08-25 정정).
  설정이 없는데 사슬을 고쳤으면 «조용히» 넘어가지 않는다 — 그 사실을 알린다([SR-45]).

  사슬만 — `Works/`·`scripts/` 를 고쳤다고 부르지 않는다. 층은 «경로» 가 정한다.

  막지 않는다 — 되먹일 뿐 실행을 멈추지 않는다([SR-27]).
  막으면 곧 우회되고, 우회가 굳으면 켜 두어도 돌지 않는 장치가 된다.
"""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

import helpers  # noqa: F401 — `hooks/` 를 sys.path 에 넣는다

import surface_check_notice as H
import message_assert as MA  # noqa: E402 — `tests/` 는 helpers 와 같은 자리다


# Windows 경로의 역슬래시 — 잘못된 escape 라 JSON 이 깨진다.
# 사용자가 실제로 이 형태를 넣었고, 옛 코드가 그것을 «설정 없음» 으로 삼켰다.
BROKEN = r'{"cmd": "C:\Users\tester\AppData\Local\agy\bin\agy.exe"}'


class TestConfigGate(unittest.TestCase):
    def test_gate_is_cmd_not_a_switch(self):
        """🔴 «켜고 끄는 값» 을 읽지 않는다 — 조건은 `cmd` 하나다."""
        src = (Path(H.__file__)).read_text(encoding="utf-8")
        self.assertNotIn('get("enabled")', src)
        self.assertIn('get("cmd")', src)

    def test_no_config_has_no_cmd(self):
        # 🔴 저장소 «밖» 의 빈 자리로 잰다 — 저장소 안이면 품은 저장소의 설정을 물려받는다(DD-RM-77 · 2026-11-14).
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            self.assertIsNone(H.load_config(Path(d) / "nonexistent-root-for-test").get("cmd"))

    def test_broken_config_raises(self):
        """🔴 깨진 설정을 «없음» 과 같게 다루지 않는다 (2026-08-25).

        삼키면 사용자는 «켰다» 고 믿는데 장치는 안 돈다 — 이 장치가 막으려는
        바로 그 «조용한 실패» 다. 위 `BROKEN` 이 실제로 그 경로를 지나갔다.
        """
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)
            (p / H.CONFIG).write_text(BROKEN, encoding="utf-8")
            with self.assertRaises(ValueError):
                H.load_config(p)

class TestChainFilter(unittest.TestCase):
    """`changed_chain_docs` 가 무엇을 거르나 — 경로 판정을 그대로 쓴다."""

    def test_chain_prefixes(self):
        """표면 검토 대상 넷 — `MRS` 는 체계 v8.264 에 더했다."""
        self.assertEqual(H.CHAIN, ("documents/MRS/", "documents/OCD/", "documents/SyRS/", "documents/SDD/"))

    def test_hook_and_checker_agree(self):
        """hook 의 경로와 검사기의 층 표가 갈리면 한쪽만 깨운다 — 같은 넷이어야 한다."""
        import check_surface
        self.assertEqual(set(H.CHAIN), {f"documents/{d}/" for d in check_surface.LAYER_DIR.values()})

    def test_non_chain_paths_excluded(self):
        for rel in ("documents/Works/x/work_task.md", "scripts/check_docs.py",
                    "documents/Integration_Test/Integration_Test.md",
                    "documents/documentation_system/04_format.md"):
            self.assertFalse(any(rel.startswith(c) for c in H.CHAIN), rel)

    def test_chain_paths_included(self):
        for rel in ("documents/OCD/000_OCD_ai_agent_skills.md", "documents/SyRS/000_SyRS_ai_agent_skills.md",
                    "documents/SDD/rule_monitoring/02_overview.md"):
            self.assertTrue(any(rel.startswith(c) for c in H.CHAIN), rel)


class TestRenamedPathIsRead(unittest.TestCase):
    """🔴 개명은 `R  옛 -> 새` 로 온다 — «간 자리» 를 봐야 한다 (2026-09-03 실사고).

    통째로 쓰면 그 문자열이 경로가 되어 검사기가 `OSError` 로 죽고,
    hook 은 «검토 없이 지나갔다» 만 남긴다 — 설정을 둔 사용자에게는
    「통과」와 구별되지 않는다([SR-45]).
    """

    def _docs(self, porcelain: str) -> list[str]:
        from unittest import mock
        done = subprocess.CompletedProcess([], 0, stdout=porcelain, stderr="")
        with mock.patch.object(H.subprocess, "run", return_value=done), mock.patch.object(H, "run_checker", return_value=done):
            return H.changed_chain_docs(Path("."))

    def test_rename_yields_the_destination(self):
        got = self._docs("R  documents/SDD/SDD_Deploy.md -> "
                          "documents/SDD/SDD_deploy.md")
        self.assertEqual(got, ["documents/SDD/SDD_deploy.md"])

    def test_plain_modification_is_unchanged(self):
        self.assertEqual(self._docs(" M documents/SDD/000_SDD_ai_agent_skills.md"),
                         ["documents/SDD/000_SDD_ai_agent_skills.md"])

    def test_rename_out_of_the_chain_is_still_excluded(self):
        """«간 자리» 로 판정한다 — 사슬 밖으로 옮겼으면 안 부른다."""
        self.assertEqual(
            self._docs("R  documents/SDD/x.md -> documents/Works/x/x.md"), [])

class TestCheckerFailureIsSaid(unittest.TestCase):
    """🔴 검사기의 «비정상 종료» 를 삼키지 않는다 (Phase 20 · 2026-09-01).

    종전에는 `stdout` 만 읽어, 검사기가 예외로 죽으면 hook 이 **아무 말도 안 했다** —
    설정을 둔 사용자에게는 「검토를 통과했다」와 구별되지 않는다([SR-45]).
    실제로 그 갈래가 있었다 — `skills/` 가 없는 저장소에서 `FileNotFoundError` 다.
    """

    REL = "documents/SDD/000_SDD_ai_agent_skills.md"

    def _run(self, returncode: int, stdout: str, stderr: str):
        import io, subprocess
        from contextlib import redirect_stderr
        from unittest import mock

        done = subprocess.CompletedProcess([], returncode, stdout, stderr)
        buf = io.StringIO()
        # 🔴 멈춤 열쇠는 «없음» 으로 묶는다 — 이 시험은 검토자 갈래를 재고, 이 저장소는 매 턴 검토를 멈췄다(Q-600)
        with mock.patch.object(H, "load_config", return_value={"cmd": "x"}), \
             mock.patch.object(H, "pause_state", return_value=("", "")), \
             mock.patch.object(H, "changed_chain_docs", return_value=[self.REL]), \
             mock.patch.object(H.subprocess, "run", return_value=done), mock.patch.object(H, "run_checker", return_value=done), \
             redirect_stderr(buf):
            rc = H.main()
        return rc, buf.getvalue()

    def test_nonzero_exit_is_reported(self):
        rc, said = self._run(1, "", "Traceback…\nFileNotFoundError: SKILL.md")
        self.assertEqual(rc, 2)                     # 되먹인다 — 막지 않는다([SR-27])
        self.assertTrue(MA.has_parts(said, "H10.checker_failed"), said)
        self.assertIn("FileNotFoundError", said)    # 까닭이 따라온다

    def test_clean_run_is_quiet(self):
        rc, said = self._run(0, "[표면] 새로 볼 줄이 없다 — 건너뛴다 (x)\n", "")
        self.assertEqual(rc, 0)
        self.assertEqual(said, "")


class TestSessionAttribution(unittest.TestCase):
    """🔴 «거르지» 않고 «표시» 한다 (Phase 21 · [SR-74] · [ADR-0027]).

    작업 트리는 세션끼리 공유라 `git status` 에 **다른 세션의 변경이 섞인다**.
    2026-09-01 에 아무것도 고치지 않은 세션이 남의 지적을 받았다.

    🔴 **검사 대상은 줄지 않는다** — 거르면 남이 고친 사슬 문서가 검토를 안 받는다.
    🔴 **«못 알아냈다» 를 «남의 것» 으로 단정하지 않는다** — 거짓 귀속은 무표기보다 나쁘다.
    """

    REL = "documents/SDD/000_SDD_ai_agent_skills.md"
    MARK = MA.rendered("H10.foreign")

    def _run(self, tmp, edited):
        """`edited` 가 `None` 이면 기록을 주지 않는다 — 판정할 수 없는 회차다."""
        import io
        import json
        import subprocess
        from contextlib import redirect_stderr
        from unittest import mock

        root = Path(tmp)
        (root / ".doccheck.json").write_text("{}\n", encoding="utf-8")   # 문서 체계 표지 — 없으면 hook 이 침묵한다(DD-RM-68)
        payload = {}
        if edited is not None:
            tp = root / "t.jsonl"
            rows = [json.dumps({"type": "assistant", "message": {"content": [
                {"type": "tool_use", "name": "Edit",
                 "input": {"file_path": str(root / e)}}]}}) for e in edited]
            tp.write_bytes(chr(10).join(rows).encode("utf-8"))
            payload = {"transcript_path": str(tp)}

        done = subprocess.CompletedProcess([], 0, "[표면] 지적 1", "")
        buf = io.StringIO()
        with mock.patch.object(H.sys, "stdin", io.StringIO(json.dumps(payload))),              mock.patch.object(H, "find_root", return_value=root),              mock.patch.object(H, "load_config", return_value={"cmd": "x"}),              mock.patch.object(H, "changed_chain_docs", return_value=[self.REL]),              mock.patch.object(H.subprocess, "run", return_value=done), mock.patch.object(H, "run_checker", return_value=done),              redirect_stderr(buf):
            H.main()
        return buf.getvalue()

    def test_foreign_edit_is_marked(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            said = self._run(d, edited=["documents/SyRS/000_SyRS_ai_agent_skills.md"])
        self.assertIn(self.MARK, said)

    def test_own_edit_is_not_marked(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            said = self._run(d, edited=[self.REL])
        self.assertNotIn(self.MARK, said)

    def test_unknown_session_is_not_marked(self):
        """🔴 기록이 없으면 «남의 것» 이 아니라 «모른다» 다."""
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            said = self._run(d, edited=None)
        self.assertNotIn(self.MARK, said)

    def test_nothing_is_filtered_out(self):
        """🔴 표시가 붙어도 검사 «대상» 에서 빠지지 않는다 ([ADR-0027])."""
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            said = self._run(d, edited=["documents/SyRS/000_SyRS_ai_agent_skills.md"])
        self.assertIn("지적 1", said)

    def test_skip_line_with_notes_does_not_block(self):
        """🔴 «건너뛴다» 줄에 붙인 말은 Stop 을 막지 않는다 (`Q-369` · 2026-11-07).

        따로 찍으면 파일이 미커밋인 동안 사람 턴마다 턴이 하나씩 는다.
        """
        import io
        import json
        import subprocess
        import tempfile
        from contextlib import redirect_stderr
        from unittest import mock

        line = (f"[표면] 새로 볼 줄이 없다 — 건너뛴다 ({self.REL})"
                " · 앞서 지적한 줄 2 이 그대로다 · 지운 줄 1 은 표면 검토가 안 본다")
        done = subprocess.CompletedProcess([], 0, line, "")
        buf = io.StringIO()
        with tempfile.TemporaryDirectory() as d, \
                mock.patch.object(H.sys, "stdin", io.StringIO(json.dumps({}))), \
                mock.patch.object(H, "load_config", return_value={"cmd": "x"}), \
                mock.patch.object(H, "changed_chain_docs", return_value=[self.REL]), \
                mock.patch.object(H.subprocess, "run", return_value=done), mock.patch.object(H, "run_checker", return_value=done), \
                redirect_stderr(buf):
            with mock.patch.object(H, "find_root", return_value=Path(d)):
                rc = H.main()
        self.assertEqual(rc, 0)
        self.assertEqual(buf.getvalue(), "")


class TestShellEditsDefeatAttribution(unittest.TestCase):
    """🔴 «편집 도구» 만으로는 이 세션의 편집을 다 못 본다 (Phase 22 · 2026-09-01).

    실측 2026-08-04 — 문서 94개가 바뀐 날 편집 도구 집합이 본 것은 **8개** 였다.
    [SR-74] 첫 회차에 실제로 자기 편집 셋에 «남의 것» 이라는 표가 붙었다.
    그래서 쉘로 고쳤을 «수 있으면» 판정을 포기한다 — 어느 파일인지는 묻지 않는다([SR-28]).
    """

    def test_write_shapes_are_caught(self):
        for cmd in ("python - <<PYEOF", "sed -i s/a/b/ f.md", "echo hi > f.md",
                    "Set-Content f.md", "git checkout -- f.md"):
            self.assertTrue(H.SHELL_WRITE.search(cmd), cmd)

    def test_read_only_shapes_are_not_caught(self):
        """🔴 읽기만 하는 회차까지 포기하면 표시가 «죽는다» — 값이 사라진다."""
        for cmd in ("cat foo.md", "grep -n x f.py", "git status --porcelain",
                    "wc -l < f.md", "git log -1"):
            self.assertFalse(H.SHELL_WRITE.search(cmd), cmd)

    def _transcript(self, tmp, cmd):
        import json
        tp = Path(tmp) / "t.jsonl"
        row = json.dumps({"type": "assistant", "message": {"content": [
            {"type": "tool_use", "name": "Bash", "input": {"command": cmd}}]}})
        tp.write_bytes(row.encode("utf-8"))
        return tp

    def test_shell_write_gives_up_attribution(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            tp = self._transcript(d, "python - <<PYEOF")
            self.assertIsNone(H.session_edits({"transcript_path": str(tp)}))

    def test_read_only_session_keeps_attribution(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            tp = self._transcript(d, "cat foo.md")
            self.assertEqual(H.session_edits({"transcript_path": str(tp)}), set())


class TestCoordinatorSeenLines(unittest.TestCase):
    """🔴 조정자 AI 세션이면 검토는 돌리고 «본 줄» 은 남기지 않는다 ([DD-RM-24] · [SR-44]).

    2026-10-29 실측 — 저장소 안에 들어간 조정자 AI 세션이 찍은 줄을 작업자 AI 세션의 검토가 건너뛰었다.
    🔴 **검토 대상은 줄지 않는다** — `--defer-state` 는 저장만 건너뛴다.
    🔴 **호출을 못 찾으면 종전과 똑같다** — 그것이 이 기능이 해를 내지 않는 조건이다.
    """

    REL = "documents/SDD/000_SDD_ai_agent_skills.md"
    FLAG = "--defer-state"
    SLASH = ("<command-message>ai-vv-dev:doc-coordinate</command-message>\n"
             "<command-name>/ai-vv-dev:doc-coordinate</command-name>\n"
             "<command-args>지시</command-args>")
    ASKED = "[표면] x — 물음 2 · 지적 0\n[표면:물었다] documents/SDD/000_SDD_ai_agent_skills.md\n"

    @staticmethod
    def _tool(name, **inp):
        return {"type": "assistant", "message": {"content": [
            {"type": "tool_use", "name": name, "input": inp}]}}

    @staticmethod
    def _user(text):
        return {"type": "user", "message": {"content": text}}

    def _run(self, tmp, rows, stdout=None):
        """`rows` 가 `None` 이면 기록을 주지 않는다. 검사기에 준 인자와 되먹임 · 종료값을 돌려준다."""
        import io
        import json
        from contextlib import redirect_stderr
        from unittest import mock

        root = Path(tmp)
        (root / ".doccheck.json").write_text("{}\n", encoding="utf-8")   # 문서 체계 표지 — 없으면 hook 이 침묵한다(DD-RM-68)
        payload = {}
        if rows is not None:
            tp = root / "t.jsonl"
            tp.write_bytes(chr(10).join(json.dumps(r) for r in rows).encode("utf-8"))
            payload = {"transcript_path": str(tp)}
        done = subprocess.CompletedProcess([], 0, self.ASKED if stdout is None else stdout, "")
        buf = io.StringIO()
        with mock.patch.object(H.sys, "stdin", io.StringIO(json.dumps(payload))), \
             mock.patch.object(H, "find_root", return_value=root), \
             mock.patch.object(H, "load_config", return_value={"cmd": "x"}), \
             mock.patch.object(H, "changed_chain_docs", return_value=[self.REL]), \
             mock.patch.object(H.subprocess, "run", return_value=done), mock.patch.object(H, "run_checker", return_value=done) as run, \
             redirect_stderr(buf):
            rc = H.main()
        return run.call_args.args[0], buf.getvalue(), rc

    def _in_tmp(self, rows, **kw):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            return self._run(d, rows, **kw)

    def assert_held(self, got):
        args, said, rc = got
        self.assertIn(self.FLAG, args)
        self.assertIn(MA.rendered("H10.leave_repo"), said)
        self.assertEqual(said.count(MA.rendered("H10.leave_repo")), 1)
        self.assertIn("물음 2", said)              # 🔴 검토는 그대로 돌았고 결과도 간다
        self.assertEqual(rc, 2)

    def assert_as_before(self, got):
        args, said, _ = got
        self.assertNotIn(self.FLAG, args)
        self.assertNotIn(MA.rendered("H10.leave_repo"), said)

    def test_skill_tool_call_holds(self):
        for name in ("ai-vv-dev:doc-coordinate", "doc-coordinate"):
            with self.subTest(name):
                self.assert_held(self._in_tmp([self._tool("Skill", skill=name)]))

    def test_slash_command_only_holds(self):
        """🔴 슬래시 명령뿐인 세션 둘이 있다 — 저장소 안에서 끝난 턴의 29%(2026-11-06 실측)."""
        self.assert_held(self._in_tmp([self._user(self.SLASH)]))

    def test_other_skill_args_are_not_a_call(self):
        """🔴 `doc-place` 인자에 그 이름이 든 일하는 세션이 실제로 있다(2026-11-06 실측)."""
        rows = [self._tool("Skill", skill="ai-vv-dev:doc-place",
                           args="skills/doc-coordinate/SKILL.md 를 어디에 두나")]
        self.assert_as_before(self._in_tmp(rows))

    def test_name_in_text_is_not_a_call(self):
        """이 코드를 읽는 세션 — 그 이름이 도구 결과 · 답변 · 인용으로만 있다."""
        cases = {
            "도구 결과": {"type": "user", "message": {"content": [
                {"type": "tool_result", "content": self.SLASH}]}},
            "답변 본문": {"type": "assistant", "message": {"content": [
                {"type": "text", "text": self.SLASH}]}},
            "읽기 도구": self._tool("Read", file_path="skills/doc-coordinate/SKILL.md"),
            "사람이 인용": self._user("이 표지를 보라: " + self.SLASH),
        }
        for label, row in cases.items():
            with self.subTest(label):
                self.assert_as_before(self._in_tmp([row]))

    def test_own_edit_keeps_seen_lines(self):
        """그 세션이 편집 도구로 고친 문서는 그대로 찍는다."""
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            own = str(Path(d) / self.REL)
            got = self._run(d, [self._tool("Skill", skill="doc-coordinate"),
                                self._tool("Edit", file_path=own)])
        self.assert_as_before(got)

    def test_shell_write_still_holds(self):
        """🔴 표지 세션 여덟 모두 쉘 쓰기 꼴이 있다 — `session_edits()` 로는 이 기능이 안 돈다."""
        rows = [self._tool("Skill", skill="doc-coordinate"),
                self._tool("Bash", command="python - <<PYEOF")]
        self.assert_held(self._in_tmp(rows))

    def test_no_marker_is_as_before(self):
        self.assert_as_before(self._in_tmp([self._tool("Read", file_path="a.md")]))

    def test_no_transcript_is_as_before(self):
        self.assert_as_before(self._in_tmp(None))

    def test_marker_outside_tail_is_as_before(self):
        """큰 기록은 뒤만 읽는다 — 호출을 놓치면 종전대로 찍는다."""
        from unittest import mock
        import session_close_notice as closer
        rows = [self._tool("Skill", skill="doc-coordinate")]
        rows += [self._tool("Read", file_path=f"{i}.md") for i in range(40)]
        with mock.patch.object(closer, "MAX_BYTES", 600), mock.patch.object(closer, "TAIL_BYTES", 300):
            self.assert_as_before(self._in_tmp(rows))

    def test_skipped_round_stays_quiet(self):
        """새로 볼 줄이 없으면 찍히는 것도 없다 — 되먹임도 없다."""
        args, said, rc = self._in_tmp([self._tool("Skill", skill="doc-coordinate")],
                                      stdout="[표면] 새로 볼 줄이 없다 — 건너뛴다 (x)\n")
        self.assertIn(self.FLAG, args)
        self.assertEqual((said, rc), ("", 0))

    def test_state_mark_does_not_leak(self):
        _, said, _ = self._in_tmp([self._tool("Skill", skill="doc-coordinate")])
        self.assertNotIn("[표면:물었다]", said)    # 🔴 값을 박는다 — 상수를 바꿔도 잡히게

    def test_state_mark_matches_checker(self):
        """두 파일의 문자열 결합 — 갈리면 표지 줄이 사람에게 샌다."""
        import check_surface
        self.assertEqual(H.STATE_MARK, check_surface.STATE_MARK)


class TestCoordinatorEndToEnd(unittest.TestCase):
    """합성 인자 시험이 못 보는 연결 — 임시 저장소 · 가짜 검토자 · 실제 hook 프로세스."""

    REL = "documents/OCD/000_OCD_x.md"
    BODY = "---\ntype: ocd\nupdated: 2026-11-07\nstatus: draft\n---\n\n# 운용\n\n새 줄 하나.\n"

    def _run_hook(self, d, rows):
        import json
        import os
        import sys

        tmp = Path(d)
        root = tmp / "repo"
        (root / "documents" / "OCD").mkdir(parents=True)
        (root / ".doccheck.json").write_text("{}\n", encoding="utf-8")   # 문서 체계 표지(DD-RM-68)
        (root / self.REL).write_text(self.BODY, encoding="utf-8")
        subprocess.run(["git", "init", "-q", str(root)], check=True)
        subprocess.run(["git", "-C", str(root), "add", self.REL], check=True)
        fake = tmp / "fake_reviewer.py"
        fake.write_text("import sys\nsys.stdin.read()\nprint('O1: No')\n", encoding="utf-8")
        if " " in sys.executable or " " in str(fake):   # 설정 값은 공백으로 나뉜다
            self.skipTest("경로에 공백이 있다")
        (root / H.CONFIG).write_text(json.dumps({"cmd": f"{sys.executable} {fake}"}), encoding="utf-8")
        tp = tmp / "t.jsonl"
        tp.write_bytes(chr(10).join(json.dumps(r) for r in rows).encode("utf-8"))
        env = {**os.environ, "AGENT_HARNESS": "claude", "PYTHONIOENCODING": "utf-8", "PYTHONUTF8": "1"}
        env.pop("ANTIGRAVITY_CONVERSATION_ID", None)
        r = subprocess.run([sys.executable, H.__file__], capture_output=True, text=True, encoding="utf-8",
                           input=json.dumps({"cwd": str(root), "transcript_path": str(tp)}), env=env,
                           timeout=60)
        return r, (root / "documents" / ".surface_state.json").exists()

    def test_coordinator_leaves_no_state(self):
        import tempfile
        rows = [{"type": "assistant", "message": {"content": [
            {"type": "tool_use", "name": "Skill", "input": {"skill": "ai-vv-dev:doc-coordinate"}}]}}]
        with tempfile.TemporaryDirectory() as d:
            r, state = self._run_hook(d, rows)
        self.assertFalse(state)
        self.assertEqual(r.returncode, 2)
        self.assertIn(MA.rendered("H10.leave_repo"), r.stderr)
        self.assertIn("[표면] ", r.stderr)
        self.assertNotIn(H.STATE_MARK, r.stderr)

    def test_other_session_leaves_state(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            r, state = self._run_hook(d, [{"type": "assistant", "message": {"content": []}}])
        self.assertTrue(state)
        self.assertEqual(r.returncode, 2)
        self.assertNotIn(MA.rendered("H10.leave_repo"), r.stderr)


class TestNoReviewerIsKept(unittest.TestCase):
    """검토자 명령이 없는 hook 회차도 «돌지 못한 회차» 로 남는다 (Q-480 `B60` · 2026-11-19).

    🔴 종전에는 hook 이 검사기를 부르지 않고 사람에게만 말해 기록 행이 없었다 —
       직접 부른 회차만 «설정 없음» 행을 남겼다([DD-RM-17] «돌지 못한 회차를 남긴다»).
    """

    DOCS = ["documents/SDD/a.md", "documents/SyRS/b.md"]

    def test_rows_per_document(self):
        import io, json, sys, tempfile
        from unittest import mock
        here = Path(__file__).resolve().parent.parent
        with tempfile.TemporaryDirectory() as d:
            log = Path(d) / H.LOG_NAME
            err = io.StringIO()
            with mock.patch.object(sys, "stdin", io.StringIO(json.dumps({"cwd": str(here)}))), \
                    mock.patch.object(H, "load_config", lambda root: {}), \
                    mock.patch.object(H, "pause_state", return_value=("", "")), \
                    mock.patch.object(H, "changed_chain_docs", lambda root: list(self.DOCS)), \
                    mock.patch.object(H, "log_file", lambda root: log), \
                    mock.patch.object(sys, "stderr", err):
                code = H.main()
            rows = [json.loads(x) for x in log.read_text(encoding="utf-8").splitlines()] if log.exists() else []
        self.assertEqual(code, 2)                               # 사람에게 말하는 것은 그대로다
        self.assertIn(MA.rendered("H10.no_reviewer", count=len(self.DOCS), config=H.CONFIG), err.getvalue())
        self.assertEqual([r["source"] for r in rows], self.DOCS, "문서마다 실패 행이 없다")
        self.assertTrue(all("검토자가 설정되지 않았다" in r["failure"] for r in rows))
        self.assertTrue(all(r.get("via") == "hook" for r in rows))


class TestOldLinesAreNotFindings(unittest.TestCase):
    """옛 줄만 있는 회차를 재진입 판정이 «지적» 으로 읽지 않는다 (`Q-578` · [DD-RM-18]).

    🔴 옛 줄 칸은 지적 칸 «뒤» 에 붙고 지적 칸은 옛 줄을 뺀 수다 — `findings=0 old=K` 는 조용해야 한다.
       옛 줄의 화면 줄은 «지적» 낱말을 쓰지 않는다 — `FINDING_OLD` 가 한국어 옛 줄을 «지적 N» 으로 찾는다.
    """

    def test_old_field_does_not_wake_finding(self):
        import check_surface as S
        for lang in ("ko", "en"):
            head = MA.rendered("check_surface.round", lang, where="d.md", asked=2, found=0)
            tag = S.ROUND_TAG.format(doc="d.md", asked=2, found=0)[:-1] + S.OLD_FIELD.format(old=3)
            old = MA.rendered("check_surface.old_lines", lang, item="C2", lines="L3, L4")
            for line in (head + "  " + tag, old):
                self.assertFalse(H.FINDING.search(line) or H.FINDING_OLD.search(line), (lang, line))
            found = S.ROUND_TAG.format(doc="d.md", asked=2, found=1)[:-1] + S.OLD_FIELD.format(old=3)
            self.assertTrue(H.FINDING.search(found), lang)   # 지적이 있으면 옛 줄 칸이 붙어도 읽힌다


class TestFindRoot(unittest.TestCase):
    def test_finds_repo_root(self):
        here = Path(__file__).resolve().parent
        self.assertEqual(H.find_root(here), here.parent)


class TestPauseKey(unittest.TestCase):
    """매 턴 검토를 한시로 멈춘 저장소 (Q-600 · [SR-267] · [DD-RM-17] «저장소가 매 턴 검토를 멈추면» · 2026-12-12).

    🔴 위 «스위치가 없다» 의 유일한 예외다 — 사람이 기간을 정한 실험으로 저장소마다 멈춘다(ADR-0048).
       멈춘 동안에는 매 턴 멈춤 줄이 나오고, 끝 날이 지나도 저절로 켜지지 않는다 — 굳지 않게 하는 장치가 그 줄이다.
    🔴 멈춘 턴에 사슬 문서가 바뀌면 문서마다 건너뜀 행이 남는다 — [SR-45] 는 멈춘 동안에도 선다.
    🔴 멈춘 턴은 검사기를 부르지 않는다 — 그래서 본 줄 상태도 쓰지 않는다.
    """

    DOCS = ["documents/SDD/a.md", "documents/SyRS/b.md"]

    def _marker(self, d: str, pause) -> Path:
        import json
        root = Path(d) / "repo"
        (root / "documents").mkdir(parents=True)
        data = {"doc_system_version": "v8.0"}
        if pause is not ...:
            data[H.PAUSE_KEY] = pause
        (root / H.harness.MARKER).write_text(json.dumps(data), encoding="utf-8")
        return root

    def _turn(self, pause, docs, *, reentry=False, cfg=None, out="", code=0):
        """임시 저장소에서 hook 을 한 번 돌린다 — (종료 코드, stdout, stderr, 기록 행, 검사기 호출 수)."""
        import io, json, sys, tempfile
        from contextlib import redirect_stderr, redirect_stdout
        from unittest import mock
        with tempfile.TemporaryDirectory() as d:
            root = self._marker(d, pause)
            log = Path(d) / H.LOG_NAME
            done = subprocess.CompletedProcess([], code, out, "")
            payload = {"cwd": str(root), **({"stop_hook_active": True} if reentry else {})}
            o, e = io.StringIO(), io.StringIO()
            with mock.patch.object(sys, "stdin", io.StringIO(json.dumps(payload))), \
                    mock.patch.object(H, "load_config", lambda r: dict(cfg or {})), \
                    mock.patch.object(H, "changed_chain_docs", lambda r: list(docs)), \
                    mock.patch.object(H, "log_file", lambda r: log), \
                    mock.patch.object(H, "run_checker", return_value=done) as run, \
                    redirect_stdout(o), redirect_stderr(e):
                rc = H.main()
            rows = [json.loads(x) for x in log.read_text(encoding="utf-8").splitlines()] if log.exists() else []
        return rc, o.getvalue(), e.getvalue(), rows, run.call_count

    # ── 열쇠 읽기 ──────────────────────────────────────────────
    def test_values(self):
        import tempfile
        from datetime import date
        today = date(2026, 12, 12)
        cases = [
            (..., ("", "")),                                       # 열쇠 없음 — 지금처럼 돈다
            ({"until": None}, ("before", "")),                     # 처음 정리 전
            ({"until": "2026-12-12"}, ("period", "2026-12-12")),   # 그날까지는 기간이다
            ({"until": "2027-01-09"}, ("period", "2027-01-09")),
            ({"until": "2026-12-11"}, ("due", "2026-12-11")),      # 지났다 — 저절로 켜지지 않는다
        ]
        for pause, want in cases:
            with tempfile.TemporaryDirectory() as d:
                self.assertEqual(H.pause_state(self._marker(d, pause), today), want, pause)

    def test_broken_values(self):
        import tempfile
        for pause in ("2027-01-09", {"until": "2027-13-40"}, {"until": "12/12/2026"},
                      {"until": 20270109}, {}, {"till": None}, None, []):
            with tempfile.TemporaryDirectory() as d:
                self.assertEqual(H.pause_state(self._marker(d, pause))[0], "broken", pause)

    def test_no_marker_is_no_key(self):
        self.assertEqual(H.pause_state(None), ("", ""))

    def test_skipped_key_matches_checker(self):
        import check_surface
        self.assertEqual(H.SKIPPED_KEY, check_surface.SKIPPED_KEY)

    # ── 턴 ───────────────────────────────────────────────────
    def test_paused_turn_with_chain_change(self):
        rc, out, err, rows, calls = self._turn({"until": "2999-01-01"}, self.DOCS, cfg={"cmd": "x"})
        self.assertEqual(calls, 0, "멈춘 저장소에서 검토자를 불렀다")
        self.assertEqual(rc, 2)                                  # 사슬 문서가 바뀐 턴 — 모델에게 되먹인다
        MA.assert_has_message(self, err, "H10.paused.period", until="2999-01-01")
        MA.assert_has_message(self, err, "H10.paused.skipped", count=len(self.DOCS))
        self.assertEqual([r["source"] for r in rows], self.DOCS, "문서마다 건너뜀 행이 없다")
        self.assertTrue(all(r.get("reason") == H.PAUSE_NAME and "skipped" in r and "failure" not in r
                            and r.get("via") == "hook" for r in rows), rows)

    def test_paused_turn_without_change_still_says(self):
        """🔴 사슬 문서가 안 바뀐 턴에도 멈춤 줄이 나온다 — 모델에게는 되먹이지 않는다."""
        rc, out, err, rows, calls = self._turn({"until": None}, [])
        self.assertEqual((rc, calls, rows), (0, 0, []))
        MA.assert_has_message(self, out, "H10.paused.before", key=H.PAUSE_KEY)

    def test_due_does_not_resume(self):
        rc, out, err, rows, calls = self._turn({"until": "2000-01-01"}, self.DOCS, cfg={"cmd": "x"})
        self.assertEqual(calls, 0, "끝 날이 지났다고 검토가 저절로 켜졌다")
        MA.assert_has_message(self, err, "H10.paused.due", until="2000-01-01")

    def test_paused_without_reviewer_is_pause_not_no_reviewer(self):
        rc, out, err, rows, calls = self._turn({"until": None}, self.DOCS)
        self.assertFalse(MA.has_parts(err, "H10.no_reviewer"), err)
        self.assertTrue(all(r.get("reason") == H.PAUSE_NAME for r in rows), rows)

    def test_reentry_is_quiet_but_kept(self):
        rc, out, err, rows, calls = self._turn({"until": None}, self.DOCS, reentry=True)
        self.assertEqual((rc, out, err, calls), (0, "", "", 0))
        self.assertTrue(rows and all(r.get("reentry") for r in rows), rows)

    def test_no_key_reviews_as_now(self):
        rc, out, err, rows, calls = self._turn(..., self.DOCS[:1], cfg={"cmd": "x"})
        self.assertEqual(calls, 1)
        self.assertFalse(MA.has_parts(out + err, "H10.paused.before"))

    def test_broken_key_reviews_and_says(self):
        rc, out, err, rows, calls = self._turn({"until": "soon"}, self.DOCS[:1], cfg={"cmd": "x"},
                                               out="[표면] 검토했다\n")
        self.assertEqual(calls, 1, "깨진 열쇠를 «멈춤» 으로 접었다")
        self.assertTrue(MA.has_parts(err, "H10.pause_broken"), err)

    def test_broken_key_said_without_change(self):
        rc, out, err, rows, calls = self._turn({"until": "soon"}, [])
        self.assertEqual((rc, calls), (0, 0))
        self.assertTrue(MA.has_parts(out, "H10.pause_broken"), out)


if __name__ == "__main__":
    unittest.main()


class TestQuotaNotice(unittest.TestCase):
    """몫 알림 줄 (Q-604 · [DD-RM-51]<!--r518019415053--> 5 · 6) — 재진입에서도 말하고, 여러 문서 회차의 꼬리에서도 줍는다.

    🔴 «한 번» 은 검사기가 지킨다(쉼 표지에 알린 사실을 적는다) — hook 은 받은 줄을 거르지 않고 전한다.
    🔴 검사기 · 검토자를 실제로 부르지 않는다 — 검사기 결과를 꾸며 넣는다.
    """

    LINE = ("[표면] 검토자 몫 때문에 문서 2개를 검토하지 못했다 — 계정 한도 소진 · 다시 부를 수 있는 시각 08:03 · "
            "사용량 Weekly=0%  [check_surface:quota verdict=exhausted docs=2 until=08:03 usage=Weekly=0%]")

    def _main(self, payload, stdout, docs):
        import io
        import json
        import sys
        from unittest import mock

        def fake_run(cmd, **k):
            return subprocess.CompletedProcess(cmd, 0, stdout, "")

        out = io.StringIO()
        with mock.patch.object(sys, "stdin", io.StringIO(json.dumps(payload))), \
             mock.patch.object(H, "changed_chain_docs", lambda root: list(docs)), \
             mock.patch.object(H, "load_config", lambda root: {"cmd": "reviewer"}), \
             mock.patch.object(H, "pause_state", return_value=("", "")), \
             mock.patch.object(H, "session_edits", lambda p: None), \
             mock.patch.object(H, "coordinator_session", lambda p: False), \
             mock.patch.object(H, "_keep_reentry_failure", lambda *a: None), \
             mock.patch.object(H, "log_file", lambda root: root.parent / H.LOG_NAME), \
             mock.patch.object(H.subprocess, "run", fake_run), mock.patch.object(H, "run_checker", fake_run), \
             mock.patch.object(sys, "stdout", out), mock.patch.object(sys, "stderr", out):
            H.main()
        return out.getvalue()

    def test_tag_agrees_with_the_checker(self):
        import check_surface as S
        self.assertEqual(H.QUOTA_TAG, S.QUOTA_TAG)

    def test_reentry_speaks_the_quota_line_only(self):
        root = str(Path(__file__).resolve().parent.parent)
        said = self._main({"stop_hook_active": True, "cwd": root},
                          "[표면] 몫 소진 — 계정 한도 소진 · 초기화 08:03 까지 부르지 않는다 — x 의 3줄이 «검토 없이» 지나갔다\n"
                          + self.LINE + "\n", ["documents/SDD/x.md"])
        self.assertIn("[check_surface:quota verdict=exhausted", said)
        self.assertNotIn("검토 없이", said, "재진입에서 건너뜀 줄을 말했다")

    def test_reentry_without_quota_line_stays_quiet(self):
        root = str(Path(__file__).resolve().parent.parent)
        said = self._main({"stop_hook_active": True, "cwd": root},
                          "[표면] 몫 소진 중 — x 의 3줄이 «검토 없이» 지나갔다\n", ["documents/SDD/x.md"])
        self.assertNotIn("check_surface:quota", said)
        self.assertNotIn("검토 없이", said)

    def test_multi_doc_tail_is_picked_up(self):
        """🔴 알림 줄은 회차 끝 — 마지막 문서 경계 뒤에 온다. 문서별로 나누는 쪽은 그 꼬리를 버린다."""
        root = str(Path(__file__).resolve().parent.parent)
        out = (f"[표면] a\n{H.DOC_MARK}\tdocuments/SDD/a.md\t0\n"
               f"[표면] b\n{H.DOC_MARK}\tdocuments/SDD/b.md\t0\n{self.LINE}\n")
        for active in (False, True):
            said = self._main({"stop_hook_active": active, "cwd": root}, out,
                              ["documents/SDD/a.md", "documents/SDD/b.md"])
            self.assertIn("[check_surface:quota verdict=exhausted docs=2", said, f"stop_hook_active={active}")

    def test_tail_helper(self):
        out = f"x\n{H.DOC_MARK}\ta\t0\ny\n\n{H.DOC_MARK}\tb\t0\n{self.LINE}\n"
        self.assertEqual(H.tail_after_marks(out), [self.LINE])


class TestCycleReminder(unittest.TestCase):
    """멈춘 기간 안의 주기 회차 환기 (나-1 · [SR-271] · [DD-RM-17] «멈춘 기간 안에서 주기 회차의 차례와 값의 빈칸을 알린다» · 2026-12-14).

    시험 계획 `IT-14` 의 «주기 회차 환기» 재현 절차 열다섯을 받는다 — 가짜 git 저장소를 세우고 검토자는 부르지 않는다.
    🔴 회차를 마친 기록은 머리가 `Surface cycle:` 인 커밋이다 — 범위는 그 문서 루트 폴더이고,
       아래에 다른 문서 루트를 품은 루트만 머리의 이름(`.`)을 «글자 그대로» 더 묻는다.
    """

    START, DAYS = "2026-12-01", 7
    TODAY = __import__("datetime").date(2026, 12, 20)      # 차례 날 2026-12-15 · 다음 2026-12-22
    FULL = {"cycle_days": 7, "cycle_start": "2026-12-01", "threshold_x": 0.5, "min_lines_n": 200}

    # ── 세우기 ───────────────────────────────────────────────
    @staticmethod
    def _git(root: Path, *args: str, day: str = "2026-11-01") -> None:
        import os
        env = {**os.environ, "GIT_AUTHOR_DATE": f"{day}T12:00:00", "GIT_COMMITTER_DATE": f"{day}T12:00:00"}
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid",
                        "-c", "commit.gpgsign=false", "-c", "core.hooksPath=", "-C", str(root), *args],
                       check=True, capture_output=True, env=env)

    def _marker(self, where: Path, cycle: dict | None, until="2999-01-01") -> None:
        import json
        pause = {"until": until, **(cycle or {})}
        where.mkdir(parents=True, exist_ok=True)
        (where / "documents").mkdir(exist_ok=True)
        (where / "documents" / "a.md").write_text("a\n", encoding="utf-8")
        (where / H.harness.MARKER).write_text(json.dumps({H.PAUSE_KEY: pause}), encoding="utf-8")

    def _repo(self, d: str, cycle=None, *, modules=(), until="2999-01-01") -> Path:
        root = Path(d) / "repo"
        self._marker(root, cycle if cycle is not None else self.FULL, until)
        for m in modules:
            self._marker(root / m, self.FULL)
        subprocess.run(["git", "init", "-q", str(root)], check=True)
        self._git(root, "add", "-A")
        self._git(root, "commit", "-q", "-m", "init")
        return root

    def _round(self, root: Path, msg: str, files=("documents/a.md",), day="2026-12-16") -> None:
        for rel in files:
            f = root / rel
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(f.read_text(encoding="utf-8") + "x\n" if f.exists() else "x\n", encoding="utf-8")
            self._git(root, "add", rel)
        self._git(root, "commit", "-q", "-m", msg, *(() if files else ("--allow-empty",)), day=day)

    def _state(self, root: Path):
        return H.cycle_state(root, self.TODAY)

    def _turn(self, pause: dict, docs=()):
        """git 없는 임시 저장소에서 hook 한 턴 — (종료 코드, stdout, stderr, 검사기 호출 수)."""
        import io, json, sys, tempfile
        from contextlib import redirect_stderr, redirect_stdout
        from unittest import mock
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / "repo"
            (root / "documents").mkdir(parents=True)
            (root / H.harness.MARKER).write_text(json.dumps({H.PAUSE_KEY: pause}), encoding="utf-8")
            payload = {"cwd": str(root)}
            o, e = io.StringIO(), io.StringIO()
            done = subprocess.CompletedProcess([], 0, "", "")
            with mock.patch.object(sys, "stdin", io.StringIO(json.dumps(payload))), \
                    mock.patch.object(H, "load_config", lambda r: {"cmd": "x"}), \
                    mock.patch.object(H, "changed_chain_docs", lambda r: list(docs)), \
                    mock.patch.object(H, "log_file", lambda r: Path(d) / H.LOG_NAME), \
                    mock.patch.object(H, "run_checker", return_value=done) as run, \
                    mock.patch.object(H, "date") as fake_date, \
                    redirect_stdout(o), redirect_stderr(e):
                from datetime import date as real_date
                fake_date.today.return_value = self.TODAY
                fake_date.fromisoformat = real_date.fromisoformat
                rc = H.main()
        return rc, o.getvalue(), e.getvalue(), run.call_count

    # ── SR-271 검증 (절차 1 ~ 7) ─────────────────────────────
    def test_1_unset_names_the_empty_keys(self):
        """칸이 없는 것도 비어 있는 것과 같다."""
        rc, out, err, calls = self._turn({"until": "2999-01-01", "cycle_days": 7, "threshold_x": None})
        MA.assert_has_message(self, out, "H10.cycle.unset", key=H.PAUSE_KEY,
                              names="`cycle_start`, `threshold_x`, `min_lines_n`")
        MA.assert_has_message(self, out, "H10.paused.period", until="2999-01-01")
        self.assertEqual((rc, calls), (0, 0))

    def test_2_due_with_its_date(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            kind, v = self._state(self._repo(d))
        self.assertEqual(kind, "due")
        self.assertEqual((v["date"], v["days"]), ("2026-12-15", 7))
        rendered = H.cycle_lines(kind, v)[1]
        MA.assert_has_message(self, rendered, "H10.cycle.due", date="2026-12-15", days=7,
                              last=H._m("H10.cycle.last_none"))

    def test_3_before_start_only_next_date_on_the_pause_line(self):
        rc, out, err, calls = self._turn({"until": "2999-01-01", **self.FULL, "cycle_start": "2026-12-25"})
        MA.assert_has_message(self, out, "H10.cycle.next", date="2026-12-25")
        self.assertEqual(len(out.strip().splitlines()), 1, "다음 차례 날이 줄을 늘렸다")
        self.assertFalse(MA.has_parts(out, "H10.cycle.due"))

    def test_4_round_commit_after_due_moves_on(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            root = self._repo(d)
            self._round(root, "Surface cycle: round 1")
            self.assertEqual(self._state(root), ("next", {"date": "2026-12-22"}))

    def test_5_dates_alone_leave_it_due(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            root = self._repo(d)
            self._round(root, "Surface cycle: round 0", day="2026-12-10")    # 앞 차례의 회차 — 이번 차례는 아니다
            kind, v = self._state(root)
        self.assertEqual((kind, v["date"], v["last"]), ("due", "2026-12-15", "2026-12-10"))

    def test_6_broken_value_is_said_and_pause_stands(self):
        rc, out, err, calls = self._turn({"until": "2999-01-01", **self.FULL, "cycle_days": "two"})
        MA.assert_has_message(self, out, "H10.cycle.broken", field="cycle_days", value='"two"')
        MA.assert_has_message(self, out, "H10.paused.period", until="2999-01-01")
        self.assertEqual(calls, 0, "깨진 주기 칸이 검토를 돌렸다")

    def test_6_broken_values(self):
        for k, v in (("cycle_days", 0), ("cycle_days", True), ("cycle_days", 1.5), ("cycle_start", "12/01"),
                     ("cycle_start", "2026-13-01"), ("threshold_x", -1), ("threshold_x", "0.5"),
                     ("min_lines_n", 0)):
            self.assertFalse(H._cycle_value_ok(k, v), (k, v))
        for k, v in (("threshold_x", 0), ("threshold_x", 0.25), ("min_lines_n", 1), ("cycle_start", "2026-12-01")):
            self.assertTrue(H._cycle_value_ok(k, v), (k, v))

    def test_7_no_cycle_line_outside_the_period(self):
        for pause in ({"until": None, **self.FULL}, {"until": "2000-01-01", **self.FULL}):
            rc, out, err, calls = self._turn(pause)
            self.assertNotIn("H10.cycle", out)
            for name in ("H10.cycle.unset", "H10.cycle.due", "H10.cycle.broken"):
                self.assertFalse(MA.has_parts(out, name), (pause, name))
        rc, out, err, calls = self._turn({"until": "soon", "cycle_days": None})      # 멈춤 열쇠가 깨졌다
        self.assertFalse(MA.has_parts(out + err, "H10.cycle.unset"))

    # ── 설계 규범 (절차 8 ~ 10) ──────────────────────────────
    def test_8_overdue_rounds_fold_to_the_last(self):
        import tempfile
        from datetime import date
        with tempfile.TemporaryDirectory() as d:
            root = self._repo(d)
            kind, v = H.cycle_state(root, date(2027, 1, 7))       # 차례 날 12-15 · 12-22 · 12-29 · 01-05 가 밀렸다
        self.assertEqual((kind, v["date"]), ("due", "2027-01-05"))

    def test_9_sweep_and_empty_commits_do_not_count(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            root = self._repo(d)
            self._round(root, "Surface sweep: again")
            self._round(root, "Surface cycle: empty", files=())
            self.assertEqual(self._state(root)[0], "due")

    def test_10_unreadable_history_leaves_it_due(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / "plain"                              # git 이 아니다
            self._marker(root, self.FULL)
            self.assertEqual(self._state(root)[0], "due")

    # ── 문서 루트가 여럿일 때 (절차 11 ~ 15) ─────────────────
    def test_11_single_root_by_folder_scope(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            root = self._repo(d)
            self._round(root, "Surface cycle: no name needed", files=("documents/a.md",))
            self.assertEqual(self._state(root)[0], "next")

    def test_12_module_round_passes_only_that_module(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            root = self._repo(d, modules=("backend", "hosting"))
            self._round(root, "Surface cycle: backend", files=("backend/documents/a.md",))
            self.assertEqual(self._state(root / "backend")[0], "next")
            self.assertEqual(self._state(root / "hosting")[0], "due", "형제 module 의 차례를 넘겼다")
            self.assertEqual(self._state(root)[0], "due", "품은 루트의 차례를 넘겼다")

    def test_13_holder_round_needs_the_dot(self):
        """module 회차가 맨 위의 완료 이력도 고친다 — 머리에 `.` 이 없으면 맨 위는 남는다."""
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            root = self._repo(d, modules=("backend",))
            self._round(root, "Surface cycle: backend", files=("backend/documents/a.md", "documents/a.md"))
            self.assertEqual(self._state(root / "backend")[0], "next")
            self.assertEqual(self._state(root)[0], "due")
            self._round(root, "Surface cycle: . backend", files=("documents/a.md",), day="2026-12-17")
            self.assertEqual(self._state(root)[0], "next")

    def test_14_dot_matches_literally(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            root = self._repo(d, modules=("backend",))
            self._round(root, "Surface cycle: x top", files=("documents/a.md",))
            self.assertEqual(self._state(root)[0], "due", "«.» 이 아무 글자나 맞았다")
        self.assertTrue(H._names_root("Surface cycle: ., backend done", "."))
        self.assertFalse(H._names_root("Surface cycle: x done", "."))
        self.assertFalse(H._names_root("Surface cycle: ./ done", "."))

    def test_15_standalone_after_subtree_split(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            root = self._repo(d, modules=("backend",))
            self._round(root, "Surface cycle: backend", files=("backend/documents/a.md",))
            r = subprocess.run(["git", "-C", str(root), "subtree", "split", "-q", "--prefix=backend"],
                               capture_output=True, text=True)
            if r.returncode != 0:
                self.skipTest("git subtree 가 없다")
            sha = r.stdout.strip()
            alone = Path(d) / "alone"
            subprocess.run(["git", "init", "-q", str(alone)], check=True)
            subprocess.run(["git", "-C", str(alone), "fetch", "-q", str(root), sha], check=True, capture_output=True)
            subprocess.run(["git", "-C", str(alone), "checkout", "-q", "FETCH_HEAD"], check=True, capture_output=True)
            self.assertEqual(self._state(alone)[0], "next", "단독 저장소에서 옮겨진 회차 커밋을 못 찾았다")
