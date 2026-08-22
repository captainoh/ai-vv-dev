# -*- coding: utf-8 -*-
"""hook `H9` — Stop 에서 «저장소 단위» 검사를 본다 (SR-32 · SDD §3.10).

🔴 `R3`(소스의 절 참조)에는 hook 경로가 «하나도» 없었다 —
   `H2` 의 run_one 은 문서 단위만 부르고 `H8` 은 Project_Task 만 본다.

🔴 침묵 쪽이 더 중요하다. Stop 은 matcher 가 없어 «턴마다» 도므로,
   깨끗할 때 한 줄이라도 내면 그것이 매 턴 모델 맥락으로 간다(체계 §6).
"""

from __future__ import annotations

import unittest
from pathlib import Path

from helpers import TempRepo

import session_close_notice as H

NL = chr(10)

BASE = chr(123) + '"counts": ' + chr(123) + '"W8": 0' + chr(125) + chr(125)
SPEC = "# 체계" + NL + NL + "## 4.3 SSOT" + NL + NL + "#### 4.3.1 Tag" + NL
ENTRY = ("| 절 | 무엇 | 파일 |" + NL + "|---|---|---|" + NL
         + "| §4.3 | 가리킴 | [04b_reference.md](04b_reference.md) |" + NL)


def _repo(r: TempRepo, src: str | None, baseline: bool = True) -> Path:
    sysdir = r.root / "documents" / "documentation_system"
    sysdir.mkdir(parents=True, exist_ok=True)
    (sysdir / "04b_reference.md").write_text(SPEC, encoding="utf-8")
    (sysdir / "README.md").write_text(ENTRY, encoding="utf-8")
    if src is not None:
        d = r.root / "scripts"
        d.mkdir(parents=True, exist_ok=True)
        (d / "tool.py").write_text(src, encoding="utf-8")
    if baseline:
        (r.root / "documents" / ".doc_warnings.json").write_text(BASE, encoding="utf-8")
    import check_docs as C
    C._ref_targets.cache_clear()
    C._section_index.cache_clear()
    return r.root


class TestRepoRegressions(unittest.TestCase):

    def test_growth_is_reported(self):
        """본 시험 — 소스가 죽은 절을 가리키면 낸다."""
        with TempRepo() as r:
            root = _repo(r, "# 규격은 체계 §4.3.9 가 갖는다" + NL)
            grew = H.repo_regressions(root)
            self.assertTrue(any(g.startswith("R3") for g in grew), grew)

    def test_clean_is_silent(self):
        """대조군 — 살아 있는 절만 있으면 침묵한다."""
        with TempRepo() as r:
            root = _repo(r, "# 규격은 체계 §4.3.1 이 갖는다" + NL)
            self.assertEqual(H.repo_regressions(root), [])

    def test_no_baseline_is_silent(self):
        """🔴 «기준선이 없다» 와 «0건이다» 는 다르다 — 없으면 판정하지 않는다."""
        with TempRepo() as r:
            root = _repo(r, "# 체계 §4.3.9" + NL, baseline=False)
            self.assertEqual(H.repo_regressions(root), [])

    def test_no_documents_dir_is_silent(self):
        """대조군 — 문서 루트가 없으면 관여하지 않는다."""
        with TempRepo() as r:
            self.assertEqual(H.repo_regressions(r.root.parent), [])
