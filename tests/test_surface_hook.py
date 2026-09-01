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

import unittest
from pathlib import Path

import helpers  # noqa: F401 — `hooks/` 를 sys.path 에 넣는다

import surface_check_notice as H


# Windows 경로의 역슬래시 — 잘못된 escape 라 JSON 이 깨진다.
# 사용자가 실제로 이 형태를 넣었고, 옛 코드가 그것을 «설정 없음» 으로 삼켰다.
BROKEN = r'{"cmd": "C:\Users\<user>\AppData\Local\agy\bin\agy.exe"}'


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
        self.assertEqual(H.CHAIN, ("documents/OCD/", "documents/SyRS/", "documents/SDD/"))

    def test_non_chain_paths_excluded(self):
        for rel in ("documents/Works/x/work_task.md", "scripts/check_docs.py",
                    "documents/documentation_system/04_format.md"):
            self.assertFalse(any(rel.startswith(c) for c in H.CHAIN), rel)

    def test_chain_paths_included(self):
        for rel in ("documents/OCD/OCD.md", "documents/SyRS/SyRS.md",
                    "documents/SDD/rule_monitoring/02_overview.md"):
            self.assertTrue(any(rel.startswith(c) for c in H.CHAIN), rel)


class TestCheckerFailureIsSaid(unittest.TestCase):
    """🔴 검사기의 «비정상 종료» 를 삼키지 않는다 (Phase 20 · 2026-09-01).

    종전에는 `stdout` 만 읽어, 검사기가 예외로 죽으면 hook 이 **아무 말도 안 했다** —
    설정을 둔 사용자에게는 「검토를 통과했다」와 구별되지 않는다([SR-45]).
    실제로 그 갈래가 있었다 — `skills/` 가 없는 저장소에서 `FileNotFoundError` 다.
    """

    REL = "documents/SDD/SDD_Top.md"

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


class TestFindRoot(unittest.TestCase):
    def test_finds_repo_root(self):
        here = Path(__file__).resolve().parent
        self.assertEqual(H.find_root(here), here.parent)


if __name__ == "__main__":
    unittest.main()
