# -*- coding: utf-8 -*-
"""`doc-seed` 5 절에 적힌 명령을 «글에서 뽑아» 빈 저장소에서 차례로 돌린다 — 커밋하면 `check_all` 이 통과해야 한다.

절차의 정본: skills/doc-seed/SKILL.md §5<!--r574593728217-->

🔴 결함의 꼴(2026-12-19 두 장치의 회차): 차례에 `gen_undecided.py` 가 없어 18단계가, `Tag.md` 가 닻 심기 «뒤» 에
   태어나 10단계가 실패했다. 글대로 밟은 사람만 막히고 시험은 조용했다 — 그래서 명령을 여기 옮겨 적지 않고 글에서 뽑는다.
🔴 모르는 꼴의 명령 줄이 생기면 «건너뛰지 않고» 실패한다 — 조용히 빠지면 시험이 다른 차례를 잰다.
"""

from __future__ import annotations

import base64
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from helpers import REPO

SKILL = REPO / "skills" / "doc-seed" / "SKILL.md"
SECTION = re.compile(r"^## 5\. .*?^```powershell\n(.*?)^```", re.M | re.S)
CONTENT = re.compile(r"^(Set|Add)-Content -Path <project>/(\S+)(?: -Encoding utf8)? -Value (.+)$")
TEXTS = re.compile(r"\"([^\"]*)\"|'([^']*)'")
COMMENT = re.compile(r"\s+#(?![^'\"]*['\"]).*$")        # 줄 끝 설명 — 따옴표 안의 # 은 값이다
ONLY_WHEN_ABSENT = "if (-not (Test-Path <project>/CLAUDE.md)) { "
CASES = [(kind, lang) for kind in ("product", "module", "tool") for lang in ("ko", "en")]
FAILED_STEP = re.compile(r"^\s*(\d+)\) .*\(exit [1-9]\d*\)", re.M)


def commands() -> list[str]:
    """5 절 코드 블록의 명령 줄 — 설명 줄과 빈 줄은 뺀다."""
    block = SECTION.search(SKILL.read_text(encoding="utf-8")).group(1)
    return [COMMENT.sub("", l) for l in block.splitlines() if l.strip() and not l.startswith("#")]


def run(args: list[str], cwd: Path) -> subprocess.CompletedProcess:
    env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "PYTHONIOENCODING": "utf-8",
           "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.invalid",
           "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.invalid"}
    return subprocess.run(args, cwd=cwd, env=env, capture_output=True, text=True, encoding="utf-8",
                          errors="replace")          # PowerShell 의 알림은 그 장치의 인코딩으로 온다


def follow(line: str, root: Path, kind: str, edition: str) -> subprocess.CompletedProcess | None:
    """명령 한 줄을 밟는다 — 파일을 쓰는 두 명령은 여기서 흉내 낸다(장치에 PowerShell 이 없어도 돈다)."""
    if line.startswith(ONLY_WHEN_ABSENT):
        line = line[len(ONLY_WHEN_ABSENT):].rstrip().removesuffix("}").rstrip()
    if "chain_id_scheme" in line:
        return None                                     # 분류 번호를 켠 사람만 밟는 줄이다
    m = CONTENT.match(line)
    if m:
        target = root / m.group(2)
        text = "".join((a or b) + "\n" for a, b in TEXTS.findall(m.group(3)))
        before = target.read_bytes() if m.group(1) == "Add" and target.is_file() else b""
        target.write_bytes(before + text.encode("utf-8"))
        return None
    words = (line.replace("<project>", ".").replace("<ai_agent_skills>", REPO.as_posix())
             .replace("<유형>", kind).replace("<현재 규격버전>", edition))
    if "<" in words:
        raise AssertionError(f"모르는 자리표시자가 있다: {line}")
    args = [a or b or c for a, b, c in re.findall(r"\"([^\"]*)\"|'([^']*)'|(\S+)", words)]
    if args[0] not in ("python", "git"):
        raise AssertionError(f"모르는 꼴의 명령이다: {line}")
    return run([sys.executable if args[0] == "python" else "git", *args[1:]], root)


def walk(case: tuple[str, str]) -> dict:
    """한 유형 · 한 언어로 끝까지 밟고, 커밋 앞뒤의 `check_all` 을 본다."""
    kind, lang = case
    edition = json.loads((REPO / ".doccheck.json").read_text(encoding="utf-8"))["doc_system_version"]
    bad: list[str] = []
    before = ""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp) / "my_app"
        root.mkdir()
        if lang != "ko":
            (root / ".doccheck.json").write_text(json.dumps({"doc_language": lang}), encoding="utf-8")
        for line in commands():
            got = follow(line, root, kind, edition)
            if got is None:
                continue
            if "check_all.py" in line:
                before = got.stdout
            elif got.returncode:
                bad.append(f"{line}\n{got.stdout[-800:]}{got.stderr[-800:]}")
        run(["git", "add", "-A"], root)
        run(["git", "commit", "-q", "-m", "seed"], root)
        check = [sys.executable, str(REPO / "scripts" / "check_all.py"), "--root", ".", "--quiet"]
        last = run(check, root)
        docs = run([sys.executable, str(REPO / "scripts" / "check_docs.py"), "--root", ".", "--json"], root)
    return {"bad": bad, "before": set(FAILED_STEP.findall(before)), "ran": bool(before),
            "after": last.returncode, "out": last.stdout, "docs": docs.stdout}


class TestDocSeedSequence(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        with ThreadPoolExecutor(max_workers=3) as pool:      # 한 벌이 `check_all` 을 두 번 부른다 — 장치를 몰아붙이지 않는다
            cls.got = dict(zip(CASES, pool.map(walk, CASES)))

    def each(self, judge) -> None:
        """여섯 벌을 다 본다 — 한 벌이 실패해도 나머지를 잰다."""
        for (kind, lang), got in self.got.items():
            with self.subTest(kind=kind, lang=lang):
                judge(got)

    def test_every_command_succeeds(self):
        self.each(lambda got: self.assertEqual(got["bad"], []))

    def test_only_the_uncommitted_notice_fails_before_the_commit(self):
        """커밋 «전» 에 남는 것은 변경 계약(1단계)뿐이다 — 글이 그렇게 말한다."""
        self.each(lambda got: self.assertTrue(got["ran"], "5 절에 check_all 이 없다"))
        self.each(lambda got: self.assertLessEqual(got["before"], {"1"}))

    def test_check_all_passes_after_the_commit(self):
        self.each(lambda got: self.assertEqual(got["after"], 0, got["out"][-2000:]))

    def test_root_instruction_file_is_planted(self):
        """루트 `CLAUDE.md` 걸음이 차례에 있고, 그 파일의 길이 이어진다(`검사 D65`)."""
        self.each(lambda got: self.assertNotIn('"D65"', got["docs"]))

class TestWrittenText(unittest.TestCase):
    """파일에 쓰는 명령의 «인코딩» — 위 시험은 쓰기를 흉내 내므로 이것을 못 본다.

    🔴 Windows PowerShell 5.1 은 `-Encoding` 이 없으면 그 장치의 옛 인코딩으로 쓴다 — 한글이 깨진 채 `검사 D65` 도 조용했다.
    """

    def test_non_ascii_text_names_its_encoding(self):
        for line in commands():
            # `<…>` 는 따르는 쪽이 바꿔 적는 자리라 빼고 본다
            if "-Content " in line and not re.sub(r"<[^>]*>", "", line.split("-Value", 1)[1]).isascii():
                with self.subTest(line=line):
                    self.assertIn(" -Encoding utf8 ", line)

    def test_real_shells_write_utf8(self):
        line = next(l for l in commands() if l.startswith(ONLY_WHEN_ABSENT))
        shells = [s for s in ("powershell", "pwsh") if shutil.which(s)]
        if not shells:
            self.skipTest("PowerShell 이 없는 장치다")
        for shell in shells:
            with self.subTest(shell=shell), tempfile.TemporaryDirectory() as tmp:
                command = line.replace("<project>", Path(tmp).as_posix())
                code = base64.b64encode(command.encode("utf-16-le")).decode("ascii")
                run([shell, "-NoProfile", "-EncodedCommand", code], Path(tmp))
                self.assertIn("문서 지도", (Path(tmp) / "CLAUDE.md").read_bytes().decode("utf-8"))


if __name__ == "__main__":
    unittest.main()
