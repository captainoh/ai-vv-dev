# -*- coding: utf-8 -*-
"""§2 예정 표의 «번호 오름차순» (2026-08-25 · 체계 v8.131).

🔴 이 저장소 규칙 중 «전부 기계» 인 드문 자리다.
   대부분은 뜻을 읽어야 해 [SR-28] 이 기계 판정을 막는데 정렬은 그 경계 «안» 이다.
   그래서 검사까지 가는 비용이 거의 0 이고, 안 가면 오히려 설명이 필요하다.

왜 오름차순인가 — 번호는 늘 커지므로 «끝에 붙이는 것» 이 곧 번호순 유지다.
중간에 끼우면 정렬이 깨지고, 깨진 뒤에는 어디가 새것인지 모른다.

실측(2026-08-25): 42행 중 여러 곳이 어긋나 있었고 `39` 가 `110` 뒤에 있었다.
`예정 88` 이 2026-08-19 에 이미 잡아 두었으나 규칙이 없어 고칠 근거가 없었다.
"""

from __future__ import annotations

import unittest

from helpers import TempRepo

import check_docs as C


def codes(findings) -> set:
    return {f.code for f in findings}


HEAD = "## 2. 예정\n\n| 번호 | 항목 | 차단 요소 |\n|:---:|---|---|\n"


class TestQueueOrder(unittest.TestCase):
    def _run(self, body: str) -> set:
        with TempRepo() as r:
            r.doc("documents/Project_Task.md", HEAD + body)
            return codes(C.check_project_task(r.root, r.root / "documents", C.Thresholds()))

    def test_ascending_passes(self):
        self.assertNotIn("W8", self._run("| 1 | 가 | **차단 없음** |\n| 7 | 나 | **차단 없음** |\n| 91 | 다 | **차단 없음** |\n"))

    def test_out_of_order_is_reported(self):
        self.assertIn("W8", self._run("| 1 | 가 | **차단 없음** |\n| 91 | 나 | **차단 없음** |\n| 7 | 다 | **차단 없음** |\n"))

    def test_bold_number_still_counted(self):
        """실물은 굵게 쓴 번호가 섞여 있다 — 서식이 판정을 바꾸지 않는다."""
        self.assertIn("W8", self._run("| **91** | 가 | **차단 없음** |\n| 7 | 나 | **차단 없음** |\n"))

    def test_single_row_passes(self):
        self.assertNotIn("W8", self._run("| 5 | 가 | **차단 없음** |\n"))

    def test_other_sections_not_checked(self):
        """§1·§3 의 표는 이 규칙의 대상이 아니다 — 첫 칸이 번호가 아니다."""
        body = ("## 1. 진행 중\n\n| 작업 | 상태 | 링크 |\n|---|---|---|\n"
                "| 나중 | 진행 | [x](Works/x/work_task.md) |\n")
        with TempRepo() as r:
            r.doc("documents/Project_Task.md", body)
            self.assertNotIn("W8", codes(
                C.check_project_task(r.root, r.root / "documents", C.Thresholds())))


if __name__ == "__main__":
    unittest.main()
