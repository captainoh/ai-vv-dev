# -*- coding: utf-8 -*-
"""정의 밖 낱말의 문서 언어 — 검사가 글자 그대로 읽는 값 · 줄머리 · 열 이름 · 표지를 문서 언어로 읽고 · 심고 · 가리킨다.

설계: documents/SDD/020_SDD_rule_monitoring/220_structural_words.md §22.5 (DD-RM-91) ·
      documents/SDD/040_SDD_documentation_system/031_seed.md (DD-DS-30) ·
      documents/SDD/020_SDD_rule_monitoring/260_display_language.md §26.4 (DD-RM-92)
요구: SR-231 (읽는다) · SR-232 (심는다) · SR-233 (가리킨다)
시험 계획: IT-52

🔴 판정선 다섯 — 심긴 정의 밖 낱말이 표의 영어 낱말이다 · 정의 밖 낱말만 한국어로 바꾼 한 벌과 지적 · 생성물이 같다 ·
   표에 없는 말로 바꾼 자리를 짚는다 · 알림은 가리키는 낱말만 문서 언어를 따른다 · 한국어 project 는 한국어 낱말로 심긴다.
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))

import check_docs as C  # noqa: E402
import display_language as D  # noqa: E402
import gen_common as G  # noqa: E402
import struct_words as W  # noqa: E402

# 정의 밖 갈래 — 낱말표의 이름 머리(DD-RM-91 §22.5)
OUT_PREFIX = ("line.", "value.", "column.", "marker.")
OUT_EXTRA = ("label.blocker",)
HANGUL = re.compile(r"[가-힣]")
UNDECIDED_EN = "**Undecided**(2026-11-23) — the retry ceiling is not decided yet.\n"

# 자리표시로 옮긴 알림 이름(3-3 계획서 4.2 절 (가) 31 가운데 19)
PLACEHOLDER_NAMES = (
    "D26.missing_fields_fix", "D26.unlabeled_table_fence_fix", "D34.no_kind_fix", "D48.missing_fields_fix",
    "D49.require_has_means", "D49.verify_unmeasurable", "W8.blocker_forms", "W8.blocker_head_invalid",
    "D5.write_none_with_reason", "D56.desc", "D56.stale_section_number", "D67.desc", "D67.empty_deliverable_cell",
    "D67.empty_deliverable_cell_fix", "D10.no_declaration_unknown_design", "D10.no_declaration_zero_rows",
    "D10.use_file_name", "gen_undecided.skipped_owner", "gen_undecided.stale",
)


def out_names() -> list[str]:
    return [n for n in W.table("ko") if n.startswith(OUT_PREFIX) or n in OUT_EXTRA]


def seed(root: Path, kind: str, lang: str) -> None:
    root.mkdir(parents=True)
    (root / ".doccheck.json").write_text(json.dumps({"doc_language": lang}), encoding="utf-8", newline="")
    for argv in (["--type", kind], ["--add-feature", "sample"]):
        r = subprocess.run([sys.executable, "-X", "utf8", str(SCRIPTS / "seed_docs.py"), "--root", str(root), *argv],
                           capture_output=True, text=True, encoding="utf-8")
        assert r.returncode == 0, (argv, r.stdout, r.stderr)
    regenerate(root)


def regenerate(root: Path) -> None:
    for script, *args in (["gen_work_task_index.py"], ["gen_completed_index.py"], ["gen_traceability.py"],
                          ["gen_tags.py", "--sync-refs"], ["gen_tags.py"]):
        subprocess.run([sys.executable, "-X", "utf8", str(SCRIPTS / script), "--root", str(root), *args],
                       capture_output=True, text=True, encoding="utf-8")


def texts(root: Path) -> dict[str, str]:
    docs = root / "documents"
    return {p.relative_to(docs).as_posix(): p.read_text(encoding="utf-8") for p in sorted(docs.rglob("*.md"))}


def to_korean(text: str) -> str:
    """정의 밖 낱말만 한국어로 — 차단 칸 값을 줄머리보다 먼저(«Trigger:» 는 두 이름이 같은 영어 낱말이다)."""
    en, ko = W.table("en"), W.table("ko")
    for n in ("value.blocker.none", "value.blocker.blocked", "value.blocker.trigger"):
        sep = "" if n.endswith(".none") else ":"
        text = text.replace(f"**{en[n][0]}{sep}**", f"**{ko[n][0]}{sep}**")
    lines = text.split("\n")
    for i, line in enumerate(lines):
        header = i + 1 < len(lines) and re.match(r"^\|?\s*:?-{3,}", lines[i + 1])
        for n in out_names():
            e, k = en[n][0], ko[n][0]
            if n.startswith(("column.", "label.")):
                if header:
                    line = re.sub(r"(\|\s*)" + re.escape(e) + r"(\s*\|)", r"\g<1>" + k + r"\g<2>", line)
                continue
            if n.startswith("value.blocker."):   # 위에서 칸 꼴로만 바꿨다 — 줄머리 «Trigger» 와 낱말이 같다
                continue
            line = re.sub(r"\*\*" + re.escape(e) + r"(\.?:?)\*\*", "**" + k + r"\1**", line)
        lines[i] = line
    return "\n".join(lines)


def findings(root: Path) -> Counter:
    C.bind_languages(root)
    try:
        with redirect_stdout(StringIO()):
            got = C.run(root, "documents")
        return Counter(f.code for f in got if not f.code.startswith("R1"))
    finally:
        C.DL.unbind()
        W.bind(W.BASE_LANGUAGE)
        C._build_struct_patterns()


class OutOfDefinitionWords(unittest.TestCase):

    @classmethod
    def setUpClass(cls) -> None:
        cls.tmp = Path(tempfile.mkdtemp(prefix="ood_"))
        cls.pairs: dict[str, tuple[Path, Path]] = {}
        for kind in ("product", "tool"):
            en = cls.tmp / f"{kind}_en"
            seed(en, kind, "en")
            # 도구형 골격에는 설계가 없다 — 있을 때만 «미정» 표지를 하나 심는다
            sdd = next((en / "documents" / "SDD").rglob("*.md"), None)
            if sdd is not None:
                sdd.write_text(sdd.read_text(encoding="utf-8") + "\n" + UNDECIDED_EN, encoding="utf-8", newline="")
            ko = cls.tmp / f"{kind}_ko_words"
            shutil.copytree(en, ko)
            for p in (ko / "documents").rglob("*.md"):
                p.write_text(to_korean(p.read_text(encoding="utf-8")), encoding="utf-8", newline="")
            regenerate(en)
            regenerate(ko)
            cls.pairs[kind] = (en, ko)
        cls.ko_root = cls.tmp / "product_ko"
        seed(cls.ko_root, "product", "ko")

    @classmethod
    def tearDownClass(cls) -> None:
        shutil.rmtree(cls.tmp, ignore_errors=True)

    # ── SR-232 · 심는다 ──
    def test_planted_words_are_english(self) -> None:
        en_all = "\n".join(t for kind in self.pairs for t in texts(self.pairs[kind][0]).values())
        for word in ("**Actors**", "**Precondition**", "**Flow**", "**When it goes wrong**", "**What situation.**",
                     "**Requirement**", "**Verification**", "**Trigger:**", "| Blocker |", "| Deliverable |",
                     "**by definition**"):
            self.assertIn(word, en_all, word)
        for word in ("**행위자**", "**전제**", "**흐름**", "**어긋날 때**", "**요구**", "**검증**", "**트리거:**",
                     "| 차단 요소 |", "| 이행물 |", "**정의상**"):
            self.assertNotIn(word, en_all, word)

    def test_korean_project_plants_korean(self) -> None:
        ko_all = "\n".join(texts(self.ko_root).values())
        for word in ("**행위자**", "**요구**", "**검증**", "**트리거:**", "| 차단 요소 |", "| 이행물 |"):
            self.assertIn(word, ko_all, word)
        for word in ("**Actors**", "**Requirement**", "**Trigger:**", "| Blocker |"):
            self.assertNotIn(word, ko_all, word)
        for rel, text in texts(self.ko_root).items():
            self.assertEqual(W.localize(text, "ko"), text, rel)

    # ── SR-231 · 읽는다 ──
    def test_korean_copy_reads_the_same(self) -> None:
        for kind, (en, ko) in self.pairs.items():
            with self.subTest(kind=kind):
                self.assertNotEqual(texts(en), texts(ko))          # 정말 바꿨다
                self.assertEqual(findings(en), findings(ko))
                want = 1 if (en / "documents" / "SDD").is_dir() else 0
                self.assertEqual(len(G.collect_undecided(en)), want)
                self.assertEqual(len(G.collect_undecided(ko)), want)

    def test_generated_traceability_same(self) -> None:
        for kind, (en, ko) in self.pairs.items():
            with self.subTest(kind=kind):
                a = (en / "documents" / "Traceability.md").read_text(encoding="utf-8")
                b = (ko / "documents" / "Traceability.md").read_text(encoding="utf-8")
                self.assertEqual(to_korean(a), b)

    def test_unlisted_word_is_flagged(self) -> None:
        en = self.pairs["product"][0]
        odd = self.tmp / "product_odd"
        shutil.copytree(en, odd)
        ocd = next((odd / "documents" / "OCD").rglob("*.md"))
        text = ocd.read_text(encoding="utf-8")
        self.assertIn("**Actors**", text)
        ocd.write_text(text.replace("**Actors**", "**Participants**"), encoding="utf-8", newline="")
        self.assertGreater(findings(odd)["D26"], findings(en)["D26"])

    # ── SR-233 · 가리킨다 ──
    def test_notices_point_with_document_language_words(self) -> None:
        for name in PLACEHOLDER_NAMES:
            with self.subTest(name=name):
                en_en = D.message(name, "en", doc_lang="en")
                en_ko = D.message(name, "en", doc_lang="ko")
                ko_ko = D.message(name, "ko", doc_lang="ko")
                for text in (en_en, en_ko, ko_ko):
                    self.assertNotIn("{@", text)
                self.assertIsNone(HANGUL.search(en_en), en_en)
                self.assertIsNotNone(HANGUL.search(en_ko), en_ko)   # 가리키는 낱말만 한국어
                self.assertNotEqual(en_en, en_ko)

    def test_notice_words_are_table_words(self) -> None:
        text = D.message("D26.missing_fields_fix", "en", doc_lang="en")
        self.assertIn(f"「{W.written('line.scenario.context', 'en')}」", text)
        text = D.message("W8.blocker_forms", "en", doc_lang="ko")
        self.assertIn(f"`{W.written('value.blocker.none', 'ko')}`", text)


if __name__ == "__main__":
    unittest.main()
