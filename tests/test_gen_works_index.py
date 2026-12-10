# -*- coding: utf-8 -*-
"""`Works/` 색인 생성기 — 씨앗 · 제목 정규화 · 결손 · 멱등성 ([체계 §4.8.9]<!--r837563644203-->).

🔴 «지어낸 표본» 으로 잰다. 실물 173건이 이미 규격에 맞아(2026-08-28 스냅샷) **안 맞는 경우를 못 보여 준다** —
   씨앗이 없는 루트도, walkthrough 가 빠진 issue 도 이 저장소에는 없다.
   탐지("잡아야 할 것을 잡나")를 재는 축이라 지어낸 표본이 안전하다(SDD §9.6).
"""

from __future__ import annotations

import contextlib
import io
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import helpers  # noqa: F401 — scripts/ 를 sys.path 에 넣는다
import gen_works_index as G
import message_assert as MA  # noqa: E402

HEAD = "# 색인\n\n| 항목 | 내용 |\n|---|---|\n| **성격** | 생성물 |\n\n"
REPORT = """---
type: walkthrough
updated: {date}
status: closed
{tagline}---

# {title}

본문.
"""


class Base(unittest.TestCase):

    @contextlib.contextmanager
    def repo(self, issues, seed=True):
        """`issues` — `(이름, 제목|None, 날짜, 닻|None)`. 제목이 None 이면 walkthrough 를 안 만든다."""
        with TemporaryDirectory() as td:
            root = Path(td)
            works = root / "documents" / "Works"
            works.mkdir(parents=True)
            for name, title, date, tag in issues:
                d = works / name
                d.mkdir()
                if title is None:
                    (d / "work_plan.md").write_bytes(b"---\ntype: work_plan\n---\n")
                    continue
                tagline = f"tag: t{tag}\n" if tag else ""
                body = REPORT.format(title=title, date=date, tagline=tagline)
                (d / "walkthrough.md").write_bytes(body.encode("utf-8"))
            if seed:
                (works / "README.md").write_bytes(HEAD.encode("utf-8"))
            yield root

    def run_gen(self, root, check=False):
        argv = ["gen_works_index.py", "--root", str(root)] + (["--check"] if check else [])
        buf, err = io.StringIO(), io.StringIO()
        old, sys.argv = sys.argv, argv
        try:
            with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(err):
                rc = G.main()
        finally:
            sys.argv = old
        return rc, buf.getvalue(), err.getvalue()

    def index_of(self, root):
        return (root / "documents" / "Works" / "README.md").read_bytes().decode("utf-8")


class 씨앗(Base):

    def test_씨앗이_없으면_안_만든다(self):
        """🔴 색인 없는 폴더에 색인을 «만들어 주지» 않는다 (체계 §1.1 과 같은 방향)."""
        with self.repo([("a", "보고 — 가", "2026-01-01", None)], seed=False) as root:
            rc, out, err = self.run_gen(root)
            self.assertEqual(rc, 0)                       # 조용히 통과한다
            self.assertFalse((root / "documents" / "Works" / "README.md").exists())

    def test_Works_가_없어도_조용하다(self):
        with TemporaryDirectory() as td:
            self.assertEqual(self.run_gen(Path(td))[0], 0)


class 제목(Base):

    def test_앞_껍질을_벗긴다(self):
        for title in ("완료 보고 — 가나", "결과 보고 — 가나", "보고 — 가나",
                      "최종 보고서 — 가나", "보고서 — 가나"):
            with self.subTest(title=title), \
                    self.repo([("a", title, "2026-01-01", None)]) as root:
                self.run_gen(root)
                self.assertIn("[가나](a/walkthrough.md)", self.index_of(root))

    def test_뒤_껍질을_벗긴다(self):
        for title in ("가나 — 보고", "가나 — 완료 보고", "가나 — 보고서"):
            with self.subTest(title=title), \
                    self.repo([("a", title, "2026-01-01", None)]) as root:
                self.run_gen(root)
                self.assertIn("[가나](a/walkthrough.md)", self.index_of(root))

    def test_껍질이_없으면_그대로_둔다(self):
        with self.repo([("a", "Subagent Review: 정리 누락", "2026-01-01", None)]) as root:
            self.run_gen(root)
            self.assertIn("[Subagent Review: 정리 누락](a/walkthrough.md)", self.index_of(root))

    def test_껍질뿐인_제목은_원본을_남긴다(self):
        """🔴 벗겨서 빈 제목이 되면 링크가 «글자 없는 대괄호» 가 된다."""
        with self.repo([("a", "결과 보고 —", "2026-01-01", None)]) as root:
            self.run_gen(root)
            self.assertNotIn("[](a/walkthrough.md)", self.index_of(root))

    def test_제목_안의_Tag_는_별명만_남긴다(self):
        """링크 «안» 의 Tag 는 규격이 금지한 모양이다 (체계 §4.3.1)."""
        with self.repo([("a", "보고 — [체계 §3]<!--r854400251458--> 정리",
                         "2026-01-01", None)]) as root:
            self.run_gen(root)
            body = self.index_of(root)
            self.assertIn("[체계 §3 정리](a/walkthrough.md)", body)
            self.assertNotIn("r854400251458", body)


class 결손(Base):

    def test_walkthrough_가_없으면_건너뛰고_알린다(self):
        """🔴 빈 행으로 «메우지» 않는다 — 메우면 `검사 D2` 의 몫을 가로챈다."""
        with self.repo([("a", "보고 — 가", "2026-01-01", None),
                        ("b", None, "", None)]) as root:
            rc, out, err = self.run_gen(root)
            body = self.index_of(root)
            self.assertIn("| `a` |", body)
            self.assertNotIn("| `b` |", body)
            self.assertIn("b", err)

    def test_제목_줄이_없으면_건너뛴다(self):
        with self.repo([("a", "보고 — 가", "2026-01-01", None)]) as root:
            b = root / "documents" / "Works" / "b"
            b.mkdir()
            (b / "walkthrough.md").write_bytes(
                "---\ntype: walkthrough\n---\n\n제목 줄이 없다.\n".encode("utf-8"))
            rc, out, err = self.run_gen(root)
            self.assertNotIn("| `b` |", self.index_of(root))
            self.assertIn(MA.rendered("gen_works.no_h1", file="b"), err)


class 형태(Base):

    def test_이름순이다(self):
        with self.repo([("na", "보고 — 나", "2026-01-01", None),
                        ("ga", "보고 — 가", "2026-01-02", None)]) as root:
            self.run_gen(root)
            body = self.index_of(root)
            self.assertLess(body.index("| `ga` |"), body.index("| `na` |"))

    def test_열쇠를_붙인다(self):
        """생성기가 «규격에 맞는» 링크를 내야 한다 — 손으로 붙이면 다음 생성에 지워진다."""
        with self.repo([("a", "보고 — 가", "2026-01-01", "222222222222")]) as root:
            self.run_gen(root)
            self.assertIn("(a/walkthrough.md)<!--r222222222222-->", self.index_of(root))

    def test_닻이_없으면_안_붙인다(self):
        with self.repo([("a", "보고 — 가", "2026-01-01", None)]) as root:
            self.run_gen(root)
            self.assertIn("(a/walkthrough.md) |", self.index_of(root))

    def test_사람이_쓴_머리는_보존된다(self):
        with self.repo([("a", "보고 — 가", "2026-01-01", None)]) as root:
            self.run_gen(root)
            self.assertTrue(self.index_of(root).startswith(HEAD))


class 문서언어(Base):
    """표 머리는 그 루트의 문서 언어로 쓰고, 자를 때 두 언어 꼴을 다 받는다(DD-RM-91 · Q-583)."""

    def tearDown(self) -> None:
        import struct_words as SW
        SW.bind(SW.BASE_LANGUAGE)

    def test_영어_루트는_영어_머리(self):
        with self.repo([("a", "보고 — 가", "2026-01-01", None)]) as root:
            (root / ".doccheck.json").write_text('{"doc_language": "en"}', encoding="utf-8")
            self.run_gen(root)
            idx = self.index_of(root)
            self.assertIn("| issue | What was done | Closed |\n|---|---|---|\n", idx)
            self.assertNotIn("무엇을 했나", idx)
            self.assertTrue(idx.startswith(HEAD))

    def test_한국어_머리의_옛_색인을_영어로_바꿔도_한_벌(self):
        with self.repo([("a", "보고 — 가", "2026-01-01", None)]) as root:
            self.run_gen(root)                                   # 한국어 루트로 한 번
            self.assertIn(G.TABLE_HEAD, self.index_of(root))
            (root / ".doccheck.json").write_text('{"doc_language": "en"}', encoding="utf-8")
            self.run_gen(root)                                   # 언어를 바꾼 뒤
            idx = self.index_of(root)
            self.assertNotIn(G.TABLE_HEAD, idx)
            self.assertEqual(idx.count("|---|---|---|"), 1)
            self.assertEqual(idx.count("(a/walkthrough.md)"), 1)
            self.assertEqual(self.run_gen(root, check=True)[0], 0)


class 멱등(Base):

    def test_두_번_돌려도_같다(self):
        with self.repo([("a", "보고 — 가", "2026-01-01", None)]) as root:
            self.run_gen(root)
            idx = root / "documents" / "Works" / "README.md"
            first = idx.read_bytes()
            rc, out, _ = self.run_gen(root)
            self.assertEqual(first, idx.read_bytes())
            self.assertTrue(MA.has_parts(out, "gen_works.up_to_date"), out)

    def test_check_는_어긋나면_1_이다(self):
        with self.repo([("a", "보고 — 가", "2026-01-01", None)]) as root:
            self.assertEqual(self.run_gen(root, check=True)[0], 1)
            self.run_gen(root)
            self.assertEqual(self.run_gen(root, check=True)[0], 0)

    def test_check_는_쓰지_않는다(self):
        with self.repo([("a", "보고 — 가", "2026-01-01", None)]) as root:
            idx = root / "documents" / "Works" / "README.md"
            before = idx.read_bytes()
            self.run_gen(root, check=True)
            self.assertEqual(before, idx.read_bytes())

    def test_줄끝은_LF_다(self):
        """🔴 write_text 는 Windows 에서 LF 를 CRLF 로 바꾼다 — 같은 원인의 사고가 둘 있었다."""
        with self.repo([("a", "보고 — 가", "2026-01-01", None)]) as root:
            self.run_gen(root)
            raw = (root / "documents" / "Works" / "README.md").read_bytes()
            self.assertNotIn(b"\r\n", raw)


class 규격등재(unittest.TestCase):

    def test_체계가_받는_type_이다(self):
        import check_docs as C
        self.assertIn("works_index", C.VALID_TYPE)
        self.assertIn("works_index", C.FOLDER_TYPES["Works"])
        self.assertIn("works_index", C.GENERATED_INDEX_TYPES)

    def test_gen_tags_가_생성물로_본다(self):
        """🔴 세 번째 목록이다 — 빠뜨리면 두 생성기가 «서로 덮는다».

        `--convert-links` 가 열쇠 없는 링크에 열쇠를 붙이고, 다음 생성에 그것이 지워진다.
        `gen_tags` 는 그 목록을 «이름이 아니라 type» 으로 갖는다.
        """
        import gen_tags as T
        self.assertIn("works_index", T.GENERATED)

    def test_check_all_에_실려_있다(self):
        import check_all as A
        self.assertIn("gen_works_index.py", [s for _, s, _ in A.CHECKS])
        self.assertIn("11) Works 색인", A.SKIP_IF_MISSING)


if __name__ == "__main__":
    unittest.main()
