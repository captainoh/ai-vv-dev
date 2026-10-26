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


if __name__ == "__main__":
    unittest.main()
