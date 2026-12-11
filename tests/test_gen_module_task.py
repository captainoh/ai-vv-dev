# -*- coding: utf-8 -*-
"""`gen_module_task.py` 회귀 시험 — 완료 항목을 module 로 옮긴다.

이 생성기는 **`검사 D7` 을 대체한다**. 그러므로 시험도 그 검사가 보던 것을
함께 본다 — 「빠뜨렸나」가 아니라 「옮겨 놓았나」.

🔴 **가장 위험한 것은 조용한 실패다** — 생성기가 아무것도 안 써도 exit 0 이면
   사람은 «옮겨졌다» 고 믿는다. 그래서 「안 쓴다」쪽 시험을 짝으로 둔다.
"""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

import helpers  # noqa: F401  — `scripts/` 를 sys.path 에 넣는다
import check_docs as C
import gen_module_task as G

ENTRY = """---
type: completed_entry
updated: 2026-08-16
status: reviewed
modules: [backend]
---

# 152차 — 퀴즈 스키마 정리 (2026-08-16)

RLS 를 테이블로 내렸다 → [경위](../../../Works/quizzes_table/walkthrough.md)
그리고 [상위 계획](../../../Implementation/Core/x/feature_plan.md) 도 함께.
"""

TOP_ONLY = ENTRY.replace("modules: [backend]\n", "")

# 진입점 — 실물 넷(2026-10-10)과 예시(`templates.md`)의 꼴 그대로다.
# 🔴 «완료» 표의 행만 생성기 몫이고 나머지(안내문 · 용어 요약표)는 사람 몫이다(체계 v8.245).
ENTRY_POINT = (
    "---\ntype: module_task\nupdated: 2026-08-16\nstatus: reviewed\n---\n\n"
    "# module_task\n\n> 사람이 쓴 안내문이다.\n\n## 완료\n\n"
    "| 구간 | 기간 | 항목 | 파일 |\n|---|---|---:|---|\n\n"
    "## 용어 요약표\n\n| 용어 | 쉬운 설명 |\n|---|---|\n| 발췌본 | 사람이 쓴 칸 |\n")


class Repo:
    """top 하나 + module 하나를 가진 최소 저장소."""

    def __enter__(self) -> "Repo":
        self._td = tempfile.TemporaryDirectory()
        self.root = Path(self._td.name)
        self.sec = self.root / "documents/Project_Task/completed_151_180"
        self.sec.mkdir(parents=True)
        (self.root / "documents/Works/quizzes_table").mkdir(parents=True)
        (self.root / "documents/Works/quizzes_table/walkthrough.md").write_text(
            "# x\n", encoding="utf-8")
        self.mod = self.root / "backend/documents"
        self.mod.mkdir(parents=True)
        self.point = self.mod / "module_task.md"
        self.point.write_bytes(ENTRY_POINT.encode("utf-8"))
        return self

    def __exit__(self, *exc) -> None:
        self._td.cleanup()

    def entry(self, name: str, body: str) -> Path:
        p = self.sec / name
        p.write_bytes(body.encode("utf-8"))
        return p

    @property
    def out(self) -> Path:
        return self.mod / "module_task/completed_151_180/entry_2026-08-16_quiz.md"


class TestGenerate(unittest.TestCase):
    def test_entry_with_modules_is_written(self):
        with Repo() as r:
            r.entry("entry_2026-08-16_quiz.md", ENTRY)
            G.run(r.root, apply=True)
            self.assertTrue(r.out.is_file(), "modules: 가 있는데 안 쓰였다")

    def test_entry_without_modules_is_not_written(self):
        """🔴 침묵 쪽의 반대 — top 전용은 «안 가야» 한다."""
        with Repo() as r:
            r.entry("entry_2026-08-16_quiz.md", TOP_ONLY)
            G.run(r.root, apply=True)
            self.assertFalse(r.out.exists(), "top 전용이 module 로 샜다")

    def test_link_inside_module_is_kept(self):
        with Repo() as r:
            r.entry("entry_2026-08-16_quiz.md", ENTRY)
            G.run(r.root, apply=True)
            self.assertIn("Works/quizzes_table/walkthrough.md", r.out.read_text("utf-8"))

    def test_link_outside_module_is_demoted(self):
        """그 저장소 밖 링크는 **평문으로** 낮춘다 — 경로는 남긴다."""
        with Repo() as r:
            r.entry("entry_2026-08-16_quiz.md", ENTRY)
            G.run(r.root, apply=True)
            got = r.out.read_text("utf-8")
            self.assertNotIn("](../../../Implementation", got, "밖 링크가 살아 있다")
            self.assertIn("feature_plan.md", got, "경로까지 지워졌다")

    def test_banner_is_added(self):
        with Repo() as r:
            r.entry("entry_2026-08-16_quiz.md", ENTRY)
            G.run(r.root, apply=True)
            self.assertIn("생성물", r.out.read_text("utf-8"))

    def test_removed_entry_is_deleted(self):
        """top 에서 사라지면 module 에서도 지운다 — copy 로는 못 하는 것이다."""
        with Repo() as r:
            r.entry("entry_2026-08-16_quiz.md", ENTRY)
            G.run(r.root, apply=True)
            (r.sec / "entry_2026-08-16_quiz.md").unlink()
            G.run(r.root, apply=True)
            self.assertFalse(r.out.exists(), "사라진 항목이 남았다")

    def test_check_reports_drift(self):
        with Repo() as r:
            r.entry("entry_2026-08-16_quiz.md", ENTRY)
            self.assertEqual(1, G.run(r.root, apply=False), "--check 가 어긋남을 안 알렸다")
            G.run(r.root, apply=True)
            self.assertEqual(0, G.run(r.root, apply=False), "쓴 직후인데 어긋난다고 한다")

    def test_index_is_written(self):
        with Repo() as r:
            r.entry("entry_2026-08-16_quiz.md", ENTRY)
            G.run(r.root, apply=True)
            idx = r.mod / "module_task/completed_151_180.md"
            self.assertTrue(idx.is_file(), "구간 색인이 없다")
            self.assertIn("entry_2026-08-16_quiz.md", idx.read_text("utf-8"))

    def test_no_module_repo_is_silent(self):
        """module 이 없는 저장소에서는 아무것도 하지 않는다."""
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "documents").mkdir()
            self.assertEqual(0, G.run(root, apply=False))



class TestDeleteScope(unittest.TestCase):
    """🔴 삭제는 «계획에 든 구간 안» 으로만 한다 (2026-08-16).

    생성기는 상위에서 사라진 항목을 지운다 — 그것이 copy 와 다른 값이다.
    그런데 범위를 좁히지 않으면 **손으로 만든 옛 구간까지 삼킨다.**
    top 에 항목 파일이 아직 없는 저장소에서는 계획이 비어 **전부** 지워진다.

    🔴 **두 시험을 짝으로 둔다** — 범위를 좁히다 「아무것도 안 지우게」 되면
       생성기의 값이 통째로 사라진다. 좁힘과 여전함을 함께 잰다.
    """

    def _handmade(self, r):
        d = r.mod / "module_task/completed_000_early"
        d.mkdir(parents=True)
        f = d / "entry_2026-07-20_old.md"
        f.write_text("---\ntype: completed_entry\n---\n\n# 손으로 만든 것\n",
                     encoding="utf-8")
        idx = r.mod / "module_task/completed_000_early.md"
        idx.write_text("---\ntype: completed\n---\n\n# 색인\n", encoding="utf-8")
        return f, idx

    def test_unplanned_section_survives(self):
        """계획에 «없는» 구간은 건드리지 않는다."""
        with Repo() as r:
            f, idx = self._handmade(r)
            G.run(r.root, apply=True)
            self.assertTrue(f.is_file(), "손으로 만든 항목이 지워졌다")
            self.assertTrue(idx.is_file(), "손으로 만든 색인이 지워졌다")

    def test_unplanned_section_is_not_reported_by_check(self):
        """`--check` 도 조용해야 한다 — 아니면 check_all 9단계가 늘 붉다."""
        with Repo() as r:
            self._handmade(r)
            self.assertEqual(0, G.run(r.root, apply=False))

    def test_planned_section_still_prunes(self):
        """🔴 짝 — 계획에 «든» 구간 안에서는 여전히 지운다."""
        with Repo() as r:
            r.entry("entry_2026-08-16_quiz.md", ENTRY)
            G.run(r.root, apply=True)
            stray = r.mod / "module_task/completed_151_180/entry_2026-08-16_gone.md"
            stray.write_text("---\ntype: completed_entry\n---\n\n# 떠돌이\n",
                             encoding="utf-8")
            G.run(r.root, apply=True)
            self.assertFalse(stray.exists(), "계획 안 구간의 떠돌이가 남았다")


class TestEarlySection(unittest.TestCase):
    """🔴 초기 구간을 못 보면 생성기가 **한 번도 돌지 않는다** (2026-08-16).

    세 저장소가 아직 `completed_000_early` 안에 있어, 숫자 구간만 받던 종전에는
    발췌를 통째로 지워도 «이미 최신» 이라 답했다 — **빈 통과**였다.
    """

    def test_regex_accepts_early(self):
        self.assertTrue(G.SECTION.match("completed_000_early"))
        self.assertTrue(G.SECTION.match("completed_151_180"))
        self.assertFalse(G.SECTION.match("completed_junk"))

    def test_early_entry_is_extracted(self):
        with Repo() as r:
            sec = r.root / "documents/Project_Task/completed_000_early"
            sec.mkdir(parents=True)
            (sec / "entry_2026-07-20_quizzes.md").write_bytes(ENTRY.encode("utf-8"))
            G.run(r.root, apply=True)
            out = r.mod / "module_task/completed_000_early/entry_2026-07-20_quizzes.md"
            self.assertTrue(out.is_file(), "초기 구간이 발췌되지 않았다")

    def test_deleting_the_projection_is_caught(self):
        """🔴 판정선 — 지웠는데 «이미 최신» 이면 그 장치는 없는 것과 같다."""
        with Repo() as r:
            sec = r.root / "documents/Project_Task/completed_000_early"
            sec.mkdir(parents=True)
            (sec / "entry_2026-07-20_quizzes.md").write_bytes(ENTRY.encode("utf-8"))
            G.run(r.root, apply=True)
            (r.mod / "module_task/completed_000_early"
             / "entry_2026-07-20_quizzes.md").unlink()
            self.assertEqual(1, G.run(r.root, apply=False))

    def test_section_index_link_is_not_demoted(self):
        """🔴 「구간」 줄은 **양쪽에 짝이 있다** — 강등하면 발췌본에서 위로 갈 길이 없다."""
        with Repo() as r:
            r.entry("entry_2026-08-16_quiz.md",
                    ENTRY + "\n| **구간** | [151~180차](../completed_151_180.md) |\n")
            G.run(r.root, apply=True)
            text = r.out.read_text(encoding="utf-8")
            self.assertIn("[151~180차](../completed_151_180.md)", text)

    def test_key_inside_module_is_kept(self):
        """그 저장소 «안» 을 가리키면 열쇠를 둔다 — 같은 파일이라 그 저장소에서도 풀린다."""
        with Repo() as r:
            r.entry("entry_2026-08-16_quiz.md", ENTRY + (
                "\n[모듈 계획](../../../backend/documents/Works/b/work_plan.md)<!--r222222222222-->\n"))
            G.run(r.root, apply=True)
            self.assertIn("](../../Works/b/work_plan.md)<!--r222222222222-->",
                          r.out.read_text(encoding="utf-8"))

    def test_index_title_and_label(self):
        """색인은 «읽을 수 있어야» 한다 — 파일명이 아니라 제목을 건다."""
        text = G.index_of("backend", "completed_000_early",
                          {"entry_2026-07-20_quizzes.md": "# 2026-07-20 — 퀴즈 표 도입\n"})
        self.assertIn("초기 구간", text)
        self.assertIn("[퀴즈 표 도입]", text)


class TestEntrypointDeclared(unittest.TestCase):
    """구간 색인은 짝 폴더의 진입점이다 — 생성기가 선언을 단다 (체계 v8.278 · Q-338).

    🔴 선언이 없으면 module 에 구간이 하나 생길 때마다 `검사 D40` 이 하나씩 늘었다
       (2026-10-31 triangle_game backend 4 중 3 · hosting 1 중 1).
    """

    def _findings(self, r: Repo) -> list:
        mod_root = r.mod.parent
        return C.check_entrypoint_integrity(mod_root, r.mod)

    def test_index_declares_directory(self):
        with Repo() as r:
            r.entry("entry_2026-08-16_quiz.md", ENTRY)
            G.run(r.root, apply=True)
            head = (r.mod / "module_task/completed_151_180.md").read_text("utf-8").split("---\n")[1]
            self.assertIn("entrypoint: directory\n", head, "구간 색인에 진입점 선언이 없다")

    def test_generated_index_is_silent_on_d40_d39(self):
        with Repo() as r:
            r.entry("entry_2026-08-16_quiz.md", ENTRY)
            G.run(r.root, apply=True)
            hits = [f for f in self._findings(r) if f.code in ("D39", "D40")
                    and f.path.endswith("completed_151_180.md")]
            self.assertEqual([], hits, "생성된 구간 색인에 D39 · D40 이 운다")

    def test_entry_point_frontmatter_stays_human(self):
        """대조군 — 진입점 `module_task.md` 의 frontmatter 는 생성기가 쓰지 않는다(사람 몫)."""
        with Repo() as r:
            r.entry("entry_2026-08-16_quiz.md", ENTRY)
            G.run(r.root, apply=True)
            self.assertNotIn("entrypoint:", r.point.read_text("utf-8"))
            hits = [f.path for f in self._findings(r) if f.code == "D40"]
            self.assertIn("documents/module_task.md", hits)

    def test_old_index_without_declaration_is_drift(self):
        """선언이 없는 옛 색인은 `--check` 가 어긋남으로 알린다 — 판을 올리는 근거다."""
        with Repo() as r:
            r.entry("entry_2026-08-16_quiz.md", ENTRY)
            G.run(r.root, apply=True)
            idx = r.mod / "module_task/completed_151_180.md"
            idx.write_bytes(idx.read_bytes().replace(b"entrypoint: directory\n", b""))
            self.assertEqual(1, G.run(r.root, apply=False))


class TestEntryTable(unittest.TestCase):
    """진입점 `module_task.md` 의 «완료» 표 — 행만 생성기가 쓴다 (체계 v8.245 · Q-295).

    🔴 종전에는 진입점이 «사람 몫» 이라 고칠 절차도 재는 검사도 없었다 —
       `triangle_game` 실측(2026-10-10)에서 표는 «2건» 인데 구간 폴더에는 24건이 섰다.
    """

    def _two_sections(self, r):
        early = r.root / "documents/Project_Task/completed_000_early"
        early.mkdir(parents=True)
        (early / "entry_2026-07-20_quizzes.md").write_bytes(ENTRY.encode("utf-8"))
        r.entry("entry_2026-08-16_quiz.md", ENTRY)
        r.entry("entry_2026-08-20_more.md", ENTRY)

    def test_rows_are_written(self):
        with Repo() as r:
            self._two_sections(r)
            G.run(r.root, apply=True)
            text = r.point.read_text("utf-8")
            # 행은 발췌 쪽 색인의 열쇠를 단다(v8.249) — 번호는 색인 파일의 닻이다
            self.assertRegex(text, r"\| \*\*151~180차\*\* \| 2026-08-16 ~ 08-20 \| 2 \| "
                                   r"\[completed_151_180\]\(module_task/completed_151_180\.md\)<!--r\d{12}--> \|")
            self.assertRegex(text, r"\| \*\*초기\*\* \| 2026-07-20 \| 1 \| "
                                   r"\[completed_000_early\]\(module_task/completed_000_early\.md\)<!--r\d{12}--> \|")

    def test_newest_section_comes_first(self):
        """top 의 색인과 같다 — 위가 새것이다."""
        with Repo() as r:
            self._two_sections(r)
            G.run(r.root, apply=True)
            text = r.point.read_text("utf-8")
            self.assertLess(text.index("151~180차"), text.index("**초기**"))

    def test_human_parts_are_kept(self):
        """🔴 안내문 · 표 뒤의 절은 사람 몫이다 — 한 글자도 바뀌면 안 된다."""
        with Repo() as r:
            self._two_sections(r)
            G.run(r.root, apply=True)
            text = r.point.read_text("utf-8")
            self.assertIn("> 사람이 쓴 안내문이다.\n\n## 완료\n\n| 구간 | 기간 | 항목 | 파일 |\n", text)
            tail = ENTRY_POINT[ENTRY_POINT.index("\n## 용어 요약표"):]
            self.assertTrue(text.endswith(tail), "표 뒤의 사람 몫이 바뀌었다")

    def test_check_catches_stale_table(self):
        """`--check` 가 진입점 표를 맞댄다 — check_all 9단계가 그 자리다."""
        with Repo() as r:
            self._two_sections(r)
            G.run(r.root, apply=True)
            self.assertEqual(0, G.run(r.root, apply=False))
            text = r.point.read_text("utf-8").replace("| 2 |", "| 1 |")
            r.point.write_bytes(text.encode("utf-8"))
            self.assertEqual(1, G.run(r.root, apply=False), "낡은 표를 못 잡았다")

    def test_second_run_changes_nothing(self):
        """멱등 — 갱신일을 매번 찍으면 매 실행이 «바뀌었다» 가 된다(DD-DS-28)."""
        with Repo() as r:
            self._two_sections(r)
            G.run(r.root, apply=True)
            before = r.point.read_bytes()
            G.run(r.root, apply=True)
            self.assertEqual(before, r.point.read_bytes())

    def test_missing_table_is_reported_and_not_written(self):
        """🔴 결정 B — 표가 없으면 알리고 쓰지 않는다. 자리를 짐작해 넣지 않는다."""
        with Repo() as r:
            self._two_sections(r)
            bare = ENTRY_POINT.replace("| 구간 | 기간 | 항목 | 파일 |\n|---|---|---:|---|\n", "")
            r.point.write_bytes(bare.encode("utf-8"))
            self.assertEqual(1, G.run(r.root, apply=True), "표가 없는데 조용했다")
            self.assertEqual(bare, r.point.read_text("utf-8"), "표가 없는데 썼다")

    def test_missing_heading_is_reported(self):
        """발췌를 먼저 다 세운 뒤 잰다 — 아니면 다른 어긋남이 1 을 내어 빈 통과가 된다."""
        with Repo() as r:
            self._two_sections(r)
            G.run(r.root, apply=True)
            r.point.write_bytes(b"---\ntype: module_task\n---\n\n# module_task\n")
            self.assertEqual(1, G.run(r.root, apply=False))

    def test_row_of_unowned_section_is_kept(self):
        """top 이 구간 폴더로 갖지 않은 구간의 행은 사람 몫이다 — 지우는 범위와 같은 자."""
        with Repo() as r:
            r.entry("entry_2026-08-16_quiz.md", ENTRY)
            hand = "| **옛것** | ~ 2026-06 | 3 | [completed_000_early](module_task/completed_000_early.md) |"
            r.point.write_bytes(ENTRY_POINT.replace(
                "|---|---|---:|---|\n", "|---|---|---:|---|\n" + hand + "\n").encode("utf-8"))
            G.run(r.root, apply=True)
            text = r.point.read_text("utf-8")
            self.assertIn(hand, text, "손으로 쓴 옛 구간의 행이 지워졌다")
            self.assertIn("151~180차", text)

    def test_row_of_emptied_section_is_dropped(self):
        """짝 — top 이 가진 구간에서 이 module 몫이 다 빠지면 그 행도 빠진다(빈 구간 규칙)."""
        with Repo() as r:
            r.entry("entry_2026-08-16_quiz.md", ENTRY)
            G.run(r.root, apply=True)
            self.assertIn("151~180차", r.point.read_text("utf-8"), "처음부터 행이 없었다")
            (r.sec / "entry_2026-08-16_quiz.md").write_bytes(TOP_ONLY.encode("utf-8"))
            G.run(r.root, apply=True)
            self.assertNotIn("151~180차", r.point.read_text("utf-8"))

    def test_crlf_is_kept(self):
        """🔴 줄끝을 바꾸지 않는다 — 사람이 쓴 파일이라 통째로 diff 가 된다."""
        with Repo() as r:
            r.entry("entry_2026-08-16_quiz.md", ENTRY)
            r.point.write_bytes(ENTRY_POINT.replace("\n", "\r\n").encode("utf-8"))
            G.run(r.root, apply=True)
            raw = r.point.read_bytes()
            self.assertIn(b"151~180", raw)
            self.assertEqual(raw.count(b"\n"), raw.count(b"\r\n"), "LF 만 남은 줄이 있다")

    def test_period_forms(self):
        """기간은 그 module 몫의 첫 날짜 ~ 마지막 날짜다(결정 A)."""
        self.assertEqual("2026-08-16", G.period_of(["2026-08-16"]))
        self.assertEqual("2026-08-16 ~ 09-02", G.period_of(["2026-09-02", "2026-08-16"]))
        self.assertEqual("2025-12-30 ~ 2026-01-02", G.period_of(["2026-01-02", "2025-12-30"]))


class TestNumberFirst(unittest.TestCase):
    """🔴 발췌본의 열쇠는 «대상의 닻» 에서 단다 (2026-10-11 · v8.249 · Q-301 1단계).

    `v8.248` 은 맞지 않는 열쇠를 «떼기만» 해 «사본은 참조를 갖는다»(체계 §5.3.1 배포본 표)를 어겼다.
    실측(`triangle_game`): 틀린 «구간» 번호 30 과 맞는 밖 번호 30 이 함께 사라졌다.
    """

    SEC = "| **구간** | [151~180차](../completed_151_180.md)<!--r669245650823--> |\n"
    INDEX = "backend/documents/module_task/completed_151_180.md"

    def _index_num(self, r: Repo) -> str:
        m = G.FM_TAG.search((r.root / self.INDEX).read_text(encoding="utf-8"))
        self.assertIsNotNone(m, "발췌 쪽 색인에 닻이 없다")
        return m.group(1)[1:]

    def test_index_has_its_own_anchor(self):
        """발췌 쪽 색인은 원본이 없는 생성물이다 — 사본이 아니라 닻을 갖는다."""
        with Repo() as r:
            r.entry("entry_2026-08-16_quiz.md", ENTRY)
            G.run(r.root, apply=True)
            self._index_num(r)

    def test_index_anchor_survives_rewrite(self):
        """🔴 SR-130 — 다시 써도 닻이 남는다. 바뀌면 그것을 가리키던 참조가 죽는다."""
        with Repo() as r:
            r.entry("entry_2026-08-16_quiz.md", ENTRY)
            G.run(r.root, apply=True)
            first = self._index_num(r)
            r.entry("entry_2026-08-17_more.md", ENTRY.replace("152차", "153차"))
            G.run(r.root, apply=True)
            self.assertEqual(first, self._index_num(r))

    def test_twin_link_gets_the_index_key(self):
        """«구간» 줄은 상위 색인의 번호가 아니라 «발췌 쪽 색인» 의 번호를 단다."""
        with Repo() as r:
            r.entry("entry_2026-08-16_quiz.md", ENTRY + self.SEC)
            G.run(r.root, apply=True)
            text = r.out.read_text(encoding="utf-8")
            self.assertIn(f"[151~180차](../completed_151_180.md)<!--r{self._index_num(r)}--> |", text)
            self.assertNotIn("669245650823", text)

    def test_inside_link_gets_the_target_key(self):
        """🔴 원본에 번호가 없어도 대상의 닻을 단다 — 상위 원본은 루트 간 링크에 번호를 못 단다."""
        with Repo() as r:
            plan = r.mod / "Works/b/work_plan.md"
            plan.parent.mkdir(parents=True)
            plan.write_text("---\ntype: work_plan\ntag: t222222222222\n---\n\n# b\n", encoding="utf-8")
            r.entry("entry_2026-08-16_quiz.md",
                    ENTRY + "\n[모듈 계획](../../../backend/documents/Works/b/work_plan.md)\n")
            G.run(r.root, apply=True)
            self.assertIn("](../../Works/b/work_plan.md)<!--r222222222222-->",
                          r.out.read_text(encoding="utf-8"))

    def test_outside_link_keeps_the_original_number(self):
        """밖 링크는 평문이 되어도 원본의 번호를 남긴다 — 그 번호를 푸는 것은 다음 단계다."""
        with Repo() as r:
            r.entry("entry_2026-08-16_quiz.md",
                    ENTRY.replace("feature_plan.md)", "feature_plan.md)<!--r111111111111-->"))
            G.run(r.root, apply=True)
            got = r.out.read_text(encoding="utf-8")
            self.assertNotIn("](../../../Implementation", got, "밖 링크가 살아 있다")
            self.assertIn("— 상위 제품)<!--r111111111111-->", got)

    def test_projection_entry_has_no_anchor(self):
        """🔴 발췌 항목은 사본이다 — 원본의 닻을 옮기지도, 새로 뽑지도 않는다(배포본 표)."""
        with Repo() as r:
            r.entry("entry_2026-08-16_quiz.md", ENTRY.replace("status: reviewed\n",
                                                              "status: reviewed\ntag: t524140230445\n"))
            G.run(r.root, apply=True)
            self.assertIsNone(G.FM_TAG.search(r.out.read_text(encoding="utf-8")))

    def test_entry_point_row_gets_the_index_key(self):
        with Repo() as r:
            r.entry("entry_2026-08-16_quiz.md", ENTRY)
            G.run(r.root, apply=True)
            self.assertIn(f"](module_task/completed_151_180.md)<!--r{self._index_num(r)}--> |",
                          r.point.read_text(encoding="utf-8"))

    def test_index_head_gets_the_entry_point_key(self):
        with Repo() as r:
            r.point.write_bytes(ENTRY_POINT.replace("status: reviewed\n",
                                                    "status: reviewed\ntag: t333333333333\n").encode("utf-8"))
            r.entry("entry_2026-08-16_quiz.md", ENTRY)
            G.run(r.root, apply=True)
            self.assertIn("(../module_task.md)<!--r333333333333-->",
                          (r.root / self.INDEX).read_text(encoding="utf-8"))

    def test_check_is_quiet_after_apply(self):
        """🔴 멱등 — 새로 뽑은 번호가 다음 실행에 또 바뀌면 `check_all` 9단계가 늘 운다."""
        with Repo() as r:
            r.entry("entry_2026-08-16_quiz.md", ENTRY + self.SEC)
            G.run(r.root, apply=True)
            self.assertEqual(0, G.run(r.root, apply=False))


class TestDocLanguage(unittest.TestCase):
    """표 머리 — 발췌 색인은 문서 언어로 쓰고, «완료» 표 머리는 두 꼴을 다 받는다(DD-RM-91 · Q-590)."""

    EN_HEAD = "| Range | Period | Items | File |\n"
    KO_HEAD = "| 구간 | 기간 | 항목 | 파일 |\n"

    def tearDown(self):
        G.SW.bind(G.SW.BASE_LANGUAGE)

    def _run(self, head: str, lang: str) -> tuple[int, str, str]:
        G.SW.bind(lang)
        with Repo() as r:
            r.point.write_bytes(ENTRY_POINT.replace(self.KO_HEAD, head).encode("utf-8"))
            r.entry("entry_2026-08-16_quiz.md", ENTRY)
            code = G.run(r.root, apply=True)
            idx = (r.mod / "module_task/completed_151_180.md").read_text("utf-8")
            return code, r.point.read_text("utf-8"), idx

    def test_en_writes_english_excerpt_head(self):
        code, point, idx = self._run(self.EN_HEAD, "en")
        self.assertEqual(0, code)
        self.assertIn("| Date | Item |\n|---|---|\n", idx)
        self.assertNotIn("| 날짜 | 항목 |", idx)
        self.assertIn(self.EN_HEAD, point)
        self.assertRegex(point, r"\| \*\*151~180차\*\* \| 2026-08-16 \| 1 \|")

    def test_en_still_accepts_the_korean_done_head(self):
        """언어를 바꾸기 전에 심은 표 — 받지 못하면 생성이 멈춘다."""
        code, point, _ = self._run(self.KO_HEAD, "en")
        self.assertEqual(0, code)
        self.assertRegex(point, r"\| \*\*151~180차\*\* \| 2026-08-16 \| 1 \|")

    def test_ko_writes_the_korean_excerpt_head(self):
        _, _, idx = self._run(self.KO_HEAD, "ko")
        self.assertIn("| 날짜 | 항목 |\n|---|---|\n", idx)


if __name__ == "__main__":
    unittest.main()
