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

import datetime
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import unittest.mock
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

    def test_골격_배너는_검사를_울리지_않는다(self):
        """🔴 배너가 심은 `Project_Task.md` 의 절을 번호로 가리키면 그 절에 닻이 없어 골격마다 D22 가 울었다
        (2026-11-30 · 공개본 Claude Code 회차 지적 12). 배너 줄에서는 어떤 지적도 나지 않아야 한다."""
        for kind in ("tool", "product"):
            root = self._seed(kind, f"banner_{kind}")
            banner_lines = {}
            for p in (root / "documents").rglob("*.md"):
                for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
                    if "골격이다 — 아직 내용이 없다" in line:
                        banner_lines[(p.relative_to(root / "documents").as_posix(), i)] = line
            self.assertTrue(banner_lines, f"{kind}: 배너를 단 골격이 없다")
            hit = [(f.code, f.path, f.line) for f in C.run(root, "documents")
                   if any(f.path.endswith(rel) and f.line == ln for rel, ln in banner_lines)]
            self.assertEqual(hit, [], f"{kind}: 배너 줄에서 지적이 났다")

    # ── 사슬 골격 본문 예시의 자리표 — 설계 DD-DS-13 «뽑아 심을 때 걷는 것» (2026-11-30 · Q-375 · Phase 17) ──
    SKELETON_DIRS = ("MRS", "OCD", "SyRS", "SDD")

    def _skeleton_text(self, root: Path) -> dict[str, str]:
        out = {}
        for d in self.SKELETON_DIRS:
            for p in (root / "documents" / d).glob("*.md"):
                out[p.relative_to(root / "documents").as_posix()] = p.read_text(encoding="utf-8")
        return out

    def test_골격에_자리표가_남지_않는다(self):
        for kind in ("tool", "product"):
            texts = self._skeleton_text(self._seed(kind, f"ph_{kind}"))
            self.assertTrue(texts, kind)
            for rel, t in texts.items():
                self.assertNotIn("<!--t번호-->", t, f"{kind} {rel}: 예시 제목의 닻 자리표가 남았다")
                self.assertNotIn("<!--r번호-->", t, f"{kind} {rel}: 예시 참조의 자리표가 남았다")
                self.assertNotRegex(t, r"이 문서 §\d+(?!\]<!--r)", f"{kind} {rel}: 열쇠 없는 자기 절 참조가 남았다")

    def test_골격_자리표가_검사를_울리지_않는다(self):
        for kind in ("tool", "product"):
            root = self._seed(kind, f"pc_{kind}")
            hit = [(f.code, f.path, f.line) for f in C.run(root, "documents")
                   if f.code in ("D11", "D22", "D53") and any(f"/{d}/" in f"/{f.path}" for d in self.SKELETON_DIRS)]
            self.assertEqual(hit, [], f"{kind}: 골격에서 자리표 경고가 났다")

    def test_예시는_남고_참조는_정의를_가리킨다(self):
        texts = self._skeleton_text(self._seed("product", "pe_product"))
        ocd = next(t for r, t in texts.items() if r.startswith("OCD/"))
        mrs = next(t for r, t in texts.items() if r.startswith("MRS/"))
        self.assertIn("지하철에서 작성", ocd, "예시 본문이 걷혔다")
        num = re.search(r"\[MRS-003\]<!--t(\d{12})-->", mrs)
        self.assertTrue(num, "MRS 골격의 예시 ID 에 닻이 심기지 않았다")
        self.assertIn(f"[MRS-003]<!--r{num.group(1)}-->", ocd, "OCD 의 예시 참조가 MRS 의 정의로 잇지 않았다")
        tool_ocd = next(t for r, t in self._skeleton_text(self._seed("tool", "pe_tool")).items() if r.startswith("OCD/"))
        self.assertNotIn("MRS-003", tool_ocd, "도구형에는 MRS 가 없다 — 참조를 걷어야 한다")
        self.assertIn("지하철에서 작성", tool_ocd)

    def test_밑줄_없는_골격_이름에도_죽지_않는다(self):
        """자기 절 닻의 이름은 파일 이름의 종류 조각에서 온다 — 조각이 없으면 이름 그대로 쓴다(seed 가 죽지 않는다)."""
        p = Path(self._td) / "OCD.md"
        p.write_bytes("## 1. 역할\n\n| 남이 한다 | 이 문서 §1 |\n".encode("utf-8"))
        with unittest.mock.patch.object(S, "mint", return_value=["t900000000301"]):
            n = S.fix_placeholders(Path(self._td), [p])
        t = p.read_text(encoding="utf-8")
        self.assertEqual(n, 1)
        self.assertIn("## 1. 역할 [OCD §1]<!--t900000000301-->", t)
        self.assertIn("이 문서 [§1]<!--r900000000301-->", t)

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


class SeedQueueNumbering(unittest.TestCase):
    """🔴 유형을 바꿔 다시 심어도 예정 번호가 겹치지 않는가 (`Q-309` · 2026-10-21).

    골격마다 예정 줄을 넣을 때 번호를 «이번에 넣는 줄» 로만 세어 늘 1 부터 매겼다.
    도구형으로 심은 저장소에 제품형을 다시 심자 `Q-1` 이 둘이 됐고, 새 줄은 표 머리 아래에 끼어 번호가 거꾸로 섰다.
    번호의 정본은 `gen_tags.py --next-queue`(발급 최대)다 — [SR-125]<!--r749227337056-->.
    **판정선은 «거짓 0» 이다** — 한 번호가 두 항목을 가리키지 않는다.
    """

    _seed = SeedOutput._seed
    _queue_rows = staticmethod(SeedTruthful._queue_rows)
    setUp = SeedOutput.setUp
    tearDown = SeedOutput.tearDown

    @staticmethod
    def _numbers(rows: list) -> list[int]:
        return [int(re.match(r"^\|\s*\[?Q-(\d+)", r).group(1)) for r in rows]

    def _dry_run(self, root: Path, kind: str) -> list[int]:
        argv = sys.argv
        sys.argv = ["seed_docs", "--root", str(root), "--type", kind, "--dry-run"]
        buf = StringIO()
        try:
            with redirect_stdout(buf):
                S.main()
        finally:
            sys.argv = argv
        return self._numbers([l for l in buf.getvalue().splitlines() if "를 채운다**" in l])

    def test_빈_저장소는_Q1_부터다(self):
        self.assertEqual(self._numbers(self._queue_rows(self._seed("product"))), [1, 2, 3, 4])

    def test_유형을_바꿔_심어도_번호가_겹치지_않는다(self):
        self._seed("tool")
        nums = self._numbers(self._queue_rows(self._seed("product")))
        self.assertEqual(len(nums), len(set(nums)), f"예정 번호가 겹친다: {nums}")

    def test_새_줄은_표_끝에_붙는다(self):
        self._seed("tool")
        root = self._seed("product")
        nums = self._numbers(self._queue_rows(root))
        self.assertEqual(nums, sorted(nums), f"예정 번호가 거꾸로 섰다: {nums}")
        self.assertNotIn("W8", [f.code for f in C.run(root, "documents")])

    def test_dry_run_이_붙일_번호를_보인다(self):
        root = self._seed("tool")
        before = set(self._numbers(self._queue_rows(root)))
        shown = self._dry_run(root, "product")
        after = self._numbers(self._queue_rows(self._seed("product")))
        self.assertEqual(shown, [n for n in after if n not in before], "dry-run 이 다른 번호를 보였다")

    def test_골격_트리거가_기본값으로_떨어지지_않는다(self):
        for r in self._queue_rows(self._seed("product")):
            self.assertNotIn(S.TRIGGER_FALLBACK, r, f"트리거 사전에 그 골격의 열쇠가 없다: {r[:60]}")


class SeedCompletedSection(unittest.TestCase):
    """🔴 갓 심은 `Project_Task.md` 의 «완료» 절이 첫 검사(16단계)를 통과하는가 (`Q-311` · 2026-10-21).

    `v8.246` 이 «완료» 절을 생성물로 바꿨는데 본보기 제목(`## 3. 완료 항목`)과 심기 절차가 따라오지 않아,
    새로 심은 project 의 첫 `check_all` 16단계가 «제목이 없다» 로 실패했다.
    🔴 제목 정규식을 베끼지 않는다 — 생성기의 것(`DONE_HEAD`)을 그대로 쓴다.
    """

    _seed = SeedOutput._seed
    setUp = SeedOutput.setUp
    tearDown = SeedOutput.tearDown

    GEN = Path(__file__).resolve().parent.parent / "scripts" / "gen_completed_index.py"

    @staticmethod
    def _headings(root: Path) -> list[str]:
        text = (root / "documents" / "Project_Task.md").read_text(encoding="utf-8")
        return [l for l in text.splitlines() if l.startswith("## ")]

    def _generator(self, root: Path, *extra: str) -> int:
        return subprocess.run([sys.executable, str(self.GEN), "--root", str(root), *extra],
                              capture_output=True, text=True, encoding="utf-8").returncode

    def test_심은_Project_Task_에_완료_씨앗이_있다(self):
        import gen_completed_index as GC
        for kind in ("tool", "product"):
            heads = self._headings(self._seed(kind, name=f"repo_{kind}"))
            self.assertTrue(any(GC.DONE_HEAD.match(h) for h in heads),
                            f"{kind}: 생성기가 읽는 «완료» 제목이 없다 — {heads}")

    def test_생성기를_돌리면_완료_색인_대조가_통과한다(self):
        root = self._seed("tool")
        self.assertEqual(self._generator(root), 0, "생성기가 «완료» 절을 쓰지 못했다")
        self.assertEqual(self._generator(root, "--check"), 0, "16단계 대조가 어긋난다")

    def test_1_2절_제목이_규격_표기다(self):
        heads = self._headings(self._seed("tool"))
        self.assertIn("## 1. 진행 중", heads)
        self.assertIn("## 2. 예정", heads)


class SeedFlatFeature(unittest.TestCase):
    """🔴 `--add-feature` 가 한 단 자리(`Implementation/<Feature>/`)를 여는가 (`Q-312` · 2026-10-21).

    규격은 한 단을 기본으로, Unit 한 단을 선택으로 둔다(체계 §2.1). 도구는 두 조각과
    «이미 있는 Unit» 만 받아 도구형이나 Unit 이 아직 없는 첫 기능을 못 열었다.
    """

    _seed = SeedOutput._seed
    setUp = SeedOutput.setUp
    tearDown = SeedOutput.tearDown

    FEATURE = "sample_feature"

    def _add(self, root: Path, spec: str) -> tuple[int, str]:
        argv = sys.argv
        sys.argv = ["seed_docs", "--root", str(root), "--add-feature", spec]
        buf = StringIO()
        try:
            with redirect_stdout(buf):
                rc = S.main()
        finally:
            sys.argv = argv
        return rc, buf.getvalue()

    def _dir(self, root: Path) -> Path:
        return root / "documents" / "Implementation" / self.FEATURE

    def test_한_조각이면_한_단에_연다(self):
        root = self._seed("tool")
        rc, out = self._add(root, self.FEATURE)
        self.assertEqual(rc, 0, out)
        for rel in ("feature_plan.md", "feature_task.md", "feature_task/phase_01_skeleton.md"):
            self.assertTrue((self._dir(root) / rel).is_file(), rel)

    def test_한_단에도_예시_걷기가_든다(self):
        root = self._seed("tool")
        self._add(root, self.FEATURE)
        text = (self._dir(root) / "feature_plan.md").read_text(encoding="utf-8")
        head = text.split("\n---", 1)[0]
        self.assertNotIn("source:", head)
        self.assertIn("status: draft", head)
        self.assertIn(self.FEATURE, next(l for l in text.splitlines() if l.startswith("# ")))

    def test_한_단을_다시_열면_멱등이다(self):
        root = self._seed("tool")
        self._add(root, self.FEATURE)
        rc, out = self._add(root, self.FEATURE)
        self.assertEqual(rc, 0)
        self.assertIn("심을 것이 없다", out)

    def test_Unit_이름을_한_조각으로_주면_멈춘다(self):
        root = self._seed("tool")
        feat = root / "documents" / "Implementation" / "demo" / "other"
        feat.mkdir(parents=True)
        (feat / "feature_plan.md").write_bytes(b"---\ntype: feature_plan\n---\n")
        rc, out = self._add(root, "demo")
        self.assertEqual(rc, 2)
        self.assertIn("demo/", out)

    def test_Unit_이_없으면_한_조각_꼴을_알린다(self):
        rc, out = self._add(self._seed("tool"), "nounit/feat")
        self.assertEqual(rc, 2)
        self.assertIn("한 조각", out)

    def test_한_단_Feature_가_Phase_색인에_실린다(self):
        root = self._seed("tool")
        self._add(root, self.FEATURE)
        gen = Path(__file__).resolve().parent.parent / "scripts" / "gen_work_task_index.py"
        r = subprocess.run([sys.executable, str(gen), "--root", str(root)],
                           capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        index = (self._dir(root) / "feature_task.md").read_text(encoding="utf-8")
        self.assertIn("phase_01_skeleton.md", index)


class SeedChangelogDate(unittest.TestCase):
    """🔴 심은 문서의 변경이력 첫 항목이 «심은 날» 과 «심은 명령» 을 말하는가 (`Q-313` · 2026-10-21).

    `dated()` 가 머리의 `updated:` 만 오늘로 바꿔, 새 문서가 본보기 날짜의 «최초 작성» 이라는
    거짓 이력을 갖고 태어났다. 날짜 꼴은 맞아 검사가 못 잡는다.
    규칙의 정본은 설계 [DD-DS-13]<!--r612952399365--> 의 «머리 값 밖» 표다.
    """

    FEATURE = "sample_feature"
    ENTRY = re.compile(r"^- \*\*(\d{4}-\d{2}-\d{2})\*\* — (.*)$", re.M)

    _seed = SeedOutput._seed
    _add = SeedFlatFeature._add
    setUp = SeedOutput.setUp
    tearDown = SeedOutput.tearDown

    @staticmethod
    def _section(text: str) -> str | None:
        """변경이력 구역 — 그 제목 뒤 · 다음 제목 앞."""
        parts = re.split(r"^#{2,4} 변경이력\s*$", text, maxsplit=1, flags=re.M)
        return re.split(r"^#", parts[1], maxsplit=1, flags=re.M)[0] if len(parts) == 2 else None

    def _first(self, text: str) -> tuple[str, str] | None:
        section = self._section(text)
        m = self.ENTRY.search(section) if section is not None else None
        return (m.group(1), m.group(2)) if m else None

    def _assert_seeded(self, files: list[Path], command: str) -> None:
        today = datetime.date.today().isoformat()
        seen = 0
        for f in files:
            entry = self._first(f.read_text(encoding="utf-8"))
            if entry is None:
                continue
            seen += 1
            self.assertEqual(entry[0], today, f"{f.name} 의 첫 항목이 심은 날이 아니다: {entry}")
            self.assertIn(command, entry[1], f"{f.name} 의 첫 항목이 심은 명령을 안 밝힌다: {entry}")
        self.assertGreater(seen, 0, "변경이력이 있는 문서가 하나도 안 심겼다")

    def test_도구형_심은_문서가_심은_날을_말한다(self):
        root = self._seed("tool")
        self._assert_seeded(sorted((root / "documents").rglob("*.md")), "`seed_docs.py --type tool`")

    def test_제품형_심은_문서가_심은_날을_말한다(self):
        root = self._seed("product")
        self._assert_seeded(sorted((root / "documents").rglob("*.md")), "`seed_docs.py --type product`")

    def test_한_단_기능_열기가_심은_날을_말한다(self):
        root = self._seed("tool")
        self._add(root, self.FEATURE)
        d = root / "documents" / "Implementation" / self.FEATURE
        self._assert_seeded([d / "feature_plan.md", d / "feature_task.md"],
                            f"`seed_docs.py --add-feature {self.FEATURE}`")

    def test_두_단_기능_열기가_심은_날을_말한다(self):
        root = self._seed("tool")
        (root / "documents" / "Implementation" / "demo").mkdir(parents=True)
        rc, out = self._add(root, f"demo/{self.FEATURE}")
        self.assertEqual(rc, 0, out)
        d = root / "documents" / "Implementation" / "demo" / self.FEATURE
        self._assert_seeded([d / "feature_plan.md", d / "feature_task.md"],
                            f"`seed_docs.py --add-feature demo/{self.FEATURE}`")

    def test_변경이력_구역_밖과_둘째_항목은_그대로다(self):
        block = ("---\nupdated: 2000-01-01\n---\n\n- **2000-01-02** — 본문 목록이다.\n\n"
                 "## 변경이력\n\n- **2000-01-03** — 최초 작성.\n\n- **2000-01-04** — 둘째.\n\n## 용어 요약표\n")
        out = S.dated(block, "심은 명령.")
        today = datetime.date.today().isoformat()
        self.assertIn(f"- **{today}** — 심은 명령.", out)
        self.assertIn("- **2000-01-02** — 본문 목록이다.", out)
        self.assertIn("- **2000-01-04** — 둘째.", out)
        self.assertNotIn("2000-01-03", out)

    def test_명령을_안_주면_문구를_둔다(self):
        out = S.dated("## 변경이력\n\n- **2000-01-03** — 최초 작성.\n")
        self.assertIn(f"- **{datetime.date.today().isoformat()}** — 최초 작성.", out)

    def test_변경이력이_없으면_머리만_바꾼다(self):
        block = "---\nupdated: 2000-01-01\n---\n\n- **2000-01-02** — 본문 목록이다.\n"
        out = S.dated(block)
        self.assertIn(f"updated: {datetime.date.today().isoformat()}", out)
        self.assertIn("- **2000-01-02** — 본문 목록이다.", out)

    def test_본보기의_변경이력_항목은_한_줄이다(self):
        """첫 항목만 바꾸므로 둘째 항목이 생기면 그것은 거짓 이력으로 심긴다 — 그 가정을 지킨다."""
        for t, block in S.templates_by_type().items():
            section = self._section(block)
            if section is None:
                continue
            with self.subTest(type=t):
                self.assertLessEqual(len(self.ENTRY.findall(section)), 1,
                                     f"본보기 «{t}» 의 변경이력에 항목이 둘 이상이다")


class SeedProjectTaskChangelog(unittest.TestCase):
    """🔴 심은 `Project_Task` 의 변경이력 구역은 «안내 문장 하나» 다 — 날짜 항목을 심지 않는다 (`Q-319` · 2026-10-23).

    종전 작성예시는 그 구역에 항목 한 줄을 두었고, seed 가 그 줄을 «심었다» 로 바꿔 심었다.
    그 한 줄이 «여기 쌓아라» 는 본보기가 되어 따르는 저장소에 8건이 쌓였다.
    문장은 seed 가 쥐고(설계 [DD-DS-13]<!--r612952399365-->), 작성예시의 같은 줄은 여기서 맞댄다.
    """

    _seed = SeedOutput._seed
    setUp = SeedOutput.setUp
    tearDown = SeedOutput.tearDown
    _section = staticmethod(SeedChangelogDate._section)

    def test_심은_Project_Task_의_변경이력은_안내_문장이다(self):
        root = self._seed("tool")
        text = (root / "documents" / "Project_Task.md").read_text(encoding="utf-8")
        section = self._section(text)
        self.assertIsNotNone(section, "변경이력 구역이 없다 — `검사 W14` 가 구역을 요구한다")
        self.assertEqual(section.strip(), S.PROJECT_TASK_CHANGELOG_NOTE)
        self.assertIsNone(SeedChangelogDate.ENTRY.search(section), "날짜 항목이 심겼다")

    def test_심은_Project_Task_는_W14_에_조용하다(self):
        root = self._seed("tool")
        doc = C.load(root / "documents" / "Project_Task.md", root)
        self.assertEqual([f for f in C.check_zones(doc, root) if f.code == "W14"], [])

    def test_작성예시의_안내_문장이_seed_의_문장과_같다(self):
        """문장이 두 곳에 산다 — 사람이 작성예시를 보고 쓸 때도 쌓지 않게. 갈리면 여기서 운다."""
        section = self._section(S.templates_by_type()["project_task"])
        self.assertIsNotNone(section)
        self.assertEqual(section.strip(), S.PROJECT_TASK_CHANGELOG_NOTE)


class SeedKeyedLinks(unittest.TestCase):
    """🔴 깨질 링크에 숨은 열쇠가 붙었으면 «경로만» 걷는가 (`Q-314` · 2026-10-21).

    `demote_dead_links()` 가 열쇠를 안 보고 백틱으로 낮춰, 심은 README 의 규격 참조가
    «열쇠는 있는데 별명이 없는» 꼴이 됐다 — `검사 D15` 가 울고 참조 맞추기가 따라가지 않는다.
    규칙의 정본은 설계 [DD-DS-13]<!--r612952399365--> 의 «머리 값 밖» 표다.
    🔴 본보기 문자열을 베끼지 않는다 — 열쇠 붙은 링크는 `templates_by_type()` 에서 뽑는다.
    """

    KEYED_LINK = re.compile(r"\[([^\]\n]*)\]\([^)\s]+\)(<!--r\d{12}-->)")
    CODE_KEYED = re.compile(r"`[^`\n]+`<!--r\d{12}-->")

    _seed = SeedOutput._seed
    setUp = SeedOutput.setUp
    tearDown = SeedOutput.tearDown

    def _assert_bracketed(self, kind: str) -> None:
        root = self._seed(kind)
        readme = (root / "documents" / "README.md").read_text(encoding="utf-8")
        keyed = self.KEYED_LINK.findall(S.templates_by_type()["moc"])
        self.assertTrue(keyed, "본보기 README 에 열쇠 붙은 링크가 없다 — 이 시험이 잴 것이 없다")
        for label, key in keyed:
            self.assertIn(f"[{label}]{key}", readme, f"열쇠 붙은 참조가 대괄호 별명 꼴이 아니다: {label}")
        for f in sorted((root / "documents").rglob("*.md")):
            left = self.CODE_KEYED.findall(f.read_text(encoding="utf-8"))
            self.assertEqual(left, [], f"{f.name} 에 열쇠는 있는데 코드 꼴인 참조가 남았다")
        d15 = [x for x in C.run(root, "documents") if x.code == "D15"]
        self.assertEqual(d15, [], f"심은 문서에서 `검사 D15` 가 운다: {[x.message for x in d15]}")

    def test_도구형_열쇠_참조가_대괄호_꼴이다(self):
        self._assert_bracketed("tool")

    def test_제품형_열쇠_참조가_대괄호_꼴이다(self):
        self._assert_bracketed("product")

    def _demote(self, block: str, alive: set) -> str:
        return S.demote_dead_links(block, Path(self._td), alive)

    def test_열쇠_붙은_깨질_링크는_경로만_걷는다(self):
        out = self._demote("[별명](없는.md)<!--r123456789012--> 뒤", set())
        self.assertEqual(out, "[별명]<!--r123456789012--> 뒤")

    def test_열쇠_없는_깨질_링크는_백틱이다(self):
        self.assertEqual(self._demote("[별명](없는.md) 뒤", set()), "`별명` 뒤")

    def test_살아_있는_링크는_그대로다(self):
        alive = {(Path(self._td) / "있는.md").resolve()}
        for block in ("[별명](있는.md)<!--r123456789012-->", "[별명](있는.md)", "[별명](https://x.y/z)"):
            with self.subTest(block=block):
                self.assertEqual(self._demote(block, alive), block)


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


class SeedExampleWalk(unittest.TestCase):
    """🔴 심는 길 «둘» 이 본보기의 예시 값을 옮기지 않는가 (`Q-308` · 2026-10-21).

    걷기가 유형 심기에만 붙어 있어, 기능 열기(`--add-feature`)가 예시 닻 하나를 세 문서에
    나눠 심고 예시 `source:` · 예시 제목을 그대로 옮겼다. 골격은 없는 `MRS-` · 없는 근거를 가리켰다.
    규칙의 정본은 설계 [DD-DS-13]<!--r612952399365--> 의 «뽑아 심을 때 걷는 것» 이다.
    **판정선은 «거짓 0» 이다** — 경고 0 이 아니다.

    🔴 본보기 문자열을 베끼지 않는다 — 비교할 값은 `templates_by_type()` 에서 뽑는다.
    """

    FEATURE = "sample_feature"
    FOREIGN = {"tag", "implements", "source"}

    # 심는 도구만 빌린다 — 상속하면 부모의 시험이 한 번 더 돈다
    _seed = SeedOutput._seed
    _tags = SeedAnchor._tags
    setUp = SeedOutput.setUp
    tearDown = SeedOutput.tearDown

    def _open_feature(self) -> Path:
        root = self._seed("tool")
        (root / "documents" / "Implementation" / "demo").mkdir(parents=True, exist_ok=True)
        argv = sys.argv
        sys.argv = ["seed_docs", "--root", str(root), "--add-feature", f"demo/{self.FEATURE}"]
        try:
            with redirect_stdout(StringIO()):
                rc = S.main()
        finally:
            sys.argv = argv
        self.assertEqual(rc, 0, "기능 열기가 실패했다")
        return root

    def _feature_files(self, root: Path) -> dict[str, Path]:
        d = root / "documents" / "Implementation" / "demo" / self.FEATURE
        return {"feature_plan": d / "feature_plan.md", "feature_task": d / "feature_task.md",
                "phase": d / "feature_task" / "phase_01_skeleton.md"}

    @staticmethod
    def _head_keys(text: str) -> set[str]:
        """frontmatter 의 열쇠 — 첫 `---` 과 둘째 `---` 사이."""
        lines = text.splitlines()
        if not lines or lines[0] != "---":
            return set()
        head = lines[1:lines.index("---", 1)]
        return {m.group(1) for m in (re.match(r"^([a-z_]+):", l) for l in head) if m}

    @staticmethod
    def _title(text: str) -> str:
        return next((l for l in text.splitlines() if l.startswith("#")), "")

    @staticmethod
    def _quote_blocks(text: str) -> list[list[str]]:
        """이어진 `>` 줄의 묶음 — 인용 «블록» 하나가 한 덩어리다."""
        out, cur = [], []
        for line in text.splitlines():
            if line.lstrip().startswith(">"):
                cur.append(line)
            elif cur:
                out.append(cur)
                cur = []
        return out + ([cur] if cur else [])

    def test_기능_문서가_남을_가리키는_머리_값을_갖지_않는다(self):
        for t, f in self._feature_files(self._open_feature()).items():
            left = self._head_keys(f.read_text(encoding="utf-8")) & self.FOREIGN
            self.assertEqual(left, set(), f"{t} 에 본보기의 머리 값이 남았다: {sorted(left)}")

    def test_기능_계획서는_draft_로_심긴다(self):
        text = self._feature_files(self._open_feature())["feature_plan"].read_text(encoding="utf-8")
        self.assertIn("status: draft", text, "빈 계획서가 «검토됨» 이 아니어야 한다")

    def test_기능_문서_제목이_기능_이름을_갖는다(self):
        tpl = S.templates_by_type()
        files = self._feature_files(self._open_feature())
        for t in ("feature_plan", "feature_task"):
            title = self._title(files[t].read_text(encoding="utf-8"))
            self.assertIn(self.FEATURE, title, f"{t} 제목에 기능 이름이 없다: {title}")
            self.assertNotEqual(title, self._title(tpl[t]), f"{t} 가 본보기 제목을 그대로 갖는다")

    def test_Phase_골격에_체크된_항목이_없다(self):
        text = self._feature_files(self._open_feature())["phase"].read_text(encoding="utf-8")
        self.assertNotIn("[x]", text, "빈 Phase 가 «한 일» 을 갖는다")

    def test_Phase_골격이_배너를_갖는다(self):
        text = self._feature_files(self._open_feature())["phase"].read_text(encoding="utf-8")
        self.assertIn("status: skeleton", text)
        self.assertIn(S.BANNER.splitlines()[0], text, "골격인데 배너가 없다")

    def test_안내_인용이_반쪽으로_남지_않는다(self):
        tpl = S.templates_by_type()
        files = self._feature_files(self._open_feature())
        for t in ("feature_plan", "feature_task"):
            out = set(files[t].read_text(encoding="utf-8").splitlines())
            for block in self._quote_blocks(tpl[t]):
                kept = sum(line in out for line in block)
                self.assertIn(kept, (0, len(block)),
                              f"{t} 의 인용이 반쪽만 남았다({kept}/{len(block)}): {block[0][:40]}")

    def test_기능_열기_뒤_닻이_겹치지_않는다(self):
        root = self._open_feature()
        here = Path(__file__).resolve().parent.parent / "scripts" / "gen_tags.py"
        subprocess.run([sys.executable, str(here), "--root", str(root), "--plant-anchors"],
                       capture_output=True, text=True, encoding="utf-8", check=False)
        tags = self._tags(root)
        self.assertEqual(len(tags), len(set(tags)), f"닻이 겹친다: {tags}")

    def test_도구형_OCD_는_없는_MRS_를_가리키지_않는다(self):
        root = self._seed("tool")
        ocd = next((root / "documents" / "OCD").glob("*.md")).read_text(encoding="utf-8")
        self.assertNotIn("implements", self._head_keys(ocd))
        row = next(l for l in ocd.splitlines() if l.startswith("| **상위** |"))
        self.assertTrue(row.split("|")[2].strip().startswith("없다"),
                        f"도구형에는 `MRS` 가 없는데 상위로 가리킨다: {row}")

    def test_제품형_골격이_본보기_머리_값을_갖지_않는다(self):
        root = self._seed("product")
        for kind in ("MRS", "OCD", "SyRS", "SDD"):
            for f in (root / "documents" / kind).glob("*.md"):
                left = self._head_keys(f.read_text(encoding="utf-8")) & self.FOREIGN
                self.assertEqual(left, set(), f"{f.name} 에 본보기의 머리 값이 남았다: {sorted(left)}")

    def test_제품형_골격이_없는_상위_ID_를_가리키지_않는다(self):
        d27 = [f for f in C.run(self._seed("product"), "documents") if f.code == "D27"]
        self.assertEqual(d27, [], f"없는 상위 ID 를 가리킨다: {[f.message for f in d27]}")


if __name__ == "__main__":
    unittest.main()
