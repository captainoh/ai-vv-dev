# -*- coding: utf-8 -*-
"""번호 하나로 절 본문과 이웃을 함께 내주는가 (요구 SR-124 · DD-TT-12 · SDD_tag_tool §14).

🔴 이 모드가 푸는 것은 «못 찾는다» 가 아니라 «두 걸음이다» 이다 —
   `--resolve` 는 파일과 절 이름까지만 답해 읽는 쪽이 파일을 다시 열어야 했다.
   그래서 시험도 «한 번의 실행으로 본문이 나오나» 를 잰다.

🔴 상한을 함께 잰다 — 가장 많이 가리켜지는 번호가 1,200 을 받는다(2026-09-16 실측).
   상한이 없으면 그 자리에서 출력이 읽을 수 없게 된다.

🔴 «아무것도 고치지 않는가» 를 바이트로 잰다 — 조회가 문서를 건드리면
   읽기만 하려던 자리에서 변경이 생긴다.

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

TARGET = "222222222222"          # 절 닻
FILE_TAG = "111111111111"        # 파일 닻
BODY_LINES = 30                  # 대상 절의 본문 줄 수


def _run(root: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(GEN), "--root", str(root), *args],
                          capture_output=True, text=True, encoding="utf-8",
                          errors="replace")


def _snapshot(root: Path) -> dict[str, bytes]:
    return {str(p.relative_to(root)): p.read_bytes()
            for p in sorted(root.rglob("*")) if p.is_file()}


def _fixture(root: Path, citers: int) -> None:
    """대상 절 하나와 그것을 가리키는 문서 여럿."""
    docs = root / "documents"
    docs.mkdir(parents=True, exist_ok=True)
    body = "\n".join(f"본문 {i}째 줄이다." for i in range(1, BODY_LINES + 1))
    (docs / "target.md").write_bytes(f"""---
type: reference
updated: 2026-09-16
status: reviewed
tag: t{FILE_TAG}
---

# 대상 문서

파일 닻이 가리키는 첫 덩어리다.

## 1. 찾는 절 [찾는절]<!--t{TARGET}-->

{body}

## 2. 다음 절

여기는 대상 절이 아니다.
""".encode("utf-8"))
    for i in range(citers):
        (docs / f"citer_{i:02d}.md").write_bytes(f"""---
type: reference
updated: 2026-09-16
status: reviewed
---

# 가리키는 문서 {i}

## 1. 인용하는 절

[찾는절]<!--r{TARGET}--> 을 가리킨다.
""".encode("utf-8"))


class TagContextTests(unittest.TestCase):

    def test_한_번에_본문이_나온다(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _fixture(root, citers=2)
            r = _run(root, "--context", f"r{TARGET}")
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn("본문 1째 줄이다", r.stdout)
            self.assertIn("본문 30째 줄이다", r.stdout)
            self.assertNotIn("여기는 대상 절이 아니다", r.stdout, "다음 절까지 삼켰다")

    def test_이웃이_함께_나온다(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _fixture(root, citers=2)
            r = _run(root, "--context", f"r{TARGET}")
            self.assertIn(MA.rendered("gen_tags.context_in_head", count=2), r.stdout)
            self.assertIn("citer_00.md", r.stdout)
            self.assertIn("citer_01.md", r.stdout)

    def test_본문_상한을_넘으면_발췌라고_밝힌다(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _fixture(root, citers=1)
            r = _run(root, "--context", f"r{TARGET}", "--lines", "5")
            self.assertIn(MA.rendered("gen_tags.context_body_head_cut"), r.stdout)
            self.assertTrue(MA.has_parts(r.stdout, "gen_tags.context_more_lines"), r.stdout)
            self.assertNotIn("본문 30째 줄이다", r.stdout)

    def test_많이_가리켜져도_이웃_상한을_지킨다(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _fixture(root, citers=25)
            r = _run(root, "--context", f"r{TARGET}", "--neighbors", "3")
            self.assertIn(MA.rendered("gen_tags.context_in_head", count=25), r.stdout)
            self.assertEqual(r.stdout.count("  ← "), 4, "3건 + 남은 건수 한 줄이어야 한다")
            self.assertIn(MA.rendered("gen_tags.context_in_more", count=22), r.stdout)

    def test_머리에_재료가_보인다(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _fixture(root, citers=1)
            r = _run(root, "--context", f"r{TARGET}")
            # 🔴 이 루트는 사전이 아니라 «지금 훑은 것» 이다 — 날짜를 찍으면 거짓이 된다
            self.assertTrue(MA.has_parts(r.stdout, "gen_tags.context_resolved"), r.stdout)
            self.assertIn("지금 훑음", r.stdout)        # 재료 값은 데이터다 — 사전 문장이 아니다

    def test_못_푼_번호는_알리고_1로_끝난다(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _fixture(root, citers=1)
            r = _run(root, "--context", "r999999999999")
            self.assertEqual(r.returncode, 1)
            self.assertIn(MA.rendered("gen_tags.unresolved", num="999999999999"), r.stdout)

    def test_파일_닻은_첫_덩어리를_보인다(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _fixture(root, citers=1)
            r = _run(root, "--context", f"r{FILE_TAG}")
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn("파일 닻이 가리키는 첫 덩어리다", r.stdout)
            self.assertNotIn("본문 1째 줄이다", r.stdout, "파일 닻인데 절을 보였다")

    def test_아무것도_고치지_않는다(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _fixture(root, citers=3)
            before = _snapshot(root)
            _run(root, "--context", f"r{TARGET}")
            self.assertEqual(_snapshot(root), before, "조회가 파일을 건드렸다")


if __name__ == "__main__":
    unittest.main()
