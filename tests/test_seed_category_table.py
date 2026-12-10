# -*- coding: utf-8 -*-
"""분류 번호를 켜고 심으면 seed 도구가 사슬 진입 파일에 빈 분류표 절과 표지를 심는다.

설계: documents/SDD/040_SDD_documentation_system/031_seed.md §3.10<!--r612952399365--> (DD-DS-13 «분류 번호를 켰으면 분류표 절을 심는다»)
     · documents/SDD/030_SDD_skills/050_procedures.md §5.2.1<!--r342843345185--> (DD-SK-22)
요구: SR-253 · SR-255 — 켤지는 들일 때 사람이 정하고, 켠 project 의 사슬 진입 파일에는 분류표가 있다

🔴 판정선 — 켜면 심은 진입 파일마다 표지 하나 · 첫 절 앞 · 행은 비었다 · `검사 D70` 의 «분류표 없음» 0 ·
   끄면 아무것도 안 심는다 · 모르는 값이면 안 심고 알린다 · 이미 있는 진입 파일은 안 고치고 알린다 ·
   낱말은 문서 언어 · `--dry-run` 은 파일을 안 만든다.
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))

import check_docs as C  # noqa: E402
import seed_docs as S  # noqa: E402
import struct_words as W  # noqa: E402

MARK = "<!--tag:category_table-->"
ON = {"chain_id_scheme": "category2_serial2"}


def run_seed(root: Path, kind: str, *extra: str) -> str:
    r = subprocess.run([sys.executable, "-X", "utf8", str(SCRIPTS / "seed_docs.py"), "--root", str(root),
                        "--type", kind, *extra], capture_output=True, text=True, encoding="utf-8")
    assert r.returncode == 0, (r.stdout, r.stderr)
    return r.stdout


def make(base: Path, name: str, config: dict | None) -> Path:
    root = base / name
    root.mkdir(parents=True)
    if config is not None:
        (root / ".doccheck.json").write_text(json.dumps(config), encoding="utf-8")
    return root


def entries(root: Path) -> dict[str, str]:
    docs = root / "documents"
    out = {}
    for fam in ("MRS", "OCD", "SyRS"):
        p = docs / fam / f"000_{fam}_{root.name}.md"
        if p.is_file():
            out[fam] = p.read_text(encoding="utf-8")
    return out


def d70_codes(root: Path) -> list[str]:
    C.bind_languages(root)
    try:
        with redirect_stdout(StringIO()):
            got = C.run(root, "documents")
        return [f.name for f in got if f.code == "D70"]
    finally:
        C.DL.unbind()
        W.bind(W.BASE_LANGUAGE)
        C._build_struct_patterns()


class SeedCategoryTable(unittest.TestCase):

    @classmethod
    def setUpClass(cls) -> None:
        cls.tmp = Path(tempfile.mkdtemp(prefix="seedcat_"))

    def test_켜면_진입_파일마다_빈_분류표(self) -> None:
        root = make(self.tmp, "prodon", ON)
        run_seed(root, "product")
        got = entries(root)
        self.assertEqual(set(got), {"MRS", "OCD", "SyRS"})
        for fam, text in got.items():
            lines = text.split("\n")
            self.assertEqual(text.count(MARK), 1, fam)
            i = lines.index(MARK)
            self.assertTrue(lines[i - 2].startswith("## "), fam)          # 절 제목 바로 아래
            self.assertEqual(lines[i + 2], "|---|---|", fam)
            self.assertFalse(lines[i + 3].startswith("|"), fam)          # 행은 비었다
            first_numbered = next(n for n, l in enumerate(lines) if l.startswith("## 1."))
            self.assertLess(i, first_numbered, fam)                      # 첫 절 앞
        self.assertEqual(C._category_table(root / "documents" / "SyRS" / "000_SyRS_prodon.md"), frozenset())

    def test_켜고_심으면_분류표_없음이_울지_않는다(self) -> None:
        root = make(self.tmp, "prodd70", ON)
        run_seed(root, "product")
        codes = d70_codes(root)
        self.assertNotIn("D70.no_category_table", codes)
        # 작성예시 번호는 옛 꼴 그대로 두지만 골격이라 D70 이 재지 않는다(DD-RM-99 · Q-579)
        self.assertEqual(codes, [])

    def test_예시_번호를_알리지_않는다(self) -> None:
        """Q-579 — 골격을 재지 않으니 «D70 이 운다» 고 미리 알릴 것이 없다(DD-DS-13)."""
        root = make(self.tmp, "prodmsg", ON)
        out = run_seed(root, "product")
        self.assertNotIn("SR-0001", out)

    def test_끄면_안_심는다(self) -> None:
        root = make(self.tmp, "prodoff", None)
        out = run_seed(root, "product")
        for fam, text in entries(root).items():
            self.assertNotIn(MARK, text, fam)
        self.assertNotIn("SR-0001", out)

    def test_모르는_값이면_안_심고_알린다(self) -> None:
        root = make(self.tmp, "produnk", {"chain_id_scheme": "category3"})
        out = run_seed(root, "product")
        self.assertIn("category3", out)
        for fam, text in entries(root).items():
            self.assertNotIn(MARK, text, fam)

    def test_도구형은_OCD_만(self) -> None:
        root = make(self.tmp, "toolon", ON)
        run_seed(root, "tool")
        got = entries(root)
        self.assertEqual(set(got), {"OCD"})
        self.assertEqual(got["OCD"].count(MARK), 1)

    def test_이미_있는_진입_파일은_안_고치고_알린다(self) -> None:
        root = make(self.tmp, "late", None)
        run_seed(root, "tool")
        before = entries(root)["OCD"]
        (root / ".doccheck.json").write_text(json.dumps(ON), encoding="utf-8")
        out = run_seed(root, "tool")
        self.assertEqual(entries(root)["OCD"], before)
        self.assertIn("000_OCD_late.md", out)

    def test_영어_project_는_영어_낱말(self) -> None:
        root = make(self.tmp, "prodeng", {**ON, "doc_language": "en"})
        run_seed(root, "product")
        text = entries(root)["SyRS"]
        lines = text.split("\n")
        i = lines.index(MARK)
        self.assertEqual(lines[i - 2], "## " + W.table("en")["section.category_table"][0])
        self.assertEqual(lines[i + 1], "| {} | {} |".format(W.table("en")["column.category_table.category"][0],
                                                          W.table("en")["column.category_table.meaning"][0]))

    def test_dry_run_은_파일을_안_만든다(self) -> None:
        root = make(self.tmp, "proddry", ON)
        out = run_seed(root, "product", "--dry-run")
        self.assertFalse((root / "documents").exists())
        self.assertIn("000_SyRS_proddry.md", out)

    def test_심기는_멱등이고_펜스_안_표지는_세지_않는다(self) -> None:
        body = "\n".join(["# T", "", "<!--tag:head_table-->", "| a | b |", "|---|---|", "",
                          "```", MARK, "```", "", "## 1. 하나", ""])
        once = S.plant_category_table(body)
        self.assertEqual(once.count(MARK), 2)                            # 펜스 안 하나 + 심은 하나
        self.assertEqual(S.plant_category_table(once), once)


if __name__ == "__main__":
    unittest.main()
