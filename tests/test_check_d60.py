# -*- coding: utf-8 -*-
"""`검사 D60` — 살아 있는 문서가 박제 지도의 절을 닻으로 가리킨다 ([DD-RM-66] · [DD-RM-67] · SR-190 · SR-191).

씨앗은 설계 `SDD_RM §24.5` 의 목록 그대로다 — 우는 씨앗 · 안 우는 씨앗 · 과도기 씨앗.
🔴 거름마다 씨앗 하나 — 거름을 끈 뮤테이션(`tests/mutate.py`)이 그 씨앗에서 울어야 한다.
"""
from __future__ import annotations

import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import check_docs as C  # noqa: E402

MAP_SEC = "111111111111"      # 지도 본문 절 닻
INDEX_SEC = "222222222222"    # 색인(README) 안의 닻 — 과녁이 아니다
OTHER_SEC = "333333333333"    # 지도 밖 문서의 닻 — 과녁이 아니다
TWIN = "444444444444"         # 형제 둘에 같은 번호 — 과녁에서 뺀다
FILE_TAG = "555555555555"     # 지도의 파일 닻(frontmatter) — 지도 전체다

SDD_DONE = "| 항목 | 내용 |\n|---|---|\n| **서술 지도** | [지도](../Analysis/code_map/) |\n"
SDD_NONE = "| 항목 | 내용 |\n|---|---|\n| **서술 지도** | 없다 |\n"
SDD_PRE = "| 항목 | 내용 |\n|---|---|\n| **상위** | 없다 |\n"


def _w(p: Path, text: str) -> Path:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(text.encode("utf-8"))
    return p


def _doc(typ: str, body: str, status: str = "draft", head: str = "") -> str:
    fm = f"---\ntype: {typ}\nupdated: 2026-11-08\nstatus: {status}\n---\n\n# 제목\n\n"
    return fm + (head + "\n" if head else "") + body + "\n"


def _ref(num: str) -> str:
    return f"[지도 절]<!--r{num}-->"


class _Base(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp())
        self.root = self.tmp / "repo"
        d = self.root / "documents"
        _w(d / "Analysis/code_map/030_x/flow_2026-11-01.md",
           f"---\ntype: analysis\nupdated: 2026-11-01\nstatus: reviewed\ntag: t{FILE_TAG}\n---\n\n"
           f"# 흐름 — 코드 읽기 지도 (2026-11-01 스냅샷)\n\n## 동작 [지도절]<!--t{MAP_SEC}-->\n\n본문\n")
        _w(d / "Analysis/code_map/README.md",
           f"---\ntype: code_map_index\nupdated: 2026-11-01\nstatus: reviewed\n---\n\n# 색인\n\n## 표 [색인절]<!--t{INDEX_SEC}-->\n")
        _w(d / "SDD/090_SDD_Z.md", _doc("sdd", f"## 규범 [보통절]<!--t{OTHER_SEC}-->\n", head=SDD_DONE))
        C.set_run_roots([self.root])
        C._round_done.cache_clear()

    def tearDown(self) -> None:
        C.set_run_roots([])
        C._round_done.cache_clear()
        shutil.rmtree(self.tmp, ignore_errors=True)

    def hits(self, rel: str, docs: str = "documents", root: Path | None = None) -> list:
        root = root or self.root
        targets = C._code_map_targets(str(root.resolve()))
        doc = C.load(root / rel, root)
        return [f for f in C.check_map_section_refs(doc, root, docs, targets) if f.code == "D60"]


class TestTargets(_Base):
    """과녁 — 지도 본문 닻만 · 색인 · 지도 밖 · 파일 닻은 빼다."""

    def test_only_map_body_anchors(self):
        t = C._code_map_targets(str(self.root.resolve()))
        self.assertIn(MAP_SEC, t)
        self.assertNotIn(INDEX_SEC, t, "색인의 닻을 과녁으로 삼았다")
        self.assertNotIn(OTHER_SEC, t, "지도 밖 문서의 닻을 과녁으로 삼았다")
        self.assertNotIn(FILE_TAG, t, "파일 닻은 지도 전체다")


class TestWarns(_Base):
    """우는 씨앗 — 설계 본문 · 진행 중 계획서 · skill 본문 · 코드 주석."""

    def test_design_body(self):
        _w(self.root / "documents/SDD/010_SDD_A.md", _doc("sdd", f"본문 {_ref(MAP_SEC)}\n", head=SDD_DONE))
        got = self.hits("documents/SDD/010_SDD_A.md")
        self.assertEqual(len(got), 1)
        self.assertIn("code_map/030_x/flow_2026-11-01.md", got[0].message)

    def test_open_plan(self):
        _w(self.root / "documents/Works/x/work_plan.md", _doc("work_plan", f"계획 {_ref(MAP_SEC)}\n"))
        self.assertEqual(len(self.hits("documents/Works/x/work_plan.md")), 1)

    def test_skill_body(self):
        _w(self.root / "skills/doc-x/SKILL.md",
           f"---\nname: doc-x\ndescription: x\n---\n\n# doc-x\n\n절차 {_ref(MAP_SEC)}\n")
        self.assertEqual(len(self.hits("skills/doc-x/SKILL.md", docs="skills")), 1,
                         "type 이 없는 skill 본문을 «갱신» 으로 읽지 않았다")

    def test_code_comment(self):
        _w(self.root / "scripts/x.py", f"# 설계: {_ref(MAP_SEC)}\nX = 1\n")
        targets = C._code_map_targets(str(self.root.resolve()))
        got = C.check_map_section_refs_src(self.root, "documents", targets)
        self.assertEqual([(f.path, f.line) for f in got], [("scripts/x.py", 1)])

    def test_code_comment_only_once(self):
        _w(self.root / "scripts/x.py", f"# {_ref(MAP_SEC)}\n")
        targets = C._code_map_targets(str(self.root.resolve()))
        self.assertEqual(C.check_map_section_refs_src(self.root, "skills", targets), [],
                         "소스는 문서 축에서 한 번만 돈다")


class TestQuiet(_Base):
    """안 우는 씨앗 — 글 · 변경이력 · 박제 · 누적 · 다른 지도 · 지도 전체 · 펜스."""

    def test_text_name_only(self):
        _w(self.root / "documents/SDD/010_SDD_A.md", _doc("sdd", "본문 `[지도절]` 를 본다\n", head=SDD_DONE))
        self.assertEqual(self.hits("documents/SDD/010_SDD_A.md"), [])

    def test_changelog_section(self):
        _w(self.root / "documents/SDD/010_SDD_A.md",
           _doc("sdd", f"본문\n\n## 변경이력\n\n- **2026-11-08** — {_ref(MAP_SEC)} 로 옮겼다\n", head=SDD_DONE))
        self.assertEqual(self.hits("documents/SDD/010_SDD_A.md"), [])

    def test_frozen_doc(self):
        _w(self.root / "documents/Analysis/note.md", _doc("analysis", f"그때 {_ref(MAP_SEC)}\n", status="reviewed"))
        self.assertEqual(self.hits("documents/Analysis/note.md"), [])

    def test_closed_plan(self):
        _w(self.root / "documents/Works/x/work_plan.md", _doc("work_plan", f"계획 {_ref(MAP_SEC)}\n", status="closed"))
        self.assertEqual(self.hits("documents/Works/x/work_plan.md"), [])

    def test_append_doc(self):
        _w(self.root / "documents/Works/x/work_task.md", _doc("work_task", f"진척 {_ref(MAP_SEC)}\n"))
        self.assertEqual(self.hits("documents/Works/x/work_task.md"), [])

    def test_other_map(self):
        _w(self.root / "documents/Analysis/code_map/040_y/flow_2026-11-02.md",
           _doc("analysis", f"앞 지도 {_ref(MAP_SEC)}\n", status="reviewed"))
        self.assertEqual(self.hits("documents/Analysis/code_map/040_y/flow_2026-11-02.md"), [])

    def test_whole_map_file(self):
        _w(self.root / "documents/SDD/010_SDD_A.md", _doc("sdd", f"지도 {_ref(FILE_TAG)}\n", head=SDD_DONE))
        self.assertEqual(self.hits("documents/SDD/010_SDD_A.md"), [])

    def test_fenced_example(self):
        _w(self.root / "documents/SDD/010_SDD_A.md",
           _doc("sdd", f"```text\n{_ref(MAP_SEC)}\n```\n", head=SDD_DONE))
        self.assertEqual(self.hits("documents/SDD/010_SDD_A.md"), [])


class TestRound(_Base):
    """과도기 씨앗 — 바퀴 전 설계는 거른다 · «없다» 행 · 폴더 설계의 조각."""

    def test_pre_round_design_is_quiet(self):
        _w(self.root / "documents/SDD/010_SDD_A.md", _doc("sdd", f"본문 {_ref(MAP_SEC)}\n", head=SDD_PRE))
        self.assertEqual(self.hits("documents/SDD/010_SDD_A.md"), [])

    def test_none_row_counts_as_done(self):
        _w(self.root / "documents/SDD/010_SDD_A.md", _doc("sdd", f"본문 {_ref(MAP_SEC)}\n", head=SDD_NONE))
        self.assertEqual(len(self.hits("documents/SDD/010_SDD_A.md")), 1)

    def test_status_is_not_the_marker(self):
        _w(self.root / "documents/SDD/010_SDD_A.md",
           _doc("sdd", f"본문 {_ref(MAP_SEC)}\n", status="reviewed", head=SDD_PRE))
        self.assertEqual(self.hits("documents/SDD/010_SDD_A.md"), [], "`reviewed` 를 바퀴를 마친 것으로 읽었다")

    def test_fragment_reads_entry(self):
        _w(self.root / "documents/SDD/020_SDD_B.md", _doc("sdd", "진입\n", head=SDD_DONE))
        _w(self.root / "documents/SDD/020_SDD_B/010_part.md", _doc("sdd", f"조각 {_ref(MAP_SEC)}\n"))
        self.assertEqual(len(self.hits("documents/SDD/020_SDD_B/010_part.md")), 1,
                         "조각이 진입 파일의 «서술 지도» 행을 안 읽었다")

    def test_fragment_of_pre_round_entry(self):
        _w(self.root / "documents/SDD/020_SDD_B.md", _doc("sdd", "진입\n", head=SDD_PRE))
        _w(self.root / "documents/SDD/020_SDD_B/010_part.md", _doc("sdd", f"조각 {_ref(MAP_SEC)}\n", head=SDD_DONE))
        self.assertEqual(self.hits("documents/SDD/020_SDD_B/010_part.md"), [])

    def test_exception_is_for_designs_only(self):
        _w(self.root / "documents/Works/x/work_plan.md", _doc("work_plan", f"계획 {_ref(MAP_SEC)}\n", head=SDD_PRE))
        self.assertEqual(len(self.hits("documents/Works/x/work_plan.md")), 1)


class TestSiblingRoots(unittest.TestCase):
    """형제 루트 — 형제 설계의 가리킴은 운다 · 같은 번호가 둘이면 뺀다 · 단독이면 형제가 없다."""

    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp())
        self.top = self.tmp / "top"
        self.sub = self.top / "backend"
        _w(self.top / "documents/Analysis/code_map/030_x/flow_2026-11-01.md",
           f"---\ntype: analysis\nupdated: 2026-11-01\nstatus: reviewed\n---\n\n# 지도\n\n"
           f"## 동작 [지도절]<!--t{MAP_SEC}-->\n\n## 둘 [쌍]<!--t{TWIN}-->\n")
        _w(self.sub / "documents/SDD/020_SDD_srv.md",
           _doc("sdd", f"서버 {_ref(MAP_SEC)} · {_ref(TWIN)}\n", head=SDD_DONE))
        # 🔴 같은 번호의 둘째 주인도 «지도» 다 — 어느 쪽을 골라도 과녁이 되므로 «고르면» 시험이 운다
        _w(self.sub / "documents/Analysis/code_map/020_srv/flow_2026-11-02.md",
           f"---\ntype: analysis\nupdated: 2026-11-02\nstatus: reviewed\n---\n\n# 지도\n\n## 같은 번호 [쌍]<!--t{TWIN}-->\n")
        C._round_done.cache_clear()

    def tearDown(self) -> None:
        C.set_run_roots([])
        C._round_done.cache_clear()
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _hits(self) -> list:
        targets = C._code_map_targets(str(self.sub.resolve()))
        doc = C.load(self.sub / "documents/SDD/020_SDD_srv.md", self.sub)
        return C.check_map_section_refs(doc, self.sub, "documents", targets)

    def test_sibling_design_warns(self):
        C.set_run_roots([self.top, self.sub])
        got = self._hits()
        self.assertEqual(len(got), 1, "형제 루트 지도 닻을 못 보았거나 같은 번호 둘을 과녁에 넣었다")
        self.assertIn("top/documents/Analysis/code_map", got[0].message.replace("../", "top/"))

    def test_module_alone_has_no_siblings(self):
        """단독이면 형제가 없다 — 위 루트 지도는 안 보이고, 자기 지도의 번호는 주인이 하나라 과녁이다."""
        C.set_run_roots([self.sub])
        got = self._hits()
        self.assertEqual(len(got), 1)
        self.assertIn("020_srv", got[0].message)


class TestEditionTable(unittest.TestCase):
    """판 거름 — `D60` 은 코드 표에 판을 갖는다([DD-RM-65] · [DD-RM-66] 24.4)."""

    def test_code_since(self):
        self.assertEqual(C.CODE_SINCE.get("D60"), "v8.287")


if __name__ == "__main__":
    unittest.main()
