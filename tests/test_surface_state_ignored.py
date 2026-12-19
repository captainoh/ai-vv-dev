# -*- coding: utf-8 -*-
"""표면 검토의 장치 설정을 git 에서 빼라고 시키는 문서는 상태 파일도 함께 뺀다 (2026-12-19 · Mac 회차 지적 F4).

상태 파일은 세션마다 바뀐다 — 무시 규칙에 없으면 새로 채택한 project 의 첫 턴부터 `git status` 가 더럽다.
"""

from __future__ import annotations

import re
import unittest

from helpers import REPO

import check_surface as S

ADD = re.compile(r"Add-Content[^\n`]*\.gitignore[^\n`]*-Value\s+([^\n`]+)")


def ignore_lines(text: str) -> str:
    """그 문서가 `.gitignore` 에 넣으라고 시키는 값들."""
    return "\n".join(ADD.findall(text))


class SurfaceStateIsIgnored(unittest.TestCase):

    def documents(self):
        for base in ("skills", "documents/Guide"):
            for f in sorted((REPO / base).rglob("*.md")):
                values = ignore_lines(f.read_text(encoding="utf-8"))
                if S.CONFIG in values:
                    yield f.relative_to(REPO).as_posix(), values

    def test_setting_and_state_are_ignored_together(self):
        for rel, values in self.documents():
            with self.subTest(rel):
                self.assertIn(S.STATE, values)

    def test_the_places_are_found(self):
        """찾는 식이 헛돌면 위 시험이 빈 채로 통과한다 — 아는 두 자리가 잡히는지 잰다."""
        found = [rel for rel, _ in self.documents()]
        self.assertIn("skills/doc-seed/SKILL.md", found)
        self.assertIn("documents/Guide/adopt_in_new_workspace.md", found)


if __name__ == "__main__":
    unittest.main()
