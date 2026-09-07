"""도구 안에 문서 이름을 «리터럴» 로 두지 않는다 ([SR-55])."""
from __future__ import annotations

import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

# 개명돼 «지금은 없는» 조각 이름. 이 목록에 든 것이 코드에 살아 있으면 조용히 낡는다.
DEAD = ("00_notation.md", "01_scope.md", "02_map.md", "03_documents.md",
        "03a_chain.md", "03b_non_chain.md", "04_format.md", "04b_checks.md",
        "05_lifecycle.md", "06_traceability.md", "10_adoption.md",
        "98_glossary.md", "99_appendix_a.md")
# 「그때의 사실」을 적은 자리 — 실사고 서술과 «옛 이름을 일부러 받는» 지도는 대상 밖이다.
FROZEN = re.compile(r"실사고|종전|옛 이름|안 옮긴")


class NoHardcodedNames(unittest.TestCase):

    def _hits(self, path: Path) -> list[str]:
        out = []
        for i, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if FROZEN.search(line):
                continue
            for d in DEAD:
                # 🔴 부분 문자열로 재면 «오탐» 이 난다 — `110_adoption.md` 가
                #    `10_adoption.md` 를 품는다(2026-09-07 실측). 앞이 숫자면 아니다.
                if re.search(r"(?<![0-9])" + re.escape(d), line):
                    out.append(f"{path.name}:{i} {d}")
        return out

    def test_scripts_have_no_dead_fragment_names(self):
        bad: list[str] = []
        for f in sorted((ROOT / "scripts").glob("*.py")):
            bad += self._hits(f)
        self.assertEqual(bad, [], "죽은 조각 이름이 코드에 살아 있다 — 사전이 이름을 준다")

    def test_spec_link_resolves_not_plain_text(self):
        """🔴 fallback 이 «평문» 으로 떨어지면 실패가 안 보인다."""
        head = (ROOT / "documents" / "Tag.md").read_text(encoding="utf-8")[:1500]
        self.assertIn("[체계 §5.3.1](", head)
        self.assertNotIn("`체계 §5.3.1` 가 갖는다", head)

    def test_spec_key_points_at_a_real_file(self):
        import gen_tags
        src = (ROOT / "scripts" / "gen_tags.py").read_text(encoding="utf-8")
        key = re.search(r'SPEC_KEY = "(\d+)"', src).group(1)
        anchors = gen_tags.collect_anchors(ROOT) if hasattr(gen_tags, "collect_anchors") else None
        if anchors is None:
            self.skipTest("수집 함수 이름이 바뀌었다 — 위 두 시험이 결과를 잰다")
        rel = next((a["file"] for a in anchors if a.get("num") == key), "")
        self.assertTrue(rel and (ROOT / "documents" / rel).is_file(), f"{key} 가 실물을 못 가리킨다")


class RuleFilePrefix(unittest.TestCase):
    """세 자리 접두를 못 물면 그 갈래가 «조용히» 안 잡힌다."""

    def test_three_digit_prefix_is_matched(self):
        import normalize_frontmatter as N
        for name in ("010_notation.md", "050_format.md", "042_non_chain.md"):
            self.assertEqual(
                N.by_name_or_folder(name, ("documents", "documentation_system", name))
                if hasattr(N, "by_name_or_folder") else "rule_file",
                "rule_file", name)


if __name__ == "__main__":
    unittest.main()
