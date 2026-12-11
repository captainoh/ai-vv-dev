# -*- coding: utf-8 -*-
"""«미정» 목록 — 표지만 센다 · 오래된 것부터 · 한 파일 한 작성자 · 루트마다 제 목록 · 기준일.

설계: `SDD_DS` §3.31 (`DD-DS-34`) · 요구: `SR-186`
  documents/SDD/040_SDD_documentation_system/036_code_map_undecided.md

🔴 «지어낸 표본» 으로 잰다 — 이 저장소의 설계 문서에는 아직 «미정» 표지가 없다(2026-11-04).
   요구 `SR-186` 의 검증 문장을 그대로 시험으로 옮겼다.
"""

from __future__ import annotations

import contextlib
import io
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import helpers  # noqa: F401 — scripts/ 를 sys.path 에 넣는다
import gen_common as C
import gen_undecided as G
import message_assert as MA  # noqa: E402

SDD_A = """---
type: sdd
updated: 2026-11-01
status: draft
tag: t111111111111
---

# 설계 A

## 3.1 무엇 (DD-AA-01) [DD-AA-01]<!--t222222222222-->

**미정**(2026-10-01) — 지금 동작: 이렇다.
갈림: 의도라면 규범, 아니면 결함.

여기의 «미정» 낱말은 표지가 아니다 · 인라인 `**미정**(2026-01-01)` 도 아니다.

```markdown
**미정**(2026-02-02) — 예시는 세지 않는다
```

## 3.2 다른 절

**미정**(2026-10-20) — 지금 동작: 저렇다.

## 변경이력

- **2026-11-01** — **미정**(2026-03-03) 을 적었다 — 이력은 세지 않는다.
"""

SDD_B = """---
type: sdd
updated: 2026-11-01
status: draft
---

# 설계 B

**미정**(2026-10-10) — 지금 동작: 그렇다.
"""

NOT_SDD = """---
type: analysis
updated: 2026-11-01
status: draft
---

# 분석

**미정**(2026-01-05) — 분석 문서의 표지는 세지 않는다.
"""


@contextlib.contextmanager
def tree(files: dict[str, str]):
    with TemporaryDirectory() as td:
        root = Path(td)
        for rel, body in files.items():
            p = root / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(body.encode("utf-8"))
        yield root


def run_gen(root: Path, *extra: str) -> tuple[int, str]:
    argv = ["gen_undecided.py", "--root", str(root), *extra]
    buf = io.StringIO()
    old, sys.argv = sys.argv, argv
    try:
        with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
            rc = G.main()
    finally:
        sys.argv = old
    return rc, buf.getvalue()


class Collect(unittest.TestCase):

    def files(self):
        return {"documents/SDD/a.md": SDD_A, "documents/SDD/sub/b.md": SDD_B,
                "documents/Analysis/x.md": NOT_SDD}

    def test_counts_marks_only_oldest_first(self):
        """SR-186 검증 — 표지 셋을 두면 셋이고 오래된 것부터 선다 · 낱말 · 코드 · 이력 · 다른 type 은 세지 않는다."""
        with tree(self.files()) as root:
            got = C.collect_undecided(root)
            self.assertEqual([u.date for u in got], ["2026-10-01", "2026-10-10", "2026-10-20"])
            self.assertEqual(got[0].where, "DD-AA-01")
            self.assertEqual(got[0].key, "111111111111")
            self.assertEqual(got[2].where, "3.2 다른 절")

    def test_section_head_and_rows(self):
        with tree(self.files()) as root:
            sec = C.undecided_section(root, "2026-11-04")
            self.assertIn("**미정 3건 · 가장 오래된 것 34일** (기준일 2026-11-04)", sec)
            self.assertIn("| [a.md](SDD/a.md)<!--r111111111111--> · DD-AA-01 | 2026-10-01 | 34 |", sec)
            self.assertIn("| [b.md](SDD/sub/b.md) · 설계 B | 2026-10-10 | 25 |", sec)

    def test_removing_a_mark_drops_count(self):
        files = self.files()
        files["documents/SDD/sub/b.md"] = SDD_B.replace("**미정**(2026-10-10)", "정했다")
        with tree(files) as root:
            self.assertIn("**미정 2건", C.undecided_section(root, "2026-11-04"))

    def test_zero(self):
        with tree({"documents/SDD/a.md": SDD_B.replace("**미정**(2026-10-10)", "x")}) as root:
            self.assertIn("**미정 0건** (기준일 2026-11-04)", C.undecided_section(root, "2026-11-04"))

    def test_module_root_is_its_own_list(self):
        """루트마다 제 목록 — 품은 저장소는 흡수한 module 루트의 표지를 세지 않는다(2026-11-04 사람이 정함)."""
        files = {"documents/SDD/a.md": SDD_B, "backend/documents/SDD/m.md": SDD_A}
        with tree(files) as root:
            self.assertEqual(len(C.collect_undecided(root)), 1)
            self.assertEqual(len(C.collect_undecided(root / "backend")), 2)

    def test_secret_folder_is_not_counted(self):
        with tree({"documents/secret/a/s.md": SDD_B}) as root:
            self.assertEqual(C.collect_undecided(root), [])

    def test_basis_date_roundtrip(self):
        with tree({"documents/SDD/a.md": SDD_B}) as root:
            sec = C.undecided_section(root, "2026-11-04")
            self.assertEqual(C.undecided_basis_date("머리\n\n" + sec), "2026-11-04")
            self.assertIsNone(C.undecided_basis_date("목록 없음"))


class Writer(unittest.TestCase):

    def test_creates_metrics_when_absent_and_sdd_exists(self):
        with tree({"documents/SDD/a.md": SDD_B}) as root:
            rc, _ = run_gen(root, "--today", "2026-11-04")
            self.assertEqual(rc, 0)
            text = (root / "documents/metrics.md").read_text(encoding="utf-8")
            self.assertIn("generated_by: scripts/gen_undecided.py", text)
            self.assertIn("type: metrics", text)
            self.assertIn("**미정 1건 · 가장 오래된 것 25일** (기준일 2026-11-04)", text)

    def test_en_root_writes_head_labels_in_english(self):
        """머리글 열쇠 «다루는 것 · 다루지 않는 것» 도 문서 언어로(DD-RM-91 «쓰기만 하는 낱말» · Q-590)."""
        files = {"documents/SDD/a.md": SDD_B, ".doccheck.json": '{"doc_language": "en"}'}
        try:
            with tree(files) as root:
                self.assertEqual(run_gen(root, "--today", "2026-11-04")[0], 0)
                text = (root / "documents/metrics.md").read_text(encoding="utf-8")
                for word in ("| **Covers** |", "| **Does not cover** |", "| Item | Content |"):
                    self.assertIn(word, text)
                for word in ("다루는 것", "다루지 않는 것", "| 항목 | 내용 |"):
                    self.assertNotIn(word, text)
        finally:
            G.SW.bind(G.SW.BASE_LANGUAGE)

    def test_no_sdd_no_file(self):
        with tree({"documents/Analysis/x.md": NOT_SDD}) as root:
            run_gen(root)
            self.assertFalse((root / "documents/metrics.md").exists())

    def test_leaves_other_generators_file_alone(self):
        """한 파일 한 작성자 — 다른 생성기가 쓰는 `metrics.md` 는 건드리지 않는다."""
        other = "---\ntype: metrics\nupdated: 2026-11-01\nstatus: reviewed\ngenerated_by: tools/update_metrics.py\n---\n\n# x\n"
        with tree({"documents/SDD/a.md": SDD_B, "documents/metrics.md": other}) as root:
            rc, out = run_gen(root)
            self.assertEqual(rc, 0)
            self.assertEqual((root / "documents/metrics.md").read_text(encoding="utf-8"), other)
            self.assertIn("tools/update_metrics.py", out)

    def test_check_uses_recorded_basis_date(self):
        """견주기는 적힌 기준일로 다시 짓는다 — 날이 바뀌어도 표지가 같으면 «이미 최신»."""
        with tree({"documents/SDD/a.md": SDD_B}) as root:
            run_gen(root, "--today", "2026-11-04")
            rc, out = run_gen(root, "--check", "--today", "2026-12-25")
            self.assertEqual(rc, 0, out)
            (root / "documents/SDD/a.md").write_bytes(SDD_B.replace("**미정**(2026-10-10)", "x").encode("utf-8"))
            rc, out = run_gen(root, "--check")
            self.assertEqual(rc, 1)

    def test_keeps_tag_on_regeneration(self):
        with tree({"documents/SDD/a.md": SDD_B}) as root:
            run_gen(root, "--today", "2026-11-04")
            p = root / "documents/metrics.md"
            p.write_bytes(p.read_bytes().replace(b"status: reviewed\n", b"status: reviewed\ntag: t333333333333\n"))
            run_gen(root, "--today", "2026-11-05")
            self.assertIn("tag: t333333333333", p.read_text(encoding="utf-8"))


class HostRun(unittest.TestCase):
    """품은 저장소에서 `--root .` 로 돌 때 — 표지가 그대로인 module 은 안 고친다(`Q-372`)."""

    FILES = {"documents/SDD/a.md": SDD_B, "backend/documents/SDD/m.md": SDD_A}
    DAY1, DAY2 = "2026-11-04", "2026-11-08"

    def test_leaves_unchanged_module_alone(self):
        with tree(self.FILES) as root:
            run_gen(root, "--today", self.DAY1)
            host, module = root / "documents/metrics.md", root / "backend/documents/metrics.md"
            before = module.read_bytes()
            rc, out = run_gen(root, "--today", self.DAY2)
            self.assertEqual(rc, 0, out)
            self.assertEqual(module.read_bytes(), before)
            self.assertIn(MA.rendered("gen_undecided.up_to_date", path="backend/documents/metrics.md"), out)
            self.assertIn(f"(기준일 {self.DAY2})", host.read_text(encoding="utf-8"))

    def test_writes_module_when_marks_changed(self):
        """표지가 바뀌면 쓴다 — `--check` 가 잡는 것도 그대로다."""
        with tree(self.FILES) as root:
            run_gen(root, "--today", self.DAY1)
            sdd, module = root / "backend/documents/SDD/m.md", root / "backend/documents/metrics.md"
            before = module.read_text(encoding="utf-8")
            sdd.write_bytes(SDD_A.replace("**미정**(2026-10-01)", "정했다", 1).encode("utf-8"))
            rc, out = run_gen(root, "--check", "--today", self.DAY2)
            self.assertEqual(rc, 1, out)
            self.assertIn("backend/documents/metrics.md", out)
            self.assertEqual(module.read_text(encoding="utf-8"), before)
            rc, out = run_gen(root, "--today", self.DAY2)
            self.assertEqual(rc, 0, out)
            self.assertIn(f"(기준일 {self.DAY2})", module.read_text(encoding="utf-8"))
            rc, out = run_gen(root, "--check", "--today", self.DAY2)
            self.assertEqual(rc, 0, out)

    def test_called_root_writes_today(self):
        """그 루트를 직접 부르면 오늘로 쓴다 — module 의 원 저장소가 그렇게 돈다."""
        with tree(self.FILES) as root:
            run_gen(root, "--today", self.DAY1)
            module = root / "backend/documents/metrics.md"
            rc, out = run_gen(root / "backend", "--today", self.DAY2)
            self.assertEqual(rc, 0, out)
            self.assertIn(f"(기준일 {self.DAY2})", module.read_text(encoding="utf-8"))

    def test_creates_missing_module_file(self):
        with tree(self.FILES) as root:
            run_gen(root, "--today", self.DAY2)
            self.assertTrue((root / "backend/documents/metrics.md").is_file())

    def test_leaves_module_that_differs_only_in_blank_lines(self):
        """`--check` 가 «맞다» 로 보는 옛 틀도 품은 저장소에서는 안 고친다."""
        with tree(self.FILES) as root:
            run_gen(root, "--today", self.DAY1)
            module = root / "backend/documents/metrics.md"
            old = module.read_text(encoding="utf-8").replace("\n\n## 용어 요약표", "\n## 용어 요약표")
            module.write_bytes(old.encode("utf-8"))
            rc, out = run_gen(root, "--today", self.DAY2)
            self.assertEqual(rc, 0, out)
            self.assertEqual(module.read_text(encoding="utf-8"), old)


class Layout(unittest.TestCase):
    """2026-11-04 시범 되먹임 — 두 제목 앞 빈 줄 · 옛 꼴을 울리지 않는 대조(`DD-DS-34`)."""

    def test_headings_have_blank_line_before(self):
        with tree({"documents/SDD/a.md": SDD_B}) as root:
            run_gen(root, "--today", "2026-11-04")
            text = (root / "documents/metrics.md").read_text(encoding="utf-8")
            self.assertIn("---\n\n## «미정» 목록\n", text)
            self.assertIn("| 25 |\n\n## 용어 요약표\n", text)

    def test_check_accepts_file_that_differs_only_in_blank_lines(self):
        """판을 따라가기 전의 저장소 — 옛 틀로 지은 파일에 대조가 울지 않는다 · 쓰기는 바로잡는다."""
        with tree({"documents/SDD/a.md": SDD_B}) as root:
            run_gen(root, "--today", "2026-11-04")
            p = root / "documents/metrics.md"
            good = p.read_bytes()
            old = good.replace(b"\n\n## ", b"\n## ")   # v8.279 의 틀 — 두 제목 앞에 빈 줄이 없다
            self.assertNotEqual(old, good, "옛 꼴을 만들지 못했다")
            p.write_bytes(old)
            rc, out = run_gen(root, "--check")
            self.assertEqual(rc, 0, out)
            self.assertTrue(MA.has_parts(out, "gen_undecided.up_to_date_blank"), out)
            self.assertEqual(p.read_bytes(), old, "견주기는 쓰지 않는다")
            run_gen(root, "--today", "2026-11-04")
            self.assertEqual(p.read_bytes(), good, "다시 돌리면 빈 줄이 맞춰진다")

    def test_check_still_fails_when_more_than_blank_lines_differ(self):
        with tree({"documents/SDD/a.md": SDD_B}) as root:
            run_gen(root, "--today", "2026-11-04")
            p = root / "documents/metrics.md"
            p.write_bytes(p.read_bytes().replace(b"\n\n## ", b"\n## ").replace("미정 1건".encode(), "미정 2건".encode()))
            rc, _ = run_gen(root, "--check")
            self.assertEqual(rc, 1)


class PathLoader(unittest.TestCase):
    """따르는 저장소의 «경로 로더» — `sys.modules` 에 올리지 않아도 공용 파일이 선다(`DD-DS-29`)."""

    def test_loads_without_sys_modules_registration(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("_spec_gen_common_unregistered",
                                                      Path(C.__file__))
        mod = importlib.util.module_from_spec(spec)
        self.assertNotIn("_spec_gen_common_unregistered", sys.modules)
        spec.loader.exec_module(mod)   # 2026-11-04 판 v8.279 에서는 여기서 멈췄다(dataclass)
        with tree({"documents/SDD/a.md": SDD_B}) as root:
            items = mod.collect_undecided(root)
            self.assertEqual([(u.rel, u.date) for u in items], [("SDD/a.md", "2026-10-10")])
            self.assertTrue(mod.undecided_section(root, "2026-11-04").startswith(mod.UNDECIDED_HEAD))


class Registry(unittest.TestCase):

    def test_checker_knows_new_fields_and_type(self):
        import check_docs as D
        import gen_tags as T
        self.assertIn("basis_commit", D.VALID_FIELDS)
        self.assertIn("covers", D.VALID_FIELDS)
        self.assertIn("code_map_index", D.VALID_TYPE)
        self.assertIn("code_map_index", D.FOLDER_TYPES["Analysis"])
        self.assertIn("code_map_index", D.GENERATED_INDEX_TYPES)
        self.assertIn("code_map_index", T.GENERATED)


if __name__ == "__main__":
    unittest.main()
