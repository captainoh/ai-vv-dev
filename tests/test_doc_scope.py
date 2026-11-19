# -*- coding: utf-8 -*-
"""문서 목록에서 비밀 등급 폴더를 빼는 공용 함수 — 설계 표가 곧 이 시험이다.

설계: documents/SDD/020_SDD_rule_monitoring/230_secret_grades.md §23.1<!--r718766043922--> (DD-RM-61)
경위: documents/Implementation/rule_monitoring/doc_checker/feature_task/phase_259.md
"""
from __future__ import annotations

import shutil
import sys
import tempfile
import unittest
from pathlib import Path, PurePosixPath

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import doc_scope as S  # noqa: E402

POLICY = """---
type: secret_policy
updated: 2026-10-26
status: draft
---

# 비밀 등급 정책

| 등급 | 자기 저장소 | 다른 저장소 | 무엇을 두나 |
|---|---|---|---|
| `level_1` | 커밋 안 함 | 안 냄 | 이 장치에만 둘 수치 |
| `level_2` | 커밋 (commit) | 안 냄 (not exported) | 사업 문서 |
| `level_3` | 커밋 | 내보냄 | 협력사와 나누는 문서 |
| `level_4` | 모름 | 모름 | 칸을 못 읽는다 |
"""


class IsSecret(unittest.TestCase):
    """`secret/` 바로 아래 «폴더» 가 등급이다 — 바로 아래 파일은 공개다."""

    CASES = [
        ("secret/policy.md", False),
        ("secret/level_2/Analysis/a.md", True),
        ("Analysis/secret_x.md", False),
        ("secret/level_1/a.md", True),
        ("Analysis/secret/level_1/a.md", False),     # 문서 루트 기준이다 — 중간의 secret 은 아니다
    ]

    def test_설계_표(self):
        for given, want in self.CASES:
            with self.subTest(given=given):
                self.assertIs(S.is_secret(given), want)

    def test_경로_객체와_역슬래시(self):
        self.assertTrue(S.is_secret(PurePosixPath("secret/level_2/a.md")))
        self.assertTrue(S.is_secret("secret\\level_2\\a.md"))

    def test_폴더는_등급_폴더부터(self):
        """폴더를 훑는 검사(빈 폴더 등)는 등급 폴더 «자체» 도 빼야 한다."""
        self.assertTrue(S.is_secret("secret/level_1", is_dir=True))
        self.assertFalse(S.is_secret("secret", is_dir=True))
        self.assertFalse(S.is_secret("Analysis", is_dir=True))


class IterDocs(unittest.TestCase):

    def setUp(self) -> None:
        self._td = tempfile.mkdtemp()
        self.docs = Path(self._td) / "documents"
        for rel in ("README.md", "Analysis/a.md", "secret/policy.md",
                    "secret/level_1/b.md", "secret/level_2/Analysis/c.md"):
            p = self.docs / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(b"# x\n")

    def tearDown(self) -> None:
        shutil.rmtree(self._td, ignore_errors=True)

    def test_비밀_폴더를_빼고_정렬해_낸다(self):
        got = [p.relative_to(self.docs).as_posix() for p in S.iter_docs(self.docs, "*.md")]
        self.assertEqual(got, ["Analysis/a.md", "README.md", "secret/policy.md"])


class ReadPolicy(unittest.TestCase):

    def setUp(self) -> None:
        self._td = tempfile.mkdtemp()
        self.docs = Path(self._td) / "documents"
        (self.docs / "secret").mkdir(parents=True)

    def tearDown(self) -> None:
        shutil.rmtree(self._td, ignore_errors=True)

    def test_표를_읽는다_병기는_떼고(self):
        (self.docs / "secret" / "policy.md").write_bytes(POLICY.encode("utf-8"))
        got = S.read_policy(self.docs)
        self.assertEqual(got["level_1"], S.Grade(commit=False, export=False))
        self.assertEqual(got["level_2"], S.Grade(commit=True, export=False))
        self.assertEqual(got["level_3"], S.Grade(commit=True, export=True))

    def test_못_읽은_칸은_덜_퍼지는_쪽(self):
        """내보내기는 «안 냄» 으로, 커밋은 «모름» 으로 — 커밋 여부는 무시 규칙이 정한다."""
        (self.docs / "secret" / "policy.md").write_bytes(POLICY.encode("utf-8"))
        self.assertEqual(S.read_policy(self.docs)["level_4"], S.Grade(commit=None, export=False))

    def test_정책이_없으면_빈_표(self):
        self.assertEqual(S.read_policy(self.docs), {})
        # 모르는 등급을 막는 것은 호출부다 — 쓰지 않는 기본값 상수를 두지 않는다(Q-483 `C72` · 2026-11-19).
        self.assertFalse(hasattr(S, "DEFAULT_GRADE"))


class SecretLinkTarget(unittest.TestCase):
    """링크 목적지가 `secret/<등급>/` 을 지나면 그 경로(문서 루트 기준), 아니면 None.

    `here` 는 링크가 든 파일 — 저장소 루트 기준으로 적고 시험이 절대경로로 바꾼다.
    """

    REPO = Path("/repo")
    DOCS = REPO / "documents"
    CASES = [
        ("secret/level_2/Reference/limits.md", "documents/README.md", "secret/level_2/Reference/limits.md"),
        ("../secret/level_1/a.md#절", "documents/Analysis/x.md", "secret/level_1/a.md"),
        ("../policy.md", "documents/secret/level_2/a.md", None),
        ("secret/policy.md", "documents/README.md", None),
        ("../Analysis/b.md", "documents/Guide/x.md", None),
        ("https://example.com/secret/level_1/a.md", "documents/README.md", None),
        ("../../outside/secret/level_1/a.md", "documents/Analysis/x.md", None),   # 문서 루트 밖
        # 🔴 문서 루트 «밖» 의 파일에서 들어오는 길 — 글자로 견주면 놓친다
        ("../../documents/secret/level_2/a.md", "skills/doc-x/SKILL.md", "secret/level_2/a.md"),
    ]

    def test_설계_표(self):
        for href, here, want in self.CASES:
            with self.subTest(href=href, here=here):
                self.assertEqual(S.secret_link_target(href, self.REPO / here, self.DOCS), want)

    def test_구간은_링크와_열쇠까지(self):
        """DD-TT-13 — Tag 도구가 가릴 자리. 공개 링크는 구간에 들지 않는다."""
        secret = "[한도](secret/level_2/a.md)<!--r900000000017-->"
        public = "[지도](Analysis/b.md)<!--r900000000018-->"
        line = f"앞 {secret} 와 {public} 뒤"
        got = S.secret_link_spans(line, self.DOCS / "README.md", self.DOCS)
        self.assertEqual([line[a:b] for a, b in got], [secret])


if __name__ == "__main__":
    unittest.main()
