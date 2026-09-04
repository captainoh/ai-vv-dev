# -*- coding: utf-8 -*-
"""접기 — 한 줄의 닻 여럿을 하나로 되돌린다 (체계 §4.3.1 「다중 닻」 · ADR-DS-0025).

🔴 «왕복» 을 한 시험 안에서 본다 — 접기만 보면 참조가 남았는지 모른다.
   접은 뒤 «가리킬 곳을 잃은 참조가 0» 이어야 통과다([SR-83]).

🔴 «상시 무동작» 이 규격이다 — 대상이 없으면 아무것도 안 한다.
   그래야 생성기 차례에 늘 두어도 해가 없다.
"""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import gen_tags as G  # noqa: E402
import check_docs as C  # noqa: E402

HEAD = "---\ntype: reference\nupdated: 2026-09-04\nstatus: draft\ntag: t{}\n---\n\n"


def _mk(root: Path, name: str, tag: str, body: str) -> Path:
    p = root / "documents" / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes((HEAD.format(tag) + body).encode("utf-8"))
    return p


class TestFuseAnchors(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp())

    def _scan_refs(self):
        return G.scan(self.tmp)[1]

    def test_fuses_and_carries_references(self) -> None:
        """접으면 닻이 하나가 되고 «그 번호의 참조가 함께 옮겨진다»."""
        a = _mk(self.tmp, "a.md", "100000000001",
                "# A\n\n## 1. 자리 [가]<!--t111111111111-->[나]<!--t222222222222-->\n")
        b = _mk(self.tmp, "b.md", "100000000002",
                "# B\n\n[가]<!--r111111111111--> 와 [나]<!--r222222222222--> 다.\n"
                "[나]<!--r222222222222--> 하나 더.\n")
        fused, carried = G.fuse_anchors(self.tmp, self._scan_refs())
        self.assertEqual(len(fused), 1)
        self.assertEqual(carried, ["documents/b.md"])
        # 닻은 «참조가 많은 쪽» 이 남는다
        ta = a.read_text(encoding="utf-8")
        self.assertIn("t222222222222", ta)
        self.assertNotIn("t111111111111", ta)
        # 참조는 전부 남은 닻을 가리킨다
        tb = b.read_text(encoding="utf-8")
        self.assertNotIn("r111111111111", tb)
        self.assertEqual(tb.count("r222222222222"), 3)

    def test_no_dead_key_after_fuse(self) -> None:
        """접은 뒤 «가리킬 곳을 잃은 참조» 가 0 이다 — 인수 조건이다."""
        _mk(self.tmp, "a.md", "100000000001",
            "# A\n\n## 1. [가]<!--t111111111111-->[나]<!--t222222222222-->\n")
        _mk(self.tmp, "b.md", "100000000002",
            "# B\n\n[가]<!--r111111111111--> · [나]<!--r222222222222-->\n")
        G.fuse_anchors(self.tmp, self._scan_refs())
        anchors, refs = G.scan(self.tmp)
        live = {x["num"] for x in anchors}
        self.assertEqual([r["num"] for r in refs if r["num"] not in live], [])

    def test_does_nothing_when_nothing_to_fuse(self) -> None:
        """대상이 없으면 아무것도 안 한다 — «상시 무동작»."""
        p = _mk(self.tmp, "a.md", "100000000001",
                "# A\n\n## 1. 자리 [가]<!--t111111111111-->\n")
        before = p.read_bytes()
        fused, carried = G.fuse_anchors(self.tmp, self._scan_refs())
        self.assertEqual((fused, carried), ([], []))
        self.assertEqual(p.read_bytes(), before)

    def test_dry_run_writes_nothing(self) -> None:
        """마른 실행은 «찍기만» 한다 — 파일이 그대로다."""
        a = _mk(self.tmp, "a.md", "100000000001",
                "# A\n\n## 1. [가]<!--t111111111111-->[나]<!--t222222222222-->\n")
        before = a.read_bytes()
        fused, _ = G.fuse_anchors(self.tmp, self._scan_refs(), dry=True)
        self.assertEqual(len(fused), 1)
        self.assertEqual(a.read_bytes(), before)

    def test_tie_breaks_on_smaller_number(self) -> None:
        """참조 수가 같으면 «번호가 작은 쪽» 이 남는다 — 되풀이해도 같은 답이다."""
        self.assertEqual(
            G._fuse_pick(["222222222222", "111111111111"], set(), {}),
            "111111111111")

    def test_remote_side_wins_when_known(self) -> None:
        """판별되면 «remote 쪽» 이 참조 수를 이긴다 — 밖의 참조를 못 고쳐서다."""
        used = {"111111111111": 9, "222222222222": 1}
        self.assertEqual(
            G._fuse_pick(["111111111111", "222222222222"],
                         {"222222222222"}, used),
            "222222222222")


class TestCheckD36(unittest.TestCase):
    """`검사 D36` 이 접히지 않은 통과 상태를 짚는다."""

    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp())

    def test_reports_multi_anchor_line(self) -> None:
        _mk(self.tmp, "a.md", "100000000001",
            "# A\n\n## 1. [가]<!--t111111111111-->[나]<!--t222222222222-->\n")
        out = C.check_multi_anchor(self.tmp, self.tmp / "documents")
        self.assertEqual([f.code for f in out], ["D36"])

    def test_silent_on_single_anchor(self) -> None:
        _mk(self.tmp, "a.md", "100000000001",
            "# A\n\n## 1. [가]<!--t111111111111-->\n")
        self.assertEqual(C.check_multi_anchor(self.tmp, self.tmp / "documents"), [])


if __name__ == "__main__":
    unittest.main()
