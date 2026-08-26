# -*- coding: utf-8 -*-
"""`검사 D30` — 진입점 §3 의 «항목 수» 가 구간 파일과 다르다 (체계 §3.13.2).

🔴 «지어낸 표본» 으로 잰다 — 실물 11구간은 지금 «전부 맞아» 안 맞는 경우를 못 보여 준다.
   탐지("잡아야 할 것을 잡나")를 재는 축이라 지어낸 표본이 안전하다(SDD §9.6).
"""

from __future__ import annotations

import contextlib
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import helpers  # noqa: F401 — scripts/ 를 sys.path 에 넣는다
import check_docs as C

TASK = """---
type: project_task
updated: 2026-08-26
status: reviewed
---

# Project_Task

| 항목 | 내용 |
|---|---|
| **진입점** | 없음 |

## 3. 완료

| 구간 | 기간 | 항목 | 파일 |
|---|---|---:|---|
{rows}
"""

SECTION = """---
type: completed
updated: 2026-08-26
status: reviewed
---

# 완료 이력

| 차수 | 날짜 | 항목 | module |
|---:|---|---|---|
{rows}
"""


class Base(unittest.TestCase):

    @contextlib.contextmanager
    def repo(self, sections):
        """`sections` — `(파일이름, 표에 적을 수, 실제 차수 목록)`."""
        with TemporaryDirectory() as td:
            root = Path(td)
            docs = root / "documents"
            (docs / "Project_Task").mkdir(parents=True)
            rows = []
            for name, said, nths in sections:
                rows.append(f"| {name} | 2026-08-26 ~ | {said} | "
                            f"[{name}](Project_Task/{name}.md) |")
                body = "\n".join(f"| {n} | 2026-08-26 | 항목 | — |" for n in nths)
                (docs / "Project_Task" / f"{name}.md").write_bytes(
                    SECTION.format(rows=body).encode("utf-8"))
            (docs / "Project_Task.md").write_bytes(
                TASK.format(rows="\n".join(rows)).encode("utf-8"))
            yield root

    def run_check(self, root):
        return C.check_section_counts(root, root / "documents")


class 맞을_때(Base):

    def test_맞으면_조용하다(self):
        with self.repo([("completed_001_030", 3, [1, 2, 3])]) as root:
            self.assertEqual(self.run_check(root), [])

    def test_여러_구간이_다_맞으면_조용하다(self):
        with self.repo([("completed_001_030", 2, [1, 2]),
                        ("completed_031_060", 3, [31, 32, 33])]) as root:
            self.assertEqual(self.run_check(root), [])


class 어긋날_때(Base):

    def test_적은_수가_크면_짚는다(self):
        with self.repo([("completed_001_030", 9, [1, 2, 3])]) as root:
            f = self.run_check(root)
            self.assertEqual(len(f), 1)
            self.assertIn("적힌 것 9", f[0].message)
            self.assertIn("차수 3", f[0].message)

    def test_적은_수가_작아도_짚는다(self):
        """🔴 «덜 셌다» 만 잡으면 반쪽이다 — 실사고는 9 vs 26 이었으나 반대도 난다."""
        with self.repo([("completed_001_030", 2, [1, 2, 3])]) as root:
            self.assertEqual(len(self.run_check(root)), 1)

    def test_어긋난_구간만_짚는다(self):
        with self.repo([("completed_001_030", 2, [1, 2]),
                        ("completed_031_060", 9, [31, 32])]) as root:
            f = self.run_check(root)
            self.assertEqual(len(f), 1)
            self.assertIn("completed_031_060", f[0].message)


class 제외(Base):

    def test_차수_이전_구간은_안_본다(self):
        """`completed_000_early` 는 차수를 매기기 전이라 셀 것이 없다 — `검사 W12` 와 같은 근거."""
        with self.repo([("completed_000_early", 54, [])]) as root:
            self.assertEqual(self.run_check(root), [])

    def test_링크가_깨졌으면_안_본다(self):
        """깨진 링크는 `검사 E3` 의 몫이다 — 두 검사가 같은 줄을 두 번 울리지 않는다."""
        with self.repo([("completed_001_030", 3, [1, 2, 3])]) as root:
            (root / "documents" / "Project_Task" / "completed_001_030.md").unlink()
            self.assertEqual(self.run_check(root), [])

    def test_진입점이_없으면_조용하다(self):
        with TemporaryDirectory() as td:
            root = Path(td)
            (root / "documents").mkdir()
            self.assertEqual(C.check_section_counts(root, root / "documents"), [])

    def test_주석이_붙어도_수만_본다(self):
        """`30 — 찼다` 의 「찼다」는 사람이 쓴 것이라 건드리지 않는다."""
        with self.repo([("completed_001_030", 3, [1, 2, 3])]) as root:
            t = root / "documents" / "Project_Task.md"
            s = t.read_text(encoding="utf-8").replace("| 3 |", "| 3 — 찼다 |")
            t.write_bytes(s.encode("utf-8"))
            self.assertEqual(self.run_check(root), [])


class 등재(unittest.TestCase):

    def test_전수_목록에_실려_있다(self):
        self.assertIn("D30", C.CODE_ORDER)
        self.assertIn("D30", C.CODE_DESC)

    def test_보편이_아니라_project_task_전용이다(self):
        """🔴 `UNIVERSAL_CODES` 에 넣으면 완전성 검사가 헛돈다(289차 실사고)."""
        self.assertNotIn("D30", C.UNIVERSAL_CODES)
        self.assertEqual(C._code_types()["D30"], frozenset({"project_task"}))


if __name__ == "__main__":
    unittest.main()
