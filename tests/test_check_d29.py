# -*- coding: utf-8 -*-
"""`검사 D29` — 별명과 목적지가 어긋났다 (체계 v8.147).

🔴 이 검사의 규격은 «무엇이 위반인가» 가 아니라 **«무엇이 관행인가»** 다.
   허용 규칙 넷을 좁히지 않으면 이 저장소의 관행 615건이 통째로 뜬다(2026-08-26 실측).

🔴 **재현율 하한을 시험이 갖는다** — 오탐 0은 «정밀도» 의 값이지 «재현율» 의 값이 아니다.
   양성 표본이 실사고 1건뿐이라, 서로 다른 오배정 여섯을 지어 넣어 하한을 잰다.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402

DOC = """---
type: reference
updated: 2026-08-26
status: draft
---

# 시험 문서

{body}
"""


def _build(tmp: Path, body: str) -> C.Doc:
    """`documents/Works/a/here.md` 에서 이웃 파일들을 가리키게 짓는다."""
    d = tmp / "documents" / "Works"
    for name in ("alpha_beta", "alpha_beta_extra", "gamma_delta"):
        (d / name).mkdir(parents=True, exist_ok=True)
        (d / name / "walkthrough.md").write_bytes(b"# x\n")
        (d / name / "work_plan.md").write_bytes(b"# x\n")
    (d / "here").mkdir(parents=True, exist_ok=True)
    f = d / "here" / "note.md"
    f.write_bytes(DOC.format(body=body).encode("utf-8"))
    return C.load(f, tmp)


def _codes(tmp: Path, body: str) -> list[str]:
    return [x.code for x in C.check_alias_target(_build(tmp, body), tmp)]


# ── 잡아야 하는 것 — 재현율 하한 ─────────────────────────────────
def test_실사고_꼴을_잡는다(tmp_path: Path) -> None:
    """`surface_measure_material` 이라 적고 `surface_repeat_verdict` 를 가리킨 그 형태."""
    body = "[alpha_beta](../gamma_delta/walkthrough.md) 를 가리킨다."
    assert _codes(tmp_path, body) == ["D29"]


def test_계열_접두만_공유해도_잡는다(tmp_path: Path) -> None:
    """🔴 «공통 접두» 로 넓히면 이것이 뚫린다 — 실측 57쌍이 그 형태다."""
    (tmp_path / "documents" / "Works" / "alpha_zeta").mkdir(parents=True, exist_ok=True)
    (tmp_path / "documents" / "Works" / "alpha_zeta" / "walkthrough.md").write_bytes(b"# x\n")
    body = "[alpha_beta](../alpha_zeta/walkthrough.md) 를 가리킨다."
    assert _codes(tmp_path, body) == ["D29"]


def test_한_줄에_둘이면_둘_다_잡는다(tmp_path: Path) -> None:
    body = ("[alpha_beta](../gamma_delta/walkthrough.md) 와 "
            "[gamma_delta](../alpha_beta/work_plan.md) 를 가리킨다.")
    assert _codes(tmp_path, body) == ["D29", "D29"]


# ── 통과해야 하는 것 — 허용 규칙 넷 ──────────────────────────────
def test_관행_별명은_통과한다(tmp_path: Path) -> None:
    """`[<issue>](…/walkthrough.md)` — 이 관행이 실측 615건 중 대부분이었다(2026-08-21 스냅샷)."""
    body = "[alpha_beta](../alpha_beta/walkthrough.md) 를 가리킨다."
    assert _codes(tmp_path, body) == []


def test_접두_축약은_통과한다(tmp_path: Path) -> None:
    """`skill_layer` → `skill_layer_design` 같은 축약이 정상이다."""
    body = "[alpha_beta](../alpha_beta_extra/walkthrough.md) 를 가리킨다."
    assert _codes(tmp_path, body) == []


def test_조상_폴더_이름은_통과한다(tmp_path: Path) -> None:
    """Unit·issue 이름으로 가리키는 것이 관행이다."""
    body = "[alpha_beta](../alpha_beta/work_plan.md) 를 가리킨다."
    assert _codes(tmp_path, body) == []


def test_숫자_별명은_대조하지_않는다(tmp_path: Path) -> None:
    """`[85](feature_task/phase_85.md)` — Phase 번호다."""
    body = "[85](../gamma_delta/walkthrough.md) 를 가리킨다."
    assert _codes(tmp_path, body) == []


def test_자유_별명은_분모_밖이다(tmp_path: Path) -> None:
    """한글·문장 별명은 대조할 수 없다."""
    body = "[요구가 사슬에서 멎는 자리](../gamma_delta/walkthrough.md) 를 가리킨다."
    assert _codes(tmp_path, body) == []


def test_깨진_링크는_E3_의_몫이다(tmp_path: Path) -> None:
    """🔴 두 검사가 같은 자리에서 울지 않는다."""
    body = "[alpha_beta](../없는폴더/walkthrough.md) 를 가리킨다."
    assert _codes(tmp_path, body) == []


def test_코드_펜스_안은_보지_않는다(tmp_path: Path) -> None:
    body = "```\n[alpha_beta](../gamma_delta/walkthrough.md)\n```"
    assert _codes(tmp_path, body) == []


# ── 면제 축 ─────────────────────────────────────────────────────
def test_박제_문서도_본다(tmp_path: Path) -> None:
    """🔴 `frozen_lines` 를 «안» 본다 — 실사고가 난 `Project_Task.md` 가 그 면제 대상이다.

    기록 행 면제는 «그 줄이 그때의 사실» 이라 거는 것인데,
    별명 오배정은 «처음부터 틀린 것» 이라 축이 다르다.
    """
    d = tmp_path / "documents" / "Works"
    for name in ("alpha_beta", "gamma_delta"):
        (d / name).mkdir(parents=True, exist_ok=True)
        (d / name / "walkthrough.md").write_bytes(b"# x\n")
    (d / "here").mkdir(parents=True, exist_ok=True)
    f = d / "here" / "work_task.md"          # 누적형 — `frozen_lines` 대상이다
    f.write_bytes(("---\ntype: work_task\nupdated: 2026-08-26\nstatus: draft\n---\n\n"
                   "# x\n\n[alpha_beta](../gamma_delta/walkthrough.md) 를 가리킨다.\n"
                   ).encode("utf-8"))
    doc = C.load(f, tmp_path)
    assert doc.frozen_lines, "이 시험의 전제 — 이 계열은 면제 대상이다"
    assert [x.code for x in C.check_alias_target(doc, tmp_path)] == ["D29"]


# ── 등재 ────────────────────────────────────────────────────────
def test_계열_지도와_출력_경로가_D29_를_안다() -> None:
    assert "D29" in C.CODE_DESC
    assert "D29" in C._code_types()
