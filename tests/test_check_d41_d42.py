# -*- coding: utf-8 -*-
"""D41·D42 선언이 «없는 실물» 을 가리킨다 (`SR-96`·`SR-97` · `SDD` §14.4).

🔴 이 시험이 지키는 것 넷.

  침묵      — 그 축이 «없는» 저장소에서 조용한가. 안 조용하면 배포처가 매번 운다.
  발화      — 명령이 가리키는 실물을 지우면 «오류» 가 나는가.
  선언 자신 — 선언 파일이 사라졌는데 부모 폴더가 있으면 알리는가(개명 의심).
  이야기    — `$comment` 가 «말하는» script 이름을 세지 않는가.

🔴 넷째가 가장 잘 깨진다 — `hooks.json` 의 주석 배열이 되돌리기 안내로
   script 이름을 여러 번 «이야기» 한다. 세면 그 안내가 전부 지적이 된다.
"""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

import helpers  # noqa: F401 — `scripts/` 를 sys.path 에 넣는다

import check_docs as C


def _decl(*commands: str) -> dict:
    return {"hooks": {"Stop": [{"hooks": [
        {"type": "command", "command": c} for c in commands]}]}}


CMD = 'python "${CLAUDE_PLUGIN_ROOT}/%s"'


class HookCommands(unittest.TestCase):
    """`D41` — hook 선언이 부르는 것이 실재하나."""

    def _repo(self, tmp: str, decl: dict | None, *live: str) -> Path:
        r = Path(tmp)
        (r / "hooks").mkdir()
        (r / "scripts").mkdir()
        for rel in live:
            (r / rel).write_text("", encoding="utf-8")
        if decl is not None:
            (r / "hooks/hooks.json").write_text(json.dumps(decl), encoding="utf-8")
        return r

    def test_silent_when_the_axis_is_absent(self):
        """그 저장소에 `hooks/` 가 없다 — 결함이 아니다 (`SR-97` (1))."""
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(C.check_hook_commands(Path(tmp)), [])

    def test_silent_when_everything_resolves(self):
        with tempfile.TemporaryDirectory() as tmp:
            r = self._repo(tmp, _decl(CMD % "hooks/live.py"), "hooks/live.py")
            self.assertEqual(C.check_hook_commands(r), [])

    def test_reports_a_command_pointing_at_nothing(self):
        """심은 결함 — 이것이 안 뜨면 hook 이 죽어도 조용하다."""
        with tempfile.TemporaryDirectory() as tmp:
            r = self._repo(tmp, _decl(CMD % "scripts/gone.py"))
            got = C.check_hook_commands(r)
            self.assertEqual(len(got), 1)
            self.assertIn("gone.py", got[0].message)
            self.assertTrue(got[0].is_error, "D41 은 오류 등급이다")

    def test_counts_the_launcher_as_well_as_the_script(self):
        """실행기를 거치는 꼴 — 실행기가 사라져도 hook 이 전부 죽는다([DD-RM-85]<!--r679743071955--> · `Q-325`)."""
        launcher = 'sh "${CLAUDE_PLUGIN_ROOT}/hooks/run_python.sh" "${CLAUDE_PLUGIN_ROOT}/%s"'
        with tempfile.TemporaryDirectory() as tmp:
            r = self._repo(tmp, _decl(launcher % "hooks/live.py"), "hooks/live.py")
            got = C.check_hook_commands(r)
            self.assertEqual(len(got), 1)
            self.assertIn("run_python.sh", got[0].message)
            (r / "hooks/run_python.sh").write_text("", encoding="utf-8")
            self.assertEqual(C.check_hook_commands(r), [])

    def test_reports_the_declaration_itself_when_it_moved(self):
        """폴더는 있는데 선언만 없다 — 개명 의심 (`SR-97` (2)·(3))."""
        with tempfile.TemporaryDirectory() as tmp:
            r = self._repo(tmp, None)
            got = C.check_hook_commands(r)
            self.assertEqual(len(got), 1)
            self.assertEqual(got[0].name, "D41.decl_missing")

    def test_does_not_count_names_the_comment_talks_about(self):
        """🔴 `$comment` 는 «이야기» 다 — 세면 되돌리기 안내가 전부 지적이 된다."""
        with tempfile.TemporaryDirectory() as tmp:
            decl = _decl(CMD % "hooks/live.py")
            decl["$comment"] = ["되돌리기 — hooks/never_existed.py 의 main 을 지운다"]
            r = self._repo(tmp, decl, "hooks/live.py")
            self.assertEqual(C.check_hook_commands(r), [])


class DeployDeclarations(unittest.TestCase):
    """`D42` — 배포 선언의 `src`·`handler`·`overlay` 가 실재하나."""

    def test_silent_without_a_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(C.check_deploy_declarations(Path(tmp)), [])

    def test_silent_when_every_declared_path_exists(self):
        with tempfile.TemporaryDirectory() as tmp:
            r = Path(tmp)
            (r / "skills").mkdir()
            (r / "directives").mkdir()
            (r / "directives/claude.partial.md").write_text("", encoding="utf-8")
            (r / "manifest.yaml").write_text(
                "rules:\n  - id: a\n    src: skills/\n"
                "    overlay:\n      claude: directives/claude.partial.md\n",
                encoding="utf-8")
            self.assertEqual(C.check_deploy_declarations(r), [])

    def test_reports_src_handler_and_overlay(self):
        """셋을 «따로» 잰다 — 하나만 물면 나머지 둘이 조용해진다."""
        with tempfile.TemporaryDirectory() as tmp:
            r = Path(tmp)
            (r / "manifest.yaml").write_text(
                "rules:\n  - id: a\n    src: gone/\n"
                "  - id: b\n    handler: adapters/gone\n"
                "  - id: c\n    overlay:\n      claude: directives/gone.md\n",
                encoding="utf-8")
            keys = {f.message.split("`")[1] for f in C.check_deploy_declarations(r)}
            self.assertEqual(keys, {"src", "handler", "overlay"})

    def test_the_map_destination_is_not_judged(self):
        """`map` 은 저장소 «밖» 이다 — 여기서 실재를 물으면 늘 운다."""
        with tempfile.TemporaryDirectory() as tmp:
            r = Path(tmp)
            (r / "skills").mkdir()
            (r / "manifest.yaml").write_text(
                "rules:\n  - id: a\n    src: skills/\n    map: { codex: skills }\n",
                encoding="utf-8")
            self.assertEqual(C.check_deploy_declarations(r), [])


if __name__ == "__main__":
    unittest.main()
