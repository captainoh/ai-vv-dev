# -*- coding: utf-8 -*-
"""hook `H1` — 규격 저장소 링크의 «네 상태» (`SDD` §15.2 · DD-RM-33 · 2026-09-08).

🔴 **끊긴 링크는 「없다」와 «같은 얼굴» 이다.** `exists()`·`is_dir()`·`is_symlink()`
   셋이 다 거짓이라, 가르지 않으면 `SR-97` 의 (1) 「이 저장소에 해당 없음 → 침묵」으로
   떨어진다. 실제로는 (3) 「어디에도 없다」다.

🔴 **junction 은 symlink 가 «아니다»** — `is_symlink()` 가 거짓이다.
   reparse 비트만 「링크였다」를 남긴다. 아래 시험이 그 사실을 박제한다.

🔴 **침묵이 발화만큼 중요하다** — 이 hook 의 근거가 *"판정하지 않아 오탐이 없다"* 이므로,
   링크를 안 쓰는 작업공간에서 한 번이라도 울면 그 근거가 사라진다.
"""

from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import helpers  # noqa: F401 — hooks/·scripts/ 를 sys.path 에 넣는다

import session_handoff_notice as H1


WINDOWS = sys.platform == "win32"


def make_junction(link: Path, target: Path) -> bool:
    """디렉터리 링크를 만든다. 못 만들면 거짓 — 그 시험은 건너뛴다."""
    if WINDOWS:
        # 🔴 `text=True` 를 쓰지 않는다 — `mklink` 가 장치 코드페이지로 찍어
        #    utf-8 로 읽으면 «읽기 스레드에서» 터진다(2026-09-08 실측).
        r = subprocess.run(["cmd", "/c", "mklink", "/J", str(link), str(target)],
                           capture_output=True)
        return r.returncode == 0
    try:
        os.symlink(target, link, target_is_directory=True)
        return True
    except OSError:
        return False


def remove_link(link: Path) -> None:
    """링크«만» 뗀다 — 원본은 그대로. Windows junction 은 `rmdir`, POSIX symlink 는 `unlink` 다.

    🔴 POSIX 에서 symlink 에 `rmdir` 를 쓰면 `NotADirectoryError` 다(2026-10-28 Mac 회차).
    """
    if WINDOWS:
        os.rmdir(link)
    else:
        os.unlink(link)


class TestLinkState(unittest.TestCase):
    """네 상태가 «서로 다른» 값을 내는가 (`SDD` §15.2.2)."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.ws = Path(self.tmp.name)
        (self.ws / "real_dir").mkdir()
        (self.ws / "_target").mkdir()
        if not make_junction(self.ws / "live_link", self.ws / "_target"):
            self.skipTest("이 장치에서 디렉터리 링크를 만들 수 없다")
        if not make_junction(self.ws / "dead_link", self.ws / "_gone_target"):
            # 대상이 없으면 mklink 가 만들지 못하는 장치가 있다 — 만들고 지운다
            (self.ws / "_gone_target").mkdir()
            self.assertTrue(make_junction(self.ws / "dead_link", self.ws / "_gone_target"))
        if (self.ws / "_gone_target").is_dir():
            (self.ws / "_gone_target").rmdir()

    def tearDown(self):
        for n in ("live_link", "dead_link"):
            p = self.ws / n
            try:                                   # 🔴 링크«만» 뗀다 — 원본을 지우면 안 된다
                remove_link(p)
            except OSError:
                pass
        self.tmp.cleanup()

    def test_the_four_states_are_distinct(self):
        self.assertEqual(H1.link_state(self.ws / "live_link"), "산 링크")
        self.assertEqual(H1.link_state(self.ws / "dead_link"), "끊긴 링크")
        self.assertEqual(H1.link_state(self.ws / "real_dir"), "실물")
        self.assertEqual(H1.link_state(self.ws / "nothing_here"), "없다")

    def test_a_dead_link_looks_like_nothing_to_the_usual_probes(self):
        """🔴 이 시험이 이 장치의 «존재 이유» 다 — 종전 방식으로는 못 가른다."""
        d = self.ws / "dead_link"
        self.assertFalse(d.exists())
        self.assertFalse(d.is_dir())
        if WINDOWS:
            self.assertFalse(d.is_symlink())       # junction 은 symlink 가 아니다
        else:
            self.assertTrue(d.is_symlink())        # POSIX 는 symlink 다 — 그래도 위 둘로는 못 가른다
        self.assertEqual(H1.link_state(d), "끊긴 링크")

    def test_dead_links_finds_only_the_dead_one(self):
        found = {p.name for p in H1.dead_links(self.ws)}
        self.assertEqual(found, {"dead_link"})

    def test_it_is_found_from_a_child_directory_too(self):
        """세션이 project 안에 있어도 «부모» 를 본다."""
        child = self.ws / "proj"
        child.mkdir()
        found = {p.name for p in H1.dead_links(child)}
        self.assertIn("dead_link", found)


class TestSilence(unittest.TestCase):
    """링크를 «안 쓰는» 작업공간에서 조용한가 — 오탐이 나면 이 장치는 죽는다."""

    def test_a_workspace_without_links_is_silent(self):
        with tempfile.TemporaryDirectory() as d:
            ws = Path(d)
            (ws / "proj_a").mkdir()
            (ws / "proj_b").mkdir()
            self.assertEqual(H1.dead_links(ws), [])

    def test_a_live_link_is_silent(self):
        with tempfile.TemporaryDirectory() as d:
            ws = Path(d)
            (ws / "target").mkdir()
            if not make_junction(ws / "link", ws / "target"):
                self.skipTest("이 장치에서 디렉터리 링크를 만들 수 없다")
            try:
                self.assertEqual(H1.dead_links(ws), [])
            finally:
                remove_link(ws / "link")


class TestIdentityIsOne(unittest.TestCase):
    """링크로 온 사전과 실물로 온 사전이 «한 벌» 로 잡히는가 (`SDD` §15.1 · DD-RM-32).

    🔴 **이 성질은 «설계» 가 아니라 «결과» 다** — `workspace_dicts()` 가
       `seen[p.resolve()]` 로 모으는 덕에 접힌다. `resolve()` 를 빼면 둘로 센다.
       고칠 코드가 없으므로 **이 시험이 그 성질을 붙든다.**
    """

    def test_a_dictionary_reached_through_a_link_is_not_counted_twice(self):
        import gen_tags

        with tempfile.TemporaryDirectory() as d:
            ws = Path(d)
            spec = ws / "spec_repo" / "documents"
            spec.mkdir(parents=True)
            (spec / "Tag.md").write_bytes(b"# Tag\n")
            if not make_junction(ws / "linked_spec", ws / "spec_repo"):
                self.skipTest("이 장치에서 디렉터리 링크를 만들 수 없다")
            try:
                proj = ws / "proj"
                (proj / "documents").mkdir(parents=True)
                found = gen_tags.workspace_dicts(proj)
                # 실물과 링크 두 길로 닿지만 «한 자리» 여야 한다
                self.assertEqual(len(found), 1, f"두 벌로 셌다: {found}")
                self.assertEqual(found[0], (spec / "Tag.md").resolve())
            finally:
                remove_link(ws / "linked_spec")


if __name__ == "__main__":
    unittest.main()
