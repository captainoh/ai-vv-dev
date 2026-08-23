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
BAD = "[[체계 §3.15]<!--r684398677296-->](x.md) 는 규격 밖이다"


# ── 파싱 ─────────────────────────────────────────────────────────────
def test_single_directive() -> None:
    assert C.directives("글 <!--tag:fixed-->") == {"fixed"}


def test_two_directives_in_one_token() -> None:
    assert C.directives("글 <!--tag:no_check,fixed-->") == {"no_check", "fixed"}


def test_old_name_expands_to_both() -> None:
    """옛 이름은 «회수하지 않는다» — 두 지시로 풀린다."""
    assert C.directives("글 <!--tag:skip-->") == {"no_check", "fixed"}
    assert G.directives("글 <!--tag:skip-->") == {"no_check", "fixed"}


def test_no_directive_is_empty() -> None:
    assert C.directives("표시가 없는 줄") == set()
    # 🔴 공백이 든 것은 지시가 아니다 — 정규형이 공백을 받지 않는다
    assert C.directives("글 <!--tag: fixed-->") == set()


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
    return C.check_tags(tmp, docs)


def test_no_check_silences_everything(tmp_path: Path) -> None:
    """형태 판정까지 끈다 — 첫 사용처가 「일부러 틀린 예」다."""
    assert _codes(tmp_path, f"{BAD}  <!--tag:no_check-->\n") == []


def test_without_directive_it_still_fires(tmp_path: Path) -> None:
    """대조군 — 표시가 없으면 그대로 잡혀야 한다."""
    out = _codes(tmp_path, BAD + "\n")
    assert len(out) >= 2
    assert any("표시 글자" in f.message for f in out)
    assert any("닻이 없다" in f.message for f in out)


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
    assert any("목적지가" in f.message for f in out)


def test_no_check_next_to_a_link_is_quiet(tmp_path: Path) -> None:
    assert _codes(tmp_path, f"{LINK}<!--tag:no_check--> 아래 신설\n") == []


def test_a_real_key_next_to_a_link_is_quiet(tmp_path: Path) -> None:
    """대조군 — 진짜 열쇠는 그대로 통과해야 한다."""
    body = ("## 절 [구성]<!--t478213905566-->\n\n"
            "[체계 §4.1](04_format.md)<!--r478213905566--> 아래\n")
    assert [f for f in _codes(tmp_path, body) if "열쇠 없이" in f.message] == []
