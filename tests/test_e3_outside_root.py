"""`검사 E3` 의 「root 밖」 단서를 «근거로 뒷받침» 한다 (예정 117).

🔴 검사기는 목적지가 실재하면 그 자리에서 넘어간다 — 그러니 단서가 붙던 자리는
   «어디에도 없는 경로» 뿐이었다. 실측(2026-08-25): 오탐 10/10.
   상위 한 단계에서 «실제로 살아 있을 때만» 붙인다.
"""
from __future__ import annotations  # macOS 기본 Python 3.9 에서도 `list[str] | None` 를 읽는다(2026-10-28 Mac 회차)

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import check_docs
sys.path.insert(0, str(Path(__file__).resolve().parent))
import message_assert as MA  # noqa: E402 — 단서는 «이름» 으로 단언한다

DOC = """---
type: reference
updated: 2026-08-25
status: reviewed
---

# 제목

| 항목 | 내용 |
|------|------|
| **성격** | 참고 |

{body}
"""


def _run(body: str, make: list[str] | None = None):
    d = tempfile.mkdtemp()
    ws = Path(d)                      # 상위 — 작업공간 노릇
    root = ws / "repo"                # 검사 대상 저장소
    (root / "documents").mkdir(parents=True)
    for rel in make or []:
        p = ws / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(b"# x\n")
    f = root / "documents" / "a.md"
    f.write_bytes(DOC.format(body=body).encode("utf-8"))
    doc = check_docs.load(f, root)
    return [x for x in check_docs.check_links(doc, root) if x.code == "E3"]


class OutsideRootNote(unittest.TestCase):
    def test_note_points_at_the_depth_when_the_file_lives_in_the_parent(self):
        """🔴 「상위에서 살아 있다」는 곧 실재라 이미 조용하다 — 남는 것은 «깊이가 어긋난» 자리다."""
        got = _run("[밖](../../../shared/guide.md)", make=["shared/guide.md"])
        self.assertEqual(len(got), 1, got)
        # 🔴 «어디에» 있는지 밝혀야 근거가 된다 — 안 밝히면 새 면죄부다.
        self.assertEqual(got[0].note, MA.rendered("E3.depth_hint", where=MA.rendered("E3.depth_parent")))

    def test_no_note_when_the_target_exists_nowhere(self):
        """🔴 어디에도 없으면 그냥 깨진 링크다 — 면죄부를 붙이지 않는다."""
        got = _run("[밖](../../shared/없다.md)")
        self.assertEqual(len(got), 1, got)
        self.assertEqual(got[0].note, "")

    def test_inside_root_break_never_gets_a_note(self):
        got = _run("[안](missing.md)")
        self.assertEqual(len(got), 1, got)
        self.assertEqual(got[0].note, "")

    def test_search_stays_inside_the_parent(self):
        """🔴 위로 계속 올라가면 남의 저장소 파일을 근거로 삼는다 — 상위 한 단계까지만 본다.

        꼬리가 «두 단계 위» 에 살면 찾지 않는다.
        """
        got = _run("[밖](../../../../up2/guide.md)", make=["../up2/guide.md"])
        self.assertEqual(len(got), 1, got)
        self.assertEqual(got[0].note, "")
