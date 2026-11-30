# -*- coding: utf-8 -*-
"""표면 검사기 — «검토 중» 표지 쌓임 (2026-11-27 · [DD-RM-51] · [DD-RM-17] · Phase 242 · 175).

🔴 이 시험이 지키는 것 넷.

  부모가 묻는다 — 바뀐 문서가 여럿이라 흩는 회차도 «검토자 안» 이면 형제를 띄우지 않는다.
                  2026-11-27 들이기에서 검토자 자신의 Stop hook 이 문서 셋을 흩어 검토자를 다시 불렀다.
  재현         — 가짜 검토자가 «자기 Stop hook» 처럼 검사기를 여러 문서로 다시 부른다.
                  고친 뒤에는 한 단계에서 멈춘다(고치기 전에는 단계마다 갑절로 늘었다 — 계획서 진척 참조).
  트리째 끊기  — 시간 상한에서 손자 프로세스까지 끊는다. 바로 아래만 끊으면 검토자가 고아로 남는다.
  표지 수 · 나이 — «건너뛴다» 줄이 무엇이 막나를 함께 말한다.

🔴 진짜 검토자를 부르지 않는다 — 가짜 프로세스를 쓴다 · 표지 자리는 임시 폴더다.
"""

from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import textwrap
import time
import types
import unittest
from pathlib import Path
from unittest import mock

import helpers  # noqa: F401 — `scripts/` 를 sys.path 에 넣는다

import check_surface as S

sys.path.insert(0, str(Path(__file__).resolve().parent))
import message_assert as MA  # noqa: E402

REPO = Path(__file__).resolve().parent.parent
SCRIPT = REPO / "scripts" / "check_surface.py"
DOCS = ["documents/SDD/a.md", "documents/SDD/b.md"]
BODY = "---\ntype: sdd\nupdated: 2026-11-27\nstatus: draft\n---\n\n# 설계\n\n지금 하나.\n"


def _sleeper(seconds: int = 30) -> subprocess.Popen:
    return subprocess.Popen([sys.executable, "-c", f"import time; time.sleep({seconds})"])


def args(**kw) -> types.SimpleNamespace:
    base = dict(cmd="fake", timeout=10, log=None, rules_root=None, jobs=2)
    base.update(kw)
    return types.SimpleNamespace(**base)


class _Guarded(unittest.TestCase):
    """표지 자리를 임시 폴더로 돌린다 — 실제 기계의 표지를 건드리지 않는다."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)
        self._p = mock.patch.object(S, "GUARD_DIR", self.tmp / "guard")
        self._p.start()
        self.procs: list[subprocess.Popen] = []

    def tearDown(self):
        for p in self.procs:
            p.kill()
            p.wait()
        self._p.stop()
        self._tmp.cleanup()

    def repo(self) -> Path:
        root = self.tmp / "repo"
        for rel in DOCS:
            (root / rel).parent.mkdir(parents=True, exist_ok=True)
            (root / rel).write_text(BODY, encoding="utf-8")
        return root

    def hold(self, root: Path, age: float = 0.0) -> subprocess.Popen:
        p = _sleeper()
        self.procs.append(p)
        d = S._lock_dir(root)
        d.mkdir(parents=True, exist_ok=True)
        f = d / f"{p.pid}.pid"
        f.write_text(str(p.pid), encoding="utf-8")
        if age:
            t = time.time() - age
            os.utime(f, (t, t))
        return p


class TestReviewingState(_Guarded):
    def test_counts_live_and_oldest(self):
        root = self.repo()
        self.hold(root, age=130)
        self.hold(root, age=10)
        live, oldest = S.reviewing_state(root)
        self.assertEqual(live, 2)
        self.assertGreaterEqual(oldest, 129)

    def test_dead_marker_is_cleared_and_not_counted(self):
        root = self.repo()
        p = self.hold(root)
        p.kill()
        p.wait()
        self.assertEqual(S.reviewing_state(root), (0, 0.0))
        self.assertFalse((S._lock_dir(root) / f"{p.pid}.pid").exists())

    def test_skip_line_names_live_count_and_age(self):
        root = self.repo()
        self.hold(root, age=150)
        line = S.reviewing_line(root, DOCS[0])
        self.assertIn(MA.rendered("check_surface.reviewing_skip", rel=DOCS[0]), line)
        self.assertIn(MA.rendered("check_surface.reviewing_who", live=1, minutes=2), line)
        self.assertTrue(line.endswith(S.SKIP_TAG), line)


class TestFanOutParentAsks(_Guarded):
    """🔴 흩기 «부모» 가 띄우기 전에 한 번 묻는다 — 형제는 그대로 묻지 않는다."""

    def _fan(self, root: Path, sweep: bool = False):
        with mock.patch.object(S, "run_tree",
                               return_value=mock.Mock(returncode=0, stdout="", stderr="")) as run, \
             mock.patch.object(S, "keep_failure") as kept, \
             mock.patch("builtins.print") as pr:
            rc = S.fan_out(root, DOCS, args(), sweep=sweep)
        shown = "\n".join(str(c.args[0]) for c in pr.call_args_list if c.args)
        return rc, run, kept, shown

    def test_inside_reviewer_launches_nothing_and_logs_skips(self):
        root = self.repo()
        self.hold(root)
        rc, run, kept, shown = self._fan(root)
        self.assertEqual(rc, 0)
        self.assertEqual(run.call_count, 0, "검토자 안의 흩기가 형제를 띄웠다")
        self.assertEqual(kept.call_count, len(DOCS))
        self.assertTrue(all(c.kwargs.get("key") == S.SKIPPED_KEY for c in kept.call_args_list),
                        "건너뜀은 실패 줄이 아니다")
        self.assertEqual(shown.count(S.SKIP_TAG), len(DOCS))

    def test_no_marker_launches_siblings(self):
        root = self.repo()
        _, run, kept, _ = self._fan(root)
        self.assertEqual((run.call_count, kept.call_count), (len(DOCS), 0))

    def test_person_run_sweep_does_not_ask(self):
        root = self.repo()
        self.hold(root)
        _, run, _, _ = self._fan(root, sweep=True)
        self.assertEqual(run.call_count, len(DOCS))

    def test_sibling_over_limit_is_kept_unreviewed(self):
        root = self.repo()
        with mock.patch.object(S, "run_tree", side_effect=subprocess.TimeoutExpired("x", 1)) as run, \
             mock.patch.object(S, "keep_failure") as kept, \
             mock.patch("builtins.print") as pr:
            S.fan_out(root, DOCS, args())
        self.assertEqual(run.call_args.kwargs["timeout"], 10 + S.SIBLING_SLACK)
        self.assertEqual(kept.call_count, len(DOCS))
        shown = "\n".join(str(c.args[0]) for c in pr.call_args_list if c.args)
        self.assertEqual(shown.count(MA.message_parts("check_surface.passed_unreviewed")[-1]), len(DOCS))


class TestRunTree(unittest.TestCase):
    def test_returns_like_run(self):
        r = S.run_tree([sys.executable, "-c", "import sys; print('out'); print('err', file=sys.stderr)"],
                       timeout=30)
        self.assertEqual((r.returncode, r.stdout.strip(), r.stderr.strip()), (0, "out", "err"))

    def test_timeout_kills_grandchild(self):
        """🔴 바로 아래만 끊으면 손자(검토자)가 고아로 남는다 — 트리째 끊는다."""
        with tempfile.TemporaryDirectory() as d:
            pidf = Path(d) / "grandchild.pid"
            code = textwrap.dedent(f"""
                import subprocess, sys, time
                g = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)"])
                open(r"{pidf}", "w").write(str(g.pid))
                time.sleep(60)
            """)
            with self.assertRaises(subprocess.TimeoutExpired):
                S.run_tree([sys.executable, "-c", code], timeout=3)
            pid = int(pidf.read_text())
            for _ in range(50):
                if not S._pid_alive(pid):
                    break
                time.sleep(0.1)
            self.assertFalse(S._pid_alive(pid), "손자가 살아남았다")


class TestHookUsesTree(unittest.TestCase):
    def test_run_checker_goes_through_run_tree(self):
        import surface_check_notice as H
        done = subprocess.CompletedProcess([], 0, "", "")
        with mock.patch.object(S, "run_tree", return_value=done) as tree:
            r = H.run_checker(["x"], timeout=5)
        self.assertIs(r, done)
        tree.assert_called_once_with(["x"], timeout=5)


FAKE_REVIEWER = textwrap.dedent('''
    """가짜 검토자 — 답을 마치면 «자기 Stop hook» 처럼 검사기를 여러 문서로 다시 부른다."""
    import os, subprocess, sys, uuid
    sys.stdin.read()
    count, script, root, me = sys.argv[1:5]
    # 부를 때마다 셈 폴더에 고유 파일 하나 — 나란히 불린 검토자가 한 파일에 덧붙이면 Windows 에서 한 줄을 잃었다(2026-11-30)
    with open(os.path.join(count, uuid.uuid4().hex), "w", encoding="utf-8") as f:
        f.write("x")
    depth = int(os.environ.get("FAKE_DEPTH", "0"))
    if depth < 2:
        env = dict(os.environ, FAKE_DEPTH=str(depth + 1))
        cmd = " ".join([sys.executable, me, count, script, root, me])
        subprocess.run([sys.executable, script, "--root", root, "--cmd", cmd, "--no-log",
                        "--timeout", "60", "--file", "documents/SDD/a.md", "--file", "documents/SDD/b.md"],
                       env=env, capture_output=True, timeout=300)
''')


def reproduce(script: Path, work: Path) -> int:
    """가짜 검토자로 고리를 돌려 검토자가 몇 번 불렸나 센다 — 표지 자리는 `work` 안이다."""
    root = work / "repo"
    for rel in DOCS:
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_text(BODY, encoding="utf-8")
    fake, count = work / "fake_reviewer.py", work / "calls"
    fake.write_text(FAKE_REVIEWER, encoding="utf-8")
    count.mkdir()
    tmp = work / "tmp"
    tmp.mkdir()
    env = dict(os.environ, TEMP=str(tmp), TMP=str(tmp), TMPDIR=str(tmp), FAKE_DEPTH="0")
    cmd = " ".join([sys.executable, str(fake), str(count), str(script), str(root), str(fake)])
    subprocess.run([sys.executable, str(script), "--root", str(root), "--cmd", cmd, "--no-log",
                    "--timeout", "60", "--file", DOCS[0], "--file", DOCS[1]],
                   env=env, capture_output=True, timeout=600)
    return len(list(count.iterdir()))


@unittest.skipIf(" " in sys.executable, "검토자 명령을 빈칸으로 나눈다 — 실행 파일 경로에 빈칸이 있으면 못 돈다")
class TestReproduction(unittest.TestCase):
    def test_reviewer_hook_stops_after_one_level(self):
        """🔴 검토자 안의 hook 이 문서 둘을 흩어도 검토자는 첫 단계(문서마다 한 번)만 불린다."""
        with tempfile.TemporaryDirectory() as d:
            calls = reproduce(SCRIPT, Path(d))
        self.assertEqual(calls, len(DOCS), f"검토자가 {calls} 번 불렸다 — 고리가 끊기지 않았다")


if __name__ == "__main__":
    unittest.main()
