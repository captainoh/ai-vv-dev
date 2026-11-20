# -*- coding: utf-8 -*-
"""표면 검사는 「이 파일」 행을 «좌표 꼴» 일 때만 절 좌표로 쓴다 (`Q-307` · 2026-10-15).

🔴 그 행에는 좌표가 아닌 것도 적힌다 — 진입점은 같은 이름의 행에 설명문을 두고,
   조각 여럿은 좌표 뒤에 « — » 로 설명을 붙인다. 종전에는 값을 그대로 써서
   그 설명이 화면 요약 줄과 프롬프트 「바뀐 자리」 머리의 좌표 자리에 실렸다.

🔴 앞 말을 층 이름으로 좁히지 않는다 — 규격 예시가 `동기화 §1` 이다.
   `§` 뒤가 숫자가 아니어도 받는다 — `SDD §helper` 가 실물이다.

설계: `SDD §3.11.1` «좌표는 꼴을 보고 받는다».
"""
from __future__ import annotations

import io
import re
import sys
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))

import check_surface as S  # noqa: E402

sys.path.insert(0, str(REPO / "tests"))
import message_assert as MA  # noqa: E402

BODY = "".join(f"본문 {i} 줄.\n" for i in range(1, 13))


def _doc(root: Path, rel: str, this_file: str | None) -> str:
    """머리글 표에 「이 파일」 행을 둔 사슬 문서 하나를 심는다."""
    rows = "| **진입점** | [위](../x.md) |\n"
    if this_file is not None:
        rows += f"| **이 파일** | {this_file} |\n"
    text = ("---\ntype: rule_file\nupdated: 2026-10-15\nstatus: draft\n---\n\n"
            "# 조각\n\n<!--tag:head_table-->\n| 항목 | 내용 |\n|------|------|\n"
            + rows + "\n" + BODY)
    p = root / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(text.encode("utf-8"))
    return rel


# ── 꼴 넷 ─────────────────────────────────────────────────────────────
CASES = [
    ("`SDD §2`", "SDD §2"),                                         # 정상
    ("`SDD §3.3` · `§3.4`(hook `H3`)", "SDD §3.3 · §3.4(hook H3)"),  # 여러 절 — 그대로
    ("`SDD §9` — [SR-17] 을 이행한다", "SDD §9"),                     # 꼬리 설명 — 잘린다
    ("`SDD §helper` — 번호를 쓰지 않는다", "SDD §helper"),            # 숫자가 아니어도 받는다
    ("동기화 §1", "동기화 §1"),                                       # 앞 말이 층 이름이 아니다
    ("**진입점이다** — 규칙 본문은 [폴더/](폴더/) 이 갖는다", None),  # 설명문뿐 — 좌표 없음
]


def test_coordinate_shapes(tmp_path: Path) -> None:
    for i, (value, want) in enumerate(CASES):
        rel = _doc(tmp_path, f"documents/SDD/d/{i:02d}.md", value)
        assert S.section_coord(tmp_path, rel) == want, value


def test_real_entry_and_tails(tmp_path: Path) -> None:
    """🔴 2026-10-15 실물 — 진입점은 «없음», 꼬리 설명은 잘린다."""
    sdd = "documents/SDD/020_SDD_rule_monitoring"
    assert S.section_coord(REPO, f"{sdd}.md") is None
    assert S.section_coord(REPO, f"{sdd}/060_helper.md") == "SDD §helper"
    assert S.section_coord(REPO, f"{sdd}/090_tests.md") == "SDD §9"
    for rel in S.chain_docs(REPO):
        c = S.section_coord(REPO, rel)
        assert c is None or " — " not in c, (rel, c)


# ── 값을 쓰는 두 자리 — `run_one` 을 «그대로» 부른다 ───────────────────
def _prompt(root: Path, rel: str) -> str:
    buf = io.StringIO()
    with redirect_stdout(buf):
        S.run_one(root, rel, None, 30, True)          # dry — 프롬프트만 낸다
    return buf.getvalue()


def _screen(root: Path, rel: str) -> str:
    buf = io.StringIO()
    with mock.patch.object(S, "run_external",
                           lambda *a, **k: (True, "ITEM C1 JUDGE Yes LINES L9")):
        with redirect_stdout(buf):
            S.run_one(root, rel, "echo", 30, False)
    return next(l for l in buf.getvalue().splitlines() if "[check_surface:round doc=" in l)


def _round_head(line: str, where: str) -> str:
    """요약 줄의 표지에서 수를 읽어 그 줄이 내야 할 사전 문장을 만든다."""
    m = re.search(r"\[check_surface:round doc=\S+ asked=(\d+) findings=(\d+)\]", line)
    assert m, line
    return MA.rendered("check_surface.round", where=where, asked=int(m[1]), found=int(m[2]))


def test_prompt_head_carries_only_the_coordinate(tmp_path: Path) -> None:
    tail = _doc(tmp_path, "documents/SDD/d/tail.md", "`SDD §9` — [SR-17] 을 이행한다")
    entry = _doc(tmp_path, "documents/SDD/d/entry.md", "**진입점이다** — 본문은 폴더가 갖는다")
    assert "\nSDD §9 — 줄 [" in _prompt(tmp_path, tail)
    p = _prompt(tmp_path, entry)
    assert "## 이번에 바뀐 자리\n\n줄 [" in p and "진입점이다" not in p.split("## 이번에 바뀐 자리")[1]


def test_screen_summary_carries_only_the_coordinate(tmp_path: Path) -> None:
    tail = _doc(tmp_path, "documents/SDD/d/tail.md", "`SDD §9` — [SR-17] 을 이행한다")
    entry = _doc(tmp_path, "documents/SDD/d/entry.md", "**진입점이다** — 본문은 폴더가 갖는다")
    line = _screen(tmp_path, tail)
    assert line.startswith(_round_head(line, f"{tail} (SDD §9)")), line
    line = _screen(tmp_path, entry)
    assert line.startswith(_round_head(line, entry)), line
