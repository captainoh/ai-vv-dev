# -*- coding: utf-8 -*-
"""표면 로그의 `judged` 는 «읽은 파일» 이다 (2026-08-26 실사고 · `Q-304` 2026-10-15).

🔴 이 시험이 지키는 것은 **「로그만 보고 재생하면 그때 판정이 나온다」** 이다.
   2026-08-26 에는 로그가 깨운 파일만 적어 재생이 엉뚱한 파일을 읽었다 —
   두 세션이 각각 재현에 실패했고 일곱 갈래를 판 뒤에야 드러났다.

🔴 2026-08-30 에 그 갈래가 거꾸로 다시 열렸다. 읽는 파일만 깨운 파일로 바뀌고
   `judged` 는 «진입점» 행을 따라 올라간 이름표로 남았다. 종전 시험은
   `keep_answer` 에 이름을 «직접» 넣고 그대로 적히는지만 봐서 **그 변경에도 초록이었다.**
   그래서 불변식을 `run_one` 을 거쳐 잰다 — `judged` 의 본문이 지문을 만든다.
"""
from __future__ import annotations

import hashlib
import io
import json
import re
import sys
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_surface as S  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
import message_assert as MA  # noqa: E402

TOP = "documents/SDD/000_SDD_x.md"
SINGLE = "documents/SDD/050_SDD_match.md"
PIECE = "documents/SDD/020_SDD_rm/020_overview.md"

BODY = "".join(f"본문 {i} 줄.\n" for i in range(1, 13))
DOCS = {
    TOP: "---\ntype: sdd\nentrypoint: file\nupdated: 2026-10-15\nstatus: draft\n---\n\n"
         "# 설계 진입점\n\n" + BODY,
    # 🔴 진입점이 아닌 단일 파일도 «진입점» 행을 갖는다(체계 §5.1.1) — 2026-10-14 에 이것이 올라갔다
    SINGLE: "---\ntype: sdd\nupdated: 2026-10-15\nstatus: draft\n---\n\n"
            "# 매치 설계\n\n<!--tag:head_table-->\n| 항목 | 내용 |\n|------|------|\n"
            "| **진입점** | [SDD_Top](000_SDD_x.md) |\n\n" + BODY,
    PIECE: "---\ntype: rule_file\nupdated: 2026-10-15\nstatus: draft\n---\n\n"
           "# §2 — 개요\n\n<!--tag:head_table-->\n| 항목 | 내용 |\n|------|------|\n"
           "| **진입점** | [감시 층 설계](../020_SDD_rm.md) |\n| **이 파일** | `SDD §2` |\n\n" + BODY,
    "documents/SDD/020_SDD_rm.md": "---\ntype: sdd\nupdated: 2026-10-15\nstatus: draft\n---\n\n"
                                   "# 감시 층 설계\n\n" + BODY,
}


def _repo(tmp: Path) -> Path:
    for rel, text in DOCS.items():
        p = tmp / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(text.encode("utf-8"))
    return tmp


def _review(root: Path, rel: str, log: Path) -> tuple[list[str], dict]:
    """검토자만 바꿔 치고 `run_one` 을 «그대로» 부른다 — 화면 줄과 로그 한 행을 돌려준다."""
    buf = io.StringIO()
    with mock.patch.object(S, "run_external",
                           lambda *a, **k: (True, "ITEM C1 JUDGE Yes LINES L9")):
        with redirect_stdout(buf):
            S.run_one(root, rel, "echo", 30, False, log=str(log))
    rows = [json.loads(x) for x in log.read_text(encoding="utf-8").splitlines()]
    assert len(rows) == 1, rows
    return [l for l in buf.getvalue().splitlines() if l.strip()], rows[0]


def test_single_file_with_entry_row_is_judged_as_itself(tmp_path: Path) -> None:
    """🔴 2026-10-14 실물 — 단일 파일 설계가 `SDD_Top` 으로 «올라간» 이름표가 붙었다."""
    root = _repo(tmp_path)
    out, row = _review(root, SINGLE, tmp_path / "a.jsonl")
    assert row["judged"] == row["source"] == SINGLE
    assert "→" not in out[0] and TOP not in out[0], out[0]


def test_folder_piece_is_judged_as_itself_with_its_coordinate(tmp_path: Path) -> None:
    """조각도 조각 자체를 읽는다 — 화면에는 「이 파일」 행의 절 좌표만 덧붙는다."""
    root = _repo(tmp_path)
    out, row = _review(root, PIECE, tmp_path / "a.jsonl")
    assert row["judged"] == row["source"] == PIECE
    m = re.search(r"\[check_surface:round doc=(\S+) asked=(\d+) findings=(\d+)\]", out[0])
    assert m and m[1] == PIECE, out[0]
    want = MA.rendered("check_surface.round", where=f"{PIECE} (SDD §2)", asked=int(m[2]), found=int(m[3]))
    assert out[0].startswith(want), out[0]


def test_digest_comes_from_the_judged_file(tmp_path: Path) -> None:
    """🔴 불변식 — 로그의 이름으로 파일을 열면 «지문이 맞는 그 본문» 이 나온다."""
    root = _repo(tmp_path)
    for rel in (SINGLE, PIECE):
        log = tmp_path / f"{Path(rel).stem}.jsonl"
        _, row = _review(root, rel, log)
        body = (root / row["judged"]).read_text(encoding="utf-8", errors="replace")
        assert row["digest"] == hashlib.sha1(body.encode("utf-8")).hexdigest()[:12], rel


def test_log_records_judged_and_source(tmp_path: Path) -> None:
    """`keep_answer` 는 받은 두 이름을 «그대로» 적는다 — 같게 주는 것은 `run_one` 의 몫이다."""
    log = tmp_path / "a.jsonl"
    S.keep_answer(str(log), "frag.md", "frag.md",
                  [("C1", "오류", "x")], "ITEM C1 JUDGE Yes LINES L1", "본문")
    row = json.loads(log.read_text(encoding="utf-8").splitlines()[0])
    assert row["judged"] == "frag.md"       # 재생이 읽어야 할 파일
    assert row["source"] == "frag.md"       # hook 을 깨운 파일
    assert row["digest"]                    # 「같은 문서였나」의 증거


def test_passing_round_keeps_grades_only(tmp_path: Path) -> None:
    """지적 0 회차는 «등급만» 남는다 — 분모다(`Q-397` · 2026-11-12). 원문 · 이유 · 좌표는 없다.

    종전에는 이 회차가 남지 않았다(«어긋난 회차만»). 원문을 안 싣는 것은 그대로다.
    """
    log = tmp_path / "a.jsonl"
    S.keep_answer(str(log), "frag.md", "frag.md",
                  [("C1", "통과", "No")], "ITEM C1 JUDGE No LINES -", "본문")
    row = json.loads(log.read_text(encoding="utf-8"))
    assert row["findings"] == 0
    assert row["verdict"] == [{"item": "C1", "grade": "통과"}]
    assert row["answer"] == ""


def test_digest_proves_same_document(tmp_path: Path) -> None:
    """지문이 다르면 «그 사이에 문서가 바뀌었다» 를 말할 수 있다."""
    log = tmp_path / "a.jsonl"
    S.keep_answer(str(log), "f.md", "e.md", [("C1", "오류", "x")], "a", "본문 A")
    S.keep_answer(str(log), "f.md", "e.md", [("C1", "오류", "x")], "a", "본문 B")
    a, b = [json.loads(x) for x in log.read_text(encoding="utf-8").splitlines()]
    assert a["digest"] != b["digest"]
