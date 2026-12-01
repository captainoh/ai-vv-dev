# -*- coding: utf-8 -*-
"""검사 묶음은 «병렬로 돌고 차례로 낸다» (2026-09-10 · Works/check_parallelism).

🔴 이 시험이 지키는 것.

  차례가 남는다   — 실행은 동시여도 «출력과 요약» 은 CHECKS 순서다.
                    doc-work §2.7 이 그 차례를 번호로 인용하므로 섞이면 규율이 죽는다.

  의존성이 없다   — 조각 분산에 `pytest-xdist` 를 쓰지 «않는다».
                    check_all 은 다른 project 에서도 불리고, 그 저장소들은
                    표준 라이브러리만 갖췄다(tests/helpers.py 머리말).

  캐시를 안 다툰다 — 조각마다 `-p no:cacheprovider` 다.
                    없으면 여덟 프로세스가 `.pytest_cache` 를 함께 쓴다.
"""

from __future__ import annotations

import unittest
from pathlib import Path
from unittest import mock

import helpers  # noqa: F401 — `scripts/` 를 sys.path 에 넣는다

import check_all as A

SRC = Path(A.__file__).read_text(encoding="utf-8")


class TestOrderSurvives(unittest.TestCase):
    """🔴 끝난 순서가 아니라 «자리» 가 출력을 정한다."""

    def test_slots_are_indexed_not_appended(self):
        """결과를 `append` 로 모으면 끝난 순서가 되어 차례를 잃는다."""
        self.assertIn("slots[idx] =", SRC)
        self.assertIn("slots[futs[f]] = f.result()", SRC)
        self.assertNotIn("results.append(run_one", SRC)

    def test_test_step_keeps_last_slot(self):
        """13단계는 «함께 던지되» 요약 자리는 마지막이다."""
        self.assertIn("test_idx = len(CHECKS)", SRC)

    def test_serial_switch_exists(self):
        """병렬과 맞대 볼 길이 있어야 «같은 것을 잡나» 를 확인할 수 있다."""
        self.assertIn('"--serial"', SRC)


class TestNoNewDependency(unittest.TestCase):
    """🔴 분산에 밖의 꾸러미를 쓰지 않는다."""

    def test_xdist_is_not_used(self):
        """🔴 «쓴다» 와 «안 쓴다고 적었다» 를 가른다.

        낱말로 세면 그 판단을 적어 둔 주석이 걸린다 — 종전 판이 실제로 그랬다.
        보는 것은 «실행되는 자리» 다: import 와 pytest 인자.
        """
        body = chr(10).join(l for l in SRC.splitlines()
                            if not l.lstrip().startswith("#"))
        for token in ("import xdist", "-p xdist", '"-n"', "'-n'", "-n auto"):
            self.assertNotIn(token, body, token)

    def test_only_stdlib_pool(self):
        self.assertIn("from concurrent.futures import", SRC)


class TestShardedPytest(unittest.TestCase):
    """조각 분산이 «같은 집계» 를 내고 캐시를 다투지 않는가."""

    def test_cache_provider_is_off(self):
        self.assertIn('"no:cacheprovider"', SRC)

    def test_round_robin_split(self):
        """앞뒤로 자르면 한 조각만 길어진다 — 파일 크기가 고르지 않다."""
        self.assertIn("files[i::n]", SRC)

    def test_tally_is_summed(self):
        """조각마다 나온 수를 «합쳐» 한 줄로 낸다."""
        got = A.TALLY.findall("3 passed, 1 skipped\n")
        self.assertEqual(got, [("3", "passed"), ("1", "skipped")])

    def test_single_file_falls_back(self):
        """나눌 것이 없으면 종전대로 한 번 돈다 — 조각 오버헤드가 남지 않는다."""
        with mock.patch.object(A, "test_files", return_value=["tests/test_a.py"]):
            with mock.patch.object(A.subprocess, "run") as run:
                run.return_value = mock.Mock(returncode=0, stdout="1 passed", stderr="")
                A.run_tests(".")
        self.assertIn("tests", run.call_args[0][0])
        env = run.call_args[1].get("env") or {}
        self.assertNotIn(A.SHARDS_ENV, env, "조각이 하나인데 «나란히» 신호를 넘겼다")

    def test_shards_are_told_they_run_side_by_side(self):
        """Q-529 — 조각마다 조각 수를 넘긴다. 부하에 민감한 시간 판정(tag-peek)이 그때만 건너뛴다."""
        files = [f"tests/test_{i}.py" for i in range(4)]
        seen = []

        def fake(cmd, **kw):
            seen.append(kw.get("env") or {})
            return mock.Mock(returncode=0, stdout="1 passed", stderr="")

        with mock.patch.object(A, "test_files", return_value=files):
            with mock.patch.object(A.subprocess, "run", side_effect=fake):
                A.run_tests(".")
        self.assertEqual(len(seen), 4)
        self.assertTrue(all(e.get(A.SHARDS_ENV) == "4" for e in seen), seen[:1])
        self.assertTrue(all("PATH" in e or "Path" in e for e in seen), "환경을 통째로 갈아 PATH 가 빠졌다")

    def test_each_shard_gets_its_own_temp_dir(self):
        """Q-539 (3) — 조각마다 따로 쓰는 임시 폴더([DD-RM-21]<!--r933993586605-->). 함께 쓰면 정리가 서로를 건드린다.
        끝나면 그 폴더들을 걷는다."""
        files = [f"tests/test_{i}.py" for i in range(4)]
        temps = []

        def fake(cmd, **kw):
            temps.extend(a.split("=", 1)[1] for a in cmd if a.startswith("--basetemp="))
            return mock.Mock(returncode=0, stdout="1 passed", stderr="")

        with mock.patch.object(A, "test_files", return_value=files):
            with mock.patch.object(A.subprocess, "run", side_effect=fake):
                A.run_tests(".")
        self.assertEqual(len(temps), 4, "조각마다 --basetemp 가 없다")
        self.assertEqual(len(set(temps)), 4, "조각끼리 임시 폴더를 함께 쓴다")
        self.assertFalse(any(Path(t).parent.exists() for t in temps), "끝난 뒤 임시 폴더를 걷지 않았다")

    def test_single_file_also_gets_a_temp_dir(self):
        with mock.patch.object(A, "test_files", return_value=["tests/test_a.py"]):
            with mock.patch.object(A.subprocess, "run") as run:
                run.return_value = mock.Mock(returncode=0, stdout="1 passed", stderr="")
                A.run_tests(".")
        self.assertTrue(any(a.startswith("--basetemp=") for a in run.call_args[0][0]))

    def test_tests_switch_runs_regardless_of_changes(self):
        """Q-539 (3) — 부르는 쪽이 «늘 돌라» 고 고를 수 있다 · 기본은 그대로(코드가 바뀐 때만)."""
        self.assertIn('"--tests"', SRC)
        self.assertIn("touched = args.tests or code_changed(", SRC)

    def test_failed_shard_shows_full_output(self):
        """🔴 깨진 조각은 «전문» 을 낸다 — 어느 조각인지 몰라 다시 돌리는 일이 없게."""
        files = [f"tests/test_{i}.py" for i in range(4)]
        outs = iter([(0, "2 passed"), (1, "1 failed\nE   assert 0"),
                     (0, "2 passed"), (0, "2 passed")])

        def fake(cmd, **kw):
            rc, out = next(outs)
            return mock.Mock(returncode=rc, stdout=out, stderr="")

        with mock.patch.object(A, "test_files", return_value=files):
            with mock.patch.object(A.subprocess, "run", side_effect=fake):
                _label, rc, out = A.run_tests(".")
        self.assertEqual(rc, 1)
        self.assertIn("assert 0", out)
        self.assertIn("1 failed", out)


class TestReadOnlyStages(unittest.TestCase):
    """🔴 병렬이 서는 근거 — 단계가 «쓰지» 않는다."""

    def test_no_write_flags_in_checks(self):
        """기준선 갱신 옵션이 묶음에 들어오면 동시 실행이 서로를 덮는다."""
        for _label, _script, opts in A.CHECKS:
            for bad in ("--update", "--update-baseline", "--sync-refs",
                        "--plant-anchors", "--convert-links"):
                self.assertNotIn(bad, opts, _label)


if __name__ == "__main__":
    unittest.main()
