# -*- coding: utf-8 -*-
"""seed 가 심은 산출물이 «지금 규격을» 따르는가 (예정 Q-216 · 2026-09-06).

🔴 **이 자리가 비어 있었다.** 기존 seed 시험 둘은 «seed 가 도나» 를 재고
   «심긴 것이 규격을 따르나» 는 아무도 안 쟀다. 그래서 결함 셋이 조용히 살았다 —
   회수된 `sdd_top`(v8.184) · 박힌 저장소 이름 · 회수된 `SDD/sub`(v8.187).
   경위: `Implementation/rule_monitoring/doc_checker/feature_task/phase_201.md`

🔴 **오류 «0» 이 판정선이다** — 세어서 기준선과 대조하지 않는다.
   오류에는 기준선이 없고, 허용하면 갓 심은 저장소가 «오류 상태» 로 태어난다.

🔴 **비용은 재 두었다** — seed + 검사 1회가 0.38초다(2026-09-06 실측).
   예정 항목이 «느리다» 로 막아 두었던 것은 추정이었다.
"""
from __future__ import annotations

import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402
import seed_docs as S  # noqa: E402


class SeedOutput(unittest.TestCase):
    """심은 저장소를 그대로 검사기에 넣는다 — 실물 경로다."""

    def _seed(self, kind: str, name: str = "demo_repo") -> Path:
        d = Path(self._td) / name
        d.mkdir(parents=True, exist_ok=True)
        argv = sys.argv
        sys.argv = ["seed_docs", "--root", str(d), "--type", kind]
        try:
            with redirect_stdout(StringIO()):
                rc = S.main()
        finally:
            sys.argv = argv
        self.assertEqual(rc, 0, f"seed 가 실패했다: {kind}")
        return d

    def setUp(self) -> None:
        self._td = tempfile.mkdtemp()

    def tearDown(self) -> None:
        shutil.rmtree(self._td, ignore_errors=True)

    def _errors(self, root: Path) -> list:
        return [f for f in C.run(root, "documents") if C.is_error_code(f.code)]

    def test_도구형_산출물에_오류가_없다(self):
        bad = self._errors(self._seed("tool"))
        self.assertEqual(bad, [], f"갓 심은 도구형에 오류 {len(bad)}건: "
                                  f"{[(f.code, f.message) for f in bad[:4]]}")

    def test_제품형_산출물에_오류가_없다(self):
        bad = self._errors(self._seed("product"))
        self.assertEqual(bad, [], f"갓 심은 제품형에 오류 {len(bad)}건: "
                                  f"{[(f.code, f.message) for f in bad[:4]]}")

    def test_저장소_이름이_산출물을_따라간다(self):
        """🔴 박힌 이름 사고의 짝 — 이름이 seed 대상에서 온다."""
        root = self._seed("tool", "other_name")
        got = sorted(p.name for p in (root / "documents" / "OCD").glob("*.md"))
        self.assertEqual(got, ["000_OCD_other_name.md"], got)

    def test_형식은_남는다(self):
        """🔴 짝 — 링크를 낮추다가 «본보기를 비워» 버리면 여기서 깨진다.

        골격은 형식을 배우는 자리다(2026-08-29 판단). 배너·머리글 표·예시가 살아야 한다.
        """
        root = self._seed("product")
        t = (root / "documents" / "SyRS" / "000_SyRS_demo_repo.md").read_text(encoding="utf-8")
        self.assertIn("status: skeleton", t)
        self.assertIn("| **상위** |", t, "머리글 표가 사라졌다")
        self.assertIn("SR-0001", t, "예시 텍스트가 사라졌다")

    def test_실재하는_링크는_남는다(self):
        """🔴 짝 — 전부 낮추면 이 시험이 깨진다. 심는 파일은 링크로 남아야 한다."""
        root = self._seed("product")
        t = (root / "documents" / "SyRS" / "000_SyRS_demo_repo.md").read_text(encoding="utf-8")
        self.assertIn("](../Traceability.md)", t)


if __name__ == "__main__":
    unittest.main()
