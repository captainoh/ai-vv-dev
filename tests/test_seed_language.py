# -*- coding: utf-8 -*-
"""심는 도구가 문서 언어의 구조 낱말로 심는다 — 한국어 작성예시의 본문은 그대로.

설계: documents/SDD/040_SDD_documentation_system/031_seed.md §3.27<!--r821061272031--> (DD-DS-30)
요구: SR-228 — 심는 도구는 문서 언어의 구조 낱말로 심고, 그 언어의 낱말이 없으면 한국어로 심는다
시험 계획: IT-49 의 심기 몫

🔴 판정선 넷 — 영어 구조 낱말로 심긴다 · 본문은 한국어 작성예시 · 지적이 한국어로 심은 한 벌과 같다 ·
   표에 없는 언어면 한국어로 심고 한 줄 알린다.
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
import struct_words as W  # noqa: E402

_HEAD = re.compile(r"^#{1,6}\s+(?:\d+\.\s*)?(.+?)\s*$")


def seed(root: Path, lang: str | None) -> str:
    root.mkdir(parents=True)
    # 🔴 한국어 한 벌에도 설정 파일을 둔다 — 설정이 있어야 도는 검사(`검사 D65`)가 두 벌에서 같게 돈다
    (root / ".doccheck.json").write_text(json.dumps({"doc_language": lang or "ko"}), encoding="utf-8")
    out = []
    for argv in (["--type", "tool"], ["--add-feature", "sample"]):
        r = subprocess.run([sys.executable, "-X", "utf8", str(SCRIPTS / "seed_docs.py"), "--root", str(root), *argv],
                           capture_output=True, text=True, encoding="utf-8")
        assert r.returncode == 0, (argv, r.stdout, r.stderr)
        out.append(r.stdout)
    for script, *args in (["gen_work_task_index.py"], ["gen_completed_index.py"], ["gen_traceability.py"],
                          ["gen_tags.py", "--sync-refs"], ["gen_tags.py"]):
        subprocess.run([sys.executable, "-X", "utf8", str(SCRIPTS / script), "--root", str(root), *args],
                       capture_output=True, text=True, encoding="utf-8")
    return "\n".join(out)


def headings(docs: Path) -> set[str]:
    found: set[str] = set()
    for p in docs.rglob("*.md"):
        fence = False
        for line in p.read_text(encoding="utf-8").splitlines():
            if line.lstrip().startswith(("```", "~~~")):
                fence = not fence
                continue
            m = _HEAD.match(line)
            if m and not fence:
                found.add(m.group(1))
    return found


def bound_findings(root: Path) -> Counter:
    C.bind_languages(root)
    try:
        with redirect_stdout(StringIO()):
            got = C.run(root, "documents")
        return Counter(f.code for f in got if not f.code.startswith("R1"))
    finally:
        C.DL.unbind()
        W.bind(W.BASE_LANGUAGE)
        C._build_struct_patterns()


class SeedLanguage(unittest.TestCase):

    @classmethod
    def setUpClass(cls) -> None:
        cls._td = Path(tempfile.mkdtemp())
        cls.ko = cls._td / "ko"
        cls.en = cls._td / "en"
        cls.xx = cls._td / "xx"
        seed(cls.ko, None)
        seed(cls.en, "en")
        cls.xx_out = seed(cls.xx, "xx")

    @classmethod
    def tearDownClass(cls) -> None:
        shutil.rmtree(cls._td, ignore_errors=True)

    def test_영어_구조_낱말로_심긴다(self):
        en = headings(self.en / "documents")
        self.assertIn("Change History", en)
        self.assertNotIn("변경이력", en)
        ko = headings(self.ko / "documents")
        self.assertIn("변경이력", ko)

    def test_머리글_열쇠도_영어(self):
        text = "\n".join(p.read_text(encoding="utf-8") for p in (self.en / "documents").rglob("*.md"))
        self.assertIn("| **Entry Point** |", text)
        self.assertNotIn("| **진입점** |", text)

    def test_머리글_표_머리_줄과_Works_색인_머리도_영어(self):
        """Q-583 — 표지 바로 아래 머리 줄만 · Works 색인 표 머리는 열 이름 갈래로(DD-RM-91)."""
        mark = "<!--tag:head_table-->\n"
        for p in (self.en / "documents").rglob("*.md"):
            text = p.read_text(encoding="utf-8")
            if mark in text:
                self.assertIn(mark + "| Item | Content |", text, p.name)
        works = (self.en / "documents" / "Works" / "README.md").read_text(encoding="utf-8")
        self.assertIn("| issue | What was done | Closed |", works)
        ko_works = (self.ko / "documents" / "Works" / "README.md").read_text(encoding="utf-8")
        self.assertIn("| issue | 무엇을 했나 | 마감 |", ko_works)

    def test_진입_문서의_표_머리와_절_이름도_영어(self):
        """Q-592 — 심기만 하는 표 머리 여섯 · 절 «판단» · Phase 목록 표 머리(생성기가 두 꼴을 받아 한 벌)(DD-RM-91)."""
        docs = self.en / "documents"
        task = (docs / "Project_Task.md").read_text(encoding="utf-8")
        self.assertIn("| Task | Status | Link |", task)
        self.assertIn("| No. | Purpose | Blocker |", task)
        readme = (docs / "README.md").read_text(encoding="utf-8")
        self.assertIn("| What you want to know | Where to look |", readme)
        self.assertIn("| Information | Source of truth |", readme)
        trace = (docs / "Traceability.md").read_text(encoding="utf-8")
        self.assertIn("## 3. Judgement", trace)
        self.assertIn("| Market requirement | Fulfilled by these scenarios |", trace)
        self.assertIn("| Scenario | Fulfilled by these requirements |", trace)
        phase = (docs / "Implementation" / "sample" / "feature_task.md").read_text(encoding="utf-8")
        self.assertEqual(phase.count("| # | Phase |"), 1)
        self.assertIn("| # | Phase | Status |", phase)
        ko = self.ko / "documents"
        self.assertIn("| 작업 | 상태 | 링크 |", (ko / "Project_Task.md").read_text(encoding="utf-8"))
        self.assertIn("## 3. 판단", (ko / "Traceability.md").read_text(encoding="utf-8"))
        self.assertIn("| # | Phase | 상태 |",
                      (ko / "Implementation" / "sample" / "feature_task.md").read_text(encoding="utf-8"))

    def test_예정_표_머리는_두_꼴_모두_찾아_골격_줄을_붙인다(self):
        """Q-592 — 심는 도구가 예정 표 머리를 다시 찾는다(DD-RM-91 «쓰고 다시 찾는 표 머리»).

        영어 머리로 심은 표에도, 이 변경 전에 한국어 머리로 심은 en 루트의 표에도 골격 예정 줄이 붙어야 한다.
        """
        trigger = f"| **{W.written('value.blocker.trigger', 'en')}:**"
        task = (self.en / "documents" / "Project_Task.md").read_text(encoding="utf-8")
        self.assertIn(trigger, task)
        old = self._td / "en_old_head"
        shutil.copytree(self.en, old)
        pt = old / "documents" / "Project_Task.md"
        text = pt.read_text(encoding="utf-8").replace("| No. | Purpose | Blocker |", "| 번호 | 목적 | 차단 요소 |")
        pt.write_text("\n".join(l for l in text.split("\n") if "를 채운다**" not in l), encoding="utf-8")
        r = subprocess.run([sys.executable, "-X", "utf8", str(SCRIPTS / "seed_docs.py"), "--root", str(old),
                            "--type", "tool"], capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        again = pt.read_text(encoding="utf-8")
        self.assertIn("| 번호 | 목적 | 차단 요소 |", again)
        self.assertIn(trigger, again)

    def test_형태_칸의_값도_영어로_심긴다(self):
        row = "| **형태** | **사슬형** — 큰 설계를 여러 파일로 쪼갰다 |"
        self.assertEqual(W.localize(row, "en"), "| **Form** | **Chain-type** — 큰 설계를 여러 파일로 쪼갰다 |")
        self.assertEqual(W.localize("사슬형은 본문이다", "en"), "사슬형은 본문이다")

    def test_본문은_한국어_작성예시_그대로(self):
        """구조 낱말만 바뀐다 — 한국어 본문 글자가 남아 있어야 한다(옮기는 것은 AI 몫)."""
        text = "\n".join(p.read_text(encoding="utf-8") for p in (self.en / "documents").rglob("*.md"))
        self.assertRegex(text, r"[가-힣]{4,}")

    def test_지적이_한국어로_심은_한_벌과_같다(self):
        self.assertEqual(bound_findings(self.en), bound_findings(self.ko))

    def test_표에_없는_언어면_한국어로_심고_알린다(self):
        self.assertIn("변경이력", headings(self.xx / "documents"))
        self.assertIn("«xx»", self.xx_out)


if __name__ == "__main__":
    unittest.main()
