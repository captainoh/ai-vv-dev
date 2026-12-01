"""장치 설정 물려받기 · `검사 D66` · 회귀 시험의 실행 환경 (묶음 `W15` · 2026-11-14).

- [DD-RM-77] — 흡수한 module 루트에 장치 설정이 없으면 품은 저장소의 것을 쓴다 · git 최상위를 넘지 않는다 ·
  hook · 표면 검사기 · `검사 D35` 가 한 함수를 쓴다 · 두 벌이 다르면 `D66` 이 알린다(기준선 밖).
- [DD-RM-78] — `.doccheck.json` 의 `test_python` 으로 실행 파일을 한 번 풀고 조각은 그것으로 띄운다 ·
  못 풀면 «실패» 가 아니라 이유를 낸다.
"""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

import helpers  # noqa: F401 — `scripts/` 를 가져오기 경로에 넣는다
import device_config as D
import check_docs as C
import check_all as A
import check_surface as S

sys.path.insert(0, str(Path(__file__).resolve().parent))
import message_assert as MA  # noqa: E402 — 출력은 «이름» 으로 단언한다

CFG = ".surface_check.json"


def _repo(base: Path) -> tuple[Path, Path]:
    """품은 저장소(git 최상위 · documents) 와 그 안의 module 루트(documents · .git 없음)."""
    top = base / "host"
    (top / ".git").mkdir(parents=True)
    (top / "documents").mkdir()
    mod = top / "backend"
    (mod / "documents" / "SDD").mkdir(parents=True)
    return top, mod


def _put(p: Path, cmd: str) -> None:
    p.write_text(json.dumps({"cmd": cmd}), encoding="utf-8")


class TestFind(unittest.TestCase):
    def test_module_inherits_containing_config(self):
        with tempfile.TemporaryDirectory() as d:
            top, mod = _repo(Path(d).resolve())   # 찾는 함수는 git 최상위(실경로)를 돌려준다 — macOS 임시 폴더는 링크다(2026-11-30 Mac 회차)
            _put(top / CFG, "host")
            self.assertEqual(D.find(mod), top / CFG)
            self.assertEqual(S.reviewer_config(mod)["cmd"], "host")   # 손 검사기도 같은 함수

    def test_own_file_wins(self):
        with tempfile.TemporaryDirectory() as d:
            top, mod = _repo(Path(d))
            _put(top / CFG, "host")
            _put(mod / CFG, "mine")
            self.assertEqual(D.find(mod), mod / CFG)

    def test_git_top_does_not_climb(self):
        """단독으로 연 자리 — 그 루트가 곧 최상위라 위의 것을 집지 않는다."""
        with tempfile.TemporaryDirectory() as d:
            base = Path(d)
            (base / "documents").mkdir()
            _put(base / CFG, "workspace")
            solo = base / "solo"
            (solo / ".git").mkdir(parents=True)
            (solo / "documents").mkdir()
            self.assertIsNone(D.find(solo))
            self.assertIsNone(D.containing_root(solo))

    def test_outside_git_does_not_inherit(self):
        with tempfile.TemporaryDirectory() as d:
            base = Path(d)
            (base / "documents").mkdir()
            _put(base / CFG, "outer")
            inner = base / "inner"
            (inner / "documents").mkdir(parents=True)
            self.assertIsNone(D.find(inner))


class TestD35Inherited(unittest.TestCase):
    def test_inherited_counts_as_present(self):
        with tempfile.TemporaryDirectory() as d:
            top, mod = _repo(Path(d))
            _put(top / CFG, "host")
            paths = [f.path for f in C.check_config_presence(mod) if f.code == "D35"]
            self.assertNotIn(CFG, paths)

    def test_missing_everywhere_still_notices(self):
        with tempfile.TemporaryDirectory() as d:
            top, mod = _repo(Path(d))
            paths = [f.path for f in C.check_config_presence(mod) if f.code == "D35"]
            self.assertIn(CFG, paths)


class TestD66(unittest.TestCase):
    def _codes(self, root: Path) -> list:
        return [f.code for f in C.check_device_config_split(root)]

    def test_differing_copies_warn(self):
        with tempfile.TemporaryDirectory() as d:
            top, mod = _repo(Path(d))
            _put(top / CFG, "new-model")
            _put(mod / CFG, "old-model")
            got = C.check_device_config_split(mod)
            self.assertEqual([f.code for f in got], ["D66"])
            self.assertFalse(got[0].is_error)

    def test_same_value_is_silent_even_if_formatted_differently(self):
        with tempfile.TemporaryDirectory() as d:
            top, mod = _repo(Path(d))
            (top / CFG).write_text('{"cmd": "x", "log_file_arg": "--log"}', encoding="utf-8")
            (mod / CFG).write_text('{\n "log_file_arg": "--log",\n "cmd": "x"\n}', encoding="utf-8")
            self.assertEqual(self._codes(mod), [])

    def test_one_side_only_is_silent(self):
        with tempfile.TemporaryDirectory() as d:
            top, mod = _repo(Path(d))
            _put(mod / CFG, "mine")
            self.assertEqual(self._codes(mod), [])
            self.assertEqual(self._codes(top), [])          # 최상위는 물려받을 곳이 없다

    def test_not_counted_in_baseline(self):
        f = C.Finding("D66", CFG, 0, "다르다", "")
        self.assertNotIn("D66", C.count_warnings([f]))

    def test_edition_gate_registered(self):
        self.assertEqual(C.CODE_SINCE.get("D66"), "v8.297")


class TestTestPython(unittest.TestCase):
    def _root(self, d: str, cfg: dict | None) -> Path:
        root = Path(d)
        if cfg is not None:
            (root / ".doccheck.json").write_text(json.dumps(cfg), encoding="utf-8")
        return root

    def test_no_key_uses_launching_python(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(A.test_python(self._root(d, {}))[0], sys.executable)
            self.assertEqual(A.test_python(self._root(d, None))[0], sys.executable)

    def test_key_resolves_once_to_an_executable(self):
        with tempfile.TemporaryDirectory() as d:
            exe, why = A.test_python(self._root(d, {"test_python": [sys.executable]}))
            self.assertEqual(why, "")
            self.assertTrue(Path(exe).is_file())

    def test_unresolvable_runtime_gives_reason_not_failure(self):
        with tempfile.TemporaryDirectory() as d:
            root = self._root(d, {"test_python": ["no-such-runtime-w15"]})
            (root / "tests").mkdir()
            exe, why = A.test_python(root)
            self.assertIsNone(exe)
            self.assertTrue(MA.has_parts(why, "check_all.test_python_exc"), why)
            label, rc, out = A.run_tests(str(root))
            self.assertIsNone(rc)                          # «실패» 로 세지 않는다 — 건너뜀
            self.assertIn("test_python", out)

    def test_malformed_key_gives_reason(self):
        with tempfile.TemporaryDirectory() as d:
            exe, why = A.test_python(self._root(d, {"test_python": "conda run"}))
            self.assertIsNone(exe)
            self.assertEqual(why, MA.rendered("check_all.test_python_not_list", key="test_python"))

    def test_key_is_listed_for_print_config(self):
        self.assertIn("test_python", C.config_keys())


if __name__ == "__main__":
    unittest.main()
