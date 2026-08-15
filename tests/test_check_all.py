# -*- coding: utf-8 -*-
"""검사 묶음 회귀 시험 — `scripts/check_all.py`.

🔴 **여기서 지키는 것은 «건너뛰기가 옳은 단계만 건너뛰는가»** 다.
   묶음은 조용히 덜 돌아도 요약이 초록이라, 빠진 것이 보이지 않는다.
"""

from __future__ import annotations

import subprocess
import sys
import unittest
from pathlib import Path

from helpers import REPO, TempRepo

import check_all as A


class TestSkipKeys(unittest.TestCase):
    """`SKIP_IF_MISSING` 의 열쇠는 «단계 이름» 이다 (2026-08-13)."""

    def test_keys_are_existing_step_labels(self):
        """🔴 열쇠가 라벨과 어긋나면 **건너뛰기가 조용히 사라진다.**

        종전에는 열쇠가 «스크립트» 였는데, 6단계가 `check_docs.py` 를 두 번째로 쓰면서
        그대로 두면 `skills/` 가 없는 저장소에서 **3단계까지 함께** 건너뛰었다.
        """
        labels = {label for label, _, _ in A.CHECKS}
        self.assertTrue(set(A.SKIP_IF_MISSING) <= labels,
                        f"단계 이름이 아닌 열쇠: {set(A.SKIP_IF_MISSING) - labels}")

    def test_format_step_is_never_skipped(self):
        """서식·규격(3)은 어느 저장소에서도 건너뛰지 않는다 — 그것이 이 묶음의 뼈대다."""
        self.assertNotIn("3) 서식·규격", A.SKIP_IF_MISSING)


class TestSkillsAxisSkip(unittest.TestCase):
    """`skills/` 가 없는 저장소에서 6만 건너뛰고 3은 돈다."""

    def _run(self, root: Path) -> str:
        p = subprocess.run([sys.executable, str(REPO / "scripts" / "check_all.py"),
                            "--root", str(root), "--quiet"],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        return p.stdout + p.stderr

    def test_skills_step_skipped_but_format_runs(self):
        with TempRepo() as r:
            r.doc("documents/x.md", "# 제목\n\n본문이다.\n")
            out = self._run(r.root)
            self.assertRegex(out, r"6\) skills 축\s+건너뜀")
            self.assertNotRegex(out, r"3\) 서식·규격\s+건너뜀")


class TestWorkspaceAxis(unittest.TestCase):
    """7단계만 root 가 «작업공간» 이다 (2026-08-14 · 체계 §1.4).

    🔴 이 단계가 저장소 밖을 보는 유일한 것이라, 열쇠가 어긋나면
       «저장소 루트를 작업공간으로 착각해» 엉뚱한 곳을 검사한다.
    """

    def _run(self, root: Path) -> str:
        p = subprocess.run([sys.executable, str(REPO / "scripts" / "check_all.py"),
                            "--root", str(root), "--quiet"],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        return p.stdout + p.stderr

    def test_keys_are_existing_step_labels(self):
        labels = {label for label, _, _ in A.CHECKS}
        self.assertTrue(set(A.WORKSPACE_STEPS) <= labels,
                        f"단계 이름이 아닌 열쇠: {set(A.WORKSPACE_STEPS) - labels}")

    def test_find_workspace_walks_up(self):
        with TempRepo() as r:
            (r.root / A.WORKSPACE_MARK).mkdir()
            deep = r.root / "documents" / "Works"
            deep.mkdir(parents=True)
            self.assertEqual(A.find_workspace(deep), r.root.resolve())

    def test_find_workspace_returns_none(self):
        """🔴 «없다» 를 «여기다» 로 대신하지 않는다 — 그러면 엉뚱한 곳을 검사한다."""
        with TempRepo() as r:
            self.assertIsNone(A.find_workspace(r.root / "documents"))

    def test_step_skipped_without_workspace(self):
        with TempRepo() as r:
            r.doc("documents/x.md", "# 제목\n\n본문이다.\n")
            out = self._run(r.root)
            self.assertRegex(out, r"7\) 작업공간 축\s+건너뜀")
            self.assertNotRegex(out, r"3\) 서식·규격\s+건너뜀")

    def test_step_runs_with_workspace(self):
        with TempRepo() as r:
            r.doc("documents/x.md", "# 제목\n\n본문이다.\n")
            (r.root / A.WORKSPACE_MARK).mkdir()
            out = self._run(r.root)
            self.assertNotRegex(out, r"7\) 작업공간 축\s+건너뜀")


class TestSubtreeAxis(unittest.TestCase):
    """8단계 — 흡수된 하위 저장소가 «없으면» 건너뛴다 (2026-08-15).

    🔴 침묵 쪽이 판정선이다. 루트가 하나뿐인 저장소에서 8이 돌면
       3단계와 **같은 것을 두 번** 보게 되어 보고가 두 배가 된다.
    🔴 그러면서 3단계는 **여전히 돌아야** 한다 — 6단계가 2026-08-13 에 겪은
       「열쇠를 잘못 잡아 3까지 함께 건너뛴」 실패를 되풀이하지 않는다.
    """

    def _run(self, root: Path) -> str:
        p = subprocess.run([sys.executable, str(REPO / "scripts" / "check_all.py"),
                            "--root", str(root)], capture_output=True, text=True)
        return p.stdout

    def test_key_is_an_existing_step_label(self):
        labels = {label for label, _, _ in A.CHECKS}
        self.assertTrue(A.SUBTREE_STEPS <= labels,
                        f"단계 이름이 아닌 열쇠: {A.SUBTREE_STEPS - labels}")

    def test_skipped_without_subtree(self):
        with TempRepo() as r:
            r.doc("documents/x.md", "# 제목\n\n본문이다.\n")
            out = self._run(r.root)
            self.assertRegex(out, r"8\) 다중 루트\s+건너뜀")
            self.assertNotRegex(out, r"3\) 서식·규격\s+건너뜀")

    def test_has_subtree_is_false_on_plain_repo(self):
        """🔴 판정 함수 자체를 굳힌다 — 트레일러가 없으면 False 다."""
        with TempRepo() as r:
            self.assertFalse(A.has_subtree(r.root))

    def test_step_3_keeps_the_baseline(self):
        """🔴 8 을 더하면서 3 의 «기준선 대조» 를 잃지 않았다.

        `--all-roots` 는 루트마다 기준선이 갈려 check_docs 가 대조를 끈다.
        그래서 3 을 그것으로 «바꾸지» 않았다 — 이 시험이 그 결정을 고정한다.
        """
        step3 = next(o for label, _, o in A.CHECKS if label.startswith("3)"))
        self.assertNotIn("--all-roots", step3,
                         "3단계가 --all-roots 로 바뀌면 「경고가 늘었나」를 통째로 잃는다")


if __name__ == "__main__":
    unittest.main()
