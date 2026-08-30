# -*- coding: utf-8 -*-
"""`검사 D28` — 층 전용 검사 코드가 그 층의 skill 에 있나 (체계 v8.146).

🔴 `검사 D3` 와 «축이 다르다» — 저쪽은 **전수 목록**, 이쪽은 **선별 목록**이다.
   전수를 요구하면 층별 표가 28행이 되어 못 쓴다.

🔴 `FULL` 은 «파생» 이다 — 손으로 적지 않는다 (`Q-164` · 2026-08-30).
   종전에는 실물 skill 의 사본이라 코드가 늘 때마다 함께 낡았다 —
   `D31`(2026-08-29) · `D12`(2026-08-30) 두 번 다 여기가 먼저 깨졌다.
   🔴 **파생은 «동어반복» 을 부른다** — 재는 쪽과 재이는 쪽이 같은 근거를 쓴다.
      그래서 아래 「파생 그 자체」 묶음이 지도가 비거나 규격이 무너진 것을 따로 잡는다.

함께 재는 것
  · 계열 지도(`_code_types`)의 **완전성**
  · 🔴 **출력 경로** — `report()` 를 타는 시험. `CODE_DESC` 누락을 잡는다
"""
from __future__ import annotations

import io
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402

HEAD = """---
name: doc-x
---

# doc-x

## 9. 끝내기 전 — 자기검사

| 검사 | 무엇 |
|:--:|---|
"""
TAIL = "\n## 10. 다음\n\n끝.\n"


def _skill(tmp: Path, name: str, codes: list[str]) -> None:
    d = tmp / "skills" / name
    d.mkdir(parents=True, exist_ok=True)
    rows = "".join(f"| `{c}` | 무엇 |\n" for c in codes)
    (d / "SKILL.md").write_bytes((HEAD + rows + TAIL).encode("utf-8"))


def _full(layer: frozenset) -> list[str]:
    """그 층에 «걸리는» 코드 — `check_layer_codes` 의 `need` 와 같은 근거다.

    🔴 손으로 적지 않는다 — 계열이 늘 때마다 낡았다(`Q-164`).
    """
    types = C._code_types()
    return sorted(c for c in C.CODE_ORDER if types.get(c) and types[c] & layer)


FULL = {label: _full(layer) for _, label, layer in C.LAYER_SKILLS}


def _build(tmp: Path, over: dict | None = None) -> None:
    for name, codes in FULL.items():
        _skill(tmp, name, (over or {}).get(name, codes))


def _codes(tmp: Path) -> list[str]:
    return [f.code for f in C.check_layer_codes(tmp)]


def _msgs(tmp: Path) -> str:
    return " / ".join(f.message for f in C.check_layer_codes(tmp))


def test_층_전용을_다_담으면_조용하다(tmp_path: Path) -> None:
    _build(tmp_path)
    assert _codes(tmp_path) == []


def test_층_전용이_빠지면_잡는다(tmp_path: Path) -> None:
    _build(tmp_path, {"doc-ocd": [c for c in FULL["doc-ocd"] if c != "D26"]})
    assert _codes(tmp_path) == ["D28"]
    assert "D26" in _msgs(tmp_path)


def test_보편_코드는_요구하지_않는다(tmp_path: Path) -> None:
    """🔴 이 규격의 전부다 — 25종을 요구하면 층별 표가 28행이 된다(2026-08-27 스냅샷) — 못 쓴다."""
    _build(tmp_path)
    assert "W5" not in _msgs(tmp_path)
    assert "R1" not in _msgs(tmp_path)
    assert "D15" not in _msgs(tmp_path)


def test_안_걸리는_코드를_적어도_금지하지_않는다(tmp_path: Path) -> None:
    """요구만 하고 금지하지 않는다 — `doc-sdd` 가 `D13` 을 적는 것처럼."""
    _build(tmp_path, {"doc-sdd": FULL["doc-sdd"] + ["D13", "D26", "W5"]})
    assert _codes(tmp_path) == []


def test_파일이_없으면_조용하다(tmp_path: Path) -> None:
    """이 검사기는 다른 저장소에도 배포된다 — 그쪽에 skill 이 없다(`D3` 와 같다)."""
    assert C.check_layer_codes(tmp_path) == []


def test_자기검사_절이_없으면_잡는다(tmp_path: Path) -> None:
    _build(tmp_path)
    p = tmp_path / "skills" / "doc-ocd" / "SKILL.md"
    p.write_bytes("# doc-ocd\n\n## 1. 무엇\n\n없다.\n".encode("utf-8"))
    assert _codes(tmp_path) == ["D28"]
    assert "자기검사" in _msgs(tmp_path)


def test_한_칸에_둘을_적어도_읽는다(tmp_path: Path) -> None:
    """실물이 한 칸에 코드 둘을 적는다 — 첫 칸에서 둘 다 거둔다."""
    d = tmp_path / "skills" / "doc-impl"
    d.mkdir(parents=True)
    codes = FULL["doc-impl"]
    pairs = [codes[k:k + 2] for k in range(0, len(codes), 2)]
    rows = "".join("| " + "·".join(f"`{c}`" for c in g) + " | 무엇 |\n" for g in pairs)
    (d / "SKILL.md").write_bytes((HEAD + rows + TAIL).encode("utf-8"))
    for n in ("doc-ocd", "doc-syrs", "doc-sdd"):
        _skill(tmp_path, n, FULL[n])
    assert _codes(tmp_path) == []


# ── 계열 지도 그 자체 ─────────────────────────────────────────────
def test_계열_지도가_모든_코드를_안다() -> None:
    """🔴 빠지면 그 코드가 «조용히» 검사 밖으로 나간다."""
    m = C._code_types()
    missing = [c for c in C.CODE_ORDER if c not in m]
    assert missing == [], f"계열 지도에 없는 코드: {missing}"


def test_계열_지도는_상수를_가져다_쓴다() -> None:
    """두 벌이 되면 갈라진다 — 사슬 계열은 `CHAIN_SERIES` 가 정본이다."""
    m = C._code_types()
    assert m["D27"] == frozenset(C.CHAIN_SERIES)
    assert m["D20"] == frozenset(C.PLAN_TYPES)
    assert m["D21"] == frozenset(C.UPSTREAM_CHAIN_TYPES)


def test_지도에_구멍이_나면_스스로_운다(tmp_path: Path, monkeypatch) -> None:
    # 🔴 기준이 «소스» 로 바뀌었다 (Q-141 · 2026-08-27) — `CODE_ORDER` 를 건드려도
    #    이 검사는 더 이상 그것을 보지 않는다. 정본을 주입해야 시험이 산다.
    monkeypatch.setattr(C, "source_codes", lambda root: set(C.CODE_ORDER) | {"D99"})
    fs = C.check_layer_codes(tmp_path)
    assert [f.code for f in fs] == ["D28"]
    assert "D99" in fs[0].message


# ── 파생 그 자체 — 🔴 동어반복을 막는 자리 (`Q-164` · 2026-08-30) ──────
#    위 시험들은 `FULL` 을 «파생» 으로 쓴다. 지도가 통째로 비면 그 시험들은
#    «정의상» 통과한다 — 아무것도 요구하지 않는 것이 되기 때문이다.
#    아래 셋은 «지도의 모양» 을 재므로 그때 운다. 목록을 되풀이 적지는 않는다.
def test_파생이_층마다_비지_않는다() -> None:
    for label, codes in FULL.items():
        assert len(codes) >= 4, f"{label} 이 {len(codes)}종뿐이다 — 지도가 비었을 수 있다"


def test_파생이_보편_코드를_담지_않는다() -> None:
    """🔴 담기 시작하면 층별 표가 28행이 되어 못 쓴다 — 규격이 무너진 신호다."""
    uni = set(C.UNIVERSAL_CODES)
    for label, codes in FULL.items():
        assert not (set(codes) & uni), f"{label} 에 보편 코드가 들었다: {sorted(set(codes) & uni)}"


def test_층마다_고유한_코드가_하나씩_있다() -> None:
    """층이 서로 «구별되는지» 를 잰다 — 넷이 같은 목록이면 배정이 죽은 것이다.

    🔴 목록 전체가 아니라 «닻 하나씩» 만 적는다 — 전체를 적으면 사본이 되살아난다.
    """
    anchors = {"doc-ocd": "D26", "doc-syrs": "D25", "doc-sdd": "D31", "doc-impl": "D20"}
    for label, code in anchors.items():
        assert code in FULL[label], f"{label} 에 {code} 가 없다 — 계열 배정이 바뀌었나"


# ── 출력 경로 ────────────────────────────────────────────────────
def test_출력_경로가_모든_코드를_안다() -> None:
    missing = [c for c in C.CODE_ORDER if c not in C.CODE_DESC]
    assert missing == [], f"CODE_DESC 에 없는 코드: {missing}"


def test_report_가_죽지_않는다(tmp_path: Path) -> None:
    (tmp_path / "documents").mkdir()
    fs = [C.Finding(c, "documents/x.md", 1, "무엇", "어떻게") for c in C.CODE_ORDER]
    buf, old = io.StringIO(), sys.stdout
    sys.stdout = buf
    try:
        C.report(fs, tmp_path, "documents")
    finally:
        sys.stdout = old
    assert "D28" in buf.getvalue()
