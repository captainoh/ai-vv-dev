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
        root = Path(__file__).resolve().parent.parent
        self.assertIsNone(H.load_config(root / "nonexistent-root-for-test").get("cmd"))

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
        with mock.patch.object(H.subprocess, "run", return_value=done):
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
        with mock.patch.object(H, "load_config", return_value={"cmd": "x"}), \
             mock.patch.object(H, "changed_chain_docs", return_value=[self.REL]), \
             mock.patch.object(H.subprocess, "run", return_value=done), \
             redirect_stderr(buf):
            rc = H.main()
        return rc, buf.getvalue()

    def test_nonzero_exit_is_reported(self):
        rc, said = self._run(1, "", "Traceback…\nFileNotFoundError: SKILL.md")
        self.assertEqual(rc, 2)                     # 되먹인다 — 막지 않는다([SR-27])
        self.assertIn("검사기가 실패했다", said)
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
    MARK = "이 세션이 고친 것이 아니다"

    def _run(self, tmp, edited):
        """`edited` 가 `None` 이면 기록을 주지 않는다 — 판정할 수 없는 회차다."""
        import io
        import json
        import subprocess
        from contextlib import redirect_stderr
        from unittest import mock

        root = Path(tmp)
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
        with mock.patch.object(H.sys, "stdin", io.StringIO(json.dumps(payload))),              mock.patch.object(H, "find_root", return_value=root),              mock.patch.object(H, "load_config", return_value={"cmd": "x"}),              mock.patch.object(H, "changed_chain_docs", return_value=[self.REL]),              mock.patch.object(H.subprocess, "run", return_value=done),              redirect_stderr(buf):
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


class TestFindRoot(unittest.TestCase):
    def test_finds_repo_root(self):
        here = Path(__file__).resolve().parent
        self.assertEqual(H.find_root(here), here.parent)


if __name__ == "__main__":
    unittest.main()
