# -*- coding: utf-8 -*-
"""번호 장부 — 조정자가 스크립트로 발급하고 들이기 검사가 장부 밖 번호를 막는다 (W20 · 2026-11-14).

🔴 이 시험이 지키는 것 ([DD-RM-79] · [DD-RM-80] · [SR-209] · [SR-210] · [SR-211]).

  호출자를 모르면 쓰지 않는다 · 주인이 아니면 거부하고 `claim --takeover` 를 가리킨다.
  발급 하나 = 파일 하나 · 배타 생성 — 동시에 받아도 번호가 겹치지 않는다.
  커밋 전 발급은 git 의 미커밋으로 보이지 않고, 커밋본을 든 가지의 fast-forward 가 통과한다.
  들이기 검사는 등록된 병렬 가지에서만 장부 밖 번호를 막고, 그 밖에서는 이유와 함께 건너뛴다.
  열린 가지와 같은 파일이면 가지를 열지 않는다 — 넘긴 사유는 장부 · 목록 · 검사에 남는다.
  `검사 D55` 는 장부가 발급한 대기열 번호를 «발급됨» 으로 센다.
"""

from __future__ import annotations

import io
import os
import subprocess
import sys
import tempfile
import threading
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

import helpers  # noqa: F401 — `scripts/` · `hooks/` 를 sys.path 에 넣는다

import number_ledger as L

sys.path.insert(0, str(Path(__file__).resolve().parent))
import message_assert as MA  # noqa: E402

ROW = "| {a} | `{n}` | {a} |  | 수동 | [x.md](x.md) | {a} · 시험 | 1 |\n"
HEAD = "# Tag\n\n| 별명 | 번호 | 문서명 | 메모 | auto | 파일 | 절 | 참조 |\n|---|---|---|---|---|---|---|---|\n"


def git(cwd: Path, *args: str) -> str:
    r = subprocess.run(["git", "-C", str(cwd), *args], capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    if r.returncode:
        raise RuntimeError(f"git {args}: {r.stderr}")
    return r.stdout


def run(*argv: str) -> tuple[int, str]:
    buf = io.StringIO()
    with redirect_stdout(buf):
        rc = L.main(list(argv))
    return rc, buf.getvalue()


class Repo:
    """임시 저장소 — 원래 작업 폴더 하나와 떼어 낸 작업 폴더."""

    def __init__(self, tmp: Path):
        self.orig = tmp / "orig"
        self.orig.mkdir()
        git(self.orig, "init", "-q", "-b", "main")
        git(self.orig, "config", "user.email", "t@t")
        git(self.orig, "config", "user.name", "t")
        git(self.orig, "config", "core.autocrlf", "false")
        (self.orig / ".gitignore").write_text(".ledger/pending/\n.surface_check.json\n", encoding="utf-8")
        # 🔴 함께 열 수 상한은 장치 설정에 사람이 정한다(DD-RM-81) — 앞선 시험은 넉넉한 값으로 갈음한다
        L.write_json(self.orig / ".surface_check.json",
                     {L.LIMIT_KEY: {"value": 9, "by": "시험", "at": "2026-11-14"}})
        d = self.orig / "documents"
        (d / "Implementation" / "U" / "F" / "feature_task").mkdir(parents=True)
        (d / "Implementation" / "U" / "F" / "feature_task" / "phase_01.md").write_text("x\n", encoding="utf-8")
        (d / "Tag.md").write_text(HEAD + ROW.format(a="SR-2", n="100000000002"), encoding="utf-8")
        (self.orig / "shared.md").write_text("s\n", encoding="utf-8")
        git(self.orig, "add", "-A")
        git(self.orig, "commit", "-qm", "base")

    def worktree(self, name: str) -> Path:
        wt = self.orig.parent / name
        git(self.orig, "worktree", "add", "-q", "-b", name, str(wt))
        return wt


class Base(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)
        self.repo = Repo(self.tmp)
        self.env = mock.patch.dict(os.environ, {L.SESSION_ENV: "local_coord"})
        self.env.start()
        # 발급 최대는 저장소 전체를 훑는다 — 여기서는 고정값으로 갈음하고, 실물 읽기는 따로 잰다
        self.issued = mock.patch.object(L, "issued_max", side_effect=lambda o, k, a, f: (
            {"Q": 435, "SR": 208, "OC": 41, "DD": 78, "Phase": 1}[k], {"OC": 4}.get(k, 2)))
        self.issued.start()

    def tearDown(self):
        self.issued.stop()
        self.env.stop()
        self._tmp.cleanup()

    def root(self) -> str:
        return str(self.repo.orig)


class CallerAndOwner(Base):
    def test_unknown_caller_writes_nothing(self):
        with mock.patch.dict(os.environ, {L.SESSION_ENV: ""}):
            rc, out = run("--root", self.root(), "claim")
        self.assertEqual(rc, L.EXIT_REFUSE)
        self.assertIn(MA.message_head("ledger.caller_unknown"), out)
        self.assertFalse((self.repo.orig / L.LEDGER).exists())

    def test_marker_file_is_second_source(self):
        with mock.patch.dict(os.environ, {L.SESSION_ENV: ""}):
            cwd = os.getcwd()
            os.chdir(self.tmp)
            try:
                (self.tmp / L.MARKER).write_text("local_marker\n", encoding="utf-8")
                rc, _ = run("--root", self.root(), "claim")
            finally:
                os.chdir(cwd)
        self.assertEqual(rc, 0)
        self.assertEqual(L.read_json(L.pend(self.repo.orig) / L.OWNER)["owner"], "local_marker")

    def test_other_session_refused_with_takeover_hint(self):
        run("--root", self.root(), "claim")
        run("--root", self.root(), "open-branch", "w1", "--allow-unscheduled", "시험")
        with mock.patch.dict(os.environ, {L.SESSION_ENV: "local_new"}):
            rc, out = run("--root", self.root(), "reserve", "Q", "--branch", "w1")
            self.assertEqual(rc, L.EXIT_REFUSE)
            self.assertIn("claim --takeover", out)
            rc, _ = run("--root", self.root(), "claim", "--takeover")
            self.assertEqual(rc, 0)
            rc, out = run("--root", self.root(), "reserve", "Q", "--branch", "w1")
        self.assertEqual((rc, out.strip()), (0, "Q-436"))
        own = L.read_json(L.pend(self.repo.orig) / L.OWNER)
        self.assertEqual(own["owner"], "local_new")
        self.assertEqual(own["previous"][0]["owner"], "local_coord")


class Reserve(Base):
    def setUp(self):
        super().setUp()
        run("--root", self.root(), "claim")
        run("--root", self.root(), "open-branch", "w1", "--allow-unscheduled", "시험")

    def test_unregistered_branch_refused(self):
        rc, out = run("--root", self.root(), "reserve", "SR", "--branch", "nope")
        self.assertEqual(rc, L.EXIT_REFUSE)
        self.assertIn("open-branch nope", out)

    def test_five_kinds_and_widths(self):
        got = [run("--root", self.root(), *args)[1].strip() for args in (
            ("reserve", "Q", "--branch", "w1"), ("reserve", "SR", "--branch", "w1"),
            ("reserve", "OC", "--branch", "w1"), ("reserve", "DD", "--branch", "w1", "--abbr", "RM"),
            ("reserve", "Phase", "--branch", "w1", "--feature", "U/F"),
            ("reserve", "Q", "--branch", "w1"))]
        self.assertEqual(got, ["Q-436", "SR-209", "OC-0042", "DD-RM-79", "Phase-U.F-2", "Q-437"])
        files = sorted(p.stem for p, _ in L.entries(self.repo.orig, committed=False))
        self.assertEqual(files, sorted(got))

    def test_concurrent_reserves_never_collide(self):
        out: list[str] = []
        lock = threading.Lock()

        def take():
            for _ in range(40):
                buf = io.StringIO()
                with redirect_stdout(buf):
                    L.main(["--root", self.root(), "reserve", "Q", "--branch", "w1"])
                with lock:
                    out.append(buf.getvalue().strip())

        ts = [threading.Thread(target=take) for _ in range(2)]
        [t.start() for t in ts]
        [t.join() for t in ts]
        self.assertEqual(len(out), 80)
        self.assertEqual(len(set(out)), 80)

    def test_pending_is_not_uncommitted_change(self):
        run("--root", self.root(), "reserve", "Q", "--branch", "w1")
        self.assertEqual(git(self.repo.orig, "status", "--porcelain", "--untracked-files=all"), "")

    def test_release_only_uncommitted(self):
        run("--root", self.root(), "reserve", "Q", "--branch", "w1")
        rc, _ = run("--root", self.root(), "release", "Q-436")
        self.assertEqual(rc, 0)
        self.assertEqual(L.entries(self.repo.orig, committed=False), [])
        self.assertEqual(run("--root", self.root(), "reserve", "Q", "--branch", "w1")[1].strip(), "Q-436")



def _syrs(path: Path, cats: tuple[str, ...]) -> None:
    rows = "".join(f"| `{c}` | 분류 {c} |\n" for c in cats)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("---\ntype: syrs\nupdated: 2026-12-10\nstatus: draft\n---\n\n# 요구\n\n## 분류표\n\n"
                    "<!--tag:category_table-->\n| 분류 | 뜻 |\n|---|---|\n" + rows, encoding="utf-8")


class CategoryReserve(Base):
    """분류 번호를 켠 project 의 `reserve --category` ([DD-RM-103] · [SR-262] · Q-554).

    분류표 `01` · `02` 와 요구 `01` 의 순번 `03` · `02` 의 순번 `01` 을 두고 받는다 — SR-262 의 검증 문장 그대로.
    """

    def setUp(self):
        super().setUp()
        o = self.repo.orig
        L.write_json(o / ".doccheck.json", {"chain_id_scheme": "category2_serial2"})
        _syrs(o / "documents" / "SyRS" / "000_SyRS_t.md", ("01", "02"))
        tag = o / "documents" / "Tag.md"
        tag.write_text(tag.read_text(encoding="utf-8") + ROW.format(a="SR-0103", n="100000000103")
                       + ROW.format(a="SR-0201", n="100000000201"), encoding="utf-8")
        run("--root", self.root(), "claim")
        run("--root", self.root(), "open-branch", "w1", "--allow-unscheduled", "시험")

    def reserve(self, *args: str) -> tuple[int, str]:
        return run("--root", self.root(), "reserve", *args, "--branch", "w1")

    def test_next_inside_category(self):
        got = [self.reserve("SR", "--category", c)[1].strip() for c in ("01", "02", "01")]
        self.assertEqual(got, ["SR-0104", "SR-0202", "SR-0105"])
        self.assertEqual(L.read_json(L.pend(self.repo.orig) / "root" / "SR-0104.json")["category"], "01")

    def test_refusals_by_arguments_are_2(self):
        for args, name in ((("SR",), "ledger.category_required"),
                           (("SR", "--category", "1"), "ledger.category_bad"),
                           (("SR", "--category", "00"), "ledger.category_bad"),
                           (("Q", "--category", "01"), "ledger.category_not_for_kind")):
            rc, out = self.reserve(*args)
            self.assertEqual(rc, 2, args)
            self.assertIn(MA.message_head(name), out, args)
        self.assertEqual(L.entries(self.repo.orig, committed=False), [])

    def test_refusals_by_state_are_3(self):
        rc, out = self.reserve("SR", "--category", "03")
        self.assertEqual(rc, L.EXIT_REFUSE)
        self.assertIn(MA.message_head("ledger.category_not_in_table"), out)
        rc, out = self.reserve("OC", "--category", "01")       # 시나리오 분류표가 없다
        self.assertEqual(rc, L.EXIT_REFUSE)
        self.assertEqual(L.entries(self.repo.orig, committed=False), [])

    def test_threshold_notice_then_refuse_past_99(self):
        tag = self.repo.orig / "documents" / "Tag.md"
        tag.write_text(tag.read_text(encoding="utf-8") + ROW.format(a="SR-0298", n="100000000298"), encoding="utf-8")
        rc, out = self.reserve("SR", "--category", "02")
        self.assertEqual(rc, 0)
        self.assertEqual(out.splitlines()[0], "SR-0299")
        self.assertIn(MA.message_head("ledger.category_threshold"), out)
        rc, out = self.reserve("SR", "--category", "02")
        self.assertEqual(rc, L.EXIT_REFUSE)
        self.assertIn(MA.message_head("ledger.category_full"), out)

    def test_any_entry_table_accepts(self):
        _syrs(self.repo.orig / "documents" / "SyRS" / "010_SyRS_more.md", ("05",))
        rc, out = self.reserve("SR", "--category", "05")
        self.assertEqual((rc, out.strip()), (0, "SR-0501"))

    def test_other_kinds_unchanged_when_on(self):
        self.assertEqual(self.reserve("Q")[1].strip(), "Q-436")
        self.assertEqual(self.reserve("DD", "--abbr", "RM")[1].strip(), "DD-RM-79")


class CategoryOff(Base):
    """끈 project — `--category` 는 거절하고, 주지 않으면 종전대로 낸다(사람 결정 2026-12-10)."""

    def setUp(self):
        super().setUp()
        run("--root", self.root(), "claim")
        run("--root", self.root(), "open-branch", "w1", "--allow-unscheduled", "시험")

    def test_off_refuses_category_and_keeps_old_way(self):
        rc, out = run("--root", self.root(), "reserve", "SR", "--branch", "w1", "--category", "01")
        self.assertEqual(rc, 2)
        self.assertIn(MA.message_head("ledger.category_off"), out)
        rc, out = run("--root", self.root(), "reserve", "SR", "--branch", "w1")
        self.assertEqual((rc, out.strip()), (0, "SR-209"))

    def test_unknown_scheme_is_off(self):
        L.write_json(self.repo.orig / ".doccheck.json", {"chain_id_scheme": "category2_serial3"})
        rc, _ = run("--root", self.root(), "reserve", "SR", "--branch", "w1")
        self.assertEqual(rc, 0)


class Landing(Base):
    """들이기 — land · Ledger 커밋 · fast-forward · 들이기 검사."""

    def setUp(self):
        super().setUp()
        self.wt = self.repo.worktree("w1")
        run("--root", self.root(), "claim")
        run("--root", self.root(), "open-branch", "w1", "--allow-unscheduled", "시험")

    def write_number(self, alias: str, num: str):
        tag = self.wt / "documents" / "Tag.md"
        tag.write_text(tag.read_text(encoding="utf-8") + ROW.format(a=alias, n=num), encoding="utf-8")
        git(self.wt, "add", "-A")
        git(self.wt, "commit", "-qm", f"use {alias}")

    def test_unledgered_number_blocked(self):
        self.write_number("SR-209", "100000000209")
        rc, out = run("--root", str(self.wt), "check")
        self.assertEqual(rc, 1)
        self.assertIn(MA.rendered("ledger.check_not_mine", alias="SR-209", branch="w1"), out)

    def test_other_branch_number_blocked(self):
        run("--root", self.root(), "open-branch", "w2", "--allow-unscheduled", "시험")
        alias = run("--root", self.root(), "reserve", "SR", "--branch", "w2")[1].strip()
        self.write_number(alias, "100000000209")
        rc, out = run("--root", str(self.wt), "check")
        self.assertEqual(rc, 1)
        self.assertIn(MA.rendered("ledger.check_not_mine_owner", alias=alias, branch="w1", owner="w2"), out)

    def test_ledgered_number_passes_and_lands_by_ff(self):
        alias = run("--root", self.root(), "reserve", "SR", "--branch", "w1")[1].strip()
        self.write_number(alias, "100000000209")
        rc, out = run("--root", str(self.wt), "check")
        self.assertEqual(rc, 0, out)
        self.assertIn(MA.rendered("ledger.check_unlanded", alias=alias), out)          # land 전 warning
        run("--root", str(self.wt), "land")
        git(self.wt, "add", "-A")
        git(self.wt, "commit", "-qm", "Ledger: SR-209")
        rc, out = run("--root", str(self.wt), "check")
        self.assertEqual(rc, 0, out)
        self.assertNotIn("warning", out)
        git(self.repo.orig, "merge", "--ff-only", "w1")       # 커밋 전 장부가 있어도 감기가 통과한다
        self.assertTrue((self.repo.orig / L.LEDGER / "root" / f"{alias}.json").is_file())
        self.assertEqual(L.cleanup(self.repo.orig), [alias])   # 커밋본이 생기면 정리된다

    def test_unused_number_warns(self):
        run("--root", self.root(), "reserve", "Q", "--branch", "w1")
        rc, out = run("--root", str(self.wt), "check")
        self.assertEqual(rc, 0)
        self.assertIn(MA.rendered("ledger.check_unused", alias="Q-436"), out)

    def test_new_phase_file_needs_ledger(self):
        p = self.wt / "documents" / "Implementation" / "U" / "F" / "feature_task" / "phase_02.md"
        p.write_text("x\n", encoding="utf-8")
        rc, out = run("--root", str(self.wt), "check")
        self.assertEqual(rc, 1)
        self.assertIn("Phase-U.F-2", out)

    def test_skip_reasons(self):
        self.assertIsNone(L.skip_reason(self.wt))
        other = self.repo.worktree("pingpong")
        self.assertEqual(MA.rendered("ledger.skip_not_parallel", branch="pingpong"), L.skip_reason(other))
        (self.tmp / "b").mkdir()
        bare = Repo(self.tmp / "b")
        self.assertEqual(MA.rendered("ledger.skip_no_ledger"), L.skip_reason(bare.orig))


class BaseAnchors(Base):
    """«새 번호» 는 분기점 `documents/` 에 닻이 없던 번호다(Q-580 · Q-581 · [DD-RM-79] §25.4).

    사전에 새로 생긴 행이라도 닻이 분기점에 있었으면 발급이 아니다 — 닫은 대기열 항목 · seed 작성예시.
    """

    def open_branch(self, base_files: dict[str, str], drop_tag: bool = False) -> Path:
        d = self.repo.orig / "documents"
        if drop_tag:
            (d / "Tag.md").unlink()
        for rel, text in base_files.items():
            (self.repo.orig / rel).write_text(text, encoding="utf-8")
        git(self.repo.orig, "add", "-A")
        git(self.repo.orig, "commit", "-qm", "base files")
        wt = self.repo.worktree("w1")
        run("--root", self.root(), "claim")
        run("--root", self.root(), "open-branch", "w1", "--allow-unscheduled", "시험")
        return wt

    def add_rows(self, wt: Path, rows: list[tuple[str, str]], fresh_tag: bool = False):
        tag = wt / "documents" / "Tag.md"
        text = HEAD if fresh_tag else tag.read_text(encoding="utf-8")
        tag.write_text(text + "".join(ROW.format(a=a, n=n) for a, n in rows), encoding="utf-8")
        git(wt, "add", "-A")
        git(wt, "commit", "-qm", "rows")

    def test_closed_queue_item_is_not_issued(self):
        """Q-581 — 분기점의 예정 행에 닻이 있던 `Q-228` 을 닫아 사전에 행이 생겨도 통과한다."""
        wt = self.open_branch({"documents/Project_Task.md": "| [Q-228]<!--t100000000228--> | 할 일 |\n"})
        self.add_rows(wt, [("Q-228", "100000000228")])
        rc, out = run("--root", str(wt), "check")
        self.assertEqual(rc, 0, out)
        self.assertNotIn("Q-228", out)

    def test_closed_item_with_file_anchor_is_not_issued(self):
        """닻이 분기점에서 «파일 닻»(`tag: t…`)이었어도 이미 있던 번호다."""
        wt = self.open_branch({"documents/plan.md": "---\ntag: t100000000229\n---\n# 계획\n"})
        self.add_rows(wt, [("Q-229", "100000000229")])
        self.assertEqual(run("--root", str(wt), "check")[0], 0)

    def test_seed_examples_without_base_dictionary(self):
        """Q-580 — 분기점에 사전이 없고 문서에 작성예시 닻만 있으면, 처음 지은 사전의 그 별명은 통과한다."""
        wt = self.open_branch({"documents/SyRS.md": "예: [SR-1]<!--t100000000001-->\n"}, drop_tag=True)
        self.add_rows(wt, [("SR-1", "100000000001")], fresh_tag=True)
        rc, out = run("--root", str(wt), "check")
        self.assertEqual(rc, 0, out)

    def test_new_anchor_still_blocked_without_base_dictionary(self):
        """반대쪽 — 사전이 없는 분기점에서도 닻이 분기점에 없던 별명은 장부 밖이면 막힌다."""
        wt = self.open_branch({"documents/SyRS.md": "예: [SR-1]<!--t100000000001-->\n"}, drop_tag=True)
        self.add_rows(wt, [("SR-1", "100000000001"), ("SR-209", "100000000209")], fresh_tag=True)
        rc, out = run("--root", str(wt), "check")
        self.assertEqual(rc, 1)
        self.assertIn(MA.rendered("ledger.check_not_mine", alias="SR-209", branch="w1"), out)
        self.assertNotIn("SR-1 ", out)

    def test_alias_text_without_anchor_is_still_new(self):
        """반대쪽 — 분기점에 별명 «글자» 만 있고 닻이 없었으면 새 번호다(물음 1 · 글자로 가르지 않는다)."""
        wt = self.open_branch({"documents/Project_Task.md": "다음은 Q-436 이다\n"})
        self.add_rows(wt, [("Q-436", "100000000436")])
        rc, out = run("--root", str(wt), "check")
        self.assertEqual(rc, 1)
        self.assertIn(MA.rendered("ledger.check_not_mine", alias="Q-436", branch="w1"), out)

    def test_git_failure_falls_back_to_dictionary_rows(self):
        """git 이 분기점의 닻을 못 모으면 사전 행만 견준다 — 닫은 항목도 막힌다(물음 3 · 덜 막는 쪽으로 새지 않는다)."""
        wt = self.open_branch({"documents/Project_Task.md": "| [Q-228]<!--t100000000228--> | 할 일 |\n"})
        self.add_rows(wt, [("Q-228", "100000000228")])
        real = L.git

        def broken(root, *args):                    # 이력(`log`)도 못 답한다 — 답하면 이력이 닫기로 읽는다(Q-591)
            return (128, "") if args[:1] in (("grep",), ("log",)) else real(root, *args)

        with mock.patch.object(L, "git", side_effect=broken):
            self.assertIsNone(L.base_anchors(wt, "HEAD"))
            rc, out = run("--root", str(wt), "check")
        self.assertEqual(rc, 1)
        self.assertIn(MA.rendered("ledger.check_not_mine", alias="Q-228", branch="w1"), out)


class HistoryAnchors(Base):
    """착수가 예정 행을 지워 분기점에 닻이 없어도, 기준 가지 이력에 있던 닻이면 닫기다(Q-591 · [DD-RM-79] §25.4)."""

    open_branch = BaseAnchors.open_branch          # 상속하면 그 시험들이 두 번 돈다
    add_rows = BaseAnchors.add_rows

    def open_after_kickoff(self) -> Path:
        """기준 가지에 예정 행(닻)을 넣고 → 다음 커밋(착수)에서 그 행을 지운 뒤 가지를 연다."""
        pt = self.repo.orig / "documents" / "Project_Task.md"
        pt.write_text("| [Q-585]<!--t100000000585--> | 할 일 |\n", encoding="utf-8")
        git(self.repo.orig, "add", "-A")
        git(self.repo.orig, "commit", "-qm", "queue row")
        return self.open_branch({"documents/Project_Task.md": "| 작업 | 상태 |\n"})

    def test_kickoff_deleted_anchor_is_closing(self):
        """2026-12-10 묶음 다 — 착수가 지운 닻을 완료 항목이 이어받아도 통과한다."""
        wt = self.open_after_kickoff()
        self.assertNotIn("100000000585", (wt / "documents" / "Project_Task.md").read_text(encoding="utf-8"))
        self.add_rows(wt, [("Q-585", "100000000585")])
        rc, out = run("--root", str(wt), "check")
        self.assertEqual(rc, 0, out)
        self.assertNotIn("Q-585", out)

    def test_old_alias_with_new_anchor_is_still_blocked(self):
        """반대쪽 — 옛 별명을 새 닻 번호로 다시 쓰면 이력에 없어 막힌다."""
        wt = self.open_after_kickoff()
        self.add_rows(wt, [("Q-585", "100000000999")])
        rc, out = run("--root", str(wt), "check")
        self.assertEqual(rc, 1)
        self.assertIn(MA.rendered("ledger.check_not_mine", alias="Q-585", branch="w1"), out)

    def test_git_log_failure_keeps_error(self):
        """git 이 이력을 답하지 못하면 그 후보는 그대로 오류다 — 덜 막는 쪽으로 새지 않는다."""
        wt = self.open_after_kickoff()
        self.add_rows(wt, [("Q-585", "100000000585")])
        real = L.git

        def broken(root, *args):
            return (128, "") if args[:1] == ("log",) else real(root, *args)

        with mock.patch.object(L, "git", side_effect=broken):
            rc, out = run("--root", str(wt), "check")
        self.assertEqual(rc, 1)
        self.assertIn(MA.rendered("ledger.check_not_mine", alias="Q-585", branch="w1"), out)


class LandWhere(Base):
    """`land` 는 들이기 단계에 든 가지가 꺼내진 작업 폴더에만 쓴다(DD-RM-79 · Q-459)."""

    write_number = Landing.write_number    # Landing 의 시험은 이어받지 않는다 — 바탕만 같다

    def setUp(self):
        super().setUp()
        self.wt = self.repo.worktree("w1")
        run("--root", self.root(), "claim")
        run("--root", self.root(), "open-branch", "w1", "--allow-unscheduled", "시험")

    def test_land_from_original_folder_refused_and_points_to_worktree(self):
        alias = run("--root", self.root(), "reserve", "SR", "--branch", "w1")[1].strip()
        rc, out = run("--root", self.root(), "land", "--branch", "w1")
        self.assertEqual(rc, L.EXIT_REFUSE)
        self.assertIn(str(self.wt.resolve()), out)             # 그 가지의 작업 폴더를 찍는다 — 실경로로(2026-12-01 · 임시 폴더가 링크일 때)
        self.assertFalse((self.repo.orig / L.LEDGER / "root" / f"{alias}.json").exists())   # 쓰지 않았다

    def test_list_points_cleanup_at_close_branch(self):
        alias = run("--root", self.root(), "reserve", "SR", "--branch", "w1")[1].strip()
        self.write_number(alias, "100000000209")
        run("--root", str(self.wt), "land")
        git(self.wt, "add", "-A")
        git(self.wt, "commit", "-qm", "Ledger")
        git(self.repo.orig, "merge", "--ff-only", "w1")
        self.assertTrue(MA.has_parts(run("--root", self.root(), "list")[1], "ledger.list_pending_done"))


class BaseBranch(Base):
    """기준 가지는 원래 작업 폴더가 꺼낸 가지다 — `main` 을 박지 않는다(DD-RM-79 · Q-458)."""

    def setUp(self):
        super().setUp()
        # triangle_game 꼴 — 기본 가지는 main2 이고 옛 main 이 뒤에 남아 있다
        git(self.repo.orig, "branch", "-m", "main", "main2")
        git(self.repo.orig, "branch", "main")
        (self.repo.orig / "big.md").write_text("b\n", encoding="utf-8")
        tag = self.repo.orig / "documents" / "Tag.md"
        tag.write_text(tag.read_text(encoding="utf-8") + ROW.format(a="SR-3", n="100000000003"), encoding="utf-8")
        git(self.repo.orig, "add", "-A")
        git(self.repo.orig, "commit", "-qm", "main2 only")
        self.wt = self.repo.worktree("w1")
        run("--root", self.root(), "claim")

    def test_base_is_original_folder_branch(self):
        self.assertEqual(L.base_branch(self.wt), "main2")
        self.assertEqual(L.base_branch(self.repo.orig), "main2")

    def test_no_false_overlap_against_old_main(self):
        self.assertEqual(L.branch_files(self.repo.orig, "w1"), set())   # 옛 main 과 견주면 big.md · Tag.md
        run("--root", self.root(), "open-branch", "w1", "--allow-unscheduled", "시험")
        rc, out = run("--root", str(self.wt), "check")
        self.assertEqual(rc, 0, out)
        self.assertNotIn("SR-3", out)                             # main2 에 들어간 번호는 새 번호가 아니다
        self.assertNotIn(MA.message_head("ledger.check_outside_plan"), out)

    def test_detached_original_refuses_writes_and_check_skips(self):
        run("--root", self.root(), "open-branch", "w1", "--allow-unscheduled", "시험")
        git(self.repo.orig, "checkout", "-q", "--detach")
        rc, out = run("--root", self.root(), "reserve", "Q", "--branch", "w1")
        self.assertEqual(rc, L.EXIT_REFUSE)
        self.assertIn("detached", out)
        rc, out = run("--root", str(self.wt), "check")
        self.assertEqual(rc, 0)
        self.assertIn(MA.message_head("ledger.skip_detached"), out)
        self.assertNotIn(MA.message_head("ledger.check_pass"), out)


class Candidates(Base):
    def setUp(self):
        super().setUp()
        run("--root", self.root(), "claim")
        for b in ("w1", "w2"):
            wt = self.repo.worktree(b)
            (wt / "shared.md").write_text(b + "\n", encoding="utf-8")
            (wt / "CHANGELOG.md").write_text(b + "\n", encoding="utf-8")
            git(wt, "add", "-A")
            git(wt, "commit", "-qm", b)
        run("--root", self.root(), "open-branch", "w1", "--allow-unscheduled", "시험")

    def test_overlap_refused_then_recorded(self):
        rc, out = run("--root", self.root(), "open-branch", "w2", "--allow-unscheduled", "시험")
        self.assertEqual(rc, L.EXIT_REFUSE)
        self.assertIn("shared.md", out)
        self.assertNotIn("CHANGELOG.md", out)                  # 사슬 층 변경이력은 겹침이 아니다
        rc, _ = run("--root", self.root(), "open-branch", "w2", "--allow-unscheduled", "시험", "--allow-overlap", "사람 결정")
        self.assertEqual(rc, 0)
        self.assertIn(MA.rendered("ledger.detail_overlap_passed", reason="사람 결정"), run("--root", self.root(), "list")[1])
        wt2 = self.tmp / "w2"
        self.assertIn(MA.rendered("ledger.check_overlap_reason", reason="사람 결정"), run("--root", str(wt2), "check")[1])

    def test_candidates_report_overlap_with_confidence(self):
        run("--root", self.root(), "open-branch", "w2", "--allow-unscheduled", "시험", "--allow-overlap", "x")
        out = run("--root", self.root(), "candidates")[1]
        self.assertIn(MA.rendered("ledger.candidate_overlap", first="w1", second="w2", files="shared.md",
                                  confidence=MA.rendered("ledger.confidence_high")), out)


class D55AndHook(Base):
    def test_ledger_queue_numbers(self):
        run("--root", self.root(), "claim")
        run("--root", self.root(), "open-branch", "w1", "--allow-unscheduled", "시험")
        run("--root", self.root(), "reserve", "Q", "--branch", "w1")
        self.assertEqual(L.ledger_queue_numbers(self.repo.orig), {436})

    def test_hook_lines(self):
        import session_handoff_notice as H
        self.assertEqual(H.ledger_lines(self.repo.orig), [])
        run("--root", self.root(), "claim")
        run("--root", self.root(), "open-branch", "main", "--allow-unscheduled", "시험")
        lines = H.ledger_lines(self.repo.orig)
        self.assertTrue(MA.has_parts(lines[0], "H1.ledger_head"), lines[0])
        self.assertIn("local_coord", lines[0])
        self.assertTrue(MA.has_parts(lines[1], "H1.ledger_branch_parallel"), lines[1])


PLAN = """---
type: work_plan
---

# 계획

| 항목 | 내용 |
|------|------|
| **변경 대상** | {targets} |
| **제공 · 필요** | {deps} |
| **사슬 항목** | {chain} |
| **판 올림 예측** | {edition} |
"""


class W21Base(Base):
    """묶음 `W21` — 스케줄 · 상한 · 계획 밖 · 들이기 단계를 마친 가지 내리기([DD-RM-81] · [DD-RM-82] · [SR-212] · [SR-213])."""

    def plan(self, name: str, targets: str, deps: str = "없다", chain: str = "없다",
             edition: str = "안 올린다", where: Path | None = None) -> str:
        rel = f"documents/Works/{name}/work_plan.md"
        p = (where or self.repo.orig) / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(PLAN.format(targets=targets, deps=deps, chain=chain, edition=edition), encoding="utf-8")
        return rel

    def commit_orig(self, msg: str = "plans"):
        git(self.repo.orig, "add", "-A")
        git(self.repo.orig, "commit", "-qm", msg)


class Limit(W21Base):
    """함께 열 수 상한 — 사람이 장치마다 정하고 AI 가 추천한다(SR-212 · H4 (가))."""

    def setUp(self):
        super().setUp()
        (self.repo.orig / ".surface_check.json").unlink()
        run("--root", self.root(), "claim")

    def test_unset_device_refuses_with_recommendation(self):
        with mock.patch.object(L, "recommend", return_value=(4, "코어 32 · 메모리 64 GB")):
            rc, out = run("--root", self.root(), "open-branch", "w1", "--allow-unscheduled", "t")
        self.assertEqual(rc, L.EXIT_REFUSE)
        self.assertIn(MA.message_head("ledger.limit_unset_refuse"), out)
        self.assertIn(MA.message_head("ledger.limit_hint") + " 4", out)
        self.assertIn("limit --set", out)
        self.assertIn(".surface_check.json", out)

    def test_set_value_is_kept_and_enforced(self):
        rc, out = run("--root", self.root(), "limit", "--set", "1", "--by", "사람의 말")
        self.assertEqual(rc, 0, out)
        cfg = L.read_json(self.repo.orig / ".surface_check.json")[L.LIMIT_KEY]
        self.assertEqual((cfg["value"], cfg["by"]), (1, "사람의 말"))
        self.assertIn("recommended", cfg)
        self.assertEqual(run("--root", self.root(), "open-branch", "w1", "--allow-unscheduled", "t")[0], 0)
        rc, out = run("--root", self.root(), "open-branch", "w2", "--allow-unscheduled", "t")
        self.assertEqual(rc, L.EXIT_REFUSE)
        self.assertIn(MA.rendered("ledger.limit_full_refuse", limit=1, branches="w1"), out)
        self.assertIn("사람의 말", run("--root", self.root(), "limit")[1])

    def test_recommend_formula(self):
        with mock.patch.object(L, "cores", return_value=32), mock.patch.object(L, "memory_gb", return_value=64):
            self.assertEqual(L.recommend()[0], 4)
        with mock.patch.object(L, "cores", return_value=32), mock.patch.object(L, "memory_gb", return_value=16):
            self.assertEqual(L.recommend()[0], 1)
        with mock.patch.object(L, "cores", return_value=4), mock.patch.object(L, "memory_gb", return_value=None):
            self.assertEqual(L.recommend()[0], 1)


class Schedule(W21Base):
    """스케줄 — 의존으로 물결과 들이기 순서를 짜고, 스케줄에 없는 묶음은 사유로만 연다(SR-212 · E7)."""

    def setUp(self):
        super().setUp()
        run("--root", self.root(), "claim")
        self.a = self.plan("a", "`shared.md`")
        self.b = self.plan("b", "`shared.md`")
        self.c = self.plan("c", "`c.md`", deps="제공: `newcmd`")
        self.d = self.plan("d", "`d.md`", deps="필요: `newcmd`")
        self.e = self.plan("e", "`e.md`")
        self.commit_orig()

    def test_waves_and_order(self):
        rc, out = run("--root", self.root(), "schedule", "--plan", self.a, self.b, self.c, self.d, self.e)
        self.assertEqual(rc, 0, out)
        s = L.read_json(L.pend(self.repo.orig) / L.SCHEDULE)
        wave = {p: i for i, w in enumerate(s["waves"]) for p in w}
        self.assertNotEqual(wave[self.a], wave[self.b])          # 같은 파일 — 다른 물결
        self.assertLess(wave[self.c], wave[self.d])              # 제공이 앞
        self.assertLess(s["merge_order"].index(self.c), s["merge_order"].index(self.d))
        self.assertEqual(wave[self.e], 0)
        self.assertIn(MA.rendered("ledger.schedule_head"), out)

    def test_unscheduled_refused_then_reason_recorded(self):
        run("--root", self.root(), "schedule", "--plan", self.a, self.e)
        self.assertEqual(run("--root", self.root(), "open-branch", "wa", "--plan", self.a)[0], 0)
        rc, out = run("--root", self.root(), "open-branch", "wc", "--plan", self.c)
        self.assertEqual(rc, L.EXIT_REFUSE)
        self.assertIn("schedule", out)
        rc, _ = run("--root", self.root(), "open-branch", "wc", "--plan", self.c, "--allow-unscheduled", "사람 결정")
        self.assertEqual(rc, 0)
        self.assertIn(MA.rendered("ledger.detail_unscheduled", reason="사람 결정"), run("--root", self.root(), "list")[1])

    def test_wave_size_cut_by_limit(self):
        run("--root", self.root(), "limit", "--set", "1", "--by", "t")
        s_out = run("--root", self.root(), "schedule", "--plan", self.c, self.e)[1]
        s = L.read_json(L.pend(self.repo.orig) / L.SCHEDULE)
        self.assertTrue(all(len(w) <= 1 for w in s["waves"]), s_out)


class ScheduleOpenBranch(W21Base):
    """열린 가지 — «물결 1 · 열려 있음» · 물결 1 은 «지금 열 수 있는 무리»([DD-RM-81] · Q-447).

    2026-11-15 조정자 실측: 열린 가지의 계획서를 함께 넘기자 `IndexError` 로 멈췄다.
    2026-11-16 재현: 열린 가지와 겹치는 계획서가 차례 맨 앞이면 언제나 멈추고(R2),
    열린 가지 자신의 계획서는 자기와 «겹침» 으로 읽혔다(R4).
    """

    def setUp(self):
        super().setUp()
        run("--root", self.root(), "claim")
        self.a = self.plan("a", "`documents/a.md`", deps="제공: `newcmd`")
        self.b = self.plan("b", "`documents/b.md`")
        self.c = self.plan("c", "`documents/a.md`")
        self.d = self.plan("d", "`documents/d.md`", deps="필요: `newcmd`")
        self.e = self.plan("e", "`documents/e.md`")
        self.commit_orig()
        rc, out = run("--root", self.root(), "open-branch", "w_open", "--plan", self.a, "--allow-unscheduled", "시험")
        self.assertEqual(rc, 0, out)

    def sched(self, *plans: str) -> tuple[dict, str]:
        rc, out = run("--root", self.root(), "schedule", "--plan", *plans)
        self.assertEqual(rc, 0, out)
        return L.read_json(L.pend(self.repo.orig) / L.SCHEDULE), out

    def test_overlapping_first_plan_waits_without_crash(self):          # R2
        s, out = self.sched(self.c)
        self.assertEqual(s["waves"][0], [self.a])
        self.assertEqual(s["waves"][1], [self.c])
        self.assertIn(MA.rendered("ledger.schedule_note_open", branch="w_open"), out)
        self.assertIn(MA.rendered("ledger.schedule_note_busy", branches="w_open"), out)

    def test_open_plan_passed_counts_in_place(self):                     # R1 · R4
        for plans in ((self.a, self.b), (self.b, self.a)):
            s, out = self.sched(*plans)
            self.assertEqual(s["waves"], [[self.a, self.b]])
            self.assertEqual(s["merge_order"][0], self.a)                  # 열린 묶음이 앞
            self.assertNotIn(MA.message_head("ledger.schedule_note_busy"), out)   # 자기와 겹치지 않는다

    def test_other_spelling_of_open_plan_counts_in_place(self):
        abs_a = str(self.repo.orig / self.a)
        s, out = self.sched(abs_a, self.b)
        self.assertEqual(s["waves"], [[self.a, self.b]])                    # 등록한 글자로 — hook 이 찾는다
        self.assertIn(MA.rendered("ledger.schedule_note_same_plan", plan=abs_a, branch="w_open"), out)

    def test_open_provides_make_dependents_wait(self):
        s, _ = self.sched(self.d)
        self.assertEqual(s["waves"][0], [self.a])
        self.assertEqual(s["waves"][1], [self.d])

    def test_limit_counts_open_branch_once(self):
        run("--root", self.root(), "limit", "--set", "2", "--by", "시험")
        s, _ = self.sched(self.b, self.e)
        self.assertEqual(s["waves"], [[self.a, self.b], [self.e]])

    def test_hook_finds_open_branch_merge_position(self):
        import session_handoff_notice as H
        self.sched(self.b)
        rc, out = run("--root", self.root(), "open-branch", "main", "--plan", self.b)   # 스케줄의 물결로 연다
        self.assertEqual(rc, 0, out)
        self.sched(self.e)                                                  # 열린 가지를 넘기지 않아도
        text = "\n".join(H.ledger_lines(self.repo.orig))
        self.assertIn(MA.rendered("H1.ledger_wave", wave=1, pos=2, total=3), text)   # a(w_open) → b(main) → e


class ScheduleEmptyWaveOne(W21Base):
    """계획서 없이 연 가지만 있고 새 묶음이 모두 그것을 기다리면 물결 1 은 비었다고 찍는다(c)."""

    def test_empty_wave_one_is_kept(self):
        wt = self.repo.worktree("w1")
        (wt / "shared.md").write_text("w1\n", encoding="utf-8")
        git(wt, "add", "-A")
        git(wt, "commit", "-qm", "w1")
        run("--root", self.root(), "claim")
        run("--root", self.root(), "open-branch", "w1", "--allow-unscheduled", "시험")
        rel = self.plan("p", "`shared.md`")
        self.commit_orig()
        rc, out = run("--root", self.root(), "schedule", "--plan", rel)
        self.assertEqual(rc, 0, out)
        s = L.read_json(L.pend(self.repo.orig) / L.SCHEDULE)
        self.assertEqual(s["waves"], [[], [rel]])
        self.assertIn(MA.rendered("ledger.schedule_wave_empty", n=1), out)


class FeatureAndClose(W21Base):
    """없는 Feature 거부(E4) · 들이기 단계를 마친 가지 내리기와 다시 쓰는 가지 이름(E3 · 관찰 7)."""

    def setUp(self):
        super().setUp()
        self.wt = self.repo.worktree("w1")
        run("--root", self.root(), "claim")
        run("--root", self.root(), "open-branch", "w1", "--allow-unscheduled", "t")

    def test_missing_feature_refused(self):
        rc, out = run("--root", self.root(), "reserve", "Phase", "--branch", "w1",
                      "--feature", "documents/Implementation/U/F")
        self.assertEqual(rc, L.EXIT_REFUSE)
        self.assertIn("U/F", out)                                  # 있는 Feature 를 찍는다
        self.assertEqual(L.entries(self.repo.orig, committed=False), [])

    def land_and_merge(self, alias: str, num: str):
        tag = self.wt / "documents" / "Tag.md"
        tag.write_text(tag.read_text(encoding="utf-8") + ROW.format(a=alias, n=num), encoding="utf-8")
        run("--root", str(self.wt), "land")
        git(self.wt, "add", "-A")
        git(self.wt, "commit", "-qm", f"use {alias}")
        git(self.repo.orig, "merge", "--ff-only", "w1")

    def test_close_refuses_unlanded_then_records(self):
        run("--root", self.root(), "reserve", "Q", "--branch", "w1")
        rc, out = run("--root", self.root(), "close-branch", "w1")
        self.assertEqual(rc, L.EXIT_REFUSE)
        self.assertIn("land", out)
        self.land_and_merge("Q-436", "100000000436")
        rc, out = run("--root", self.root(), "close-branch", "w1")
        self.assertEqual(rc, 0, out)
        self.assertFalse((L.pend(self.repo.orig) / L.BRANCHES / "w1.json").exists())
        closed = list((L.pend(self.repo.orig) / L.CLOSED).glob("w1-*.json"))
        self.assertEqual(len(closed), 1)
        self.assertEqual(L.read_json(closed[0])["numbers"], ["Q-436"])
        self.assertEqual(L.entries(self.repo.orig, committed=False), [])

    def test_reused_branch_does_not_ask_to_release_landed_number(self):
        run("--root", self.root(), "reserve", "Q", "--branch", "w1")
        self.land_and_merge("Q-436", "100000000436")
        (self.wt / "next.md").write_text("다음 일\n", encoding="utf-8")   # 닫지 않고 같은 가지로 다음 일
        git(self.wt, "add", "-A")
        git(self.wt, "commit", "-qm", "next")
        rc, out = run("--root", str(self.wt), "check")
        self.assertEqual(rc, 0, out)
        self.assertNotIn(MA.rendered("ledger.check_unused", alias="Q-436"), out)

    def test_land_hint_says_once_before_merge_commit(self):
        alias = run("--root", self.root(), "reserve", "SR", "--branch", "w1")[1].strip()
        tag = self.wt / "documents" / "Tag.md"
        tag.write_text(tag.read_text(encoding="utf-8") + ROW.format(a=alias, n="100000000209"), encoding="utf-8")
        git(self.wt, "add", "-A")
        git(self.wt, "commit", "-qm", "use")
        self.assertTrue(MA.has_parts(run("--root", str(self.wt), "check")[1], "ledger.check_unlanded"))


class OutsidePlan(W21Base):
    """계획 밖 파일 — 알리되 막지 않는다 · 작업 중에도 같다(SR-213 · E1)."""

    def setUp(self):
        super().setUp()
        rel = self.plan("p", "`a.md`")
        self.commit_orig()
        self.wt = self.repo.worktree("w1")
        run("--root", self.root(), "claim")
        run("--root", self.root(), "open-branch", "w1", "--plan", rel, "--allow-unscheduled", "t")

    def test_outside_file_warned_not_blocked(self):
        for f in ("a.md", "b.md", "CHANGELOG.md"):
            (self.wt / f).write_text("x\n", encoding="utf-8")
        rc, out = run("--root", str(self.wt), "check")             # 작업 중(미커밋)에도 본다
        self.assertEqual(rc, 0, out)
        self.assertIn(MA.rendered("ledger.check_outside_plan", path="b.md"), out)
        self.assertNotIn(MA.rendered("ledger.check_outside_plan", path="a.md"), out)
        self.assertNotIn(MA.rendered("ledger.check_outside_plan", path="CHANGELOG.md"), out)              # 사슬 층 변경이력은 세지 않는다
        git(self.wt, "add", "-A")
        git(self.wt, "commit", "-qm", "w")
        self.assertIn(MA.rendered("ledger.check_outside_plan", path="b.md"), run("--root", str(self.wt), "check")[1])


class PlanInWorktree(W21Base):
    """계획서가 작업자의 가지에만 있다 — 조정자는 그 작업 폴더의 절대경로를 넘긴다(W21 재현 검증에서 찾음)."""

    def test_absolute_plan_resolves_in_its_worktree(self):
        wt = self.repo.worktree("w1")
        (wt / "docs_x.md").write_text("x\n", encoding="utf-8")
        (wt / "a.md").write_text("old\n", encoding="utf-8")
        rel = self.plan("p", "[x](../../../docs_x.md) · `a.md`", where=wt)
        abs_plan = str(wt / rel)
        run("--root", self.root(), "claim")
        rc, out = run("--root", self.root(), "schedule", "--plan", abs_plan)
        self.assertEqual(rc, 0, out)
        rc, out = run("--root", self.root(), "open-branch", "w1", "--plan", abs_plan)
        self.assertEqual(rc, 0, out)
        self.assertNotIn(MA.message_head("ledger.plan_unresolved"), out)   # 링크가 그 작업 폴더 기준으로 풀린다
        (wt / "a.md").write_text("a\n", encoding="utf-8")
        (wt / "b.md").write_text("b\n", encoding="utf-8")
        out = run("--root", str(wt), "check")[1]
        self.assertIn(MA.rendered("ledger.check_outside_plan", path="b.md"), out)
        self.assertNotIn(MA.rendered("ledger.check_outside_plan", path="a.md"), out)
        self.assertNotIn(MA.rendered("ledger.check_outside_plan", path="docs_x.md"), out)
        self.assertNotIn("parallel_scheduling", out)


class PlanInBranchWorktree(W21Base):
    """계획서는 «그 가지의 작업 폴더 판» 으로 읽는다 — 등록 글자가 어느 꼴이든([DD-RM-82] · [DD-RM-80] · `Q-606`).

    2026-12-13 `md_to_video` 묶음 «가» · «나» — 원래 작업 폴더의 절대경로로 등록하자 `check` 가 원래 폴더의
    낡은 사본을 읽어, 묶음 자신의 계획서 · 진척과 작업 폴더에서 더한 대상이 «계획 밖» 이 되었다.
    """

    def open_orig_abs(self, targets: str = "`a.md`") -> tuple[Path, str]:
        rel = self.plan("p", targets)                      # 착수 들이기로 원래 폴더에도 첫 꼴이 있다
        self.commit_orig()
        wt = self.repo.worktree("w1")
        run("--root", self.root(), "claim")
        rc, out = run("--root", self.root(), "open-branch", "w1", "--plan", str(self.repo.orig / rel),
                      "--allow-unscheduled", "t")
        self.assertEqual(rc, 0, out)
        return wt, rel

    def grow(self, wt: Path, rel: str, targets: str) -> None:
        """작업 폴더에서만 계획서가 자란다 — 원래 폴더 사본은 첫 꼴 그대로다."""
        (wt / rel).write_text(PLAN.format(targets=targets, deps="없다", chain="없다", edition="안 올린다"),
                              encoding="utf-8")

    def test_original_absolute_plan_reads_branch_copy(self):              # 계획서 2.1 재현
        wt, rel = self.open_orig_abs()
        self.grow(wt, rel, "`a.md` · `c.md`")
        (wt / rel).parent.joinpath("work_task.md").write_text("t\n", encoding="utf-8")
        for f in ("a.md", "b.md", "c.md"):
            (wt / f).write_text("x\n", encoding="utf-8")
        out = run("--root", str(wt), "check")[1]
        for quiet in (rel, "documents/Works/p/work_task.md", "a.md", "c.md"):
            self.assertNotIn(MA.rendered("ledger.check_outside_plan", path=quiet), out)
        self.assertIn(MA.rendered("ledger.check_outside_plan", path="b.md"), out)

    def test_overlap_on_open_reads_branch_copy(self):
        wt, rel = self.open_orig_abs()
        self.grow(wt, rel, "`a.md` · `x.md`")                # 가지에서 더한 대상도 겹침에 든다
        b = self.plan("q", "`x.md`")
        self.commit_orig()
        self.repo.worktree("w2")
        rc, out = run("--root", self.root(), "open-branch", "w2", "--plan", b, "--allow-unscheduled", "t")
        self.assertEqual(rc, L.EXIT_REFUSE, out)
        self.assertIn("x.md", out)

    def test_relative_plan_reads_branch_copy_on_open(self):
        rel = self.plan("p", "`a.md`")
        self.commit_orig()
        wt = self.repo.worktree("w1")
        run("--root", self.root(), "claim")
        self.assertEqual(run("--root", self.root(), "open-branch", "w1", "--plan", rel, "--allow-unscheduled", "t")[0], 0)
        self.grow(wt, rel, "`a.md` · `x.md`")
        b = self.plan("q", "`x.md`")
        self.commit_orig()
        self.repo.worktree("w2")
        rc, out = run("--root", self.root(), "open-branch", "w2", "--plan", b, "--allow-unscheduled", "t")
        self.assertEqual(rc, L.EXIT_REFUSE, out)

    def test_plan_outside_every_worktree_reads_that_path(self):
        far = self.tmp / "elsewhere" / "work_plan.md"
        far.parent.mkdir()
        far.write_text(PLAN.format(targets="`a.md`", deps="없다", chain="없다", edition="안 올린다"), encoding="utf-8")
        wt = self.repo.worktree("w1")
        run("--root", self.root(), "claim")
        self.assertEqual(run("--root", self.root(), "open-branch", "w1", "--plan", str(far), "--allow-unscheduled", "t")[0], 0)
        for f in ("a.md", "b.md"):
            (wt / f).write_text("x\n", encoding="utf-8")
        out = run("--root", str(wt), "check")[1]
        self.assertIn(MA.rendered("ledger.check_outside_plan", path="b.md"), out)
        self.assertNotIn(MA.rendered("ledger.check_outside_plan", path="a.md"), out)

    def test_resolver_maps_original_absolute_to_branch_worktree(self):
        wt, rel = self.open_orig_abs()
        repo, path = L.branch_plan(self.repo.orig, "w1", str(self.repo.orig / rel))
        self.assertEqual(repo.resolve(), wt.resolve())
        self.assertEqual(path.resolve(), (wt / rel).resolve())


class CandidatesQuiet(W21Base):
    """추정 겹은 겹침이 있을 때만 · 아직 없는 파일은 «새로 만듦»(DD-RM-80)."""

    def test_quiet_estimates_and_created_files(self):
        task = self.repo.orig / "documents" / "Project_Task.md"
        task.write_text("| [Q-1]<!--t100000000001--> | 아무 일 | 없다 |\n", encoding="utf-8")
        rel = self.plan("p", "`documents/new_file.md` · `shared.md`")
        self.commit_orig()
        out = run("--root", self.root(), "candidates", "--plan", rel)[1]
        self.assertNotIn("Q-1:", out)
        self.assertIn(MA.rendered("ledger.candidate_new_files", plan=rel, files="documents/new_file.md"), out)
        self.assertFalse(MA.has_parts(out, "ledger.candidate_unresolved"))


class HookW21(W21Base):
    def test_hook_shows_limit_and_wave(self):
        import session_handoff_notice as H
        run("--root", self.root(), "claim")
        rel = self.plan("p", "`a.md`")
        self.commit_orig()
        run("--root", self.root(), "schedule", "--plan", rel)
        run("--root", self.root(), "open-branch", "main", "--plan", rel)
        text = "\n".join(H.ledger_lines(self.repo.orig))
        lim = L.read_limit(self.repo.orig)
        self.assertEqual(lim["value"], 9)
        self.assertIn(MA.rendered("H1.ledger_limit_set", open=1, limit=9, at=lim.get("at"), by=lim.get("by"),
                                  path=L.config_path(self.repo.orig.resolve())), text)   # hook 은 실경로로 찍는다(2026-11-30 Mac 회차)
        self.assertIn(MA.rendered("H1.ledger_wave", wave=1, pos=1, total=1), text)


class RealIssued(unittest.TestCase):
    """실물 저장소에서 발급 최대를 닻 방식으로 읽는다 — 고정값 없이."""

    def test_reads_this_repository(self):
        root = Path(__file__).resolve().parent.parent
        sr, w = L.issued_max(root, "SR", "", "")
        self.assertGreaterEqual(sr, 211)
        oc, w2 = L.issued_max(root, "OC", "", "")
        self.assertEqual(w2, 4)
        self.assertGreaterEqual(oc, 41)

    def test_reads_test_items(self):
        """시험 항목 번호도 같은 닻 함수의 접두로 센다(Q-496 · SR-221) — `IT-45` 는 774차에 들어갔다."""
        root = Path(__file__).resolve().parent.parent
        it, w = L.issued_max(root, "IT", "", "")
        self.assertGreaterEqual(it, 45)
        self.assertEqual(w, 2)


class TestItems(Base):
    """시험 항목 번호(`IT`)도 장부가 발급하고 들이기 검사가 대조한다(Q-496 · [SR-221] · DD-RM-79)."""

    def setUp(self):
        super().setUp()
        self.issued.stop()
        self.issued = mock.patch.object(L, "issued_max", side_effect=lambda o, k, a, f: (
            {"Q": 435, "SR": 208, "OC": 41, "DD": 78, "Phase": 1, "IT": 45}[k], {"OC": 4}.get(k, 2)))
        self.issued.start()
        self.wt = self.repo.worktree("w1")
        run("--root", self.root(), "claim")
        run("--root", self.root(), "open-branch", "w1", "--allow-unscheduled", "시험")

    def write_number(self, alias: str, num: str):
        tag = self.wt / "documents" / "Tag.md"
        tag.write_text(tag.read_text(encoding="utf-8") + ROW.format(a=alias, n=num), encoding="utf-8")
        git(self.wt, "add", "-A")
        git(self.wt, "commit", "-qm", f"use {alias}")

    def test_t1_reserve_it(self):
        rc, out = run("--root", self.root(), "reserve", "IT", "--branch", "w1")
        self.assertEqual((rc, out.strip()), (0, "IT-46"))
        self.assertTrue((self.repo.orig / L.LEDGER / "pending" / "root" / "IT-46.json").is_file())

    def test_t2_two_reserves_follow_ledger(self):
        got = [run("--root", self.root(), "reserve", "IT", "--branch", "w1")[1].strip() for _ in range(2)]
        self.assertEqual(got, ["IT-46", "IT-47"])

    def test_t3_unledgered_test_item_blocked(self):
        self.write_number("IT-46", "100000000046")
        rc, out = run("--root", str(self.wt), "check")
        self.assertEqual(rc, 1, out)
        self.assertIn(MA.rendered("ledger.check_not_mine", alias="IT-46", branch="w1"), out)

    def test_t4_ledgered_test_item_passes(self):
        alias = run("--root", self.root(), "reserve", "IT", "--branch", "w1")[1].strip()
        self.write_number(alias, "100000000046")
        rc, out = run("--root", str(self.wt), "check")
        self.assertEqual(rc, 0, out)


class PlanParser(W21Base):
    """계획서 파서 — 행 이름 · 판 칸의 첫 마디 · 정규화한 경로 · `--plan` 여러 번([DD-RM-80] · [DD-RM-81] · Q-452).

    2026-11-16 재현(임시 복제본): «필요한 번호» 행이 위면 «제공» 이 사라지고, 칸에 인용한 «안 올림» 이 판 올림을
    뒤집고, `documents/../skills/…` 가 `skills/…` 와 겹치지 않아 셋이 오류 없이 빠졌다. `--plan` 두 번은 앞을 버렸다.
    """

    NUM = "100000000009"

    def raw(self, name: str, rows: str) -> str:
        rel = f"documents/Works/{name}/work_plan.md"
        p = self.repo.orig / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("---\ntype: work_plan\n---\n\n# 계획\n\n| 항목 | 내용 |\n|------|------|\n" + rows,
                     encoding="utf-8")
        return rel

    def setUp(self):
        super().setUp()
        skill = self.repo.orig / "skills" / "x"
        skill.mkdir(parents=True)
        (skill / "SKILL.md").write_text("s\n", encoding="utf-8")
        tag = self.repo.orig / "documents" / "Tag.md"
        tag.write_text(tag.read_text(encoding="utf-8")
                       + f"| x §1 | `{self.NUM}` | x §1 |  | 수동 | [SKILL.md](../skills/x/SKILL.md) | x · 시험 | 1 |\n",
                       encoding="utf-8")
        self.a = self.raw("a", (
            f"| **변경 대상** | 스킬 [x §1]<!--r{self.NUM}--> 한 구절 |\n"
            "| **필요한 번호** | Phase 1(`skills/x`) |\n"
            "| **제공 · 필요** | 제공 — `newcmd` · 필요 — 없다 |\n"
            "| **사슬 항목** | 없다 |\n"
            "| **판 올림 예측** | 올린다 — 한 판 · 같은 물결의 묶음 나는 «안 올림» 예측이다 |\n"))
        self.b = self.plan("b", "`skills/x/SKILL.md`", deps="제공 — 없다 · 필요 — `newcmd`",
                           edition="올린다 — 한 판")
        self.commit_orig()
        run("--root", self.root(), "claim")

    def test_rows_found_by_name(self):
        rows = L.plan_rows(self.repo.orig / self.a)
        self.assertEqual(L.plan_deps(rows), ({"newcmd"}, set()))

    def test_edition_read_from_first_phrase(self):
        self.assertIs(L.plan_bumps({"판 올림 예측": " 올린다 — 한 판 · 남은 «안 올림» 이다 "}), True)
        self.assertIs(L.plan_bumps({"판 올림 예측": " 안 올림 — 남의 예측은 «올린다» "}), False)
        self.assertIsNone(L.plan_bumps({"판 올림 예측": " 모름 — 판정은 들이기에서 "}))
        self.assertIsNone(L.plan_bumps({"판단": " 올린다 "}))

    def test_edition_row_found_by_exact_name(self):
        """«판 올림 예측» 행은 이름이 «같은» 행이다 — 그 낱말을 품은 다른 행은 읽지 않는다([DD-RM-81] · Q-567).

        행 차례만으로 판정이 바뀌면 안 된다 — «판 올림 때 더할 파일» 이 앞에 와 «판정 못 함» 이 났다(2026-12-05 실측).
        """
        self.assertIs(L.plan_bumps({"판 올림 때 더할 파일": " 없다 — 판을 안 올린다 ",
                                    "판 올림 예측": " 올린다 — 한 판 "}), True)
        self.assertIsNone(L.plan_bumps({"판 올림 실제 횟수": " 올린다 — 한 번 "}))
        self.assertIs(L.plan_bumps({"판 올림": " 안 올림 — 옛 꼴 행 이름 "}), False)
        self.assertIs(L.plan_bumps({"판 올림 예측 (edition forecast)": " 올림 — 끝 병기 "}), True)

    def test_tag_path_normalized(self):
        self.assertEqual(L.num_paths(self.repo.orig)[self.NUM], "skills/x/SKILL.md")

    def test_schedule_keeps_dependency_overlap_and_both_bumps(self):
        rc, out = run("--root", self.root(), "schedule", "--plan", self.a, self.b)
        self.assertEqual(rc, 0, out)
        s = L.read_json(L.pend(self.repo.orig) / L.SCHEDULE)
        wave = {p: i for i, w in enumerate(s["waves"]) for p in w}
        self.assertLess(wave[self.a], wave[self.b], out)          # 제공 · 같은 파일 — A 가 앞 물결
        self.assertIn(MA.rendered("ledger.schedule_bumps", plans=self.a + ", " + self.b), out)

    def test_plan_given_twice_keeps_both(self):
        rc, out = run("--root", self.root(), "schedule", "--plan", self.a, "--plan", self.b)
        self.assertEqual(rc, 0, out)
        self.assertEqual(L.read_json(L.pend(self.repo.orig) / L.SCHEDULE)["plans"], [self.a, self.b])

    def test_undecided_edition_is_said(self):
        c = self.plan("c", "`c.md`", edition="모름 — 판정은 들이기에서")
        rc, out = run("--root", self.root(), "schedule", "--plan", c)
        self.assertEqual(rc, 0, out)
        self.assertIn(MA.message_head("ledger.schedule_bump_unknown") + " " + c, out)

    def test_tag_target_is_not_outside_plan(self):
        wt = self.repo.worktree("w1")
        run("--root", self.root(), "open-branch", "w1", "--plan", self.a, "--allow-unscheduled", "t")
        (wt / "skills" / "x" / "SKILL.md").write_text("t\n", encoding="utf-8")
        rc, out = run("--root", str(wt), "check")
        self.assertEqual(rc, 0, out)
        self.assertNotIn(MA.rendered("ledger.check_outside_plan", path="skills/x/SKILL.md"), out)


class PlanGaps(W21Base):
    """«계획 밖» 판정 틈 넷([DD-RM-79] · [DD-RM-80] · [DD-RM-82] · 2026-11-18 묶음 `ledger_plan_gaps`).

    틈 1 — 같은 이름의 머리글 행이 여럿이면 첫 행만 읽었다(md_to_video 묶음 D 의 «변경 대상» 넷 행).
    틈 2 — «/» 없는 아직 없는 이름(지울 루트 `AGENTS.md`)이 «못 푼 것» 이 되었다(triangle_game `Q-229`).
    틈 3 — 계획서의 «들이기 단계에서 고칠 공유 파일» 행을 읽지 않고 고정 목록만 보았다.
    틈 4 — `.ledger/pending/` 이 무시 규칙에 없어도 알리지 않았다(md_to_video 2026-11-18 묶음 C).
    """

    SHARED = "| **들이기 단계에서 고칠 공유 파일** | {shared} |\n"

    def raw(self, name: str, rows: str) -> str:
        rel = f"documents/Works/{name}/work_plan.md"
        p = self.repo.orig / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("---\ntype: work_plan\n---\n\n# 계획\n\n| 항목 | 내용 |\n|------|------|\n" + rows,
                     encoding="utf-8")
        return rel

    def open_with(self, rel: str, branch: str = "w1") -> Path:
        self.commit_orig()
        wt = self.repo.worktree(branch)
        run("--root", self.root(), "claim")
        rc, out = run("--root", self.root(), "open-branch", branch, "--plan", rel, "--allow-unscheduled", "t")
        self.assertEqual(rc, 0, out)
        return wt

    # ── 틈 1 ──
    def test_rows_of_same_name_are_joined(self):
        rel = self.raw("g1", "| **변경 대상** | `a.md` |\n| **변경 대상** | `b.md` |\n")
        cell = L.plan_rows(self.repo.orig / rel)["변경 대상"]
        self.assertIn("`a.md`", cell)
        self.assertIn("`b.md`", cell)
        files, _ = L.plan_targets(self.repo.orig, self.repo.orig / rel, {})
        self.assertEqual(files & {"a.md", "b.md"}, {"a.md", "b.md"})

    def test_second_target_row_is_inside_plan(self):
        wt = self.open_with(self.raw("g1", "| **변경 대상** | `a.md` |\n| **변경 대상** | `b.md` |\n"))
        (wt / "b.md").write_text("b\n", encoding="utf-8")
        out = run("--root", str(wt), "check")[1]
        self.assertNotIn(MA.rendered("ledger.check_outside_plan", path="b.md"), out)

    # ── 틈 2 ──
    def test_missing_root_name_with_extension_is_a_path(self):
        rel = self.raw("g2", "| **변경 대상** | `AGENTS.md`(지운다) · `.editorconfig` · "
                             "`number_ledger.base_branch` · `v8.306` |\n")
        files, loose = L.plan_targets(self.repo.orig, self.repo.orig / rel, {})
        self.assertIn("AGENTS.md", files)
        self.assertIn(".editorconfig", files)
        self.assertNotIn("AGENTS.md", loose)
        self.assertFalse({"number_ledger.base_branch", "v8.306"} & files)   # 함수 이름 · 판 번호는 파일이 아니다

    # ── 틈 3 ──
    def test_shared_row_is_inside_plan(self):
        rel = self.raw("g3", "| **변경 대상** | `a.md` |\n" + self.SHARED.format(
            shared="`documents/glossary_candidates.md`(생성물) · `.gitignore` · `docs_dir/`"))
        wt = self.open_with(rel)
        for f in ("documents/glossary_candidates.md", ".gitignore", "docs_dir/x.md", "documents/Tag.md", "c.md"):
            (wt / f).parent.mkdir(parents=True, exist_ok=True)
            (wt / f).write_text("x\n", encoding="utf-8")
        out = run("--root", str(wt), "check")[1]
        for f in ("documents/glossary_candidates.md", ".gitignore", "docs_dir/x.md"):
            self.assertNotIn(MA.rendered("ledger.check_outside_plan", path=f), out)
        self.assertNotIn(MA.rendered("ledger.check_outside_plan", path="documents/Tag.md"), out)          # 고정 목록은 행이 있어도 깔린다
        self.assertIn(MA.rendered("ledger.check_outside_plan", path="c.md"), out)

    def test_shared_row_is_not_overlap(self):
        a = self.raw("g3a", "| **변경 대상** | `a.md` |\n" + self.SHARED.format(shared="`shared.md`"))
        files, _ = L.plan_targets(self.repo.orig, self.repo.orig / a, {})
        self.assertNotIn("shared.md", files)
        b = self.raw("g3b", "| **변경 대상** | `shared.md` |\n")
        self.open_with(a)
        rc, out = run("--root", self.root(), "open-branch", "w2", "--plan", b, "--allow-unscheduled", "t")
        self.assertEqual(rc, 0, out)

    # ── 틈 4 ──
    def test_claim_and_open_branch_say_pending_not_ignored(self):
        (self.repo.orig / ".gitignore").write_text(".surface_check.json\n", encoding="utf-8")
        rel = self.raw("g4", "| **변경 대상** | `a.md` |\n")
        self.commit_orig()
        rc, out = run("--root", self.root(), "claim")
        self.assertEqual(rc, 0, out)
        self.assertTrue(MA.has_parts(out, "ledger.unignored"))
        self.assertIn(".ledger/pending/", out)
        rc, out = run("--root", self.root(), "open-branch", "w1", "--plan", rel, "--allow-unscheduled", "t")
        self.assertEqual(rc, 0, out)
        self.assertTrue(MA.has_parts(out, "ledger.unignored"))
        self.assertNotIn(".ledger/pending/", (self.repo.orig / ".gitignore").read_text(encoding="utf-8"))

    def test_quiet_when_pending_ignored(self):
        rc, out = run("--root", self.root(), "claim")
        self.assertEqual(rc, 0, out)
        self.assertFalse(MA.has_parts(out, "ledger.unignored"))


class FolderTarget(W21Base):
    """«변경 대상» 의 «/» 로 끝나는 백틱은 폴더 대상 — 그 아래 경로를 품는다([DD-RM-80] · [DD-RM-82] · `Q-491`).

    번호 받을 Phase 파일 이름을 계획 단계에는 모른다 — 폴더를 글자 하나로 읽어
    2026-11-19 두 묶음(Phase 268 · 239)이 번호를 받은 뒤 «변경 대상» 에 파일 행을 손으로 더했다.
    """

    SHARED, raw, open_with = PlanGaps.SHARED, PlanGaps.raw, PlanGaps.open_with   # 상속하면 그 시험까지 다시 돈다

    def test_folder_target_reads_as_prefix(self):
        files, loose = L.plan_targets(self.repo.orig, self.repo.orig / self.raw("u", "| **변경 대상** | `docs/ft/` |\n"), {})
        self.assertIn("docs/ft/", files)
        self.assertFalse(loose)
        self.assertEqual(L.overlap({"docs/ft/"}, {"docs/ft/phase_9.md"}), {"docs/ft/phase_9.md"})
        self.assertEqual(L.overlap({"docs/ft/phase_9.md"}, {"docs/ft/"}), {"docs/ft/phase_9.md"})
        self.assertEqual(L.overlap({"docs/"}, {"docs/ft/"}), {"docs/ft/"})       # 폴더끼리 — 품으면 겹친다
        self.assertFalse(L.overlap({"docs/ft/"}, {"docs/ftx.md", "docs/f"}))     # 글자 접두가 아니라 경로 접두다

    # T1
    def test_file_under_folder_target_is_inside_plan(self):
        wt = self.open_with(self.raw("t1", "| **변경 대상** | `docs/ft/`(새 Phase — 번호는 장부) |\n"))
        for f in ("docs/ft/phase_9.md", "c.md"):
            (wt / f).parent.mkdir(parents=True, exist_ok=True)
            (wt / f).write_text("x\n", encoding="utf-8")
        out = run("--root", str(wt), "check")[1]
        self.assertNotIn(MA.rendered("ledger.check_outside_plan", path="docs/ft/phase_9.md"), out)
        self.assertIn(MA.rendered("ledger.check_outside_plan", path="c.md"), out)

    # T2
    def test_folder_plan_overlaps_file_plan_on_open(self):
        self.open_with(self.raw("t2a", "| **변경 대상** | `docs/ft/` |\n"))
        b = self.raw("t2b", "| **변경 대상** | `docs/ft/phase_9.md` |\n")
        rc, out = run("--root", self.root(), "open-branch", "w2", "--plan", b, "--allow-unscheduled", "t")
        self.assertEqual(rc, L.EXIT_REFUSE, out)
        self.assertIn("docs/ft/phase_9.md", out)

    # T3
    def test_schedule_puts_folder_and_file_in_other_waves(self):
        a = self.raw("t3a", "| **변경 대상** | `docs/ft/` |\n")
        b = self.raw("t3b", "| **변경 대상** | `docs/ft/phase_9.md` |\n")
        self.commit_orig()
        run("--root", self.root(), "claim")
        rc, out = run("--root", self.root(), "schedule", "--plan", a, b)
        self.assertEqual(rc, 0, out)
        s = L.read_json(L.pend(self.repo.orig) / L.SCHEDULE)
        wave = {p: i for i, w in enumerate(s["waves"]) for p in w}
        self.assertNotEqual(wave[a], wave[b], out)

    # T4
    def test_actual_change_overlaps_folder_plan(self):
        b = self.raw("t4", "| **변경 대상** | `docs/ft/` |\n")
        self.commit_orig()
        wt = self.repo.worktree("w1")
        (wt / "docs/ft").mkdir(parents=True)
        (wt / "docs/ft/phase_9.md").write_text("x\n", encoding="utf-8")
        git(wt, "add", "-A")
        git(wt, "commit", "-qm", "w1")
        run("--root", self.root(), "claim")
        self.assertEqual(run("--root", self.root(), "open-branch", "w1", "--allow-unscheduled", "t")[0], 0)
        rc, out = run("--root", self.root(), "open-branch", "w2", "--plan", b, "--allow-unscheduled", "t")
        self.assertEqual(rc, L.EXIT_REFUSE, out)
        self.assertIn("docs/ft/phase_9.md", out)

    # T5
    def test_folder_without_slash_is_not_a_folder_target(self):
        (self.repo.orig / "docs/ft").mkdir(parents=True)
        (self.repo.orig / "docs/ft/old.md").write_text("x\n", encoding="utf-8")
        wt = self.open_with(self.raw("t5", "| **변경 대상** | `docs/ft` |\n"))
        (wt / "docs/ft/phase_9.md").write_text("x\n", encoding="utf-8")
        self.assertIn(MA.rendered("ledger.check_outside_plan", path="docs/ft/phase_9.md"), run("--root", str(wt), "check")[1])

    # T6 — 공유 행의 폴더 접두는 `test_shared_row_is_inside_plan` · `test_shared_row_is_not_overlap` 가 지킨다
    def test_shared_row_folder_not_doubled(self):
        rel = self.raw("t6", "| **변경 대상** | `a.md` |\n" + self.SHARED.format(shared="`docs_dir/`"))
        _, dirs = L.plan_shared(self.repo.orig, self.repo.orig / rel, {})
        self.assertIn("docs_dir/", dirs)
        self.assertFalse([d for d in dirs if d.endswith("//")])


class ChainItems(W21Base):
    """«사슬 항목» 겹침이 시험 항목 · 조사 붙은 번호를 읽는다([DD-RM-81] §25.7 · Q-506)."""

    def waves(self, chain_a: str, chain_b: str) -> tuple[dict, str, str, str]:
        a = self.plan("ca", "`a.md`", chain=chain_a)
        b = self.plan("cb", "`b.md`", chain=chain_b)
        self.commit_orig()
        run("--root", self.root(), "claim")
        rc, out = run("--root", self.root(), "schedule", "--plan", a, b)
        self.assertEqual(rc, 0, out)
        s = L.read_json(L.pend(self.repo.orig) / L.SCHEDULE)
        return {p: i for i, w in enumerate(s["waves"]) for p in w}, a, b, out

    def test_same_test_item_goes_to_other_waves(self):
        wave, a, b, out = self.waves("고침 — IT-45", "고침 — IT-45 · DD-RM-81 은 안 고침")
        self.assertNotEqual(wave[a], wave[b], out)

    def test_different_test_items_share_a_wave(self):
        wave, a, b, out = self.waves("고침 — IT-45", "고침 — IT-46")
        self.assertEqual(wave[a], wave[b], out)

    def test_particle_suffixed_number_is_read(self):
        wave, a, b, out = self.waves("SR-12의 본문을 고친다", "고침 — SR-12")
        self.assertNotEqual(wave[a], wave[b], out)

    def test_number_boundaries(self):
        got = L.plan_chain({"사슬 항목": "SR-12의 · XSR-7 · SR-123 · DD-RM-81 행 · OC-0041 · IT-45을 · DD-rm-9"})
        self.assertEqual(got, {"SR-12", "SR-123", "DD-RM-81", "OC-0041", "IT-45"})


class EnglishRowNames(unittest.TestCase):
    """장부가 읽는 계획서 머리글 행 이름은 표 `label.*` 이다 — 문서 언어 낱말과 한국어 낱말을 함께 받는다(DD-RM-91).

    🔴 칸의 값(«올림» · «안 올림»)은 구조 낱말이 아니라 값이라 옮기지 않는다 — 행 이름만 영어로 읽힌다.
    """

    def setUp(self):
        L.SW.bind("en")
        self.addCleanup(L.SW.bind, L.SW.BASE_LANGUAGE)

    def test_four_rows_read_by_english_name(self):
        rows = {"Provides · Needs": " Provides — `newcmd` · Needs — `oldcmd` ",
                "Chain Items": " SR-12 · IT-45 ",
                "Edition Bump Forecast": " 올린다 — 한 판 "}
        self.assertEqual(L.plan_deps(rows), ({"newcmd"}, {"oldcmd"}))
        self.assertEqual(L.plan_chain(rows), {"SR-12", "IT-45"})
        self.assertIs(L.plan_bumps(rows), True)

    def test_korean_names_still_read_when_bound_to_english(self):
        rows = {"제공 · 필요": " 제공 — `a` · 필요 — 없다 ", "사슬 항목": " DD-RM-91 "}
        self.assertEqual(L.plan_deps(rows), ({"a"}, set()))
        self.assertEqual(L.plan_chain(rows), {"DD-RM-91"})

    def test_shared_row_by_english_name(self):
        with tempfile.TemporaryDirectory() as td:
            plan = Path(td) / "work_plan.md"
            plan.write_text("| **Shared Files Fixed at Landing** | `docs_dir/` |\n", encoding="utf-8")
            _, dirs = L.plan_shared(Path(td), plan, {})
        self.assertIn("docs_dir/", dirs)


class NewFeature(W21Base):
    """새 Feature 의 첫 Phase — 계획서 «변경 대상» 에 그 Feature 아래 경로가 있으면 받는다([DD-RM-79] · `Q-518`).

    병렬 가지가 만드는 새 Feature 는 들이기 전에는 원래 작업 폴더에 없다 — 폴더만 보고 거부해
    2026-11-20 묶음 2-1 에서 조정자가 원래 작업 폴더에 빈 폴더를 잠깐 만들어 발급했다.
    """

    raw, open_with = PlanGaps.raw, PlanGaps.open_with   # 상속하면 그 시험까지 다시 돈다
    NEW = "documents/Implementation/U/New"

    def setUp(self):
        super().setUp()
        # Phase 만 실물로 센다 — 없는 Feature 폴더에서 «최대 + 1» 이 1 인지가 이 묶음의 몫이다
        self.issued.stop()
        real, fixed = L.issued_max, self.issued.kwargs["side_effect"]
        self.issued = mock.patch.object(L, "issued_max", side_effect=lambda o, k, a, f: (
            real(o, k, a, f) if k == "Phase" else fixed(o, k, a, f)))
        self.issued.start()

    def reserve(self, branch: str = "w1", feature: str = "U/New") -> tuple[int, str]:
        return run("--root", self.root(), "reserve", "Phase", "--branch", branch, "--feature", feature)

    def test_folder_target_issues_first_phase(self):
        self.open_with(self.raw("n1", f"| **변경 대상** | `{self.NEW}/feature_task/`(새 Phase — 번호는 장부) |\n"))
        rc, out = self.reserve()
        self.assertEqual(rc, 0, out)
        self.assertIn("Phase-U.New-1", out)

    def test_file_under_feature_is_enough(self):
        self.open_with(self.raw("n2", f"| **변경 대상** | `{self.NEW}/feature_plan.md`(새 Feature) |\n"))
        rc, out = self.reserve()
        self.assertEqual(rc, 0, out)
        self.assertIn("Phase-U.New-1", out)

    def test_new_feature_not_in_plan_refused(self):
        self.open_with(self.raw("n3", "| **변경 대상** | `a.md` |\n"))
        rc, out = self.reserve()
        self.assertEqual(rc, L.EXIT_REFUSE, out)
        self.assertIn("U/F", out)                                  # 있는 Feature 를 찍는다
        self.assertTrue(MA.has_parts(out, "ledger.feature_missing"))   # 새 Feature 면 계획서에 적는 길
        self.assertIn("open-branch", out)
        self.assertEqual(L.entries(self.repo.orig, committed=False), [])

    def test_path_form_refused_even_if_planned(self):
        self.open_with(self.raw("n4", f"| **변경 대상** | `{self.NEW}/feature_task/` |\n"))
        rc, out = self.reserve(feature=self.NEW)                   # 2026-11-14 꼴 실수 — 두 마디가 아니다
        self.assertEqual(rc, L.EXIT_REFUSE, out)
        self.assertEqual(L.entries(self.repo.orig, committed=False), [])

    def test_two_branches_same_new_feature(self):
        row = f"| **변경 대상** | `{self.NEW}/feature_task/` |\n"
        self.open_with(self.raw("n5a", row))
        b = self.raw("n5b", row)
        self.commit_orig()
        self.repo.worktree("w2")
        rc, out = run("--root", self.root(), "open-branch", "w2", "--plan", b,
                      "--allow-unscheduled", "t", "--allow-overlap", "t")
        self.assertEqual(rc, 0, out)
        self.assertIn("Phase-U.New-1", self.reserve("w1")[1])
        rc, out = self.reserve("w2")
        self.assertEqual(rc, 0, out)
        self.assertIn("Phase-U.New-2", out)                        # 커밋 전 장부를 세어 겹치지 않는다

    def test_new_feature_planned_only_in_branch_copy(self):               # Q-606 — 원래 폴더 절대경로 등록
        rel = self.raw("n7", "| **변경 대상** | `a.md` |\n")
        self.commit_orig()
        wt = self.repo.worktree("w1")
        run("--root", self.root(), "claim")
        rc, out = run("--root", self.root(), "open-branch", "w1", "--plan", str(self.repo.orig / rel),
                      "--allow-unscheduled", "t")
        self.assertEqual(rc, 0, out)
        (wt / rel).write_text("---\ntype: work_plan\n---\n\n# 계획\n\n| 항목 | 내용 |\n|------|------|\n"
                              f"| **변경 대상** | `a.md` · `{self.NEW}/feature_task/` |\n", encoding="utf-8")
        rc, out = self.reserve()
        self.assertEqual(rc, 0, out)
        self.assertIn("Phase-U.New-1", out)

    def test_reserved_phase_passes_check(self):
        wt = self.open_with(self.raw("n6", f"| **변경 대상** | `{self.NEW}/feature_task/` |\n"))
        self.assertEqual(self.reserve()[0], 0)
        p = wt / self.NEW / "feature_task" / "phase_01.md"
        p.parent.mkdir(parents=True)
        p.write_text("x\n", encoding="utf-8")
        rc, out = run("--root", str(wt), "check")
        self.assertEqual(rc, 0, out)                               # 묶음 2-1 에서 «장부 밖» 이던 자리
        self.assertIn(MA.message_head("ledger.check_pass"), out)


if __name__ == "__main__":
    unittest.main()
