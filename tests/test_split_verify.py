# -*- coding: utf-8 -*-
"""나눈 뒤 확인 도구 `split_verify.py` — `DD-SK-01` (SR-161 · SR-162 · SR-163 · 2026-10-29).

세 요구의 검증 칸을 그대로 옮겼다.
  · SR-161 — 한 줄을 지우고 다른 줄의 낱말 하나를 바꾸면 그 두 곳을 짚는다 · 그대로 옮기면 아무것도 안 짚는다
  · SR-162 — 그 문서를 경로로 읽던 검사가 나뉜 파일을 못 읽으면 답이 줄었다는 것이 드러난다
  · SR-163 — 나누기 전 그 문서를 근거로 건 문서가 나뉜 파일 전부를 근거로 갖는가

🔴 짝으로 둔다 — «빠뜨리면 짚는다» 만 두면 무엇이든 짚는 도구도 초록이다.
🔴 끝까지 도는 시험은 엔진을 흉내 내지 않는다 — 실제 문서 검사기 · 사슬 집계 · 신선도 검사기를 부른다.
   엔진이 바뀌어 이 도구가 깨지면 여기서 실패해야 한다(`SDD_Top` §3 접점 5).
"""
from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import helpers

sys.path.insert(0, str(helpers.REPO / "skills" / "doc-split" / "scripts"))
import split_verify as V  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
import message_assert as MA  # noqa: E402

HAVE_GIT = shutil.which("git") is not None


def lines(text: str):
    return V.body_lines(text)


ORIGINAL = """---
type: reference
updated: 2026-10-29
status: draft
---

# 큰 문서

| 항목 | 내용 |
|---|---|
| **목적** | 시험 |

## 1. 첫째 절

첫째 절 문장 하나다 — [근거](../Guide/x.md)<!--r123456789012--> 를 본다.
같은 줄이 두 번 있다.
같은 줄이 두 번 있다.

## 2. 둘째 절

둘째 절 문장 — 이 줄을 경로로 읽는 시험이 있다.
마지막 문장은 낱말 다섯 개로 되어 있다.
"""


class TextCompare(unittest.TestCase):
    """SR-161 — 문장."""

    def split(self, a: str, b: str) -> list:
        head = "---\ntype: reference\nentrypoint: directory\n---\n\n# 큰 문서\n\n| 절 | 파일 |\n|---|---|\n| §1 | 010 |\n"
        return lines(head) + lines(a) + lines(b)

    def parts(self):
        body = ORIGINAL.split("## 1. 첫째 절")[1]
        one, two = body.split("## 2. 둘째 절")
        return ("# 큰 문서\n\n| 항목 | 내용 |\n|---|---|\n| **목적** | 시험 |\n\n## 1. 첫째 절" + one,
                "## 2. 둘째 절" + two)

    def test_faithful_split_is_silent(self):
        a, b = self.parts()
        missing, changed = V.compare_text(lines(ORIGINAL), self.split(a, b))
        self.assertEqual(([], []), (missing, changed))

    def test_deleted_line_and_changed_word_are_flagged(self):
        a, b = self.parts()
        b = b.replace("둘째 절 문장 — 이 줄을 경로로 읽는 시험이 있다.\n", "")
        b = b.replace("낱말 다섯 개로", "낱말 여섯 개로")
        missing, changed = V.compare_text(lines(ORIGINAL), self.split(a, b))
        self.assertEqual(["둘째 절 문장 — 이 줄을 경로로 읽는 시험이 있다."], [m[1] for m in missing])
        self.assertEqual(1, len(changed))
        self.assertEqual((["다섯"], ["여섯"]), (changed[0][3], changed[0][4]))

    def test_duplicate_lines_are_counted(self):
        a, b = self.parts()
        a = a.replace("같은 줄이 두 번 있다.\n", "", 1)
        missing, _ = V.compare_text(lines(ORIGINAL), self.split(a, b))
        self.assertEqual(["같은 줄이 두 번 있다."], [m[1] for m in missing])

    def test_alias_and_link_depth_are_not_differences(self):
        """참조 맞추기가 별명과 경로를 다시 쓴다 — 열쇠가 같으면 같은 줄이다."""
        before = lines("[근거](../Guide/x.md)<!--r123456789012--> 와 [표](../y.md) 를 본다.\n")
        after = lines("[다른 별명](../../Guide/x.md)<!--r123456789012--> 와 [표](../../y.md) 를 본다.\n")
        self.assertEqual(([], []), V.compare_text(before, after))

    def test_frontmatter_and_table_rules_are_not_compared(self):
        got = [raw for _, raw, _ in lines("---\ntype: x\n---\n\n| a |\n|:-:|\n---\n본문\n")]
        self.assertEqual(["| a |", "본문"], got)


class CheckAnswers(unittest.TestCase):
    """SR-162 — 검사의 답."""

    NAMES = V.split_names(["documents/big.md", "documents/big/010_a.md"])

    def test_moved_finding_is_not_a_difference(self):
        b = [{"code": "W5", "path": "documents/big.md", "line": 3, "message": "documents/big.md 의 볼드"}]
        a = [{"code": "W5", "path": "documents/big/010_a.md", "line": 9, "message": "big/010_a.md 의 볼드"}]
        more, less = V.compare_counter(V.finding_keys(b, self.NAMES), V.finding_keys(a, self.NAMES))
        self.assertEqual(([], []), (more, less))

    def test_vanished_answer_is_reported(self):
        b = [{"code": "D25", "path": "documents/big.md", "line": 1, "message": "SR-02 를 받는 아래가 없다"}]
        more, less = V.compare_counter(V.finding_keys(b, self.NAMES), V.finding_keys([], self.NAMES))
        self.assertEqual([], more)
        self.assertEqual(1, len(less))

    def test_lost_chain_item_is_reported(self):
        before = {"items": {"SyRS": ["SR-01", "SR-02"]}, "taken": {}}
        after = {"items": {"SyRS": ["SR-01"]}, "taken": {}}
        self.assertEqual([("items", "SyRS", MA.rendered("split_verify.chain_gone", "ko"), ["SR-02"])], V.compare_chain(before, after))
        self.assertEqual([], V.compare_chain(before, before))


class SourceContinuity(unittest.TestCase):
    """SR-163 — 근거 이음."""

    RELS = ["documents/big.md", "documents/big/010_a.md"]

    def test_entry_citer_is_covered_by_the_sibling_folder(self):
        before = {"documents/user.md": ["documents/big.md"]}
        after = {"documents/user.md": ["documents/big.md", "documents/big/"]}
        self.assertEqual([], V.broken_citers(before, after, "documents/big.md", self.RELS))

    def test_citer_left_on_the_entry_only_is_broken(self):
        rels = ["documents/big/README.md", "documents/big/010_a.md"]
        before = {"documents/user.md": ["documents/big.md"]}
        after = {"documents/user.md": ["documents/big/README.md"]}
        got = V.broken_citers(before, after, "documents/big.md", rels)
        self.assertEqual([("documents/user.md", ["documents/big/010_a.md"])], got)

    def test_sibling_citer_misses_only_the_new_file(self):
        """번호 형제 파일 꼴(Q-508) — 나뉜 집합이 «원래 파일과 새 파일» 이면 다른 형제는 근거 밖으로 안 나온다."""
        rels = ["documents/spec/050_a.md", "documents/spec/053_b.md"]
        before = {"documents/user.md": ["documents/spec/050_a.md"]}
        got = V.broken_citers(before, before, "documents/spec/050_a.md", rels)
        self.assertEqual([("documents/user.md", ["documents/spec/053_b.md"])], got)

    def test_pointer_count_marks_but_does_not_drop(self):
        anchors = [{"num": "111111111111", "file": "spec/053_b.md"},
                   {"num": "222222222222", "file": "spec/050_a.md"}]
        refs = [{"num": "222222222222", "file": "user.md"},
                {"num": "111111111111", "file": "other.md"}]
        self.assertEqual([0], V.pointer_counts("documents/user.md", ["documents/spec/053_b.md"], anchors, refs))
        refs.append({"num": "111111111111", "file": "user.md"})
        self.assertEqual([1], V.pointer_counts("documents/user.md", ["documents/spec/053_b.md"], anchors, refs))


class SiblingSet(unittest.TestCase):
    """번호 형제 파일 꼴의 나뉜 집합 — `--parts` · 형제 꼴 알림(Q-508)."""

    def setUp(self):
        self._td = tempfile.TemporaryDirectory()
        self.root = Path(self._td.name)
        self.spec = self.root / "documents" / "spec"
        self.spec.mkdir(parents=True)
        for n in ("README.md", "050_a.md", "051_other.md", "053_b.md"):
            (self.spec / n).write_text("x\n", encoding="utf-8")

    def tearDown(self):
        self._td.cleanup()

    def test_parts_set_is_entry_and_parts_only(self):
        got = V.parts_set(self.root, self.spec / "050_a.md", ["documents/spec/053_b.md"])
        self.assertEqual([self.spec / "050_a.md", (self.spec / "053_b.md").resolve()], got)

    def test_missing_part_is_an_argument_error(self):
        with self.assertRaises(V.Fail):
            V.parts_set(self.root, self.spec / "050_a.md", ["documents/spec/054_none.md"])

    def test_readme_entry_with_a_surviving_sibling_looks_sibling(self):
        self.assertTrue(V.looks_sibling(self.root, (self.spec / "README.md").resolve(), "documents/spec/050_a.md"))

    def test_folder_form_does_not_look_sibling(self):
        """폴더 꼴 — 원래 파일이 사라졌다(`X.md` → `X/README.md`)."""
        self.assertFalse(V.looks_sibling(self.root, (self.spec / "README.md").resolve(), "documents/spec.md"))
        self.assertFalse(V.looks_sibling(self.root, (self.spec / "050_a.md").resolve(), "documents/spec/050_a.md"))


def _git(root: Path, *args: str) -> None:
    subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True)


READS_BY_PATH = '''from pathlib import Path


def test_second_section_is_in_the_document():
    text = Path(__file__).resolve().parent.parent.joinpath("documents", "big.md").read_text(encoding="utf-8")
    assert "둘째 절 문장" in text
'''

READS_ALL = '''from pathlib import Path


def test_second_section_is_somewhere():
    docs = Path(__file__).resolve().parent.parent / "documents"
    assert any("둘째 절 문장" in p.read_text(encoding="utf-8") for p in docs.rglob("*.md"))
'''


@unittest.skipUnless(HAVE_GIT, "git 이 없다 — 나누기 전 상태는 git 이 갖는다")
class EndToEnd(unittest.TestCase):
    """실제 엔진으로 끝까지 — 진입 파일 경로를 지키는 꼴(짝 폴더)로 나눈다."""

    def make(self, test_body: str) -> Path:
        root = Path(self._td.name)
        d = root / "documents"
        d.mkdir()
        (root / "tests").mkdir()
        (d / "big.md").write_bytes(ORIGINAL.encode("utf-8"))
        (d / "user.md").write_bytes("---\ntype: reference\nupdated: 2026-10-29\nstatus: draft\n"
                                    "source:\n  - documents/big.md\n---\n\n# 쓰는 문서\n".encode("utf-8"))
        (root / "tests" / "test_reads.py").write_bytes(test_body.encode("utf-8"))
        _git(root, "init", "-q")
        _git(root, "config", "user.email", "t@example.com")
        _git(root, "config", "user.name", "t")
        _git(root, "config", "core.autocrlf", "true")   # 🔴 어느 장치에서나 «CRLF 로 펼치는» 자리를 만든다
        _git(root, "add", "-A")
        _git(root, "commit", "-qm", "base")
        return root

    def split(self, root: Path, drop: str = "", swap: tuple[str, str] = ("", "")) -> None:
        body = ORIGINAL.split("## 1. 첫째 절")[1]
        one, two = body.split("## 2. 둘째 절")
        if drop:
            two = two.replace(drop, "")
        if swap[0]:
            two = two.replace(*swap)
        fm = "---\ntype: reference\nupdated: 2026-10-29\nstatus: draft\n---\n\n"
        d = root / "documents"
        (d / "big").mkdir()
        (d / "big.md").write_bytes(("---\ntype: reference\nupdated: 2026-10-29\nstatus: draft\n"
                                    "entrypoint: directory\n---\n\n# 큰 문서\n\n| 항목 | 내용 |\n|---|---|\n"
                                    "| **목적** | 시험 |\n\n| 절 | 파일 |\n|---|---|\n"
                                    "| §1 | [010](big/010_a.md) |\n| §2 | [020](big/020_b.md) |\n").encode("utf-8"))
        (d / "big" / "010_a.md").write_bytes((fm + "## 1. 첫째 절" + one.replace("../Guide", "../../Guide")).encode("utf-8"))
        (d / "big" / "020_b.md").write_bytes((fm + "## 2. 둘째 절" + two).encode("utf-8"))

    def run_tool(self, root: Path, engine: bool = True) -> tuple[int, str]:
        cmd = [sys.executable, "-X", "utf8", V.__file__, "--root", str(root), "--entry", "documents/big.md"]
        if engine:
            cmd += ["--engine", str(helpers.REPO / "scripts")]
        p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        return p.returncode, p.stdout + p.stderr

    def setUp(self):
        self._td = tempfile.TemporaryDirectory()

    def tearDown(self):
        self._td.cleanup()

    def test_faithful_split_keeps_text_and_sources(self):
        root = self.make(READS_ALL)
        self.split(root)
        rc, out = self.run_tool(root)
        self.assertIn(MA.rendered("split_verify.text_head", "ko", missing=0, changed=0), out, out)
        self.assertIn(MA.message_parts("split_verify.check_head", "ko")[1] + " 0", out, out)   # 나누기 전 트리의 줄끝 · 링크 깊이가 거짓 차이를 내지 않는다
        self.assertIn(MA.rendered("split_verify.source_head", "ko", count=0), out, out)
        self.assertIn(MA.rendered("split_verify.tests_new_fail", "ko", count=0).strip(), out, out)
        self.assertNotEqual(2, rc, out)

    def test_dropped_line_and_changed_word_are_flagged(self):
        root = self.make(READS_ALL)
        self.split(root, drop="마지막 문장은 낱말 다섯 개로 되어 있다.\n",
                   swap=("이 줄을 경로로", "이 줄을 길로"))
        rc, out = self.run_tool(root)
        self.assertEqual(1, rc, out)
        self.assertIn(MA.rendered("split_verify.text_head", "ko", missing=1, changed=1), out, out)
        self.assertIn(MA.rendered("split_verify.changed_line", "ko", line='', text='', gone='경로로', added='길로').split("\n")[1].strip(), out, out)

    def test_check_reading_the_old_path_loses_its_answer(self):
        """SR-162 검증 칸 — 그 문서를 경로로 읽던 검사가 나뉜 파일을 못 읽으면 드러난다."""
        root = self.make(READS_BY_PATH)
        self.split(root)
        rc, out = self.run_tool(root)
        self.assertEqual(1, rc, out)
        self.assertIn(MA.rendered("split_verify.tests_new_fail", "ko", count=1).strip(), out, out)
        self.assertIn("test_second_section_is_in_the_document", out, out)

    def test_engine_is_found_without_the_argument(self):
        root = self.make(READS_ALL)
        self.split(root)
        rc, out = self.run_tool(root, engine=False)
        self.assertNotEqual(2, rc, out)

    def test_worktree_is_removed_after_the_run(self):
        root = self.make(READS_ALL)
        self.split(root)
        self.run_tool(root)
        p = subprocess.run(["git", "-C", str(root), "worktree", "list"], capture_output=True, text=True)
        self.assertEqual(1, len([x for x in p.stdout.splitlines() if x.strip()]), p.stdout)


@unittest.skipUnless(HAVE_GIT, "git 이 없다 — 나누기 전 상태는 git 이 갖는다")
class SiblingEndToEnd(unittest.TestCase):
    """실제 엔진으로 끝까지 — 번호 형제 파일 꼴(원래 파일이 남고 같은 폴더에 새 형제를 뗀다 · Q-508)."""

    FM = "---\ntype: reference\nupdated: 2026-11-20\nstatus: draft\n---\n\n"

    def setUp(self):
        self._td = tempfile.TemporaryDirectory()
        root = self.root = Path(self._td.name)
        spec = root / "documents" / "spec"
        spec.mkdir(parents=True)
        (root / "tests").mkdir()
        (spec / "README.md").write_bytes((self.FM + "# 규격\n\n| 파일 | 절 |\n|---|---|\n"
                                          "| [050](050_a.md) | §1 · §2 |\n").encode("utf-8"))
        (spec / "050_a.md").write_bytes(ORIGINAL.encode("utf-8"))
        (spec / "051_other.md").write_bytes((self.FM + "# 다른 형제\n\n나누기와 무관하다.\n").encode("utf-8"))
        (root / "documents" / "user.md").write_bytes(
            "---\ntype: reference\nupdated: 2026-11-20\nstatus: draft\n"
            "source:\n  - documents/spec/050_a.md\n---\n\n# 쓰는 문서\n".encode("utf-8"))
        (root / "tests" / "test_reads.py").write_bytes(READS_ALL.encode("utf-8"))
        _git(root, "init", "-q")
        _git(root, "config", "user.email", "t@example.com")
        _git(root, "config", "user.name", "t")
        _git(root, "add", "-A")
        _git(root, "commit", "-qm", "base")
        # 둘째 절을 새 형제 053 으로 뗀다 — 원래 파일은 그 자리에 남는다 · 지도도 함께 고친다
        head, two = ORIGINAL.split("## 2. 둘째 절")
        (spec / "050_a.md").write_bytes(head.encode("utf-8"))
        (spec / "053_b.md").write_bytes((self.FM + "## 2. 둘째 절" + two).encode("utf-8"))
        (spec / "README.md").write_bytes((self.FM + "# 규격\n\n| 파일 | 절 |\n|---|---|\n"
                                          "| [050](050_a.md) | §1 |\n| [053](053_b.md) | §2 |\n").encode("utf-8"))

    def tearDown(self):
        self._td.cleanup()

    def run_tool(self, *args: str) -> tuple[int, str]:
        cmd = [sys.executable, "-X", "utf8", V.__file__, "--root", str(self.root),
               "--engine", str(helpers.REPO / "scripts"), *args]
        p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        return p.returncode, p.stdout + p.stderr

    def test_parts_narrow_the_set_to_original_and_new_file(self):
        rc, out = self.run_tool("--entry", "documents/spec/050_a.md", "--parts", "documents/spec/053_b.md")
        self.assertIn(MA.message_parts("split_verify.head", "ko")[-2] + " 1" + MA.message_parts("split_verify.head", "ko")[-1], out, out)
        self.assertIn(MA.rendered("split_verify.text_head", "ko", missing=0, changed=0), out, out)
        self.assertNotIn(MA.message_parts("split_verify.outside_changes", "ko")[0], out, out)      # 지도(README.md)는 나누기 밖으로 세지 않는다
        self.assertIn(MA.rendered("split_verify.source_head", "ko", count=1), out, out)
        self.assertIn(MA.rendered("split_verify.pointers", "ko", file='053_b.md', count=0), out, out)      # 끊긴 문서를 지우지 않고 표지만 단다
        self.assertNotIn("051_other.md", out, out)         # 무관한 형제는 나뉜 집합이 아니다
        self.assertNotIn(MA.rendered("split_verify.pointers", "ko", file='README.md', count='').rstrip(")").rstrip(), out, out)      # 지도는 근거 이음 집합이 아니다
        self.assertEqual(1, rc, out)

    def test_readme_entry_without_parts_warns_and_keeps_old_behaviour(self):
        rc, out = self.run_tool("--entry", "documents/spec/README.md", "--original", "documents/spec/050_a.md")
        self.assertIn(MA.rendered("split_verify.looks_sibling", "ko"), out, out)
        self.assertIn("051_other.md", out, out)            # 동작은 그대로 — 폴더 전체가 나뉜 집합이다
        self.assertNotEqual(2, rc, out)

    def test_parts_with_a_different_original_is_refused(self):
        rc, out = self.run_tool("--entry", "documents/spec/README.md", "--original", "documents/spec/050_a.md",
                                "--parts", "documents/spec/053_b.md")
        self.assertEqual(2, rc, out)


if __name__ == "__main__":
    unittest.main()
