# -*- coding: utf-8 -*-
"""폭 검사(`W6`)는 «읽는 화면에 보이는 글자» 만 센다 (Q-266 · 2026-09-16).

🔴 종전에는 **링크 주소**를 함께 셌다. 그래서 화면에서는 멀쩡한 표가 «폭 초과» 로 걸렸고,
   뜻이 드러나는 파일 이름을 요구하는 규칙과 **반대 방향으로** 밀었다 — 이름을 잘 지을수록 걸린다.
   `W8` 의 `item_length()` 는 이미 링크를 표시 텍스트로 바꿔 센다. 같은 규칙을 `W6` 이 안 쓰고 있었다.

🔴 «표시 글자» 는 남긴다 — 그것은 사람이 읽는다. 지우면 과소 계측이다.

🔴 분모와 분자를 «같은 집합» 으로 맞춘다 — 종전에는 분자가 빈 줄까지 포함한 live 였다.
"""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C


LONG_URL = "../../../documents/Implementation/rule_monitoring/doc_checker/feature_task/phase_59.md"


class VisibleWidthTests(unittest.TestCase):

    def test_링크_주소는_세지_않는다(self):
        line = f"| 짧은 칸 | [표시 글자]({LONG_URL}) |"
        self.assertGreater(C.display_width(line), C.TERM_WIDTH, "이 사례는 원문이 길어야 한다")
        self.assertLessEqual(C.visible_width(line), C.TERM_WIDTH)

    def test_표시_글자는_센다(self):
        """🔴 링크를 통째로 지우면 과소 계측이다 — 표시 글자는 사람이 읽는다."""
        shown = "가" * 60
        line = f"[{shown}](x.md)"
        self.assertGreater(C.visible_width(line), C.TERM_WIDTH)

    def test_숨은번호는_여전히_안_센다(self):
        line = "짧은 줄" + "<!--r123456789012-->" * 6
        self.assertLessEqual(C.visible_width(line), C.TERM_WIDTH)

    def test_링크가_없으면_그대로다(self):
        line = "글" * 60
        self.assertEqual(C.visible_width(line), C.display_width(line))


class OverflowRatioTests(unittest.TestCase):
    """분모·분자가 같은 집합인가 — 빈 줄이 비율을 낮추지 않는다."""

    def _doc(self, body: str) -> dict:
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            p = root / "x.md"
            p.write_text("---\ntype: reference\nupdated: 2026-09-16\nstatus: reviewed\n---\n\n" + body,
                         encoding="utf-8")
            return C.metrics_of(C.load(p, root))

    def test_빈_줄이_비율을_낮추지_않는다(self):
        """🔴 «비교» 로 잰다 — 절대값은 frontmatter 처리에 좌우되어 이 축을 흐린다."""
        long_line = "글" * 60
        tight = "\n".join([long_line] * 4) + "\n"        # 빈 줄 없음
        loose = "\n\n".join([long_line] * 4) + "\n"      # 사이사이 빈 줄
        self.assertAlmostEqual(self._doc(tight)["overflow_pct"],
                               self._doc(loose)["overflow_pct"], places=6,
                               msg="빈 줄을 넣었다고 폭 초과 비율이 달라졌다")


if __name__ == "__main__":
    unittest.main()
