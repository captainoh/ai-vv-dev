# -*- coding: utf-8 -*-
"""`검사 D15` — Tag 표기와 참조 무결성 (체계 §5.3.1).

🔴 «심은 결함» 으로 잰다. 안 걸리는 것을 확인해야 검사가 산다 —
   정상 표기가 조용한지도 함께 본다(대조군).

🔴 «사전이 최신인가» 는 여기서 재지 않는다 — `check_all` 10단계의 몫이다.
   두 곳에서 같은 것을 재면 한쪽만 고쳤을 때 갈라진다.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
import message_assert as MA  # noqa: E402 — 출력은 «이름» 으로 단언한다

FM = "---\ntype: reference\nupdated: 2026-08-18\nstatus: draft\n---\n\n# 문서\n\n"


def _codes(tmp: Path, body: str) -> list[C.Finding]:
    docs = tmp / "documents"
    docs.mkdir(parents=True, exist_ok=True)
    (docs / "a.md").write_bytes((FM + body).encode("utf-8"))
    # 밖 캐시 «파일» 을 둔다 — 없으면 못 푼 번호가 «판정 보류» 로 간다(Q-373 · SDD_tag_tool §11.5). 이 시험은 «판정» 을 잰다
    _cache(tmp)
    return C.check_tags(tmp, docs)


def _cache(tmp: Path) -> None:
    (tmp / "documents").mkdir(parents=True, exist_ok=True)
    (tmp / "documents" / "Tag_external.md").write_bytes(b"")


def test_valid_tag_is_quiet(tmp_path: Path) -> None:
    """대조군 — 규격대로 쓴 것은 조용해야 한다."""
    body = "## 절 [구성]<!--t478213905566-->\n\n참조 [구성]<!--r478213905566-->\n"
    assert _codes(tmp_path, body) == []


def test_short_number_is_caught(tmp_path: Path) -> None:
    out = _codes(tmp_path, "## 절 [짧음]<!--t47821390556-->\n")
    assert len(out) == 1 and out[0].name == "D15.tag_out_of_spec"
    assert out[0].note == MA.rendered("D15.short_number_why", digits=11)


def test_hyphen_is_caught(tmp_path: Path) -> None:
    """가장 조용한 결함 — 표기는 멀쩡한데 검색이 0건이 된다."""
    out = _codes(tmp_path, "## 절 [하이픈]<!--t478213-905566-->\n")
    assert len(out) == 1 and out[0].name == "D15.tag_out_of_spec"
    assert out[0].note == MA.rendered("D15.hyphen_why")


def test_duplicate_anchor_is_caught(tmp_path: Path) -> None:
    body = ("## 하나 [구성]<!--t478213905566-->\n\n"
            "## 둘 [또구성]<!--t478213905566-->\n")
    out = _codes(tmp_path, body)
    assert len(out) == 1 and out[0].name == "D15.duplicate_anchor"
    assert out[0].message == MA.rendered("D15.duplicate_anchor", num="478213905566", n_places=2)


def test_reference_without_anchor_is_caught(tmp_path: Path) -> None:
    out = _codes(tmp_path, "참조만 [없음]<!--r111222333444-->\n")
    assert len(out) == 1 and out[0].name == "D37.unresolved_ref"


def test_fenced_example_is_quiet(tmp_path: Path) -> None:
    """코드 펜스 안은 «예시» 다 — 체계 문서가 자기 규격을 적는다."""
    body = "```markdown\n## 예시 [짧음]<!--t47821390556-->\n```\n"
    assert _codes(tmp_path, body) == []


def test_reference_in_another_file_finds_its_anchor(tmp_path: Path) -> None:
    docs = tmp_path / "documents"
    docs.mkdir(parents=True, exist_ok=True)
    (docs / "a.md").write_bytes((FM + "## 절 [구성]<!--t478213905566-->\n").encode("utf-8"))
    (docs / "b.md").write_bytes((FM + "참조 [구성]<!--r478213905566-->\n").encode("utf-8"))
    assert C.check_tags(tmp_path, docs) == []


def test_code_is_registered(tmp_path: Path) -> None:
    """검사 코드는 «전수 목록» 에 있어야 한다 — 검사 D3 가 그것을 본다."""
    assert "D15" in C.CODE_ORDER and "D15" in C.CODE_DESC


def test_reference_finds_its_anchor_across_axes(tmp_path: Path) -> None:
    """🔴 닻과 참조가 «다른 축» 에 있어도 닿는다 — `skills/` 참조가 `documents/` 닻을 본다.

    이 시험이 없으면 그 축에서 참조 전량이 «닻이 없다» 로 보고된다(2026-08-18 실측 127건).
    """
    docs = tmp_path / "documents"
    docs.mkdir(parents=True, exist_ok=True)
    (docs / "a.md").write_bytes((FM + "## 1. 절 [구성]<!--t478213905566-->\n").encode("utf-8"))
    sk = tmp_path / "skills" / "x"
    sk.mkdir(parents=True, exist_ok=True)
    (sk / "SKILL.md").write_bytes((FM + "본다 (체계 §2[구성]<!--r478213905566-->)\n").encode("utf-8"))
    out = C.check_tags(tmp_path, tmp_path / "skills")
    assert [f for f in out if f.name == "D37.unresolved_ref"] == []


def test_orphan_reference_is_still_caught(tmp_path: Path) -> None:
    """반대쪽 — 어느 축에도 닻이 없으면 여전히 잡는다. 넓히기만 하면 초록이 된다."""
    docs = tmp_path / "documents"
    docs.mkdir(parents=True, exist_ok=True)
    (docs / "a.md").write_bytes((FM + "빈 문서\n").encode("utf-8"))
    sk = tmp_path / "skills" / "x"
    sk.mkdir(parents=True, exist_ok=True)
    (sk / "SKILL.md").write_bytes((FM + "본다 (체계 §2[구성]<!--r999999999999-->)\n").encode("utf-8"))
    _cache(tmp_path)
    out = C.check_tags(tmp_path, tmp_path / "skills")
    assert [f for f in out if f.name == "D37.unresolved_ref"] != []


def test_anchor_in_profiles_is_seen(tmp_path: Path) -> None:
    """🔴 닻은 `documents/` 밖에도 있다 — `WP` 의 집은 `profiles/` 다(체계 §5.3.1 · v8.92).

    여기 넣지 않으면 그 ID 를 가리키는 참조 **전량**이 「닻이 없다」로 보고된다.
    """
    docs = tmp_path / "documents"
    docs.mkdir(parents=True)
    (docs / "a.md").write_bytes(
        (FM + "본문은 작업 원칙 WP-31[WP-31]<!--r910000000031--> 을 따른다." + chr(10)).encode("utf-8"))
    prof = tmp_path / "profiles" / "workspace"
    prof.mkdir(parents=True)
    (prof / "CLAUDE.template.md").write_bytes(
        ("23. **WP-31**[WP-31]<!--t910000000031--> 규칙을 먼저 본다" + chr(10)).encode("utf-8"))

    found = C.check_tags(tmp_path, docs)

    assert not found, [f.message for f in found]


def test_reference_without_any_anchor_still_reported(tmp_path: Path) -> None:
    """대조군 — 밖까지 훑어도 «없는 닻» 은 여전히 잡아야 한다."""
    docs = tmp_path / "documents"
    docs.mkdir(parents=True)
    (docs / "a.md").write_bytes(
        (FM + "없는 것을 가리킨다 WP-99[WP-99]<!--r910000000099-->." + chr(10)).encode("utf-8"))
    (tmp_path / "profiles").mkdir()
    _cache(tmp_path)
    found = C.check_tags(tmp_path, docs)
    assert any(f.name == "D37.unresolved_ref" for f in found), [f.message for f in found]


# ── 밖 캐시 «파일» 이 없으면 판정 보류 (Q-373 · [SDD_tag_tool §11.5]<!--r877519856652--> · 2026-12-01) ──
def _no_cache(tmp: Path, body: str) -> list[C.Finding]:
    docs = tmp / "documents"
    docs.mkdir(parents=True, exist_ok=True)
    (docs / "a.md").write_bytes((FM + body).encode("utf-8"))
    return C.check_tags(tmp, docs)


def test_no_outside_cache_defers_instead_of_counting(tmp_path: Path) -> None:
    """깨끗한 clone — 캐시가 없으면 못 푼 번호를 세지 않고 보류로 돌린다."""
    out = _no_cache(tmp_path, "참조만 [없음]<!--r111222333444-->\n")
    assert [f.name for f in out] == ["D37.pending_no_cache"]
    live, pending = C.split_pending(out)
    assert live == [] and len(pending) == 1


def test_empty_cache_file_still_judges(tmp_path: Path) -> None:
    """대조군 — 캐시 «파일» 이 있으면(비어도) 번호마다 판정한다."""
    _cache(tmp_path)
    out = _no_cache(tmp_path, "참조만 [없음]<!--r111222333444-->\n")
    assert [f.name for f in out] == ["D37.unresolved_ref"]


def test_pending_is_one_line_per_check(capsys) -> None:
    """보류는 번호마다가 아니라 검사마다 한 줄이다 — 수를 함께."""
    f = C.finding(C.PENDING_D37, "documents/a.md", 1, "", num="111222333444")
    C.report_pending([f, f, f])
    out = capsys.readouterr().out.strip().splitlines()
    assert out == [MA.rendered("check_docs.pending_no_cache", code="D37", count=3,
                               cache="documents/Tag_external.md")]



# ── 자리 판정 — 링크와 Tag 가 겹치는 자리 (체계 §5.3.1 · v8.111) ──────────


def test_tag_inside_link_text_is_caught(tmp_path: Path) -> None:
    """심은 결함 — 링크의 «표시 글자» 안에 Tag 가 들었다."""
    body = ("## 절 [구성]<!--t478213905566-->\n\n"
            "규격은 [[구성]<!--r478213905566-->](b.md) 가 갖는다\n")
    out = _codes(tmp_path, body)
    assert any(f.name == "D15.tag_in_link_text" for f in out)


def test_tag_and_link_on_same_line_is_quiet(tmp_path: Path) -> None:
    """대조군 — 한 줄에 «따로» 있는 표기와 링크는 잡지 않는다.

    🔴 평평한 중첩 패턴으로 재면 이 자리가 오탐이 된다(2026-08-21 실측).
    """
    body = ("## 절 [구성]<!--t478213905566-->\n\n"
            "[구성]<!--r478213905566--> 를 보라. 자세한 것은 [문서](b.md) 다\n")
    assert _codes(tmp_path, body) == []


ANCHORED = ("---\ntype: reference\nupdated: 2026-08-23\n"
            "status: draft\ntag: t770415503388\n---\n\n# 목적지\n")


def test_link_to_anchored_md_without_key_is_caught(tmp_path: Path) -> None:
    """심은 결함 — 목적지가 `.md` 인데 열쇠가 없다 (체계 §5.3.1 · v8.122).

    🔴 판정 축은 «목적지» 다. 종전의 「표지 낱말 + §번호」는 표기의 «모양» 을 재어
       문서명을 백틱으로 감싸면 그대로 빠져나갔다(2026-08-23 실측 19건).
    """
    (tmp_path / "documents").mkdir(parents=True, exist_ok=True)
    (tmp_path / "documents" / "b.md").write_bytes(ANCHORED.encode("utf-8"))
    out = _codes(tmp_path, "규격은 [체계 §5.6](b.md) 가 갖는다\n")
    assert any(f.name == "D15.md_link_without_key" for f in out)


def test_backtick_marker_does_not_escape(tmp_path: Path) -> None:
    """🔴 옛 축이 새던 자리 — 문서명을 백틱으로 감싸도 잡혀야 한다."""
    (tmp_path / "documents").mkdir(parents=True, exist_ok=True)
    (tmp_path / "documents" / "b.md").write_bytes(ANCHORED.encode("utf-8"))
    out = _codes(tmp_path, "규격은 [`체계` §4.6](b.md) 가 갖는다\n")
    assert any(f.name == "D15.md_link_without_key" for f in out)


def test_link_to_unanchored_md_is_quiet(tmp_path: Path) -> None:
    """대조군 — 닻이 «없는» 목적지는 규격상 «바닥» 이라 대상이 아니다."""
    (tmp_path / "documents").mkdir(parents=True, exist_ok=True)
    (tmp_path / "documents" / "b.md").write_bytes(
        "---\ntype: reference\nupdated: 2026-08-23\nstatus: draft\n---\n\n# 목적지\n"
        .encode("utf-8"))
    assert _codes(tmp_path, "규격은 [체계 §5.6](b.md) 가 갖는다\n") == []


def test_link_with_key_is_quiet(tmp_path: Path) -> None:
    """대조군 — 경로가 붙어도 열쇠가 있으면 정상이다."""
    body = ("## 절 [구성]<!--t478213905566-->\n\n"
            "규격은 [구성](b.md)<!--r478213905566--> 가 갖는다\n")
    assert _codes(tmp_path, body) == []


def test_marker_outside_dictionary_is_quiet(tmp_path: Path) -> None:
    """대조군 — 표지 사전 «밖» 대상은 링크만 써도 된다(닻을 못 심는다)."""
    assert _codes(tmp_path, "절차는 [doc-work](../skills/doc-work/SKILL.md) §2.7 이다\n") == []


def test_backtick_example_is_quiet(tmp_path: Path) -> None:
    """대조군 — 인라인 백틱 안의 «옛 표기 본보기» 는 잡지 않는다 (체계 §5.3.1 · v8.95)."""
    body = ("## 절 [구성]<!--t478213905566-->\n\n"
            "종전 표기는 `[[구성]<!--r478213905566-->](b.md)` 였다\n"
            "그리고 `[체계 §5.6](b.md)` 도 더 쓰지 않는다\n")
    assert _codes(tmp_path, body) == []

def test_강조가_별명과_열쇠_사이에_끼면_잡는다(tmp_path: Path) -> None:
    """`Q-209` 실측 — 화면엔 별명형인데 `TAG` 가 안 맞아 «기계가 못 본다»."""
    body = ("## 절 [구성]<!--t478213905566-->" + chr(10) * 2
            + "| **[구성]**<!--r478213905566--> | 무엇 |" + chr(10))
    fs = _codes(tmp_path, body)
    assert [f.code for f in fs] == ["D15"]
    assert fs[0].name == "D15.text_between_alias_and_key"


def test_강조가_열쇠_밖이면_조용하다(tmp_path: Path) -> None:
    """🔴 대조군 — 고치는 법이 그것이다. 볼드는 열쇠 «밖» 으로 옮긴다."""
    body = ("## 절 [구성]<!--t478213905566-->" + chr(10) * 2
            + "| **[구성]<!--r478213905566-->** | 무엇 |" + chr(10))
    assert _codes(tmp_path, body) == []


# ── 판정 2 의 문 — «열쇠가 있는 줄» 이면 잰다 ([SDD_RM §13.2] · Q-316 · 2026-10-23) ──────────
#   🔴 종전 문은 «정상 Tag 가 있는 줄» 이었다 — 깨진 링크가 홀로 놓이면 문 앞에서 돌아갔다.
#      `--sync-refs` 가 인덱스를 밀어 만든 꼴이 그렇다(2026-10-22 · triangle_game).

ANCHOR_LINE = "## 절 [구성]<!--t478213905566-->\n\n"
UNCLOSED = "대괄호가 «닫히지 않은» 채 열쇠가 붙었다"


def test_홀로_깨진_링크를_잡는다(tmp_path: Path) -> None:
    body = ANCHOR_LINE + "깨진 꼴: [tool_de../tool.mdONG.md)<!--r478213905566--> 끝\n"
    assert any(f.message == UNCLOSED for f in _codes(tmp_path, body))


def test_정상_Tag_와_함께인_깨진_링크도_잡는다(tmp_path: Path) -> None:
    """대조군 — 종전 문으로도 잡히던 꼴. 넓혀도 그대로 잡아야 한다."""
    body = ANCHOR_LINE + "앞 [구성]<!--r478213905566--> · 뒤 [tool_de../tool.mdONG.md)<!--r478213905566-->\n"
    assert any(f.message == UNCLOSED for f in _codes(tmp_path, body))


def test_평문형_열쇠는_조용하다(tmp_path: Path) -> None:
    """괄호 설명 뒤에 열쇠를 단 평문형 — 괄호가 맞아 판정 2 에 걸리지 않는다."""
    body = ANCHOR_LINE + "| **변경 대상** | `SDD_Game` §5.2(여는 자리 표)<!--r478213905566--> |\n"
    assert not any(f.message == UNCLOSED for f in _codes(tmp_path, body))
