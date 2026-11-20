"""`검사 D51` — 표지 사전에 없는 «되풀이 앞말» (SR-80 · SDD §5.7 · v8.210).

🔴 **침묵을 재는 시험은 «과잉 침묵» 을 못 본다** — 그래서 우는 자리를 먼저 잠근다.
🔴 **이 검사는 «판정하지 않는다»**(SR-28) — 그 성질도 시험이 잡는다.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import check_docs as cd  # noqa: E402
sys.path.insert(0, str(ROOT / "tests"))
import message_assert as MA  # noqa: E402 — 문장은 «이름» 으로 단언한다

NL = chr(10)


def _repo(tmp_path: Path, body: str, marks: dict | None = None) -> Path:
    docs = tmp_path / "documents"
    docs.mkdir(parents=True)
    (docs / "README.md").write_bytes(
        ("---" + NL + "type: moc" + NL + "updated: 2026-09-11" + NL + "status: reviewed"
         + NL + "---" + NL + NL + "# 지도" + NL).encode("utf-8"))
    (docs / "a.md").write_bytes(
        ("---" + NL + "type: reference" + NL + "updated: 2026-09-11" + NL + "status: reviewed"
         + NL + "---" + NL + NL + "# 글" + NL + NL + body).encode("utf-8"))
    cfg = {"doc_system_version": "v8.210"}
    if marks:
        cfg["ref_marks"] = marks
    (tmp_path / ".doccheck.json").write_bytes(
        (json.dumps(cfg, ensure_ascii=False) + NL).encode("utf-8"))
    return docs


def _gap(docs: Path) -> list:
    return cd.check_ref_mark_gap(docs.parent, docs)


# ── 울어야 하는 자리 ────────────────────────────────────────────────

def test_되풀이_앞말이_후보로_뜬다(tmp_path):
    body = NL.join("난이도 E%d 를 올린다." % i for i in range(1, 5))
    out = _gap(_repo(tmp_path, body))
    assert len(out) == 1
    assert out[0].name == "D51.unknown_repeated_prefix"
    assert "난이도" in out[0].message and "검사 코드" in out[0].message


def test_횟수를_함께_적는다(tmp_path):
    body = NL.join("지표 D%d 를 본다" % i for i in range(1, 6))
    m = _gap(_repo(tmp_path, body))[0].message
    assert "5회" in m


def test_계열이_둘이면_둘_다_적는다(tmp_path):
    body = (NL.join("난이도 E%d 를 올린다" % i for i in range(1, 5)) + NL
            + NL.join("버전 V%d 를 쓴다" % i for i in range(1, 5)))
    m = _gap(_repo(tmp_path, body))[0].message
    assert "검사 코드" in m and "변종·표본" in m
    assert m.startswith(MA.rendered("D51.unknown_repeated_prefix", n_said=2, v1=""))


# ── 침묵해야 하는 자리 ──────────────────────────────────────────────

def test_선언한_낱말은_후보가_아니다(tmp_path):
    """🔴 넓힌 저장소에서 조용해야 한다 — SR-80 의 검증 문장이다."""
    body = NL.join("난이도 E%d 를 올린다" % i for i in range(1, 5))
    assert _gap(_repo(tmp_path, body, {"검사 코드": ["난이도"]})) == []


def test_앞말이_흩어지면_조용하다(tmp_path):
    """표지 누락이다 — 그 자리는 `검사 R1` 이 짚는다."""
    body = NL.join("%s E%d 를 본다" % (w, i) for i, w in enumerate(["가", "나", "다", "라"], 1))
    assert _gap(_repo(tmp_path, body)) == []


def test_문턱_아래는_조용하다(tmp_path):
    body = NL.join("난이도 E%d 를 올린다" % i for i in range(1, cd.CAND_MIN))
    assert _gap(_repo(tmp_path, body)) == []


def test_표_행은_보지_않는다(tmp_path):
    """`검사 R1` 과 «같은 순회» 다 — 표는 헤더가 표지 노릇을 한다."""
    body = NL.join("| 난이도 E%d 를 본다 | 값 |" % i for i in range(1, 6))
    assert _gap(_repo(tmp_path, body)) == []


def test_박제_문서는_보지_않는다(tmp_path):
    docs = _repo(tmp_path, "")
    (docs / "b.md").write_bytes(
        ("---" + NL + "type: walkthrough" + NL + "updated: 2026-09-11" + NL
         + "status: closed" + NL + "---" + NL + NL + "# 보고" + NL + NL
         + NL.join("난이도 E%d 를 올린다" % i for i in range(1, 6))).encode("utf-8"))
    assert _gap(docs) == []


def test_백틱_안은_보지_않는다(tmp_path):
    body = NL.join("난이도 `E%d` 를 본다" % i for i in range(1, 6))
    assert _gap(_repo(tmp_path, body)) == []


# ── 판정하지 «않는다» ───────────────────────────────────────────────

def test_어느_쪽인지_단정하지_않는다(tmp_path):
    """🔴 후보와 자리만 낸다 — 「고쳐라」로 몰지 않는다(SR-28)."""
    body = NL.join("난이도 E%d 를 올린다" % i for i in range(1, 5))
    f = _gap(_repo(tmp_path, body))[0]
    assert f.note == MA.rendered("D51.unknown_repeated_prefix_fix")   # 문장을 일부러 지킨다 — 단정하지 않는 말
    assert "ref_marks" in f.note     # 두 길을 «나란히» 준다


def test_경고_등급이다(tmp_path):
    body = NL.join("난이도 E%d 를 올린다" % i for i in range(1, 5))
    assert _gap(_repo(tmp_path, body))[0].is_error is False


# ── 과잉 침묵을 막는다 ──────────────────────────────────────────────

def test_한_계열을_선언해도_다른_계열은_잰다(tmp_path):
    """🔴 「선언이 있으면 조용」으로 새지 않게 잠근다."""
    body = (NL.join("난이도 E%d 를 올린다" % i for i in range(1, 5)) + NL
            + NL.join("버전 V%d 를 쓴다" % i for i in range(1, 5)))
    out = _gap(_repo(tmp_path, body, {"검사 코드": ["난이도"]}))
    assert len(out) == 1
    assert "변종·표본" in out[0].message and "검사 코드" not in out[0].message


# ── 자리를 메시지에 싣는다 (2026-11-12 `W4` · 감시 설계 §5.7) ─────────────

def test_자리를_메시지에_싣는다(tmp_path):
    """🔴 규격 · 설계 · ADR-0039 는 «후보와 그 자리» 를 낸다 — 종전 코드는 횟수만 냈다.
    지적은 저장소마다 한 건으로 둔다(경고 기준선이 건수를 센다)."""
    body = NL.join("난이도 E%d 를 올린다." % i for i in range(1, 5))
    out = _gap(_repo(tmp_path, body))
    assert len(out) == 1
    assert "a.md:" in out[0].message
