# -*- coding: utf-8 -*-
"""검사기 한 실행을 프로세스 둘로 흩는다 (감시 설계 `§2.3` «한 실행을 프로세스 둘로 흩는다» · `Q-434`).

무엇을 지키나 — 셋이다.
  · **흩어도 결과가 한 덩이와 같다** — 지적의 차례까지. 흩지 않은 `run` 이 기준이다.
  · **한 덩이는 «문서 고리» 다음 «저장소 전체 검사» 의 차례다** — 부모가 그 차례로 이어 붙인다.
  · **자식이 실패하면 부모가 그 몫을 스스로 돌린다** — 결과는 같고, 표준 오류에 한 줄을 남긴다.

모듈로 부르는 `run` · `run_one` 은 흩지 않는다 — 시험과 hook 이 그것을 수십 번 부른다.

경위: documents/Works/check_scatter_q434/
"""
from __future__ import annotations

import contextlib
import io
import unittest

import helpers  # noqa: F401 — `scripts/` 를 sys.path 에 넣는다
from helpers import TempRepo

import check_docs as C

# 문서 고리 쪽 지적(`E3` 깨진 링크)과 저장소 전체 쪽 지적(`D1` 빈 폴더)이 함께 나는 저장소
BROKEN = "# 제목\n\n[없는 곳](nowhere.md) 을 가리킨다.\n"


def _rows(findings):
    return [(f.code, f.path, f.line, f.message) for f in findings]


class _Repo(unittest.TestCase):
    def setUp(self):
        self.r = TempRepo().__enter__()
        self.r.doc("documents/a.md", BROKEN)
        self.r.doc("documents/b.md", "# 둘째\n\n본문이다.\n")
        (self.r.root / "documents" / "empty").mkdir()

    def tearDown(self):
        self.r.__exit__(None, None, None)

    def quiet(self, fn, *a, **kw):
        err = io.StringIO()
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(err):
            out = fn(*a, **kw)
        return out, err.getvalue()


class PiecesKeepOrder(_Repo):
    """한 덩이 = 문서 고리 + 저장소 전체 검사(그 차례)."""

    def test_whole_is_docs_then_repo(self):
        whole, _ = self.quiet(C.run, self.r.root, "documents")
        with C.run_scope():
            a, _ = self.quiet(C._run_docs, self.r.root, "documents", C.Thresholds())
        with C.run_scope():
            b, _ = self.quiet(C._run_repo, self.r.root, "documents", C.Thresholds())
        self.assertEqual(_rows(whole), _rows(a) + _rows(b))
        self.assertTrue(a and b, "두 조각 모두 지적을 내야 차례를 견줄 수 있다")


class ScatteredEqualsWhole(_Repo):
    """흩은 결과가 흩지 않은 `run` 과 같다 — 자식 프로세스를 실제로 띄운다."""

    def test_scattered_equals_run(self):
        whole, _ = self.quiet(C.run, self.r.root, "documents")
        got, err = self.quiet(C.run_scattered, self.r.root, "documents")
        self.assertEqual(_rows(whole), _rows(got))
        self.assertNotIn("흩기", err, "자식이 성공하면 되돌아간 알림이 없다")


class _BrokenPool:
    """띄우기부터 실패하는 프로세스 풀 — 장치 문제를 흉내 낸다."""

    def __init__(self, *a, **kw):
        raise OSError("프로세스를 띄울 수 없다(시험)")


class _FailingFuture:
    def result(self):
        raise RuntimeError("자식이 죽었다(시험)")


class _DyingPool:
    """띄우기는 되고 결과에서 실패하는 프로세스 풀."""

    def __init__(self, *a, **kw):
        pass

    def submit(self, *a, **kw):
        return _FailingFuture()

    def shutdown(self, *a, **kw):
        pass


class FallbackWhenChildFails(_Repo):
    """자식이 실패하면 부모가 그 몫을 돌린다 — 결과는 같다."""

    def _with_pool(self, pool):
        keep = C.ProcessPoolExecutor
        C.ProcessPoolExecutor = pool
        try:
            return self.quiet(C.run_scattered, self.r.root, "documents")
        finally:
            C.ProcessPoolExecutor = keep

    def test_pool_cannot_start(self):
        whole, _ = self.quiet(C.run, self.r.root, "documents")
        got, err = self._with_pool(_BrokenPool)
        self.assertEqual(_rows(whole), _rows(got))
        self.assertIn("흩기", err)

    def test_child_dies(self):
        whole, _ = self.quiet(C.run, self.r.root, "documents")
        got, err = self._with_pool(_DyingPool)
        self.assertEqual(_rows(whole), _rows(got))
        self.assertIn("흩기", err)


class ModuleEntryNotScattered(_Repo):
    """모듈 입구 `run` 은 프로세스를 띄우지 않는다."""

    def test_run_does_not_use_pool(self):
        keep = C.ProcessPoolExecutor
        C.ProcessPoolExecutor = _BrokenPool
        try:
            _, err = self.quiet(C.run, self.r.root, "documents")
        finally:
            C.ProcessPoolExecutor = keep
        self.assertNotIn("흩기", err)


if __name__ == "__main__":
    unittest.main()
