# -*- coding: utf-8 -*-
"""도구의 도움말(`--help`)도 표시 언어로 — 같은 도구를 ko · en 으로 돌려 이름이 같고 문장만 다르다.

설계: documents/SDD/020_SDD_rule_monitoring/260_display_language.md §26.1<!--r640568254027--> · §26.2<!--r100471352443--> (DD-RM-88 · DD-RM-89)
시험 계획: IT-47(이름 단언)의 몫 — `Q-509` 구현 묶음 2-5

🔴 `argparse` 는 도움말 문장을 인자를 읽기 «전» 에 받는다 — 그래서 도구는 `bind_from_argv` 로
   루트만 먼저 읽어 언어를 묶는다. 이 시험은 그 루트를 `--root`(또는 `--repo`)로 줄 때와
   지금 폴더로 줄 때를 함께 본다.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import display_language as DL  # noqa: E402
import message_assert as MA  # noqa: E402

HANGUL = re.compile("[가-힣]")
NAME = re.compile(r'"([a-z_0-9]+(?:\.[a-z_0-9]+)*\.help\.[a-z_0-9.]+)"')

# 도구 → 루트를 주는 인자(없으면 지금 폴더로 고른다)
TOOLS = {
    "scripts/check_all.py": "--root", "scripts/check_answer.py": "--root",
    "scripts/check_change_contract.py": "--root", "scripts/check_doc_staleness.py": "--root",
    "scripts/check_docs.py": "--root", "scripts/check_surface.py": "--root",
    "scripts/export_public.py": "--repo", "scripts/gen_changelog_index.py": "--root",
    "scripts/gen_code_map_index.py": "--root", "scripts/gen_completed_index.py": "--root",
    "scripts/gen_migration_table.py": "--root", "scripts/gen_module_task.py": "--root",
    "scripts/gen_surface_prompt.py": None, "scripts/gen_tags.py": "--root",
    "scripts/gen_traceability.py": "--root", "scripts/gen_undecided.py": "--root",
    "scripts/gen_work_task_index.py": "--root", "scripts/gen_works_index.py": "--root",
    "scripts/measure/count_c2_target.py": "--root", "scripts/measure/count_c2_volume.py": "--root",
    "scripts/measure/count_record_tables.py": "--root", "scripts/normalize_frontmatter.py": "--root",
    "scripts/number_ledger.py": "--root", "scripts/relink_docs.py": "--repo",
    "scripts/replay_hook.py": None, "scripts/repo_plugin.py": "--repo",
    "scripts/seed_docs.py": "--root", "scripts/spec_worktree.py": "--repo",
    "scripts/sweep_candidates.py": "--root", "skills/doc-split/scripts/split_verify.py": "--root",
}


def help_names(tool: str) -> list[str]:
    """그 도구가 도움말에 쓰는 알림 이름 — 소스에서 읽는다(시험이 이름을 손으로 적지 않는다)."""
    return sorted(set(NAME.findall((REPO / tool).read_text(encoding="utf-8"))))


def run_help(tool: str, root: Path, via_flag: bool) -> str:
    flag = TOOLS[tool]
    cmd = [sys.executable, str(REPO / tool)]
    cwd = REPO
    if via_flag and flag:
        cmd += [flag, str(root)]
    else:
        cwd = root
    # 넓은 폭 — `argparse` 가 줄을 접지 않게 해서 문장을 조각째 찾는다
    env = dict(os.environ, COLUMNS="10000", PYTHONIOENCODING="utf-8")
    r = subprocess.run(cmd + ["--help"], cwd=cwd, capture_output=True, text=True,
                       encoding="utf-8", env=env, timeout=120)
    assert r.returncode == 0, (tool, r.stderr[-400:])
    return r.stdout


def present(output: str, name: str, lang: str) -> bool:
    """자리표시를 뺀 조각이 다 있나 — `argparse` 는 `%%` 를 `%` 로 찍는다."""
    return all(part.replace("%%", "%") in output for part in MA.message_parts(name, lang))


class BindFromArgv(unittest.TestCase):
    """도움말 전 묶기 — 인자의 루트를 먼저 읽고, 없으면 지금 폴더."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.en = Path(self._tmp.name)
        (self.en / ".doccheck.json").write_text(json.dumps({"display_language": "en"}), encoding="utf-8")
        DL.reset_notices()

    def tearDown(self):
        DL.unbind()
        self._tmp.cleanup()

    def test_root_flag(self):
        self.assertEqual(DL.bind_from_argv(["--root", str(self.en), "--json"]), "en")

    def test_root_equals(self):
        self.assertEqual(DL.bind_from_argv([f"--root={self.en}"]), "en")

    def test_other_flag(self):
        self.assertEqual(DL.bind_from_argv(["--repo", str(self.en)], flags=("--repo",)), "en")

    def test_flag_not_listed_is_ignored(self):
        """그 도구가 루트로 쓰지 않는 인자는 보지 않는다 — 지금 폴더(이 저장소 · 한국어)로 고른다."""
        cwd = os.getcwd()
        try:
            os.chdir(REPO)
            self.assertEqual(DL.bind_from_argv(["--repo", str(self.en)]), "ko")
        finally:
            os.chdir(cwd)


class HelpByLanguage(unittest.TestCase):
    """도구마다 `--help` 를 ko · en 으로 — 같은 이름의 문장이 그 언어로 나오고, en 에는 한글이 없다."""

    @classmethod
    def setUpClass(cls):
        cls._tmp = tempfile.TemporaryDirectory()
        base = Path(cls._tmp.name)
        cls.roots = {}
        for lang in ("ko", "en"):
            root = base / lang
            root.mkdir()
            (root / ".doccheck.json").write_text(json.dumps({"display_language": lang}), encoding="utf-8")
            cls.roots[lang] = root

    @classmethod
    def tearDownClass(cls):
        cls._tmp.cleanup()

    def test_every_tool(self):
        for tool in TOOLS:
            names = help_names(tool)
            with self.subTest(tool=tool):
                self.assertTrue(names, f"{tool} 에 도움말 이름이 없다")
                for lang in ("ko", "en"):
                    out = run_help(tool, self.roots[lang], via_flag=True)
                    missing = [n for n in names if not present(out, n, lang)]
                    self.assertFalse(missing, f"{tool} ({lang}) 도움말에 없는 이름: {missing}")
                    if lang == "en":
                        left = [ln for ln in out.splitlines() if HANGUL.search(ln)]
                        self.assertFalse(left, f"{tool} 영어 도움말에 한글: {left[:3]}")

    def test_cwd_when_no_flag(self):
        """루트 인자를 주지 않으면 지금 폴더의 언어 — 영어 저장소 안에서 부르면 영어다."""
        for tool in ("scripts/gen_tags.py", "scripts/replay_hook.py", "scripts/gen_surface_prompt.py"):
            with self.subTest(tool=tool):
                out = run_help(tool, self.roots["en"], via_flag=False)
                self.assertTrue(all(present(out, n, "en") for n in help_names(tool)))


class WhereValues(unittest.TestCase):
    """`gen_tags` 의 «어디서» 값 — 코드는 한국어 값으로 비교하고, 화면에 낼 때만 이름으로 옮긴다(사람 «다섯 다 가 (권고)»)."""

    def tearDown(self):
        DL.unbind()

    def test_display_only(self):
        import gen_tags
        for where, name in gen_tags.WHERE_NAME.items():
            for lang in ("ko", "en"):
                DL._bound = lang   # 묶음을 바로 둔다 — 루트를 만들지 않고 두 언어를 본다
                self.assertEqual(gen_tags.where_text(where), MA.rendered(name, lang))
        DL._bound = "en"
        self.assertEqual(gen_tags.where_text("미해소"), "미해소")   # 표에 없는 값은 그대로


if __name__ == "__main__":
    unittest.main()
