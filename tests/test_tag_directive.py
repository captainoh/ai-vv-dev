# -*- coding: utf-8 -*-
"""기계 지시층 `tag:` — 파싱과 두 축의 동작 (체계 §4.3.1 · v8.114).

🔴 «두 축» 을 따로 잰다 — `no_check` 는 검사 축(`check_docs`),
   `fixed` 는 갱신 축(`gen_tags`)이다. 한 시험으로 묶으면 한쪽이 죽어도 안 보인다.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402
import gen_tags as G  # noqa: E402

FM = "---\ntype: reference\nupdated: 2026-08-22\nstatus: draft\n---\n\n# 문서\n\n"
# 🔴 번호는 «어디에도 없는» 것이어야 한다 — 실재하면 1층이 풀어
#    고아 지적이 안 나고 대조군이 반쪽이 된다(v8.174).
BAD = "[[체계 §3.15]<!--r999000999000-->](x.md) 는 규격 밖이다"


# ── 파싱 ─────────────────────────────────────────────────────────────
def test_single_directive() -> None:
    assert C.directives("글 <!--tag:fixed-->") == {"fixed"}


def test_two_directives_in_one_token() -> None:
    assert C.directives("글 <!--tag:no_check,fixed-->") == {"no_check", "fixed"}


def test_old_name_is_retracted() -> None:
    """옛 이름 `skip` 은 회수됐다 — 별명으로 풀리지 않는다(Q-201)."""
    assert C.directives("글 <!--tag:skip-->") == {"skip"}
    assert G.directives("글 <!--tag:skip-->") == {"skip"}


def test_no_directive_is_empty() -> None:
    assert C.directives("표시가 없는 줄") == set()
    # 🔴 공백이 든 것은 지시가 아니다 — 정규형이 공백을 받지 않는다
    assert C.directives("글 <!--tag: fixed-->") == set()


# ── 적용 «범위» ──────────────────────────────────────────────────────
# 🔴 판정 순서가 규칙이다 (체계 §4.3.1 · Q-104) — 줄 끝 · 칸 끝 · 인접 · 미정의.
#    앞의 둘이 «우선순위 최상» 이라 인접보다 먼저 본다.
#    None = 줄 전체 · [] = 안 걸림 · [(a,b)…] = 그 구간만.
LINE_END = "본문 [별명](x.md) 가 있다  <!--tag:no_check,fixed-->"
CELL_END = "| 칸 | [별명](x.md)<!--tag:no_check,fixed--> |"
ADJACENT = "앞 [별명](x.md)<!--tag:no_check,fixed--> 뒤에 글이 이어진다"
UNDEFINED = "앞 04a_checks.md §4.6<!--tag:no_check,fixed--> · 뒤에 더 있다"


def test_scope_line_end_is_whole_line() -> None:
    for M in (C, G):
        assert M.directive_spans(LINE_END, "no_check") is None


def test_scope_cell_end_is_whole_line() -> None:
    """표에서는 닫는 파이프가 뒤에 와 «줄 맨끝» 이 될 수 없다 — 칸 끝이 같은 자리다."""
    for M in (C, G):
        assert M.directive_spans(CELL_END, "no_check") is None


def test_scope_adjacent_is_that_token_only() -> None:
    for M in (C, G):
        sp = M.directive_spans(ADJACENT, "no_check")
        assert sp is not None and len(sp) == 1
        a, b = sp[0]
        assert ADJACENT[a:b] == "[별명](x.md)"


def test_scope_cell_end_beats_adjacent() -> None:
    """🔴 «우선순위 최상» — 링크에 붙어 있어도 칸 끝이면 줄 전체다."""
    for M in (C, G):
        assert M.directive_spans(CELL_END, "no_check") is None


def test_scope_undefined_falls_back_to_whole_line() -> None:
    """미정의는 «줄 전체» 로 받는다 — 역호환이 먼저다."""
    for M in (C, G):
        assert M.directive_spans(UNDEFINED, "no_check") is None


def test_scope_inside_backtick_is_whole_line() -> None:
    """백틱 «안» 은 인용이지 부착이 아니다 — 줄 전체로 받는다.

    🔴 이 형태가 시험 표본에 없어 첫 구현이 역호환을 깼다(2026-09-03 실사고 3건).
       종전 `directives()` 도 백틱을 안 보아 그 줄을 통째로 건너뛰었다.
    """
    quoted = "예시: `[별명](경로)<!--tag:fixed-->` 를 쓰면 검사까지 꺼졌다"
    for M in (C, G):
        assert M.directive_spans(quoted, "fixed") is None


def test_scope_absent_directive_is_empty_list() -> None:
    for M in (C, G):
        assert M.directive_spans("표시가 없는 줄", "no_check") == []


def test_scope_other_word_is_empty_list() -> None:
    """그 낱말이 안 걸린 줄은 «빈 목록» 이다 — None(줄 전체)과 다르다."""
    for M in (C, G):
        assert M.directive_spans("글 <!--tag:fixed-->", "no_check") == []


def test_scope_backward_compatible_on_live_shapes() -> None:
    """🔴 지금 저장소에 있는 스무 줄의 «모양» 이 전부 줄 전체로 남는다 (Q-104).

    구간 한정 경로는 실물이 0건이라 «안 도는 길» 이다 — 이 시험이 그 자리를 지킨다.
    """
    live = [LINE_END, CELL_END, UNDEFINED,
            "> **조율표는 [계획서 §4](work_plan.md) 가 갖는다**  <!--tag:no_check,fixed-->",
            "| **변경 대상** | 04a_checks.md §2<!--tag:no_check,fixed--> |"]
    for M in (C, G):
        for line in live:
            assert M.directive_spans(line, "no_check") is None, line


# ── 검사 축 ──────────────────────────────────────────────────────────
# 🔴 «목적지» 에 닻이 있어야 판정이 선다 (체계 §4.3.1 · v8.122).
#    링크 판정 축이 목적지로 바뀌어, 닻 없는 목적지는 규격상 «바닥» 이라 조용하다.
TARGET = ("---\ntype: reference\nupdated: 2026-08-23\n"
          "status: draft\ntag: t770415503388\n---\n\n# 목적지\n")


def _codes(tmp: Path, body: str) -> list:
    docs = tmp / "documents"
    docs.mkdir(parents=True, exist_ok=True)
    (docs / "a.md").write_bytes((FM + body).encode("utf-8"))
    (docs / "b.md").write_bytes(TARGET.encode("utf-8"))
    (docs / "Tag_external.md").write_bytes(b"")   # 캐시가 있을 때의 판정을 잰다(Q-373 — 없으면 보류)
    return C.check_tags(tmp, docs)


def test_no_check_silences_everything(tmp_path: Path) -> None:
    """형태 판정까지 끈다 — 첫 사용처가 「일부러 틀린 예」다."""
    assert _codes(tmp_path, f"{BAD}  <!--tag:no_check-->\n") == []


def test_without_directive_it_still_fires(tmp_path: Path) -> None:
    """대조군 — 표시가 없으면 그대로 잡혀야 한다."""
    out = _codes(tmp_path, BAD + "\n")
    assert len(out) >= 2
    assert any(f.name == "D15.tag_in_link_text" for f in out)
    assert any(f.name == "D37.unresolved_ref" for f in out)


def test_fixed_alone_does_not_silence_checks(tmp_path: Path) -> None:
    """축이 다르다 — `fixed` 는 «갱신» 만 끈다."""
    assert _codes(tmp_path, f"{BAD}  <!--tag:fixed-->\n") != []


# ── 갱신 축 ──────────────────────────────────────────────────────────
def test_fixed_blocks_sync(tmp_path: Path) -> None:
    """`fixed` 가 달린 줄은 `--sync-refs` 가 손대지 않는다 — 대조군과 함께 잰다.

    🔴 닻은 `documentation_system/` 에 둔다 — 「체계 §」 접두가 그 자리를 가리킨다.
    """
    docs = tmp_path / "documents"
    (docs / "documentation_system").mkdir(parents=True)
    (docs / "documentation_system" / "03b.md").write_bytes(
        "## 9.9 새 이름 [체계 §9.9]<!--t478213905566-->\n".encode("utf-8"))
    (docs / "a.md").write_bytes(
        ("체계 §1.1[구성]<!--r478213905566--> 다  <!--tag:fixed-->\n\n"
         "체계 §1.1[구성]<!--r478213905566--> 다\n").encode("utf-8"))
    gen = Path(__file__).resolve().parent.parent / "scripts" / "gen_tags.py"
    subprocess.run([sys.executable, str(gen), "--root", str(tmp_path), "--sync-refs"],
                   capture_output=True, text=True, encoding="utf-8")
    got = (docs / "a.md").read_text(encoding="utf-8").split("\n")
    marked = [ln for ln in got if "tag:fixed" in ln]
    plain = [ln for ln in got if "<!--r" in ln and "tag:fixed" not in ln]
    assert marked and "§1.1" in marked[0]    # 표시가 달린 줄은 그대로다
    assert plain and "[체계 §9.9]" in plain[0], plain   # 대조군이 따라왔다


# ── 인접 부착 — 표기는 되나 «범위» 는 줄이다 ────────────────────────
LINK = "[체계 §4.1](b.md)"


def test_fixed_next_to_a_link_does_not_silence_checks(tmp_path: Path) -> None:
    """🔴 `fixed` 는 «갱신» 축이다 — 링크 뒤에 붙여도 검사는 그대로 받는다.

    종전 `LINK_ONLY` 는 `(?!<!--)` 로 재어 «기계 지시» 까지 열쇠로 셌다.
    그러면 `fixed` 하나가 검사를 끄게 되어 규격(체계 §4.3.1 · v8.114)과 어긋난다.
    """
    out = _codes(tmp_path, f"{LINK}<!--tag:fixed--> 아래 신설\n")
    assert any(f.name == "D15.md_link_without_key" for f in out)


def test_no_check_next_to_a_link_is_quiet(tmp_path: Path) -> None:
    assert _codes(tmp_path, f"{LINK}<!--tag:no_check--> 아래 신설\n") == []


def test_a_real_key_next_to_a_link_is_quiet(tmp_path: Path) -> None:
    """대조군 — 진짜 열쇠는 그대로 통과해야 한다."""
    body = ("## 절 [구성]<!--t478213905566-->\n\n"
            "[체계 §4.1](04_format.md)<!--r478213905566--> 아래\n")
    assert [f for f in _codes(tmp_path, body) if f.name == "D15.md_link_without_key"] == []


# ── 인접 가림은 «원문» 을 지킨다 — 같은 줄의 다른 편집이 가린 구간을 공백으로 덮지 않는다 ──
#    🔴 2026-10-26 실측: 가린 줄에 편집을 넣고 그 줄을 그대로 써서 인접 링크가 공백이 됐다.
#       비밀 참조도 같은 가림을 지나므로 같은 꼴로 사라진다(gen_tags Phase 52 · DD-TT-13).
GEN = Path(__file__).resolve().parent.parent / "scripts" / "gen_tags.py"


def _gen(root: Path, *args: str) -> None:
    subprocess.run([sys.executable, "-X", "utf8", str(GEN), "--root", str(root), *args],
                   capture_output=True, text=True, encoding="utf-8")


def test_fixed_adjacent_link_survives_sync_on_the_same_line(tmp_path: Path) -> None:
    docs = tmp_path / "documents"
    (docs / "documentation_system").mkdir(parents=True)
    (docs / "documentation_system" / "03b.md").write_bytes(
        "## 9.9 새 이름 [체계 §9.9]<!--t478213905566-->\n".encode("utf-8"))
    (docs / "a.md").write_bytes(
        "앞 [구성](x.md)<!--tag:fixed--> 뒤 체계 §1.1[구성]<!--r478213905566--> 끝\n".encode("utf-8"))
    _gen(tmp_path, "--sync-refs")
    got = (docs / "a.md").read_text(encoding="utf-8")
    assert "앞 [구성](x.md)<!--tag:fixed-->" in got, got   # 가린 구간은 그대로다
    assert "[체계 §9.9]<!--r478213905566-->" in got, got     # 대조군 — 같은 줄의 편집은 들어갔다


def test_no_check_adjacent_link_survives_convert_on_the_same_line(tmp_path: Path) -> None:
    docs = tmp_path / "documents"
    docs.mkdir()
    (docs / "b.md").write_bytes(
        "---\ntype: reference\nupdated: 2026-10-26\nstatus: draft\ntag: t478213905566\n---\n\n# b\n"
        .encode("utf-8"))
    (docs / "a.md").write_bytes(
        "앞 [예시](c.md)<!--tag:no_check--> 뒤 [b](b.md) 끝\n".encode("utf-8"))
    _gen(tmp_path, "--convert-links")
    got = (docs / "a.md").read_text(encoding="utf-8")
    assert "앞 [예시](c.md)<!--tag:no_check-->" in got, got
    assert "[b](b.md)<!--r478213905566-->" in got, got
