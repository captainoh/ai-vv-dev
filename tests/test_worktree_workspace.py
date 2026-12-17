# -*- coding: utf-8 -*-
"""떼어 낸 작업 폴더의 «작업공간» — 원래 작업 폴더의 부모다 (`Q-373`).

설계: [SDD_tag_tool §11.13]<!--r311048614776--> · `검사 D6` 의 밖 이름([상태검사집합]<!--r132571989905-->).
짝으로 둔다 — 딸린 worktree 는 원래 폴더의 부모를 보고, 딸리지 않은 저장소는 종전 그대로다.
"""
from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402
import gen_tags as G  # noqa: E402

GIT = ["git", "-c", "user.name=t", "-c", "user.email=t@t"]


def _repo(p: Path) -> Path:
    (p / "documents").mkdir(parents=True)
    (p / "documents" / "Tag.md").write_bytes(b"# Tag\n")
    subprocess.run(["git", "init", "-q"], cwd=str(p), check=True)
    subprocess.run(["git", "add", "-A"], cwd=str(p), check=True)
    subprocess.run([*GIT, "commit", "-qm", "x"], cwd=str(p), check=True)
    return p


class TestWorktreeWorkspace(unittest.TestCase):
    def setUp(self):
        self._td = tempfile.TemporaryDirectory()
        base = Path(self._td.name).resolve()
        self.ws = base / "ws"
        self.main = _repo(self.ws / "spec")
        _repo(self.ws / "follower")
        self.wt = base / "outside" / "spec-wt"
        self.wt.parent.mkdir()
        subprocess.run(["git", "-C", str(self.main), "worktree", "add", "-q", "-b", "w",
                        str(self.wt), "HEAD"], check=True)
        C._worktree_layout.cache_clear()

    def tearDown(self):
        subprocess.run(["git", "-C", str(self.main), "worktree", "remove", "--force", str(self.wt)])
        C._worktree_layout.cache_clear()
        self._td.cleanup()

    def test_linked_worktree_sees_the_original_workspace(self):
        self.assertEqual(C.workspace_of(self.wt), self.ws)

    def test_siblings_exclude_the_same_repo(self):
        """원래 폴더(`spec`)는 형제가 아니다 — 같은 사전이 한 벌 더 잡힌다."""
        self.assertEqual(C._sibling_repo_names(self.wt), {"follower"})

    def test_dictionaries_exclude_the_same_repo(self):
        got = {p.parts[-3] for p in G.workspace_dicts(self.wt)}
        self.assertEqual(got, {"follower"})

    def test_own_names_include_the_original_folder(self):
        """`D6` 의 자기 이름 — 떼어 낸 폴더에서 원래 폴더 이름도 자기 이름이다(Q-373 · [상태검사집합]<!--r132571989905-->)."""
        self.assertEqual(C._own_repo_names(self.wt), {"spec-wt", "spec"})
        self.assertEqual(C._own_repo_names(self.main), {"spec", "spec-wt"})

    def test_original_folder_is_unchanged(self):
        """대조군 — 딸리지 않은 저장소의 답은 종전 그대로다."""
        self.assertEqual(C.workspace_of(self.main), self.ws)
        self.assertEqual(C._sibling_repo_names(self.main), {"follower"})

    def test_without_git_falls_back_to_parent(self):
        plain = Path(self._td.name).resolve() / "plain" / "repo"
        (plain / "documents").mkdir(parents=True)
        self.assertEqual(C.workspace_of(plain), plain.parent)


def _module(top: Path, name: str) -> Path:
    """흡수한 module — 맨 위 저장소 안의 하위 폴더가 제 `documents/` 를 갖는다."""
    m = top / name
    (m / "documents").mkdir(parents=True)
    (m / "documents" / "Tag.md").write_bytes(b"# Tag\n")
    return m


class TestModuleRootKeepsTheTop(unittest.TestCase):
    """흡수한 module 만 루트로 돌려도 맨 위 · 형제 module 의 사전을 잃지 않는다 (`Q-623`).

    설계: [SDD_tag_tool §11.13]<!--r311048614776--> — 조상인 같은 저장소 worktree 는 빼지 않는다 ·
    딸린 worktree 규칙은 그 «맨 위» 에만 · 같은 저장소 집합은 바꾸지 않는다.
    """

    def setUp(self):
        self._td = tempfile.TemporaryDirectory()
        base = Path(self._td.name).resolve()
        self.ws = base / "ws"
        top = self.ws / "prod"
        (top / "documents").mkdir(parents=True)
        (top / "documents" / "Tag.md").write_bytes(b"# Tag\n")
        _module(top, "backend")
        _module(top, "hosting")
        subprocess.run(["git", "init", "-q"], cwd=str(top), check=True)
        subprocess.run(["git", "add", "-A"], cwd=str(top), check=True)
        subprocess.run([*GIT, "commit", "-qm", "x"], cwd=str(top), check=True)
        self.top = top
        _repo(self.ws / "follower")
        self.wt = base / "outside" / "prod-wt"
        self.wt2 = base / "outside" / "prod-wt2"
        self.wt.parent.mkdir()
        for i, w in enumerate((self.wt, self.wt2)):
            subprocess.run(["git", "-C", str(top), "worktree", "add", "-q", "-b", f"w{i}",
                            str(w), "HEAD"], check=True)
        C._worktree_layout.cache_clear()

    def tearDown(self):
        for w in (self.wt, self.wt2):
            subprocess.run(["git", "-C", str(self.top), "worktree", "remove", "--force", str(w)])
        C._worktree_layout.cache_clear()
        self._td.cleanup()

    @staticmethod
    def _dicts(root: Path) -> set[Path]:
        return {p.resolve() for p in G.workspace_dicts(root)}

    @staticmethod
    def _three(top: Path) -> set[Path]:
        return {(top / s / "Tag.md").resolve()
                for s in ("documents", "backend/documents", "hosting/documents")}

    def test_i_module_in_worktree_sees_the_worktree_top(self):
        """(i) 떼어 낸 worktree 안 module 루트의 작업공간은 그 worktree 의 맨 위다 — 원래 폴더의 부모가 아니다."""
        self.assertEqual(C.workspace_of(self.wt / "backend"), self.wt)
        self.assertEqual(C.workspace_of(self.wt), self.ws)        # 맨 위는 종전 그대로

    def test_ii_module_in_worktree_keeps_top_and_sibling_dicts(self):
        """(ii) 그 module 루트의 사전 — 맨 위 · 형제 module 을 담고 원래 폴더 · 다른 worktree 는 뺀다."""
        got = self._dicts(self.wt / "backend")
        self.assertEqual(got, self._three(self.wt))
        for other in (self.top, self.wt2):
            self.assertFalse(any(other in p.parents for p in got), other)

    def test_iii_module_in_original_folder_keeps_the_ancestor(self):
        """(iii) 원래 폴더 안 module 루트 — 맨 위(조상) 사전이 남는다 · 떼어 낸 폴더의 사본은 없다."""
        got = self._dicts(self.top / "backend")
        self.assertEqual(got, self._three(self.top))

    def test_iv_module_same_repo_set_is_unchanged(self):
        """(iv) module 루트의 같은 저장소 집합은 바꾸지 않는다 — `D6` 자기 이름이 품은 저장소를 잃지 않는다."""
        for root in (self.top / "backend", self.wt / "backend"):
            self.assertEqual(set(C.same_repo_trees(root)),
                             {root.resolve(), self.top, self.wt, self.wt2}, root)
            self.assertIn("prod", C._own_repo_names(root))


class TestWorktreeInsideTheRepo(unittest.TestCase):
    """저장소 «안» 에 떼어 낸 worktree — 원래 저장소는 조상이어도 «다른 작업 트리» 다 (`Q-623` 수정 · 2026-12-17).

    설계: [SDD_tag_tool §11.13]<!--r311048614776--> — «나» 는 내 worktree 의 맨 위와 그 안쪽뿐이다.
    조상이라고 다 남기면 원래 저장소의 사본 사전이 되살아나 번호가 겹친다.
    """

    def setUp(self):
        self._td = tempfile.TemporaryDirectory()
        base = Path(self._td.name).resolve()
        self.ws = base / "ws"
        self.main = _repo(self.ws / "spec")
        _repo(self.ws / "follower")
        self.wt = self.main / ".claude" / "worktrees" / "x"
        subprocess.run(["git", "-C", str(self.main), "worktree", "add", "-q", "-b", "w",
                        str(self.wt), "HEAD"], check=True)
        C._worktree_layout.cache_clear()

    def tearDown(self):
        subprocess.run(["git", "-C", str(self.main), "worktree", "remove", "--force", str(self.wt)])
        C._worktree_layout.cache_clear()
        self._td.cleanup()

    def test_original_repo_above_the_worktree_stays_another_tree(self):
        got = {p.resolve() for p in G.workspace_dicts(self.wt)}
        self.assertNotIn((self.main / "documents" / "Tag.md").resolve(), got)
        self.assertEqual({p.parts[-3] for p in got}, {"follower"})


class TestSurfaceRowNamesTheWorktree(unittest.TestCase):
    """표면 검토 기록이 떼어 낸 작업 폴더의 회차를 가른다 (Q-484 · [DD-RM-72] · 2026-11-19).

    🔴 `repo` 는 원래 작업 폴더 이름 그대로다 — 저장소별로 센다(`Q-408`). 폴더는 다른 키가 밝힌다.
    """

    REL = "documents/SyRS/000_SyRS_x.md"
    setUp = TestWorktreeWorkspace.setUp          # 같은 짝(원래 폴더 · 떼어 낸 폴더)을 쓴다 — 위 시험은 다시 돌지 않는다
    tearDown = TestWorktreeWorkspace.tearDown

    def _row(self, root: Path) -> dict:
        import io
        import json
        from contextlib import redirect_stdout
        import check_surface as S
        doc = root / self.REL
        doc.parent.mkdir(parents=True, exist_ok=True)
        doc.write_bytes("---\ntype: syrs\nentrypoint: file\nupdated: 2026-11-19\nstatus: reviewed\n---\n\n# x\n\n문장 (2026-11-19).\n".encode("utf-8"))
        log = Path(self._td.name) / "log.jsonl"
        with redirect_stdout(io.StringIO()):
            S.run_one(root, self.REL, None, 30, False, log=str(log))
        return json.loads(log.read_text(encoding="utf-8").splitlines()[-1])

    def test_worktree_row_names_the_folder(self):
        row = self._row(self.wt)
        self.assertEqual(row["repo"], "spec")
        self.assertEqual(row.get("worktree"), "spec-wt")

    def test_original_folder_row_has_no_key(self):
        """대조군 — 원래 작업 폴더에서 돈 회차에는 키가 없다."""
        row = self._row(self.main)
        self.assertEqual(row["repo"], "spec")
        self.assertNotIn("worktree", row)


class TestAnswerRowNamesTheWorktree(unittest.TestCase):
    """답변 기록(`hook H5`)도 저장소와 떼어 낸 작업 폴더를 밝힌다 (Q-494 · [DD-RM-72] · 2026-11-19).

    🔴 표면 검토 기록(`TestSurfaceRowNamesTheWorktree`)과 같은 꼴이다 — `repo` 는 원래 작업 폴더 이름,
       `worktree` 는 떼어 낸 폴더에서만.
    """

    setUp = TestWorktreeWorkspace.setUp
    tearDown = TestWorktreeWorkspace.tearDown

    def _row(self, root: Path) -> dict:
        import io
        import json
        from contextlib import redirect_stderr, redirect_stdout
        from unittest import mock
        import check_answer as A
        t = Path(self._td.name) / "t.jsonl"
        t.write_text("\n".join(json.dumps(e, ensure_ascii=False) for e in [
            {"type": "user", "message": {"content": "물음"}},
            {"type": "assistant", "message": {"content": [{"type": "text", "text": "답이다."}]}},
        ]) + "\n", encoding="utf-8")
        log = Path(self._td.name) / "answer.jsonl"
        argv = ["check_answer.py", "--transcript", str(t), "--root", str(root), "--log", str(log), "--quiet"]
        with mock.patch.object(sys, "argv", argv), redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            A.main()
        return json.loads(log.read_text(encoding="utf-8").splitlines()[-1])

    def test_worktree_row_names_the_folder(self):
        row = self._row(self.wt)
        self.assertEqual(row.get("repo"), "spec")
        self.assertEqual(row.get("worktree"), "spec-wt")

    def test_original_folder_row_has_no_key(self):
        """대조군 — 원래 작업 폴더에서 돈 회차에는 `worktree` 키가 없다."""
        row = self._row(self.main)
        self.assertEqual(row.get("repo"), "spec")
        self.assertNotIn("worktree", row)


if __name__ == "__main__":
    unittest.main()
