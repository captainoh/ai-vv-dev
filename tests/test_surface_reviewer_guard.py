# -*- coding: utf-8 -*-
"""표면 검사기 — 검토자 보호: 순환 차단 · 몫 소진 (`Q-247` · 2026-09-13).

🔴 이 시험이 지키는 것 넷.

  순환      — 검토자를 부르는 동안 표지를 둔다. 검토자 «안» 의 hook 이 다시 부르면 조용히 건너뛴다.
              실측(2026-09-13 16:07~16:35): 검토자가 자기 Stop hook 으로 이 검사기를 불러 289건 · 한 문서 60번.
  첫 429    — 검토자의 로그를 지켜보다 `RESOURCE_EXHAUSTED` 에서 곧바로 끊는다.
              `agy` 는 그것을 밖에 알리지 않고 3분 넘게 재시도한 뒤 빈 출력으로 끝났다.
  소진 중   — 초기화 시각까지 부르지 않고 «몫 소진 중» 을 남긴다.
  사유·시각 — «시간 초과» 를 «부르지 못했다» 와 가르고, 실패 행에 시각을 남긴다.

🔴 진짜 검토자를 부르지 않는다 — 가짜 프로세스가 로그 줄을 쓴다. 그 줄은 실제 `agy` 로그에서 옮겼다.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import textwrap
import time
import unittest
from pathlib import Path
from unittest import mock

import helpers  # noqa: F401 — `scripts/` 를 sys.path 에 넣는다

import check_surface as S

sys.path.insert(0, str(Path(__file__).resolve().parent))
import message_assert as MA  # noqa: E402
ROOT = Path(__file__).resolve().parent.parent

# 2026-09-13 18:57 실제 `agy` 로그의 한 줄 — 몫 소진이 «이렇게» 찍힌다
REAL_429 = ("I0913 18:57:32.175350     626 run.go:389] Run: attempt 1 failed "
            "(RESOURCE_EXHAUSTED (code 429): Individual quota reached. Please upgrade your "
            "subscription to increase your limits. Resets in 1h0m42s.), retrying in 4s")

CHAIN = "documents/SDD/000_SDD_ai_agent_skills.md"
BODY = "---\ntype: sdd\nupdated: 2026-09-13\nstatus: draft\n---\n\n# 설계\n\n지금 하나.\n"


def _fake(d: Path, body: str) -> list[str]:
    """`--log-file <경로>` 를 받는 가짜 검토자."""
    p = d / "fake_reviewer.py"
    p.write_text(textwrap.dedent(body), encoding="utf-8")
    return [sys.executable, str(p)]


class _Guarded(unittest.TestCase):
    """표지 자리를 임시 폴더로 돌린다 — 실제 기계의 표지를 건드리지 않는다."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)
        self._p = mock.patch.object(S, "GUARD_DIR", self.tmp / "guard")
        self._p.start()

    def tearDown(self):
        self._p.stop()
        self._tmp.cleanup()

    def repo(self) -> Path:
        root = self.tmp / "repo"
        (root / "documents" / "SDD").mkdir(parents=True)
        (root / CHAIN).write_text(BODY, encoding="utf-8")
        return root


class TestParseReset(unittest.TestCase):
    def test_real_line(self):
        self.assertEqual(S.parse_reset(REAL_429), 3642)

    def test_minutes_seconds(self):
        self.assertEqual(S.parse_reset("Resets in 53m46s."), 3226)

    def test_last_one_wins(self):
        """🔴 재시도마다 남은 시간이 줄어든다 — 가장 최근 줄을 쓴다."""
        self.assertEqual(S.parse_reset("Resets in 1h0m42s. … Resets in 59m49s."), 3589)

    def test_missing(self):
        self.assertIsNone(S.parse_reset("no reset here"))


class TestQuotaMark(_Guarded):
    def test_mark_then_read(self):
        until = S.mark_quota("agy --x", 600, now=1000.0)
        self.assertEqual(until, 1600.0)
        self.assertEqual(S.quota_until("agy   --x", now=1200.0), 1600.0)   # 공백 차이는 같은 검토자다

    def test_expired_is_cleared(self):
        S.mark_quota("agy", 10, now=1000.0)
        self.assertIsNone(S.quota_until("agy", now=2000.0))
        self.assertFalse(S._quota_file("agy").exists())

    def test_other_reviewer_is_not_blocked(self):
        S.mark_quota("agy", 600, now=time.time())
        self.assertIsNone(S.quota_until("codex"))


class TestWatchedRun(_Guarded):
    """🔴 가짜 검토자를 실제로 띄운다 — 로그를 «기다리는 동안» 읽는지가 요점이다."""

    def test_first_429_kills_quickly(self):
        cmd = _fake(self.tmp, f"""
            import sys, time
            log = sys.argv[sys.argv.index("--log-file") + 1]
            with open(log, "w", encoding="utf-8") as f:
                f.write({REAL_429!r} + "\\n")
                f.flush()
            time.sleep(60)
        """)
        t0 = time.monotonic()
        ok, why = S.run_external(cmd, "PROMPT", 50, log_arg="--log-file", poll=0.2)
        took = time.monotonic() - t0
        self.assertFalse(ok)
        self.assertIn("몫 소진", why)
        self.assertLess(took, 20, "첫 429 에서 끊지 않고 기다렸다")
        # 🔴 쉼 표지는 여기서 두지 않는다 (Q-604) — 일시 거절이면 부르는 쪽이 물러섰다 다시 부른다.
        #    대신 로그 꼬리와 읽은 초기화 시간을 들고 나온다 — 로그는 회차 뒤 지워진다.
        self.assertIsNone(S.quota_until(" ".join(cmd)))
        self.assertIsInstance(why, S.QuotaHit)
        self.assertIn("RESOURCE_EXHAUSTED", why.raw)
        self.assertEqual(why.reset, S.parse_reset(REAL_429))

    def test_normal_answer_passes(self):
        cmd = _fake(self.tmp, """
            import sys
            log = sys.argv[sys.argv.index("--log-file") + 1]
            open(log, "w", encoding="utf-8").write("I0913 Print mode: starting\\n")
            prompt = sys.stdin.read()
            print("ITEM C1 JUDGE No LINES -" if prompt == "PROMPT" else "stdin 이 안 왔다")
        """)
        ok, out = S.run_external(cmd, "PROMPT", 30, log_arg="--log-file", poll=0.2)
        self.assertTrue(ok, out)
        self.assertIn("ITEM C1", out)

    def test_timeout_is_named(self):
        cmd = _fake(self.tmp, """
            import time
            time.sleep(30)
        """)
        ok, why = S.run_external(cmd, "PROMPT", 1, log_arg="--log-file", poll=0.2)
        self.assertFalse(ok)
        self.assertIn("시간 초과", why)

    def test_empty_output_is_still_failure(self):
        cmd = _fake(self.tmp, "pass\n")
        ok, why = S.run_external(cmd, "PROMPT", 30, log_arg="--log-file", poll=0.2)
        self.assertFalse(ok)
        self.assertIn("아무것도 답하지 않았다", why)


class TestTimeoutWithoutLog(unittest.TestCase):
    def test_timeout_is_not_called_cannot_call(self):
        """🔴 «시간 초과» 를 «부르지 못했다» 와 가른다 — 한데 묶여 몫 소진이 «느리다» 로 읽혔다."""
        ok, why = S.run_external([sys.executable, "-c", "import time; time.sleep(30)"], "x", 1)
        self.assertFalse(ok)
        self.assertIn("시간 초과", why)
        self.assertNotIn("부르지 못했다", why)


class TestTimeoutHint(unittest.TestCase):
    """시간 초과 «그 순간» 에만 설정 열쇠를 안내한다 (`Q-250` · `SDD` §3.11.2).

    🔴 미리 재지 않는다 — 설정은 장치별인데 경고 기준선은 공유라 `검사 D35` 로 재면 헛경보가 난다.
    🔴 로그에 남기는 «까닭» 은 그대로다 — 실패율을 까닭별로 센다. 안내는 화면에만 붙는다.
    """

    def test_timeout_without_log_arg_names_the_key(self):
        hint = S.timeout_hint("시간 초과 — 180초에 끊었다", None)
        self.assertIsNotNone(hint)
        self.assertIn("log_file_arg", hint)

    def test_watched_timeout_says_nothing(self):
        self.assertIsNone(S.timeout_hint("시간 초과 — 180초에 끊었다", "--log-file"))

    def test_other_failures_say_nothing(self):
        self.assertIsNone(S.timeout_hint("검토자가 실패했다 — exit 1", None))
        self.assertIsNone(S.timeout_hint("몫 소진 — 초기화 12:00", None))

    def test_value_is_not_hardcoded(self):
        """값(`--log-file`)은 검토자마다 달라 설정이 준다 — 안내가 값을 적지 않는다."""
        self.assertNotIn("--log-file", S.timeout_hint("시간 초과 — 1초에 끊었다", None))


class TestReviewingLock(_Guarded):
    def _other_process(self) -> subprocess.Popen:
        return subprocess.Popen([sys.executable, "-c", "import time; time.sleep(30)"])

    def test_no_lock_is_not_reviewing(self):
        self.assertFalse(S.reviewing_now(self.repo()))

    def test_own_lock_is_not_counted(self):
        root = self.repo()
        with S.reviewing(root):
            self.assertFalse(S.reviewing_now(root))
        self.assertFalse(S._lock_dir(root).exists())    # 끝나면 표지도 빈 폴더도 치운다

    def test_live_other_process_is_reviewing(self):
        root = self.repo()
        p = self._other_process()
        try:
            d = S._lock_dir(root)
            d.mkdir(parents=True)
            (d / f"{p.pid}.pid").write_text(str(p.pid), encoding="utf-8")
            self.assertTrue(S.reviewing_now(root))
        finally:
            p.kill()
            p.wait()
        self.assertFalse(S.reviewing_now(root))
        self.assertFalse((S._lock_dir(root) / f"{p.pid}.pid").exists(), "죽은 표지를 안 치웠다")

    def test_old_lock_is_dead(self):
        """🔴 끊긴 회차가 남긴 표지가 검토를 영영 막으면 안 된다."""
        root = self.repo()
        p = self._other_process()
        try:
            d = S._lock_dir(root)
            d.mkdir(parents=True)
            f = d / f"{p.pid}.pid"
            f.write_text(str(p.pid), encoding="utf-8")
            old = time.time() - S.LOCK_MAX_AGE - 5
            os.utime(f, (old, old))
            self.assertFalse(S.reviewing_now(root))
        finally:
            p.kill()
            p.wait()

    def test_other_repo_is_not_blocked(self):
        root = self.repo()
        other = self.tmp / "other"
        (other / "documents").mkdir(parents=True)
        p = self._other_process()
        try:
            d = S._lock_dir(root)
            d.mkdir(parents=True)
            (d / f"{p.pid}.pid").write_text(str(p.pid), encoding="utf-8")
            self.assertFalse(S.reviewing_now(other))
        finally:
            p.kill()
            p.wait()


class TestRunOneGuards(_Guarded):
    def _rows(self, f: Path) -> list[dict]:
        if not f.exists():
            return []
        return [json.loads(l) for l in f.read_text(encoding="utf-8").splitlines() if l.strip()]

    def _hold_lock(self, root: Path) -> subprocess.Popen:
        p = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(30)"])
        d = S._lock_dir(root)
        d.mkdir(parents=True, exist_ok=True)
        (d / f"{p.pid}.pid").write_text(str(p.pid), encoding="utf-8")
        return p

    def test_inside_reviewer_is_silent_and_logged(self):
        import io
        from contextlib import redirect_stdout
        root, log = self.repo(), self.tmp / "log.jsonl"
        p = self._hold_lock(root)
        try:
            buf = io.StringIO()
            with mock.patch.object(S, "run_external", side_effect=AssertionError("불렀다")):
                with redirect_stdout(buf):
                    rc = S.run_one(root, CHAIN, "agy", 30, False, log=str(log))
        finally:
            p.kill()
            p.wait()
        self.assertEqual(rc, 0)
        # 🔴 화면에 «건너뛴다» 한 줄을 찍는다 (Q-485 · 2026-11-19) — 직접 회차에서 «건너뜀» 과 «돌지 않음» 을 가른다.
        #    hook 은 «건너뛴다» 가 든 줄을 말하지 않으므로 검토자 쪽 턴은 늘지 않는다(아래 `TestHookReentry`).
        said = buf.getvalue().strip()
        self.assertIn(MA.rendered("check_surface.reviewing_skip", rel=CHAIN), said)
        self.assertTrue(said.endswith(S.SKIP_TAG), said)
        self.assertEqual(len(said.splitlines()), 1)
        rows = self._rows(log)
        self.assertEqual(len(rows), 1)
        self.assertNotIn("failure", rows[0], "실패 줄에 섞이면 진짜 실패를 못 센다")
        self.assertIn("다른 검토가 도는 중", rows[0]["skipped"])      # [SR-45] — 건너뛴 사실은 남는다
        self.assertIn("at", rows[0])

    def test_sweep_sibling_is_not_blocked(self):
        """🔴 전수 병렬의 형제는 서로의 표지로 막히지 않는다."""
        root = self.repo()
        p = self._hold_lock(root)
        called = []
        try:
            with mock.patch.object(S, "run_external",
                                   lambda *a, **k: called.append(1) or (True, "ITEM C1 JUDGE No LINES -")):
                S.run_one(root, CHAIN, "agy", 30, False, sweep=True, defer_state=True)
        finally:
            p.kill()
            p.wait()
        self.assertEqual(called, [1])

    def test_quota_blocks_call_and_says_so(self):
        import io
        from contextlib import redirect_stdout
        root, log = self.repo(), self.tmp / "log.jsonl"
        S.mark_quota("agy --x", 600)
        buf = io.StringIO()
        with mock.patch.object(S, "run_external", side_effect=AssertionError("불렀다")):
            with redirect_stdout(buf):
                rc = S.run_one(root, CHAIN, "agy --x", 30, False, log=str(log))
        self.assertEqual(rc, 0)
        self.assertIn("몫 소진 중", buf.getvalue())
        self.assertTrue(MA.has_parts(buf.getvalue(), "check_surface.lines_unreviewed"), buf.getvalue())
        self.assertIn("몫 소진 중", self._rows(log)[0]["failure"])

    def test_lock_is_held_during_call(self):
        root = self.repo()
        seen = {}

        def fake(*a, **k):
            seen["files"] = [f.name for f in S._lock_dir(root).glob("*.pid")]
            return True, "ITEM C1 JUDGE No LINES -"

        with mock.patch.object(S, "run_external", fake):
            S.run_one(root, CHAIN, "agy", 30, False)
        self.assertEqual(seen["files"], [f"{os.getpid()}.pid"])
        self.assertFalse(any(S._lock_dir(root).glob("*.pid")))

    def test_log_arg_reaches_run_external(self):
        root = self.repo()
        seen = {}

        def fake(cmd, prompt, timeout, cwd=None, log_arg=None, **k):
            seen["log_arg"] = log_arg
            return True, "ITEM C1 JUDGE No LINES -"

        with mock.patch.object(S, "run_external", fake):
            S.run_one(root, CHAIN, "agy", 30, False, log_arg="--log-file")
        self.assertEqual(seen["log_arg"], "--log-file")


class TestHookReentry(unittest.TestCase):
    """같은 Stop 흐름에 다시 들어와도 «안 본 줄» 은 검토하고, 말하는 것은 «지적» 뿐이다
    ([DD-RM-51]<!--r518019415053--> 5 · 2026-11-12 고침).

    🔴 종전(`Q-247`)에는 재진입이면 아무것도 안 봤다 — 되먹임으로 이어진 턴의 사슬 문서가 검토 없이 빠졌다.
    🔴 되풀이 고리는 그대로 막힌다 — 건너뜀 · 실패 줄을 말하지 않는다(2026-09-13 실측의 고리).
    """

    def _main(self, payload: dict, stdout: str = "", rc: int = 0,
              raise_: Exception | None = None) -> tuple[int, list, list, str]:
        import io
        import subprocess as sp
        sys.path.insert(0, str(ROOT / "hooks"))
        import surface_check_notice as H
        looked, cmds = [], []

        def fake_run(cmd, **k):
            cmds.append(cmd)
            if raise_ is not None:
                raise raise_
            return sp.CompletedProcess(cmd, rc, stdout, "boom" if rc else "")

        out = io.StringIO()
        # 🔴 멈춤 열쇠를 «없음» 으로 묶는다 — 이 시험은 검토자 갈래를 재고, 이 저장소는 매 턴 검토를 멈췄다(Q-600)
        with mock.patch.object(sys, "stdin", io.StringIO(json.dumps(payload))), \
             mock.patch.object(H, "changed_chain_docs",
                               lambda root: looked.append(root) or ["documents/SDD/x.md"]), \
             mock.patch.object(H, "load_config", lambda root: {"cmd": "reviewer"}), \
             mock.patch.object(H, "pause_state", return_value=("", "")), \
             mock.patch.object(H, "session_edits", lambda p: None), \
             mock.patch.object(H, "coordinator_session", lambda p: False), \
             mock.patch.object(H, "_keep_reentry_failure", lambda *a: cmds.append(["kept", *a])), \
             mock.patch.object(H, "log_file", lambda root: root.parent / H.LOG_NAME), \
             mock.patch.object(H.subprocess, "run", fake_run), mock.patch.object(H, "run_checker", fake_run), \
             mock.patch.object(sys, "stdout", out), mock.patch.object(sys, "stderr", out):
            code = H.main()
        return code, looked, cmds, out.getvalue()

    def test_reentered_still_looks_and_marks_the_call(self):
        _, looked, cmds, _ = self._main({"stop_hook_active": True, "cwd": str(ROOT)},
                                        stdout="[표면] documents/SDD/x.md (SDD §1) — 물음 2 · 지적 0\n")
        self.assertEqual(len(looked), 1, "다시 들어왔는데 바뀐 문서를 안 봤다")
        self.assertIn("--reentry", cmds[0])

    def test_reentered_speaks_only_on_findings(self):
        _, _, _, said = self._main({"stop_hook_active": True, "cwd": str(ROOT)},
                                   stdout="[표면] documents/SDD/x.md (SDD §1) — 물음 2 · 지적 1\n  [위반] C1 §1 — Yes\n")
        self.assertIn("[위반] C1", said)

    def test_reentered_skip_is_silent(self):
        """🔴 고리를 막는 쪽 — 몫 소진 건너뜀을 다시 말하면 Stop 마다 되풀이된다."""
        _, _, _, said = self._main({"stop_hook_active": True, "cwd": str(ROOT)},
                                   stdout="[표면] 몫 소진 중 — 초기화 20:00 까지 부르지 않는다 — x 의 3줄이 «검토 없이» 지나갔다\n")
        self.assertNotIn("검토 없이", said)

    def test_reentered_crash_is_kept_not_said(self):
        _, _, cmds, said = self._main({"stop_hook_active": True, "cwd": str(ROOT)}, rc=1)
        self.assertFalse(MA.has_parts(said, "H10.checker_failed"), said)
        self.assertTrue(any(c[0] == "kept" for c in cmds))

    def test_reentered_cannot_call_is_kept_not_said(self):
        """검사기를 «부르지도» 못한 갈래(`OSError` · 시간 초과)도 재진입에서는 기록만 (2026-11-19 · 분석 `B72`)."""
        import subprocess as sp
        for err in (OSError("no exe"), sp.TimeoutExpired("x", 1)):
            _, _, cmds, said = self._main({"stop_hook_active": True, "cwd": str(ROOT)}, raise_=err)
            self.assertFalse(MA.has_parts(said, "H10.checker_uncallable"), f"{type(err).__name__} 를 재진입에서 말했다")
            self.assertTrue(any(c[0] == "kept" for c in cmds), f"{type(err).__name__} 를 기록하지 않았다")

    def test_first_stop_says_cannot_call(self):
        """대조군 — 첫 Stop 은 «부르지 못했다» 를 말한다."""
        _, _, cmds, said = self._main({"stop_hook_active": False, "cwd": str(ROOT)}, raise_=OSError("no exe"))
        self.assertIn("부르지 못했다", said)
        self.assertFalse(any(c[0] == "kept" for c in cmds))

    def test_reviewing_skip_line_is_not_said(self):
        """검사기가 찍는 «다른 검토가 도는 중 — 건너뛴다» 줄을 hook 은 말하지 않는다 (Q-485).

        🔴 검토자 «안» 의 hook 이 되먹임을 내면 그 턴이 늘어 몫을 더 쓴다([DD-RM-51] 1).
        """
        line = f"[표면] {S.REVIEWING_WHY} — 건너뛴다 (documents/SDD/x.md)\n"
        for active in (False, True):
            code, _, _, said = self._main({"stop_hook_active": active, "cwd": str(ROOT)}, stdout=line)
            self.assertNotIn("건너뛴다", said)
            self.assertEqual(code, 0)

    def test_first_stop_says_skips_as_before(self):
        """대조군 — 첫 Stop 은 종전대로 건너뜀도 말한다."""
        _, looked, cmds, said = self._main({"stop_hook_active": False, "cwd": str(ROOT)},
                                           stdout="[표면] 몫 소진 중 — x 의 3줄이 «검토 없이» 지나갔다\n")
        self.assertEqual(len(looked), 1)
        self.assertNotIn("--reentry", cmds[0])
        self.assertIn("검토 없이", said)


class TestHookPassesLogArg(unittest.TestCase):
    def test_hook_forwards_config_key(self):
        src = (ROOT / "hooks" / "surface_check_notice.py").read_text(encoding="utf-8")
        self.assertIn('cfg.get("log_file_arg")', src)
        self.assertIn('--log-file-arg=', src)

    def test_value_starting_with_dashes_is_accepted(self):
        """🔴 값이 `--log-file` 이다 — 따로 넘기면 argparse 가 «옵션» 으로 읽고 거절한다.

        2026-09-13 에 문자열만 보는 시험이 통과한 채로 실호출에서 `expected one argument` 로 죽었다.
        hook 이 넘기는 «그 꼴» 을 실제로 해석시킨다.
        """
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "documents" / "SDD").mkdir(parents=True)
            (root / CHAIN).write_text(BODY, encoding="utf-8")
            r = subprocess.run([sys.executable, str(ROOT / "scripts" / "check_surface.py"),
                                "--root", str(root), "--file", CHAIN, "--dry-run",
                                "--log-file-arg=--log-file"],
                               capture_output=True, text=True, encoding="utf-8", errors="replace")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertNotIn("expected one argument", r.stderr)

    def test_sweep_child_gets_joined_form(self):
        src = (ROOT / "scripts" / "check_surface.py").read_text(encoding="utf-8")
        self.assertIn('f"--log-file-arg={a.log_file_arg}"', src)


if __name__ == "__main__":
    unittest.main()


class TestReentryMarkOnLogRows(unittest.TestCase):
    """재진입 회차의 기록 행에는 표지가 선다 — 화면에 말하지 않으므로 기록이 유일한 흔적이다(A2)."""

    def test_row_carries_reentry_mark_only_when_set(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "a.jsonl"
            with mock.patch.object(S, "_REENTRY", True):
                S.keep_failure(str(log), "x.md", "x.md", "몫 소진 중", 1, 1, "r")
            with mock.patch.object(S, "_REENTRY", False):
                S.keep_failure(str(log), "x.md", "x.md", "몫 소진 중", 1, 1, "r")
            rows = [json.loads(l) for l in log.read_text(encoding="utf-8").splitlines()]
        self.assertTrue(rows[0].get(S.REENTRY_KEY))
        self.assertNotIn(S.REENTRY_KEY, rows[1])
