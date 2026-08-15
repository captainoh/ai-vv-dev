# -*- coding: utf-8 -*-
"""`check_doc_staleness.py` — 요구 `SR-34` 수준의 회귀 시험 (2026-08-15).

`SyRS` 의 `SR-34` 검증 문구를 그대로 옮겼다 —
*"선언된 근거를 고친 뒤 **그 문서가 뜨는가** · 안 고친 것은 **안 뜨는가**"*.

🔴 **짝으로 둔다.** 「뜨는가」만 두면 조건을 넓혀 전부 `STALE` 로 만들어도 초록이다.
   이 검사기는 **침묵이 기본**이라 그쪽이 깨지면 아무도 눈치채지 못한다.

🔴 `--update` 는 **읽은 뒤에** 부르는 것이라 시험이 그 규율을 대신하지 못한다 —
   「거짓 신선」은 사람의 문제이고 기계가 못 잡는다(`요구 SR-28`).
   여기서 굳히는 것은 **해시 판정**뿐이다.

경위: `documents/Works/answer_log_and_req_tests/`
"""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

import helpers  # noqa: F401  — sys.path 에 scripts/ 를 넣어 준다
import check_doc_staleness as S


DOC = """---
type: sdd
updated: 2026-08-15
status: reviewed
source:
  - scripts/engine.py
---

# 어떤 설계

본문.
"""


class Repo:
    """`documents/` 하나와 근거 파일 하나를 가진 최소 저장소."""

    def __enter__(self) -> "Repo":
        self._td = tempfile.TemporaryDirectory()
        self.root = Path(self._td.name)
        (self.root / "documents").mkdir()
        (self.root / "scripts").mkdir()
        self.doc = self.root / "documents" / "design.md"
        self.src = self.root / "scripts" / "engine.py"
        self.doc.write_bytes(DOC.encode("utf-8"))
        self.src.write_bytes(b"x = 1\n")
        self.baseline = self.root / "documents" / ".doc_provenance.json"
        return self

    def __exit__(self, *exc) -> None:
        self._td.cleanup()

    def snapshot(self) -> None:
        S.run(self.root, ["documents"], self.baseline, update=True, as_json=False)

    def check(self) -> int:
        return S.run(self.root, ["documents"], self.baseline, update=False, as_json=False)


class SourceChanged(unittest.TestCase):
    """SR-34 — 「근거를 고치면 그 문서가 뜨는가 · 아니면 안 뜨는가」."""

    def test_untouched_source_is_silent(self):
        """🔴 침묵이 기본이다 — 아무것도 안 고쳤으면 조용해야 한다."""
        with Repo() as r:
            r.snapshot()
            self.assertEqual(0, r.check(), "안 고쳤는데 STALE 이 떴다")

    def test_changed_source_is_flagged(self):
        """정탐 — 선언된 근거가 바뀌면 그 문서를 짚는다."""
        with Repo() as r:
            r.snapshot()
            r.src.write_bytes(b"x = 2\n")
            self.assertEqual(1, r.check(), "근거가 바뀌었는데 안 떴다")

    def test_editing_the_doc_alone_is_silent(self):
        """🔴 문서만 고친 것은 대상이 아니다 — 이 검사는 «근거» 를 본다."""
        with Repo() as r:
            r.snapshot()
            r.doc.write_bytes((DOC + "\n한 줄 더.\n").encode("utf-8"))
            self.assertEqual(0, r.check(), "문서 편집으로 STALE 이 떴다")

    def test_update_clears_it(self):
        """이행 — 읽고 판정한 뒤 `--update` 를 부르면 다시 조용해진다."""
        with Repo() as r:
            r.snapshot()
            r.src.write_bytes(b"x = 2\n")
            self.assertEqual(1, r.check())
            r.snapshot()
            self.assertEqual(0, r.check(), "갱신 뒤에도 STALE 이 남았다")

    def test_missing_source_is_reported(self):
        """근거가 사라진 것은 «없어졌다» 로 따로 보고한다 — STALE 과 다른 부류다."""
        with Repo() as r:
            r.snapshot()
            r.src.unlink()
            self.assertEqual(1, r.check(), "근거가 없어졌는데 통과했다")


if __name__ == "__main__":
    unittest.main()
