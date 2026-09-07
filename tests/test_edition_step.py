"""이행 진행 관리자 — 「모름」 · 트리 청결 · 하나만 · 열쇠 보존 (DD-DS-18 · DD-DS-21)."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import edition_step as E  # noqa: E402
import gen_migration_table as M  # noqa: E402


def _target(cfg: dict | None, git: bool = True) -> Path:
    d = Path(tempfile.mkdtemp())
    if cfg is not None:
        (d / E.CONFIG_NAME).write_bytes(
            (json.dumps(cfg, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
    if git:
        subprocess.run(["git", "init", "-q"], cwd=str(d), check=True)
        subprocess.run(["git", "add", "-A"], cwd=str(d), check=True)
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t",
                        "commit", "-qm", "init", "--allow-empty"], cwd=str(d), check=True)
    return d


class EditionStep(unittest.TestCase):

    def test_missing_version_is_unknown_not_latest(self):
        """🔴 없는 것을 «최신» 으로 접으면 밀린 저장소가 영영 안 드러난다."""
        r = _target({"bold_per10": 7})
        self.assertEqual(E.stored(r), "")
        self.assertEqual(E.remaining(r), [])      # 구간을 뽑을 수 «없다»
        self.assertEqual(E.show(r), 1)            # 정상 종료가 아니다

    def test_dirty_tree_blocks_next(self):
        r = _target({E.EDITION_KEY: "v8.1"})
        (r / "junk.txt").write_text("x", encoding="utf-8")
        self.assertTrue(E.dirty(r))
        self.assertEqual(E.nxt(r), 1)

    def test_clean_tree_allows_next(self):
        r = _target({E.EDITION_KEY: "v8.1"})
        self.assertEqual(E.dirty(r), [])
        self.assertEqual(E.nxt(r), 0)

    def test_non_git_is_not_treated_as_clean(self):
        """«모른다» 와 «깨끗하다» 를 가른다 — 섞으면 조용히 통과한다."""
        r = _target({E.EDITION_KEY: "v8.1"}, git=False)
        self.assertIsNone(E.dirty(r))

    def test_done_keeps_other_keys(self):
        """🔴 이 파일은 사람이 쓰는 자리다 — 다른 열쇠를 잃으면 안 된다."""
        r = _target({"bold_per10": 7, "src_dirs": ["app"], E.EDITION_KEY: "v8.1"})
        latest = M.fmt(M.versions(E.spec_root())[-1])
        E.record(r, latest)
        got = json.loads((r / E.CONFIG_NAME).read_text(encoding="utf-8"))
        self.assertEqual(got["bold_per10"], 7)
        self.assertEqual(got["src_dirs"], ["app"])
        self.assertEqual(got[E.EDITION_KEY], latest)

    def test_done_creates_the_file_when_absent(self):
        r = _target(None)
        E.record(r, "v8.1")
        self.assertEqual(E.stored(r), "v8.1")

    def test_done_writes_lf(self):
        """write_text 는 Windows 에서 CRLF 가 된다 — 검사 E5 가 오류로 쏟는다."""
        r = _target({E.EDITION_KEY: "v8.1"})
        E.record(r, "v8.2")
        self.assertNotIn(b"\r", (r / E.CONFIG_NAME).read_bytes())

    def test_done_rejects_an_unknown_version(self):
        r = _target({E.EDITION_KEY: "v8.1"})
        self.assertEqual(E.done(r, "v99.99"), 2)
        self.assertEqual(E.stored(r), "v8.1")     # 안 바꾼다

    def test_remaining_is_empty_when_latest(self):
        latest = M.fmt(M.versions(E.spec_root())[-1])
        r = _target({E.EDITION_KEY: latest})
        self.assertEqual(E.remaining(r), [])

    def test_next_yields_exactly_one(self):
        """🔴 여럿을 내면 몰아 밟게 되어 「한 판이 한 커밋」이 깨진다."""
        vs = [M.fmt(v) for v in M.versions(E.spec_root())]
        r = _target({E.EDITION_KEY: vs[-4]})
        rest = E.remaining(r)
        self.assertGreater(len(rest), 1)          # 남은 것은 여럿인데
        self.assertEqual(rest[0], vs[-3])         # 다음 «하나» 는 바로 그 뒤다

    def test_spec_root_is_the_tool_own_repo(self):
        """규격 저장소를 «찾지» 않는다 — 설정 자리를 두지 않는 근거(SR-84)."""
        self.assertTrue((E.spec_root() / "scripts" / "edition_step.py").is_file())
        self.assertTrue((E.spec_root() / M.TABLE_REL).is_file())

    def test_procedure_comes_from_the_table(self):
        latest = M.fmt(M.versions(E.spec_root())[-1])
        self.assertTrue(E.procedure(latest))      # 이행표의 그 칸이 채워져 있다


if __name__ == "__main__":
    unittest.main()
