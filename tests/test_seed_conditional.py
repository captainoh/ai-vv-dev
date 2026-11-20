# -*- coding: utf-8 -*-
"""seed 가 «조건부» 문서를 안 심는가 (체계 §2.3 · v8.156 · 2026-09-02).

이 시험이 지키는 것은 셋이다.

  · module형에 `Project_Task.md` 를 **안 심는가** — 흡수 상태의 정본은 top 이다
  · 다른 유형에는 **여전히 심는가** — 조건이 module 에만 걸린다
  · 안 심었다는 것을 **말로 알리는가** — 침묵은 「해당 없음」과 구별되지 않는다(SR-68)

🔴 셋째가 이 변경의 «경계» 다. 안 심는 것만으로는 그 문서가 필요한 사람이
   그것을 알 길이 없다 — 규칙을 아는 사람만 두게 되어 조용히 빠진다.
"""
from __future__ import annotations

import io
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import seed_docs as S  # noqa: E402
import message_assert as MA  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def _plan_names(tmp: Path, kind: str) -> set[str]:
    (tmp / "documents").mkdir(parents=True, exist_ok=True)
    files, _dirs, _skels = S.plan(tmp, kind, S.templates_by_type())
    return {p.name for p, _t, _b in files}


class 조건부_문서(unittest.TestCase):
    def setUp(self) -> None:
        import tempfile
        self.tmp = Path(tempfile.mkdtemp(prefix="seedcond_"))

    def tearDown(self) -> None:
        import shutil
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_module형은_Project_Task_를_안_심는다(self) -> None:
        self.assertNotIn("Project_Task.md", _plan_names(self.tmp, "module"))

    def test_다른_유형에는_여전히_심는다(self) -> None:
        for kind in ("product", "tool"):
            with self.subTest(kind=kind):
                d = self.tmp / kind
                self.assertIn("Project_Task.md", _plan_names(d, kind))

    def test_module형도_나머지_셋은_심는다(self) -> None:
        # 🔴 「안 심는다」가 통째 건너뛰기로 번지지 않는지 본다
        got = _plan_names(self.tmp, "module")
        self.assertEqual(got, {"README.md", "Traceability.md"})

    def test_안_심었다는_것을_말로_알린다(self) -> None:
        hand = S.HAND_PLACED.get("module")
        self.assertIsNotNone(hand)
        joined = " ".join(MA.rendered(n, "ko") for n in hand)
        self.assertIn("Project_Task.md", joined)
        self.assertIn("module_task.md", joined)

    def test_조건부_목록과_안내가_짝이다(self) -> None:
        # 🔴 한쪽만 늘면 «안 심는데 아무 말도 없는» 유형이 생긴다
        self.assertEqual(set(S.CONDITIONAL), set(S.HAND_PLACED))


class 규칙과_어긋나지_않는가(unittest.TestCase):
    def test_체계가_module_Project_Task_를_조건부로_적는다(self) -> None:
        # 🔴 코드가 규칙보다 앞서 가지 않는지 본다 — 규칙이 정본이다
        txt = (ROOT / "documents" / "documentation_system"
               / "020_scope.md").read_text(encoding="utf-8")
        row = [l for l in txt.split("\n")
               if l.startswith("| **`Project_Task.md`**")]
        self.assertEqual(len(row), 1, "module 채택 표의 그 행이 하나여야 한다")
        self.assertIn("조건부", row[0])


if __name__ == "__main__":
    unittest.main()
