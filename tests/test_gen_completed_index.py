# -*- coding: utf-8 -*-
"""`gen_completed_index.py` 회귀 시험 — `Project_Task.md` 의 «완료» 절을 기계가 쓴다.

체계 v8.246 · `Q-297` — 그 절에는 사람이 주석을 달지 않는다.
사람이 단 주석은 구간 파일의 사실과 겹치고, 겹친 쪽만 손으로 고쳐 어긋났다
(2026-10-10 실측: 항목 수 · 기간 · «찼다» · 행 순서).

🔴 가장 위험한 것은 «사람 몫까지 지우는 것» 이다 — 쓰는 범위 밖(다음 제목 · `---` 뒤)을
   지키는 시험을 짝으로 둔다.
"""

from __future__ import annotations

import re
import tempfile
import unittest
from pathlib import Path

import helpers  # noqa: F401  — `scripts/` 를 sys.path 에 넣는다
import gen_common
import gen_completed_index as G

HEAD = ("---\ntype: project_task\nupdated: 2026-10-01\nstatus: reviewed\n---\n\n"
        "# Project_Task\n\n## 1. 진행 중\n\n| 작업 | 상태 | 링크 |\n|---|---|---|\n\n"
        "## 2. 예정\n\n| 번호 | 목적 | 차단 요소 |\n|---|---|---|\n\n")

# 사람이 단 주석 — 틀린 수 · 열린 기간 · 볼드 · 안내 인용문 · 뒤 메모
OLD_DONE = ("## 3. 완료\n\n> **사람이 쓴 안내문이다.**\n\n"
            "| 구간 | 기간 | 항목 | 파일 |\n|---|---|---:|---|\n"
            "| **31~60차** | 2026-08-04 ~ | 9 | [completed_031_060](Project_Task/completed_031_060.md) |\n\n"
            "> 🟢 1~30차가 차서 다음 파일을 열었다.\n\n")

TAIL = "## 변경이력\n\n사람이 쓴 이력이다.\n\n## 용어 요약표\n\n| 용어 | 뜻 |\n|---|---|\n"


def bullets(dates: list[str]) -> str:
    return "".join(f"- **{d}** 무엇을 했다\n\n" for d in dates)


class Repo:
    """초기(단일 파일 · 3건) · 1~30차(단일 파일 · 30건) · 31~60차(폴더 · 3건) 를 가진 저장소."""

    def __init__(self, done: str = OLD_DONE, tail: str = TAIL, module: bool = False,
                 sections: bool = True):
        self.done, self.tail, self.module, self.sections = done, tail, module, sections

    def __enter__(self) -> "Repo":
        self._td = tempfile.TemporaryDirectory()
        self.root = Path(self._td.name)
        self.docs = self.root / "documents"
        pt = self.docs / "Project_Task"
        pt.mkdir(parents=True)
        if self.sections:
            (pt / "completed_000_early.md").write_text(
                "---\ntype: completed\ntag: t111111111111\n---\n\n# 초기\n\n"
                + bullets(["2026-06-13", "2026-07-01", "2026-08-03"]), encoding="utf-8")
            (pt / "completed_001_030.md").write_text(
                "---\ntype: completed\ntag: t222222222222\n---\n\n# 1~30차\n\n"
                + bullets(["2026-08-03"] * 10 + ["2026-08-04"] * 20), encoding="utf-8")
            (pt / "completed_031_060.md").write_text(
                "---\ntype: completed\ntag: t333333333333\n---\n\n# 31~60차\n\n| 차수 | 날짜 | 항목 |\n",
                encoding="utf-8")
            sec = pt / "completed_031_060"
            sec.mkdir()
            for d in ("2026-08-04", "2026-08-05", "2026-08-06"):
                (sec / f"entry_{d}_x.md").write_text("---\ntype: completed_entry\n---\n", encoding="utf-8")
        if self.module:
            (self.docs / "module_task.md").write_text("---\ntype: module_task\n---\n", encoding="utf-8")
        self.task = self.docs / "Project_Task.md"
        self.task.write_bytes((HEAD + self.done + self.tail).encode("utf-8"))
        return self

    def __exit__(self, *exc) -> None:
        self._td.cleanup()

    def text(self) -> str:
        return self.task.read_bytes().decode("utf-8")


ROW_HIGH = ("| **31~60차** | 2026-08-04 ~ | 3 | "
            "[completed_031_060](Project_Task/completed_031_060.md)<!--r333333333333--> |")
ROW_FULL = ("| 1~30차 | 2026-08-03 ~ 08-04 | 30 — 찼다 | "
            "[completed_001_030](Project_Task/completed_001_030.md)<!--r222222222222--> |")
ROW_EARLY = ("| 초기 | 2026-06-13 ~ 08-03 | 3 | "
             "[completed_000_early](Project_Task/completed_000_early.md)<!--r111111111111--> |")


class TestRows(unittest.TestCase):
    def test_rows_follow_rules(self):
        """A 항목 수 · B 찼다 · C 기간(가장 높은 구간만 열림) · D 볼드 · F 이름."""
        with Repo() as r:
            G.run(r.root, apply=True)
            t = r.text()
            for row in (ROW_HIGH, ROW_FULL, ROW_EARLY):
                self.assertIn(row, t)

    def test_newest_first(self):
        with Repo() as r:
            G.run(r.root, apply=True)
            t = r.text()
            self.assertLess(t.index("31~60차"), t.index("1~30차"))
            self.assertLess(t.index("1~30차"), t.index("| 초기 |"))

    def test_overfull_counts_items(self):
        """A — 차수 번호가 아니라 «항목» 을 센다(`366차` 겹침 실측). 폭 이상이면 찼다."""
        with Repo() as r:
            sec = r.docs / "Project_Task/completed_031_060"
            for i in range(28):
                (sec / f"entry_2026-08-07_{i}.md").write_text("x", encoding="utf-8")
            G.run(r.root, apply=True)
            self.assertIn("| 31 — 찼다 |", r.text())
            self.assertIn("2026-08-04 ~ 08-07", r.text(), "다 찼는데 기간이 열려 있다")

    def test_only_early_is_closed_and_plain(self):
        """`triangle_game` 꼴 — 초기 구간 하나뿐이어도 «새 항목이 들어갈 곳» 으로 찍지 않는다.

        초기 구간은 나누는 날 닫힌다(체계 §4.13.2 · v8.247). 종전에는 폭이 없어 «덜 찼다» 로 보아
        볼드와 열린 기간을 주었고, 그 저장소에서 나눈 뒤의 항목 160건이 거기로 갔다.
        빠진 번호 구간은 `검사 W12` 가 알린다 — 생성기는 «여기 넣어라» 를 말하지 않을 뿐이다.
        """
        with Repo() as r:
            for n in ("completed_001_030.md", "completed_031_060.md"):
                (r.docs / "Project_Task" / n).unlink()
            G.run(r.root, apply=True)
            self.assertIn(ROW_EARLY, r.text())
            self.assertNotIn("**초기**", r.text())

    def test_period_open_form(self):
        self.assertEqual("2026-08-06 ~", gen_common.period_of(["2026-08-08", "2026-08-06"], open_end=True))
        self.assertEqual("2026-08-06 ~ 08-08", gen_common.period_of(["2026-08-08", "2026-08-06"]))


class TestScope(unittest.TestCase):
    def test_human_annotations_are_removed(self):
        with Repo() as r:
            G.run(r.root, apply=True)
            t = r.text()
            self.assertNotIn("사람이 쓴 안내문이다", t)
            self.assertNotIn("다음 파일을 열었다", t)
            self.assertNotIn("| 9 |", t)
            self.assertIn("생성물", t)

    def test_everything_outside_is_kept(self):
        """🔴 짝 — 앞 절과 뒤 절은 한 글자도 안 바뀐다."""
        with Repo() as r:
            G.run(r.root, apply=True)
            t = r.text()
            self.assertTrue(t.endswith(TAIL), "다음 절이 바뀌었다")
            before = re.sub(r"updated: [0-9-]+", "updated:", t.split("## 3. 완료")[0])
            self.assertEqual(re.sub(r"updated: [0-9-]+", "updated:", HEAD), before, "앞 절이 바뀌었다")

    def test_rule_line_ends_the_scope(self):
        """`---` 뒤(용어 요약표 위의 기호 정의 줄)는 사람 몫이다 — `triangle_game` 꼴."""
        tail = "---\n\n> **이 문서가 쓰는 기호**: 🟢 끝남\n\n## 용어 요약표\n"
        with Repo(tail=tail) as r:
            G.run(r.root, apply=True)
            self.assertTrue(r.text().endswith(tail))

    def test_missing_heading_is_reported_and_not_written(self):
        """씨앗이 없으면 쓰지 않고 알린다 — 자리를 짐작해 넣지 않는다."""
        with Repo(done="") as r:
            before = r.task.read_bytes()
            self.assertEqual(1, G.run(r.root, apply=True))
            self.assertEqual(before, r.task.read_bytes())

    def test_no_project_task_is_silent(self):
        with tempfile.TemporaryDirectory() as td:
            (Path(td) / "documents").mkdir()
            self.assertEqual(0, G.run(Path(td), apply=False))


class TestEmpty(unittest.TestCase):
    def test_no_section_says_none_yet(self):
        with Repo(sections=False) as r:
            G.run(r.root, apply=True)
            t = r.text()
            self.assertIn("아직 없다", t)
            self.assertNotIn("| 구간 |", t)
            self.assertNotIn("운영 규칙 3", t)

    def test_module_repo_adds_rule_three(self):
        """E — 흡수한 module 의 저장소면 구간 이름이 상위와 겹치지 않게 하라는 한 줄."""
        with Repo(sections=False, module=True) as r:
            G.run(r.root, apply=True)
            self.assertIn("운영 규칙 3", r.text())


class TestCheck(unittest.TestCase):
    def test_check_then_apply_then_quiet(self):
        with Repo() as r:
            self.assertEqual(1, G.run(r.root, apply=False))
            G.run(r.root, apply=True)
            self.assertEqual(0, G.run(r.root, apply=False))

    def test_second_run_changes_nothing(self):
        """멱등 — 갱신일은 «바뀌었을 때만» 찍힌다(DD-DS-28)."""
        with Repo() as r:
            G.run(r.root, apply=True)
            before = r.task.read_bytes()
            G.run(r.root, apply=True)
            self.assertEqual(before, r.task.read_bytes())

    def test_check_does_not_write(self):
        with Repo() as r:
            before = r.task.read_bytes()
            G.run(r.root, apply=False)
            self.assertEqual(before, r.task.read_bytes())

    def test_crlf_is_kept(self):
        with Repo() as r:
            r.task.write_bytes((HEAD + OLD_DONE + TAIL).replace("\n", "\r\n").encode("utf-8"))
            G.run(r.root, apply=True)
            raw = r.task.read_bytes()
            self.assertIn(b"31~60", raw)
            self.assertEqual(raw.count(b"\n"), raw.count(b"\r\n"), "LF 만 남은 줄이 있다")


class TestDocLanguage(unittest.TestCase):
    """표 머리는 문서 언어로 쓴다(DD-RM-91 «다시 찾는 표 머리» · `completed_sections` · Q-590)."""

    def tearDown(self):
        G.SW.bind(G.SW.BASE_LANGUAGE)

    def test_en_writes_english_head_and_stays_quiet(self):
        G.SW.bind("en")
        with Repo() as r:
            G.run(r.root, apply=True)
            t = r.text()
            self.assertIn("| Range | Period | Items | File |\n|---|---|---:|---|\n", t)
            self.assertNotIn("| 구간 | 기간 | 항목 | 파일 |", t)
            self.assertEqual(0, G.run(r.root, apply=False))

    def test_ko_head_is_unchanged(self):
        G.SW.bind("ko")
        with Repo() as r:
            G.run(r.root, apply=True)
            self.assertIn("| 구간 | 기간 | 항목 | 파일 |\n", r.text())


if __name__ == "__main__":
    unittest.main()
