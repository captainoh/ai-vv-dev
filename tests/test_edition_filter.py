# -*- coding: utf-8 -*-
"""판 거름 — 아직 밟지 않은 판의 검사로 실패하지 않고, 통과로도 안 보인다 (DD-RM-65 · SR-188 · SR-189).

🔴 **출발은 실패다** — 판 `v8.279` 의 새 대조가 따르는 저장소 넷을 그 자리에서 실패시켰다.
   맨 앞 대조군이 그 처지다: 판이 낮고 `SDD` 는 있고 `metrics.md` 가 없다.

🔴 **거짓 통과가 더 위험하다** — 그래서 «그 줄에 `통과` 가 없다» 를 따로 잰다.
   종료 코드만 재면 거름이 다 숨겨도 초록이다.
"""

from __future__ import annotations

import contextlib
import io
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import helpers  # noqa: F401 — `scripts/` · `hooks/` 를 sys.path 에 넣는다

sys.path.insert(0, str(Path(__file__).resolve().parent))
import message_assert as MA  # noqa: E402 — 출력은 «이름» 으로 단언한다

#: 요약의 «판 거름» 낱말 — 사전의 문장에서 뽑는다(그 언어의 표지).
HELD_MARK = MA.message_parts("check_all.step_held")[0].split(" — ")[0]
PASS = MA.rendered("check_all.pass")

import check_all as A
import check_docs as C
import doc_check_notice as D
import edition_step as E
import session_close_notice as H
from check_docs import Finding

STEP = "18) «미정» 목록"
SDD = "---\ntype: sdd\nupdated: 2026-11-07\nstatus: draft\n---\n\n# 설계\n\n본문.\n"


def _config(root: Path, edition: str | None) -> None:
    root.mkdir(parents=True, exist_ok=True)
    data = {} if edition is None else {"doc_system_version": edition}
    (root / ".doccheck.json").write_bytes((json.dumps(data) + "\n").encode("utf-8"))


def _fault(root: Path) -> None:
    """그때의 처지 — `SDD` 는 있고 `metrics.md` 가 없다."""
    d = root / "documents" / "SDD"
    d.mkdir(parents=True, exist_ok=True)
    (d / "000_SDD_x.md").write_bytes(SDD.encode("utf-8"))


def _summary(root: Path, *flags: str, only=STEP, crash: bool = False) -> tuple[int, str]:
    """`check_all.main` 을 돌린다 — 그 단계 하나만 실물이고 나머지는 통과로 둔다."""
    real = A.run_one

    def fake(label, script, opts, r):
        if label != only:
            return label, 0, ""
        if crash:
            return label, 1, "Traceback (most recent call last):\n  File x\nImportError: 로더 결함\n"
        return real(label, script, opts, r)

    buf = io.StringIO()
    argv = ["check_all.py", "--root", str(root), *flags]
    with mock.patch.object(A, "run_one", fake), mock.patch.object(sys, "argv", argv), \
            contextlib.redirect_stdout(buf):
        rc = A.main()
    return rc, buf.getvalue()


def _row(out: str, label: str = STEP) -> str:
    shown = MA.rendered(A.STEP_NAMES[label])
    return next(line for line in out.splitlines() if line.strip().startswith(shown))


class TestStepHeld(unittest.TestCase):
    """단계 층 — `v8.279` 의 실패를 재현한다."""

    def setUp(self):
        self._td = tempfile.TemporaryDirectory()
        self.root = Path(self._td.name)
        _fault(self.root)

    def tearDown(self):
        self._td.cleanup()

    def test_the_old_failure_is_held_and_does_not_look_like_a_pass(self):
        """🔴 그때의 처지 — 판 거름 · 종료 0 · 그 줄에 `통과` 없음 · 끝 블록."""
        _config(self.root, "v8.278")
        rc, out = _summary(self.root)
        self.assertEqual(rc, 0)
        row = _row(out)
        self.assertNotIn(PASS, row)
        self.assertIn(MA.rendered("check_all.step_held", rc=1, low="v8.278", since="v8.279"), row)
        self.assertIn(MA.rendered("check_all.held_head", count=1), out)
        self.assertIn("--next", out)

    def test_after_walking_that_edition_it_fails(self):
        _config(self.root, "v8.279")
        rc, out = _summary(self.root)
        self.assertEqual(rc, 1)
        self.assertIn(MA.rendered("check_all.findings", rc=1), _row(out))
        self.assertNotIn(HELD_MARK, out)

    def test_the_spec_repo_always_fails(self):
        _config(self.root, "v8.278")
        (self.root / "documents" / "documentation_system").mkdir()
        rc, out = _summary(self.root)
        self.assertEqual(rc, 1)
        self.assertNotIn(HELD_MARK, _row(out))

    def test_unknown_edition_is_not_folded_into_low(self):
        for edition in (None, "8.278", "v8"):
            with self.subTest(edition=edition):
                _config(self.root, edition)
                rc, out = _summary(self.root)
                self.assertEqual(rc, 1)
                self.assertNotIn(HELD_MARK, _row(out))

    def test_a_crashed_checker_fails_at_a_low_edition(self):
        """🔴 판 `v8.279` 의 로더 결함 — 종료 코드만 보면 그것도 판 탓이 된다."""
        _config(self.root, "v8.278")
        rc, out = _summary(self.root, crash=True)
        self.assertEqual(rc, 1)
        self.assertIn(MA.rendered("check_all.findings", rc=1), _row(out))

    def test_nothing_found_stays_a_plain_pass(self):
        """갖춘 저장소에서는 그 줄이 늘지 않는다."""
        _config(self.root, "v8.278")
        (self.root / "documents" / "SDD" / "000_SDD_x.md").unlink()
        rc, out = _summary(self.root)
        self.assertEqual(rc, 0)
        self.assertIn(PASS, _row(out))
        self.assertNotIn(HELD_MARK, out)

    def test_quiet_keeps_the_end_block(self):
        _config(self.root, "v8.278")
        rc, out = _summary(self.root, "--quiet")
        self.assertEqual(rc, 0)
        self.assertIn(MA.rendered("check_all.held_head", count=1), out)

    def test_serial_gives_the_same_marks(self):
        _config(self.root, "v8.278")
        self.assertEqual(_row(_summary(self.root)[1]), _row(_summary(self.root, "--serial")[1]))

    def test_body_output_is_not_cut(self):
        """세지 않은 지적의 본문이 줄지 않고 나온다."""
        _config(self.root, "v8.278")
        out = _summary(self.root)[1]
        self.assertIn(f"======== {MA.rendered(A.STEP_NAMES[STEP])} ========", out)
        self.assertIn("--check 없이 다시 실행할 것", out)


class TestManyRoots(unittest.TestCase):
    """여러 루트 — 보완 1. 위 루트의 단계가 걸러진 채 커밋되지 않게 한다."""

    def setUp(self):
        self._td = tempfile.TemporaryDirectory()
        self.root = Path(self._td.name)
        _fault(self.root)
        self.mod = self.root / "backend"
        (self.mod / "documents").mkdir(parents=True)

    def tearDown(self):
        self._td.cleanup()

    def test_top_walked_first_is_held_and_names_the_low_root(self):
        """위 루트를 먼저 밟았다 — 판 거름 + 낮은 루트 + 다시 돌리라는 안내."""
        _config(self.root, "v8.279")
        _config(self.mod, "v8.278")
        rc, out = _summary(self.root)
        self.assertEqual(rc, 0)
        self.assertNotIn(PASS, _row(out))
        self.assertIn(MA.rendered("check_all.step_held", rc=1, low="v8.278", since="v8.279"), _row(out))
        self.assertIn(MA.rendered("check_all.low_roots", roots="backend (v8.278)"), out)

    def test_modules_first_then_top_fails_for_real(self):
        """module 부터 밟았다 — 위 루트까지 올리면 위 루트의 지적이 실패로 남는다."""
        _config(self.root, "v8.279")
        _config(self.mod, "v8.279")
        rc, out = _summary(self.root)
        self.assertEqual(rc, 1)
        self.assertIn(MA.rendered("check_all.findings", rc=1), _row(out))
        self.assertNotIn(MA.message_head("check_all.low_roots"), out)

    def test_module_unknown_is_not_held(self):
        _config(self.root, "v8.278")
        _config(self.mod, None)
        rc, out = _summary(self.root)
        self.assertEqual(rc, 1)
        self.assertNotIn(HELD_MARK, _row(out))

    def test_module_run_sees_itself_only(self):
        """module 회차는 위 루트를 안 본다 — `find_doc_roots` 의 뜻 그대로다."""
        _config(self.root, "v8.278")
        _config(self.mod, "v8.279")
        _fault(self.mod)
        subprocess.run(["git", "init", "-q"], cwd=str(self.root), check=True)
        subprocess.run(["git", "add", "-A"], cwd=str(self.root), check=True)
        rc, _ = _summary(self.mod)
        self.assertEqual(rc, 1)


class TestEditionNumbers(unittest.TestCase):
    """판은 숫자 둘로 견준다 — 보완 4."""

    def test_numbers_not_letters(self):
        self.assertLess(C.edition_num("v8.99"), C.edition_num("v8.100"))
        self.assertLess(C.edition_num("v8.100"), C.edition_num("v9.0"))

    def test_shape_mismatch_is_unknown(self):
        for text in (None, "", "8.1", "v8", "v8.1x", "latest"):
            with self.subTest(text=text):
                self.assertIsNone(C.edition_num(text))

    def test_step_compares_as_numbers(self):
        rows = [(Path("."), (8, 100))]
        with mock.patch.dict(A.STEP_SINCE, {"x": "v8.99"}, clear=True):
            self.assertFalse(A.step_held("x", 1, "", rows))      # 밟은 저장소는 안 거른다
        rows = [(Path("."), (8, 99))]
        with mock.patch.dict(A.STEP_SINCE, {"x": "v8.100"}, clear=True):
            self.assertTrue(A.step_held("x", 1, "", rows))

    def test_code_compares_as_numbers(self):
        f = Finding("W99", "documents/a.md", 1, "m")
        with tempfile.TemporaryDirectory() as td, mock.patch.dict(C.CODE_SINCE, {"W99": "v8.99"}, clear=True):
            root = Path(td)
            _config(root, "v8.100")
            self.assertEqual(C.split_held(root, [f]), ([f], []))
            _config(root, "v8.98")
            self.assertEqual(C.split_held(root, [f]), ([], [(f, "v8.99")]))


def _docs_main(root: Path, *flags: str, findings=None) -> tuple[int, str]:
    """`check_docs.main` 을 돌린다 — 지적은 넣어 주고 나머지 코드는 그대로다.

    🔴 명령줄 입구는 `run_scattered` 를 부른다(`Q-434` · 감시 설계 `§2.3`) — 지적을 넣는 자리가 거기다.
    """
    found = findings if findings is not None else []
    buf = io.StringIO()
    argv = ["check_docs.py", "--root", str(root), *flags]
    with mock.patch.object(C, "run_scattered",
                           side_effect=lambda r, *a, **k: list(found(r) if callable(found) else found)), \
            mock.patch.object(sys, "argv", argv), contextlib.redirect_stdout(buf):
        rc = C.main()
    return rc, buf.getvalue()


class TestCodeHeld(unittest.TestCase):
    """코드 층 — 그 지적이 든 루트의 판으로 가른다."""

    W = Finding("W99", "documents/a.md", 1, "새 경고", "까닭")
    Z = Finding("E99", "documents/b.md", 2, "새 오류")

    def setUp(self):
        self._td = tempfile.TemporaryDirectory()
        self.root = Path(self._td.name).resolve()   # 검사기 입구가 루트를 실경로로 풀어 넘긴다 — 가짜 지적 함수가 그것과 견준다(2026-11-30 Mac 회차)
        (self.root / "documents").mkdir()
        p = mock.patch.dict(C.CODE_SINCE, {"W99": "v8.279", "E99": "v8.280"}, clear=True)
        p.start()
        self.addCleanup(p.stop)
        self.addCleanup(self._td.cleanup)

    def test_low_edition_does_not_fail_and_names_the_edition(self):
        """표지 줄 · 코드마다 그 판 · `문제 없음` 만 내지 않는다."""
        _config(self.root, "v8.278")
        rc, out = _docs_main(self.root, findings=[self.W, self.Z])
        self.assertEqual(rc, 0)
        self.assertIn("[판 거름] 거른 지적 2건 · 이 저장소 v8.278 · 가장 이른 판 v8.279 부터", out)
        self.assertIn("[W99] W99 — 1건 · 이 코드 v8.279 부터", out)
        self.assertIn("[E99] E99 — 1건 · 이 코드 v8.280 부터", out)
        self.assertIn("documents/a.md:1", out)
        self.assertIn("새 경고   ← 까닭", out)
        self.assertNotIn("  문제 없음\n", out)
        self.assertIn("거른 지적 말고는 문제 없음", out)

    def test_after_walking_an_error_fails(self):
        _config(self.root, "v8.280")
        rc, out = _docs_main(self.root, findings=[self.Z])
        self.assertEqual(rc, 1)
        self.assertNotIn("[판 거름]", out)

    def test_baseline_does_not_freeze_a_held_warning(self):
        """🔴 낮은 판에서 굳으면 그 판을 밟을 때 «늘었다» 가 안 난다."""
        _config(self.root, "v8.278")
        _docs_main(self.root, "--update-baseline", findings=[self.W])
        base = json.loads((self.root / "documents" / C.BASELINE_NAME).read_text(encoding="utf-8"))
        self.assertNotIn("W99", base["counts"])
        rc, out = _docs_main(self.root, findings=[self.W])
        self.assertEqual(rc, 0)
        _config(self.root, "v8.279")
        rc, out = _docs_main(self.root, findings=[self.W])
        self.assertEqual(rc, 1)
        self.assertIn("🔴 [W99]", out)

    def test_each_root_reads_its_own_edition(self):
        """🔴 보완 2 — 낮은 module 이 위 루트의 진짜 지적을 가리지 않는다."""
        mod = self.root / "backend"
        (mod / "documents").mkdir(parents=True)
        _config(self.root, "v8.280")
        _config(mod, "v8.278")
        rc, out = _docs_main(self.root, "--all-roots",
                             findings=lambda r: [self.Z] if r == self.root else [self.W])
        self.assertEqual(rc, 1, "위 루트의 오류가 실패로 남는다")
        self.assertIn("[판 거름] 거른 지적 1건 · 이 저장소 v8.278 · 가장 이른 판 v8.279 부터", out)
        self.assertEqual(C.split_held(self.root, [self.W]), ([self.W], []))

    def test_new_item_of_an_existing_code(self):
        """있는 코드의 새 항목 — «코드:경로» 로 그 항목만 거른다."""
        new, old = Finding("D35", "CLAUDE.md", 0, "새"), Finding("D35", ".doccheck.json", 0, "옛")
        with mock.patch.dict(C.CODE_SINCE, {"D35:CLAUDE.md": "v8.279"}, clear=True):
            _config(self.root, "v8.278")
            self.assertEqual(C.split_held(self.root, [new, old]), ([old], [(new, "v8.279")]))

    def test_spec_repo_and_unknown_are_not_held(self):
        (self.root / "documents" / "documentation_system").mkdir()
        _config(self.root, "v8.278")
        self.assertEqual(C.split_held(self.root, [self.W]), ([self.W], []))
        (self.root / "documents" / "documentation_system").rmdir()
        _config(self.root, None)
        self.assertEqual(C.split_held(self.root, [self.W]), ([self.W], []))

    def test_json_keeps_the_run_and_marks_held(self):
        _config(self.root, "v8.278")
        rc, out = _docs_main(self.root, "--json", findings=[self.W])
        self.assertEqual(rc, 0)
        self.assertEqual(json.loads(out)[0]["held_since"], "v8.279")

    def test_file_mode_reads_the_root_of_that_document(self):
        mod = self.root / "backend"
        (mod / "documents").mkdir(parents=True)
        (mod / "documents" / "a.md").write_bytes(SDD.encode("utf-8"))
        _config(self.root, "v8.280")
        _config(mod, "v8.278")
        buf = io.StringIO()
        argv = ["check_docs.py", "--root", str(self.root), "--file", "backend/documents/a.md"]
        with mock.patch.object(C, "run_one", return_value=[self.W]), mock.patch.object(sys, "argv", argv), \
                contextlib.redirect_stdout(buf):
            rc = C.main()
        self.assertEqual(rc, 0)
        self.assertIn("이 저장소 v8.278", buf.getvalue())


class TestCodeMarkInSummary(unittest.TestCase):
    """코드 층의 표지가 요약까지 올라온다 — 조정 보완 1."""

    LINE = "  [판 거름] 거른 지적 3건 · 이 저장소 v8.278 · 가장 이른 판 v8.279 부터\n"

    def _main(self, out: str, rc: int = 0, *flags: str) -> tuple[int, str]:
        def fake(label, script, opts, r):
            return (label, rc, out) if label == "3) 서식·규격" else (label, 0, "")
        buf = io.StringIO()
        with tempfile.TemporaryDirectory() as td:
            argv = ["check_all.py", "--root", td, *flags]
            with mock.patch.object(A, "run_one", fake), mock.patch.object(sys, "argv", argv), \
                    contextlib.redirect_stdout(buf):
                code = A.main()
        return code, buf.getvalue()

    def test_row_has_the_edition_and_no_pass(self):
        code, out = self._main(self.LINE)
        self.assertEqual(code, 0)
        row = _row(out, "3) 서식·규격")
        self.assertIn(MA.rendered("check_all.code_held", count=3, have="v8.278", early="v8.279"), row)
        self.assertNotIn(PASS, row)
        self.assertIn(MA.rendered("check_all.held_head", count=1), out)

    def test_quiet_keeps_it(self):
        out = self._main(self.LINE, 0, "--quiet")[1]
        self.assertNotIn(PASS, _row(out, "3) 서식·규격"))
        self.assertTrue(MA.has_parts(out, "check_all.held_head"), out)

    def test_a_real_failure_stays_a_failure(self):
        code, out = self._main(self.LINE, 1)
        self.assertEqual(code, 1)
        self.assertIn(MA.rendered("check_all.findings_held", rc=1, count=3), _row(out, "3) 서식·규격"))
        self.assertTrue(MA.has_parts(out, "check_all.held_head"), out)

    def test_roots_add_up(self):
        two = self.LINE + "  [판 거름] 거른 지적 2건 · 이 저장소 v8.277 · 가장 이른 판 v8.280 부터\n"
        self.assertEqual(A.code_held(two), (5, "v8.277", "v8.279"))
        self.assertIsNone(A.code_held("문제 없음"))

    def test_the_two_tools_agree_on_the_line(self):
        """🔴 `check_docs` 가 내는 줄을 `check_all` 이 실제로 읽는다 — 손으로 쓴 표본만 재면 갈린다."""
        with tempfile.TemporaryDirectory() as td, mock.patch.dict(C.CODE_SINCE, {"W99": "v8.279"}, clear=True):
            root = Path(td)
            (root / "documents").mkdir()
            _config(root, "v8.278")
            _, out = _docs_main(root, findings=[Finding("W99", "documents/a.md", 1, "m")])
        self.assertEqual(A.code_held(out), (1, "v8.278", "v8.279"))

    def test_d35_lift_is_not_confused_by_the_block(self):
        """끝 블록이 `검사 D35` 를 뽑는 줄을 흐리지 않는다."""
        out = self.LINE + "     [D35] 갖춰야 할 것 — 1건 · 이 코드 v8.279 부터\n       CLAUDE.md\n         m\n"
        self.assertEqual(A.config_gaps(out), [])


class TestTables(unittest.TestCase):
    """표가 낡지 않게 — 값 꼴 · 열쇠 · 얼린 단계."""

    #: 판 거름이 설 때(2026-11-07) 있던 단계 — 🔴 **늘리지 않는다.** 새 단계는 `STEP_SINCE` 에 판을 적어 들어온다.
    FROZEN = frozenset({
        "1) 변경 계약", "2) 신선도", "3) 서식·규격", "4) 생성물 대조", "15) 이행표 대조",
        "16) 완료 색인", "17) 지도 색인", "18) «미정» 목록", "5) Phase 색인", "6) skills 축",
        "8) 다중 루트", "9) module 발췌", "10) Tag 사전", "11) Works 색인", "12) 사슬 집계",
        "14) 배포 조각 축",
    })

    def _allowed(self) -> set:
        vs = E.M.versions(E.spec_root())
        allowed = {E.M.fmt(v) for v in vs}
        allowed.add(f"v{vs[-1][0]}.{vs[-1][1] + 1}")
        return allowed

    def test_new_step_must_carry_an_edition(self):
        labels = {label for label, _, _ in A.CHECKS}
        self.assertEqual(labels - self.FROZEN - set(A.STEP_SINCE), set())

    def test_step_keys_are_real(self):
        self.assertEqual(set(A.STEP_SINCE) - {label for label, _, _ in A.CHECKS}, set())

    def test_values_are_known_editions(self):
        allowed = self._allowed()
        for since in [*A.STEP_SINCE.values(), *C.CODE_SINCE.values()]:
            with self.subTest(since=since):
                self.assertIsNotNone(C.edition_num(since))
                self.assertIn(since, allowed)

    def test_first_values(self):
        """둘 다 `28101c27` 이 들였다 — 그 커밋의 열쇠는 `v8.278` 이고 판 `v8.279` 는 `1aadfbcd` 다."""
        self.assertEqual(A.STEP_SINCE["17) 지도 색인"], "v8.279")
        self.assertEqual(A.STEP_SINCE[STEP], "v8.279")


class TestEditionStepGuidance(unittest.TestCase):
    """새 차례의 안내 — 보완 3."""

    def _target(self, cfg: dict) -> Path:
        d = Path(tempfile.mkdtemp())
        (d / E.CONFIG_NAME).write_bytes((json.dumps(cfg) + "\n").encode("utf-8"))
        subprocess.run(["git", "init", "-q"], cwd=str(d), check=True)
        subprocess.run(["git", "add", "-A"], cwd=str(d), check=True)
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "i"],
                       cwd=str(d), check=True)
        return d

    def _top(self) -> str:
        return E.M.fmt(E.M.versions(E.spec_root())[-1])

    def test_done_points_at_check_all_not_at_commit(self):
        d = self._target({"doc_system_version": "v8.1"})
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            self.assertEqual(E.done(d, self._top()), 0)
        out = buf.getvalue()
        self.assertIn(MA.rendered("edition.after_done", root=d), out)
        self.assertIn(MA.rendered("edition.held_is_not_pass"), out)
        self.assertNotIn("지금이 커밋할 때다", out)

    def test_next_names_check_all(self):
        d = self._target({"doc_system_version": "v8.1"})
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            E.nxt(d)
        self.assertTrue(MA.has_parts(buf.getvalue(), "edition.when_done"))

    def test_other_roots_hint_orders_the_walk(self):
        d = self._target({"doc_system_version": self._top()})
        with mock.patch.object(E, "other_roots", return_value=[(d / "backend", "v8.1", 3)]):
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                E.warn_other_roots(d)
        self.assertIn(MA.rendered("edition.others_behind", count=1), buf.getvalue())


class TestHooksHold(unittest.TestCase):
    """hook 도 같은 거름을 거친다 — 표지는 내지 않는다."""

    W = Finding("W99", "documents/Project_Task.md", 1, "m")

    def setUp(self):
        self._td = tempfile.TemporaryDirectory()
        self.root = Path(self._td.name)
        (self.root / "documents").mkdir()
        _config(self.root, "v8.278")
        (self.root / "documents" / C.BASELINE_NAME).write_bytes(b'{"counts": {}}\n')
        p = mock.patch.dict(C.CODE_SINCE, {"W99": "v8.279"}, clear=True)
        p.start()
        self.addCleanup(p.stop)
        self.addCleanup(self._td.cleanup)

    def test_queue_regression_is_not_counted_while_held(self):
        with mock.patch.object(C, "check_project_task", return_value=[self.W]):
            self.assertEqual(H.queue_regressions(self.root), [])
            _config(self.root, "v8.279")
            self.assertEqual(H.queue_regressions(self.root), ["W99 0 → 1 (+1)"])

    def test_repo_regression_is_not_counted_while_held(self):
        with mock.patch.object(C, "check_source_refs", return_value=[self.W]):
            self.assertEqual(H.repo_regressions(self.root), [])
            _config(self.root, "v8.279")
            self.assertEqual(H.repo_regressions(self.root), ["W99 0 → 1 (+1)"])

    def test_edit_hook_uses_the_filter(self):
        """H2 가 같은 함수를 부른다 — 문서 하나를 고치는 자리다."""
        self.assertIs(D.split_held, C.split_held)
        src = Path(D.__file__).read_text(encoding="utf-8")
        self.assertRegex(src, re.escape("findings = split_held(root, findings)[0]"))


if __name__ == "__main__":
    unittest.main()
