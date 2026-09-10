# -*- coding: utf-8 -*-
"""`--print-config` — 실효 설정을 «자리·출처» 와 함께 찍는다 (SR-72 · SDD §5.3 · DD-RM-20).

이 시험이 지키는 것은 넷이다.

  · 세 단(**인자 · 설정 파일 · 코드 기본값**)이 출처 열에서 «갈리는가»
  · 설정 파일의 **자리와 유무**가 함께 나오는가 — 없으면 「없음」이라고 적는가
  · 키가 **전수** 나오는가 — 하나 빠지면 그 값은 조정할 수 있는 줄 모른다
    (🔴 **개수를 적지 않는다** — 열쇠가 늘 때마다 낡는다 · 작업 원칙 WP-21)
  · 🔴 **디스크에 아무것도 쓰지 않는가** — 이것이 통합안을 버린 자리다(SDD §5.3)

🔴 마지막 하나가 이 기능의 «경계» 다. 값을 파일로 심으면 그 저장소가 심은 날 값에
   고정되어 코드 기본값이 바뀌어도 따라오지 않는다(작업 원칙 WP-21).
"""
from __future__ import annotations

import io
import json
import re
import sys
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402

# 🔴 손으로 «적지 않는다» (2026-09-07 · Phase 204) — 오라클을 따로 적으면
#    코드와 «같은 자리에서 함께» 낡는다. 실제로 열쇠 둘(`task_stale_days` ·
#    `doc_system_version`)이 빠진 채 이 파일의 시험 열다섯이 «전부 통과» 했다.
#    이제 출력과 시험이 «한 목록» 을 본다.
KEYS = C.config_keys()

NO_CLI = {"bold_per10": None, "overflow_pct": None, "table_cols": None, "min_lines": None}


def _run(root: Path, cli: dict | None = None) -> str:
    buf = io.StringIO()
    with redirect_stdout(buf):
        rc = C.print_config(root, dict(cli or NO_CLI))
    assert rc == 0
    return buf.getvalue()


def _row(out: str, key: str) -> tuple[str, str]:
    """그 키 줄을 «값 · 출처» 로 가른다.

    🔴 `split()` 으로 «마지막 칸» 을 집지 않는다 — 출처가 「코드 기본값」처럼
       공백을 품어 「기본값」만 잡힌다(이 시험이 처음에 그렇게 틀렸다).
       칸은 두 칸 이상의 공백으로 갈린다.
    """
    for line in out.splitlines():
        if line.startswith("  " + key):
            cells = re.split(r"\s{2,}", line.strip())
            assert len(cells) == 3, f"칸이 셋이 아니다: {cells}"
            return cells[1], cells[2]
    raise AssertionError(f"{key} 줄이 없다")


def _origin(out: str, key: str) -> str:
    return _row(out, key)[1]


def _cfg(root: Path, data: dict) -> None:
    (root / C.CONFIG_NAME).write_bytes(
        json.dumps(data, ensure_ascii=False).encode("utf-8"))


# ── 자리와 유무 ──────────────────────────────────────────────────

def test_파일이_없으면_없음이라고_적는다(tmp_path: Path) -> None:
    out = _run(tmp_path)
    assert str(tmp_path / C.CONFIG_NAME) in out, "자리가 안 나온다"
    assert "없음" in out
    assert "오류가 아니다" in out, "없는 것을 결함으로 읽히게 두지 않는다"


def test_파일이_있으면_있음이라고_적는다(tmp_path: Path) -> None:
    _cfg(tmp_path, {"table_cols": 4})
    out = _run(tmp_path)
    assert str(tmp_path / C.CONFIG_NAME) in out
    assert "상태  있음" in out


# ── 출처 세 단 ───────────────────────────────────────────────────

def test_기본값만이면_전부_코드_기본값이다(tmp_path: Path) -> None:
    # 🔴 «상태» 축 하나만 갈린다 (2026-09-07 · Phase 204) — 기본값이 아예 없어
    #    「모름」이다. 「코드 기본값」이라 적으면 안 둔 저장소가 맞춰진 것처럼 보인다.
    out = _run(tmp_path)
    bad = [k for k in KEYS
           if k != C.EDITION_KEY and _origin(out, k) != C.ORIGIN_DEFAULT]
    assert not bad, f"기본값이 아닌 열쇠: {bad}"
    assert _origin(out, C.EDITION_KEY) == C.ORIGIN_ABSENT


def test_파일이_준_키만_출처가_갈린다(tmp_path: Path) -> None:
    _cfg(tmp_path, {"table_cols": 4, "anchor_home": "docs"})
    out = _run(tmp_path)
    assert _origin(out, "table_cols") == C.ORIGIN_FILE
    assert _origin(out, "anchor_home") == C.ORIGIN_FILE
    # 🔴 «주지 않은» 키까지 파일 출처가 되면 그 화면은 거짓말이 된다
    assert _origin(out, "bold_per10") == C.ORIGIN_DEFAULT
    assert _origin(out, "anchor_extra") == C.ORIGIN_DEFAULT


def test_인자가_파일을_이긴다(tmp_path: Path) -> None:
    _cfg(tmp_path, {"table_cols": 4})
    val, origin = _row(_run(tmp_path, {**NO_CLI, "table_cols": 9}), "table_cols")
    assert origin == C.ORIGIN_CLI
    assert val == "9", "인자가 이겼는데 파일 값이 찍혔다"


def test_값도_실제로_병합된_것이_나온다(tmp_path: Path) -> None:
    _cfg(tmp_path, {"table_cols": 4})
    assert _row(_run(tmp_path), "table_cols") == ("4", C.ORIGIN_FILE)


# ── 전수 ─────────────────────────────────────────────────────────

def test_키가_전수_나온다(tmp_path: Path) -> None:
    out = _run(tmp_path)
    missing = [k for k in KEYS if f"  {k}" not in out]
    assert not missing, f"빠진 키: {missing}"


def test_origin_은_값_필드가_아니다(tmp_path: Path) -> None:
    """설정 파일이 `origin` 이라는 이름을 주더라도 값으로 받지 않는다."""
    assert "origin" not in C.Thresholds.value_fields()
    _cfg(tmp_path, {"origin": {"table_cols": "거짓"}})
    assert _origin(_run(tmp_path), "table_cols") == C.ORIGIN_DEFAULT


# ── 🔴 경계 — 쓰지 않는다 ────────────────────────────────────────

def test_디스크에_아무것도_쓰지_않는다(tmp_path: Path) -> None:
    before = sorted(p.name for p in tmp_path.iterdir())
    _run(tmp_path)
    assert sorted(p.name for p in tmp_path.iterdir()) == before


def test_있는_설정을_고치지_않는다(tmp_path: Path) -> None:
    _cfg(tmp_path, {"table_cols": 4})
    raw = (tmp_path / C.CONFIG_NAME).read_bytes()
    _run(tmp_path)
    assert (tmp_path / C.CONFIG_NAME).read_bytes() == raw


# ── 깨진 설정 ────────────────────────────────────────────────────

def test_깨진_설정에도_돈다(tmp_path: Path) -> None:
    (tmp_path / C.CONFIG_NAME).write_bytes("{ 이건 JSON 이 아니다".encode("utf-8"))
    out = _run(tmp_path)
    assert "상태  있음" in out, "파일은 실재하므로 «있음» 이다"
    assert _origin(out, "table_cols") == C.ORIGIN_DEFAULT, "못 읽었으면 기본값으로 떨어진다"


# ── «저장소 사실» 축 (2026-09-02 · SR-75·SR-77) ──────────────────
#
# 🔴 임계값과 «성격이 다르다» — 저쪽은 안 두면 기본값이 맞고 이쪽은 «틀린다».
#    그래서 「대개 두지 않는다」가 이 셋에는 통하지 않는다.

def test_저장소_사실_셋도_출처가_갈린다(tmp_path: Path) -> None:
    facts = {"src_dirs": ["app"],
             "ref_marks": {"검사 코드": ["기능"]},
             "section_marks": ["conti_editor_design"]}
    for key, val in facts.items():
        with_file = tmp_path / key
        with_file.mkdir()
        _cfg(with_file, {key: val})
        assert _origin(_run(with_file), key) == C.ORIGIN_FILE, key
        assert _origin(_run(tmp_path), key) == C.ORIGIN_DEFAULT, key


def test_안_두면_기본값이_보인다(tmp_path: Path) -> None:
    # 🔴 «(없다)» 와 «기본값이 있다» 를 가른다 — src_dirs 만 실물 기본값을 갖는다
    out = _run(tmp_path)
    assert _row(out, "src_dirs")[0] == " · ".join(C.SRC_DIRS_DEFAULT)
    assert _row(out, "ref_marks")[0] == "(없다)"
    assert _row(out, "section_marks")[0] == "(없다)"


def test_ref_marks_는_계열과_낱말_수로_줄인다(tmp_path: Path) -> None:
    # 🔴 낱말을 다 펴면 한 줄이 안 된다 — 무엇을 넓혔나와 몇 낱말인가만 낸다
    _cfg(tmp_path, {"ref_marks": {"검사 코드": ["기능", "잠금"], "hook": ["훅"]}})
    val = _row(_run(tmp_path), "ref_marks")[0]
    assert "검사 코드(2)" in val and "hook(1)" in val


def test_긴_값이_출처_열을_밀지_않는다(tmp_path: Path) -> None:
    """🔴 이것이 이 축을 넣을 때의 «경계» 다 — 고정폭이면 출처가 행마다 어긋난다.

    출처 열이 «갈리는지» 를 눈으로 읽는 것이 SR-72 의 값어치인데,
    긴 목록 한 줄이 그 열을 밀면 표가 아니라 나열이 된다.
    """
    _cfg(tmp_path, {"section_marks": ["a" * 40]})
    out = _run(tmp_path)
    def _at(key: str) -> int:
        for ln in out.splitlines():
            if ln.startswith("  " + key):
                return C.display_width(ln[:ln.rindex(_row(out, key)[1])])
        raise AssertionError(key)
    assert _at("table_cols") == _at("section_marks"), "출처 열이 행마다 다른 자리에 있다"


# ── 🔴 «상태» 축 — 기본값이 아예 없다 (2026-09-07 · Phase 204) ──────────

def test_상태_열쇠는_기본값이_없다(tmp_path: Path) -> None:
    """안 두면 «모름» 이다 — 「코드 기본값」이라 적으면 맞춰진 것처럼 보인다."""
    assert _origin(_run(tmp_path), C.EDITION_KEY) == C.ORIGIN_ABSENT
    _cfg(tmp_path, {C.EDITION_KEY: "v8.190"})
    assert _row(_run(tmp_path), C.EDITION_KEY) == ("v8.190", C.ORIGIN_FILE)


def test_열쇠_목록을_손으로_적지_않는다() -> None:
    """출력과 시험이 «한 목록» 을 본다 — 따로 적으면 함께 낡는다."""
    keys = C.config_keys()
    assert set(C.Thresholds.value_fields()) <= set(keys)
    assert "task_stale_days" in keys, "임계값 축이 «전수» 가 아니다"
    assert C.EDITION_KEY in keys, "«상태» 축이 빠졌다"


# ── 🔴 «2단» 열쇠 — 나머지와 읽는 법이 다르다 (2026-09-10 · SR-72) ────────

def test_2단_열쇠도_전수에_든다(tmp_path: Path) -> None:
    """🔴 본 시험 — 코드가 «읽는» 열쇠인데 화면에 없으면 «전수» 가 아니다.

    `names.abbr` 은 `abbr_names()` 가 실제로 읽는데 2026-09-10 까지
    `config_keys()` 에 없어 `--print-config` 에 안 나왔다. 조정할 수 있는 값이
    보이지 않으면 사람은 그 손잡이가 «없다» 고 읽는다.
    """
    assert C.ABBR_KEY in C.config_keys(), "«2단» 축이 빠졌다"
    assert _origin(_run(tmp_path), C.ABBR_KEY) == C.ORIGIN_DEFAULT


def test_2단_열쇠의_출처가_갈린다(tmp_path: Path) -> None:
    """바깥 열쇠(`names`)가 아니라 «안쪽»(`abbr`)이 있어야 파일 출처다."""
    _cfg(tmp_path, {"names": {"abbr": ["OCD", "SyRS"]}})
    val, org = _row(_run(tmp_path), C.ABBR_KEY)
    assert org == C.ORIGIN_FILE
    assert "OCD" in val and "SyRS" in val


def test_바깥_열쇠만_있으면_기본값이다(tmp_path: Path) -> None:
    """🔴 `names` 만 두고 `abbr` 을 안 두면 «안 적은 것» 이다 — 빈칸과 가른다."""
    _cfg(tmp_path, {"names": {}})
    assert _origin(_run(tmp_path), C.ABBR_KEY) == C.ORIGIN_DEFAULT
