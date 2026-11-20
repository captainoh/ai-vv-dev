# -*- coding: utf-8 -*-
"""저장소 «밖» 참조를 2층으로 푸는가 (체계 §5.3.1 · 요구 SR-84~SR-86 · DD-TT-09).

1층은 «규격 저장소» 다 — 도구가 그 안에 살아 «없을 수 없다». 그래서 설정이 없다.
2층은 «캐시» 다 — 작업공간 구성이 자리마다 달라 있을 수도 없을 수도 있다.

🔴 담을지는 «항목» 으로 가른다 — 사전이 «어디서 왔나» 를 묻지 않는다.
   파일로 가르려던 두 안이 먼저 무너졌다(ADR-DS-0026 §4) —
   git 최상위 비교는 «같은 저장소 안» 의 것을 못 가르고,
   `documents` 경계는 오탐 1,901건이었다.

🔴 «대조군» 을 함께 둔다 — 내 루트 «안» 을 가리키는 항목은 담기면 안 된다.
   담으면 캐시가 자기 루트를 다시 말해 안/밖이 구별되지 않는다.

🔴 `TestCase` 로 쓴다 — 맨 함수는 `unittest discover` 가 수집하지 않는다.
"""
from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import message_assert as MA  # noqa: E402

REPO = Path(__file__).resolve().parent.parent
GEN = REPO / "scripts" / "gen_tags.py"
CHK = REPO / "scripts" / "check_docs.py"

DICT_HEAD = """---
type: tag_index
updated: 2026-09-04
status: reviewed
---

# Tag — 절 이름 사전

| 항목 | 내용 |
|------|------|
| **진입점** | [문서 지도](README.md) |
| **성격** | **생성물** |

| 별명 | 번호 | 문서명 | auto | 파일 | 절 | 참조 |
|---|---|---|---|---|---|--:|
"""


def _run(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, *args], capture_output=True,
                          text=True, encoding="utf-8", errors="replace")


def _project(ws: Path, name: str, rows: list[tuple[str, str, str]]) -> Path:
    """작업공간에 project 하나를 세운다. rows 는 (별명, 번호, 파일 경로)."""
    root = ws / name
    (root / "documents").mkdir(parents=True, exist_ok=True)
    body = "".join(f"| {a} | `{n}` |  |  | [{Path(f).name}]({f}) | 어떤 절 | 0 |\n"
                   for a, n, f in rows)
    (root / "documents" / "Tag.md").write_bytes((DICT_HEAD + body).encode("utf-8"))
    for _, _, f in rows:
        t = root / "documents" / f
        t.parent.mkdir(parents=True, exist_ok=True)
        if not t.exists():
            t.write_bytes(b"---\ntype: reference\n---\n\n# x\n")
    return root


class ExternalCache(unittest.TestCase):

    def test_밖을_가리키는_항목만_담긴다(self):
        """대조군 포함 — 내 루트 «안» 항목은 담기면 안 된다."""
        with tempfile.TemporaryDirectory() as d:
            ws = Path(d)
            mine = _project(ws, "mine", [("내것", "111111111111", "a.md")])
            _project(ws, "other", [("남의것", "222222222222", "b.md")])
            r = _run(str(GEN), "--root", str(mine), "--external")
            self.assertEqual(r.returncode, 0, r.stderr)
            cache = (mine / "documents" / "Tag_external.md").read_text(encoding="utf-8")
            self.assertIn("222222222222", cache)          # 밖 — 담긴다
            self.assertNotIn("111111111111", cache)       # 🔴 안 — 담기면 안 된다
            self.assertIn("other", cache)                 # 출처를 적는다

    def test_번호에_접두를_붙이지_않는다(self):
        """붙이면 「접두 t + 번호 → 원문 한 곳」 검색이 두 곳을 준다."""
        with tempfile.TemporaryDirectory() as d:
            ws = Path(d)
            mine = _project(ws, "mine", [])
            _project(ws, "other", [("남의것", "333333333333", "b.md")])
            _run(str(GEN), "--root", str(mine), "--external")
            cache = (mine / "documents" / "Tag_external.md").read_text(encoding="utf-8")
            self.assertIn("`333333333333`", cache)
            self.assertNotIn("t333333333333", cache)
            self.assertNotIn("r333333333333", cache)

    def test_통째_재생성이라_못_푼_항목이_안_남는다(self):
        """거울이다 — 이웃이 사라지면 그 행도 사라진다."""
        with tempfile.TemporaryDirectory() as d:
            ws = Path(d)
            mine = _project(ws, "mine", [])
            other = _project(ws, "other", [("남의것", "444444444444", "b.md")])
            _run(str(GEN), "--root", str(mine), "--external")
            self.assertIn("444444444444",
                          (mine / "documents" / "Tag_external.md").read_text(encoding="utf-8"))
            (other / "documents" / "Tag.md").unlink()
            _run(str(GEN), "--root", str(mine), "--external")
            self.assertNotIn("444444444444",
                             (mine / "documents" / "Tag_external.md").read_text(encoding="utf-8"))

    def test_캐시는_사전으로_잡히지_않는다(self):
        """`find_dicts` 는 `Tag.md` 하나만 찾는다 — 캐시를 사전으로 오인하면 순환한다."""
        sys.path.insert(0, str(REPO / "scripts"))
        import gen_tags                                   # noqa: E402
        with tempfile.TemporaryDirectory() as d:
            ws = Path(d)
            mine = _project(ws, "mine", [])
            _project(ws, "other", [("남의것", "555555555555", "b.md")])
            _run(str(GEN), "--root", str(mine), "--external")
            names = {p.name for p in gen_tags.find_dicts(mine / "documents")}
            self.assertIn("Tag.md", names)
            self.assertNotIn("Tag_external.md", names)

    def test_resolve_는_넷의_차례로_푼다(self):
        """1층(규격) · 2층(캐시) · 미해소. 🔴 아무것도 고치지 않는다."""
        with tempfile.TemporaryDirectory() as d:
            ws = Path(d)
            mine = _project(ws, "mine", [])
            _project(ws, "other", [("남의것", "666666666666", "b.md")])
            _run(str(GEN), "--root", str(mine), "--external")
            hit = _run(str(GEN), "--root", str(mine), "--resolve", "r666666666666")
            self.assertEqual(hit.returncode, 0, hit.stderr)
            self.assertIn("캐시", hit.stdout)
            self.assertIn("other", hit.stdout)
            miss = _run(str(GEN), "--root", str(mine), "--resolve", "r999999999999")
            self.assertEqual(miss.returncode, 1)
            self.assertIn(MA.rendered("gen_tags.unresolved", num="999999999999"), miss.stdout)

    def test_품은_저장소의_사전도_모은다(self):
        """module 만 루트로 돌리면 부모(품은 저장소)의 번호도 캐시에 든다 (2026-10-31 · gen_tags Phase 54).

        🔴 종전에는 «부모 아래 폴더마다» 만 훑어 품은 저장소 자신의 사전이 빠졌다 —
           triangle_game 의 `backend` 루트에서 `검사 D37` 66.
        """
        with tempfile.TemporaryDirectory() as d:
            ws = Path(d)
            top = _project(ws, "top", [("상위것", "777777777771", "a.md")])
            mod = _project(top, "backend", [("모듈것", "777777777772", "b.md")])
            _project(top, "hosting", [("형제것", "777777777773", "c.md")])
            r = _run(str(GEN), "--root", str(mod), "--external")
            self.assertEqual(r.returncode, 0, r.stderr)
            cache = (mod / "documents" / "Tag_external.md").read_text(encoding="utf-8")
            self.assertIn("777777777771", cache)          # 품은 저장소 — 담긴다
            self.assertIn("777777777773", cache)          # 형제 module — 종전대로 담긴다
            self.assertNotIn("777777777772", cache)       # 🔴 내 루트 안 — 담기면 안 된다
            row = next(l for l in cache.splitlines() if "777777777771" in l)
            self.assertIn("| top |", row)                 # 출처는 품은 저장소의 이름이다
            self.assertIn("documents/a.md", row)          # 파일은 그 저장소 기준이다

    def test_단독_저장소는_부모를_훑지_않는다(self):
        """대조군 — 부모가 문서 루트가 아니면(작업공간) 종전과 같다."""
        sys.path.insert(0, str(REPO / "scripts"))
        import gen_tags                                   # noqa: E402
        with tempfile.TemporaryDirectory() as d:
            ws = Path(d)
            mine = _project(ws, "mine", [])
            other = _project(ws, "other", [("남의것", "888888888881", "b.md")])
            found = gen_tags.workspace_dicts(mine)
            self.assertEqual(sorted(p.parent.parent.name for p in found), ["mine", "other"])
            self.assertTrue(all(p.is_relative_to(ws.resolve()) for p in found))
            self.assertIn(other.resolve() / "documents" / "Tag.md", found)

    def test_규격_사전은_설정_없이_풀린다(self):
        """1층 — 도구 자기 자리에서 얻는다([SR-84]). 설정 파일을 안 쓴다."""
        sys.path.insert(0, str(REPO / "scripts"))
        import gen_tags                                   # noqa: E402
        self.assertTrue(gen_tags.spec_dict().is_file(), gen_tags.spec_dict())
        with tempfile.TemporaryDirectory() as d:
            mine = _project(Path(d), "mine", [])
            where, v = gen_tags.resolve_one(mine, "813540782699", [])
            self.assertEqual(where, "규격 저장소")
            self.assertTrue(v["alias"])


class CacheStaysOutOfGit(unittest.TestCase):
    """🔴 캐시는 «미추적» 이다 (SDD_tag_tool §11.7 · Q-302 · v8.251).

    커밋되면 «캐시가 없는 자리» 가 사라져 루트가 혼자 서는지 잴 수 없다.
    실측(2026-10-11): 규격 저장소만 무시하고 따르는 저장소 여섯은 무시하지 않았다 — 심기 단계에 그 줄이 없었다.
    만드는 그 자리에서 알린다 · 막지는 않는다.
    """

    def _git(self, root: Path) -> None:
        subprocess.run(["git", "init", "-q", str(root)], capture_output=True)

    def test_git_에_잡히면_알린다(self):
        with tempfile.TemporaryDirectory() as d:
            mine = _project(Path(d), "mine", [])
            self._git(mine)
            r = _run(str(GEN), "--root", str(mine), "--external")
            self.assertEqual(r.returncode, 0, r.stderr)          # 막지 않는다
            self.assertIn(MA.rendered("gen_tags.external_tracked"), r.stdout + r.stderr)

    def test_gitignore_에_있으면_조용하다(self):
        with tempfile.TemporaryDirectory() as d:
            mine = _project(Path(d), "mine", [])
            self._git(mine)
            (mine / ".gitignore").write_text("Tag_external.md\n", encoding="utf-8")
            r = _run(str(GEN), "--root", str(mine), "--external")
            self.assertNotIn(MA.rendered("gen_tags.external_tracked"), r.stdout + r.stderr)

    def test_git_밖이면_판정하지_않는다(self):
        with tempfile.TemporaryDirectory() as d:
            mine = _project(Path(d), "mine", [])
            r = _run(str(GEN), "--root", str(mine), "--external")
            self.assertNotIn(MA.rendered("gen_tags.external_tracked"), r.stdout + r.stderr)


class CacheIsNotADocument(unittest.TestCase):
    """🔴 캐시는 «문서가 아니다» — 닻을 심지도 거두지도 않는다 (SDD_tag_tool §11.7 · 2026-10-27).

    git 밖이라 새 clone 에는 없다. 그 파일 닻을 사전에 올리면 사전이 clone 마다 갈려
    새 clone 의 `check_all` 이 «사전이 실물과 어긋난다» 와 깨진 링크로 울었다(public_release 재현).
    """

    CACHE = "---\ntype: tag_external\nupdated: 2026-10-27\nstatus: reviewed\n{tag}---\n\n# Tag — 밖 이름 캐시\n"

    def test_캐시의_닻은_사전에_오르지_않는다(self):
        with tempfile.TemporaryDirectory() as d:
            mine = _project(Path(d), "mine", [])
            (mine / "documents" / "Tag_external.md").write_bytes(
                self.CACHE.format(tag="tag: t368336892012\n").encode("utf-8"))
            r = _run(str(GEN), "--root", str(mine))
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            index = (mine / "documents" / "Tag.md").read_text(encoding="utf-8")
            self.assertNotIn("368336892012", index)

    def test_심기가_캐시를_건너뛴다(self):
        with tempfile.TemporaryDirectory() as d:
            mine = _project(Path(d), "mine", [])
            cache = mine / "documents" / "Tag_external.md"
            cache.write_bytes(self.CACHE.format(tag="").encode("utf-8"))
            plain = mine / "documents" / "a.md"
            plain.write_bytes(b"---\ntype: reference\nupdated: 2026-10-27\nstatus: draft\n---\n\n# a\n")
            r = _run(str(GEN), "--root", str(mine), "--plant-anchors")
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertNotIn("tag:", cache.read_text(encoding="utf-8"))
            self.assertIn("tag: t", plain.read_text(encoding="utf-8"))      # 대조군 — 보통 문서는 심긴다


if __name__ == "__main__":
    unittest.main()
