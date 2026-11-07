# -*- coding: utf-8 -*-
"""표면 전수는 «흩어 돌리고 상태는 한 번 쓴다» (2026-09-10 · Works/check_parallelism).

🔴 이 시험이 지키는 것.

  상태를 «안» 쓴다   — 자식은 `.surface_state.json` 을 건드리지 않는다.
                       자식마다 통째로 쓰면 각자 «자기 시점에 읽은 것» 을 되써
                       **마지막 하나만 남는다.** 표지로 알리고 저장은 부모가 한다.

  물은 것만 표시한다 — 건너뜀은 rc 로 갈리지 않는다(둘 다 0 이다).
                       그래서 표지가 필요하다 — 없으면 «안 물은 문서» 가 검토됨으로 굳는다.

  차례가 남는다      — 출력은 `chain_docs` 순서다. 끝난 순서로 내면 회차와 파일이
                       섞이고, 그 오독이 2026-09-05 에 실제로 났다(Q-210).

  조각을 남기지 않는다 — 로그 조각은 이어 붙인 뒤 지운다.
"""

from __future__ import annotations

import json
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

import helpers  # noqa: F401 — `scripts/` 를 sys.path 에 넣는다

import check_surface as S

SRC = Path(S.__file__).read_text(encoding="utf-8")
FILES = ["documents/OCD/000_OCD_x.md", "documents/SyRS/000_SyRS_x.md",
         "documents/SDD/000_SDD_x.md"]


def args(**kw) -> types.SimpleNamespace:
    base = dict(cmd="fake", timeout=10, log=None, rules_root=None, jobs=3)
    base.update(kw)
    return types.SimpleNamespace(**base)


class TestChildDoesNotWriteState(unittest.TestCase):
    """🔴 `--defer-state` 면 자식이 저장을 «건너뛰고» 표지를 낸다."""

    def test_flag_exists_and_guards_save(self):
        self.assertIn('"--defer-state"', SRC)
        self.assertIn("if defer_state:", SRC)
        self.assertIn("STATE_MARK", SRC)

    def test_mark_is_a_single_line_token(self):
        """표지는 부모가 «줄 앞» 으로 가려낸다 — 여러 줄이면 못 가른다."""
        self.assertNotIn(chr(10), S.STATE_MARK)
        self.assertTrue(S.STATE_MARK.startswith("["))

    def test_sweep_flag_reaches_child(self):
        """🔴 전수 회차임을 자식에게 알린다 — 아니면 「바뀐 자리」가 실려 앞부분으로 쏠린다."""
        self.assertIn('"--sweep"', SRC)


class TestParentWritesOnce(unittest.TestCase):
    """부모가 표지를 모아 «한 번» 쓴다."""

    def _run(self, outs, **kw):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "documents").mkdir()
            (root / "documents" / ".surface_state.json").write_text("{}", encoding="utf-8")
            it = iter(outs)

            def fake(cmd, **_kw):
                return mock.Mock(returncode=0, stdout=next(it), stderr="")

            saved = []
            with mock.patch.object(S.subprocess, "run", side_effect=fake), \
                 mock.patch.object(S, "resolve_layer", return_value="SyRS"), \
                 mock.patch.object(S, "item_digest", return_value="d0"), \
                 mock.patch.object(S, "mark_seen",
                                   side_effect=lambda r, rel, st, dg, flagged=None:
                                   (saved.append(rel), self.flagged.update({rel: flagged}))), \
                 mock.patch.object(S, "save_state") as save:
                rc = S.sweep_parallel(root, FILES, args(**kw))
            return rc, saved, save.call_count

    def setUp(self):
        self.flagged = {}

    def test_flagged_keys_reach_the_parent(self):
        """🔴 자식은 상태를 안 쓴다 — 지적 낸 줄은 표지의 탭 뒤로 넘어온다 (`Q-369`)."""
        outs = [f"{S.STATE_MARK} {FILES[0]}\tabc def",
                f"{S.STATE_MARK} {FILES[1]}",
                f"[표면] 새로 볼 줄이 없다 — 건너뛴다 ({FILES[2]})"]
        _rc, saved, _calls = self._run(outs)
        self.assertEqual(sorted(saved), sorted(FILES[:2]), "탭이 경로에 섞이면 없는 파일을 찍는다")
        self.assertEqual(self.flagged, {FILES[0]: {"abc", "def"}, FILES[1]: set()})

    def test_only_asked_are_marked(self):
        """🔴 표지를 낸 둘만 표시된다 — 셋째는 건너뛴 것이다."""
        outs = [f"{S.STATE_MARK} {FILES[0]}",
                f"[표면] 새로 볼 줄이 없다 — 건너뛴다 ({FILES[1]})",
                f"{S.STATE_MARK} {FILES[2]}"]
        rc, saved, calls = self._run(outs)
        self.assertEqual(rc, 0)
        self.assertEqual(sorted(saved), sorted([FILES[0], FILES[2]]))
        self.assertEqual(calls, 1, "상태는 «한 번» 만 쓴다")

    def test_no_save_when_nothing_asked(self):
        """아무도 안 물었으면 쓰지 않는다 — 빈 갱신은 파일만 흔든다."""
        outs = ["[표면] 검토자가 설정되지 않았다"] * 3
        _rc, saved, calls = self._run(outs)
        self.assertEqual(saved, [])
        self.assertEqual(calls, 0)

    def test_mark_lines_are_not_printed(self):
        """표지는 «장치의 말» 이라 화면에 남기지 않는다."""
        outs = [f"보임 {i}{chr(10)}{S.STATE_MARK} {f}" for i, f in enumerate(FILES)]
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "documents").mkdir()
            it = iter(outs)
            with mock.patch.object(S.subprocess, "run",
                                   side_effect=lambda c, **k: mock.Mock(
                                       returncode=0, stdout=next(it), stderr="")), \
                 mock.patch.object(S, "resolve_layer", return_value="SyRS"), \
                 mock.patch.object(S, "item_digest", return_value="d0"), \
                 mock.patch.object(S, "mark_seen"), \
                 mock.patch.object(S, "save_state"), \
                 mock.patch("builtins.print") as pr:
                S.sweep_parallel(root, FILES, args())
        shown = chr(10).join(str(c.args[0]) for c in pr.call_args_list if c.args)
        self.assertNotIn(S.STATE_MARK, shown)
        self.assertIn("보임 0", shown)


class TestOrderSurvives(unittest.TestCase):
    """🔴 출력은 «건넨 차례» 다 — 끝난 순서가 아니다."""

    def test_output_follows_input_order(self):
        slow = {FILES[0]: 3, FILES[1]: 1, FILES[2]: 2}   # 첫 문서가 가장 늦게 끝난다

        def fake(cmd, **_kw):
            rel = cmd[cmd.index("--file") + 1]
            import time
            time.sleep(slow[rel] * 0.02)
            return mock.Mock(returncode=0, stdout=f"MARK::{rel}", stderr="")

        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "documents").mkdir()
            with mock.patch.object(S.subprocess, "run", side_effect=fake), \
                 mock.patch.object(S, "resolve_layer", return_value="SyRS"), \
                 mock.patch.object(S, "item_digest", return_value="d0"), \
                 mock.patch("builtins.print") as pr:
                S.sweep_parallel(root, FILES, args())
        shown = [str(c.args[0]) for c in pr.call_args_list if c.args]
        got = [l.split("::")[1] for l in shown if l.startswith("MARK::")]
        self.assertEqual(got, FILES)


class TestLogShards(unittest.TestCase):
    """로그 조각을 이어 붙이고 «지운다»."""

    def test_parts_are_merged_in_order_and_removed(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "documents").mkdir()
            log = root / "surface.jsonl"

            def fake(cmd, **_kw):
                part = cmd[cmd.index("--log") + 1]
                rel = cmd[cmd.index("--file") + 1]
                Path(part).write_bytes(
                    (json.dumps({"doc": rel}, ensure_ascii=False) + chr(10)).encode("utf-8"))
                return mock.Mock(returncode=0, stdout="", stderr="")

            with mock.patch.object(S.subprocess, "run", side_effect=fake), \
                 mock.patch.object(S, "resolve_layer", return_value="SyRS"), \
                 mock.patch.object(S, "item_digest", return_value="d0"):
                S.sweep_parallel(root, FILES, args(log=str(log)))

            rows = [json.loads(l) for l in log.read_text(encoding="utf-8").splitlines() if l.strip()]
            self.assertEqual([r["doc"] for r in rows], FILES)
            self.assertEqual(list(root.glob("surface.jsonl.part*")), [],
                             "조각을 남기면 다음 회차가 헷갈린다")


class TestSerialPathKept(unittest.TestCase):
    """🔴 순차로 돌 길을 남긴다 — `--dry-run` 은 프롬프트를 차례로 읽어야 한다."""

    def test_dry_run_and_serial_bypass_fanout(self):
        self.assertIn("if a.serial or a.dry_run or len(files) < 2:", SRC)


if __name__ == "__main__":
    unittest.main()
