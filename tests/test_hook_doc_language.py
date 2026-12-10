# -*- coding: utf-8 -*-
"""hook 이 검사를 부를 때도 그 루트의 «문서 언어» 로 묶는다 — Mac 회차(2026-12-10) R1.

설계: documents/SDD/020_SDD_rule_monitoring/220_structural_words.md §22.5 (DD-RM-91 «문서 언어를 읽는 차례»)
시험 계획: IT-49 (hook 경로 — `hook H2` · `hook H8`)

🔴 결함의 꼴: 구조 낱말 정규식은 `check_docs` 를 import 할 때 한국어로 한 번 지어진다.
   검사기 진입(`bind_languages`)은 그 루트의 언어로 다시 짓지만, hook 은 표시 언어만 묶어
   영어 문서 루트의 편집마다 `W14` · `L2` · `D12` 거짓 지적을 냈다.
   그래서 각 시험은 hook 을 부르기 «전» 에 모듈 상태를 한국어로 되돌린다 — 새 프로세스와 같은 출발점이다.
"""

from __future__ import annotations

import contextlib
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import helpers  # noqa: F401 — scripts · hooks 경로를 넣는다

import check_docs as C
import display_language as DL
import struct_words as SW

import doc_check_notice as H2
import session_close_notice as H8

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
FALSE_CODES = ("W14", "L2", "D12")                 # Mac 회차에서 영어 루트에만 났던 지적
CODE_RE = re.compile(r"\[([A-Z]\d+)\]")


def run(script: str, root: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, "-X", "utf8", str(SCRIPTS / script), "--root", str(root), *args],
                          capture_output=True, text=True, encoding="utf-8")


def seed(root: Path, lang: str) -> None:
    """도구형으로 심고 생성기와 기준선을 돈다 — 검사기 진입이 본 «정답» 을 기준선에 남긴다."""
    root.mkdir(parents=True)
    (root / ".doccheck.json").write_text(json.dumps({"doc_language": lang}), encoding="utf-8")
    r = run("seed_docs.py", root, "--type", "tool")
    assert r.returncode == 0, (r.stdout, r.stderr)
    for script, *args in (["gen_completed_index.py"], ["gen_traceability.py"],
                          ["gen_tags.py", "--sync-refs"], ["gen_tags.py"]):
        run(script, root, *args)
    run("check_docs.py", root, "--update-baseline")


def reset_to_import_state() -> None:
    """모듈을 import 직후의 한국어 상태로 — 앞 시험이 묶어 둔 언어에 기대지 않는다."""
    SW.bind("ko")
    C._build_struct_patterns()


class _Seeded(unittest.TestCase):
    lang = "en"

    @classmethod
    def setUpClass(cls):
        # 🔴 hook 이 묶는 언어는 모듈 전역이다 — 끝나고 되돌리지 않으면 뒤 시험이 영어 문장을 받는다
        cls.saved = (DL._bound, DL._doc_bound, SW.bound())
        cls.tmp = Path(tempfile.mkdtemp(prefix="hook_doc_lang_"))
        cls.root = cls.tmp / "proj"
        seed(cls.root, cls.lang)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)
        DL._bound, DL._doc_bound, sw = cls.saved
        SW.bind(sw)
        C._build_struct_patterns()

    def setUp(self):
        reset_to_import_state()

    def run_h2(self, target: Path) -> str:
        buf, old = io.StringIO(), sys.stdin
        sys.stdin = io.StringIO(json.dumps({"tool_name": "Edit", "cwd": str(self.root),
                                            "tool_input": {"file_path": str(target)}}))
        try:
            with contextlib.redirect_stderr(buf), contextlib.redirect_stdout(io.StringIO()):
                H2.main()
        finally:
            sys.stdin = old
        return buf.getvalue()

    def targets(self) -> list[Path]:
        docs = self.root / "documents"
        found = sorted(docs.glob("OCD/*.md")) + sorted(docs.glob("glossary.md"))
        self.assertTrue(found, "심긴 OCD · glossary 가 없다 — seed 꼴이 바뀌었다")
        return found


class TestH2EnglishRoot(_Seeded):
    """영어 루트의 문서를 고친 직후 — 구조 낱말 거짓 지적이 없다."""

    def test_no_structural_false_findings(self):
        for target in self.targets():
            with self.subTest(target=target.name):
                codes = set(CODE_RE.findall(self.run_h2(target)))
                self.assertFalse(codes & set(FALSE_CODES), f"{target.name}: {sorted(codes)}")


class TestH2KoreanRoot(TestH2EnglishRoot):
    """한국어 루트는 판정이 그대로다 — 같은 시험이 한국어로도 조용하다."""
    lang = "ko"


class TestH8EnglishRoot(_Seeded):
    """턴 끝 마감 — 기준선(검사기 진입이 본 것)보다 «늘었다» 를 내지 않는다."""

    def test_queue_regressions_silent(self):
        self.assertEqual(H8.queue_regressions(self.root), [])

    def test_repo_regressions_silent(self):
        self.assertEqual(H8.repo_regressions(self.root), [])


if __name__ == "__main__":
    unittest.main()
