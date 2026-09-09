# -*- coding: utf-8 -*-
"""밖 참조의 «별명» 을 기계가 갱신하는가 (체계 §4.3.1 · `Q-204` · `DD-TT-09`).

조회는 세 층을 다 보지만(`resolve_one`) **갱신은 «원본을 열어 볼 수 있는» 것만 쓴다**
(`ADR-DS-0027`) — 이 루트([SR-87]) · 형제 루트([SR-88]) · 규격 저장소([SR-89]).
**캐시는 사본뿐이라 재료가 아니다**([SR-90]).

🔴 «대조군» 이 이 묶음의 핵심이다 — 캐시(3층)에만 있는 번호는 **안 바뀌어야** 한다.
   캐시는 git 미추적이라 낡을 수 있고, 낡은 값으로 고치면
   «틀린 별명으로 조용히 고치는» 사고가 된다. 갱신이 도는 것만 재면 그 사고를 못 본다.

🔴 박제 구역의 «평문형» 도 함께 잰다 — 「대상」 기록 행은 그때의 사실이라
   기계가 별명을 넣으면 과거 기록이 거짓이 된다(체계 §5.2.1).

🔴 `TestCase` 로 쓴다 — 맨 함수는 `unittest discover` 가 수집하지 않는다.
"""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))

import gen_tags                                          # noqa: E402

DICT_HEAD = """---
type: tag_index
updated: 2026-09-05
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

EXT_HEAD = """---
type: tag_external
updated: 2026-09-05
status: reviewed
---

# Tag — 밖 이름 캐시

| 별명 | 번호 | 출처 | 파일 | 절 |
|---|---|---|---|---|
"""


def _args(**kw) -> SimpleNamespace:
    """`run_root` 가 읽는 값 전부. 기본은 «아무것도 안 하는» 회차다."""
    base = dict(root=".", check=False, sync_refs=False, rename=False,
                auto_key=False, suggest=False, convert=False, fuse=False,
                plant=False, plant_head=False, mint=0, external=False,
                resolve="", date="2026-09-05")
    base.update(kw)
    return SimpleNamespace(**base)


def _spec(ws: Path, rows: list[tuple[str, str, str]]) -> Path:
    """규격 저장소 흉내 — rows 는 (별명, 번호, 절)."""
    root = ws / "spec"
    (root / "documents").mkdir(parents=True, exist_ok=True)
    body = "".join(f"| {a} | `{n}` | 체계 | 자동 | [x.md](x.md) | {sec} | 0 |\n"
                   for a, n, sec in rows)
    (root / "documents" / "Tag.md").write_bytes((DICT_HEAD + body).encode("utf-8"))
    return root / "documents" / "Tag.md"


def _mine(ws: Path, body: str) -> Path:
    """채택처 흉내 — 자기 사전은 비어 있고 본문이 밖 번호를 가리킨다."""
    root = ws / "mine"
    (root / "documents").mkdir(parents=True, exist_ok=True)
    (root / "documents" / "Tag.md").write_bytes(DICT_HEAD.encode("utf-8"))
    (root / "documents" / "note.md").write_bytes(
        ("---\ntype: reference\nupdated: 2026-09-05\nstatus: draft\n---\n\n"
         "# 채택처 문서\n\n" + body + "\n").encode("utf-8"))
    return root


def _note(root: Path) -> str:
    return (root / "documents" / "note.md").read_text(encoding="utf-8")


class ExternalAliasSync(unittest.TestCase):

    def test_규격_저장소의_별명이_바뀌면_따라_바뀐다(self):
        """C1 — 이 결손의 본체다. 종전에는 조용히 건너뛰었다."""
        with tempfile.TemporaryDirectory() as d:
            ws = Path(d)
            spec = _spec(ws, [("체계 §4.3.2", "777777777777", "4.3.2 새 자리")])
            mine = _mine(ws, "본문은 [체계 §4.3.1]<!--r777777777777--> 을 가리킨다.")
            with mock.patch.object(gen_tags, "spec_dict", lambda: spec):
                rc = gen_tags.run_root(mine, _args(sync_refs=True))
            self.assertEqual(rc, 0)
            self.assertIn("[체계 §4.3.2]<!--r777777777777-->", _note(mine))
            self.assertNotIn("체계 §4.3.1", _note(mine))

    def test_캐시에만_있는_번호는_안_바뀐다(self):
        """C2 대조군 🔴 — 3층은 «조회» 전용이다. 낡은 값으로 고치면 안 된다."""
        with tempfile.TemporaryDirectory() as d:
            ws = Path(d)
            spec = _spec(ws, [])                       # 규격 사전에는 없다
            mine = _mine(ws, "본문은 [옛 이름]<!--r888888888888--> 을 가리킨다.")
            (mine / "documents" / "Tag_external.md").write_bytes(
                (EXT_HEAD + "| 캐시가 아는 이름 | `888888888888` | other | b.md | 어떤 절 |\n"
                 ).encode("utf-8"))
            with mock.patch.object(gen_tags, "spec_dict", lambda: spec):
                gen_tags.run_root(mine, _args(sync_refs=True))
            self.assertIn("[옛 이름]<!--r888888888888-->", _note(mine))
            self.assertNotIn("캐시가 아는 이름", _note(mine))
            # 🔴 조회로는 «풀린다» — 갱신에만 안 쓴다는 것이 이 시험의 뜻이다
            where, _ = gen_tags.resolve_one(mine, "888888888888", [])
            self.assertEqual(where, "캐시")

    def test_기록_행의_평문형은_그대로다(self):
        """C3 — 「대상」 행은 그때의 사실이다(체계 §5.2.1)."""
        with tempfile.TemporaryDirectory() as d:
            ws = Path(d)
            spec = _spec(ws, [("체계 §4.3.2", "777777777777", "4.3.2 새 자리")])
            mine = _mine(ws, "| **변경 대상** | 04_format.md §4.3.1<!--r777777777777--> |")
            with mock.patch.object(gen_tags, "spec_dict", lambda: spec):
                gen_tags.run_root(mine, _args(sync_refs=True))
            self.assertIn("04_format.md §4.3.1<!--r777777777777-->", _note(mine))
            self.assertNotIn("[체계 §4.3.2]", _note(mine))

    def test_규격_사전이_없으면_조용하다(self):
        """C4 — 없는 저장소를 울리지 않는다(체계 §6 경보 피로)."""
        with tempfile.TemporaryDirectory() as d:
            ws = Path(d)
            mine = _mine(ws, "본문은 [옛 이름]<!--r999999999999--> 을 가리킨다.")
            gone = ws / "없다" / "documents" / "Tag.md"
            with mock.patch.object(gen_tags, "spec_dict", lambda: gone):
                rc = gen_tags.run_root(mine, _args(sync_refs=True))
            self.assertEqual(rc, 0)
            self.assertIn("[옛 이름]<!--r999999999999-->", _note(mine))

    def test_내가_규격_저장소면_밖이_없다(self):
        """층 순서가 곧 우선순위다 — 자기 번호를 «밖» 이라 부르지 않는다."""
        with tempfile.TemporaryDirectory() as d:
            ws = Path(d)
            mine = _mine(ws, "x")
            spec = _spec(ws, [("남", "777777777777", "어떤 절")])
            # 규격 사전이 내 루트 «안» 에 있는 경우
            with mock.patch.object(gen_tags, "spec_dict",
                                   lambda: mine / "documents" / "Tag.md"):
                self.assertEqual(gen_tags.external_alias_index(mine, []), {})
            with mock.patch.object(gen_tags, "spec_dict", lambda: spec):
                self.assertIn("777777777777",
                              gen_tags.external_alias_index(mine, []))

    def test_파일_닻과_겹친_번호는_담지_않는다(self):
        """`alias_index` 와 같은 판정이다 — 파일 닻은 별명을 갖지 않는다."""
        with tempfile.TemporaryDirectory() as d:
            ws = Path(d)
            spec = _spec(ws, [("어떤파일", "111111111111", gen_tags.FILE_SEC),
                              ("겹침", "222222222222", "어떤 절"),
                              ("겹침2", "222222222222", "다른 절"),
                              ("멀쩡", "333333333333", "어떤 절")])
            mine = _mine(ws, "x")
            with mock.patch.object(gen_tags, "spec_dict", lambda: spec):
                idx = gen_tags.external_alias_index(mine, [])
            self.assertNotIn("111111111111", idx)      # 파일 닻
            self.assertNotIn("222222222222", idx)      # 겹친 번호
            self.assertEqual(idx.get("333333333333"), "멀쩡")

    def test_이_루트의_번호가_이긴다(self):
        """1층이 2층을 덮는다 — `resolve_one` 의 차례와 같다."""
        with tempfile.TemporaryDirectory() as d:
            ws = Path(d)
            spec = _spec(ws, [("밖 이름", "444444444444", "어떤 절")])
            mine = _mine(ws, "x")
            with mock.patch.object(gen_tags, "spec_dict", lambda: spec):
                idx = gen_tags.external_alias_index(
                    mine, [{"num": "444444444444", "alias": "내 이름"}])
            self.assertNotIn("444444444444", idx)


# ── 형제 루트 ([SR-88] · `OC-0022` · `SDD_tag_tool` §11.12) ────────────
HEAD = ("---" + chr(10) + "type: reference" + chr(10) + "updated: 2026-09-05"
        + chr(10) + "status: draft" + chr(10) + "---" + chr(10) + chr(10))


def _top(ws: Path, mod_body: str, top_body: str, top_fm: str = "") -> tuple:
    """Top 저장소와 그 안 module 폴더. **실물 문서로 세운다** — 사전은 도구가 만든다.

    🔴 사전을 손으로 써 두면 `run_root(top)` 이 «닻 0» 으로 다시 써서 지운다.
       그 자리가 첫 회차에 실제로 물렸다.
    """
    top = ws / "top"; mod = top / "hosting"
    (top / "documents").mkdir(parents=True, exist_ok=True)
    (mod / "documents").mkdir(parents=True, exist_ok=True)
    (top / "documents" / "Tag.md").write_bytes(DICT_HEAD.encode("utf-8"))
    (mod / "documents" / "Tag.md").write_bytes(DICT_HEAD.encode("utf-8"))
    (top / "documents" / "x.md").write_bytes(
        (("---" + chr(10) + "type: reference" + chr(10) + "updated: 2026-09-05"
          + chr(10) + "status: draft" + chr(10) + top_fm + "---" + chr(10) + chr(10)
          + "# 상위 문서" + chr(10) + chr(10)) + top_body + chr(10)).encode("utf-8"))
    (mod / "documents" / "guide.md").write_bytes(
        (HEAD + "# module 안내" + chr(10) + chr(10) + mod_body + chr(10)).encode("utf-8"))
    return top, mod


def _guide(mod: Path) -> str:
    return (mod / "documents" / "guide.md").read_text(encoding="utf-8")


class SiblingRootAlias(unittest.TestCase):

    def _run(self, top: Path, spec: Path):
        """Top 을 루트로 돌린다 — `main()` 과 같이 루트 목록을 넘긴다."""
        import check_docs as C
        roots = C.doc_roots_or_self(top, "documents")
        with mock.patch.object(gen_tags, "spec_dict", lambda: spec):
            for r in roots:
                gen_tags.run_root(r, _args(sync_refs=True), roots)
        return roots

    def test_형제_루트의_절_이름이_바뀌면_따라_바뀐다(self):
        """[SR-88] 의 본체 — Top 안에서 고치면 module 문서가 맞춰진다."""
        with tempfile.TemporaryDirectory() as d:
            ws = Path(d)
            spec = _spec(ws, [])
            top, mod = _top(ws, "[Top §4.1]<!--r555000000001--> 를 따른다.",
                            "## 4.2 새 이름 [Top §4.2]<!--t555000000001-->")
            roots = self._run(top, spec)
            self.assertEqual(len(roots), 2, [q.name for q in roots])
            self.assertIn("[Top §4.2]<!--r555000000001-->", _guide(mod))

    def test_module_만_루트로_돌리면_안_바뀐다(self):
        """🔴 대조군 — 갱신 범위가 «그 실행의 루트 목록» 이라는 증거다."""
        with tempfile.TemporaryDirectory() as d:
            ws = Path(d)
            spec = _spec(ws, [])
            top, mod = _top(ws, "[Top §4.1]<!--r555000000001--> 를 따른다.",
                            "## 4.2 새 이름 [Top §4.2]<!--t555000000001-->")
            with mock.patch.object(gen_tags, "spec_dict", lambda: spec):
                gen_tags.run_root(mod, _args(sync_refs=True), [mod])
            self.assertIn("[Top §4.1]<!--r555000000001-->", _guide(mod))

    def test_형제의_파일_닻은_안_바뀐다(self):
        """파일 닻은 별명을 갖지 않는다 — `alias_index` 와 같은 근거."""
        with tempfile.TemporaryDirectory() as d:
            ws = Path(d)
            spec = _spec(ws, [])
            top, mod = _top(ws, "[경위](../x.md)<!--r555000000003--> 를 본다.",
                            "본문뿐이다.", top_fm="tag: t555000000003" + chr(10))
            self._run(top, spec)
            self.assertIn("[경위]", _guide(mod))

    def test_형제에서_겹친_번호는_안_건드린다(self):
        """어느 쪽인지 못 가른다 — `ambiguous_nums` 와 같은 판정."""
        with tempfile.TemporaryDirectory() as d:
            ws = Path(d)
            spec = _spec(ws, [])
            top, mod = _top(ws, "[옛 이름]<!--r555000000004--> 를 따른다.",
                            "## 1.1 가 [이름 가]<!--t555000000004-->" + chr(10) * 2
                            + "## 1.2 나 [이름 나]<!--t555000000004-->")
            self._run(top, spec)
            self.assertIn("[옛 이름]<!--r555000000004-->", _guide(mod))

    def test_형제가_없으면_조용하다(self):
        """루트가 하나뿐인 저장소 — 알리지 않고 `exit 0` 이다."""
        with tempfile.TemporaryDirectory() as d:
            ws = Path(d)
            spec = _spec(ws, [])
            mine = _mine(ws, "본문은 [옛 이름]<!--r555000000005--> 를 가리킨다.")
            with mock.patch.object(gen_tags, "spec_dict", lambda: spec):
                rc = gen_tags.run_root(mine, _args(sync_refs=True), [mine])
            self.assertEqual(rc, 0)
            self.assertIn("[옛 이름]<!--r555000000005-->", _note(mine))

    def test_이_루트가_형제를_이긴다(self):
        """가까운 것이 뒤에 와서 덮는다 ([SR-87])."""
        with tempfile.TemporaryDirectory() as d:
            ws = Path(d)
            spec = _spec(ws, [])
            top, mod = _top(ws, "x", "## 4.2 형제 이름 [형제 이름]<!--t555000000006-->")
            self._run(top, spec)
            with mock.patch.object(gen_tags, "spec_dict", lambda: spec):
                free = gen_tags.sibling_alias_index(mod, [top, mod], [])
                mine = gen_tags.sibling_alias_index(
                    mod, [top, mod], [{"num": "555000000006", "alias": "내 이름"}])
            self.assertIn("555000000006", free)      # 형제에서 온다
            self.assertNotIn("555000000006", mine)   # 🔴 내 닻이 있으면 안 온다


if __name__ == "__main__":
    unittest.main()
