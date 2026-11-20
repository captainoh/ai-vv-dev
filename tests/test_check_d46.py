# -*- coding: utf-8 -*-
"""D46 규격버전이 «밀렸나» (`SR-99` · `SDD` §5.8 · `DD-RM-31`).

🔴 이 시험이 지키는 것 넷 — `SR-99` 의 검증 칸을 그대로 옮긴 것이다.

  발화   — 밀린 저장소에서 알리는가. **남은 판 수**가 함께 나오는가.
  침묵   — 최신인 저장소에서 조용한가.
  겹침   — 열쇠가 «없는» 저장소에서 조용한가. 그 자리는 `D35` 가 이미 짚는다.
  모름   — 규격의 판을 못 읽으면 «조용히 통과시키지» 않는가.

🔴 셋째가 가장 잘 깨진다 — 열쇠가 없으면 「밀렸다」로 보이기 쉬운데,
   그렇게 만들면 `D35` 와 **두 번** 울어 신호가 갉힌다.
🔴 규격의 판 목록을 «박아» 시험한다 — 실물을 쓰면 변경로그가 늘 때마다 낡는다
   (작업 원칙 `WP-21`).
"""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import helpers  # noqa: F401 — `scripts/` 를 sys.path 에 넣는다

import check_docs as C
import message_assert as MA  # 지적은 «이름» 으로 단언한다 (DD-RM-90)

VERSIONS = [(8, 188), (8, 189), (8, 190)]


class TestEditionDrift(unittest.TestCase):

    def _root(self, value: object = "__none__") -> Path:
        d = Path(self.tmp.name)
        if value != "__none__":
            body = json.dumps({C.EDITION_KEY: value}, ensure_ascii=False)
            (d / C.CONFIG_NAME).write_bytes((body + "\n").encode("utf-8"))
        return d

    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.patch = mock.patch.object(C, "spec_versions", lambda: list(VERSIONS))
        self.patch.start()
        self.addCleanup(self.patch.stop)

    # ── 발화 ────────────────────────────────────────────────────
    def test_밀리면_알린다(self) -> None:
        out = C.check_edition_drift(self._root("v8.188"))
        self.assertEqual([f.code for f in out], ["D46"])

    def test_남은_판_수를_함께_낸다(self) -> None:
        out = C.check_edition_drift(self._root("v8.188"))
        self.assertEqual(out[0].name, "D46.behind")
        self.assertEqual(out[0].message,
                         MA.rendered("D46.behind", cur="v8.188", v1=8, v2=190, n_rest=2))

    def test_규격_최신_판을_함께_낸다(self) -> None:
        out = C.check_edition_drift(self._root("v8.188"))
        self.assertIn("v8.190", out[0].message)

    # ── 침묵 ────────────────────────────────────────────────────
    def test_최신이면_조용하다(self) -> None:
        self.assertEqual(C.check_edition_drift(self._root("v8.190")), [])

    def test_규격보다_높아도_조용하다(self) -> None:
        """앞서 있는 것은 밀린 것이 아니다 — 규격이 아직 안 올라온 상태다."""
        self.assertEqual(C.check_edition_drift(self._root("v9.0")), [])

    # ── 겹침 — 🔴 `D35` 와 두 번 울지 않는다 ────────────────────
    def test_열쇠가_없으면_조용하다(self) -> None:
        self.assertEqual(C.check_edition_drift(self._root()), [])

    def test_열쇠가_비어_있어도_조용하다(self) -> None:
        self.assertEqual(C.check_edition_drift(self._root("  ")), [])

    def test_D35_는_그_자리를_짚는다(self) -> None:
        """겹치지 «않는다» 는 것이 「아무도 안 짚는다」가 아님을 못박는다."""
        codes = [f.code for f in C.check_config_presence(self._root())]
        self.assertIn("D35", codes)

    # ── 모름 ────────────────────────────────────────────────────
    def test_규격의_판을_못_읽으면_알린다(self) -> None:
        with mock.patch.object(C, "spec_versions", list):
            out = C.check_edition_drift(self._root("v8.190"))
        self.assertEqual([f.code for f in out], ["D46"])
        self.assertEqual(out[0].name, "D46.spec_unreadable")

    def test_표기가_규격_밖이면_알린다(self) -> None:
        out = C.check_edition_drift(self._root("8.190"))
        self.assertEqual([f.code for f in out], ["D46"])

    # ── 축 ──────────────────────────────────────────────────────
    def test_다른_축에서는_조용하다(self) -> None:
        """축마다 재면 같은 지적이 세 번 뜬다 — `D35` 와 같은 규율이다."""
        self.assertEqual(C.check_edition_drift(self._root("v8.188"), "skills"), [])


if __name__ == "__main__":
    unittest.main()
