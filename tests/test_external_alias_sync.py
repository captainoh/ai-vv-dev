# -*- coding: utf-8 -*-
"""밖 참조의 «별명» 을 기계가 갱신하는가 (체계 §4.3.1 · `Q-204` · `DD-TT-09`).

조회는 세 층이지만(`resolve_one`) **갱신은 2층에서 멈춘다.**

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
                plant=False, mint=0, external=False, resolve="", date="2026-09-05")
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


if __name__ == "__main__":
    unittest.main()
