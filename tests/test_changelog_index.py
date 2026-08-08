# -*- coding: utf-8 -*-
"""변경이력 색인 생성기 — 자동 발견 · 멱등성 · 줄끝 (2026-08-08 일반화).

🔴 이 저장소에는 대상이 «아직 하나뿐» 이다(체계 문서). 일반화의 값은 **미래**에 있으므로
   합성 fixture 로 «둘 이상» 을 만들어 시험한다. 그러지 않으면 일반화가 됐는지 알 수 없다.
"""

from __future__ import annotations

import contextlib
import io
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import helpers  # noqa: F401 — scripts/ · hooks/ 를 sys.path 에 넣는다
import gen_changelog_index as G

INDEX_HEAD = "# 변경이력\n\n안내 문단은 사람이 쓴다.\n\n"
LOG = """---
type: log
updated: 2026-08-08
status: closed
---

# {date} · {ver} — {title}

| 항목 | 내용 |
|------|------|
| **대상** | {target} |
"""


class Base(unittest.TestCase):

    @contextlib.contextmanager
    def repo(self):
        with TemporaryDirectory() as td:
            yield Path(td)

    def make(self, root: Path, doc: str, logs: list[tuple[str, str, str, str]],
             index: bool = True) -> Path:
        d = root / "documents" / doc
        (d / "Changelog").mkdir(parents=True)
        for date, ver, title, target in logs:
            name = f"change_log_{date}_{ver or 'x'}.md"
            (d / "Changelog" / name).write_bytes(
                LOG.format(date=date, ver=ver, title=title, target=target).encode("utf-8"))
        if index:
            (d / "CHANGELOG.md").write_bytes(INDEX_HEAD.encode("utf-8"))
        return d

    def run_main(self, root: Path, *argv: str) -> tuple[int, str]:
        import sys
        old = sys.argv
        sys.argv = ["gen", "--root", str(root), *argv]
        buf = io.StringIO()
        try:
            with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
                rc = G.main()
        finally:
            sys.argv = old
        return rc, buf.getvalue()


class TestFindTargets(Base):
    """🔴 «둘 다» 가진 폴더만 받는다 — 한쪽만 보면 빈 색인이 생긴다."""

    def test_finds_multiple(self):
        with self.repo() as r:
            self.make(r, "spec_a", [("2026-08-01", "v1.0", "가", "§1")])
            self.make(r, "spec_b", [("2026-08-02", "v2.0", "나", "§2")])
            names = [d.name for d in G.find_targets(r)]
            self.assertEqual(sorted(names), ["spec_a", "spec_b"])

    def test_skips_folder_without_index(self):
        """`Changelog/` 만 있으면 아직 이 구조가 아니다 — 색인을 «만들어 주지» 않는다."""
        with self.repo() as r:
            self.make(r, "no_index", [("2026-08-01", "v1.0", "가", "§1")], index=False)
            self.assertEqual(G.find_targets(r), [])

    def test_skips_index_without_logs(self):
        with self.repo() as r:
            d = r / "documents" / "only_index"
            d.mkdir(parents=True)
            (d / "CHANGELOG.md").write_bytes(INDEX_HEAD.encode("utf-8"))
            self.assertEqual(G.find_targets(r), [])

    def test_doc_narrows_to_one(self):
        with self.repo() as r:
            self.make(r, "spec_a", [("2026-08-01", "v1.0", "가", "§1")])
            self.make(r, "spec_b", [("2026-08-02", "v2.0", "나", "§2")])
            got = G.find_targets(r, "documents/spec_b")
            self.assertEqual([d.name for d in got], ["spec_b"])

    def test_no_documents_dir(self):
        with self.repo() as r:
            self.assertEqual(G.find_targets(r), [])


class TestGenerate(Base):

    def test_writes_every_target(self):
        """🔴 일반화의 본체다 — 하나만 쓰면 나머지가 조용히 낡는다."""
        with self.repo() as r:
            a = self.make(r, "spec_a", [("2026-08-01", "v1.0", "가나다", "§1")])
            b = self.make(r, "spec_b", [("2026-08-02", "v2.0", "라마바", "§2")])
            rc, out = self.run_main(r)
            self.assertEqual(rc, 0)
            self.assertIn("가나다", (a / "CHANGELOG.md").read_text(encoding="utf-8"))
            self.assertIn("라마바", (b / "CHANGELOG.md").read_text(encoding="utf-8"))

    def test_human_written_head_survives(self):
        """표 위쪽은 사람이 쓴다 — 생성기는 «표 본문» 만 갈아 끼운다."""
        with self.repo() as r:
            d = self.make(r, "spec_a", [("2026-08-01", "v1.0", "가", "§1")])
            self.run_main(r)
            self.assertIn("안내 문단은 사람이 쓴다", (d / "CHANGELOG.md").read_text(encoding="utf-8"))

    def test_check_reports_which_one(self):
        """🔴 어느 색인이 어긋났는지 «경로» 를 찍는다 — 안 찍으면 셋 중 어디인지 모른다."""
        with self.repo() as r:
            self.make(r, "spec_a", [("2026-08-01", "v1.0", "가", "§1")])
            self.make(r, "spec_b", [("2026-08-02", "v2.0", "나", "§2")])
            rc, out = self.run_main(r, "--check")
            self.assertEqual(rc, 1)
            self.assertIn("spec_a", out)
            self.assertIn("spec_b", out)

    def test_no_target_is_exit_2(self):
        with self.repo() as r:
            (r / "documents").mkdir()
            rc, _ = self.run_main(r)
            self.assertEqual(rc, 2)


class TestIdempotentAndNewline(Base):
    """체계 §4.5.5 (2) — 생성 → 검사 → 재생성 → 검사 넷이 모두 통과해야 한다."""

    def test_round_trip(self):
        with self.repo() as r:
            self.make(r, "spec_a", [("2026-08-01", "v1.0", "가", "§1")])
            self.assertEqual(self.run_main(r)[0], 0)
            self.assertEqual(self.run_main(r, "--check")[0], 0)
            self.assertEqual(self.run_main(r)[0], 0)
            self.assertEqual(self.run_main(r, "--check")[0], 0)

    def test_output_is_lf(self):
        """🔴 `write_text` 는 Windows 에서 LF 를 CRLF 로 바꾼다(사고 2회)."""
        with self.repo() as r:
            d = self.make(r, "spec_a", [("2026-08-01", "v1.0", "가", "§1")])
            self.run_main(r)
            self.assertNotIn(b"\r\n", (d / "CHANGELOG.md").read_bytes())

    def test_crlf_index_is_rewritten_to_lf(self):
        """🔴 실제로 겪은 결함이다 — 비교가 «문자열» 이면 디스크의 CRLF 를 못 본다.

        `read_text` 가 CRLF 를 LF 로 바꿔 읽으므로 «이미 최신» 으로 판정되고,
        `write_bytes` 로 바꿔도 **영영 호출되지 않는다.** 비교도 바이트여야 한다.
        """
        with self.repo() as r:
            d = self.make(r, "spec_a", [("2026-08-01", "v1.0", "가", "§1")])
            self.run_main(r)
            idx = d / "CHANGELOG.md"
            idx.write_bytes(idx.read_bytes().replace(b"\n", b"\r\n"))   # 되돌린다
            self.assertIn(b"\r\n", idx.read_bytes())
            rc, _ = self.run_main(r)
            self.assertEqual(rc, 0)
            self.assertNotIn(b"\r\n", idx.read_bytes())


class TestSort(Base):
    """날짜 내림차순 · 같은 날은 판 번호 내림차순 — 문자열 비교면 v7.9 > v7.11 이 된다."""

    def test_version_is_compared_numerically(self):
        with self.repo() as r:
            d = self.make(r, "spec_a", [
                ("2026-08-01", "v7.9", "구", "§1"),
                ("2026-08-01", "v7.11", "십일", "§1"),
            ])
            self.run_main(r)
            text = (d / "CHANGELOG.md").read_text(encoding="utf-8")
            self.assertLess(text.index("십일"), text.index("구"))


if __name__ == "__main__":
    unittest.main()
