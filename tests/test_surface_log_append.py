# -*- coding: utf-8 -*-
"""표면 로그는 «덧붙여» 쓴다 — 동시 쓰기로 행을 잃지 않는다 (Q-178 · 2026-09-01).

🔴 이 시험이 지키는 것.

  덧붙인다   — 상한 아래에서는 파일을 «통째로 다시 쓰지» 않는다.
               읽고-고쳐-쓰기면 두 프로세스가 같은 `old` 를 읽어
               **나중 쓰기가 앞 행을 덮는다.**

  회전은 드물게 — 상한을 넘을 때만 자른다. 그 순간은 여전히 경합하나
               빈도가 `1/N` 로 줄고, 잃는 것은 «가장 오래된 행» 이다.

  선례가 있다 — `check_answer.write_log` 가 2026-08-15 부터 그 형태로 돈다.
               이 시험은 그 형태가 `check_surface` 에도 서는지 본다.
"""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import helpers  # noqa: F401 — `scripts/` 를 sys.path 에 넣는다

import check_surface as S

RESULT = [("C1", "통과", "Yes")]


class TestAppendNotRewrite(unittest.TestCase):
    """🔴 상한 아래에서는 «전체 쓰기» 가 한 번도 일어나면 안 된다."""

    def _call(self, f: Path, which: str):
        if which == "answer":
            S.keep_answer(str(f), "a.md", "a.md", RESULT, "ITEM C1", "본문")
        else:
            S.keep_failure(str(f), "a.md", "a.md", "read_file 거부", 100, 3)

    def test_existing_rows_survive(self):
        """다른 세션이 먼저 쓴 행이 남는가."""
        for which in ("answer", "failure"):
            with tempfile.TemporaryDirectory() as d:
                f = Path(d) / "log.jsonl"
                f.write_bytes(('{"other":"세션 B"}' + chr(10)).encode("utf-8"))
                self._call(f, which)
                rows = [json.loads(l) for l in f.read_text(encoding="utf-8").splitlines() if l.strip()]
            self.assertEqual(len(rows), 2, which)
            self.assertEqual(rows[0].get("other"), "세션 B", which)

    def test_no_whole_file_write_under_limit(self):
        """🔴 상한 아래에서 `write_bytes` 가 불리면 «읽고-고쳐-쓰기» 다."""
        for which in ("answer", "failure"):
            with tempfile.TemporaryDirectory() as d:
                f = Path(d) / "log.jsonl"
                f.write_bytes(('{"other":1}' + chr(10)).encode("utf-8"))
                real = Path.write_bytes
                seen = []

                def spy(self, data, _real=real, _seen=seen):
                    _seen.append(self.name)
                    return _real(self, data)

                with mock.patch.object(Path, "write_bytes", spy):
                    self._call(f, which)
                self.assertEqual([n for n in seen if n == "log.jsonl"], [], which)


class TestRotationStillHappens(unittest.TestCase):
    """상한을 넘으면 잘린다 — 덧붙이기만 하면 파일이 끝없이 자란다.

    🔴 «싼 검사 먼저» 라 크기 문턱을 못 넘으면 줄을 세지 «않는다».
       그것이 설계이므로 두 조건을 갈라 잰다.
    """

    def _fat(self, d) -> Path:
        f = Path(d) / "log.jsonl"
        body = chr(10).join('{"n":%d}' % i for i in range(S.LOG_MAX + 50))
        f.write_bytes((body + chr(10)).encode("utf-8"))
        return f

    def test_over_limit_is_trimmed(self):
        with tempfile.TemporaryDirectory() as d:
            f = self._fat(d)
            with mock.patch.object(S, "LOG_CHECK_BYTES", 0):
                S.keep_failure(str(f), "a.md", "a.md", "x", 1, 1)
            n = len(f.read_text(encoding="utf-8").splitlines())
        self.assertLessEqual(n, S.LOG_MAX)

    def test_small_file_is_not_counted(self):
        """🔴 문턱 아래에서는 줄을 세지 않는다 — 매 턴 전체를 읽으면 비용이 붙는다."""
        with tempfile.TemporaryDirectory() as d:
            f = self._fat(d)
            S.keep_failure(str(f), "a.md", "a.md", "x", 1, 1)
            n = len(f.read_text(encoding="utf-8").splitlines())
        self.assertGreater(n, S.LOG_MAX)


class TestSourceHasNoReadModifyWrite(unittest.TestCase):
    """🔴 구조로도 못 박는다 — 다음 사람이 같은 꼴을 «복제» 할 수 있다.

    `keep_failure` 가 실제로 그렇게 태어났다(Phase 23) — 옆 함수를 본보기로 삼았다.
    """

    def test_writers_use_append_mode(self):
        src = Path(S.__file__).read_text(encoding="utf-8")
        for fn in ("def keep_answer", "def keep_failure"):
            body = src[src.index(fn):]
            body = body[:body.index(chr(10) + chr(10) + chr(10))]
            self.assertIn('open("a"', body, fn)


if __name__ == "__main__":
    unittest.main()
