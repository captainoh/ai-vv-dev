# -*- coding: utf-8 -*-
"""번호 장부 — 조정자가 스크립트로 발급하고 들이기 검사가 장부 밖 번호를 막는다 (W20 · 2026-11-14).

🔴 이 시험이 지키는 것 ([DD-RM-79] · [DD-RM-80] · [SR-209] · [SR-210] · [SR-211]).

  호출자를 모르면 쓰지 않는다 · 주인이 아니면 거부하고 `claim --takeover` 를 가리킨다.
  발급 하나 = 파일 하나 · 배타 생성 — 동시에 받아도 번호가 겹치지 않는다.
  커밋 전 발급은 git 의 미커밋으로 보이지 않고, 커밋본을 든 가지의 앞으로 감기가 통과한다.
  들이기 검사는 등록된 병렬 가지에서만 장부 밖 번호를 막고, 그 밖에서는 이유와 함께 건너뛴다.
  열린 가지와 같은 파일이면 가지를 열지 않는다 — 넘긴 사유는 장부 · 목록 · 검사에 남는다.
  `검사 D55` 는 장부가 발급한 대기열 번호를 «발급됨» 으로 센다.
"""

from __future__ import annotations

import io
import os
import subprocess
import tempfile
import threading
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

import helpers  # noqa: F401 — `scripts/` · `hooks/` 를 sys.path 에 넣는다

import number_ledger as L

ROW = "| {a} | `{n}` | {a} |  | 수동 | [x.md](x.md) | {a} · 시험 | 1 |\n"
HEAD = "# Tag\n\n| 별명 | 번호 | 문서명 | 메모 | auto | 파일 | 절 | 참조 |\n|---|---|---|---|---|---|---|---|\n"


def git(cwd: Path, *args: str) -> str:
    r = subprocess.run(["git", "-C", str(cwd), *args], capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    if r.returncode:
        raise RuntimeError(f"git {args}: {r.stderr}")
    return r.stdout


def run(*argv: str) -> tuple[int, str]:
    buf = io.StringIO()
    with redirect_stdout(buf):
        rc = L.main(list(argv))
    return rc, buf.getvalue()


class Repo:
    """임시 저장소 — 원래 작업 폴더 하나와 떼어 낸 작업 폴더."""

    def __init__(self, tmp: Path):
        self.orig = tmp / "orig"
        self.orig.mkdir()
        git(self.orig, "init", "-q", "-b", "main")
        git(self.orig, "config", "user.email", "t@t")
        git(self.orig, "config", "user.name", "t")
        git(self.orig, "config", "core.autocrlf", "false")
        (self.orig / ".gitignore").write_text(".ledger/pending/\n", encoding="utf-8")
        d = self.orig / "documents"
        (d / "Implementation" / "U" / "F" / "feature_task").mkdir(parents=True)
        (d / "Implementation" / "U" / "F" / "feature_task" / "phase_01.md").write_text("x\n", encoding="utf-8")
        (d / "Tag.md").write_text(HEAD + ROW.format(a="SR-2", n="100000000002"), encoding="utf-8")
        (self.orig / "shared.md").write_text("s\n", encoding="utf-8")
        git(self.orig, "add", "-A")
        git(self.orig, "commit", "-qm", "base")

    def worktree(self, name: str) -> Path:
        wt = self.orig.parent / name
        git(self.orig, "worktree", "add", "-q", "-b", name, str(wt))
        return wt


class Base(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)
        self.repo = Repo(self.tmp)
        self.env = mock.patch.dict(os.environ, {L.SESSION_ENV: "local_coord"})
        self.env.start()
        # 발급 최대는 저장소 전체를 훑는다 — 여기서는 고정값으로 갈음하고, 실물 읽기는 따로 잰다
        self.issued = mock.patch.object(L, "issued_max", side_effect=lambda o, k, a, f: (
            {"Q": 435, "SR": 208, "OC": 41, "DD": 78, "Phase": 1}[k], {"OC": 4}.get(k, 2)))
        self.issued.start()

    def tearDown(self):
        self.issued.stop()
        self.env.stop()
        self._tmp.cleanup()

    def root(self) -> str:
        return str(self.repo.orig)


class CallerAndOwner(Base):
    def test_unknown_caller_writes_nothing(self):
        with mock.patch.dict(os.environ, {L.SESSION_ENV: ""}):
            rc, out = run("--root", self.root(), "claim")
        self.assertEqual(rc, L.EXIT_REFUSE)
        self.assertIn("호출자를 알 수 없다", out)
        self.assertFalse((self.repo.orig / L.LEDGER).exists())

    def test_marker_file_is_second_source(self):
        with mock.patch.dict(os.environ, {L.SESSION_ENV: ""}):
            cwd = os.getcwd()
            os.chdir(self.tmp)
            try:
                (self.tmp / L.MARKER).write_text("local_marker\n", encoding="utf-8")
                rc, _ = run("--root", self.root(), "claim")
            finally:
                os.chdir(cwd)
        self.assertEqual(rc, 0)
        self.assertEqual(L.read_json(L.pend(self.repo.orig) / L.OWNER)["owner"], "local_marker")

    def test_other_session_refused_with_takeover_hint(self):
        run("--root", self.root(), "claim")
        run("--root", self.root(), "open-branch", "w1")
        with mock.patch.dict(os.environ, {L.SESSION_ENV: "local_new"}):
            rc, out = run("--root", self.root(), "reserve", "Q", "--branch", "w1")
            self.assertEqual(rc, L.EXIT_REFUSE)
            self.assertIn("claim --takeover", out)
            rc, _ = run("--root", self.root(), "claim", "--takeover")
            self.assertEqual(rc, 0)
            rc, out = run("--root", self.root(), "reserve", "Q", "--branch", "w1")
        self.assertEqual((rc, out.strip()), (0, "Q-436"))
        own = L.read_json(L.pend(self.repo.orig) / L.OWNER)
        self.assertEqual(own["owner"], "local_new")
        self.assertEqual(own["previous"][0]["owner"], "local_coord")


class Reserve(Base):
    def setUp(self):
        super().setUp()
        run("--root", self.root(), "claim")
        run("--root", self.root(), "open-branch", "w1")

    def test_unregistered_branch_refused(self):
        rc, out = run("--root", self.root(), "reserve", "SR", "--branch", "nope")
        self.assertEqual(rc, L.EXIT_REFUSE)
        self.assertIn("open-branch nope", out)

    def test_five_kinds_and_widths(self):
        got = [run("--root", self.root(), *args)[1].strip() for args in (
            ("reserve", "Q", "--branch", "w1"), ("reserve", "SR", "--branch", "w1"),
            ("reserve", "OC", "--branch", "w1"), ("reserve", "DD", "--branch", "w1", "--abbr", "RM"),
            ("reserve", "Phase", "--branch", "w1", "--feature", "U/F"),
            ("reserve", "Q", "--branch", "w1"))]
        self.assertEqual(got, ["Q-436", "SR-209", "OC-0042", "DD-RM-79", "Phase-U.F-2", "Q-437"])
        files = sorted(p.stem for p, _ in L.entries(self.repo.orig, committed=False))
        self.assertEqual(files, sorted(got))

    def test_concurrent_reserves_never_collide(self):
        out: list[str] = []
        lock = threading.Lock()

        def take():
            for _ in range(40):
                buf = io.StringIO()
                with redirect_stdout(buf):
                    L.main(["--root", self.root(), "reserve", "Q", "--branch", "w1"])
                with lock:
                    out.append(buf.getvalue().strip())

        ts = [threading.Thread(target=take) for _ in range(2)]
        [t.start() for t in ts]
        [t.join() for t in ts]
        self.assertEqual(len(out), 80)
        self.assertEqual(len(set(out)), 80)

    def test_pending_is_not_uncommitted_change(self):
        run("--root", self.root(), "reserve", "Q", "--branch", "w1")
        self.assertEqual(git(self.repo.orig, "status", "--porcelain", "--untracked-files=all"), "")

    def test_release_only_uncommitted(self):
        run("--root", self.root(), "reserve", "Q", "--branch", "w1")
        rc, _ = run("--root", self.root(), "release", "Q-436")
        self.assertEqual(rc, 0)
        self.assertEqual(L.entries(self.repo.orig, committed=False), [])
        self.assertEqual(run("--root", self.root(), "reserve", "Q", "--branch", "w1")[1].strip(), "Q-436")


class Landing(Base):
    """들이기 — land · Ledger 커밋 · 앞으로 감기 · 들이기 검사."""

    def setUp(self):
        super().setUp()
        self.wt = self.repo.worktree("w1")
        run("--root", self.root(), "claim")
        run("--root", self.root(), "open-branch", "w1")

    def write_number(self, alias: str, num: str):
        tag = self.wt / "documents" / "Tag.md"
        tag.write_text(tag.read_text(encoding="utf-8") + ROW.format(a=alias, n=num), encoding="utf-8")
        git(self.wt, "add", "-A")
        git(self.wt, "commit", "-qm", f"use {alias}")

    def test_unledgered_number_blocked(self):
        self.write_number("SR-209", "100000000209")
        rc, out = run("--root", str(self.wt), "check")
        self.assertEqual(rc, 1)
        self.assertIn("SR-209 는 장부에 이 가지(w1) 몫으로 없다", out)

    def test_other_branch_number_blocked(self):
        run("--root", self.root(), "open-branch", "w2")
        alias = run("--root", self.root(), "reserve", "SR", "--branch", "w2")[1].strip()
        self.write_number(alias, "100000000209")
        rc, out = run("--root", str(self.wt), "check")
        self.assertEqual(rc, 1)
        self.assertIn("(장부는 w2 몫)", out)

    def test_ledgered_number_passes_and_lands_by_ff(self):
        alias = run("--root", self.root(), "reserve", "SR", "--branch", "w1")[1].strip()
        self.write_number(alias, "100000000209")
        rc, out = run("--root", str(self.wt), "check")
        self.assertEqual(rc, 0, out)
        self.assertIn("아직 커밋본 자리에 없다", out)          # land 전 warning
        run("--root", str(self.wt), "land")
        git(self.wt, "add", "-A")
        git(self.wt, "commit", "-qm", "Ledger: SR-209")
        rc, out = run("--root", str(self.wt), "check")
        self.assertEqual(rc, 0, out)
        self.assertNotIn("warning", out)
        git(self.repo.orig, "merge", "--ff-only", "w1")       # 커밋 전 장부가 있어도 감기가 통과한다
        self.assertTrue((self.repo.orig / L.LEDGER / "root" / f"{alias}.json").is_file())
        self.assertEqual(L.cleanup(self.repo.orig), [alias])   # 커밋본이 생기면 정리된다

    def test_unused_number_warns(self):
        run("--root", self.root(), "reserve", "Q", "--branch", "w1")
        rc, out = run("--root", str(self.wt), "check")
        self.assertEqual(rc, 0)
        self.assertIn("Q-436 는 이 가지 몫으로 나갔는데 문서에 안 쓰였다", out)

    def test_new_phase_file_needs_ledger(self):
        p = self.wt / "documents" / "Implementation" / "U" / "F" / "feature_task" / "phase_02.md"
        p.write_text("x\n", encoding="utf-8")
        rc, out = run("--root", str(self.wt), "check")
        self.assertEqual(rc, 1)
        self.assertIn("Phase-U.F-2", out)

    def test_skip_reasons(self):
        self.assertIsNone(L.skip_reason(self.wt))
        other = self.repo.worktree("pingpong")
        self.assertIn("병렬 가지가 아니다", L.skip_reason(other))
        (self.tmp / "b").mkdir()
        bare = Repo(self.tmp / "b")
        self.assertIn("장부가 없다", L.skip_reason(bare.orig))


class Candidates(Base):
    def setUp(self):
        super().setUp()
        run("--root", self.root(), "claim")
        for b in ("w1", "w2"):
            wt = self.repo.worktree(b)
            (wt / "shared.md").write_text(b + "\n", encoding="utf-8")
            (wt / "CHANGELOG.md").write_text(b + "\n", encoding="utf-8")
            git(wt, "add", "-A")
            git(wt, "commit", "-qm", b)
        run("--root", self.root(), "open-branch", "w1")

    def test_overlap_refused_then_recorded(self):
        rc, out = run("--root", self.root(), "open-branch", "w2")
        self.assertEqual(rc, L.EXIT_REFUSE)
        self.assertIn("shared.md", out)
        self.assertNotIn("CHANGELOG.md", out)                  # 사슬 층 변경이력은 겹침이 아니다
        rc, _ = run("--root", self.root(), "open-branch", "w2", "--allow-overlap", "사람 결정")
        self.assertEqual(rc, 0)
        self.assertIn("사유: 사람 결정", run("--root", self.root(), "list")[1])
        wt2 = self.tmp / "w2"
        self.assertIn("사유: 사람 결정", run("--root", str(wt2), "check")[1])

    def test_candidates_report_overlap_with_confidence(self):
        run("--root", self.root(), "open-branch", "w2", "--allow-overlap", "x")
        out = run("--root", self.root(), "candidates")[1]
        self.assertIn("w1 · w2: 겹침: shared.md (확신도 높음)", out)


class D55AndHook(Base):
    def test_ledger_queue_numbers(self):
        run("--root", self.root(), "claim")
        run("--root", self.root(), "open-branch", "w1")
        run("--root", self.root(), "reserve", "Q", "--branch", "w1")
        self.assertEqual(L.ledger_queue_numbers(self.repo.orig), {436})

    def test_hook_lines(self):
        import session_handoff_notice as H
        self.assertEqual(H.ledger_lines(self.repo.orig), [])
        run("--root", self.root(), "claim")
        run("--root", self.root(), "open-branch", "main")
        lines = H.ledger_lines(self.repo.orig)
        self.assertIn("주인 조정자 local_coord", lines[0])
        self.assertIn("병렬 가지다", lines[1])


class RealIssued(unittest.TestCase):
    """실물 저장소에서 발급 최대를 닻 방식으로 읽는다 — 고정값 없이."""

    def test_reads_this_repository(self):
        root = Path(__file__).resolve().parent.parent
        sr, w = L.issued_max(root, "SR", "", "")
        self.assertGreaterEqual(sr, 211)
        oc, w2 = L.issued_max(root, "OC", "", "")
        self.assertEqual(w2, 4)
        self.assertGreaterEqual(oc, 41)


if __name__ == "__main__":
    unittest.main()
