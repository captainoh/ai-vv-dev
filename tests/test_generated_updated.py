# -*- coding: utf-8 -*-
"""생성물이 «다시 쓰는 그 실행 안에서» 갱신일을 함께 쓰는가 (요구 SR-127 · DD-DS-28).

🔴 두 가지를 «함께» 재야 뜻이 선다 — 하나만 재면 반대쪽이 깨진다.
   (1) 내용이 바뀌면 날짜가 그날이 된다
   (2) 내용이 같으면 **바이트까지** 같다
   (2)를 안 재면 매 실행 날짜를 찍는 구현이 (1)만으로 통과한다.
   그러면 원본을 안 고쳐도 파일이 바뀌어 변경 계약이 매번 운다.

🔴 비교는 «값을 지운» 뒤가 아니라 «줄을 남긴» 뒤다 — 그 줄이 있었나도 차이다.
   `updated:` 가 아예 없던 문서에 생기는 것은 내용 변화로 읽혀야 한다.

🔴 `TestCase` 로 쓴다 — 맨 함수는 `unittest discover` 가 수집하지 않는다.
"""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from gen_common import (  # noqa: E402
    same_ignoring_updated,
    stamp_updated,
    write_generated,
)

DOC = """---
type: moc
updated: 2026-08-16
status: reviewed
---

# 색인

| 날짜 | 판 |
|---|---|
| 2026-09-17 | v8.230 |
"""


class TestSameIgnoringUpdated(unittest.TestCase):
    """「내용이 바뀌었나」 판정 — 갱신일은 그 판정에 끼지 않는다."""

    def test_only_the_date_differs_counts_as_same(self):
        new = DOC.replace("updated: 2026-08-16", "updated: 2026-09-19")
        self.assertTrue(same_ignoring_updated(DOC, new))

    def test_body_change_counts_as_different(self):
        new = DOC.replace("v8.230", "v8.231")
        self.assertFalse(same_ignoring_updated(DOC, new))

    def test_appearing_updated_line_counts_as_different(self):
        """🔴 그 줄이 «없다가 생긴» 것은 차이다 — 값만 지우면 놓친다."""
        without = DOC.replace("updated: 2026-08-16\n", "")
        self.assertFalse(same_ignoring_updated(without, DOC))

    def test_only_the_first_updated_is_normalized(self):
        """본문에 같은 낱말이 있어도 frontmatter 밖은 건드리지 않는다."""
        body = DOC + "\nupdated: 는 frontmatter 의 값이다\n"
        other = body.replace("updated: 2026-08-16", "updated: 2026-09-19")
        self.assertTrue(same_ignoring_updated(body, other))


class TestStampUpdated(unittest.TestCase):
    """갱신일 박기 — 날짜는 «그 실행일» 이지 내용에서 읽은 값이 아니다."""

    def test_stamps_the_run_day_not_the_newest_entry(self):
        out = stamp_updated(DOC, today="2026-09-19")
        self.assertIn("updated: 2026-09-19", out)
        # 🔴 본문의 2026-09-17 을 따오지 «않는다»
        self.assertNotIn("updated: 2026-09-17", out)

    def test_body_is_untouched(self):
        out = stamp_updated(DOC, today="2026-09-19")
        self.assertIn("| 2026-09-17 | v8.230 |", out)

    def test_document_without_frontmatter_passes_through(self):
        """frontmatter 가 없으면 쓸 칸이 없다 — 만들지 않는다."""
        plain = "# 제목\n\n본문\n"
        self.assertEqual(stamp_updated(plain, today="2026-09-19"), plain)


class TestWriteGenerated(unittest.TestCase):
    """실제로 쓸 때 — 줄끝과 멱등."""

    def test_writes_lf_not_crlf(self):
        """🔴 `write_text` 는 Windows 에서 LF 를 CRLF 로 바꾼다."""
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "index.md"
            write_generated(p, DOC, today="2026-09-19")
            self.assertNotIn(b"\r\n", p.read_bytes())

    def test_same_content_stays_byte_identical(self):
        """🔴 SR-127 의 검증 둘째 줄 — 이어서 다시 써도 바이트까지 같다."""
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "index.md"
            write_generated(p, DOC, today="2026-09-19")
            first = p.read_bytes()
            write_generated(p, DOC, today="2026-09-19")
            self.assertEqual(first, p.read_bytes())


if __name__ == "__main__":
    unittest.main()
