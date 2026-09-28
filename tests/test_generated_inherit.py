# -*- coding: utf-8 -*-
"""생성물을 다시 써도 «자기가 만들지 않은 머리» 가 남는가 (요구 SR-130 · DD-DS-29).

🔴 함수 하나만 재지 않는다 — 요구의 검증 문장은 «다시 돌린 뒤» 를 말한다.
   그래서 틀로 머리말부터 다시 짓는 생성기를 흉내 내어 두 번 돌린다:
   (1) 내용이 같은 실행   (2) 내용이 바뀐 실행 — 둘 다 `tag:` · `status:` ·
   머리글 선언이 실행 전과 같아야 한다.

🔴 `TestCase` 로 쓴다 — 맨 함수는 `unittest discover` 가 수집하지 않는다.
"""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from gen_common import (  # noqa: E402
    inherited_frontmatter,
    same_ignoring_updated,
    write_generated,
)

HEAD_MARK = "<!--tag:head_table-->"

TEMPLATE = """---
type: metrics
updated: {today}
status: {status}
{tagline}---

# 수치

{mark}
| 항목 | 내용 |
|------|------|
| **성격** | 생성물 |

| 무엇 | 수 |
|---|---|
| 시험 | {count} |
"""


def regenerate(path: Path, count: int, today: str) -> None:
    """틀 재생성형 생성기의 최소 흉내 — 이어받고, 달라졌을 때만 쓴다."""
    got = inherited_frontmatter(path)
    tag = got.get("tag", "")
    new = TEMPLATE.format(today=today, status=got.get("status", "reviewed"),
                          tagline=f"tag: {tag}\n" if tag else "",
                          mark=HEAD_MARK, count=count)
    if path.is_file():
        cur = path.read_bytes().decode("utf-8")
        if same_ignoring_updated(cur, new):
            return
    write_generated(path, new, today=today)


def head_of(path: Path) -> tuple[str, str, bool]:
    got = inherited_frontmatter(path)
    return got.get("tag", ""), got.get("status", ""), HEAD_MARK in path.read_text(encoding="utf-8")


class TestInheritedFrontmatter(unittest.TestCase):
    """읽기 — 무엇을 돌려주나."""

    def _file(self, d: str, text: str) -> Path:
        p = Path(d) / "doc.md"
        p.write_bytes(text.encode("utf-8"))
        return p

    def test_missing_file_gives_empty(self):
        """처음 만들 때 — 닻 심기가 심으므로 비어 있는 것이 옳다."""
        self.assertEqual(inherited_frontmatter(Path("없는/파일.md")), {})

    def test_no_frontmatter_gives_empty(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(inherited_frontmatter(self._file(d, "# 제목\n\ntag: t1\n")), {})

    def test_reads_tag_and_status_only_by_default(self):
        """🔴 `updated:` 는 이어받지 않는다 — 그 값은 DD-DS-28 이 그 실행일로 쓴다."""
        with tempfile.TemporaryDirectory() as d:
            p = self._file(d, "---\ntype: metrics\nupdated: 2026-01-01\n"
                              "status: stale\ntag: t123456789012\n---\n\n본문\n")
            self.assertEqual(inherited_frontmatter(p),
                             {"tag": "t123456789012", "status": "stale"})

    def test_blank_value_is_left_out(self):
        """🔴 빈 `tag:` 를 돌려주면 부르는 쪽이 그 줄을 써서 심을 자리를 막는다."""
        with tempfile.TemporaryDirectory() as d:
            p = self._file(d, "---\ntype: metrics\ntag:\nstatus: reviewed\n---\n")
            self.assertEqual(inherited_frontmatter(p), {"status": "reviewed"})

    def test_crlf_file_is_read(self):
        with tempfile.TemporaryDirectory() as d:
            p = self._file(d, "---\r\ntype: metrics\r\ntag: t123456789012\r\n---\r\n\r\n본문\r\n")
            self.assertEqual(inherited_frontmatter(p), {"tag": "t123456789012"})

    def test_body_lines_are_not_frontmatter(self):
        """본문에 같은 낱말이 있어도 머리말 밖은 읽지 않는다."""
        with tempfile.TemporaryDirectory() as d:
            p = self._file(d, "---\ntype: metrics\n---\n\ntag: t999999999999\n")
            self.assertEqual(inherited_frontmatter(p), {})

    def test_keys_can_be_narrowed(self):
        with tempfile.TemporaryDirectory() as d:
            p = self._file(d, "---\nstatus: reviewed\ntag: t123456789012\n---\n")
            self.assertEqual(inherited_frontmatter(p, keys=("tag",)), {"tag": "t123456789012"})


class TestRegenerationKeepsHead(unittest.TestCase):
    """SR-130 의 검증 — 다시 돌린 «뒤» 에 머리가 같은가."""

    def _seeded(self, d: str) -> Path:
        """닻이 심긴 생성물 — 사람이 상태를 `stale` 로 바꿔 둔 것까지."""
        p = Path(d) / "metrics.md"
        regenerate(p, count=10, today="2026-09-27")
        text = p.read_text(encoding="utf-8").replace(
            "status: reviewed\n", "status: stale\ntag: t123456789012\n")
        p.write_bytes(text.encode("utf-8"))
        return p

    def test_same_content_keeps_head_and_bytes(self):
        with tempfile.TemporaryDirectory() as d:
            p = self._seeded(d)
            before = p.read_bytes()
            regenerate(p, count=10, today="2026-09-28")
            self.assertEqual(p.read_bytes(), before)          # SR-127 과 함께 선다
            self.assertEqual(head_of(p), ("t123456789012", "stale", True))

    def test_changed_content_keeps_head(self):
        """🔴 내용이 바뀌어 머리말부터 다시 지어도 닻과 상태가 남는다."""
        with tempfile.TemporaryDirectory() as d:
            p = self._seeded(d)
            regenerate(p, count=11, today="2026-09-28")
            self.assertIn("| 시험 | 11 |", p.read_text(encoding="utf-8"))
            self.assertIn("updated: 2026-09-28", p.read_text(encoding="utf-8"))
            self.assertEqual(head_of(p), ("t123456789012", "stale", True))

    def test_first_run_writes_no_tag_line(self):
        """처음 만들 때는 `tag:` 줄을 쓰지 않는다 — 닻 심기의 자리다."""
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "metrics.md"
            regenerate(p, count=10, today="2026-09-28")
            self.assertNotIn("tag:", p.read_text(encoding="utf-8").split("---")[1])


if __name__ == "__main__":
    unittest.main()
