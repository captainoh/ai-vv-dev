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


class SeedTruthful(unittest.TestCase):
    """seed 가 심은 README 와 대기열이 거짓을 말하지 않는다 (`Q-254` · 2026-09-14).

    🔴 판정선은 «경고 0» 이 아니라 «거짓 0» 이다 — 읽는 사람을 속이는 것만 잰다.
    - README 「제외」 행이 *«도구형이라 MRS 제외»* 를 유형과 무관하게 심었다 —
      제품형에서는 `검사 D34`, module형에서는 검사도 안 우는 거짓이었다.
    - 대기열 첫 칸을 `Q-1` 로만 써서 판독기가 «살아 있는 번호» 로 못 읽었다(`검사 D6`).
      규격은 `[Q-n]<!--t번호-->` 다(체계 §4.13.1).
    """

    _seed = SeedOutput._seed
    setUp = SeedOutput.setUp
    tearDown = SeedOutput.tearDown

    @staticmethod
    def _exclusion(root: Path):
        for line in (root / "documents" / "README.md").read_text(encoding="utf-8").splitlines():
            if line.startswith("| **제외** |"):
                return line
        return None

    @staticmethod
    def _queue_rows(root: Path) -> list:
        text = (root / "documents" / "Project_Task.md").read_text(encoding="utf-8")
        return [l for l in text.splitlines() if "를 채운다**" in l]

    def test_제품형은_제외_행이_없다(self):
        root = self._seed("product")
        self.assertIsNone(self._exclusion(root))
        self.assertNotIn("D34", [f.code for f in C.run(root, "documents")])

    def test_module형은_범위상이다(self):
        root = self._seed("module")
        row = self._exclusion(root)
        self.assertIsNotNone(row)
        self.assertIn("범위상", row)
        self.assertNotIn("도구형", row)
        # 🔴 module형은 `SDD/` 폴더를 둔다 — 「제외」가 그 폴더를 가리키면 거짓이다
        self.assertNotIn("D34", [f.code for f in C.run(root, "documents")])

    def test_도구형은_정의상이다(self):
        row = self._exclusion(self._seed("tool"))
        self.assertIsNotNone(row)
        self.assertIn("정의상", row)
        self.assertIn("도구형", row)

    def test_대기열_첫_칸이_닻을_갖는다(self):
        rows = self._queue_rows(self._seed("product"))
        self.assertEqual(len(rows), 4)
        for r in rows:
            cell = r.split("|")[1].strip()
            head, sep, tail = cell.partition("]<!--t")
            self.assertTrue(sep, r)
            self.assertTrue(head.startswith("[Q-") and head[3:].isdigit(), r)
            self.assertTrue(tail.endswith("-->") and tail[:-3].isdigit() and len(tail[:-3]) >= 12, r)

    def test_D6_가_대기열을_살아_있는_번호로_읽는다(self):
        for kind in ("tool", "product"):
            root = self._seed(kind, name=f"repo_{kind}")
            self.assertNotIn("D6", [f.code for f in C.run(root, "documents")], kind)

    def test_다시_심어도_대기열이_늘지_않는다(self):
        root = self._seed("tool")
        before = len(self._queue_rows(root))
        self._seed("tool")
        self.assertEqual(len(self._queue_rows(root)), before)

    def test_대기열_닻이_파일_닻과_겹치지_않는다(self):
        import subprocess
        root = self._seed("product")
        here = Path(__file__).resolve().parent.parent / "scripts" / "gen_tags.py"
        subprocess.run([sys.executable, str(here), "--root", str(root), "--plant-anchors"],
                       capture_output=True, text=True, encoding="utf-8", check=False)
        nums = []
        for f in (root / "documents").rglob("*.md"):
            text = f.read_text(encoding="utf-8")
            for line in text.splitlines():
                if line.startswith("tag: t") and line[6:].strip().isdigit():
                    nums.append(line[6:].strip())
            for piece in text.split("<!--t")[1:]:
                digits = piece.split("-->")[0]
                if digits.isdigit():
                    nums.append(digits)
        self.assertTrue(nums)
        self.assertEqual(len(nums), len(set(nums)), "닻 번호가 겹친다")


class SeedContract(unittest.TestCase):
    """seed 가 규칙 파일 «빈 껍데기» 를 심는다 (`Q-250` · `SDD` §3.10).

    🔴 설계는 심는다고 적었는데 도구가 안 심었다 — 그 차이를 정한 기록이 없었다.
       내용이 `rules: []` 로 정해져 있어 판단이 끼지 않으므로 도구가 한다.
    """

    _seed = SeedOutput._seed
    setUp = SeedOutput.setUp
    tearDown = SeedOutput.tearDown

    def test_도구형에_규칙_파일이_심긴다(self):
        root = self._seed("tool")
        got = (root / "documents" / "change_contract.yaml").read_bytes()
        self.assertEqual(got, S.CONTRACT_TEMPLATE.read_bytes())

    def test_있는_규칙_파일은_덮지_않는다(self):
        d = Path(self._td) / "demo_repo" / "documents"
        d.mkdir(parents=True)
        (d / "change_contract.yaml").write_bytes(b"version: 1" + bytes([10]) + b"rules: [mine]" + bytes([10]))
        root = self._seed("tool")
        self.assertIn(b"rules: [mine]", (root / "documents" / "change_contract.yaml").read_bytes())

    def test_D35_가_규칙_파일을_묻지_않는다(self):
        root = self._seed("tool")
        d35 = [f for f in C.run(root, "documents") if f.code == "D35"]
        self.assertNotIn("documents/change_contract.yaml", [f.path for f in d35])


class SeedAnchor(unittest.TestCase):
    """🔴 seed 가 본보기의 «예시 닻» 을 옮기지 않는가 (`Q-250` · 2026-09-14).

    `templates.md` 의 펜스는 `tag: t123456789012` 를 자리 표시로 갖는다. 그대로 옮기면
    심은 문서 전부가 **한 번호** 를 나눠 갖고, `--plant-anchors` 는 «이미 있다» 로 건너뛴다 —
    새 project 가 태어나자마자 닻이 겹친다(2026-09-14 실측: 도구형 문서 5개가 같은 번호).
    **번호의 닻은 seed 가 발급하지 않는다** — 그 일의 정본은 `gen_tags` 다.
    """

    TEMPLATE_TAG = "tag: t123456789012"

    # 심는 도구만 빌린다 — 상속하면 부모의 시험이 한 번 더 돈다
    _seed = SeedOutput._seed
    setUp = SeedOutput.setUp
    tearDown = SeedOutput.tearDown

    def _tags(self, root: Path) -> list[str]:
        out = []
        for f in sorted((root / "documents").rglob("*.md")):
            for line in f.read_text(encoding="utf-8").splitlines()[:12]:
                if line.startswith("tag: t"):
                    out.append(line)
        return out

    def test_도구형_예시_닻을_옮기지_않는다(self):
        self.assertNotIn(self.TEMPLATE_TAG, self._tags(self._seed("tool")))

    def test_제품형_예시_닻을_옮기지_않는다(self):
        self.assertNotIn(self.TEMPLATE_TAG, self._tags(self._seed("product")))

    def test_심기_뒤_닻이_겹치지_않는다(self):
        import subprocess
        root = self._seed("tool")
        here = Path(__file__).resolve().parent.parent / "scripts" / "gen_tags.py"
        subprocess.run([sys.executable, str(here), "--root", str(root), "--plant-anchors"],
                       capture_output=True, text=True, encoding="utf-8", check=False)
        tags = self._tags(root)
        self.assertTrue(tags, "심기 뒤에 파일 닻이 하나도 없다")
        self.assertEqual(len(tags), len(set(tags)), f"닻이 겹친다: {tags}")


if __name__ == "__main__":
    unittest.main()
