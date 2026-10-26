# -*- coding: utf-8 -*-
"""본문을 다른 언어로 옮겨도 지적이 늘지 않는다 — 본문 언어 관문 시험.

설계: documents/SDD/020_SDD_rule_monitoring/220_structural_words.md §22.4<!--r590342272312--> (DD-RM-60)
요구: SR-140 — 검사가 다른 언어로 옮긴 본문을 받아들인다
경위: documents/Implementation/rule_monitoring/doc_checker/feature_task/phase_258.md

🔴 옮기는 것은 «본문 문장» 뿐이다 — 운용 문서의 흐름 그대로다(OC-0038 흐름 4).
   제목 · 표 · 줄머리의 굵은 라벨 · 링크 · 숨은 번호 · 코드는 그대로 둔다 — 그것은 구조 낱말이거나 기계가 읽는 값이다.
🔴 판정선 — 지적이 기준선보다 늘지 않는다. 늘면 그 검사가 한국어 본문을 전제한 것이다.
"""
from __future__ import annotations

import re
import shutil
import tempfile
import unittest
from collections import Counter
from pathlib import Path

from test_structural_gloss import findings, run_generators, seed_project

ENGLISH = "This sentence was translated into English."

_SKIP = re.compile(r"^\s*(#|\||<!--)")
_FENCE = re.compile(r"^\s*(```|~~~)")
_HEAD = re.compile(r"^(\s*(?:[-*]|\d+\.|>)\s+)?(\*\*[^*]+\*\*:?\s*)?(.*)$")
_HANGUL = re.compile(r"[가-힣]")


def translate_body(docs: Path) -> int:
    """한글 본문 문장을 영어 문장으로 바꾼다 — 줄머리 표지와 굵은 라벨은 남긴다."""
    n = 0
    for p in sorted(docs.rglob("*.md")):
        if p.name == "Tag.md":
            continue
        lines = p.read_bytes().decode("utf-8").split("\n")
        front = lines[:1] == ["---"]
        fence = False
        for i, line in enumerate(lines):
            if front:
                if i > 0 and line == "---":
                    front = False
                continue
            if _FENCE.match(line):
                fence = not fence
                continue
            if fence or not line.strip() or _SKIP.match(line):
                continue
            if "[" in line or "<!--" in line or "`" in line:
                continue
            m = _HEAD.match(line)
            rest = m.group(3)
            if not _HANGUL.search(rest):
                continue
            lines[i] = (m.group(1) or "") + (m.group(2) or "") + ENGLISH
            n += 1
        p.write_bytes("\n".join(lines).encode("utf-8"))
    return n


class BodyLanguageGate(unittest.TestCase):

    @classmethod
    def setUpClass(cls) -> None:
        cls._td = tempfile.mkdtemp()
        cls.root = Path(cls._td) / "demo"
        seed_project(cls.root)
        run_generators(cls.root)
        cls.base = findings(cls.root)
        cls.translated = translate_body(cls.root / "documents")
        cls.runs = run_generators(cls.root)
        cls.after = findings(cls.root)

    @classmethod
    def tearDownClass(cls) -> None:
        shutil.rmtree(cls._td, ignore_errors=True)

    def test_본문을_실제로_옮겼다(self):
        """짝 — 옮긴 것이 없으면 아래 시험이 아무것도 안 잰다."""
        self.assertGreater(self.translated, 10)

    def test_생성기가_쓰기를_거부하지_않는다(self):
        bad = [(name, out.splitlines()[-1] if out else "") for name, rc, out in self.runs if rc != 0]
        self.assertEqual(bad, [], f"본문을 옮긴 뒤 거부한 생성기: {bad}")

    def test_지적이_늘지_않는다(self):
        more = self.after - self.base
        self.assertEqual(more, Counter(), f"본문을 옮긴 뒤 늘어난 지적: {dict(more)}")


if __name__ == "__main__":
    unittest.main()
