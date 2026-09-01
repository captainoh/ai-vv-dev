# -*- coding: utf-8 -*-
"""표지 사전은 «저장소가» 넓힌다 ([SR-77] · `SDD` §5.6 · 2026-09-02).

🔴 이 시험이 지키는 것 다섯.

  기본값이 곧 지금 동작 — 설정이 없으면 결과가 한 글자도 안 바뀐다.
  더한 낱말을 받는다  — 그 저장소의 어휘로 쓴 표지가 통한다.
  🔴 공용 낱말이 산다  — «더하기 전용» 이라 아홉 낱말이 덮이지 않는다.
                         덮이면 남의 코드를 인용할 때의 규율이 조용히 사라진다.
  없는 계열은 알린다  — 오타를 조용히 넘기지 않는다.
  답변은 합집합을 본다 — 답변이 «저장소에 안 속하므로» 한 저장소 잣대로 못 잰다.

또 하나 — 공용 정밀도 둘([SR-32])이 이 저장소를 안 건드리는가.
  실측(2026-09-02): md_to_video 76 → 29 · triangle_game 108 → 95 · 이 저장소 35 → 35.
"""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

import helpers  # noqa: F401 — `scripts/` 를 sys.path 에 넣는다

import check_docs as C

FM = "---\ntype: reference\nupdated: 2026-09-02\nstatus: reviewed\n---\n\n# t\n\n"


def _repo(d, cfg=None, body=""):
    root = Path(d)
    (root / "documents").mkdir(parents=True, exist_ok=True)
    (root / "documents" / "a.md").write_bytes((FM + body + "\n").encode("utf-8"))
    if cfg is not None:
        (root / ".doccheck.json").write_bytes(
            json.dumps(cfg, ensure_ascii=False).encode("utf-8"))
    return root


def _refs(root):
    doc = C.load(root / "documents" / "a.md", root)
    return [f.message for f in C.check_references(doc, root) if f.code == "R1"]


class 기본값(unittest.TestCase):
    def test_설정이_없으면_지금_그대로다(self):
        with tempfile.TemporaryDirectory() as d:
            root = _repo(d, None)
            self.assertEqual(C.ref_classes(root), C.REF_CLASSES)
            self.assertEqual(C.section_marks(root), C.SECTION_MARKS)

    def test_깨진_설정도_기본값으로_떨어진다(self):
        with tempfile.TemporaryDirectory() as d:
            root = _repo(d, None)
            (root / ".doccheck.json").write_bytes(b"{ not json")
            self.assertEqual(C.ref_classes(root), C.REF_CLASSES)


class 더하기(unittest.TestCase):
    def test_더한_낱말을_받는다(self):
        body = "- 씬 잠금은 기능 F1 이 갖는다"
        with tempfile.TemporaryDirectory() as d:
            self.assertTrue(_refs(_repo(d, None, body)))          # 설정 없으면 걸린다
        with tempfile.TemporaryDirectory() as d:
            root = _repo(d, {"ref_marks": {"검사 코드": ["기능"]}}, body)
            self.assertFalse(_refs(root))                          # 더하면 통과한다

    def test_절_표지도_더할_수_있다(self):
        body = "- 폼은 conti_editor_design §4.1 이 갖는다"
        with tempfile.TemporaryDirectory() as d:
            self.assertTrue(_refs(_repo(d, None, body)))
        with tempfile.TemporaryDirectory() as d:
            root = _repo(d, {"section_marks": ["conti_editor_design"]}, body)
            self.assertFalse(_refs(root))

    def test_공용_낱말은_덮이지_않는다(self):
        """🔴 더하기 전용 — 「검사」를 안 적어도 살아 있어야 한다."""
        body = "- 그것은 검사 W2 가 본다"
        with tempfile.TemporaryDirectory() as d:
            root = _repo(d, {"ref_marks": {"검사 코드": ["기능"]}}, body)
            self.assertFalse(_refs(root))

    def test_없는_계열_이름을_알린다(self):
        with tempfile.TemporaryDirectory() as d:
            root = _repo(d, {"ref_marks": {"없는계열": ["가"]}})
            self.assertEqual(C.unknown_ref_classes(root), ["없는계열"])


class 공용_정밀도(unittest.TestCase):
    def test_검사_코드_뒤에_점이_오면_안_문다(self):
        with tempfile.TemporaryDirectory() as d:
            root = _repo(d, None, "- 씬 잠금(F1.2k)이 있다")
            self.assertFalse(_refs(root))

    def test_점이_없으면_그대로_문다(self):
        with tempfile.TemporaryDirectory() as d:
            root = _repo(d, None, "- 그것은 W2 가 본다")
            self.assertTrue(_refs(root))

    def test_자기_절을_대괄호로_적으면_넘긴다(self):
        body = "## 11.6 기하\n\n- [11.6] 에서 정했다"
        with tempfile.TemporaryDirectory() as d:
            self.assertFalse(_refs(_repo(d, None, body)))

    def test_남의_절이면_그대로_문다(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertTrue(_refs(_repo(d, None, "- [21] 이 정한다")))


class 답변_축(unittest.TestCase):
    def test_작업공간_한_겹을_모은다(self):
        with tempfile.TemporaryDirectory() as d:
            ws = Path(d)
            for name, mark in (("repo_a", "기능"), ("repo_b", "사슬")):
                (ws / name).mkdir()
                (ws / name / ".doccheck.json").write_bytes(json.dumps(
                    {"ref_marks": {"검사 코드": [mark]} if mark == "기능"
                     else {"변종·표본": [mark]}}, ensure_ascii=False).encode("utf-8"))
            classes, _sec = C.workspace_marks(ws)
            got = {n: m for n, _p, m, _w in classes}
            self.assertIn("기능", got["검사 코드"])
            self.assertIn("사슬", got["변종·표본"])
            self.assertIn("검사", got["검사 코드"])        # 공용이 살아 있다

    def test_저장소가_하나도_없으면_기본값이다(self):
        with tempfile.TemporaryDirectory() as d:
            classes, sec = C.workspace_marks(Path(d))
            self.assertEqual([m for _n, _p, m, _w in classes],
                             [m for _n, _p, m, _w in C.REF_CLASSES])
            self.assertEqual(sec, C.SECTION_MARKS)


if __name__ == "__main__":
    unittest.main()
