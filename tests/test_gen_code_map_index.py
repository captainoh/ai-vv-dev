# -*- coding: utf-8 -*-
"""박제 지도 색인 — 낡음을 «센다» · 지도는 고치지 않는다 · 씨앗 · 멱등 · 알 수 없음.

설계: `SDD_DS` §3.30 (`DD-DS-33`) · 요구: `SR-185`
  documents/SDD/040_SDD_documentation_system/036_code_map_undecided.md

🔴 «지어낸 표본» 으로 잰다 — 이 저장소에는 아직 박제 지도가 없다(2026-11-04).
   요구 `SR-185` 의 검증 문장을 그대로 시험으로 옮겼다.
"""

from __future__ import annotations

import contextlib
import io
import shutil
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import helpers  # noqa: F401 — scripts/ 를 sys.path 에 넣는다
import gen_code_map_index as G
import message_assert as MA  # noqa: E402

SEED = "# 박제 지도 색인\n\n| 항목 | 내용 |\n|---|---|\n| **성격** | 생성물 |\n\n"
MAP = """---
type: analysis
updated: {date}
status: reviewed
basis_commit: {basis}
covers:
{covers}
---

# {topic} — 코드 읽기 지도 ({date} 스냅샷)

본문.
"""


def _git(root: Path, *args: str) -> str:
    out = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, check=True)
    return out.stdout.strip()


class Base(unittest.TestCase):

    @contextlib.contextmanager
    def repo(self, seed: bool = True):
        with TemporaryDirectory() as td:
            root = Path(td)
            (root / "lib").mkdir()
            for name in ("a.dart", "b.dart", "c.dart"):
                (root / "lib" / name).write_bytes(b"v1\n")
            cm = root / "documents" / "Analysis" / "code_map"
            (cm / "030_config").mkdir(parents=True)
            if seed:
                (cm / "README.md").write_bytes(SEED.encode("utf-8"))
            _git(root, "init", "-q")
            _git(root, "config", "user.email", "t@t")
            _git(root, "config", "user.name", "t")
            _git(root, "add", "-A")
            _git(root, "commit", "-qm", "code")
            yield root

    def write_map(self, root: Path, topic: str, date: str, basis: str, covers: list[str]) -> Path:
        p = root / "documents" / "Analysis" / "code_map" / "030_config" / f"{topic}_{date}.md"
        body = MAP.format(topic=topic, date=date, basis=basis,
                          covers="\n".join(f"  - {c}" for c in covers))
        p.write_bytes(body.encode("utf-8"))
        return p

    def run_gen(self, root: Path, check: bool = False) -> tuple[int, str]:
        argv = ["gen_code_map_index.py", "--root", str(root)] + (["--check"] if check else [])
        buf, err = io.StringIO(), io.StringIO()
        old, sys.argv = sys.argv, argv
        try:
            with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(err):
                rc = G.main()
        finally:
            sys.argv = old
        return rc, buf.getvalue() + err.getvalue()

    def index(self, root: Path) -> str:
        return (root / "documents" / "Analysis" / "code_map" / "README.md").read_text(encoding="utf-8")


class Staleness(Base):

    def test_counts_changed_covered_file_only_for_that_map(self):
        """SR-185 검증 — 한 지도가 읽은 파일 하나를 고치면 그 지도는 1, 다른 지도는 0."""
        with self.repo() as root:
            head = _git(root, "rev-parse", "HEAD")
            a = self.write_map(root, "flow_launch", "2026-11-02", head, ["lib/a.dart"])
            b = self.write_map(root, "option_instance", "2026-11-02", head, ["lib/b.dart"])
            before = (a.read_bytes(), b.read_bytes())
            (root / "lib" / "a.dart").write_bytes(b"v2\n")
            _git(root, "add", "-A")
            _git(root, "commit", "-qm", "change a")
            rc, _ = self.run_gen(root)
            self.assertEqual(rc, 0)
            idx = self.index(root)
            self.assertIn("[flow_launch](030_config/flow_launch_2026-11-02.md) | 2026-11-02 | 0 | "
                          f"`{head[:8]}` | 1 |", idx)
            self.assertIn("[option_instance](030_config/option_instance_2026-11-02.md) | 2026-11-02 | 0 | "
                          f"`{head[:8]}` | 0 |", idx)
            self.assertEqual((a.read_bytes(), b.read_bytes()), before, "지도는 고치지 않는다")

    def test_folder_in_covers_counts_files_under_it(self):
        with self.repo() as root:
            head = _git(root, "rev-parse", "HEAD")
            self.write_map(root, "flow", "2026-11-02", head, ["lib/"])
            for n in ("a.dart", "c.dart"):
                (root / "lib" / n).write_bytes(b"v2\n")
            _git(root, "add", "-A")
            _git(root, "commit", "-qm", "change")
            self.run_gen(root)
            self.assertIn(f"`{head[:8]}` | 2 |", self.index(root))

    def test_unknown_basis_is_not_zero(self):
        """기준 커밋을 이력에서 못 찾으면 «알 수 없음» — 0 은 «지금 코드와 같다» 로 읽힌다."""
        with self.repo() as root:
            self.write_map(root, "flow", "2026-11-02", "deadbeef", ["lib/a.dart"])
            self.run_gen(root)
            self.assertIn("| `deadbeef` | 알 수 없음 |", self.index(root))

    def test_latest_version_and_previous_count(self):
        with self.repo() as root:
            head = _git(root, "rev-parse", "HEAD")
            self.write_map(root, "flow", "2026-11-02", head, ["lib/a.dart"])
            self.write_map(root, "flow", "2027-01-15", head, ["lib/a.dart"])
            self.run_gen(root)
            idx = self.index(root)
            self.assertIn("[flow](030_config/flow_2027-01-15.md) | 2027-01-15 | 1 |", idx)
            self.assertNotIn("flow_2026-11-02.md)", idx)


class Uncommitted(Base):
    """2026-11-04 시범 사례 C10 — 미커밋 변경도 센다 · 근거 파일과 색인을 한 커밋에(`DD-DS-33`)."""

    def test_counts_uncommitted_change(self):
        with self.repo() as root:
            head = _git(root, "rev-parse", "HEAD")
            self.write_map(root, "flow", "2026-11-02", head, ["lib/a.dart"])
            (root / "lib" / "a.dart").write_bytes(b"v2\n")
            self.run_gen(root)
            self.assertIn(f"`{head[:8]}` | 1 |", self.index(root))

    def test_counts_untracked_new_file_under_covered_folder(self):
        with self.repo() as root:
            head = _git(root, "rev-parse", "HEAD")
            self.write_map(root, "flow", "2026-11-02", head, ["lib/"])
            (root / "lib" / "d.dart").write_bytes(b"new\n")
            self.run_gen(root)
            self.assertIn(f"`{head[:8]}` | 1 |", self.index(root))

    def test_index_committed_with_the_change_stays_fresh(self):
        """근거 파일을 처음 고친 변경과 색인을 한 커밋에 담으면 그 커밋 뒤 대조가 통과한다."""
        with self.repo() as root:
            head = _git(root, "rev-parse", "HEAD")
            self.write_map(root, "flow", "2026-11-02", head, ["lib/a.dart"])
            self.run_gen(root)
            _git(root, "add", "-A")
            _git(root, "commit", "-qm", "map and index")
            (root / "lib" / "a.dart").write_bytes(b"v2\n")
            self.run_gen(root)
            _git(root, "add", "-A")
            _git(root, "commit", "-qm", "change a with index")
            rc, out = self.run_gen(root, check=True)
            self.assertEqual(rc, 0, out)
            self.assertIn(f"`{head[:8]}` | 1 |", self.index(root))


class Seed(Base):

    def test_tail_after_table_is_kept(self):
        """2026-11-04 시범 사례 C9 — 씨앗의 변경이력 · 용어 요약표는 표 아래에 남는다."""
        tail = "## 변경이력\n\n- **2026-11-04** — 씨앗.\n\n## 용어 요약표\n\n| 용어 | 쉬운 설명 |\n|---|---|\n| 색인 | 표 |\n"
        with self.repo() as root:
            (root / "documents/Analysis/code_map/README.md").write_bytes((SEED + tail).encode("utf-8"))
            self.write_map(root, "flow", "2026-11-02", "deadbeef", ["lib/a.dart"])
            self.run_gen(root)
            first = self.index(root)
            self.assertTrue(first.startswith(SEED + G.TABLE_HEAD), first)
            self.assertTrue(first.endswith("\n\n" + tail), first)
            self.write_map(root, "other", "2026-11-03", "deadbeef", ["lib/b.dart"])
            self.run_gen(root)
            second = self.index(root)
            self.assertIn("[other]", second)
            self.assertTrue(second.endswith("\n\n" + tail), second)
            rc, _ = self.run_gen(root, check=True)
            self.assertEqual(rc, 0)

    def test_no_seed_no_file(self):
        """씨앗(`code_map/README.md`)이 없는 루트에서는 색인을 만들지 않는다."""
        with self.repo(seed=False) as root:
            self.write_map(root, "flow", "2026-11-02", "deadbeef", ["lib/a.dart"])
            rc, out = self.run_gen(root)
            self.assertEqual(rc, 0)
            self.assertFalse((root / "documents/Analysis/code_map/README.md").exists())
            self.assertTrue(MA.has_parts(out, "gen_code_map.no_target"), out)

    def test_head_is_kept(self):
        """머리글 보존형 — 표 위는 사람이 쓴다."""
        with self.repo() as root:
            self.write_map(root, "flow", "2026-11-02", "deadbeef", ["lib/a.dart"])
            self.run_gen(root)
            self.assertTrue(self.index(root).startswith(SEED))

    def test_odd_name_is_skipped_and_reported(self):
        with self.repo() as root:
            p = root / "documents/Analysis/code_map/030_config/notes.md"
            p.write_bytes(b"# x\n")
            _, out = self.run_gen(root)
            self.assertIn("030_config/notes.md", out)
            self.assertNotIn("notes", self.index(root).split(G.TABLE_HEAD)[1])


class Idempotent(Base):

    def test_same_input_same_bytes_and_check(self):
        with self.repo() as root:
            head = _git(root, "rev-parse", "HEAD")
            self.write_map(root, "flow", "2026-11-02", head, ["lib/a.dart"])
            self.run_gen(root)
            first = (root / "documents/Analysis/code_map/README.md").read_bytes()
            rc, _ = self.run_gen(root)
            self.assertEqual(rc, 0)
            self.assertEqual((root / "documents/Analysis/code_map/README.md").read_bytes(), first)
            rc, _ = self.run_gen(root, check=True)
            self.assertEqual(rc, 0)

    def test_check_fails_when_code_moves(self):
        with self.repo() as root:
            head = _git(root, "rev-parse", "HEAD")
            self.write_map(root, "flow", "2026-11-02", head, ["lib/a.dart"])
            self.run_gen(root)
            (root / "lib" / "a.dart").write_bytes(b"v2\n")
            _git(root, "add", "-A")
            _git(root, "commit", "-qm", "change a")
            rc, out = self.run_gen(root, check=True)
            self.assertEqual(rc, 1)
            self.assertTrue(MA.has_parts(out, "gen_code_map.stale"), out)


class ModuleRoot(Base):
    """2026-11-05 `triangle_game` 측정 — 수는 품은 쪽이 세어 커밋하고, 단독 저장소는 그 기준 커밋을 모른다."""

    @contextlib.contextmanager
    def both(self):
        """`(품은 저장소의 module 루트, 단독 저장소)` — 같은 파일 · 이력은 따로(subtree split 처럼)."""
        with TemporaryDirectory() as td:
            parent, alone = Path(td) / "parent", Path(td) / "alone"
            root = parent / "backend"
            (root / "lib").mkdir(parents=True)
            (root / "lib" / "a.dart").write_bytes(b"v1\n")
            (root / "lib" / "b.dart").write_bytes(b"v1\n")
            cm = root / "documents" / "Analysis" / "code_map"
            (cm / "030_config").mkdir(parents=True)
            (cm / "README.md").write_bytes(SEED.encode("utf-8"))
            self._init(parent)
            basis = _git(parent, "rev-parse", "HEAD")
            self.write_map(root, "flow", "2026-11-02", basis, ["lib/a.dart"])
            self.run_gen(root)
            _git(parent, "add", "-A")
            _git(parent, "commit", "-qm", "map and index")
            shutil.copytree(root, alone)
            self._init(alone)
            yield root, alone, basis

    def _init(self, repo: Path) -> None:
        _git(repo, "init", "-q")
        _git(repo, "config", "user.email", "t@t")
        _git(repo, "config", "user.name", "t")
        _git(repo, "add", "-A")
        _git(repo, "commit", "-qm", "code")

    def readme(self, root: Path) -> Path:
        return root / "documents" / "Analysis" / "code_map" / "README.md"

    def test_alone_check_passes_on_count_from_parent(self):
        """고치기 전에는 여기서 exit 1 이었다 — 단독이 세면 «알 수 없음» 이라 품은 쪽의 0 과 어긋났다."""
        with self.both() as (_, alone, basis):
            self.assertIn(f"`{basis[:8]}` | 0 |", self.index(alone))
            rc, out = self.run_gen(alone, check=True)
            self.assertEqual(rc, 0, out)
            self.assertTrue(MA.has_parts(out, "gen_code_map.keep_count"), out)
            self.assertIn("030_config/flow_2026-11-02.md", out)

    def test_alone_run_does_not_touch_the_file(self):
        """`--check` 없이 돌려도 품은 쪽이 센 수를 덮어쓰지 않는다 — 생성기 차례가 단독에도 돈다."""
        with self.both() as (_, alone, _basis):
            before = self.readme(alone).read_bytes()
            rc, _ = self.run_gen(alone)
            self.assertEqual(rc, 0)
            self.assertEqual(self.readme(alone).read_bytes(), before)
            self.assertEqual(_git(alone, "status", "--short"), "")

    def test_parent_still_rings_when_count_moves(self):
        """음성 — 품은 쪽은 기준 커밋을 알아 다시 센다. 수가 달라지면 운다."""
        with self.both() as (root, _, basis):
            (root / "lib" / "a.dart").write_bytes(b"v2\n")
            rc, out = self.run_gen(root, check=True)
            self.assertEqual(rc, 1, out)
            self.assertTrue(MA.has_parts(out, "gen_code_map.stale"), out)
            self.run_gen(root)
            self.assertIn(f"`{basis[:8]}` | 1 |", self.index(root))

    def test_parent_rings_on_unknown_written_by_alone(self):
        """옛 생성기가 단독에서 쓴 «알 수 없음» 이 돌아오면 품은 쪽이 울고 다시 센다."""
        with self.both() as (root, _, basis):
            p = self.readme(root)
            p.write_bytes(p.read_bytes().replace(f"`{basis[:8]}` | 0 |".encode(),
                                                 f"`{basis[:8]}` | {G.UNKNOWN} |".encode()))
            rc, out = self.run_gen(root, check=True)
            self.assertEqual(rc, 1, out)

    def test_parent_rings_on_hand_edited_count(self):
        """단독은 수를 재지 못한다 — 손댄 수는 품은 쪽으로 돌아왔을 때 운다."""
        with self.both() as (root, _, basis):
            p = self.readme(root)
            p.write_bytes(p.read_bytes().replace(f"`{basis[:8]}` | 0 |".encode(),
                                                 f"`{basis[:8]}` | 9 |".encode()))
            rc, out = self.run_gen(root, check=True)
            self.assertEqual(rc, 1, out)

    def test_alone_new_row_is_unknown_not_zero(self):
        """새 행에는 둘 수가 없다 — «알 수 없음» 이고, 그 행을 짓기 전의 대조는 운다."""
        with self.both() as (_, alone, basis):
            self.write_map(alone, "other", "2026-11-03", basis, ["lib/b.dart"])
            rc, out = self.run_gen(alone, check=True)
            self.assertEqual(rc, 1, out)
            self.run_gen(alone)
            idx = self.index(alone)
            self.assertIn(f"[other](030_config/other_2026-11-03.md) | 2026-11-03 | 0 | `{basis[:8]}` | {G.UNKNOWN} |", idx)
            self.assertIn(f"[flow](030_config/flow_2026-11-02.md) | 2026-11-02 | 0 | `{basis[:8]}` | 0 |", idx)

    def test_alone_changed_basis_is_not_kept(self):
        """기준 커밋 칸이 달라지면 다른 행이다 — 옛 수를 물려받지 않는다."""
        with self.both() as (_, alone, _basis):
            self.write_map(alone, "flow", "2026-11-02", "deadbeef", ["lib/a.dart"])
            self.run_gen(alone)
            self.assertIn(f"`deadbeef` | {G.UNKNOWN} |", self.index(alone))

    def test_alone_empty_covers_is_not_kept(self):
        """«세지 못한다» 의 까닭이 기준 커밋이 아니면 둘 근거가 없다 — `covers` 를 비우면 운다."""
        with self.both() as (_, alone, basis):
            self.write_map(alone, "flow", "2026-11-02", basis, [])
            rc, out = self.run_gen(alone, check=True)
            self.assertEqual(rc, 1, out)
            self.run_gen(alone)
            self.assertIn(f"`{basis[:8]}` | {G.UNKNOWN} |", self.index(alone))

    def test_alone_known_row_in_same_table_still_rings(self):
        """둘 수 있는 것은 모르는 행뿐이다 — 단독이 아는 기준 커밋의 행은 한 표 안에서도 운다."""
        with self.both() as (_, alone, _basis):
            head = _git(alone, "rev-parse", "HEAD")
            self.write_map(alone, "own", "2026-11-03", head, ["lib/b.dart"])
            self.run_gen(alone)
            _git(alone, "add", "-A")
            _git(alone, "commit", "-qm", "own map")
            (alone / "lib" / "b.dart").write_bytes(b"v2\n")
            rc, out = self.run_gen(alone, check=True)
            self.assertEqual(rc, 1, out)
            self.run_gen(alone)
            idx = self.index(alone)
            self.assertIn(f"`{head[:8]}` | 1 |", idx)
            self.assertIn("[flow](030_config/flow_2026-11-02.md) | 2026-11-02 | 0 |", idx)

    def test_written_unknown_stays_unknown_alone(self):
        """적힌 «알 수 없음» 은 수가 아니다 — 그대로 «알 수 없음» 이고 표가 흔들리지 않는다."""
        with self.both() as (_, alone, basis):
            p = self.readme(alone)
            p.write_bytes(p.read_bytes().replace(f"`{basis[:8]}` | 0 |".encode(),
                                                 f"`{basis[:8]}` | {G.UNKNOWN} |".encode()))
            rc, out = self.run_gen(alone, check=True)
            self.assertEqual(rc, 0, out)
            self.assertNotIn(MA.message_head("gen_code_map.keep_count"), out)


class EnRoot(Base):
    """문서 언어가 en 인 루트 — 표 머리 · «알 수 없음» 을 en 으로 쓰고, 다시 찾을 때는 두 꼴을 다 받는다(Q-593)."""

    def setUp(self):
        self.addCleanup(G.SW.bind, G.SW.BASE_LANGUAGE)       # 묶인 언어를 다음 시험에 흘리지 않는다

    def en(self, root: Path) -> None:
        (root / ".doccheck.json").write_text('{"doc_language": "en"}\n', encoding="utf-8")

    def test_writes_head_and_unknown_in_doc_language(self):
        with self.repo() as root:
            self.en(root)
            self.write_map(root, "flow", "2026-11-02", "deadbeef", ["lib/a.dart"])
            self.assertEqual(self.run_gen(root)[0], 0)
            idx = self.index(root)
            self.assertIn(G.table_head("en"), idx)
            self.assertNotIn(G.TABLE_HEAD, idx)
            self.assertIn("| `deadbeef` | unknown |", idx)
            self.assertEqual(self.run_gen(root, check=True)[0], 0)

    def test_old_korean_table_is_replaced_not_doubled(self):
        """한국어 머리로 적힌 옛 표를 en 루트가 다시 찾아 갈아 낀다 — 표가 두 벌이 되지 않는다."""
        with self.repo() as root:
            self.write_map(root, "flow", "2026-11-02", _git(root, "rev-parse", "HEAD"), ["lib/a.dart"])
            self.assertEqual(self.run_gen(root)[0], 0)          # 한국어 루트로 먼저 쓴다
            self.assertIn(G.TABLE_HEAD, self.index(root))
            self.en(root)
            self.assertEqual(self.run_gen(root)[0], 0)
            idx = self.index(root)
            self.assertNotIn(G.TABLE_HEAD, idx)
            self.assertEqual(idx.count(G.table_head("en")), 1, idx)
            self.assertEqual(idx.count("[flow]("), 1, idx)

    def test_written_counts_reads_either_head(self):
        row = "| `u` | [a](u/a.md) | 2026-11-02 | 0 | `aaaaaaaa` | "
        G.SW.bind("en")
        for head in (G.table_head("en"), G.TABLE_HEAD):
            self.assertEqual(G.written_counts("x\n\n" + head + row + "3 |\n"), {row: "3"})


class WrittenCounts(unittest.TestCase):

    def test_rows_and_cells(self):
        cur = ("머리\n\n" + G.TABLE_HEAD
               + "| `u` | [a](u/a.md) | 2026-11-02 | 0 | `aaaaaaaa` | 3 |\n"
               + f"| `u` | [b](u/b.md) | 2026-11-02 | 0 | `bbbbbbbb` | {G.UNKNOWN} |\n"
               + "\n| 다른 표 | 7 |\n")
        self.assertEqual(G.written_counts(cur),
                         {"| `u` | [a](u/a.md) | 2026-11-02 | 0 | `aaaaaaaa` | ": "3"})
        self.assertEqual(G.written_counts("표 없음\n"), {})


class FrontmatterValue(unittest.TestCase):

    def test_three_shapes(self):
        fm = "a: x\nb: [p, q,\n   r]\nc:\n  - one\n  - two  # 주석\nd: 1"
        self.assertEqual(G.frontmatter_value(fm, "a"), ["x"])
        self.assertEqual(G.frontmatter_value(fm, "b"), ["p", "q", "r"])
        self.assertEqual(G.frontmatter_value(fm, "c"), ["one", "two"])
        self.assertEqual(G.frontmatter_value(fm, "z"), [])


if __name__ == "__main__":
    unittest.main()
