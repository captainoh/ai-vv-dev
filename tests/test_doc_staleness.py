# -*- coding: utf-8 -*-
"""`check_doc_staleness.py` — 요구 `SR-34` 수준의 회귀 시험 (2026-08-15).

`SyRS` 의 `SR-34` 검증 문구를 그대로 옮겼다 —
*"선언된 근거를 고친 뒤 **그 문서가 뜨는가** · 안 고친 것은 **안 뜨는가**"*.

🔴 **짝으로 둔다.** 「뜨는가」만 두면 조건을 넓혀 전부 `STALE` 로 만들어도 초록이다.
   이 검사기는 **침묵이 기본**이라 그쪽이 깨지면 아무도 눈치채지 못한다.

🔴 `--update` 는 **읽은 뒤에** 부르는 것이라 시험이 그 규율을 대신하지 못한다 —
   「거짓 신선」은 사람의 문제이고 기계가 못 잡는다(`요구 SR-28`).
   여기서 굳히는 것은 **해시 판정**뿐이다.

경위: `documents/Works/answer_log_and_req_tests/`
"""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

import helpers  # noqa: F401  — sys.path 에 scripts/ 를 넣어 준다
import check_doc_staleness as S


DOC = """---
type: sdd
updated: 2026-08-15
status: reviewed
source:
  - scripts/engine.py
---

# 어떤 설계

본문.
"""


class Repo:
    """`documents/` 하나와 근거 파일 하나를 가진 최소 저장소."""

    def __enter__(self) -> "Repo":
        self._td = tempfile.TemporaryDirectory()
        self.root = Path(self._td.name)
        (self.root / "documents").mkdir()
        (self.root / "scripts").mkdir()
        self.doc = self.root / "documents" / "design.md"
        self.src = self.root / "scripts" / "engine.py"
        self.doc.write_bytes(DOC.encode("utf-8"))
        self.src.write_bytes(b"x = 1\n")
        self.baseline = self.root / "documents" / ".doc_provenance.json"
        return self

    def __exit__(self, *exc) -> None:
        self._td.cleanup()

    def snapshot(self) -> None:
        S.run(self.root, ["documents"], self.baseline, update=True, as_json=False)

    def check(self) -> int:
        return S.run(self.root, ["documents"], self.baseline, update=False, as_json=False)


class SourceChanged(unittest.TestCase):
    """SR-34 — 「근거를 고치면 그 문서가 뜨는가 · 아니면 안 뜨는가」."""

    def test_untouched_source_is_silent(self):
        """🔴 침묵이 기본이다 — 아무것도 안 고쳤으면 조용해야 한다."""
        with Repo() as r:
            r.snapshot()
            self.assertEqual(0, r.check(), "안 고쳤는데 STALE 이 떴다")

    def test_changed_source_is_flagged(self):
        """정탐 — 선언된 근거가 바뀌면 그 문서를 짚는다."""
        with Repo() as r:
            r.snapshot()
            r.src.write_bytes(b"x = 2\n")
            self.assertEqual(1, r.check(), "근거가 바뀌었는데 안 떴다")

    def test_editing_the_doc_alone_is_silent(self):
        """🔴 문서만 고친 것은 대상이 아니다 — 이 검사는 «근거» 를 본다."""
        with Repo() as r:
            r.snapshot()
            r.doc.write_bytes((DOC + "\n한 줄 더.\n").encode("utf-8"))
            self.assertEqual(0, r.check(), "문서 편집으로 STALE 이 떴다")

    def test_update_clears_it(self):
        """이행 — 읽고 판정한 뒤 `--update` 를 부르면 다시 조용해진다."""
        with Repo() as r:
            r.snapshot()
            r.src.write_bytes(b"x = 2\n")
            self.assertEqual(1, r.check())
            r.snapshot()
            self.assertEqual(0, r.check(), "갱신 뒤에도 STALE 이 남았다")

    def test_missing_source_is_reported(self):
        """근거가 사라진 것은 «없어졌다» 로 따로 보고한다 — STALE 과 다른 부류다."""
        with Repo() as r:
            r.snapshot()
            r.src.unlink()
            self.assertEqual(1, r.check(), "근거가 없어졌는데 통과했다")


class MultiRoot(unittest.TestCase):
    """예정 42(b) — 흡수한 Unit 의 `documents/` 도 본다 (체계 §1.2).

    🔴 **침묵 쪽 고장이다.** sub 의 `source:` 를 안 보면 경고가 «느는» 것이 아니라
       그 문서가 **영영 검사 밖**에 남는다. 실측(2026-08-15): `hosting` 에 1건 있었다.

    🔴 기준선은 **루트마다** 갖는다 — `source:` 가 루트 상대이고,
       push-back 하면 sub 기준선이 원 저장소로 따라가 **단독에서도 성립**하기 때문이다.
       top 에 모으면 prefix 밖이라 실리지 않는다.
    """

    def _repo(self, td: str) -> Path:
        root = Path(td)
        for d in ("documents", "scripts", "unit/documents", "unit/scripts"):
            (root / d).mkdir(parents=True)
        (root / "documents/design.md").write_bytes(DOC.encode("utf-8"))
        (root / "scripts/engine.py").write_bytes(b"x = 1\n")
        # 🔴 `source:` 는 «그 루트» 기준 상대경로다 — `unit/scripts/…` 가 아니다.
        #    처음 이 시험을 `unit/scripts/worker.py` 로 썼더니 sub 에서 MISSING 이 떴고,
        #    정탐 시험이 그 rc 1 을 「잡았다」로 읽어 **거짓 통과**했다.
        #    침묵 시험이 짝으로 있어서 드러났다.
        (root / "unit/documents/design.md").write_bytes(
            DOC.replace("scripts/engine.py", "scripts/worker.py").encode("utf-8"))
        (root / "unit/scripts/worker.py").write_bytes(b"y = 1\n")
        return root

    def test_sub_root_is_scanned(self):
        """정탐 — sub 의 근거가 바뀌면 짚는다."""
        with tempfile.TemporaryDirectory() as td:
            root = self._repo(td)
            S.run_all_roots(root, ["documents"], update=True, as_json=False)
            (root / "unit/scripts/worker.py").write_bytes(b"y = 2\n")
            self.assertEqual(1, S.run_all_roots(root, ["documents"], update=False,
                                                as_json=False),
                             "sub 루트의 근거가 바뀌었는데 안 떴다")

    def test_baseline_lands_in_each_root(self):
        """기준선이 **루트마다** 선다 — push-back 으로 따라가야 한다."""
        with tempfile.TemporaryDirectory() as td:
            root = self._repo(td)
            S.run_all_roots(root, ["documents"], update=True, as_json=False)
            for rel in ("documents/.doc_provenance.json",
                        "unit/documents/.doc_provenance.json"):
                self.assertTrue((root / rel).is_file(), f"{rel} 이 없다")

    def test_untouched_multi_root_is_silent(self):
        """🔴 침묵이 기본이다 — 짝이 없으면 조건을 넓혀도 초록이 된다."""
        with tempfile.TemporaryDirectory() as td:
            root = self._repo(td)
            S.run_all_roots(root, ["documents"], update=True, as_json=False)
            self.assertEqual(0, S.run_all_roots(root, ["documents"], update=False,
                                                as_json=False))

    def test_single_root_is_unchanged(self):
        """회귀 — 루트가 하나면 종전과 같이 돈다."""
        with Repo() as r:
            S.run_all_roots(r.root, ["documents"], update=True, as_json=False)
            self.assertTrue(r.baseline.is_file())
            self.assertEqual(0, S.run_all_roots(r.root, ["documents"], update=False,
                                                as_json=False))


class TestDirSourceIsNotSelfReferential(unittest.TestCase):
    """근거가 «폴더» 이고 그 안에 기준선 파일이 있으면 영영 STALE 이 된다.

    🔴 실측(2026-08-16 · triangle_game): `source: documents/` 인 문서 4건이
       --update 를 돌려도 STALE 로 남았다. 기준선을 «그 폴더 안에» 쓰므로
       쓰는 순간 폴더 해시가 바뀌어 방금 만든 기준선이 무효가 된다.
       경보가 꺼지지 않으면 곧 무시된다(체계 §6).
    """

    DOC_DIR_SRC = (
        "---\ntype: plan\nupdated: 2026-08-16\nstatus: draft\n"
        "source:\n  - documents/\n---\n\n# x\n"
    )

    def test_dir_source_clears_after_update(self):
        with Repo() as r:
            r.doc.write_bytes(self.DOC_DIR_SRC.encode("utf-8"))
            S.run(r.root, ["documents"], r.baseline, update=True, as_json=False)
            self.assertEqual(0, S.run(r.root, ["documents"], r.baseline,
                                      update=False, as_json=False),
                             "기준선을 쓴 직후인데 STALE 이다 — 자기 참조다")


if __name__ == "__main__":
    unittest.main()
