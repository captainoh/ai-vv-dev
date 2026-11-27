# -*- coding: utf-8 -*-
"""따르는 저장소의 «경로 로더» 를 흉내 낸다 — `gen_common` 은 경로로 불려도 혼자 서야 한다.

설계: [DD-DS-29]<!--r149924754519--> «공용 파일은 경로로 불려도 혼자 서야 한다» (대기열 Q-531).

🔴 같은 프로세스에서 재면 못 잡는다 — `helpers` 가 이미 `scripts/` 를 import 경로에 올려 두어
   맨 이름 import 가 우연히 선다(`test_undecided.PathLoader` 가 그래서 놓쳤다 · 2026-11-27).
   그래서 격리 python(`-I` — 사용자 경로 · 환경 변수 · 스크립트 폴더를 경로에 넣지 않는다)을
   빈 임시 폴더에서 따로 띄운다. 표준 입력 python(`python -`)은 쓰지 않는다(`hook H12`).
"""

from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest

import helpers  # noqa: F401 — REPO 를 쓴다

GEN_COMMON = helpers.REPO / "scripts" / "gen_common.py"

# 따르는 저장소 `tools/spec_repo.py` 의 `load_gen_common` 과 같은 세 줄 — 등록 여부만 갈린다.
LOADER = r"""
import importlib.util, sys
from pathlib import Path
path, root, register = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3] == "1"
name = "gen_common" if register else "_spec_gen_common_unregistered"
s = importlib.util.spec_from_file_location(name, path)
mod = importlib.util.module_from_spec(s)
if register:
    sys.modules[s.name] = mod
s.loader.exec_module(mod)
assert str(path.parent) not in sys.path, "부르는 쪽 경로가 오염됐다"
assert mod.undecided_mark("ko").search("**미정**(2026-10-10)")
assert mod.collect_undecided(root) == []
print("OK")
"""


def run_loader(register: bool) -> subprocess.CompletedProcess:
    with tempfile.TemporaryDirectory() as tmp:
        return subprocess.run(
            [sys.executable, "-I", "-X", "utf8", "-c", LOADER, str(GEN_COMMON), tmp, "1" if register else "0"],
            cwd=tmp, capture_output=True, text=True, encoding="utf-8", timeout=60)


class FollowerPathLoader(unittest.TestCase):

    def test_registered_path_load_stands_alone(self):
        r = run_loader(register=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("OK", r.stdout)

    def test_unregistered_path_load_stands_alone(self):
        r = run_loader(register=False)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("OK", r.stdout)


if __name__ == "__main__":
    unittest.main()
