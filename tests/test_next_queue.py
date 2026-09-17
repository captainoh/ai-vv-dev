# -*- coding: utf-8 -*-
"""`gen_tags --next-queue` — 발급 최대를 «닻» 으로 구한다 (SDD_RM §21.1 · DD-RM-57).

🔴 재료가 «둘» 인 것을 시험한다 — 닫힌 항목의 닻은 완료 항목의 파일 닻으로 승계되어
   살아 있는 닻만 보면 `Q-n` 으로 안 보인다. 최대가 물러나면 번호를 다시 발급한다.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import gen_tags as G  # noqa: E402

LF = chr(10)


def _dict_rows(tmp_path: Path, rows: str) -> None:
    """사전 한 벌 — 승계된 닻은 여기에만 `Q-n` 으로 보인다."""
    d = tmp_path / "documents"
    d.mkdir(parents=True, exist_ok=True)
    head = LF.join(("| 별명 | 번호 | 문서명 | Tail_Nickname | auto | 파일 | 절 | 참조 |",
                    "|---|---|---|---|---|---|---|---|"))
    (d / "Tag.md").write_bytes((head + LF + rows + LF).encode("utf-8"))


def _anchor(alias: str, num: str) -> dict:
    return {"alias": alias, "num": num, "file": "Project_Task.md", "section": "2. 예정"}


def test_살아_있는_닻에서_거둔다(tmp_path):
    _dict_rows(tmp_path, "")
    out = G.queue_issued(tmp_path, [_anchor("Q-10", "111111111111"),
                                    _anchor("Q-11", "222222222222")])
    assert [n for n, _ in out] == [10, 11]


def test_승계된_닻은_사전에서만_보인다(tmp_path):
    """살아 있는 닻만 보면 최대가 «뒤로» 물러난다 — 2026-09-17 구현 중 실측."""
    _dict_rows(tmp_path,
               "| Q-12 | `333333333333` | Q-12 |  | 수동 | [entry.md](entry.md) | (파일) | 1 |")
    out = G.queue_issued(tmp_path, [_anchor("Q-10", "111111111111")])
    assert max(n for n, _ in out) == 12          # 사전을 안 보면 10 이 되어 12 를 다시 발급한다


def test_맨_번호는_세지_않는다(tmp_path):
    """별명이 `Q-n` 인 닻만 센다 — 밖 저장소를 가리킨 인용에는 닻이 없다."""
    _dict_rows(tmp_path, "| 어떤절 | `444444444444` | 밖의 Q-999 를 가리킨다 |  |  | [a.md](a.md) | §1 | 0 |")
    out = G.queue_issued(tmp_path, [_anchor("Q-10", "111111111111")])
    assert [n for n, _ in out] == [10]


def test_거둘_것이_없으면_비어_있다(tmp_path):
    _dict_rows(tmp_path, "")
    assert G.queue_issued(tmp_path, []) == []


def test_같은_번호가_양쪽에_있어도_한_번만(tmp_path):
    _dict_rows(tmp_path,
               "| Q-10 | `111111111111` | Q-10 |  | 수동 | [Project_Task.md](Project_Task.md) | 2. 예정 | 0 |")
    out = G.queue_issued(tmp_path, [_anchor("Q-10", "111111111111")])
    assert [n for n, _ in out] == [10]
