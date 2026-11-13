# -*- coding: utf-8 -*-
"""hook `H2` 의 마감 환기 — 판을 올릴지 «판정했나» (SR-110 · SDD §3.7.1).

🔴 침묵 쪽이 더 중요하다. 마감은 드물지만, 한 번이라도 헛되이 뜨면
   그 다음부터 «닫을 때마다 뜨는 소음» 으로 기억된다(체계 §5.6.3).

🔴 판정을 여기서 «다시 하지 않는다» — 침묵 조건 둘(이행표를 고쳤나 ·
   안 올린다고 적었나)은 계약 엔진이 갖는다. 두 벌이 되면 갈라진다.
"""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
sys.path.insert(0, str(HERE.parent / "hooks"))

import doc_check_notice as D

REPO = HERE.parent
LOCAL_CONTRACT = REPO / "documents" / "change_contract.yaml"
HAVE_GIT = shutil.which("git") is not None

SPEC = "# 조각\n\n본문 한 줄.\n"
MIG = "| 판 | 무엇 |\n|---|---|\n| v1 | 처음 |\n"


def _git(root: Path, *args: str) -> None:
    subprocess.run(["git", *args], cwd=root, check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


class _Repo:
    """미니 git 저장소 — 고유 계약을 실물에서 복사해 온다."""

    def __enter__(self) -> "_Repo":
        self._td = tempfile.TemporaryDirectory()
        self.root = Path(self._td.name)
        _git(self.root, "init", "-q")
        _git(self.root, "config", "user.email", "t@example.com")
        _git(self.root, "config", "user.name", "t")
        self.write("documents/change_contract.yaml",
                   LOCAL_CONTRACT.read_text(encoding="utf-8"))
        return self

    def __exit__(self, *exc) -> None:
        self._td.cleanup()

    def write(self, rel: str, text: str) -> Path:
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
        return p

    def commit(self) -> None:
        _git(self.root, "add", "-A")
        _git(self.root, "commit", "-qm", "c")

    def say(self) -> list[str]:
        return D.edition_notice(self.root)


@unittest.skipUnless(HAVE_GIT, "git 이 없다 — 이 시험은 바뀐 파일을 git 으로 얻는다")
class EditionNotice(unittest.TestCase):

    def test_규격을_고치고_판정이_없으면_말한다(self):
        with _Repo() as r:
            r.write("documents/documentation_system/migration_table.md", MIG)
            r.commit()
            r.write("documents/documentation_system/050_format.md", SPEC)
            out = r.say()
            self.assertTrue(out)
            self.assertIn("판올림", out[0])
            self.assertIn("spec-changed-edition-judgment", out[0])

    def test_이행표를_함께_고치면_침묵한다(self):
        with _Repo() as r:
            r.write("documents/documentation_system/migration_table.md", MIG)
            r.commit()
            r.write("documents/documentation_system/050_format.md", SPEC)
            r.write("documents/documentation_system/migration_table.md", MIG + "| v2 | 다음 |\n")
            self.assertEqual(r.say(), [])

    def test_안_올린다고_적으면_침묵한다(self):
        with _Repo() as r:
            r.write("documents/documentation_system/migration_table.md", MIG)
            r.write("documents/Works/x/work_task.md", "# 진척\n")
            r.commit()
            r.write("documents/documentation_system/050_format.md", SPEC)
            r.write("documents/Works/x/work_task.md",
                    "# 진척\n판을 올리지 않는다 — 표기 정리다.\n")
            self.assertEqual(r.say(), [])

    def test_아무것도_안_고치면_침묵한다(self):
        with _Repo() as r:
            r.write("documents/documentation_system/migration_table.md", MIG)
            r.commit()
            r.write("documents/Works/x/work_task.md", "# 진척\n- [x] 끝\n")
            self.assertEqual(r.say(), [])

    def test_코드만_고쳐도_말한다(self):
        with _Repo() as r:
            r.write("scripts/gen_x.py", "X = 1\n")
            r.commit()
            r.write("scripts/gen_x.py", "X = 2\n")
            out = r.say()
            self.assertTrue(out)
            self.assertIn("code-changed-edition", out[0])

    def test_출력이_짧다(self):
        """🔴 exit 2 의 짝은 stderr 라 «전부» 모델 맥락으로 간다.

        계약 출력 전문은 규칙 하나에 29줄이다(2026-09-10 실측).
        """
        with _Repo() as r:
            r.write("documents/documentation_system/migration_table.md", MIG)
            r.commit()
            r.write("documents/documentation_system/050_format.md", SPEC)
            r.write("scripts/gen_x.py", "X = 1\n")
            out = r.say()
            self.assertLessEqual(len(out), 6)
            self.assertTrue(all(len(x) < 200 for x in out))

    def test_계약이_없으면_조용히_물러난다(self):
        """🔴 감시 장치가 작업을 막으면 안 된다 — 판정할 수 없으면 관여하지 않는다."""
        with _Repo() as r:
            (r.root / "documents" / "change_contract.yaml").unlink()
            r.write("README.md", "# x")          # 커밋할 것이 하나는 있어야 한다
            r.commit()
            r.write("documents/documentation_system/050_format.md", SPEC)
            self.assertEqual(r.say(), [])

    def test_절차를_가진_skill_을_이름으로_부른다(self):
        """🔴 절 번호만 주면 «떠오를 수가» 없다 (SDD §5.3 · SR-36).

        H3 의 실측이 그 근거다 — 알림 90회 발화에 `doc-trace` 호출 1회였고,
        이름을 넣은 뒤에야 불렸다. 이 시험은 그 이름이 «사라지지 않게» 고정한다.
        """
        with _Repo() as r:
            r.write("documents/documentation_system/migration_table.md", MIG)
            r.commit()
            r.write("documents/documentation_system/050_format.md", SPEC)
            out = r.say()
            self.assertTrue(any(D.EDITION_SKILL in x for x in out),
                            f"환기가 skill 을 지목하지 않는다: {out}")

    def test_판정_결과를_말하지_않는다(self):
        """🔴 SR-28 — 기계는 뜻을 못 읽는다. 주는 것은 «절차» 이지 «어느 판정» 이 아니다."""
        with _Repo() as r:
            r.write("documents/documentation_system/migration_table.md", MIG)
            r.commit()
            r.write("documents/documentation_system/050_format.md", SPEC)
            blob = "".join(r.say())
            for banned in ("올려야 한다", "올리는 것이 맞", "올릴 필요가 없"):
                self.assertNotIn(banned, blob)


if __name__ == "__main__":
    unittest.main()
