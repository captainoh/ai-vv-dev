"""`검사 D20` — 작업 문서가 «자기 진행 상태» 를 근거로 걸었나 (체계 §5.5.3).

🔴 파일이 아니라 «누가» 가 판정 축이다 — 그 파일을 «재는» 문서는 정당하다.
"""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import check_docs


def _run(files: dict) -> list:
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        for rel, text in files.items():
            p = root / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(text.encode("utf-8"))
        out = []
        for path in sorted(root.rglob("*.md")):
            doc = check_docs.load(path, root)
            out += [f for f in check_docs.check_source_progress(doc) if f.code == "D20"]
        return out


PLAN = """---
type: work_plan
updated: 2026-08-25
status: draft
source:
  - documents/Project_Task.md
---

# 계획
"""

CLEAN = """---
type: work_plan
updated: 2026-08-25
status: draft
source:
  - scripts/check_docs.py
---

# 계획
"""

METRIC = """---
type: analysis
updated: 2026-08-25
status: reviewed
source:
  - documents/Project_Task.md
---

# 재는 문서
"""


class SourceProgress(unittest.TestCase):
    def test_work_plan_that_sources_project_task_is_flagged(self):
        got = _run({"documents/Works/x/work_plan.md": PLAN})
        self.assertEqual(len(got), 1, got)
        self.assertIn("Project_Task.md", got[0].message)

    def test_work_plan_without_it_is_clean(self):
        self.assertEqual(_run({"documents/Works/x/work_plan.md": CLEAN}), [])

    def test_analysis_that_measures_the_file_is_not_flagged(self):
        """🔴 파일이 아니라 «누가» 가 축이다 — 재는 문서는 정당하다."""
        self.assertEqual(_run({"documents/Analysis/m.md": METRIC}), [])

    def test_work_task_and_module_task_count_too(self):
        for name in ("work_task.md", "module_task.md"):
            text = PLAN.replace("documents/Project_Task.md", f"documents/{name}")
            got = _run({"documents/Works/x/work_plan.md": text})
            self.assertEqual(len(got), 1, (name, got))


if __name__ == "__main__":
    unittest.main()
