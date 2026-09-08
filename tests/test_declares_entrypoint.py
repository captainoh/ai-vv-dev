# -*- coding: utf-8 -*-
"""`_declares_entrypoint` 는 «크기» 가 아니라 «경계» 로 끊는다 (`Q-221` · Phase 209).

🔴 이 시험이 지키는 것 넷.

  재발  — frontmatter 가 400바이트를 넘어도 선언을 찾는가.
          **이것이 실제로 두 번 난 결함이다**(2026-09-07 · 09-08).
  경계  — 닫는 `---` «뒤» 의 `entrypoint:` 를 세지 «않는가».
  펜스  — 코드 블록 안 예시를 물지 않는가. 경계 방식이면 **원리적으로** 안 문다.
  없음  — frontmatter 가 없는 파일에서 첫 줄만 보고 끝나는가.

🔴 셋째·넷째는 옛 방식이 «우연히» 통과하던 자리다 — 400바이트 안에 안 들어왔을 뿐이다.
   경계 방식은 그것을 **규칙으로** 만든다.
"""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

import helpers  # noqa: F401 — `scripts/` 를 sys.path 에 넣는다

import check_docs as C


def _fm(*lines: str) -> str:
    """frontmatter 한 벌 — 주어진 줄을 `---` 사이에 넣는다."""
    return "---\n" + "\n".join(lines) + "\n---\n"


class TestDeclaresEntrypoint(unittest.TestCase):

    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def _file(self, text: str, name: str = "doc.md") -> Path:
        p = Path(self.tmp.name) / name
        p.write_bytes(text.encode("utf-8"))
        return p

    # ── 재발 — 이 시험이 이 Phase 의 이유다 ──────────────────────

    def test_frontmatter가_400바이트를_넘어도_찾는다(self):
        pad = ["implements: [OC-%04d]" % n for n in range(1, 40)]
        p = self._file(_fm("type: syrs", *pad, "entrypoint: file") + "\n# 제목\n")
        self.assertGreater(len(p.read_bytes()), 400)      # 창 밖에 있다
        self.assertTrue(C._declares_entrypoint(p))

    def test_선언이_frontmatter_맨_끝이어도_찾는다(self):
        p = self._file(_fm("type: sdd", "tag: t123456789012", "entrypoint: directory"))
        self.assertTrue(C._declares_entrypoint(p))

    def test_선언이_맨_앞이어도_찾는다(self):
        p = self._file(_fm("entrypoint: file", "type: sdd"))
        self.assertTrue(C._declares_entrypoint(p))

    # ── 경계 — 본문은 안 본다 ────────────────────────────────────

    def test_frontmatter_밖의_선언은_세지_않는다(self):
        p = self._file(_fm("type: sdd") + "\nentrypoint: file\n")
        self.assertFalse(C._declares_entrypoint(p))

    def test_코드_펜스_안의_예시를_물지_않는다(self):
        p = self._file(_fm("type: guide")
                       + "\n# 작성예시\n\n```yaml\nentrypoint: file\n```\n")
        self.assertFalse(C._declares_entrypoint(p))

    def test_본문이_길어도_본문은_안_본다(self):
        p = self._file(_fm("type: sdd") + "\n" + ("가나다라마바사\n" * 400)
                       + "entrypoint: file\n")
        self.assertFalse(C._declares_entrypoint(p))

    # ── 없음 · 값 ────────────────────────────────────────────────

    def test_frontmatter가_없으면_조용하다(self):
        p = self._file("# 제목만 있는 문서\n\nentrypoint: file\n")
        self.assertFalse(C._declares_entrypoint(p))

    def test_빈_파일도_조용하다(self):
        self.assertFalse(C._declares_entrypoint(self._file("")))

    def test_선언이_아예_없으면_조용하다(self):
        p = self._file(_fm("type: sdd", "updated: 2026-09-08"))
        self.assertFalse(C._declares_entrypoint(p))

    def test_규격_밖_값은_선언이_아니다(self):
        p = self._file(_fm("type: sdd", "entrypoint: folder"))
        self.assertFalse(C._declares_entrypoint(p))

    def test_안_닫힌_frontmatter_에서도_찾는다(self):
        """`검사 F1` 의 자리라 여기서 막지 않는다 — 다만 죽지도 않는다."""
        p = self._file("---\ntype: sdd\nentrypoint: file\n\n# 제목\n")
        self.assertTrue(C._declares_entrypoint(p))

    def test_없는_파일에서_죽지_않는다(self):
        self.assertFalse(C._declares_entrypoint(Path(self.tmp.name) / "없다.md"))


if __name__ == "__main__":
    unittest.main()
