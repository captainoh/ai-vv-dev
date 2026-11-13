# -*- coding: utf-8 -*-
"""검사기 한 실행 안의 캐시 · 묶음 검사 8단계가 보는 루트 (감시 설계 `§2.3` · `Q-240` · 묶음 `W8`).

무엇을 지키나 — 둘이다.
  · **캐시의 수명은 «한 실행» 이다** — 실행 입구(`run` · `run_one`)마다 비운다.
    한 프로세스에서 문서를 고쳐 쓰고 다시 부르는 쪽(시험 · 모듈로 부르는 hook)이
    낡은 판정을 받으면 안 된다. 캐시가 돌려준 값을 검사가 고쳐 써도 다음 읽기에 번지지 않는다.
  · **8단계는 하위 저장소 루트만 본다** — 주 루트는 3단계가 기준선 대조와 함께 본다.
    손으로 부르는 `--all-roots` 는 그대로 주 루트까지 본다.

경위: documents/Works/check_speed_w8/
"""
from __future__ import annotations

import contextlib
import io
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import helpers  # noqa: F401 — `scripts/` 를 sys.path 에 넣는다
from helpers import TempRepo, codes

import check_all as A
import check_docs as C

ENTRY_BODY = "# 진입\n\n| 절 | 파일 |\n|---|---|\n| §1 | [조각](node/a.md) |\n"


def _entry(r: TempRepo, declared: bool) -> None:
    """`node.md` — `entrypoint: directory` 를 선언하면 옆 폴더 `node/` 의 진입점이 된다."""
    fm = "---\ntype: reference\nupdated: 2026-11-13\nstatus: reviewed\n"
    if declared:
        fm += "entrypoint: directory\n"
    fm += "---\n\n"
    p = r.root / "documents" / "node.md"
    p.write_text(fm + ENTRY_BODY, encoding="utf-8")


class RunCacheLifetime(unittest.TestCase):
    """캐시는 «한 실행» 만 산다."""

    def setUp(self):
        self.r = TempRepo().__enter__()
        self.r.doc("documents/x.md", "# 제목\n\n본문이다.\n")
        (self.r.root / "documents" / "node").mkdir()
        self.r.doc("documents/node/a.md", "# 조각\n\n본문이다.\n")
        self.docs = self.r.root / "documents"

    def tearDown(self):
        self.r.__exit__(None, None, None)

    def _run(self):
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            return C.run(self.r.root, "documents")

    def test_two_runs_give_the_same_findings(self):
        """같은 입력이면 두 번 부른 `run` 의 결과가 같다 — 캐시가 결과를 바꾸지 않는다."""
        _entry(self.r, declared=True)
        a = [(f.code, f.path, f.line) for f in self._run()]
        b = [(f.code, f.path, f.line) for f in self._run()]
        self.assertEqual(a, b)

    def test_entry_declared_between_runs_is_seen(self):
        """🔴 두 실행 사이에 진입점 선언을 더하면 다음 실행이 새로 읽는다.

        종전 `_ENTRY_CACHE` 는 비우는 자리가 없어, 같은 프로세스의 둘째 실행이
        첫 실행의 «진입점 없음» 을 그대로 읽었다.
        """
        _entry(self.r, declared=False)
        self._run()
        self.assertNotIn(self.docs / "node", C.entry_dirs(self.r.root, self.docs))
        _entry(self.r, declared=True)
        self._run()
        self.assertIn(self.docs / "node", C.entry_dirs(self.r.root, self.docs))
        self.assertIn(self.docs / "node", C.section_node_dirs(self.r.root, self.docs))

    def test_rewritten_doc_is_read_fresh_by_run_one(self):
        """🔴 `run_one` 도 실행 입구다 — 고쳐 쓴 문서를 다음 부름이 새로 읽는다(hook `H2` 가 모듈로 부른다)."""
        f = self.r.doc("documents/y.md", "# 제목\n\n```\n안 닫힌 펜스\n")
        self.assertIn("E2", codes(C.run_one(self.r.root, f)))
        f.write_text(f.read_text(encoding="utf-8") + "```\n", encoding="utf-8")
        self.assertNotIn("E2", codes(C.run_one(self.r.root, f)))

    def test_mutating_a_loaded_doc_does_not_leak(self):
        """캐시가 돌려준 값을 고쳐 써도 같은 실행의 다음 읽기에 번지지 않는다.

        `run_one` 은 `is_new` 를, 배포 자리 검사는 `rel` 을 고쳐 쓴다.
        """
        f = self.docs / "x.md"
        with C.run_scope():
            a = C.load(f, self.r.root)
            a.rel = "다른/자리.md"
            a.is_new = True
            b = C.load(f, self.r.root)
        self.assertEqual(b.rel, "documents/x.md")
        self.assertFalse(b.is_new)

    def test_outside_a_run_load_reads_fresh(self):
        """실행 밖에서 부른 `load`(생성기 · hook)는 캐시를 쓰지 않는다 — 매번 새로 읽는다."""
        f = self.docs / "x.md"
        self.assertEqual(C.load(f, self.r.root).lines[0], "---")
        f.write_text("# 고친 제목\n", encoding="utf-8")
        self.assertEqual(C.load(f, self.r.root).lines[0], "# 고친 제목")


def _git(root: Path, *a: str) -> None:
    subprocess.run(["git", *a], cwd=str(root), capture_output=True, check=True)


class Step8SeesOnlySubtreeRoots(unittest.TestCase):
    """8단계는 하위 저장소 루트만 본다."""

    def test_check_all_step_8_passes_subroots_only(self):
        step8 = next(o for label, _, o in A.CHECKS if label.startswith("8)"))
        self.assertIn("--subroots-only", step8)
        self.assertIn("--all-roots", step8)

    def test_subroots_only_drops_the_main_root(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            for d in ("documents", "sub/documents"):
                (root / d).mkdir(parents=True)
            (root / "documents" / "a.md").write_text("# 주\n", encoding="utf-8")
            (root / "sub" / "documents" / "b.md").write_text("# 하위\n", encoding="utf-8")
            _git(root, "init", "-q")
            _git(root, "add", "-A")
            script = Path(C.__file__)
            both = subprocess.run([sys.executable, str(script), "--root", str(root), "--all-roots"],
                                  capture_output=True, text=True, encoding="utf-8")
            sub = subprocess.run([sys.executable, str(script), "--root", str(root), "--all-roots",
                                  "--subroots-only"], capture_output=True, text=True, encoding="utf-8")
            self.assertIn("문서 루트 2개", both.stdout)          # 손으로 부르면 그대로 둘 다
            self.assertNotIn("--subroots-only", sub.stderr)       # 모르는 인자가 아니다
            main_docs = str(root / "documents")
            self.assertNotIn(f"{main_docs} —", sub.stdout)
            self.assertIn("sub", sub.stdout)


if __name__ == "__main__":
    unittest.main()
