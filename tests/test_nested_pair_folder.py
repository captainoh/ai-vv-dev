# -*- coding: utf-8 -*-
"""«짝 폴더 안 짝 폴더» 를 읽는 자리 — 합성 시험 (2026-11-26).

선례: `SyRS/000_SyRS_ai_agent_skills/011_compliance_watch.md` 가 조각이면서 다시
`entrypoint: directory` 를 선언해 옆에 하위 짝 폴더를 열었다(완료 816 · `Works/syrs_011_split`).
그때 2차 확인은 실데이터로만 했다 — 이 파일은 같은 꼴을 작게 만들어 읽는 자리마다 잰다.

    진입 → 짝 폴더 → 그 안 진입(조각이자 진입) → 하위 짝 폴더 → 조각

읽는 자리와 재는 것
  · 층 읽기(`layer_docs` · rglob) — 한 파일 SyRS 와 «같은 답» (정의처 · 살아 있는 요구 ·
    `boundary` · 끊김 판정 · 사슬 집계). 나눈 쪽이 틀려도 오류는 안 난다 — 빈 답을 낸다.
  · 진입점 찾기(`entry_dirs` · 절 노드) — 두 짝 폴더가 저마다 제 진입점을 갖는다.
  · 위임 면제(`W14` 용어표 · `L2` 상위) — 하위 짝 폴더의 조각도 면제된다.
  · `검사 D62` — 진입마다 «자기» 짝 폴더의 지도만 본다.
  · 번호 공간 · `검사 D32` — 문서 하나가 한 공간이다. 하위 짝 폴더의 조각도 바깥 조각 · 맨 바깥 진입과 한 공간이다
    (Phase 308 · 2026-11-26 — 그 전에는 폴더마다 따로 셌다).
  · 신선도(짝 폴더 덧붙임) — 하위 조각을 고치면 바깥 진입을 건 문서도 · 안 진입을 건 문서도 뜬다.

🔴 검사기 코드는 고치지 않았다 — 지금 동작을 재는 시험이다.
"""
from __future__ import annotations

import contextlib
import io
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import check_docs as C  # noqa: E402
import check_doc_staleness as S  # noqa: E402
import gen_traceability as G  # noqa: E402
import test_syrs_split_readers as R  # noqa: E402 — 같은 요구 묶음 · 한 파일 꼴을 그대로 쓴다
from helpers import move_impl_tables  # noqa: E402


# ── 층 읽기 — 한 파일 SyRS 와 같은 답 ────────────────────────────────────────

NESTED_FM = "---\ntype: syrs\nentrypoint: directory\nupdated: 2026-11-26\nstatus: draft\n---\n"

# 조각이면서 진입 — 절 제목과 하위 지도를 갖고 요구는 하위 조각이 갖는다(선례 011 과 같은 꼴)
NESTED_ENTRY = """
## 1. 기능 요구

| § | 파일 |
|---|---|
| §1 (이어서) | [행](010_func/010_rows.md) |
| §1 (이어서) | [더](010_func/020_more.md) |
"""

# `S1A` 에서 절 제목을 뗀 것 — 제목 없는 조각은 첫 제목 앞을 요구 절 안으로 본다
ROWS = R.S1A.split("## 1. 기능 요구", 1)[1]


def _nested(tmp: Path) -> Path:
    """`R._split` 의 `010_func.md` 를 «진입 + 하위 짝 폴더» 로 한 번 더 나눴다."""
    docs = tmp / "nested" / "documents"
    R._write(docs / "SyRS" / "000_SyRS_x.md", R._fm("directory") + R.HEAD + R.MAP + R.TAIL)
    piece = docs / "SyRS" / "000_SyRS_x"
    R._write(piece / "010_func.md", NESTED_FM + NESTED_ENTRY)
    R._write(piece / "010_func" / "010_rows.md", R._fm() + ROWS)
    R._write(piece / "010_func" / "020_more.md", R._fm() + R.S1B)
    R._write(piece / "010_func" / "099_note.md", R.NOT_SYRS)
    R._write(piece / "020_quality.md", R._fm() + R.S2)
    R._write(piece / "030_boundary.md", R._fm() + R.S3)
    R._write(piece / "099_note.md", R.NOT_SYRS)
    R._common(docs)
    move_impl_tables(docs)
    return docs


def _pair(tmp: Path) -> tuple[Path, Path]:
    return R._one(tmp), _nested(tmp)


def _root(docs: Path) -> Path:
    return docs.parent


def test_층_읽기가_하위_짝_폴더의_조각까지_읽고_syrs_아닌_파일은_뺀다(tmp_path: Path) -> None:
    docs = _nested(tmp_path)
    got = sorted(d.rel.split("SyRS/", 1)[1] for d in C.syrs_docs(_root(docs), docs))
    assert got == ["000_SyRS_x.md", "000_SyRS_x/010_func.md",
                   "000_SyRS_x/010_func/010_rows.md", "000_SyRS_x/010_func/020_more.md",
                   "000_SyRS_x/020_quality.md", "000_SyRS_x/030_boundary.md"]


def test_하위_짝_폴더여도_정의처가_같다(tmp_path: Path) -> None:
    one, nested = _pair(tmp_path)
    a = C._known_ids(_root(one), one)["SR-"]
    assert a == {"SR-01", "SR-02", "SR-03", "SR-05", "SR-06", "SR-90", "SR-77"}
    assert C._known_ids(_root(nested), nested)["SR-"] == a


def test_하위_짝_폴더여도_살아_있는_요구가_같다(tmp_path: Path) -> None:
    one, nested = _pair(tmp_path)
    a = C._live_reqs(_root(one), one)
    assert a == ["SR-01", "SR-02", "SR-05", "SR-90"]
    assert C._live_reqs(_root(nested), nested) == a


def test_하위_짝_폴더여도_boundary_요구가_같다(tmp_path: Path) -> None:
    one, nested = _pair(tmp_path)
    assert C._boundary_reqs(_root(nested), nested) == C._boundary_reqs(_root(one), one) == {"SR-90"}


def test_하위_짝_폴더여도_끊김_판정이_같다(tmp_path: Path) -> None:
    one, nested = _pair(tmp_path)

    def found(docs: Path) -> list:
        return sorted((f.path.split("/")[-1], f.message)
                      for f in C.check_chain_gap(_root(docs), docs))

    a = found(one)
    assert any("SR-02 · SR-05" in m for _, m in a)
    assert found(nested) == a


def test_하위_짝_폴더여도_사슬_집계가_같다(tmp_path: Path) -> None:
    one, nested = _pair(tmp_path)
    a, b = G.collect(_root(one), one), G.collect(_root(nested), nested)
    assert a["items"]["SyRS"] == ["SR-01", "SR-02", "SR-05", "SR-90"]
    assert b["items"] == a["items"]
    assert b["taken"] == a["taken"]


# ── 진입점 · 지도 · 위임 · 번호 공간 — 작은 나뉜 설계 하나 ─────────────────────

LF = chr(10)


def _w(p: Path, lines: list[str]) -> Path:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(LF.join(lines).encode("utf-8"))
    return p


def _fm(extra: list[str] | None = None) -> list[str]:
    return ["---", "type: sdd", "updated: 2026-11-26", "status: draft", *(extra or []), "---", ""]


OUTER_MAP = ["| 절 | 파일 |", "|---|---|",
             "| §1 | [010_a](020_SDD_x/010_a.md) |", "| §2 | [020_b](020_SDD_x/020_b.md) |"]
INNER_MAP = ["| 절 | 파일 |", "|---|---|",
             "| §1 (이어서) | [010_p](010_a/010_p.md) |", "| §1 (이어서) | [020_q](010_a/020_q.md) |"]


def _design(tmp: Path, inner_map: list[str] | None = None, outer_extra: list[str] | None = None,
            p_body: list[str] | None = None, q_body: list[str] | None = None) -> dict:
    """나뉜 설계 — 바깥 진입 `020_SDD_x.md` · 조각이자 진입 `010_a.md` · 하위 조각 둘.

    바깥 진입만 상위 · 용어표를 갖는다 — 조각은 진입점에 위임한다.
    """
    sdd = tmp / "documents" / "SDD"
    outer = _w(sdd / "020_SDD_x.md", _fm(["entrypoint: directory"]) + [
        "# x", "", "| 항목 | 내용 |", "|------|------|", "| **상위** | SyRS |", "",
        *OUTER_MAP, *(outer_extra or []), "", "## 용어 요약표", "", "| 용어 | 뜻 |", "|---|---|", "| a | b |", ""])
    inner = _w(sdd / "020_SDD_x" / "010_a.md", _fm(["entrypoint: directory"]) + [
        "## 1. 앞", "", *(INNER_MAP if inner_map is None else inner_map), ""])
    b = _w(sdd / "020_SDD_x" / "020_b.md", _fm() + ["## 2. 뒤", ""])
    p = _w(sdd / "020_SDD_x" / "010_a" / "010_p.md", _fm() + (p_body or ["### 1.1 첫째", ""]))
    q = _w(sdd / "020_SDD_x" / "010_a" / "020_q.md", _fm() + (q_body or ["### 1.2 둘째", ""]))
    return {"outer": outer, "inner": inner, "b": b, "p": p, "q": q}


def _rel(tmp: Path, p: Path) -> str:
    return p.relative_to(tmp).as_posix()


def _docs(tmp: Path) -> Path:
    return tmp / "documents"


def test_두_짝_폴더가_저마다_제_진입점과_절_노드를_갖는다(tmp_path: Path) -> None:
    f = _design(tmp_path)
    ents = C.entry_dirs(tmp_path, _docs(tmp_path))
    outer_pair, inner_pair = f["outer"].with_suffix(""), f["inner"].with_suffix("")
    assert ents[outer_pair].rel == _rel(tmp_path, f["outer"])
    assert ents[inner_pair].rel == _rel(tmp_path, f["inner"])
    assert {outer_pair, inner_pair} <= C.section_node_dirs(tmp_path, _docs(tmp_path))


def test_조각이자_진입도_하위_조각도_절_노드의_조각이다(tmp_path: Path) -> None:
    f = _design(tmp_path)
    docs = _docs(tmp_path)

    def frag(k: str) -> bool:
        return C.in_section_node(tmp_path, docs, C.load(f[k], tmp_path))

    assert not frag("outer")
    assert frag("inner") and frag("b") and frag("p") and frag("q")


def test_하위_조각도_용어표와_상위를_진입점에_위임한다(tmp_path: Path) -> None:
    """대조군을 함께 둔다 — 같은 본문을 절 노드 밖에 두면 둘 다 운다(검사가 살아 있다)."""
    f = _design(tmp_path)
    alone = _w(tmp_path / "documents" / "SDD" / "030_SDD_y.md", _fm() + ["### 1.1 첫째", ""])

    def codes(p: Path) -> set:
        """알림 «이름» 으로 단언한다 — `W14` 의 다른 갈래(머리글 표 · 변경이력)는 이 시험 밖이다."""
        doc = C.load(p, tmp_path)
        got = C.check_zones(doc, tmp_path) + C.check_upstream(doc, tmp_path)
        return {x.name for x in got if x.name == "W14.missing_glossary" or x.code == "L2"}

    assert len(codes(alone)) == 2 and "W14.missing_glossary" in codes(alone)
    assert codes(f["p"]) == set() and codes(f["inner"]) == set()


def _d62(tmp: Path) -> list:
    return [x for x in C.check_entry_maps(tmp, _docs(tmp)) if x.code == "D62"]


def test_D62_지도가_다_있으면_침묵한다__바깥_지도는_하위_조각을_안_적는다(tmp_path: Path) -> None:
    _design(tmp_path)
    assert _d62(tmp_path) == []


def test_D62_하위_지도에서_뺀_조각은_하위_진입에서_뜬다(tmp_path: Path) -> None:
    f = _design(tmp_path, inner_map=INNER_MAP[:3])
    got = _d62(tmp_path)
    assert len(got) == 1
    assert got[0].path == _rel(tmp_path, f["inner"]) and "020_q.md" in got[0].message


def test_D62_바깥_지도에_적어도_하위_지도의_빈자리는_메우지_못한다(tmp_path: Path) -> None:
    """진입마다 «자기» 짝 폴더의 지도만 본다 — 바깥 진입이 이름을 적어도 하위 진입이 운다."""
    f = _design(tmp_path, inner_map=INNER_MAP[:3], outer_extra=["", "하위: 020_q"])
    got = _d62(tmp_path)
    assert [x.path for x in got] == [_rel(tmp_path, f["inner"])]


def test_번호_공간은_문서_전체다__어느_조각에서_재도_같다(tmp_path: Path) -> None:
    """맨 바깥 진입 · 바깥 조각 · 조각이자 진입 · 하위 조각 — 어디서 재도 문서 하나다(Phase 308)."""
    f = _design(tmp_path)
    want = {"020_SDD_x.md", "010_a.md", "020_b.md", "010_p.md", "020_q.md"}
    for k in ("outer", "inner", "b", "p", "q"):
        assert {Path(x).name for x in C._space_of_path(tmp_path, "documents", f[k])} == want, k


def test_D32_바깥_조각과_하위_조각_사이의_겹침을_잡는다(tmp_path: Path) -> None:
    """바깥 `020_b.md` 의 `## 2.` 와 하위 `010_p.md` 의 `## 2.` — 폴더마다 세면 못 본다."""
    _design(tmp_path, p_body=["## 2. 겹침", ""])
    got = [x for x in C.check_section_numbers(tmp_path, _docs(tmp_path)) if x.code == "D32"]
    assert len(got) == 1 and "2" in got[0].message


def test_하위_조각의_맨_절_참조가_바깥_조각의_제목으로_산다(tmp_path: Path) -> None:
    f = _design(tmp_path, p_body=["### 1.1 첫째", "", "이어지는 것은 §2 가 갖는다.", ""])
    refs = [r for r in C.plain_section_refs(C.load(f["p"], tmp_path), tmp_path) if r.num == "2"]
    assert refs and refs[0].files is not None and C._ref_live(refs[0].files, "2") is True


def test_진입이_제_폴더_안에_있는_꼴에서도_공간_계산이_끝난다(tmp_path: Path) -> None:
    """`entrypoint: file` 진입은 자기 폴더 안에 있다 — 위로 오르는 계산이 제자리를 돌면 안 된다."""
    top = tmp_path / "documents" / "rules"
    _w(top / "README.md", _fm(["entrypoint: file"]) + [
        "# 규칙", "", "| 절 | 파일 |", "|---|---|", "| §1 | [010_a](010_a.md) |", ""])
    _w(top / "010_a.md", _fm(["entrypoint: directory"]) + ["## 1. 앞", "", *INNER_MAP, ""])
    p = _w(top / "010_a" / "010_p.md", _fm() + ["### 1.1 첫째", ""])
    _w(top / "010_a" / "020_q.md", _fm() + ["### 1.2 둘째", ""])
    want = {"README.md", "010_a.md", "010_p.md", "020_q.md"}
    for x in (top / "README.md", top / "010_a.md", p):
        assert {Path(y).name for y in C._space_of_path(tmp_path, "documents", x)} == want, x.name


def test_D32_하위_짝_폴더_안에서_겹친_절_번호를_잡는다(tmp_path: Path) -> None:
    _design(tmp_path, q_body=["### 1.1 겹침", ""])
    got = [x for x in C.check_section_numbers(tmp_path, _docs(tmp_path)) if x.code == "D32"]
    assert len(got) == 1 and "1.1" in got[0].message


def test_D32_하위_짝_폴더가_겹치지_않으면_침묵한다(tmp_path: Path) -> None:
    _design(tmp_path)
    assert [x for x in C.check_section_numbers(tmp_path, _docs(tmp_path)) if x.code == "D32"] == []


# ── 신선도 — 짝 폴더 덧붙임 ([DD-RM-64]<!--r206470931883-->) ─────────────────────

def _md(fm: str) -> bytes:
    return f"---\n{fm}updated: 2026-11-26\nstatus: draft\n---\n\n# 제목\n\n본문.\n".encode("utf-8")


def _stale_repo(tmp: Path) -> Path:
    """documents/split.md(진입) · split/011_b.md(조각이자 진입) · split/011_b/010_x.md(하위 조각).

    user.md 는 바깥 진입을, user2.md 는 안 진입을 근거로 건다.
    split/011_b/020_y.md 는 하위 조각인데 바깥 진입을 건다 — 자기를 품은 폴더라 덧붙이지 않는다.
    """
    d = tmp / "documents"
    (d / "split" / "011_b").mkdir(parents=True)
    (d / "split.md").write_bytes(_md("type: sdd\nentrypoint: directory\n"))
    (d / "split" / "011_b.md").write_bytes(_md("type: sdd\nentrypoint: directory\n"))
    (d / "split" / "011_b" / "010_x.md").write_bytes(_md("type: sdd\n"))
    (d / "split" / "011_b" / "020_y.md").write_bytes(_md("type: sdd\nsource:\n  - documents/split.md\n"))
    (d / "user.md").write_bytes(_md("type: sdd\nsource:\n  - documents/split.md\n"))
    (d / "user2.md").write_bytes(_md("type: sdd\nsource:\n  - documents/split/011_b.md\n"))
    return d / ".doc_provenance.json"


def _stale(tmp: Path, baseline: Path) -> list:
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        S.run(tmp, ["documents"], baseline, update=False, as_json=True)
    return json.loads(buf.getvalue())["stale"]


def test_신선도_진입마다_제_짝_폴더를_덧붙이고_품은_폴더는_안_붙인다(tmp_path: Path) -> None:
    _stale_repo(tmp_path)
    docs = S.collect_source_docs(tmp_path, ["documents"])
    assert docs["documents/user.md"] == ["documents/split.md", "documents/split/"]
    assert docs["documents/user2.md"] == ["documents/split/011_b.md", "documents/split/011_b/"]
    assert docs["documents/split/011_b/020_y.md"] == ["documents/split.md"]


def test_신선도_하위_조각을_고치면_바깥_진입과_안_진입을_건_문서가_뜬다(tmp_path: Path) -> None:
    baseline = _stale_repo(tmp_path)
    with contextlib.redirect_stdout(io.StringIO()):
        S.run(tmp_path, ["documents"], baseline, update=True, as_json=False)
    assert _stale(tmp_path, baseline) == []
    x = tmp_path / "documents" / "split" / "011_b" / "010_x.md"
    x.write_bytes(x.read_bytes() + "더한 줄.\n".encode("utf-8"))
    got = _stale(tmp_path, baseline)
    assert ["documents/user.md", "documents/split/"] in got
    assert ["documents/user2.md", "documents/split/011_b/"] in got
