# -*- coding: utf-8 -*-
"""표면 검토가 바뀐 자리 밖 좌표를 지적으로 세지 않는다 (`Q-578` · Phase 243 · 2026-12-11).

🔴 이 시험이 지키는 것 — [DD-RM-18] 의 «바뀐 자리 밖 좌표는 지적에서 빼고 «옛 줄» 로 따로 적는다».
   검토자는 본문 전체를 받아 손대지 않은 옛 문장을 짚을 수 있다. 그 좌표를 지적으로 세면
   멈춤 보고마다 조정자 · 사람이 «이 묶음에서 고치지 않음» 을 가려 읽었다.

   V1 «줄» 범위 물음은 안 · 밖으로 갈린다 — 안이 있으면 안 좌표만 지적 · 밖만 있으면 옛 줄
   V2 가르는 집합은 자르기 «전» 집합이다 — 상한 뒤의 바뀐 줄이 옛 줄로 빠지지 않는다
   V3 «절» · «문서» 범위 물음과 전수 회차는 가르지 않는다
   V4 옛 줄만 있는 회차는 hook 이 지적으로 읽지 않는다 — 표지 `findings=0 … old=K` · «지적» 낱말 없음
   V5 기록에 바뀐 줄 집합과 옛 줄 좌표가 남고, 새 알림 이름이 두 언어에 다 있다

🔴 `run_one` 을 «그대로» 부른다 — 검토자 · git 답 · 프롬프트만 바꿔 친다.
   로직을 시험 안에 다시 적으면 코드가 바뀌어도 초록이다.
"""
from __future__ import annotations

import io
import json
import re
import sys
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
sys.path.insert(0, str(REPO / "hooks"))
sys.path.insert(0, str(REPO / "tests"))

import check_surface as S  # noqa: E402
import message_assert as MA  # noqa: E402
import surface_check_notice as H  # noqa: E402

REL = "documents/SDD/050_SDD_old.md"
BODY = "".join(f"본문 {i} 줄이다.\n" for i in range(1, 31))
DOC = "---\ntype: sdd\nupdated: 2026-12-11\nstatus: draft\n---\n\n# 옛 줄 시험 설계\n\n" + BODY

# 🔴 물음은 «후보 정규식이 없는» 번호로 둔다 — 등급이 `통과` 로 고정되어 가르기만 잰다.
#    범위 칸의 꼴은 `gen_surface_prompt` 가 내는 것과 같다(`ID  (<범위> 범위)  물음`).
PROMPT = ("Z1  (줄 범위)  줄 하나를 보는 물음 — 설명\n"
          "Z2  (절 범위)  절을 보는 물음 — 설명\n"
          "Z3  (줄 범위)  또 하나의 줄 물음 — 설명\n")


def _line(n: int) -> int:
    """본문 n 째 줄의 파일 줄 번호."""
    return DOC.splitlines().index(f"본문 {n} 줄이다.") + 1


def _repo(tmp: Path) -> Path:
    p = tmp / REL
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(DOC.encode("utf-8"))
    return tmp


def _round(tmp: Path, answer: str, edited: set[int], sweep: bool = False,
           spot_max: int | None = None) -> tuple[list[str], dict]:
    root = _repo(tmp)
    log = tmp / "log.jsonl"
    buf = io.StringIO()
    patches = [mock.patch.object(S, "run_external", lambda *a, **k: (True, answer)),
               mock.patch.object(S, "edited_lines", lambda *a, **k: set(edited)),
               mock.patch.object(S, "build_prompt", lambda *a, **k: PROMPT)]
    if spot_max is not None:
        patches.append(mock.patch.object(S, "SPOT_MAX", spot_max))
    for p in patches:
        p.start()
    try:
        with redirect_stdout(buf):
            S.run_one(root, REL, "echo", 30, False, log=str(log), sweep=sweep)
    finally:
        for p in reversed(patches):
            p.stop()
    rows = [json.loads(x) for x in log.read_text(encoding="utf-8").splitlines()]
    assert len(rows) == 1, rows
    return [l for l in buf.getvalue().splitlines() if l.strip()], rows[0]


def _tag(line: str) -> re.Match:
    m = re.search(r"\[check_surface:round doc=\S+ asked=(\d+) findings=(\d+)(?: old=(\d+))?\]", line)
    assert m, line
    return m


def test_v1_line_scope_splits_inside_and_outside(tmp_path: Path) -> None:
    """V1 — 안이 있으면 안 좌표만으로 지적 · 밖만 있으면 옛 줄."""
    a, b, c = _line(3), _line(20), _line(5)
    answer = (f"ITEM Z1 JUDGE Yes LINES L{a}, L{b}\n"
              f"ITEM Z2 JUDGE No LINES -\n"
              f"ITEM Z3 JUDGE Yes LINES L{c}\n")
    out, row = _round(tmp_path, answer, edited={b})
    m = _tag(out[0])
    assert (m[2], m[3]) == ("1", "2"), out[0]          # 지적은 Z1 하나 · 옛 줄은 a · c 두 줄
    want_old = [MA.rendered("check_surface.old_lines", item="Z1", lines=f"L{a}"),
                MA.rendered("check_surface.old_lines", item="Z3", lines=f"L{c}")]
    assert [l for l in out if l in want_old] == want_old, out
    finding = [l for l in out if re.match(r"\s+\[[^\]]+\]\s+Z\d\b", l) and l not in want_old]
    assert len(finding) == 1 and " Z1" in finding[0], out       # Z3 은 지적 줄이 없다
    # 기록의 좌표는 안쪽만 — 원문은 그대로 싣는다
    v = {x["item"]: x for x in row["verdict"]}
    assert v["Z1"]["lines"] == f"L{b}", v
    assert v["Z3"]["why"] == S.OLD_WHY and v["Z3"]["lines"] == "-", v
    assert row["findings"] == 1
    assert f"L{a}" in row["answer"]


def test_v2_split_uses_the_untruncated_set(tmp_path: Path) -> None:
    """V2 — 프롬프트 줄 목록이 상한에서 잘려도 상한 뒤의 바뀐 줄은 옛 줄이 아니다."""
    edited = {_line(n) for n in range(10, 21)}
    late = _line(20)
    out, row = _round(tmp_path, f"ITEM Z1 JUDGE Yes LINES L{late}\nITEM Z2 JUDGE No LINES -\n"
                                "ITEM Z3 JUDGE No LINES -\n", edited=edited, spot_max=2)
    m = _tag(out[0])
    assert (m[2], m[3]) == ("1", None), out[0]
    assert row["old"] == {}, row


def test_v3_section_scope_and_sweep_are_not_split(tmp_path: Path) -> None:
    """V3 — «절» 범위 물음 · 전수 회차는 바뀐 자리 밖 좌표도 지적이다."""
    far = _line(3)
    answer = f"ITEM Z1 JUDGE No LINES -\nITEM Z2 JUDGE Yes LINES L{far}\nITEM Z3 JUDGE No LINES -\n"
    out, row = _round(tmp_path, answer, edited={_line(20)})
    assert (_tag(out[0])[2], _tag(out[0])[3]) == ("1", None), out[0]

    answer = f"ITEM Z1 JUDGE Yes LINES L{far}\nITEM Z2 JUDGE No LINES -\nITEM Z3 JUDGE No LINES -\n"
    out, row = _round(tmp_path / "sweep", answer, edited={_line(20)}, sweep=True)
    assert (_tag(out[0])[2], _tag(out[0])[3]) == ("1", None), out[0]
    assert "changed" not in row and "old" not in row, row     # 전수 회차는 가르지 않아 키가 없다


def test_v4_old_only_round_is_not_a_finding_for_the_hook(tmp_path: Path) -> None:
    """V4 — 옛 줄만 있는 회차를 hook 의 재진입 판정이 지적으로 읽지 않는다."""
    answer = (f"ITEM Z1 JUDGE Yes LINES L{_line(3)}\nITEM Z2 JUDGE No LINES -\n"
              f"ITEM Z3 JUDGE Yes LINES L{_line(4)}, L{_line(5)}\n")
    out, _ = _round(tmp_path, answer, edited={_line(20)})
    m = _tag(out[0])
    assert (m[2], m[3]) == ("0", "3"), out[0]
    assert not any(H.FINDING.search(l) or H.FINDING_OLD.search(l) for l in out), out


def test_v5_log_keeps_changed_set_and_old_coordinates(tmp_path: Path) -> None:
    """V5 — 기록에 그 회차의 바뀐 줄 집합(접은 꼴)과 물음별 옛 줄 좌표가 남는다."""
    edited = {_line(20), _line(21), _line(22), _line(25)}
    out, row = _round(tmp_path, f"ITEM Z1 JUDGE Yes LINES L{_line(3)}\nITEM Z2 JUDGE No LINES -\n"
                                "ITEM Z3 JUDGE No LINES -\n", edited=edited)
    assert row["changed"] == f"{_line(20)}-{_line(22)},{_line(25)}", row
    assert row["old"] == {"Z1": f"L{_line(3)}"}, row
    assert row["findings"] == 0


def test_v5_message_name_exists_in_both_languages() -> None:
    """V5 — 새 알림 이름이 두 언어 사전에 다 있고 한국어 쪽에 «지적» 낱말이 없다."""
    for lang in ("ko", "en"):
        d = json.loads((REPO / "scripts" / "messages" / f"{lang}.json").read_text(encoding="utf-8"))
        assert "check_surface.old_lines" in d, lang
    ko = json.loads((REPO / "scripts" / "messages" / "ko.json").read_text(encoding="utf-8"))
    assert "지적" not in ko["check_surface.old_lines"]


def test_line_ranges_folds_runs() -> None:
    assert S.line_ranges([5, 3, 4, 9, 11, 10, 20]) == "3-5,9-11,20"
    assert S.line_ranges([]) == ""
