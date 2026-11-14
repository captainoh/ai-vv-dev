# -*- coding: utf-8 -*-
"""검사기 한 실행 안의 경로 풀기 · 문서 훑기 캐시 (감시 설계 `§2.3` · `Q-417`).

무엇을 지키나 — 셋이다.
  · **수명은 «한 실행» 이다** — 두 실행 사이에 더한 문서를 다음 실행이 본다.
    실행 밖(생성기 · hook 이 모듈로 부르는 자리)에서는 기억하지 않는다.
  · **훑은 목록은 사본이다** — 받은 쪽이 목록을 고쳐도 같은 실행의 다음 훑기에 번지지 않는다.
  · **검사 함수 안에 맨 `.resolve()` 가 없다** — 모두 도우미 `resolved()` 를 거친다.
    맨 호출이 다시 생기면 경로 풀기가 실행마다 되풀이로 돌아간다.

경위: documents/Works/check_resolve_q417/
"""
from __future__ import annotations

import ast
import contextlib
import io
import unittest
from pathlib import Path

import helpers  # noqa: F401 — `scripts/` 를 sys.path 에 넣는다
from helpers import TempRepo

import check_docs as C

# 실행 «밖» 에서만 도는 자리 — 모듈 자리 찾기 · 명령줄 입구. 도우미를 거치지 않아도 된다.
OUTSIDE_RUN = {"main"}


class PathCacheLifetime(unittest.TestCase):
    """경로 풀기 · 문서 훑기의 기억은 «한 실행» 만 산다."""

    def setUp(self):
        self.r = TempRepo().__enter__()
        self.r.doc("documents/x.md", "# 제목\n\n본문이다.\n")
        self.docs = self.r.root / "documents"

    def tearDown(self):
        self.r.__exit__(None, None, None)

    def _run(self):
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            return C.run(self.r.root, "documents")

    def test_doc_added_between_runs_is_seen(self):
        """🔴 두 실행 사이에 더한 문서를 다음 실행이 본다 — 훑은 목록이 실행을 넘어 살지 않는다."""
        self.assertNotIn("documents/y.md", {f.path for f in self._run()})
        self.r.doc("documents/y.md", "# 제목\n\n```\n안 닫힌 펜스\n")
        self.assertIn(("E2", "documents/y.md"), {(f.code, f.path) for f in self._run()})

    def test_walk_is_remembered_within_a_run_and_handed_out_as_a_copy(self):
        """실행 안에서는 한 번 훑고 «사본» 을 준다 — 받은 쪽이 고쳐도 번지지 않는다."""
        with C.run_scope():
            a = C.iter_docs(self.docs)
            a.clear()
            self.r.doc("documents/z.md", "# 실행 중에 생긴 파일\n")   # 실행 안에서는 쓰지 않는다는 전제를 일부러 깬다
            b = C.iter_docs(self.docs)
        self.assertIn(self.docs / "x.md", b)
        self.assertNotIn(self.docs / "z.md", b)        # 기억한 목록이다 — 다시 훑지 않았다

    def test_outside_a_run_walk_and_resolve_are_fresh(self):
        """실행 밖에서는 기억하지 않는다 — 생성기 · hook 이 쓴 뒤 다시 읽으면 새 것이 보인다."""
        self.assertNotIn(self.docs / "w.md", C.iter_docs(self.docs))
        self.r.doc("documents/w.md", "# 새 문서\n")
        self.assertIn(self.docs / "w.md", C.iter_docs(self.docs))
        self.assertEqual(C.resolved(self.docs / "w.md"), (self.docs / "w.md").resolve())
        self.assertEqual(C._RESOLVE_CACHE, {})

    def test_resolve_is_remembered_within_a_run(self):
        """실행 안에서 같은 경로 글자는 한 번만 푼다 · 실행이 끝나면 비운다."""
        p = self.docs / ".." / "documents" / "x.md"
        with C.run_scope():
            self.assertEqual(C.resolved(p), (self.docs / "x.md").resolve())
            self.assertIn(str(p), C._RESOLVE_CACHE)
        self.assertEqual(C._RESOLVE_CACHE, {})


class NoBareResolveInCheckFunctions(unittest.TestCase):
    """🔴 검사 함수 안에 맨 `.resolve()` 가 없다 — 모두 `resolved()` 를 거친다."""

    def test_no_bare_resolve(self):
        src = Path(C.__file__).read_text(encoding="utf-8")
        tree = ast.parse(src)
        bad = []
        for fn in ast.walk(tree):
            if not isinstance(fn, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            if fn.name in OUTSIDE_RUN or fn.name == "resolved":
                continue
            for node in ast.walk(fn):
                if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                        and node.func.attr == "resolve" and not node.args
                        and "__file__" not in ast.unparse(node.func.value)):
                    bad.append(f"{fn.name}:{node.lineno}")
        self.assertEqual(sorted(set(bad)), [], "맨 .resolve() — resolved() 로 바꾼다")


if __name__ == "__main__":
    unittest.main()
