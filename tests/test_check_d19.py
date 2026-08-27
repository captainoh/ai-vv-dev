# -*- coding: utf-8 -*-
"""`검사 D19` — 설계 항목 «범위» 표기가 낡았나 (예정 109).

🔴 «심은 결함» 으로 잰다. 걸리는 것만큼 **안 걸리는 것**이 중요하다 —
   이 검사의 존폐를 가른 것이 오탐이었기 때문이다.
   실측(2026-08-23): 범위 표기 35건 중 고칠 수 있는 것은 **4건**이고
   나머지 31건은 그때의 사실이다(박제 28 · 갱신형의 변경이력 3).
   박제를 안 빼면 잘못 잡는 것이 22 대 2 로 많아진다.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402

SDD = ("---\ntype: sdd\nupdated: 2026-08-23\nstatus: draft\n---\n\n"
       "# 설계\n\n## 첫째 (DD-XX-01)\n\n## 둘째 (DD-XX-02)\n\n## 셋째 (DD-XX-03)\n\n")


def _run(tmp: Path, body: str, kind: str = "reference") -> list[C.Finding]:
    """`DD-XX-01`~`03` 이 실재하는 저장소를 만들고, 다른 문서에 `body` 를 둔다."""
    docs = tmp / "documents"
    (docs / "SDD").mkdir(parents=True, exist_ok=True)
    (docs / "SDD" / "d.md").write_bytes(SDD.encode("utf-8"))
    fm = f"---\ntype: {kind}\nupdated: 2026-08-23\nstatus: draft\n---\n\n# 문서\n\n"
    (docs / "other.md").write_bytes((fm + body).encode("utf-8"))
    return C.check_design_ranges(tmp, docs)


def test_current_range_is_quiet(tmp_path: Path) -> None:
    """대조군 — 끝 번호가 맞으면 조용하다."""
    assert _run(tmp_path, "상위는 `DD-XX-01`~`03` 이다.\n") == []


def test_stale_range_is_caught(tmp_path: Path) -> None:
    out = _run(tmp_path, "상위는 `DD-XX-01`~`02` 이다.\n")
    assert len(out) == 1 and out[0].code == "D19"


def test_backtick_free_form_is_caught(tmp_path: Path) -> None:
    """백틱 없는 형태도 같은 표기다."""
    out = _run(tmp_path, "상위는 DD-XX-01~02 이다.\n")
    assert len(out) == 1


def test_repeated_prefix_form_is_caught(tmp_path: Path) -> None:
    """`DD-XX-01`~`DD-XX-02` 처럼 접두를 되풀이한 형태."""
    out = _run(tmp_path, "상위는 `DD-XX-01`~`DD-XX-02` 이다.\n")
    assert len(out) == 1


def test_single_reference_is_quiet(tmp_path: Path) -> None:
    """🔴 개별 참조는 대상이 아니다 — 항목이 늘어도 안 낡는다."""
    assert _run(tmp_path, "상위는 `DD-XX-02` 하나다.\n") == []


def test_frozen_doc_is_quiet(tmp_path: Path) -> None:
    """🔴 박제의 낡은 범위는 «그때의 사실» 이다 — 이것이 오탐의 본체였다."""
    assert _run(tmp_path, "그때는 `DD-XX-01`~`02` 였다.\n", kind="walkthrough") == []


def test_changelog_region_is_quiet(tmp_path: Path) -> None:
    """🔴 갱신형 문서라도 «변경이력 구역» 아래는 역사 서술이다."""
    body = "본문은 `DD-XX-01`~`03` 이다.\n\n## 변경이력\n\n- 그때는 `DD-XX-01`~`02` 였다.\n"
    assert _run(tmp_path, body) == []


def test_code_fence_is_quiet(tmp_path: Path) -> None:
    """펜스 안은 예시다."""
    body = "```\n`DD-XX-01`~`02`\n```\n"
    assert _run(tmp_path, body) == []


def test_no_ids_repo_is_quiet(tmp_path: Path) -> None:
    """ID 를 아직 안 쓰는 저장소에서는 조용하다 — 도입 전은 결함이 아니다."""
    docs = tmp_path / "documents"
    docs.mkdir(parents=True, exist_ok=True)
    fm = "---\ntype: reference\nupdated: 2026-08-23\nstatus: draft\n---\n\n# 문서\n\n"
    (docs / "a.md").write_bytes((fm + "`DD-XX-01`~`09`\n").encode("utf-8"))
    assert C.check_design_ranges(tmp_path, docs) == []


def test_d19_is_registered(tmp_path: Path) -> None:
    """🔴 `검사 D3` 가 재는 것 — 코드가 전수 목록에 있어야 한다."""
    assert "D19" in C.CODE_ORDER and "D19" in C.CODE_DESC

def test_keyed_link_range_is_caught(tmp_path: Path) -> None:
    """🔴 열쇠 붙은 링크 형태 (2026-08-27 · `Q-144`).

    `[DD-XX-01]<!--r…-->~[DD-XX-02]<!--r…-->` 는 대괄호와 Tag 주석이 사이에 껴
    종전 정규식이 **통째로 못 봤다.** 그 사이 실물이 14 → 19 가 되도록 조용했다.
    """
    body = "상위는 [DD-XX-01]<!--r111111111111-->~[DD-XX-02]<!--r222222222222--> 다.\n"
    out = _run(tmp_path, body)
    assert len(out) == 1 and out[0].code == "D19", "열쇠 형태를 못 봤다"
    assert "02" in out[0].message


def test_keyed_link_current_range_is_quiet(tmp_path: Path) -> None:
    """대조군 — 열쇠가 붙어도 끝 번호가 맞으면 조용하다."""
    body = "상위는 [DD-XX-01]<!--r111111111111-->~[DD-XX-03]<!--r333333333333--> 다.\n"
    assert _run(tmp_path, body) == []
