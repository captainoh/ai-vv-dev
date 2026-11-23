# -*- coding: utf-8 -*-
"""구조 낱말 뒤에 병기를 덧붙여도 지적이 늘지 않는다 — 병기 관문 시험.

설계: documents/SDD/020_SDD_rule_monitoring/220_structural_words.md §22.3<!--r742560378218--> (DD-RM-59)
요구: SR-141 — 검사와 생성기가 구조 낱말 뒤의 다른 언어 병기를 받아들인다
경위: documents/Implementation/rule_monitoring/doc_checker/feature_task/phase_258.md

🔴 이 시험은 «고치기 전에는 실패» 했다(2026-10-26) — 2026-10-24 실험이 그 꼴을 먼저 보였다.
   지적 넷이 늘고 완료 색인 생성기가 쓰기를 거부했다.
🔴 판정선은 둘이다 — 생성기가 거부하지 않는다 · 지적이 기준선과 같다.
   기준선은 같은 project 를 병기 없이 돌린 결과다 — 세어서 고정하지 않는다.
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
import seed_docs as S  # noqa: E402

# 구조 낱말 → 덧붙일 병기. 낱말 목록은 시험 안에 둔다(설계 관문 시험의 걸음 3).
HEADINGS = {"변경이력": "Change History", "용어 요약표": "Glossary", "진행 중": "In Progress",
            "예정": "Planned", "완료": "Done", "단별 현황": "Status by Stage",
            "끊긴 자리": "Breaks", "Phase 목록": "Phase List"}
LABELS = {"성격": "Nature", "진입점": "Entry Point", "상위": "Parent", "하위": "Child",
          "제외": "Excluded", "입도": "Granularity", "완료 이력": "Completed History",
          "생성": "Generated", "현재 상태": "Current State", "되는 항목": "Covered Items",
          "다음 작업": "Next Task", "경위": "Background", "진척": "Progress", "형태": "Form",
          "변경 대상": "Change Target"}

_HEAD = re.compile(r"^(#{2,4} (?:\d+\. )?)(.+?)\s*$")
_LABEL = re.compile(r"^\| \*\*([^*|]{1,20})\*\* \|")

# 생성기 차례 — doc-work §1.7 에서 이 project 에 닿는 것만.
GENERATORS = [
    ["gen_work_task_index.py"],
    ["gen_completed_index.py"],
    ["gen_traceability.py"],
    ["gen_tags.py", "--sync-refs"],
    ["gen_tags.py"],
]


def add_gloss(docs: Path) -> int:
    """구조 낱말 뒤에 « (English)» 를 덧붙인다 — 번호 사전은 건드리지 않는다."""
    n = 0
    for p in sorted(docs.rglob("*.md")):
        if p.name == "Tag.md":
            continue
        lines = p.read_bytes().decode("utf-8").split("\n")
        for i, line in enumerate(lines):
            m = _HEAD.match(line)
            if m and m.group(2) in HEADINGS:
                lines[i] = f"{m.group(1)}{m.group(2)} ({HEADINGS[m.group(2)]})"
                n += 1
                continue
            m = _LABEL.match(line)
            if m and m.group(1) in LABELS:
                k = m.group(1)
                lines[i] = line.replace(f"| **{k}** |", f"| **{k} ({LABELS[k]})** |", 1)
                n += 1
        p.write_bytes("\n".join(lines).encode("utf-8"))
    return n


def run_generators(root: Path) -> list[tuple[str, int, str]]:
    """생성기를 차례로 돌린다 — (이름, 종료 코드, 출력)."""
    out = []
    for script, *args in GENERATORS:
        r = subprocess.run([sys.executable, "-X", "utf8", str(SCRIPTS / script), "--root", str(root), *args],
                           capture_output=True, text=True, encoding="utf-8")
        out.append((" ".join([script, *args]), r.returncode, (r.stdout + r.stderr).strip()))
    return out


def findings(root: Path) -> Counter:
    with redirect_stdout(StringIO()):
        got = C.run(root, "documents")
    return Counter((f.code, f.path) for f in got)


def seed_project(root: Path) -> None:
    """도구형을 심고 Feature 하나를 연다 — 심는 도구는 한국어 작성예시로만 돈다."""
    root.mkdir(parents=True)
    for argv in (["--type", "tool"], ["--add-feature", "sample"]):
        old = sys.argv
        sys.argv = ["seed_docs", "--root", str(root), *argv]
        try:
            with redirect_stdout(StringIO()):
                assert S.main() == 0, argv
        finally:
            sys.argv = old


class StructuralGloss(unittest.TestCase):

    @classmethod
    def setUpClass(cls) -> None:
        cls._td = tempfile.mkdtemp()
        cls.root = Path(cls._td) / "demo"
        seed_project(cls.root)
        run_generators(cls.root)
        cls.base = findings(cls.root)
        cls.glossed = add_gloss(cls.root / "documents")
        cls.runs = run_generators(cls.root)
        cls.after = findings(cls.root)

    @classmethod
    def tearDownClass(cls) -> None:
        shutil.rmtree(cls._td, ignore_errors=True)

    def test_병기를_실제로_덧붙였다(self):
        """짝 — 덧붙인 것이 없으면 아래 두 시험이 아무것도 안 잰다."""
        self.assertGreater(self.glossed, 10)

    def test_생성기가_쓰기를_거부하지_않는다(self):
        bad = [(name, out.splitlines()[-1] if out else "") for name, rc, out in self.runs if rc != 0]
        self.assertEqual(bad, [], f"병기 뒤 거부한 생성기: {bad}")

    def test_지적이_기준선과_같다(self):
        more = self.after - self.base
        self.assertEqual(more, Counter(), f"병기 뒤 늘어난 지적: {dict(more)}")


import struct_words as W  # noqa: E402


def to_doc_language(docs: Path, lang: str) -> int:
    """구조 낱말을 그 언어 표의 «쓰는 낱말» 로 바꾼다 — 본문은 그대로(IT-49 의 «구조 낱말만 바꾼 한 벌»)."""
    ko, other = W.table("ko"), W.table(lang)
    swap = {ko[n][0]: other[n][0] for n in ko}
    n = 0
    for p in sorted(docs.rglob("*.md")):
        if p.name == "Tag.md":
            continue
        lines = p.read_bytes().decode("utf-8").split("\n")
        for i, line in enumerate(lines):
            m = _HEAD.match(line)
            if m and m.group(2) in swap:
                lines[i] = f"{m.group(1)}{swap[m.group(2)]}"
                n += 1
                continue
            m = _LABEL.match(line)
            if m and m.group(1) in swap:
                k = m.group(1)
                lines[i] = line.replace(f"| **{k}** |", f"| **{swap[k]}** |", 1)
                n += 1
        p.write_bytes("\n".join(lines).encode("utf-8"))
    return n


def set_doc_language(root: Path, lang: str) -> None:
    cfg = root / ".doccheck.json"
    data = json.loads(cfg.read_text(encoding="utf-8")) if cfg.is_file() else {}
    data["doc_language"] = lang
    cfg.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def bound_findings(root: Path) -> Counter:
    """그 루트의 문서 언어로 묶고 센다 — `main` 이 하는 묶기를 시험이 대신한다."""
    C.bind_languages(root)
    try:
        return findings(root)
    finally:
        # 🔴 둘 다 되돌린다 — `bind_languages` 는 표시 언어도 묶는다(문서 언어가 표시 언어의 셋째 차례).
        #    안 되돌리면 같은 프로세스의 뒤 시험이 영어 알림을 받는다(2026-11-23 회귀에서 한 건 깨졌다).
        C.DL.unbind()
        W.bind(W.BASE_LANGUAGE)
        C._build_struct_patterns()


class EnglishWords(unittest.TestCase):
    """문서 언어 영어 — 구조 낱말만 표의 영어 낱말로 바꿔도 지적이 같다(IT-49 · SR-227 · DD-RM-91)."""

    @classmethod
    def setUpClass(cls) -> None:
        cls._td = tempfile.mkdtemp()
        cls.root = Path(cls._td) / "demo_en"
        seed_project(cls.root)
        set_doc_language(cls.root, "en")
        run_generators(cls.root)
        cls.base = bound_findings(cls.root)
        cls.swapped = to_doc_language(cls.root / "documents", "en")
        cls.runs = run_generators(cls.root)
        cls.after = bound_findings(cls.root)

    @classmethod
    def tearDownClass(cls) -> None:
        shutil.rmtree(cls._td, ignore_errors=True)

    def test_영어_낱말로_실제로_바꿨다(self):
        self.assertGreater(self.swapped, 10)

    def test_생성기가_쓰기를_거부하지_않는다(self):
        bad = [(name, out.splitlines()[-1] if out else "") for name, rc, out in self.runs if rc != 0]
        self.assertEqual(bad, [], f"영어 낱말 뒤 거부한 생성기: {bad}")

    def test_지적이_한국어_한_벌과_같다(self):
        more = self.after - self.base
        self.assertEqual(more, Counter(), f"영어 낱말 뒤 늘어난 지적: {dict(more)}")

    def test_R1_을_건너뛰고_그_사실을_남긴다(self):
        """DD-RM-60 — 문서 언어가 ko 가 아니면 `검사 R1` 을 돌리지 않고 `[R1:skip]` 한 줄을 낸다."""
        self.assertFalse([k for k in self.after if k[0].startswith("R1")])
        r = subprocess.run([sys.executable, "-X", "utf8", str(SCRIPTS / "check_docs.py"), "--root", str(self.root)],
                           capture_output=True, text=True, encoding="utf-8")
        self.assertIn("[R1:skip]", r.stdout)
        j = subprocess.run([sys.executable, "-X", "utf8", str(SCRIPTS / "check_docs.py"), "--root", str(self.root), "--json"],
                           capture_output=True, text=True, encoding="utf-8")
        self.assertIn("[R1:skip]", j.stderr)
        json.loads(j.stdout)                       # 기계용 출력의 꼴은 그대로다

    def test_짝_한국어로만_읽으면_짚힌다(self):
        """짝 — 표 없이(한국어로만) 읽으면 영어 낱말 문서가 지적을 받아야 위 시험이 무언가를 잰다."""
        W.bind(W.BASE_LANGUAGE)
        C._build_struct_patterns()
        ko_only = findings(self.root)
        self.assertGreater(sum((ko_only - self.after).values()), 0)


class NotInTable(unittest.TestCase):
    """표에 없는 영어 구조 제목 · 열쇠는 기존 검사가 짚는다(`검사 W14` · `D12` · `L2` — 3-1 물음 4 가의 조건)."""

    @classmethod
    def setUpClass(cls) -> None:
        cls._td = tempfile.mkdtemp()
        cls.root = Path(cls._td) / "demo_odd"
        seed_project(cls.root)
        set_doc_language(cls.root, "en")
        to_doc_language(cls.root / "documents", "en")
        run_generators(cls.root)
        cls.base = bound_findings(cls.root)

    @classmethod
    def tearDownClass(cls) -> None:
        shutil.rmtree(cls._td, ignore_errors=True)

    def _swap_once(self, old: str, new: str, code: str) -> None:
        docs = self.root / "documents"
        for p in sorted(docs.rglob("*.md")):
            if p.name == "Tag.md":
                continue
            text = p.read_text(encoding="utf-8")
            if old not in text:
                continue
            rel = p.relative_to(self.root).as_posix()
            p.write_text(text.replace(old, new, 1), encoding="utf-8")
            try:
                after = bound_findings(self.root)
            finally:
                p.write_text(text, encoding="utf-8")
            grew = {k: v for k, v in (after - self.base).items() if k[0].startswith(code)}
            if grew:
                return
        self.fail(f"{old!r} → {new!r} 를 어느 문서에서도 {code} 가 짚지 않았다")

    def test_변경이력_제목(self):
        self._swap_once("## Change History", "## Revision History", "W14")

    def test_상위_열쇠(self):
        self._swap_once("| **Parent** |", "| **Upper** |", "L2")

    def test_진입점_열쇠(self):
        self._swap_once("| **Entry Point** |", "| **Entrance** |", "D12")


if __name__ == "__main__":
    unittest.main()
