# -*- coding: utf-8 -*-
"""표면 검토 — 여러 문서는 흩고, 상태는 잠금 아래에서 합쳐 쓴다 (W18 · 2026-11-14).

🔴 이 시험이 지키는 것 ([DD-RM-17] «여러 문서는 흩는다» · «상태는 잠금 아래에서 다시 읽어 합쳐 바꿔치기로 쓴다»).

  겹쳐도 행을 잃지 않는다 — 두 프로세스가 200번씩 겨뤄도 400행이 다 남는다.
                             2026-11-14 측정에서 보호 전에는 400행 중 7행만 남았다.
  읽기 실패는 빈 상태가 아니다 — 깨진 상태 위에 쓰지 않는다.
  예산 · 몫 소진이면 띄우지 않는다 — 남은 문서는 «검토 없이 지나갔다» 로 남는다([SR-45]).
  형제는 «다른 검토가 도는 중» 을 묻지 않는다 — 묻는 것은 검토자 안의 hook 뿐이다([DD-RM-51]).
  hook 은 여러 문서를 한 번에 넘기고, 결과를 문서별로 나눠 다룬다.
"""

from __future__ import annotations

import io
import json
import subprocess
import sys
import tempfile
import time
import types
import unittest
from contextlib import redirect_stderr
from pathlib import Path
from unittest import mock

import helpers  # noqa: F401 — `scripts/` · `hooks/` 를 sys.path 에 넣는다

import check_surface as S
import surface_check_notice as H

SCRIPTS = Path(S.__file__).resolve().parent
FILES = ["documents/OCD/000_OCD_x.md", "documents/SyRS/000_SyRS_x.md", "documents/SDD/000_SDD_x.md"]

RACER = """import sys
sys.path.insert(0, sys.argv[1])
import check_surface as cs
from pathlib import Path
cs.mark_seen = lambda root, rel, state, digest="", flagged=None: state.__setitem__(rel, {"digest": digest, "lines": []})
root, role, n = Path(sys.argv[2]), sys.argv[3], int(sys.argv[4])
for i in range(n):
    why = cs.update_state(root, [(f"race/{role}/{i}", "", None)])
    assert why is None, why
"""


def args(**kw) -> types.SimpleNamespace:
    base = dict(cmd="fake", timeout=10, log=None, rules_root=None, jobs=3)
    base.update(kw)
    return types.SimpleNamespace(**base)


class TestStateRace(unittest.TestCase):
    """🔴 두 회차가 같은 상태 파일을 고쳐 써도 행을 잃지 않는다."""

    def test_two_writers_keep_every_row(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / "repo"
            (root / "documents").mkdir(parents=True)
            racer = Path(d) / "racer.py"
            racer.write_text(RACER, encoding="utf-8")
            n = 200
            procs = [subprocess.Popen([sys.executable, str(racer), str(SCRIPTS), str(root), role, str(n)])
                     for role in "ab"]
            for p in procs:
                self.assertEqual(p.wait(timeout=240), 0)
            st = S.load_state(root)
            kept = sum(1 for k in st if k.startswith("race/"))
            self.assertEqual(kept, 2 * n, "보호 전에는 400행 중 7행만 남았다(2026-11-14)")
            self.assertEqual(list((root / "documents").glob("*.tmp")), [], "임시 파일을 남기지 않는다")


class TestReadFailure(unittest.TestCase):
    def _root(self, d, body):
        root = Path(d)
        (root / "documents").mkdir()
        if body is not None:
            (root / S.STATE).write_text(body, encoding="utf-8")
        return root

    def test_missing_is_empty(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(S.load_state(self._root(d, None)), {})

    def test_broken_is_not_empty(self):
        """🔴 깨진 상태를 빈 상태로 받지 «않는다» — 종전에는 빈 dict 였다."""
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(S.StateReadError):
                S.load_state(self._root(d, '{"half": '))

    def test_broken_is_not_overwritten(self):
        with tempfile.TemporaryDirectory() as d:
            root = self._root(d, '{"half": ')
            why = S.update_state(root, [("documents/x.md", "d0", None)])
            self.assertIsNotNone(why)
            self.assertEqual((root / S.STATE).read_text(encoding="utf-8"), '{"half": ',
                             "빈 상태로 덮어쓰면 기록 전체가 사라진다")


class TestFanOutGates(unittest.TestCase):
    """띄우기 «전» 의 두 문 — 시간 예산 · 몫 소진."""

    def _run(self, **kw):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "documents").mkdir()
            with mock.patch.object(S.subprocess, "run") as run, \
                 mock.patch.object(S, "keep_failure") as kept, \
                 mock.patch("builtins.print") as pr:
                rc = S.fan_out(root, FILES, args(**kw))
            shown = "\n".join(str(c.args[0]) for c in pr.call_args_list if c.args)
            return rc, run.call_count, kept.call_count, shown

    def test_over_budget_launches_nothing(self):
        rc, calls, kept, shown = self._run(budget=-1)
        self.assertEqual((rc, calls, kept), (0, 0, len(FILES)))
        self.assertEqual(shown.count("«검토 없이» 지나갔다"), len(FILES))

    def test_budget_skip_says_run_directly_before_commit(self):
        """🔴 예산 건너뜀 줄은 «커밋 전에 직접 돌린다» 를 문서마다 함께 말한다 (2026-11-16 · [DD-RM-17]).

        커밋하면 hook 이 다시 묻지 않는다 — 그 줄이 없으면 검토가 돌지 못한 편집이 커밋된다.
        몫 소진은 그 줄을 붙이지 않는다 — 직접 돌려도 같은 몫에 걸린다.
        """
        _, _, _, shown = self._run(budget=-1)
        for rel in FILES:
            self.assertIn(f"커밋 전에 `check_surface.py --file {rel}` 로 직접 돌린다", shown)
        with mock.patch.object(S, "quota_until", return_value=time.time() + 600):
            _, _, _, shown = self._run()
        self.assertNotIn("커밋 전에", shown)

    def test_quota_launches_nothing(self):
        with mock.patch.object(S, "quota_until", return_value=time.time() + 600):
            rc, calls, kept, shown = self._run()
        self.assertEqual((calls, kept), (0, len(FILES)))
        self.assertIn("몫 소진 중", shown)

    def test_sibling_flag_reaches_children(self):
        """🔴 `--file` 여럿의 형제는 `--sibling` 이다 — `--sweep` 이면 「바뀐 자리」가 빠진다."""
        seen = []
        with tempfile.TemporaryDirectory() as d:
            with mock.patch.object(S.subprocess, "run",
                                   side_effect=lambda c, **k: (seen.append(c),
                                                               mock.Mock(returncode=0, stdout="", stderr=""))[1]):
                S.fan_out(Path(d), FILES, args())
        self.assertTrue(seen and all("--sibling" in c and "--sweep" not in c for c in seen))

    def test_hook_round_marks_each_document(self):
        with tempfile.TemporaryDirectory() as d:
            with mock.patch.object(S.subprocess, "run",
                                   return_value=mock.Mock(returncode=0, stdout="보임", stderr="")), \
                 mock.patch("builtins.print") as pr:
                S.fan_out(Path(d), FILES, args(via="hook"))
        marks = [str(c.args[0]) for c in pr.call_args_list if c.args and str(c.args[0]).startswith(S.DOC_MARK)]
        self.assertEqual([m.split("\t")[1] for m in marks], FILES, "표지는 건넨 차례다")

    def test_held_documents_are_not_written(self):
        outs = iter([f"{S.STATE_MARK} {f}" for f in FILES])
        with tempfile.TemporaryDirectory() as d:
            with mock.patch.object(S.subprocess, "run",
                                   side_effect=lambda c, **k: mock.Mock(returncode=0, stdout=next(outs), stderr="")), \
                 mock.patch.object(S, "resolve_layer", return_value="SyRS"), \
                 mock.patch.object(S, "item_digest", return_value="d0"), \
                 mock.patch.object(S, "update_state", return_value=None) as up:
                S.fan_out(Path(d), FILES, args(held=[FILES[1]]))
        written = [m[0] for m in up.call_args.args[1]]
        self.assertEqual(written, [FILES[0], FILES[2]])


class TestSiblingSkipsLockQuestion(unittest.TestCase):
    """🔴 형제는 «다른 검토가 도는 중» 을 묻지 않는다 — 묻는 것은 검토자 안의 hook 이다."""

    def _run(self, sibling):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            rel = "documents/OCD/000_OCD_x.md"
            (root / rel).parent.mkdir(parents=True)
            (root / rel).write_text("# 운용\n\n새 줄.\n", encoding="utf-8")
            skill = root / "SKILL.md"
            skill.write_text("x", encoding="utf-8")
            with mock.patch.object(S, "resolve_layer", return_value="OCD"), \
                 mock.patch.object(S, "skill_file", return_value=skill), \
                 mock.patch.object(S, "item_digest", return_value="d0"), \
                 mock.patch.object(S, "build_prompt", return_value="p"), \
                 mock.patch.object(S, "section_coord", return_value=""), \
                 mock.patch.object(S, "edited_lines", return_value=set()), \
                 mock.patch.object(S, "reviewing_now", return_value=True), \
                 mock.patch.object(S, "quota_until", return_value=time.time() + 600), \
                 mock.patch.object(S, "keep_failure") as kept, \
                 mock.patch("builtins.print"):
                S.run_one(root, rel, "fake", 10, False, None, sibling=sibling)
            return kept.call_args.kwargs.get("key"), kept.call_args.args[3]

    def test_lone_run_stops_at_lock(self):
        key, why = self._run(sibling=False)
        self.assertEqual(key, S.SKIPPED_KEY)
        self.assertIn(S.REVIEWING_WHY, why)

    def test_sibling_passes_the_lock(self):
        key, why = self._run(sibling=True)
        self.assertIsNone(key)
        self.assertIn("몫 소진", why)


class TestHookSendsOnce(unittest.TestCase):
    """hook 은 문서 여럿을 «한 번에» 넘기고 결과를 문서별로 나눈다."""

    def test_marks_agree(self):
        self.assertEqual(H.DOC_MARK, S.DOC_MARK)

    def test_limits_come_from_one_value(self):
        self.assertEqual(H.DOC_LIMIT - H.DOC_SLACK, S.REVIEW_TIMEOUT)
        self.assertEqual(H.budget_for(H.DOC_LIMIT), H.HOOK_LIMIT - H.HOOK_MARGIN - H.DOC_LIMIT)
        self.assertGreaterEqual(H.budget_for(H.DOC_LIMIT), 0)

    def test_hook_limit_matches_hooks_json(self):
        """🔴 hook 코드의 상한과 `hooks.json` 의 그 hook 줄 `timeout` 이 같다 (2026-11-16 · [DD-RM-17]).

        갈리면 hook 이 도구보다 늦게 멈추려 해 남은 문서가 말없이 사라지거나, 예산이 첫 물결까지로 준다.
        """
        spec = json.loads((SCRIPTS.parent / "hooks" / "hooks.json").read_text(encoding="utf-8"))
        found = [h for groups in spec["hooks"].values() for g in groups for h in g.get("hooks", [])
                 if "surface_check_notice.py" in h.get("command", "")]
        self.assertEqual(len(found), 1, "표면 검토 hook 줄은 하나다")
        self.assertEqual(found[0].get("timeout"), H.HOOK_LIMIT)
        self.assertEqual(H.HOOK_LIMIT, 1200)                    # 사람의 결정 «(가) 1200초»
        self.assertEqual(H.budget_for(H.DOC_LIMIT), 800)

    def test_budget_leaves_room_for_the_last_wave(self):
        """🔴 예산 안에서 띄운 마지막 물결도 도구의 제한 전에 끝난다."""
        self.assertLessEqual(H.budget_for(H.DOC_LIMIT) + H.DOC_LIMIT, H.HOOK_LIMIT - H.HOOK_MARGIN)

    def test_split_blocks(self):
        out = "\n".join(["[표면] a — 지적 1", f"{H.DOC_MARK}\tdocs/a.md\t0",
                         "[표면] 새로 볼 줄이 없다 — 건너뛴다 (b)", f"{H.DOC_MARK}\tdocs/b.md\t1"])
        got = H.split_blocks(out)
        self.assertEqual(got["docs/a.md"], (0, "[표면] a — 지적 1"))
        self.assertEqual(got["docs/b.md"][0], 1)

    def test_many_documents_one_call(self):
        out = "\n".join([f"[표면] {FILES[0]} — 물음 2 · 지적 1", f"{H.DOC_MARK}\t{FILES[0]}\t0",
                         f"{H.DOC_MARK}\t{FILES[1]}\t0"])
        done = subprocess.CompletedProcess([], 0, out, "")
        buf = io.StringIO()
        with mock.patch.object(H, "load_config", return_value={"cmd": "x"}), \
             mock.patch.object(H, "changed_chain_docs", return_value=FILES[:2]), \
             mock.patch.object(H.harness, "doc_system_root", return_value=Path(".")), \
             mock.patch.object(H.subprocess, "run", return_value=done) as run, \
             redirect_stderr(buf):
            H.main()
        calls = [c.args[0] for c in run.call_args_list if "--file" in c.args[0]]   # git 같은 다른 호출은 뺀다
        self.assertEqual(len(calls), 1, "문서마다 부르지 않는다")
        cmd = calls[0]
        self.assertEqual(cmd.count("--file"), 2)
        self.assertIn("--budget", cmd)
        self.assertEqual(cmd[cmd.index("--timeout") + 1], str(S.REVIEW_TIMEOUT))
        self.assertIn("지적 1", buf.getvalue())
        self.assertNotIn(H.DOC_MARK, buf.getvalue(), "경계 표지는 사람에게 내지 않는다")

    def test_missing_mark_is_a_failure(self):
        """표지가 없는 문서는 «검사기가 실패했다» 다 — 조용히 통과로 읽지 않는다([SR-45])."""
        done = subprocess.CompletedProcess([], 1, f"{H.DOC_MARK}\t{FILES[0]}\t0", "Traceback…\nBoom")
        buf = io.StringIO()
        with mock.patch.object(H, "load_config", return_value={"cmd": "x"}), \
             mock.patch.object(H, "changed_chain_docs", return_value=FILES[:2]), \
             mock.patch.object(H.harness, "doc_system_root", return_value=Path(".")), \
             mock.patch.object(H.subprocess, "run", return_value=done), \
             redirect_stderr(buf):
            H.main()
        self.assertIn(f"{FILES[1]} — 검사기가 실패했다", buf.getvalue())


class TestCheckerMain(unittest.TestCase):
    def test_two_files_fan_out(self):
        argv = ["check_surface.py", "--root", ".", "--file", FILES[0], "--file", FILES[1],
                "--cmd", "x", "--no-log"]
        with mock.patch.object(sys, "argv", argv), \
             mock.patch.object(S, "fan_out", return_value=0) as fo, \
             mock.patch.object(S, "run_one") as one:
            S.main()
        self.assertEqual(fo.call_count, 1)
        self.assertEqual(one.call_count, 0)

    def test_default_review_limit(self):
        self.assertIn("default=REVIEW_TIMEOUT", Path(S.__file__).read_text(encoding="utf-8"))
        self.assertEqual(S.REVIEW_TIMEOUT, 360)


if __name__ == "__main__":
    unittest.main()
