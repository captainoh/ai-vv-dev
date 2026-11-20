# -*- coding: utf-8 -*-
"""검사 범위는 «저장소가» 정한다 ([SR-75] · `SDD` §5.4 · 2026-09-01).

🔴 이 시험이 지키는 것 셋.

  기본값이 곧 지금 동작 — 설정이 없어도 이 저장소의 결과가 바뀌지 않는다.
                          `anchor_dirs` 가 같은 형태로 이미 서 있다.

  읽는 곳이 하나  — `source_files` 를 쓰는 검사가 «모두» 같은 값을 본다.
                    한쪽만 설정을 읽으면 «반쪽» 이 된다.

  🔴 설정만으로 부족 — `doc-seed` 가 설정 파일을 심지 않으므로 새 project 는
                       기본이 「설정 없음」이다. 목록 «밖» 에 소스가 있으면 알린다.
                       실측(2026-09-01): `md_to_video` 의 `R4` 154건 중 87%가 오탐이었다.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

import helpers  # noqa: F401 — `scripts/` 를 sys.path 에 넣는다

import check_docs as C


def _repo(d, dirs, n=0, extra=None):
    """임시 저장소 — `dirs` 마다 `.py` 하나, `extra` 에 n 개."""
    root = Path(d)
    (root / "documents").mkdir(parents=True, exist_ok=True)
    for sub in dirs:
        (root / sub).mkdir(parents=True, exist_ok=True)
        (root / sub / "a.py").write_bytes(b"x = 1\n")
    if extra:
        (root / extra).mkdir(parents=True, exist_ok=True)
        for i in range(n):
            (root / extra / ("f%d.py" % i)).write_bytes(b"y = 2\n")
    return root


class TestSrcDirsIsConfigurable(unittest.TestCase):
    def test_default_is_today_behaviour(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(C.src_dirs(_repo(d, [])), C.SRC_DIRS_DEFAULT)

    def test_config_overrides(self):
        with tempfile.TemporaryDirectory() as d:
            root = _repo(d, [])
            (root / ".doccheck.json").write_bytes(
                json.dumps({"src_dirs": ["app", "scripts"]}).encode("utf-8"))
            self.assertEqual(C.src_dirs(root), ("app", "scripts"))

    def test_source_files_follows_config(self):
        """🔴 «읽는 곳이 하나» — `source_files` 도 같은 값을 본다."""
        with tempfile.TemporaryDirectory() as d:
            root = _repo(d, ["app"])
            self.assertEqual(C.source_files(root), [])      # 기본값에 app 이 없다
            (root / ".doccheck.json").write_bytes(
                json.dumps({"src_dirs": ["app"]}).encode("utf-8"))
            self.assertEqual(len(C.source_files(root)), 1)


class TestOutOfListIsReported(unittest.TestCase):
    """🔴 설정을 «안 둔» 저장소에서 조용히 꺼지지 않는다."""

    def test_many_sources_outside_are_reported(self):
        with tempfile.TemporaryDirectory() as d:
            root = _repo(d, ["scripts"], n=C.OUT_OF_LIST_MIN, extra="app")
            out = C.check_src_coverage(root)
        self.assertEqual(len(out), 1)
        self.assertEqual(out[0].code, "R6")   # 2026-09-10 에 `R4` 에서 갈랐다
        self.assertEqual(out[0].name, "R6.outside_scope")
        self.assertIn("app/", out[0].message)

    def test_few_sources_are_silent(self):
        """주변부 몇 개로 울면 이 저장소부터 시끄럽다 — 실측 3개다."""
        with tempfile.TemporaryDirectory() as d:
            root = _repo(d, ["scripts"], n=C.OUT_OF_LIST_MIN - 1, extra="app")
            self.assertEqual(C.check_src_coverage(root), [])

    def test_configured_repo_is_silent(self):
        with tempfile.TemporaryDirectory() as d:
            root = _repo(d, ["scripts"], n=C.OUT_OF_LIST_MIN + 5, extra="app")
            (root / ".doccheck.json").write_bytes(
                json.dumps({"src_dirs": ["scripts", "app"]}).encode("utf-8"))
            self.assertEqual(C.check_src_coverage(root), [])

    def test_name_list_without_git(self):
        """git 밖이면 이름 목록(`build` 등)으로 물러선다 — 물러서기 짝 (`Q-501`)."""
        with tempfile.TemporaryDirectory() as d:
            root = _repo(d, ["scripts"], n=C.OUT_OF_LIST_MIN + 5, extra="build")
            self.assertEqual(C.check_src_coverage(root), [])

    def test_tests_and_documents_do_not_count(self):
        """`tests/` 는 `R4` 가 이미 보고 `documents/` 는 소스가 아니다."""
        with tempfile.TemporaryDirectory() as d:
            root = _repo(d, ["scripts"], n=C.OUT_OF_LIST_MIN + 5, extra="tests")
            self.assertEqual(C.check_src_coverage(root), [])


@unittest.skipUnless(shutil.which("git"), "git 이 없다")
class TestGitIgnoredIsNotSource(unittest.TestCase):
    """git 이 무시하는 파일은 «검사 범위 밖 소스» 로 세지 않는다 (2026-10-28 · Q-321 · `SDD` §5.4).

    🔴 `.gitignore` 는 저장소가 «우리 소스가 아니다» 라고 밝힌 선언이다.
       이름 목록에 `build` 만 있어 `dist/` 에 빌드하는 저장소가 산출물을 소스로 셌다
       (실측: `cloudflare_proj` 90개 중 87개가 무시 대상).
    """

    def _git(self, root: Path, *args):
        subprocess.run(["git", *args], cwd=str(root), capture_output=True, check=True)

    def test_ignored_build_output_is_silent(self):
        with tempfile.TemporaryDirectory() as d:
            root = _repo(d, ["scripts"], n=C.OUT_OF_LIST_MIN + 5, extra="dist")
            self._git(root, "init", "-q")
            (root / ".gitignore").write_bytes(b"dist/\n")
            self.assertEqual(C.check_src_coverage(root), [])

    def test_visible_folder_is_still_counted(self):
        """대조군 — 무시되지 않은 폴더는 아직 «추가 전» 이어도 센다(`-co`)."""
        with tempfile.TemporaryDirectory() as d:
            root = _repo(d, ["scripts"], n=C.OUT_OF_LIST_MIN + 5, extra="app")
            self._git(root, "init", "-q")
            (root / ".gitignore").write_bytes(b"dist/\n")
            out = C.check_src_coverage(root)
        self.assertEqual([f.code for f in out], ["R6"])
        self.assertIn("app/", out[0].message)

    def test_tracked_name_list_folder_is_counted(self):
        """git 이 보는 `build/` 는 이름 목록에 있어도 센다 (2026-11-19 · `Q-501` · `SDD` §5.4).

        🔴 이름 목록은 git 이 없을 때만 값을 한다 — git 이 있으면 `.gitignore` 가 판정한다.
        """
        with tempfile.TemporaryDirectory() as d:
            root = _repo(d, ["scripts"], n=C.OUT_OF_LIST_MIN + 5, extra="build")
            self._git(root, "init", "-q")
            out = C.check_src_coverage(root)
        self.assertEqual([f.code for f in out], ["R6"])
        self.assertIn("build/", out[0].message)

    def test_tracked_documents_scripts_are_silent(self):
        """문서 폴더는 git 과 무관하게 건너뛴다 — 추적되는 측정 스크립트는 소스가 아니다.

        실측(2026-11-19): 이 저장소에서 문서 폴더까지 세면 목록 밖이 7 → 24 로 문턱을 넘었다.
        """
        with tempfile.TemporaryDirectory() as d:
            root = _repo(d, ["scripts"], n=C.OUT_OF_LIST_MIN + 5, extra="documents/Works/x")
            self._git(root, "init", "-q")
            self.assertEqual(C.check_src_coverage(root), [])

    def test_prescription_points_at_gitignore(self):
        """처방이 산출물을 `src_dirs` 로 이끌지 않게 — `.gitignore` 갈래를 함께 낸다."""
        with tempfile.TemporaryDirectory() as d:
            root = _repo(d, ["scripts"], n=C.OUT_OF_LIST_MIN + 5, extra="app")
            out = C.check_src_coverage(root)
        self.assertIn(".gitignore", out[0].note)


if __name__ == "__main__":
    unittest.main()
