# -*- coding: utf-8 -*-
"""경고 기준선은 저장소 «상태» 를 계산하지 않는다 (`DD-RM-56` · 2026-09-17).

🔴 `검사 D46`(규격버전이 밀렸다)은 값이 0 아니면 1 인 **상태**다 —
   이행 중에는 켜져 있어야 정상이고 마치면 꺼져야 정상이라 「늘었나」를 물을 자리가 없다.

🔴 그런데 이행 절차가 시키는 것이 `--update-baseline` 이다. 그 절차를 밟는 때가
   곧 `D46` 이 1 인 때라, 그 1 이 기준선에 굳고 **이행을 마친 뒤의 다음 밀림이
   「늘었다」로 안 잡힌다.** [SR-99]<!--r716963547236--> 의 알림이 스스로 죽는다.

🔴 2026-09-14 에 손으로 걷은 커밋이 있고(`triangle_game` `3b0917b7`),
   2026-09-17 에 문서 루트 **넷 모두**에서 다시 재현됐다. 사람이 매번 걷는 것이 문제다.

🔴 «다른 코드는 그대로 계산한다» 를 대조군으로 둔다 — 과잉 제외를 막는다.
"""
from __future__ import annotations

import contextlib
import io
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from helpers import TempRepo

import check_docs as C


class StateCodeBaselineTests(unittest.TestCase):

    def f(self, code: str, n: int = 1) -> list:
        return [C.Finding(code, "documents/x.md", i + 1, "m") for i in range(n)]

    def delta(self, root, findings) -> int:
        with contextlib.redirect_stdout(io.StringIO()):
            return C.report_delta(root, "documents", findings)

    def write(self, root, findings, stamp="2026-09-17") -> None:
        with contextlib.redirect_stdout(io.StringIO()):
            C.write_baseline(root, "documents", findings, stamp)

    # ── 계산하지 않는다 ────────────────────────────────────────────────
    def test_상태_코드는_세지_않는다(self):
        counts = C.count_warnings(self.f("D46", 1) + self.f("W9", 2))
        self.assertEqual(counts, {"W9": 2})

    def test_기준선_파일에_적히지_않는다(self):
        with TempRepo() as r:
            self.write(r.root, self.f("D46", 1) + self.f("W9", 2))
            self.assertEqual(C.load_baseline(r.root, "documents"), {"W9": 2})

    # ── 이미 박힌 값을 무시한다 ──────────────────────────────────────────
    def test_옛_기준선에_남은_값을_무시한다(self):
        """🔴 읽는 자리에서도 걸러야 «줄었다» 노이즈가 안 남는다."""
        import json
        with TempRepo() as r:
            p = C.baseline_path(r.root, "documents")
            p.write_text(json.dumps({"counts": {"D46": 1, "W9": 2}}), encoding="utf-8")
            self.assertEqual(C.load_baseline(r.root, "documents"), {"W9": 2})

    # ── 이것이 이번 결함이다 ────────────────────────────────────────────
    def test_밀림은_기준선을_통해_exit_1_이_되지_않는다(self):
        """🔴 [SR-99]<!--r716963547236--> 는 «알리기만 한다» — 그 저장소를 그 자리에서 세우지 않는다.

        종전에는 기준선에 `D46` 이 «없는» 저장소에서만 0 → 1 이 「늘었다」가 되어
        그 알림이 사실상 오류로 올라갔다.
        """
        with TempRepo() as r:
            self.write(r.root, self.f("W9", 2))                          # 최신일 때 굳혔다
            self.assertEqual(self.delta(r.root, self.f("D46", 1) + self.f("W9", 2)), 0)

    def test_기준선을_언제_굳혔든_판정이_같다(self):
        """🔴 이것이 이번 결함이다 — 같은 상태의 두 저장소가 «다르게» 판정됐다.

        이행 «중» 에 굳힌 저장소는 조용하고, 최신일 때 굳힌 저장소는 exit 1 이었다.
        2026-09-17 실측에서 `md_to_video`(안 박힘)와 `triangle_game`(박힘)이 그렇게 갈렸다.
        """
        with TempRepo() as a, TempRepo() as b:
            self.write(a.root, self.f("D46", 1) + self.f("W9", 2))       # 이행 중에 굳혔다
            self.write(b.root, self.f("W9", 2))                          # 최신일 때 굳혔다
            drift = self.f("D46", 1) + self.f("W9", 2)
            self.assertEqual(self.delta(a.root, drift), self.delta(b.root, drift))

    # ── 대조군 ────────────────────────────────────────────────────────
    def test_다른_코드는_그대로_잡는다(self):
        with TempRepo() as r:
            self.write(r.root, self.f("D46", 1) + self.f("W9", 2))
            self.assertEqual(self.delta(r.root, self.f("W9", 3)), 1)


if __name__ == "__main__":
    unittest.main()
