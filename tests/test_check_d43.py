# -*- coding: utf-8 -*-
"""D43 소스 머리말이 «죽은 문서» 를 가리킨다 (`SR-96` · `SDD` §14.4).

🔴 이 시험이 지키는 것 다섯.

  발화      — 슬롯이 없는 문서를 가리키면 짚는가.
  기준 셋   — 루트 · `documents/` · 저장소명 접두를 «다» 받는가.
              하나만 재면 나머지가 «죽었다» 로 잘못 뜬다.
  플레이스홀더 — `<이름>/` 꼴은 판정할 수 없다. 물면 안 된다.
  슬롯 밖   — 본문이 «이야기하는» 경로는 세지 않는다. 세면 전수 훑기가 된다.

🔴 넷째·다섯째가 이 검사의 값을 정한다 — 2026-09-07 실측에서 전수 훑기는
   오탐 15 · 진탐 2 였고 슬롯 훑기는 진탐 3 · **오탐 0** 이었다(`SR-98`).
"""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

import helpers  # noqa: F401 — `scripts/` 를 sys.path 에 넣는다

import check_docs as C


class HeadSlots(unittest.TestCase):

    def _repo(self, tmp: str, body: str, *live: str) -> Path:
        r = Path(tmp)
        (r / "scripts").mkdir()
        (r / "documents").mkdir()
        for rel in live:
            f = r / rel
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text("", encoding="utf-8")
        (r / "scripts/tool.py").write_text(body, encoding="utf-8")
        return r

    def _msgs(self, r: Path) -> list[str]:
        return [f.message for f in C.check_head_slots(r)]

    def test_reports_a_dead_target(self):
        with tempfile.TemporaryDirectory() as tmp:
            r = self._repo(tmp, "# 설계: documents/SDD/gone.md\n")
            self.assertEqual(len(self._msgs(r)), 1)

    def test_accepts_a_repo_root_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            r = self._repo(tmp, "# 규칙: documents/SDD/live.md\n", "documents/SDD/live.md")
            self.assertEqual(self._msgs(r), [])

    def test_accepts_a_path_without_the_documents_prefix(self):
        """머리말은 `SDD/x.md` 처럼 적기도 한다 — 그것도 실물이다."""
        with tempfile.TemporaryDirectory() as tmp:
            r = self._repo(tmp, "# 설계: SDD/live.md §7\n", "documents/SDD/live.md")
            self.assertEqual(self._msgs(r), [])

    def test_accepts_a_repo_name_prefix(self):
        """`ai_agent_skills/documents/…` 꼴 — 저장소 밖에서 인용한 표기다."""
        with tempfile.TemporaryDirectory() as tmp:
            r = self._repo(tmp, "# 절차: ai_agent_skills/documents/Guide/live.md\n",
                           "documents/Guide/live.md")
            self.assertEqual(self._msgs(r), [])

    def test_does_not_bite_a_placeholder(self):
        """🔴 `<이름>/` 은 어느 저장소인지 모른다 — 판정할 수 없으면 침묵한다."""
        with tempfile.TemporaryDirectory() as tmp:
            r = self._repo(tmp, "# 엔진: <ai_agent_skills>/scripts/gone.py\n")
            self.assertEqual(self._msgs(r), [])

    def test_does_not_bite_outside_a_slot(self):
        """🔴 본문이 «이야기하는» 경로는 세지 않는다 — 세면 전수 훑기가 된다."""
        with tempfile.TemporaryDirectory() as tmp:
            r = self._repo(tmp, "# 종전에는 documents/SDD/gone.md 였다\n")
            self.assertEqual(self._msgs(r), [])

    def test_silent_on_another_axis(self):
        """축마다 재면 같은 지적이 세 번 뜬다."""
        with tempfile.TemporaryDirectory() as tmp:
            r = self._repo(tmp, "# 설계: documents/SDD/gone.md\n")
            self.assertEqual(C.check_head_slots(r, docs="skills"), [])


if __name__ == "__main__":
    unittest.main()
