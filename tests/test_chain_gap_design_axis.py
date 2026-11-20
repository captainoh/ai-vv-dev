"""`검사 D25` 셋째 축 — 설계 항목이 «받는 구현» 을 갖나 (v8.209 · SDD §10.5).

🔴 **침묵을 재는 시험은 «과잉 침묵» 을 못 본다** — 2026-09-09 실사고다.
   그래서 이 파일은 **울어야 하는 자리**를 먼저 잠그고 침묵을 그 다음에 잠근다.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import check_docs as cd  # noqa: E402
sys.path.insert(0, str(ROOT / "tests"))
import message_assert as MA  # noqa: E402 — 문장은 «이름» 으로 단언한다

NL = chr(10)


def _repo(tmp_path: Path, sdd: str, plans: dict) -> Path:
    """작은 저장소 하나를 짓는다 — `SDD` 하나 + `feature_plan` 몇."""
    docs = tmp_path / "documents"
    (docs / "SDD").mkdir(parents=True)
    (docs / "SDD" / "000_SDD_x.md").write_bytes(
        ("---" + NL + "type: sdd" + NL + "updated: 2026-09-11" + NL
         + "status: reviewed" + NL + "---" + NL + NL + "# 설계" + NL + NL + sdd).encode("utf-8"))
    for name, items in plans.items():
        d = docs / "Implementation" / name
        d.mkdir(parents=True)
        decl = ("implements: [%s]" % ", ".join(items)) if items is not None else ""
        (d / "feature_plan.md").write_bytes(
            ("---" + NL + "type: feature_plan" + NL + "updated: 2026-09-11" + NL
             + "status: draft" + NL + decl + NL + "---" + NL + NL + "# " + name).encode("utf-8"))
    return docs


def _gap(docs: Path) -> list:
    return cd._design_gap(docs.parent, docs)


# ── 울어야 하는 자리 ────────────────────────────────────────────────

def test_받는_구현이_없으면_운다(tmp_path):
    docs = _repo(tmp_path, "## 하나 (DD-XX-01)" + NL + "## 둘 (DD-XX-02)" + NL,
                 {"a": ["DD-XX-01"]})
    out = _gap(docs)
    assert len(out) == 1
    assert "DD-XX-02" in out[0].message
    assert "DD-XX-01" not in out[0].message        # 받은 것은 세지 않는다


def test_여럿이_비면_모두_적는다(tmp_path):
    docs = _repo(tmp_path, "## 1 (DD-XX-01)" + NL + "## 2 (DD-XX-02)" + NL + "## 3 (DD-XX-03)" + NL,
                 {"a": ["DD-XX-01"]})
    m = _gap(docs)[0].message
    assert m.startswith(MA.rendered("D25.design_item_unimplemented", n_dead=2, v1=""))
    assert "DD-XX-02" in m and "DD-XX-03" in m


def test_번호순으로_적는다(tmp_path):
    docs = _repo(tmp_path, "## a (DD-XX-10)" + NL + "## b (DD-XX-02)" + NL, {"a": ["DD-XX-99"]})
    m = _gap(docs)[0].message
    assert m.index("DD-XX-02") < m.index("DD-XX-10")   # 02 가 10 보다 앞이다


# ── 침묵해야 하는 자리 ──────────────────────────────────────────────

def test_다_받았으면_조용하다(tmp_path):
    docs = _repo(tmp_path, "## 하나 (DD-XX-01)" + NL, {"a": ["DD-XX-01"]})
    assert _gap(docs) == []


def test_철회된_항목은_세지_않는다(tmp_path):
    docs = _repo(tmp_path, "## ~~버렸다~~ (DD-XX-01)" + NL, {"a": []})
    assert _gap(docs) == []


def test_선언이_하나도_없으면_통째로_침묵한다(tmp_path):
    """🔴 `Implementation/` 을 안 쓰는 저장소 — 울리면 «빈 선언» 을 유도한다."""
    docs = _repo(tmp_path, "## 하나 (DD-XX-01)" + NL, {"a": None})
    assert _gap(docs) == []


def test_설계_항목이_없으면_조용하다(tmp_path):
    docs = _repo(tmp_path, "## 항목 ID 가 없는 절" + NL, {"a": ["DD-XX-01"]})
    assert _gap(docs) == []


def test_implementation_폴더가_없어도_죽지_않는다(tmp_path):
    docs = _repo(tmp_path, "## 하나 (DD-XX-01)" + NL, {})
    assert _gap(docs) == []


# ── 과잉 침묵을 막는다 ──────────────────────────────────────────────

def test_선언이_하나라도_있으면_나머지를_잰다(tmp_path):
    """🔴 「선언 없으면 침묵」이 «하나라도 있으면» 으로 새지 않게 잠근다."""
    docs = _repo(tmp_path, "## 1 (DD-XX-01)" + NL + "## 2 (DD-XX-02)" + NL,
                 {"a": ["DD-XX-01"], "b": None})
    out = _gap(docs)
    assert len(out) == 1 and "DD-XX-02" in out[0].message


def test_phase_의_상위_행은_세지_않는다(tmp_path):
    """정본은 `feature_plan.implements` 하나다 — 둘이 되면 답이 갈린다."""
    docs = _repo(tmp_path, "## 하나 (DD-XX-01)" + NL, {"a": ["DD-ZZ-99"]})
    d = docs / "Implementation" / "a" / "feature_task"
    d.mkdir()
    (d / "phase_01.md").write_bytes(
        ("---" + NL + "type: phase" + NL + "updated: 2026-09-11" + NL + "status: closed" + NL
         + "---" + NL + NL + "## Phase 1" + NL + NL
         + "| **상위** | DD-XX-01 |" + NL).encode("utf-8"))
    out = _gap(docs)
    assert len(out) == 1 and "DD-XX-01" in out[0].message
