# -*- coding: utf-8 -*-
"""비밀 등급 폴더에 문서를 심어도 생성물과 지적이 같다 — 비밀 등급 관문 시험.

설계: documents/SDD/020_SDD_rule_monitoring/230_secret_grades.md §23.4<!--r341480316276--> (DD-RM-61 ~ 63)
      documents/SDD/050_SDD_tag_tool/030_scope_modes.md §3.7 (DD-TT-13) — 이 시험이 그 계약도 함께 잰다
요구: SR-153 ~ SR-159
경위: documents/Implementation/rule_monitoring/doc_checker/feature_task/phase_259.md
      documents/Implementation/tag_tool/gen_tags/feature_task/phase_52.md

🔴 이 시험은 «고치기 전에는 실패» 해야 한다 — 2026-10-25 코드 읽기에서 도구가 폴더를 그대로 훑는 것을 보았다.
🔴 판정선은 기준선이다 — 같은 project 를 비밀 폴더 없이 돌린 결과. 세어서 고정하지 않는다.
"""
from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402
from test_structural_gloss import findings, run_generators, seed_project  # noqa: E402

# 비밀 문서에만 있는 글 — 공개 쪽 어디에서도 나오면 안 된다.
SENTINEL = "SECRET-VALUE-7731"
ANCHOR = "900000000017"
POLICY_REL = "documents/secret/policy.md"
LEVEL1_REL = "documents/secret/level_1/note.md"
README_REL = "documents/README.md"
REF_LINE = f"값은 [운영 한도](secret/level_2/Reference/limits.md)<!--r{ANCHOR}--> 를 본다."

POLICY = """---
type: secret_policy
updated: 2026-10-26
status: draft
---

# 비밀 등급 정책

숫자가 작을수록 좁게 퍼진다.

| 등급 | 자기 저장소 | 다른 저장소 | 무엇을 두나 |
|---|---|---|---|
| `level_1` | 커밋 안 함 | 안 냄 | 이 장치에만 둘 수치 |
| `level_2` | 커밋 | 안 냄 | 사업 문서 |
"""

# 비밀 폴더에 심는 것 — 공개 쪽에 있었다면 사전 행 · 지적 · 색인 행을 낳았을 꼴만 고른다.
SECRET_FILES = {
    "documents/secret/level_2/Reference/limits.md": f"""---
type: reference
updated: 2026-10-26
status: draft
tag: t900000000018
---

# 운영 한도

## 일일 한도는 {SENTINEL} [한도]<!--t{ANCHOR}-->

[없는 문서](nowhere.md) · [모르는 번호](../../../README.md)<!--r999999999999-->
""",
    "documents/secret/level_2/Project_Task/completed_001_030/entry_2026-10-26_secret.md": f"""---
type: completed_entry
updated: 2026-10-26
status: closed
---

# {SENTINEL} 를 정했다
""",
    LEVEL1_REL: f"# 이 장치에만 — {SENTINEL}\n",
}


def write(root: Path, rel: str, text: str) -> None:
    p = root / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(text.encode("utf-8"))


def add_ref(root: Path) -> None:
    p = root / README_REL
    p.write_bytes(p.read_bytes() + f"\n{REF_LINE}\n".encode("utf-8"))


def public_files(root: Path) -> dict[str, bytes]:
    """비밀 폴더 밖의 모든 파일 — 생성물이 «같다» 를 바이트로 잰다."""
    out = {}
    for p in sorted(root.rglob("*")):
        rel = p.relative_to(root).as_posix()
        if p.is_file() and ".git" not in p.parts and not rel.startswith("documents/secret/level_"):
            out[rel] = p.read_bytes()
    return out


def run_check(root: Path) -> tuple[list, str]:
    buf = StringIO()
    with redirect_stdout(buf):
        got = C.run(root, "documents")
    return got, buf.getvalue()


def git(root: Path, *args: str) -> None:
    subprocess.run(["git", *args], cwd=str(root), check=True, capture_output=True)


class SecretGrades(unittest.TestCase):
    """기준선 셋 — A0(정책만) · A(공개 문서에 비밀 참조 · 대상 없음) · B(A + 비밀 폴더)."""

    @classmethod
    def setUpClass(cls) -> None:
        cls._td = tempfile.mkdtemp()
        cls.a0 = Path(cls._td) / "a0"
        seed_project(cls.a0)
        write(cls.a0, POLICY_REL, POLICY)
        run_generators(cls.a0)
        cls.f_a0 = findings(cls.a0)

        cls.a = Path(cls._td) / "a"
        shutil.copytree(cls.a0, cls.a)
        add_ref(cls.a)
        run_generators(cls.a)
        cls.f_a = findings(cls.a)
        cls.files_a = public_files(cls.a)

        cls.b = Path(cls._td) / "b"
        shutil.copytree(cls.a0, cls.b)
        add_ref(cls.b)
        for rel, text in SECRET_FILES.items():
            write(cls.b, rel, text)
        cls.runs_b = run_generators(cls.b)
        cls.f_b = findings(cls.b)
        cls.files_b = public_files(cls.b)

    @classmethod
    def tearDownClass(cls) -> None:
        shutil.rmtree(cls._td, ignore_errors=True)

    # ── 걸음 3 — 심어도 같다 ────────────────────────────────────────────
    def test_생성기가_거부하지_않는다(self):
        bad = [(name, out.splitlines()[-1] if out else "") for name, rc, out in self.runs_b if rc != 0]
        self.assertEqual(bad, [], f"비밀 폴더를 심은 뒤 거부한 생성기: {bad}")

    def test_심어도_지적이_같다(self):
        more = self.f_b - self.f_a
        self.assertEqual(more, Counter(), f"비밀 폴더를 심은 뒤 늘어난 지적: {dict(more)}")

    def test_심어도_생성물이_같다(self):
        diff = sorted(k for k in self.files_a.keys() | self.files_b.keys()
                      if self.files_a.get(k) != self.files_b.get(k))
        self.assertEqual(diff, [], f"비밀 폴더를 심은 뒤 바뀐 공개 파일: {diff}")

    def test_비밀_글이_공개_파일로_새지_않는다(self):
        leaked = sorted(k for k, v in self.files_b.items() if SENTINEL.encode("utf-8") in v)
        self.assertEqual(leaked, [], f"비밀 글이 실린 공개 파일: {leaked}")

    def test_비밀_참조의_글자를_맞추지_않는다(self):
        """DD-TT-13 — `--sync-refs` 가 표시 글자를 비밀 절 제목으로 바꾸지 않는다."""
        self.assertIn(REF_LINE, (self.b / README_REL).read_bytes().decode("utf-8"))

    # ── 걸음 4 — 대상이 없으면 침묵 · 닻이 없으면 운다 ─────────────────
    def test_대상이_없으면_알리지_않는다(self):
        more = self.f_a - self.f_a0
        self.assertEqual(more, Counter(), f"대상 없는 비밀 참조가 낳은 지적: {dict(more)}")

    def test_대상에_닻이_없으면_D15(self):
        root = Path(self._td) / "no_anchor"
        shutil.copytree(self.b, root)
        p = root / "documents/secret/level_2/Reference/limits.md"
        p.write_bytes(p.read_bytes().replace(f" [한도]<!--t{ANCHOR}-->".encode("utf-8"), b""))
        self.assertIn(("D15", README_REL), findings(root))

    def test_정책_문서는_공개_문서로_잰다(self):
        """정책 문서 종류 `secret_policy` 를 규격이 안다 — 모르는 종류(F4)로 울지 않는다."""
        self.assertNotIn(("F4", POLICY_REL), self.f_a0)

    # ── 걸음 5 — 정책 검사 ───────────────────────────────────────────────
    def test_커밋_안_함과_내보냄을_함께_가지면_D57(self):
        root = Path(self._td) / "d57"
        shutil.copytree(self.a0, root)
        write(root, POLICY_REL, POLICY.replace("| 커밋 안 함 | 안 냄 |", "| 커밋 안 함 | 내보냄 |"))
        self.assertIn(("D57", POLICY_REL), findings(root))
        self.assertNotIn("D57", {code for code, _ in self.f_a0})

    def test_git_밖이면_D58_D59_를_건너뛰고_밝힌다(self):
        got, out = run_check(self.b)
        self.assertFalse({"D58", "D59"} & {f.code for f in got})
        self.assertIn("D58", out)

    @unittest.skipUnless(shutil.which("git"), "git 이 없다")
    def test_무시_규칙이_있고_추적하지_않으면_조용하다(self):
        root = self._git_copy("git_ok", ignore=True)
        codes = {f.code for f in run_check(root)[0]}
        self.assertFalse({"D58", "D59"} & codes)

    @unittest.skipUnless(shutil.which("git"), "git 이 없다")
    def test_커밋_안_함_등급_파일을_추적하면_D58(self):
        root = self._git_copy("git_tracked", ignore=True)
        git(root, "add", "-f", LEVEL1_REL)
        got = run_check(root)[0]
        self.assertIn(("D58", LEVEL1_REL), {(f.code, f.path) for f in got})
        self.assertTrue(C.is_error_code("D58"))

    @unittest.skipUnless(shutil.which("git"), "git 이 없다")
    def test_무시_규칙_밖이면_D59(self):
        root = self._git_copy("git_unignored", ignore=False)
        got = run_check(root)[0]
        self.assertIn(("D59", "documents/secret/level_1"), {(f.code, f.path) for f in got})
        self.assertFalse(C.is_error_code("D59"))

    def _git_copy(self, name: str, ignore: bool) -> Path:
        root = Path(self._td) / name
        shutil.copytree(self.b, root)
        write(root, ".gitignore", "documents/secret/level_1/\n" if ignore else "")
        git(root, "init", "-q")
        git(root, "add", "-A")
        return root


if __name__ == "__main__":
    unittest.main()
