# -*- coding: utf-8 -*-
"""표면 로그는 «판정한 문서» 를 적는다 (2026-08-26 실사고).

🔴 hook 은 «고쳐진 파일» 로 부르는데 `resolve_document` 가 「진입점」을 따라 올라가
   **다른 문서를 판정한다.** 종전 로그는 깨운 파일 이름만 적어, 그 로그로 재생하면
   **엉뚱한 파일을 읽었다** — 두 세션이 각각 재현에 실패했고 일곱 갈래를 판 뒤에야 드러났다.

이 시험이 지키는 것은 **「로그만 보고 재생하면 그때 판정이 나온다」** 이다.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_surface as S  # noqa: E402


def test_log_records_judged_and_source(tmp_path: Path) -> None:
    log = tmp_path / "a.jsonl"
    S.keep_answer(str(log), "frag.md", "entry.md",
                  [("C1", "오류", "x")], "ITEM C1 JUDGE Yes LINES L1", "본문")
    row = json.loads(log.read_text(encoding="utf-8").splitlines()[0])
    assert row["judged"] == "entry.md"      # 재생이 읽어야 할 파일
    assert row["source"] == "frag.md"       # hook 을 깨운 파일
    assert row["digest"]                    # 「같은 문서였나」의 증거


def test_passing_round_is_not_kept(tmp_path: Path) -> None:
    """🔴 «어긋난 회차만» 이다 — 전량은 부피가 커 아무도 안 읽는다."""
    log = tmp_path / "a.jsonl"
    S.keep_answer(str(log), "frag.md", "entry.md",
                  [("C1", "통과", "No")], "ITEM C1 JUDGE No LINES -", "본문")
    assert not log.exists()


def test_digest_proves_same_document(tmp_path: Path) -> None:
    """지문이 다르면 «그 사이에 문서가 바뀌었다» 를 말할 수 있다."""
    log = tmp_path / "a.jsonl"
    S.keep_answer(str(log), "f.md", "e.md", [("C1", "오류", "x")], "a", "본문 A")
    S.keep_answer(str(log), "f.md", "e.md", [("C1", "오류", "x")], "a", "본문 B")
    a, b = [json.loads(x) for x in log.read_text(encoding="utf-8").splitlines()]
    assert a["digest"] != b["digest"]
