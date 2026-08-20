# -*- coding: utf-8 -*-
"""`gen_tags.py` — Tag 사전이 실물을 그대로 비추는가 (체계 §4.3.2).

🔴 재는 것은 «표가 예쁜가» 가 아니라 **무엇을 세고 무엇을 안 세는가** 다.
   코드 펜스 안 예시를 세면 체계 문서가 자기 규격을 적을 때마다 사전이 오염된다.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

NL = chr(10)

REPO = Path(__file__).resolve().parent.parent
GEN = REPO / "scripts" / "gen_tags.py"

ANCHOR = "[구성]<!--t478213905566-->"
REF = "[구성]<!--r478213905566-->"
EMPTY = "아직 심은 Tag 가 없다"


def _repo(tmp: Path, files: dict[str, str]) -> Path:
    docs = tmp / "documents"
    for rel, body in files.items():
        p = docs / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(body.encode("utf-8"))
    return tmp


def _run(root: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(GEN), "--root", str(root), *args],
                          capture_output=True, text=True, encoding="utf-8")


def _dict_of(root: Path) -> Path:
    return root / "documents" / "Tag.md"


def test_repo_without_tags_gets_no_dictionary(tmp_path: Path) -> None:
    """Tag 를 안 쓰는 저장소에 사전을 «만들어 주지» 않는다 — 빈 골격이 된다."""
    root = _repo(tmp_path, {"a.md": "# 없다\n"})
    assert _run(root).returncode == 0
    assert not _dict_of(root).exists()


def test_existing_dictionary_empties_when_anchors_go(tmp_path: Path) -> None:
    """한 번 생긴 사전은 «빈 표» 로 남는다 — 지우면 그 자리가 사라진다."""
    root = _repo(tmp_path, {"a.md": "# 문서\n\n## 절 " + ANCHOR + "\n"})
    _run(root)
    (root / "documents" / "a.md").write_bytes("# 문서\n".encode("utf-8"))
    _run(root)
    assert EMPTY in _dict_of(root).read_text(encoding="utf-8")


def test_anchor_is_collected(tmp_path: Path) -> None:
    root = _repo(tmp_path, {"a.md": "# 문서\n\n## 어떤 절 " + ANCHOR + "\n\n본문.\n"})
    _run(root)
    out = _dict_of(root).read_text(encoding="utf-8")
    assert "478213905566" in out and "구성" in out


def test_fenced_example_is_not_collected(tmp_path: Path) -> None:
    """코드 펜스 안은 «예시» 다 — 세면 규격 문서가 자기를 오염시킨다."""
    body = "# 문서\n\n```markdown\n## 예시 " + ANCHOR + "\n```\n"
    root = _repo(tmp_path, {"a.md": body})
    _run(root)
    assert not _dict_of(root).exists()


def test_reference_count(tmp_path: Path) -> None:
    root = _repo(tmp_path, {
        "a.md": "# 원문\n\n## 절 " + ANCHOR + "\n",
        "b.md": "# 참조\n\n하나 " + REF + "\n\n둘 " + REF + "\n",
    })
    _run(root)
    assert "| 2 |" in _dict_of(root).read_text(encoding="utf-8")


def test_check_is_quiet_when_current(tmp_path: Path) -> None:
    root = _repo(tmp_path, {"a.md": "# 문서\n\n## 절 " + ANCHOR + "\n"})
    _run(root)
    assert _run(root, "--check").returncode == 0


def test_check_fails_when_stale(tmp_path: Path) -> None:
    """시험이 성립하는지 — 어긋나면 «실제로» 1 로 죽어야 한다."""
    root = _repo(tmp_path, {"a.md": "# 문서\n\n## 절 " + ANCHOR + "\n"})
    _run(root)
    (root / "documents" / "b.md").write_bytes(
        "# 둘\n\n## 다른 절 [마감]<!--t903117264480-->\n".encode("utf-8"))
    assert _run(root, "--check").returncode == 1


def test_rename_propagates_the_alias(tmp_path: Path) -> None:
    root = _repo(tmp_path, {
        "a.md": "# 원문\n\n## 절 " + ANCHOR + "\n",
        "b.md": "# 참조\n\n[틀린별명]<!--r478213905566-->\n",
    })
    assert _run(root, "--rename").returncode == 0
    assert REF in (root / "documents" / "b.md").read_text(encoding="utf-8")


def test_short_or_hyphenated_numbers_are_ignored(tmp_path: Path) -> None:
    """규격 밖 표기는 사전에 들이지 않는다 — 검사 D15 가 따로 잡는다."""
    root = _repo(tmp_path, {
        "a.md": "# 문서\n\n## 짧다 [x]<!--t47821390556-->\n\n## 하이픈 [y]<!--t478213-905566-->\n",
    })
    _run(root)
    assert not _dict_of(root).exists()


def test_written_as_lf(tmp_path: Path) -> None:
    """Windows 에서 CRLF 로 되쓰면 매번 «갱신» 이 된다."""
    root = _repo(tmp_path, {"a.md": "# 문서\n\n## 절 " + ANCHOR + "\n"})
    _run(root)
    assert b"\r\n" not in _dict_of(root).read_bytes()


def test_section_title_is_recorded(tmp_path: Path) -> None:
    """어느 «절» 에 있는지 사전이 밝힌다 — 파일만으로는 못 찾는다."""
    root = _repo(tmp_path, {"a.md": "# 문서\n\n## 3.7.3 문서 구성 " + ANCHOR + "\n\n본문.\n"})
    _run(root)
    assert "3.7.3 문서 구성" in _dict_of(root).read_text(encoding="utf-8")


def test_anchor_markup_is_stripped_from_the_section_cell(tmp_path: Path) -> None:
    """절 칸에 닻 표기를 그대로 두면 별명이 두 번 보인다."""
    root = _repo(tmp_path, {"a.md": "# 문서\n\n## 3.7.3 문서 구성 " + ANCHOR + "\n"})
    _run(root)
    assert "<!--t478213905566-->" not in _dict_of(root).read_text(encoding="utf-8")


def test_section_falls_back_when_no_heading(tmp_path: Path) -> None:
    """제목 없이 문장에 붙은 닻도 사전에 든다."""
    root = _repo(tmp_path, {"a.md": "닻만 있는 문장 " + ANCHOR + "\n"})
    _run(root)
    assert "478213905566" in _dict_of(root).read_text(encoding="utf-8")


def _second(root: Path, rel: str) -> Path:
    p = root / "documents" / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes("---\ntype: tag_index\nupdated: 2026-08-18\nstatus: reviewed\n---\n".encode("utf-8"))
    return p


def test_all_discovered_dictionaries_are_written(tmp_path: Path) -> None:
    """사람이 둔 자리도 대상이 된다 — 선언이 아니라 발견이다 (SR-53)."""
    root = _repo(tmp_path, {"sub/a.md": "# 문서\n\n## 절 " + ANCHOR + "\n"})
    second = _second(root, "sub/Tag.md")
    _run(root)
    assert "478213905566" in _dict_of(root).read_text(encoding="utf-8")
    assert "478213905566" in second.read_text(encoding="utf-8")


def test_only_the_file_column_differs(tmp_path: Path) -> None:
    """파일 열만 그 사전 자리 기준이고 나머지는 «같다»."""
    root = _repo(tmp_path, {"sub/a.md": "# 문서\n\n## 어떤 절 " + ANCHOR + "\n"})
    second = _second(root, "sub/Tag.md")
    _run(root)
    top_row = [l for l in _dict_of(root).read_text(encoding="utf-8").split("\n") if "구성" in l and "|" in l][0]
    sub_row = [l for l in second.read_text(encoding="utf-8").split("\n") if "구성" in l and "|" in l][0]
    assert top_row != sub_row
    # 파일 열을 «자리» 가 아니라 «내용» 으로 고른다 — 열이 늘면 자리가 밀린다(v8.105)
    strip = lambda r: [c for c in r.split("|") if "](" not in c]
    assert strip(top_row) == strip(sub_row)


def test_nested_dictionary_uses_a_relative_path(tmp_path: Path) -> None:
    root = _repo(tmp_path, {"sub/a.md": "# 문서\n\n## 절 " + ANCHOR + "\n"})
    second = _second(root, "sub/Tag.md")
    _run(root)
    # 표시 텍스트는 «파일명» 이고 링크 대상만 그 사전 자리 기준이다
    assert "[a.md](a.md)" in second.read_text(encoding="utf-8")
    assert "[a.md](sub/a.md)" in _dict_of(root).read_text(encoding="utf-8")


def test_check_fails_when_one_dictionary_is_broken(tmp_path: Path) -> None:
    """하나만 망가뜨려도 exit 1 — 사전마다 기대값을 따로 잰다."""
    root = _repo(tmp_path, {"sub/a.md": "# 문서\n\n## 절 " + ANCHOR + "\n"})
    second = _second(root, "sub/Tag.md")
    _run(root)
    assert _run(root, "--check").returncode == 0
    second.write_bytes(second.read_text(encoding="utf-8").replace("구성", "틀림").encode("utf-8"))
    assert _run(root, "--check").returncode == 1


def test_top_dictionary_is_made_even_if_only_a_nested_one_exists(tmp_path: Path) -> None:
    """정본이 없으면 만든다 — 없으면 어디서도 못 찾는 저장소가 된다."""
    root = _repo(tmp_path, {"sub/a.md": "# 문서\n\n## 절 " + ANCHOR + "\n"})
    _second(root, "sub/Tag.md")
    _run(root)
    assert _dict_of(root).exists()


def test_tracking_ids_are_collected(tmp_path: Path) -> None:
    """추적 ID 의 «정의처» 를 계열마다 다른 모양에서 뽑는다 (SR-54)."""
    root = _repo(tmp_path, {
        "SyRS/SyRS.md": "# 요구\n\n## 1. 기능\n\n| **SR-99** | 무엇 | 검증 |\n",
        "OCD/OCD.md": "# 운용\n\n### OC-0009 · 어떤 시나리오\n",
        "SDD/x_design.md": "# 설계\n\n## 2. 어떤 절 (DD-XX-07)\n",
        "Decisions/ADR-9999_x.md": "---\ntype: decision\nid: ADR-9999\nstatus: accepted\n---\n\n# ADR\n",
    })
    _run(root)
    out = _dict_of(root).read_text(encoding="utf-8")
    for ident in ("SR-99", "OC-0009", "DD-XX-07", "ADR-9999"):
        assert ident in out, ident


def test_ids_have_no_anchor_in_the_document(tmp_path: Path) -> None:
    """닻을 심지 않는다 — ID 는 그 자체가 유일한 이름이다."""
    root = _repo(tmp_path, {"SyRS/SyRS.md": "# 요구\n\n| **SR-99** | 무엇 | 검증 |\n"})
    _run(root)
    assert "<!--t" not in (root / "documents" / "SyRS" / "SyRS.md").read_text(encoding="utf-8")


def test_id_numbers_are_stable_across_runs(tmp_path: Path) -> None:
    """번호를 매번 새로 뽑으면 사전이 매번 바뀐다."""
    root = _repo(tmp_path, {"SyRS/SyRS.md": "# 요구\n\n| **SR-99** | 무엇 | 검증 |\n"})
    _run(root)
    first = _dict_of(root).read_text(encoding="utf-8")
    _run(root)
    assert _dict_of(root).read_text(encoding="utf-8") == first


def test_id_reference_count_excludes_the_definition(tmp_path: Path) -> None:
    """정의처 한 번은 «인용» 이 아니다."""
    root = _repo(tmp_path, {
        "SyRS/SyRS.md": "# 요구\n\n| **SR-99** | 무엇 | 검증 |\n",
        "b.md": "# 다른 문서\n\nSR-99 를 두 번 — SR-99\n",
    })
    _run(root)
    row = [l for l in _dict_of(root).read_text(encoding="utf-8").split("\n") if l.startswith("| SR-99 ")][0]
    assert row.rstrip().endswith("| 2 |")


def test_withdrawn_id_is_not_collected(tmp_path: Path) -> None:
    """취소선으로 철회한 요구는 정의처가 아니다."""
    root = _repo(tmp_path, {"SyRS/SyRS.md": "# 요구\n\n| ~~`SR-98`~~ | 철회 | — |\n"})
    _run(root)
    assert not _dict_of(root).exists()


ID_ROW = "| **SR-99** | 이런 요구 |"


def test_duplicate_id_definition_is_reported(tmp_path: Path) -> None:
    """같은 ID 가 두 곳에서 정의되면 «조용히» 버리지 않는다.

    🔴 사전은 첫 자리만 담는다 — 경고가 없으면 나머지 정의처가
       **없는 것처럼** 보인다. 사전이 틀리는 것보다 조용한 것이 더 위험하다.
    """
    doc = "## 1. 요구" + NL + NL + ID_ROW + NL
    root = _repo(tmp_path, {"SyRS/a.md": doc, "SyRS/b.md": doc})
    r = _run(root)
    assert r.returncode == 1
    assert "SR-99" in r.stderr
    assert "SyRS/a.md" in r.stderr and "SyRS/b.md" in r.stderr


def test_single_id_definition_is_quiet(tmp_path: Path) -> None:
    """정의처가 하나면 아무 말도 하지 않는다 — 경보 피로를 만들지 않는다."""
    root = _repo(tmp_path, {"SyRS/a.md": "## 1. 요구" + NL + NL + ID_ROW + NL})
    r = _run(root)
    assert r.returncode == 0
    assert "두 곳" not in r.stderr


def test_citation_outside_the_home_is_not_the_definition(tmp_path: Path) -> None:
    """이행 표의 인용을 정의처로 삼지 않는다 — 계열마다 «집» 이 있다.

    🔴 집이 없으면 rglob 순서가 정의처를 정한다 — `Implementation/` 이 `SyRS/` 보다
       먼저 읽혀 인용이 정의로 둔갑한다(실측 15건).
    """
    row = "| **SR-99** | 이런 요구 |"
    root = _repo(tmp_path, {
        "Implementation/x/feature_plan.md": "## 1. 이 층이 이행하는 요구" + NL + NL + row + NL,
        "SyRS/SyRS.md": "## 2. 품질 요구" + NL + NL + row + NL,
    })
    r = _run(root)
    assert r.returncode == 0, r.stderr
    line = [l for l in _dict_of(root).read_text(encoding="utf-8").split(NL)
            if l.startswith("| SR-99 ")][0]
    assert "SyRS.md" in line and "feature_plan" not in line
    assert "품질 요구" in line


SEC = "## 3.7.3 작업 문서 3종 [구성]<!--t478213905566-->"


def _with_skill(tmp: Path, skill_body: str) -> Path:
    """체계 문서 하나와 `skills/` 하나를 갖춘 저장소."""
    root = _repo(tmp, {"documentation_system/03b.md": SEC + "\n"})
    p = root / "skills" / "x" / "SKILL.md"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(skill_body.encode("utf-8"))
    return root


def _skill_text(root: Path) -> str:
    return (root / "skills" / "x" / "SKILL.md").read_text(encoding="utf-8")


def test_name_is_added_when_missing(tmp_path: Path) -> None:
    """이름이 없으면 붙인다 — 절 번호가 열쇠이고 이름은 파생값이다."""
    root = _with_skill(tmp_path, "규모를 재지 않는다 (체계 §3.7.3)\n")
    r = _run(root, "--sync-skills")
    assert r.returncode == 0, r.stderr
    assert "체계 §3.7.3[구성]<!--r478213905566-->" in _skill_text(root)


def test_wrong_name_is_corrected(tmp_path: Path) -> None:
    """이름이 틀리면 고친다 — 사전이 정본이다."""
    root = _with_skill(tmp_path, "규모를 재지 않는다 (체계 §3.7.3[옛이름])\n")
    _run(root, "--sync-skills")
    t = _skill_text(root)
    assert "체계 §3.7.3[구성]<!--r478213905566-->" in t and "옛이름" not in t


def test_sync_is_idempotent(tmp_path: Path) -> None:
    """🔴 이미 맞으면 «안 건드린다» — 이 시험이 없으면 매번 다시 쓰는 구현도 통과한다."""
    root = _with_skill(tmp_path, "규모를 재지 않는다 (체계 §3.7.3[구성]<!--r478213905566-->)\n")
    r = _run(root, "--sync-skills")
    assert "이미 맞다" in r.stdout
    assert _run(root, "--check").returncode == 0


def test_section_without_an_anchor_is_skipped_quietly(tmp_path: Path) -> None:
    """🔴 닻이 없는 절은 «대상이 아니다» — 조용히 건너뛴다.

    폐기 번호(체계 §8·§9)가 실물에 53건 있고 고칠 수 없다.
    울리면 매 실행이 실패해 체계 §6 의 경보 피로가 된다(2026-08-18).
    """
    root = _with_skill(tmp_path, "옛 번호 (체계 §9.9)\n")
    r = _run(root, "--sync-refs")
    assert r.returncode == 0, r.stderr
    assert "9.9" not in r.stderr


def test_repo_without_skills_stays_quiet(tmp_path: Path) -> None:
    """🔴 `skills/` 가 없는 저장소는 조용해야 한다 — 울면 경보 피로다(체계 §6).

    이 시험이 없으면 «무조건 우는» 구현도 통과한다.
    """
    root = _repo(tmp_path, {"documentation_system/03b.md": SEC + "\n"})
    r = _run(root, "--sync-skills")
    assert r.returncode == 0
    assert "이미 맞다" in r.stdout

def test_section_number_follows_the_hidden_key(tmp_path: Path) -> None:
    """🔴 절이 이사하면 «절 번호까지» 따라 바뀐다 — 열쇠가 숨은 번호이기 때문이다.

    이 시험이 없으면 «이름만 고치는» 구현도 통과한다. 그러면 보이는 번호가
    조용히 틀린 채 남는다(2026-08-18 사용자 지적).
    """
    moved = "## 9.9 옮겨간 자리 [구성]<!--t478213905566-->"
    root = _repo(tmp_path, {"documentation_system/03b.md": moved + "\n"})
    p = root / "skills" / "x" / "SKILL.md"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(("옛 자리 (체계 §3.7.3[구성]<!--r478213905566-->)\n").encode("utf-8"))
    _run(root, "--sync-skills")
    t = p.read_text(encoding="utf-8")
    assert "체계 §9.9[구성]<!--r478213905566-->" in t, t

def test_dead_hidden_key_is_reported(tmp_path: Path) -> None:
    """열쇠가 사전에 없으면 «가리킬 곳이 없다» — 절 번호가 살아 있어도 그렇다."""
    root = _with_skill(tmp_path, "옛 참조 (체계 §3.7.3[구성]<!--r999999999999-->)\n")
    r = _run(root, "--sync-skills")
    assert r.returncode == 1
    assert "999999999999" in r.stderr


def test_record_row_is_left_alone(tmp_path: Path) -> None:
    """🔴 「대상」 머리글 행은 «그때 무엇을 고쳤나» 의 기록이다 — 갱신하면 이력이 거짓이 된다.

    작업 원칙 `WP-21` · 체계 §5.2.1. 이 시험이 없으면 «전부 붙이는» 구현도 통과한다.
    """
    row = "| **대상** | `체계 §3.7.3` |"
    root = _repo(tmp_path, {"documentation_system/03b.md": SEC + "\n",
                            "Changelog/c.md": row + "\n"})
    _run(root, "--sync-refs")
    kept = (root / "documents" / "Changelog" / "c.md").read_text(encoding="utf-8")
    assert kept.strip() == row, kept


def test_the_dictionary_itself_is_not_touched(tmp_path: Path) -> None:
    """`Tag.md` 는 생성물이다 — 손대면 다음 생성과 어긋난다."""
    root = _repo(tmp_path, {"documentation_system/03b.md": SEC + "\n"})
    idx = root / "documents" / "Tag.md"
    idx.write_bytes(("본문 (체계 §3.7.3)\n").encode("utf-8"))
    _run(root, "--sync-refs")
    assert "[구성]" not in idx.read_text(encoding="utf-8")


def test_documents_are_synced_too(tmp_path: Path) -> None:
    """`documents/` 의 참조도 대상이다 — 박제·갱신형을 가리지 않는다(2026-08-18 사용자 결정)."""
    root = _repo(tmp_path, {"documentation_system/03b.md": SEC + "\n",
                            "Works/w/walkthrough.md": "본다 (체계 §3.7.3)\n"})
    _run(root, "--sync-refs")
    t = (root / "documents" / "Works" / "w" / "walkthrough.md").read_text(encoding="utf-8")
    assert "체계 §3.7.3[구성]<!--r478213905566-->" in t, t


def test_profiles_and_directives_are_synced(tmp_path: Path) -> None:
    """🔴 배포되는 자리는 전부 대상이다 — 그 자리에는 사전이 없다(체계 §4.3.2 · `DD-DS-06`).

    `skills/` 만 대상이던 시절 `profiles/`·`directives/` 가 «같은 조건인데» 빠져 있었다.
    이 시험이 없으면 대상 목록이 조용히 줄어도 아무도 모른다.
    """
    root = _repo(tmp_path, {"documentation_system/03b.md": SEC + NL})
    (root / "profiles" / "workspace").mkdir(parents=True)
    (root / "profiles" / "workspace" / "CLAUDE.template.md").write_bytes(
        ("규칙 전문은 체계 §3.7.3 이 갖는다." + NL).encode("utf-8"))
    (root / "directives").mkdir()
    (root / "directives" / "common.md").write_bytes(
        ("자세한 것은 체계 §3.7.3 이다." + NL).encode("utf-8"))

    _run(root, "--sync-refs")

    want = "체계 §3.7.3[구성]<!--r478213905566-->"
    tpl = (root / "profiles" / "workspace" / "CLAUDE.template.md").read_text(encoding="utf-8")
    com = (root / "directives" / "common.md").read_text(encoding="utf-8")
    assert want in tpl, tpl
    assert want in com, com


def test_skip_mark_leaves_the_line_alone(tmp_path: Path) -> None:
    """🔴 «예시» 는 가리킴이 아니다 — 사람이 붙인 제외 표시를 도구가 지킨다(체계 §4.3.2).

    규칙을 «가르치는» 문서의 본보기에 열쇠가 붙으면 그 예시가 규격과 어긋난다.
    실제로 `v8.91` 을 쓰는 동안 그 일이 났다(2026-08-19).
    """
    line = "| 다른 문서의 절 | `체계 §3.7.3` |   <!--tag:skip-->"
    root = _repo(tmp_path, {"documentation_system/03b.md": SEC + NL})
    (root / "profiles").mkdir()
    (root / "profiles" / "style.md").write_bytes((line + NL).encode("utf-8"))

    _run(root, "--sync-refs")

    kept = (root / "profiles" / "style.md").read_text(encoding="utf-8")
    assert kept.strip() == line, kept


def test_skip_mark_is_line_scoped(tmp_path: Path) -> None:
    """제외는 «그 줄» 뿐이다 — 같은 파일의 다른 줄은 그대로 맞춘다."""
    body = ("예시: `체계 §3.7.3`   <!--tag:skip-->" + NL
            + "가리킴: 체계 §3.7.3 을 본다." + NL)
    root = _repo(tmp_path, {"documentation_system/03b.md": SEC + NL})
    (root / "profiles").mkdir()
    (root / "profiles" / "mixed.md").write_bytes(body.encode("utf-8"))

    _run(root, "--sync-refs")

    out = (root / "profiles" / "mixed.md").read_text(encoding="utf-8").split(NL)
    assert out[0].endswith("<!--tag:skip-->") and "[구성]" not in out[0], out[0]
    assert "체계 §3.7.3[구성]<!--r478213905566-->" in out[1], out[1]


def test_anchors_outside_documents_are_collected(tmp_path: Path) -> None:
    """🔴 닻은 `documents/` 밖에도 있다 — `WP` 의 집은 `profiles/` 다(체계 §4.3.2 · v8.92).

    이 시험이 없으면 범위가 조용히 좁아져도 «사전이 비었을 뿐» 로 보인다.
    """
    root = _repo(tmp_path, {"documentation_system/03b.md": SEC + NL})
    (root / "profiles" / "workspace").mkdir(parents=True)
    (root / "profiles" / "workspace" / "CLAUDE.template.md").write_bytes(
        ("23. **WP-31**[WP-31]<!--t910000000031--> 규칙을 먼저 본다" + NL).encode("utf-8"))

    _run(root)

    d = _dict_of(root).read_text(encoding="utf-8")
    assert "WP-31" in d, d
    assert "../profiles/workspace/CLAUDE.template.md" in d, d


def test_anchor_wins_over_declaration_shape(tmp_path: Path) -> None:
    """🔴 «닻 우선» — 닻이 심긴 ID 를 선언 모양으로 다시 담지 않는다.

    두 갈래가 같은 ID 를 담으면 사전에 행이 둘 생기고 참조 수가 갈라진다.
    """
    row = "| **SR-53**[SR-53]<!--t500305489772--> | 다중 사전을 처리한다 |"
    root = _repo(tmp_path, {"documentation_system/03b.md": SEC + NL,
                            "SyRS/SyRS.md": row + NL})
    _run(root)
    d = _dict_of(root).read_text(encoding="utf-8")
    assert d.count("| SR-53 |") == 1, d


def test_adr_is_found_by_its_heading(tmp_path: Path) -> None:
    """`ADR` 은 frontmatter 에 주석을 못 넣는다 — 정의처를 **H1 제목**에서도 읽는다(v8.92)."""
    body = ("---" + NL + "type: decision" + NL + "id: ADR-0099" + NL + "---" + NL + NL
            + "# ADR-0099 · 무엇을 정했나" + NL)
    root = _repo(tmp_path, {"documentation_system/03b.md": SEC + NL,
                            "Decisions/0099_x.md": body})
    _run(root)
    d = _dict_of(root).read_text(encoding="utf-8")
    assert d.count("| ADR-0099 |") == 1, d


ID_DEF = "| **SR-53**[SR-53]<!--t500305489772--> | 다중 사전을 처리한다 |"


def test_id_citation_gets_a_key(tmp_path: Path) -> None:
    """🔴 추적 ID 인용에도 열쇠를 붙인다(2026-08-19 결정 · 체계 §4.3.2).

    근거는 «합류» 다 — 다른 저장소의 같은 ID 와 겹칠 때 번호가 둘을 가른다.
    세 형태(백틱 · 평문 · 볼드)를 함께 잰다 — 하나만 되면 나머지가 조용히 남는다.
    """
    body = "SR-53 과 **SR-53** 를 본다. `SR-53` 은 코드 span 이라 손대지 않는다." + NL
    root = _repo(tmp_path, {"documentation_system/03b.md": SEC + NL,
                            "SyRS/SyRS.md": ID_DEF + NL, "a.md": body})
    _run(root, "--sync-refs")
    out = (root / "documents" / "a.md").read_text(encoding="utf-8")
    assert out.count("[SR-53]<!--r500305489772-->") == 2, out
    assert "**SR-53**[SR-53]<!--r500305489772-->" in out, out
    # 🔴 코드 span 안은 «화면에 그대로 보인다» — 열쇠를 넣지 않는다(2026-08-19)
    assert "`SR-53`" in out and "`SR-53[" not in out, out


def test_id_definition_site_is_untouched(tmp_path: Path) -> None:
    """🔴 정의처는 손대지 않는다 — 뒤에 `<!--t…-->` 가 오면 그 자리가 원문이다."""
    root = _repo(tmp_path, {"documentation_system/03b.md": SEC + NL,
                            "SyRS/SyRS.md": ID_DEF + NL})
    _run(root, "--sync-refs")
    kept = (root / "documents" / "SyRS" / "SyRS.md").read_text(encoding="utf-8")
    assert kept.strip() == ID_DEF, kept


def test_unknown_id_is_not_keyed(tmp_path: Path) -> None:
    """사전에 없는 ID 는 «붙이지 않는다» — 없는 것을 가리키게 만들면 안 된다."""
    root = _repo(tmp_path, {"documentation_system/03b.md": SEC + NL,
                            "SyRS/SyRS.md": ID_DEF + NL, "a.md": "없는 것 SR-99 다." + NL})
    _run(root, "--sync-refs")
    out = (root / "documents" / "a.md").read_text(encoding="utf-8")
    assert out.strip() == "없는 것 SR-99 다.", out


def test_design_id_beside_a_requirement_id(tmp_path: Path) -> None:
    """🔴 설계 항목은 요구 ID 와 «병기» 된다 — 괄호 안 어디서든 잡는다(체계 §4.2.5 · v8.94).

    「여는 괄호 바로 뒤」만 인정하던 시절 `DD-RM-03`·`DD-RM-04` 가 사전에 못 들어갔고,
    사전에 없으니 닻을 심을 목록에도 없어 **빈자리가 스스로를 감췄다**.
    """
    head = "### 3.9 hook `H8` — 마감 시점 (`SR-32` · DD-RM-04)"
    root = _repo(tmp_path, {"documentation_system/03b.md": SEC + NL,
                            "SDD/rule_monitoring/03c.md": head + NL})
    _run(root)
    d = _dict_of(root).read_text(encoding="utf-8")
    assert "| DD-RM-04 |" in d, d


def test_design_id_in_body_is_not_a_definition(tmp_path: Path) -> None:
    """대조군 — 본문의 `(DD-RM-04)` 는 인용이다. 절 제목에서만 거둔다."""
    root = _repo(tmp_path, {"documentation_system/03b.md": SEC + NL,
                            "SDD/rule_monitoring/03c.md": "본문에 (DD-RM-04) 가 있다." + NL})
    _run(root)
    d = _dict_of(root).read_text(encoding="utf-8")
    assert "| DD-RM-04 |" not in d, d


def test_section_number_inside_code_span_is_updated(tmp_path: Path) -> None:
    """🔴 코드 span 안의 «절 번호» 도 따라간다 — 열쇠는 span 밖에 있다(v8.96).

    `v8.95` 가 열쇠를 밖으로 뺀 뒤, span 안 번호가 «갱신되지 않는» 자리가 161건 생겼다.
    열쇠가 밖에 있으니 그것으로 지금 번호를 찾아 안을 맞춘다.
    """
    moved = "### 9.9 옮긴 자리 [구성]<!--t478213905566-->"
    body = "본문 `체계 §3.7.3`[구성]<!--r478213905566--> 을 본다." + NL
    root = _repo(tmp_path, {"documentation_system/03b.md": moved + NL, "a.md": body})
    _run(root, "--sync-refs")
    out = (root / "documents" / "a.md").read_text(encoding="utf-8")
    assert "`체계 §9.9`[구성]<!--r478213905566-->" in out, out
    assert "<!--" not in out.split("`")[1], out      # span «안» 에는 주석이 없다

# ── 파일 참조 — 경로가 «파생값» 이다 (체계 §4.3.2 · v8.103) ──────────────

FILE_ANCHOR = "[tag_tool_design]<!--t700000000001-->"
FILE_REF = "<!--r700000000001-->"


def test_file_path_is_repaired_from_the_dictionary(tmp_path: Path) -> None:
    """틀린 경로를 사전이 고친다 — 열쇠가 정본이다."""
    root = _repo(tmp_path, {
        "SDD/tool.md": f"# 도구 {FILE_ANCHOR}{NL}",
        "Works/x/plan.md": f"# 계획{NL}{NL}[tag_tool_design](../../WRONG.md){FILE_REF}{NL}",
    })
    _run(root, "--sync-refs")
    got = (root / "documents" / "Works" / "x" / "plan.md").read_text(encoding="utf-8")
    assert "(../../SDD/tool.md)" in got
    assert "WRONG" not in got


def test_moving_the_file_does_not_touch_the_referrer(tmp_path: Path) -> None:
    """파일이 움직여도 «가리키는 쪽» 을 손으로 고치지 않는다."""
    root = _repo(tmp_path, {
        "SDD/tool.md": f"# 도구 {FILE_ANCHOR}{NL}",
        "Works/x/plan.md": f"# 계획{NL}{NL}[tag_tool_design](../../SDD/tool.md){FILE_REF}{NL}",
    })
    _run(root, "--sync-refs")
    moved = root / "documents" / "SDD" / "sub"
    moved.mkdir(parents=True)
    (root / "documents" / "SDD" / "tool.md").rename(moved / "tool.md")
    _run(root, "--sync-refs")
    got = (root / "documents" / "Works" / "x" / "plan.md").read_text(encoding="utf-8")
    assert "(../../SDD/sub/tool.md)" in got


def test_section_anchor_is_not_a_file_anchor(tmp_path: Path) -> None:
    """제목 층이 깊으면 절 닻이다 — 파일 색인에 들어가지 않는다."""
    root = _repo(tmp_path, {
        "SDD/tool.md": f"# 도구{NL}{NL}## 2.1 안쪽 {FILE_ANCHOR}{NL}",
        "Works/x/plan.md": f"# 계획{NL}{NL}[tag_tool_design](../../WRONG.md){FILE_REF}{NL}",
    })
    r = _run(root, "--sync-refs")
    got = (root / "documents" / "Works" / "x" / "plan.md").read_text(encoding="utf-8")
    assert "WRONG" in got, "절 닻으로 경로를 고치면 안 된다"
    assert "파일 열쇠" in (r.stdout + r.stderr)


def test_path_rewrite_is_idempotent(tmp_path: Path) -> None:
    """맞는 경로는 다시 쓰지 않는다."""
    root = _repo(tmp_path, {
        "SDD/tool.md": f"# 도구 {FILE_ANCHOR}{NL}",
        "Works/x/plan.md": f"# 계획{NL}{NL}[tag_tool_design](../../SDD/tool.md){FILE_REF}{NL}",
    })
    _run(root, "--sync-refs")
    before = (root / "documents" / "Works" / "x" / "plan.md").read_bytes()
    r = _run(root, "--sync-refs")
    after = (root / "documents" / "Works" / "x" / "plan.md").read_bytes()
    assert before == after
    assert "이미 맞다" in (r.stdout + r.stderr)


def test_plain_section_reference_still_works(tmp_path: Path) -> None:
    """경로 없는 표기는 그대로다 — 확장이 하위호환이다."""
    root = _repo(tmp_path, {
        "documentation_system/spec.md": f"# 규격{NL}{NL}### 3.7 절 {ANCHOR}{NL}",
        "Works/x/plan.md": f"# 계획{NL}{NL}체계 §9.9{REF}{NL}",
    })
    _run(root, "--sync-refs")
    got = (root / "documents" / "Works" / "x" / "plan.md").read_text(encoding="utf-8")
    assert f"체계 §3.7{REF}" in got

# ── 사전의 «사람 입력» 두 열 (체계 §4.3.2 · v8.105) ────────────────────

def _row_of(path: Path, alias: str) -> list[str]:
    import re
    for line in path.read_text(encoding="utf-8").split(NL):
        if re.match(rf"\| {re.escape(alias)} \| `\d{{12,}}` \|", line):
            return [c.strip() for c in line.split("|")[1:-1]]
    raise AssertionError(f"{alias} 행이 없다")


def test_dictionary_has_two_human_columns(tmp_path: Path) -> None:
    """열이 일곱이고 사람 칸 둘은 «빈 채로» 태어난다 — 지어내지 않는다."""
    root = _repo(tmp_path, {"a.md": f"# 문서{NL}{NL}## 3.7 절 {ANCHOR}{NL}"})
    _run(root)
    cells = _row_of(_dict_of(root), "구성")
    assert len(cells) == 7
    assert cells[2] == "" and cells[3] == ""


def test_human_columns_survive_regeneration(tmp_path: Path) -> None:
    """사람이 쓴 두 열은 다시 만들어도 «살아남는다»."""
    root = _repo(tmp_path, {"a.md": f"# 문서{NL}{NL}## 3.7 절 {ANCHOR}{NL}"})
    _run(root)
    d = _dict_of(root)
    d.write_bytes(d.read_text(encoding="utf-8")
                  .replace("| 구성 | `478213905566` |  |  |",
                           "| 구성 | `478213905566` | 체계 | 자동 |")
                  .encode("utf-8"))
    _run(root)
    # 별명이 「문서명 + 절」로 바뀐다 — 사람이 쓴 두 열은 «번호» 로 따라온다
    cells = _row_of(d, "체계 §3.7")
    assert cells[2] == "체계" and cells[3] == "자동"


def test_human_columns_flow_to_the_second_dictionary(tmp_path: Path) -> None:
    """정본은 «최상위» 하나다 — 아래 사전은 그것을 파생한다."""
    root = _repo(tmp_path, {"sub/a.md": f"# 문서{NL}{NL}## 3.7 절 {ANCHOR}{NL}"})
    second = _second(root, "sub/Tag.md")
    _run(root)
    d = _dict_of(root)
    d.write_bytes(d.read_text(encoding="utf-8")
                  .replace("| 구성 | `478213905566` |  |  |",
                           "| 구성 | `478213905566` | 체계 | 자동 |")
                  .encode("utf-8"))
    _run(root)
    assert _row_of(second, "체계 §3.7")[2] == "체계"


def test_old_five_column_dictionary_is_not_misread(tmp_path: Path) -> None:
    """옛 5열 사전의 「파일·절」을 사람 입력으로 «오인하지 않는다».

    🔴 2026-08-20 실사고 — 위치로만 읽어 행이 통째로 겹쳐 쓰였다.
    """
    root = _repo(tmp_path, {"a.md": f"# 문서{NL}{NL}## 3.7 절 {ANCHOR}{NL}"})
    d = _dict_of(root)
    d.parent.mkdir(parents=True, exist_ok=True)
    d.write_bytes((f"---{NL}type: tag_index{NL}updated: 2026-08-18{NL}"
                   f"status: reviewed{NL}---{NL}{NL}"
                   f"| 별명 | 번호 | 파일 | 절 | 참조 |{NL}"
                   f"|---|---|---|---|--:|{NL}"
                   f"| 구성 | `478213905566` | [a.md](a.md) | 3.7 절 | 0 |{NL}"
                   ).encode("utf-8"))
    _run(root)
    cells = _row_of(d, "구성")
    assert cells[2] == "", f"파일 열을 문서명으로 읽었다: {cells[2]!r}"
    assert cells[3] == "", f"절 열을 auto 로 읽었다: {cells[3]!r}"
    assert "](" in cells[4], "파일 열이 제자리에 없다"

# ── 별명 생성기 (체계 §4.3.2 · v8.105 · DD-DS-09) ──────────────────────

def _set_human(root: Path, alias: str, doc: str, auto: str) -> None:
    d = _dict_of(root)
    txt = d.read_text(encoding="utf-8")
    hit = [l for l in txt.split(NL) if l.startswith(f"| {alias} |")]
    assert hit, f"{alias} 행이 없다"
    parts = hit[0].split("|")
    parts[3], parts[4] = f" {doc} ", f" {auto} "
    d.write_bytes(txt.replace(hit[0], "|".join(parts)).encode("utf-8"))


def test_auto_alias_is_docname_plus_section(tmp_path: Path) -> None:
    """`auto` 가 자동이면 별명이 「문서명 + 절」이 된다."""
    root = _repo(tmp_path, {"a.md": f"# 문서{NL}{NL}## 3.7 절 {ANCHOR}{NL}"})
    _run(root)
    _set_human(root, "구성", "체계", "자동")
    _run(root)
    assert _row_of(_dict_of(root), "체계 §3.7")[2] == "체계"


def test_manual_alias_is_left_alone(tmp_path: Path) -> None:
    """«수동» 은 손대지 않는다 — 추적 ID 가 그것이다."""
    root = _repo(tmp_path, {"a.md": f"# 문서{NL}{NL}## 3.7 절 {ANCHOR}{NL}"})
    _run(root)
    _set_human(root, "구성", "체계", "수동")
    _run(root)
    assert _row_of(_dict_of(root), "구성")[2] == "체계", "수동인데 별명이 바뀌었다"


def test_empty_docname_is_reported_not_invented(tmp_path: Path) -> None:
    """문서명이 비면 «만들지 않고 알린다» — 지어내지 않는다."""
    root = _repo(tmp_path, {"a.md": f"# 문서{NL}{NL}## 3.7 절 {ANCHOR}{NL}"})
    _run(root)
    _set_human(root, "구성", "", "자동")
    r = _run(root, "--sync-refs")
    assert "문서명이 비었다" in (r.stdout + r.stderr)
    assert _row_of(_dict_of(root), "구성")[3] == "자동", "별명이 바뀌면 안 된다"


def test_plain_reference_alias_follows_the_dictionary(tmp_path: Path) -> None:
    """접두 없는 참조의 별명도 사전에서 다시 채운다 — `--rename` 을 흡수했다."""
    root = _repo(tmp_path, {
        "a.md": f"# 문서{NL}{NL}## 3.7 절 {ANCHOR}{NL}",
        "b.md": f"# 다른 문서{NL}{NL}자세한 것은 [옛이름]<!--r478213905566--> 가 갖는다.{NL}",
    })
    _run(root)
    _set_human(root, "구성", "체계", "자동")
    _run(root, "--sync-refs")
    got = (root / "documents" / "b.md").read_text(encoding="utf-8")
    assert "[체계 §3.7]<!--r478213905566-->" in got, got


def test_file_anchor_alias_has_no_section(tmp_path: Path) -> None:
    """파일 닻은 절 번호가 없다 — 문서명만 쓴다."""
    root = _repo(tmp_path, {"a.md": f"# 문서 {ANCHOR}{NL}"})
    _run(root)
    _set_human(root, "구성", "체계", "자동")
    _run(root)
    assert _row_of(_dict_of(root), "체계")[2] == "체계"


def test_nested_brackets_are_not_swallowed(tmp_path: Path) -> None:
    """링크 «표시 글자» 안의 참조를 고칠 때 바깥 대괄호를 삼키지 않는다.

    🔴 2026-08-20 실사고 — 별명에 `[` 를 허용해 `[체계 §4.6[검사목록]…](경로)` 가
       `[검사목록]…](경로)` 로 깨졌다. 문서 44개가 상했다.
    """
    root = _repo(tmp_path, {
        "a.md": f"# 문서{NL}{NL}## 3.7 절 {ANCHOR}{NL}",
        "b.md": f"# 다른 문서{NL}{NL}보라 — [체계 §9.9{REF}](a.md) 가 갖는다.{NL}",
    })
    _run(root, "--sync-refs")
    got = (root / "documents" / "b.md").read_text(encoding="utf-8")
    assert "](a.md)" in got, f"링크가 깨졌다: {got}"
    assert got.count("[") == got.count("]"), f"대괄호가 안 맞는다: {got}"
