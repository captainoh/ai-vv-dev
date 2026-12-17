# -*- coding: utf-8 -*-
"""`gen_tags.py` — Tag 사전이 실물을 그대로 비추는가 (체계 §4.3.1).

🔴 재는 것은 «표가 예쁜가» 가 아니라 **무엇을 세고 무엇을 안 세는가** 다.
   코드 펜스 안 예시를 세면 체계 문서가 자기 규격을 적을 때마다 사전이 오염된다.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import message_assert as MA  # noqa: E402

NL = chr(10)

REPO = Path(__file__).resolve().parent.parent
GEN = REPO / "scripts" / "gen_tags.py"

ANCHOR = "[구성]<!--t478213905566-->"
REF = "[구성]<!--r478213905566-->"
EMPTY = "아직 심은 Tag 가 없다"

# 🔴 «열쇠 없는» 참조에 붙이는 것은 «추론» 이라 기본에서 빠졌다(`DD-TT-04` · 2026-08-20).
#    그것을 재는 시험은 `--auto-key` 를 함께 준다.
SEC = "## 3.7.3 작업 문서 3종 [구성]<!--t478213905566-->"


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


def _plant(root: Path) -> None:
    """생성기가 고칠 파일 닻을 먼저 심는다 — 물음은 남은 몫으로도 실패한다(DD-TT-15 · SR-273).

    사전 대조만 재는 시험이 «조용하다» 를 보려면 갓 만든 사전(닻 없음)부터 심어 둔다.
    """
    assert _run(root, "--plant-anchors").returncode == 0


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
    _plant(root)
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


# ── `--rename` 은 `--sync-refs` 로 흡수됐다 (SDD_tag_tool §4 · Q-253 · 2026-09-14) ──────────
#   🔴 흡수 전의 `rename()` 은 사람 칸을 지우고 · 닻 대괄호를 참조에 밀고 ·
#      기록 행과 코드 펜스까지 덮어썼다. 넷 다 `--sync-refs` 가 이미 지키는 규칙이다.

RENAME_ANCHOR = "## 3.7 절 [옛대괄호]<!--t478213905566-->"
RENAME_REF = "[옛대괄호]<!--r478213905566-->"


def _rename_repo(tmp: Path, body: str) -> Path:
    """사람 칸(문서명 · 꼬리 · auto)을 채운 사전 — 닻 대괄호와 사전 별명이 다르다."""
    root = _repo(tmp, {"a.md": f"# 규격{NL}{NL}{RENAME_ANCHOR}{NL}",
                       "sub/b.md": f"# 참조{NL}{NL}{body}"})
    _run(root)
    _set_human(root, "옛대괄호", "체계", "자동")
    _run(root)
    _set_tail(root, "체계 §3.7", "꼬리말")
    _run(root)
    return root


def _b(root: Path) -> str:
    return (root / "documents" / "sub" / "b.md").read_text(encoding="utf-8")


def test_rename_keeps_the_human_columns(tmp_path: Path) -> None:
    """결함 1 — 문서명 · 꼬리 · auto 가 빈 칸이 되면 안 된다."""
    root = _rename_repo(tmp_path, f"본문 {RENAME_REF} 를 본다.{NL}")
    _run(root, "--rename")
    row = _row_of(_dict_of(root), "체계 §3.7 꼬리말")
    assert row[2:5] == ["체계", "꼬리말", "자동"], row


def test_rename_pushes_the_dictionary_alias_not_the_anchor_bracket(tmp_path: Path) -> None:
    """결함 2 — 정본은 사전이다(`SR-107`). 닻 제목의 대괄호는 그 값을 비추는 자리다."""
    root = _rename_repo(tmp_path, f"본문 {RENAME_REF} 를 본다.{NL}")
    _run(root, "--rename")
    assert "[체계 §3.7 꼬리말]<!--r478213905566-->" in _b(root), _b(root)


def test_rename_leaves_a_record_row_alone(tmp_path: Path) -> None:
    """결함 3 — 「대상」 기록 행은 그때의 사실이다."""
    row = f"| **변경 대상** | [기록행글자]<!--r478213905566--> |{NL}"
    root = _rename_repo(tmp_path, row)
    _run(root, "--rename")
    assert row in _b(root), _b(root)


def test_rename_leaves_a_code_fence_alone(tmp_path: Path) -> None:
    """결함 4 — 펜스 안은 예시다."""
    fence = f"```markdown{NL}예시 [펜스글자]<!--r478213905566-->{NL}```{NL}"
    root = _rename_repo(tmp_path, fence)
    _run(root, "--rename")
    assert fence in _b(root), _b(root)


def test_rename_says_it_was_absorbed_and_agrees_with_sync_refs(tmp_path: Path) -> None:
    """흡수 — 알리고, `--sync-refs` 와 번갈아 돌려도 참조가 되돌아가지 않는다."""
    root = _rename_repo(tmp_path, f"본문 {RENAME_REF} 를 본다.{NL}")
    r = _run(root, "--rename")
    assert "--sync-refs" in (r.stdout + r.stderr), r.stdout + r.stderr
    first = _b(root)
    _run(root, "--sync-refs")
    _run(root, "--rename")
    assert _b(root) == first, _b(root)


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
    _plant(root)
    assert _run(root, "--check").returncode == 0
    second.write_bytes(second.read_text(encoding="utf-8").replace("구성", "틀림").encode("utf-8"))
    assert _run(root, "--check").returncode == 1


def test_top_dictionary_is_made_even_if_only_a_nested_one_exists(tmp_path: Path) -> None:
    """정본이 없으면 만든다 — 없으면 어디서도 못 찾는 저장소가 된다."""
    root = _repo(tmp_path, {"sub/a.md": "# 문서\n\n## 절 " + ANCHOR + "\n"})
    _second(root, "sub/Tag.md")
    _run(root)
    assert _dict_of(root).exists()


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
    r = _run(root, "--sync-skills", "--auto-key")
    assert r.returncode == 0, r.stderr
    assert "[구성]<!--r478213905566-->" in _skill_text(root)


def test_wrong_name_is_corrected(tmp_path: Path) -> None:
    """이름이 틀리면 고친다 — 사전이 정본이다."""
    root = _with_skill(tmp_path, "규모를 재지 않는다 (체계 §3.7.3[옛이름])\n")
    _run(root, "--sync-skills", "--auto-key")
    t = _skill_text(root)
    assert "[구성]<!--r478213905566-->" in t and "옛이름" not in t


def test_sync_is_idempotent(tmp_path: Path) -> None:
    """🔴 이미 맞으면 «안 건드린다» — 이 시험이 없으면 매번 다시 쓰는 구현도 통과한다."""
    # 🔴 「이미 맞다」의 기준은 «별명 내포형» 이다(v8.105) — 접두형이면 옮겨야 한다.
    root = _with_skill(tmp_path,
                       "규모를 재지 않는다 ([구성]<!--r478213905566-->)" + NL)
    r = _run(root, "--sync-skills", "--auto-key")
    assert MA.rendered("gen_tags.refs_current") in r.stdout
    _plant(root)
    assert _run(root, "--check").returncode == 0


def test_section_without_an_anchor_is_skipped_quietly(tmp_path: Path) -> None:
    """🔴 닻이 없는 절은 «대상이 아니다» — 조용히 건너뛴다.

    폐기 번호(체계 §8·§9)가 실물에 53건 있었고(2026-08-18 스냅샷) 고칠 수 없다.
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
    assert MA.rendered("gen_tags.refs_current") in r.stdout

def test_section_number_follows_the_hidden_key(tmp_path: Path) -> None:
    """🔴 절이 이사하면 «절 번호까지» 따라 바뀐다 — 열쇠가 숨은 번호이기 때문이다.

    이 시험이 없으면 «이름만 고치는» 구현도 통과한다. 그러면 보이는 번호가
    조용히 틀린 채 남는다(2026-08-18 사용자 지적).
    """
    moved = "## 9.9 옮겨간 자리 [체계 §9.9]<!--t478213905566-->"
    root = _repo(tmp_path, {"documentation_system/03b.md": moved + "\n"})
    p = root / "skills" / "x" / "SKILL.md"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(("옛 자리 (체계 §3.7.3[체계 §3.7.3]<!--r478213905566-->)\n").encode("utf-8"))
    _run(root, "--sync-skills")
    t = p.read_text(encoding="utf-8")
    # 🔴 접두는 «떼고» 번호는 별명 «안» 으로 옮긴다(체계 §4.3.1 · v8.105 · 2026-08-22).
    assert "[체계 §9.9]<!--r478213905566-->" in t, t
    assert "체계 §9.9[" not in t, t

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


def test_record_row_is_left_alone_in_a_document_language_root(tmp_path: Path) -> None:
    """`Q-584` — 문서 언어가 `en` 인 루트에서도 기록 행을 알아본다(영어 낱말 · 한국어 낱말 둘 다).

    🔴 `gen_tags` 가 `RECORD_ROW` 를 import 한 순간의 값(한국어)으로 붙잡고 `SW.bind_root` 만 불러,
       en 루트의 `| **Change Target** |` 행을 기록 행으로 못 보고 `--sync-refs` 가 별명을 덮었다.
    """
    en_row = f"| **Change Target** | [기록행글자]<!--r478213905566--> |{NL}"
    en_short = f"| **Target** | [기록행글자]<!--r478213905566--> |{NL}"
    ko_row = f"| **변경 대상** | [기록행글자]<!--r478213905566--> |{NL}"
    root = _rename_repo(tmp_path, en_row + NL + en_short + NL + ko_row)
    (root / ".doccheck.json").write_text('{"doc_language": "en"}\n', encoding="utf-8")
    _run(root, "--sync-refs")
    for row in (en_row, en_short, ko_row):
        assert row in _b(root), _b(root)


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
    _run(root, "--sync-refs", "--auto-key")
    t = (root / "documents" / "Works" / "w" / "walkthrough.md").read_text(encoding="utf-8")
    assert "[구성]<!--r478213905566-->" in t, t


def test_profiles_and_directives_are_synced(tmp_path: Path) -> None:
    """🔴 배포되는 자리는 전부 대상이다 — 그 자리에는 사전이 없다(체계 §4.3.1 · `DD-DS-06`).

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

    _run(root, "--sync-refs", "--auto-key")

    want = "[구성]<!--r478213905566-->"
    tpl = (root / "profiles" / "workspace" / "CLAUDE.template.md").read_text(encoding="utf-8")
    com = (root / "directives" / "common.md").read_text(encoding="utf-8")
    assert want in tpl, tpl
    assert want in com, com


def test_skip_mark_leaves_the_line_alone(tmp_path: Path) -> None:
    """🔴 «예시» 는 가리킴이 아니다 — 사람이 붙인 제외 표시를 도구가 지킨다(체계 §4.3.1).

    규칙을 «가르치는» 문서의 본보기에 열쇠가 붙으면 그 예시가 규격과 어긋난다.
    실제로 `v8.91` 을 쓰는 동안 그 일이 났다(2026-08-19).
    """
    line = "| 다른 문서의 절 | `체계 §3.7.3` |   <!--tag:no_check,fixed-->"
    root = _repo(tmp_path, {"documentation_system/03b.md": SEC + NL})
    (root / "profiles").mkdir()
    (root / "profiles" / "style.md").write_bytes((line + NL).encode("utf-8"))

    _run(root, "--sync-refs")

    kept = (root / "profiles" / "style.md").read_text(encoding="utf-8")
    assert kept.strip() == line, kept


def test_skip_mark_is_line_scoped(tmp_path: Path) -> None:
    """제외는 «그 줄» 뿐이다 — 같은 파일의 다른 줄은 그대로 맞춘다."""
    body = ("예시: `체계 §3.7.3`   <!--tag:no_check,fixed-->" + NL
            + "가리킴: 체계 §3.7.3 을 본다." + NL)
    root = _repo(tmp_path, {"documentation_system/03b.md": SEC + NL})
    (root / "profiles").mkdir()
    (root / "profiles" / "mixed.md").write_bytes(body.encode("utf-8"))

    _run(root, "--sync-refs", "--auto-key")

    out = (root / "profiles" / "mixed.md").read_text(encoding="utf-8").split(NL)
    assert out[0].endswith("<!--tag:no_check,fixed-->") and "[구성]" not in out[0], out[0]
    assert "[구성]<!--r478213905566-->" in out[1], out[1]


def test_anchors_outside_documents_are_collected(tmp_path: Path) -> None:
    """🔴 닻은 `documents/` 밖에도 있다 — `WP` 의 집은 `profiles/` 다(체계 §4.3.1 · v8.92).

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
                            "SyRS/000_SyRS_ai_agent_skills.md": row + NL})
    _run(root)
    d = _dict_of(root).read_text(encoding="utf-8")
    # 🔴 «줄» 을 센다 — 앞머리가 옮겨 심겨 한 줄에 같은 글자가 두 번 온다(v8.194).
    rows = [l for l in d.split(NL) if l.startswith("| SR-53 |")]
    assert len(rows) == 1, d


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

# ── 파일 참조 — 경로가 «파생값» 이다 (체계 §4.3.1 · v8.103) ──────────────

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


def test_section_anchor_path_is_kept_and_refreshed(tmp_path: Path) -> None:
    """절 닻을 가리켜도 «붙어 있는» 경로는 유지·갱신한다 (체계 §4.3.1 · v8.111).

    사람이 필요할 때 절 참조에 경로를 붙일 수 있고, 그 경로도 기계가 맡는다.
    종전에는 파일 닻만 사전에 담아 이 자리가 «죽은 파일 열쇠» 로 오보됐다.
    """
    root = _repo(tmp_path, {
        "SDD/tool.md": f"# 도구{NL}{NL}## 2.1 안쪽 {FILE_ANCHOR}{NL}",
        "Works/x/plan.md": f"# 계획{NL}{NL}[tag_tool_design](../../WRONG.md){FILE_REF}{NL}",
    })
    r = _run(root, "--sync-refs")
    got = (root / "documents" / "Works" / "x" / "plan.md").read_text(encoding="utf-8")
    assert "(../../SDD/tool.md)" in got, "절 닻이어도 경로를 맞춰야 한다"
    assert "파일 열쇠" not in (r.stdout + r.stderr)


def test_attach_only_for_file_anchor(tmp_path: Path) -> None:
    """경로가 «없는» 참조에는 파일 닻일 때만 붙인다 (체계 §4.3.1 · v8.111)."""
    root = _repo(tmp_path, {
        "SDD/tool.md": f"# 도구 {FILE_ANCHOR}{NL}",
        "SDD/spec.md": f"# 규격{NL}{NL}## 2.1 안쪽 {ANCHOR}{NL}",
        "Works/x/plan.md": (f"# 계획{NL}{NL}[tag_tool_design]{FILE_REF}{NL}{NL}"
                            f"{REF}{NL}"),
    })
    _run(root, "--sync-refs")
    got = (root / "documents" / "Works" / "x" / "plan.md").read_text(encoding="utf-8")
    assert f"[tag_tool_design](../../SDD/tool.md){FILE_REF}" in got, "파일 닻엔 붙는다"
    assert "[구성](" not in got, "절 닻엔 붙이지 않는다"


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
    assert MA.rendered("gen_tags.refs_current") in (r.stdout + r.stderr)


def test_plain_section_reference_still_works(tmp_path: Path) -> None:
    """경로 없는 표기는 그대로다 — 확장이 하위호환이다."""
    root = _repo(tmp_path, {
        "documentation_system/spec.md": f"# 규격{NL}{NL}### 3.7 절 {ANCHOR}{NL}",
        "Works/x/plan.md": f"# 계획{NL}{NL}체계 §9.9{REF}{NL}",
    })
    _run(root, "--sync-refs")
    got = (root / "documents" / "Works" / "x" / "plan.md").read_text(encoding="utf-8")
    assert REF in got and "체계 §3.7[" not in got, got

# ── 사전의 «사람 입력» 두 열 (체계 §4.3.1 · v8.105) ────────────────────

def _row_of(path: Path, alias: str) -> list[str]:
    import re
    for line in path.read_text(encoding="utf-8").split(NL):
        if re.match(rf"\| {re.escape(alias)} \| `\d{{12,}}` \|", line):
            return [c.strip() for c in line.split("|")[1:-1]]
    raise AssertionError(f"{alias} 행이 없다")


def test_dictionary_has_three_human_columns(tmp_path: Path) -> None:
    """열이 «여덟» 이고, 앞머리는 닻의 대괄호에서 «옮겨 심긴다» (v8.194).

    🔴 옮겨 심기가 없으면 손글씨 이름이 «첫 실행에» 사라진다 — 시험 34건이 잡았다.
       옮겨 심은 뒤로는 사전이 원천이다(`SR-107`).
    """
    root = _repo(tmp_path, {"a.md": f"# 문서{NL}{NL}## 3.7 절 {ANCHOR}{NL}"})
    _run(root)
    cells = _row_of(_dict_of(root), "구성")
    assert len(cells) == 8, cells
    assert cells[2] == "구성", f"앞머리를 안 옮겨 심었다: {cells[2]!r}"
    # 🔴 `auto` 는 «빈칸으로 두지 않는다» — 안 정한 것과 «절번호를 안 붙인다» 를
    #    읽는 사람이 못 가른다(2026-09-09 사용자 지적).
    assert cells[3] == "" and cells[4] == "수동", cells


def test_human_columns_survive_regeneration(tmp_path: Path) -> None:
    """사람이 쓴 두 열은 다시 만들어도 «살아남는다»."""
    root = _repo(tmp_path, {"a.md": f"# 문서{NL}{NL}## 3.7 절 {ANCHOR}{NL}"})
    _run(root)
    d = _dict_of(root)
    _set_human(root, "구성", "체계", "자동")
    _run(root)
    # 별명이 「앞머리 + 절번호」로 바뀐다 — 사람이 쓴 열은 «번호» 로 따라온다
    cells = _row_of(d, "체계 §3.7")
    assert cells[2] == "체계" and cells[4] == "자동", cells


def test_human_columns_flow_to_the_second_dictionary(tmp_path: Path) -> None:
    """정본은 «최상위» 하나다 — 아래 사전은 그것을 파생한다."""
    root = _repo(tmp_path, {"sub/a.md": f"# 문서{NL}{NL}## 3.7 절 {ANCHOR}{NL}"})
    second = _second(root, "sub/Tag.md")
    _run(root)
    _set_human(root, "구성", "체계", "자동")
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
    # 🔴 옛 판은 «칸이 없는» 것이라 앞머리를 옮겨 심는다 — 별명이 살아남는다.
    assert cells[2] == "구성", f"파일 열을 문서명으로 읽었다: {cells[2]!r}"
    assert cells[3] == "", f"절 열을 꼬리로 읽었다: {cells[3]!r}"
    assert cells[4] == "수동", f"절 열을 auto 로 읽었다: {cells[4]!r}"
    assert "](" in cells[5], "파일 열이 제자리에 없다"

# ── 별명 생성기 (체계 §4.3.1 · v8.105 · DD-DS-09) ──────────────────────

def _set_human(root: Path, alias: str, doc: str, auto: str) -> None:
    d = _dict_of(root)
    txt = d.read_text(encoding="utf-8")
    hit = [l for l in txt.split(NL) if l.startswith(f"| {alias} |")]
    assert hit, f"{alias} 행이 없다"
    parts = hit[0].split("|")
    # 여덟 열이다 — 1 별명 · 2 번호 · 3 문서명 · 4 Tail_Nickname · 5 auto (v8.194)
    parts[3], parts[5] = f" {doc} ", f" {auto} "
    d.write_bytes(txt.replace(hit[0], "|".join(parts)).encode("utf-8"))


def test_auto_alias_is_docname_plus_section(tmp_path: Path) -> None:
    """`auto` 가 자동이면 별명이 「문서명 + 절」이 된다."""
    root = _repo(tmp_path, {"a.md": f"# 문서{NL}{NL}## 3.7 절 {ANCHOR}{NL}"})
    _run(root)
    _set_human(root, "구성", "체계", "자동")
    _run(root)
    assert _row_of(_dict_of(root), "체계 §3.7")[2] == "체계"


def test_manual_means_no_section_number(tmp_path: Path) -> None:
    """«수동» 은 절번호를 «안 붙인다» — 앞머리는 그대로 앞머리다 (v8.194).

    🔴 종전 문안은 *「수동은 손대지 않는다」* 였다 — `auto` 가 이제
       «절번호를 붙일까» 만 정하므로 앞머리는 언제나 사전에서 온다.
    """
    root = _repo(tmp_path, {"a.md": f"# 문서{NL}{NL}## 3.7 절 {ANCHOR}{NL}"})
    _run(root)
    _set_human(root, "구성", "체계", "수동")
    _run(root)
    assert _row_of(_dict_of(root), "체계")[2] == "체계", "절번호가 붙었다"


def test_empty_docname_falls_back_to_the_filename(tmp_path: Path) -> None:
    """앞머리를 «비우면» 파일명이 맡고, 그 사실을 알린다 (v8.194 · `SR-57`).

    🔴 «비운 것» 과 «아직 못 본 것» 은 다르다 — 행이 이미 있는데 비었으면
       사람이 비운 것이라 fallback 이 맞고, 처음 보는 닻은 옮겨 심는다.
    """
    root = _repo(tmp_path, {"a.md": f"# 문서{NL}{NL}## 3.7 절 {ANCHOR}{NL}"})
    _run(root)
    _set_human(root, "구성", "", "자동")
    r = _run(root, "--sync-refs")
    assert "문서명이 비어 파일명을 썼다" in (r.stdout + r.stderr)
    assert _row_of(_dict_of(root), "a §3.7")[4] == "자동"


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
    """파일 닻은 절 번호가 없다 — 앞머리만 쓴다.

    🔴 파일 닻에는 «옮겨 심기» 가 없다 — 문서명을 갖지 «않는» 것이 규격이라
       첫 실행의 별명이 곧 «파일명» 이다(`SR-108`).
    """
    root = _repo(tmp_path, {"a.md": f"# 문서 {ANCHOR}{NL}"})
    _run(root)
    _set_human(root, "a", "체계", "자동")
    _run(root)
    assert _row_of(_dict_of(root), "체계")[2] == "체계"


# ── 별명의 «세 조각» (체계 §5.3.1 · v8.194 · SR-57·SR-107·SR-108) ──────

def _set_tail(root: Path, alias: str, tail: str) -> None:
    d = _dict_of(root)
    txt = d.read_text(encoding="utf-8")
    hit = [l for l in txt.split(NL) if l.startswith(f"| {alias} |")]
    assert hit, f"{alias} 행이 없다"
    parts = hit[0].split("|")
    parts[4] = f" {tail} "
    d.write_bytes(txt.replace(hit[0], "|".join(parts)).encode("utf-8"))


def test_tail_nickname_is_appended_to_the_alias(tmp_path: Path) -> None:
    """꼬리는 «절 이름과 자리로 안 드러나는 말» 을 담는다 — 별명 끝에 붙는다."""
    root = _repo(tmp_path, {"a.md": f"# 문서{NL}{NL}## 7 어디서 모았나 {ANCHOR}{NL}"})
    _run(root)
    _set_human(root, "구성", "SyRS", "자동")
    _run(root)
    _set_tail(root, "SyRS §7", "원천")
    _run(root)
    assert _row_of(_dict_of(root), "SyRS §7 원천")[3] == "원천"


def test_tail_nickname_survives_regeneration(tmp_path: Path) -> None:
    """사람이 쓴 꼬리는 다시 만들어도 «살아남는다» (`SR-56`)."""
    root = _repo(tmp_path, {"a.md": f"# 문서{NL}{NL}## 7 절 {ANCHOR}{NL}"})
    _run(root)
    _set_tail(root, "구성", "원천")
    _run(root)
    _run(root)
    assert _row_of(_dict_of(root), "구성 원천")[3] == "원천", "꼬리를 잃었다"


def test_tail_alone_makes_the_alias_without_a_section_number(tmp_path: Path) -> None:
    """`auto` 가 «자동» 이 아니면 절번호가 안 붙는다 — 꼬리는 그래도 붙는다."""
    root = _repo(tmp_path, {"a.md": f"# 문서{NL}{NL}## 7 절 {ANCHOR}{NL}"})
    _run(root)
    _set_human(root, "구성", "체계", "수동")
    _run(root)
    _set_tail(root, "체계", "링크규칙")
    _run(root)
    assert _row_of(_dict_of(root), "체계 링크규칙")[2] == "체계"


def test_seeding_splits_the_alias_into_three_parts(tmp_path: Path) -> None:
    """🔴 옮겨 심을 때 «절번호를 사람 칸에 넣지 않는다» (2026-09-09 결함).

    절번호가 «끝» 에 있다고 보면 꼬리가 붙은 별명(`계획서 §4 W10`)이
    통째로 앞머리에 들어간다. 그러면 절이 이사해도 **안 따라온다**.
    """
    root = _repo(tmp_path, {
        "a.md": f"# 문서{NL}{NL}## 4 검사 [계획서 §4 W10]<!--t478213905566-->{NL}"})
    _run(root)
    cells = _row_of(_dict_of(root), "계획서 §4 W10")
    assert cells[2] == "계획서", f"절번호가 앞머리에 얼어붙었다: {cells[2]!r}"
    assert cells[3] == "W10", f"꼬리를 못 갈랐다: {cells[3]!r}"
    assert cells[4] == "자동", cells


def test_section_number_follows_after_the_split(tmp_path: Path) -> None:
    """가른 뒤에는 절이 이사하면 별명이 «따라온다»."""
    root = _repo(tmp_path, {
        "a.md": f"# 문서{NL}{NL}## 4 검사 [계획서 §4 W10]<!--t478213905566-->{NL}"})
    _run(root)
    (root / "documents" / "a.md").write_bytes(
        f"# 문서{NL}{NL}## 9 검사 [계획서 §4 W10]<!--t478213905566-->{NL}".encode("utf-8"))
    _run(root)
    assert _row_of(_dict_of(root), "계획서 §9 W10")[2] == "계획서"


def test_file_reference_display_text_is_not_overwritten(tmp_path: Path) -> None:
    """🔴 파일 참조의 «표시 글자» 를 파일명으로 덮지 않는다 (`SR-108`).

    같은 파일이 자리마다 `경위`·`계획서` 로 불린다 — «이 문장에서 하는 구실» 이라
    한 이름으로 정해지지 않는다. 2026-08-23 에 이것을 어겨 실사고가 났다.
    """
    root = _repo(tmp_path, {
        "a.md": f"---{NL}type: reference{NL}tag: t478213905566{NL}---{NL}{NL}# 문서{NL}",
        "b.md": f"# 다른 문서{NL}{NL}[경위](a.md)<!--r478213905566--> 를 본다.{NL}",
    })
    _run(root, "--sync-refs")
    got = (root / "documents" / "b.md").read_text(encoding="utf-8")
    assert "[경위](a.md)<!--r478213905566-->" in got, got


def test_seeding_happens_once_then_the_dictionary_wins(tmp_path: Path) -> None:
    """옮겨 심기는 «한 번» 이다 — 그 뒤로는 사전이 원천이다 (`SR-107`)."""
    root = _repo(tmp_path, {"a.md": f"# 문서{NL}{NL}## 3.7 절 {ANCHOR}{NL}"})
    _run(root)
    assert _row_of(_dict_of(root), "구성")[2] == "구성", "옮겨 심지 않았다"
    _set_human(root, "구성", "체계", "자동")
    _run(root)
    # 닻의 대괄호는 아직 «구성» 인데 사전이 이겼다
    assert (root / "documents" / "a.md").read_text(encoding="utf-8").count("구성") == 1
    assert _row_of(_dict_of(root), "체계 §3.7")[2] == "체계"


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


# ── 추적 ID 는 «수동 별명» 이다 (ADR-DS-0020 · 2026-08-20) ──────────────

ID_ANCHOR_ROW = "| **SR-53**[SR-53]<!--t500305489772--> | 다중 사전을 처리한다 |"


def test_plain_id_citation_gets_no_key(tmp_path: Path) -> None:
    """평문 ID 인용에 열쇠를 «자동으로» 붙이지 않는다.

    ID 글자를 조회 열쇠로 삼으면 합류 때 말없이 잘못 묶고
    멀쩡한 참조까지 덮어썼다 — 그래서 그 갈래를 통째로 지웠다.
    """
    root = _repo(tmp_path, {
        "SyRS/000_SyRS_ai_agent_skills.md": f"# 요구{NL}{NL}{ID_ANCHOR_ROW}{NL}",
        "b.md": f"# 다른 문서{NL}{NL}자세한 것은 SR-53 이 갖는다.{NL}",
    })
    _run(root, "--sync-refs")
    got = (root / "documents" / "b.md").read_text(encoding="utf-8")
    assert "SR-53 이 갖는다" in got, f"열쇠를 붙였다: {got}"
    assert "<!--r500305489772-->" not in got


def test_existing_id_reference_is_preserved(tmp_path: Path) -> None:
    """이미 열쇠가 붙은 ID 참조는 «그대로» 유지된다 — 별명이 ID 자체다."""
    ref = "[SR-53]<!--r500305489772-->"
    root = _repo(tmp_path, {
        "SyRS/000_SyRS_ai_agent_skills.md": f"# 요구{NL}{NL}{ID_ANCHOR_ROW}{NL}",
        "b.md": f"# 다른 문서{NL}{NL}보라 — {ref} 다.{NL}",
    })
    _run(root, "--sync-refs")
    assert ref in (root / "documents" / "b.md").read_text(encoding="utf-8")


def test_id_anchor_is_still_collected(tmp_path: Path) -> None:
    """ID 의 «닻» 은 그대로 사전에 든다 — 지운 것은 «선언 모양 탐색» 이다."""
    root = _repo(tmp_path, {"SyRS/000_SyRS_ai_agent_skills.md": f"# 요구{NL}{NL}{ID_ANCHOR_ROW}{NL}"})
    _run(root)
    assert "SR-53" in _dict_of(root).read_text(encoding="utf-8")


# ── 추론과 조회를 가른다 (DD-TT-04 · 2026-08-20) ───────────────────────

def test_default_does_not_infer(tmp_path: Path) -> None:
    """기본은 «조회» 만 한다 — 열쇠 없는 참조에 아무것도 붙이지 않는다."""
    root = _with_skill(tmp_path, "규모를 재지 않는다 (체계 §3.7.3)" + NL)
    _run(root, "--sync-refs")
    assert "<!--r" not in _skill_text(root), "기본이 추론했다"


def test_suggest_lists_candidates_without_writing(tmp_path: Path) -> None:
    """후보만 내고 쓰지 않는다 — 판별은 사람·AI 가 한다."""
    root = _with_skill(tmp_path, "규모를 재지 않는다 (체계 §3.7.3)" + NL)
    r = _run(root, "--suggest-refs")
    assert "skills/x/SKILL.md" in r.stdout and "	" in r.stdout
    assert "<!--r" not in _skill_text(root), "후보만 낸다면서 썼다"


def test_auto_key_opts_into_inference(tmp_path: Path) -> None:
    """모드를 켜야 붙인다."""
    root = _with_skill(tmp_path, "규모를 재지 않는다 (체계 §3.7.3)" + NL)
    _run(root, "--sync-refs", "--auto-key")
    assert "[구성]<!--r478213905566-->" in _skill_text(root)


# ── 자기 절 참조는 앞머리를 «비운 채» (SDD_tag_tool §13 · DD-TT-11 · SR-117) ──────

SELF_REF = "[§3.7]<!--r478213905566-->"


def _self_repo(tmp: Path, body_after: str, extra: dict | None = None) -> Path:
    files = {"a.md": f"# 문서{NL}{NL}## 3.7 절 {ANCHOR}{NL}{NL}{body_after}{NL}"}
    files.update(extra or {})
    root = _repo(tmp, files)
    _run(root)
    _set_human(root, "구성", "체계", "자동")
    _run(root)                              # 사람 칸을 읽어 별명을 다시 짓는다
    return root


def _text(root: Path, rel: str) -> str:
    return (root / "documents" / rel).read_text(encoding="utf-8")


def test_self_reference_keeps_an_empty_prefix(tmp_path: Path) -> None:
    """자기 절을 `§N` 으로 적고 숨은번호를 붙이면 동기화 뒤에도 `§N` 이다."""
    root = _self_repo(tmp_path, f"앞은 {SELF_REF} 이 갖는다.")
    _run(root, "--sync-refs")
    assert SELF_REF in _text(root, "a.md"), _text(root, "a.md")


def test_self_reference_follows_a_renumbered_section(tmp_path: Path) -> None:
    """번호가 바뀌면 `§새번호` 가 되고 앞머리는 여전히 비어 있다."""
    root = _self_repo(tmp_path, f"앞은 {SELF_REF} 이 갖는다.")
    f = root / "documents" / "a.md"
    f.write_bytes(_text(root, "a.md").replace("## 3.7 절", "## 3.8 절").encode("utf-8"))
    _run(root, "--sync-refs")
    assert "[§3.8]<!--r478213905566-->" in _text(root, "a.md"), _text(root, "a.md")


def test_self_reference_takes_the_tail(tmp_path: Path) -> None:
    root = _self_repo(tmp_path, f"앞은 {SELF_REF} 이 갖는다.")
    _set_tail(root, "체계 §3.7", "원천")
    _run(root)
    _run(root, "--sync-refs")
    assert "[§3.7 원천]<!--r478213905566-->" in _text(root, "a.md"), _text(root, "a.md")


def test_empty_prefix_in_another_document_is_filled(tmp_path: Path) -> None:
    """다른 번호 공간이면 앞머리를 채운다 — 비운 채면 어느 문서인지 모른다."""
    root = _self_repo(tmp_path, "", extra={"b.md": f"# 다른 문서{NL}{NL}앞은 {SELF_REF} 이 갖는다.{NL}"})
    _run(root, "--sync-refs")
    assert "[체계 §3.7]<!--r478213905566-->" in _text(root, "b.md"), _text(root, "b.md")


def test_prefixed_self_reference_is_left_as_written(tmp_path: Path) -> None:
    """🔴 «비웠나» 는 지금 글자로 가른다 — 앞머리를 적어 둔 자기 절 참조는 그대로다."""
    root = _self_repo(tmp_path, "앞은 [체계 §3.7]<!--r478213905566--> 이 갖는다.")
    _run(root, "--sync-refs")
    assert "[체계 §3.7]<!--r478213905566-->" in _text(root, "a.md"), _text(root, "a.md")


def test_self_reference_is_already_in_sync_for_check(tmp_path: Path) -> None:
    """`--check` 도 같은 갈래를 쓴다 — 비운 앞머리를 «사전과 다르다» 로 짚지 않는다."""
    root = _self_repo(tmp_path, f"앞은 {SELF_REF} 이 갖는다.")
    _run(root, "--sync-refs")
    _run(root)
    r = _run(root, "--check")
    assert MA.message_head("gen_tags.refs_differ") not in (r.stdout + r.stderr), r.stdout + r.stderr


# ── 사전 진입점 링크의 열쇠 — 날짜만 바뀌는 되풀이 (Q-275 · 2026-09-25) ──────────
#   🔴 템플릿이 `[문서 지도](README.md)` 를 열쇠 없이 찍으면 링크 전환이 열쇠를 붙이고,
#      같은 실행의 사전 재생성이 되돌리며 «바뀌었다» 로 보아 오늘 날짜를 찍었다.
_README_T = "---\ntype: readme\nupdated: 2026-09-01\nstatus: reviewed\ntag: t111111111111\n---\n\n# 문서 지도\n"
_README_NO_T = "---\ntype: readme\nupdated: 2026-09-01\nstatus: reviewed\n---\n\n# 문서 지도\n"
_BODY = "---\ntype: reference\nupdated: 2026-09-01\nstatus: reviewed\n---\n\n## 1. 절 [별명]<!--t222222222222-->\n"


def test_dictionary_entry_link_carries_the_readme_key(tmp_path: Path) -> None:
    root = _repo(tmp_path, {"README.md": _README_T, "a.md": _BODY})
    assert _run(root).returncode == 0
    assert "[문서 지도](README.md)<!--r111111111111-->" in _dict_of(root).read_text(encoding="utf-8")


def test_dictionary_entry_link_stays_plain_without_readme_anchor(tmp_path: Path) -> None:
    """닻이 없으면 붙일 번호가 없다 — 지어내지 않는다. 전환도 붙일 것이 없어 되풀이가 없다."""
    root = _repo(tmp_path, {"README.md": _README_NO_T, "a.md": _BODY})
    assert _run(root).returncode == 0
    assert "| [문서 지도](README.md) |" in _dict_of(root).read_text(encoding="utf-8")


def test_convert_links_leaves_the_dictionary_alone(tmp_path: Path) -> None:
    """★ 되풀이가 없다 — 사전을 만든 뒤 전환을 돌려도 사전은 바이트 그대로다."""
    root = _repo(tmp_path, {"README.md": _README_T, "a.md": _BODY})
    assert _run(root).returncode == 0
    before = _dict_of(root).read_bytes()
    r = _run(root, "--convert-links")
    assert r.returncode == 0, r.stderr
    assert MA.message_head("gen_tags.dict_updated") not in r.stdout
    assert _dict_of(root).read_bytes() == before


# ── 사전 쓰기가 `--date` 를 따른다 (Q-278 · 2026-09-25) ────────────────────
#   🔴 종전에는 `build()` 에만 넘기고 `write_generated()` 가 실제 오늘로 덮어써,
#      날짜를 정해 재현하려 해도 반영되지 않았다(Q-275 재현에서 «증상 없음» 으로 읽힐 뻔했다).
def _updated(p: Path) -> str:
    m = re.search(r"^updated: (\S+)", p.read_text(encoding="utf-8"), re.M)
    return m.group(1) if m else ""


def test_date_argument_reaches_the_dictionary(tmp_path: Path) -> None:
    root = _repo(tmp_path, {"README.md": _README_T, "a.md": _BODY})
    assert _run(root, "--date", "2030-01-01").returncode == 0
    assert _updated(_dict_of(root)) == "2030-01-01"


def test_date_argument_does_not_rewrite_an_unchanged_dictionary(tmp_path: Path) -> None:
    """멱등은 그대로다 — 내용이 같으면 날짜를 줘도 다시 쓰지 않는다."""
    root = _repo(tmp_path, {"README.md": _README_T, "a.md": _BODY})
    assert _run(root).returncode == 0
    before = _dict_of(root).read_bytes()
    assert _run(root, "--date", "2030-01-01").returncode == 0
    assert _dict_of(root).read_bytes() == before


def test_without_date_the_dictionary_gets_today(tmp_path: Path) -> None:
    import datetime
    root = _repo(tmp_path, {"README.md": _README_T, "a.md": _BODY})
    assert _run(root).returncode == 0
    assert _updated(_dict_of(root)) == datetime.date.today().isoformat()


# ── 한 줄의 고침 여럿 — 시작 자리 순으로 적용한다 ([SDD_tag_tool §7.7] (3) · Q-316) ──────────
#   🔴 고침은 갈래마다 따로 모인다 — 줄 세우지 않고 뒤에서부터 넣으면 앞 갈래의 뒤 자리 고침이
#      낡은 인덱스에 들어간다. 실사고(2026-10-22 · triangle_game): `[SDD_Ma../050_SDD_Match.mdch.md)`.
#   🔴 오류 없이 지나간다 — 결과 «글자» 를 맞대야 잡힌다.

KEYED_LINK = re.compile(r"\[[^\[\]]+\]\([^()\s]+\)<!--r\d{12}-->")


def _one_line(tmp: Path, alias_in_anchor: str, alias_in_ref: str) -> Path:
    """앞에 별명이 바뀔 참조, 뒤에 경로가 바뀔 링크 — 한 줄에 둘."""
    return _repo(tmp, {
        "SDD/tool.md": f"# 도구 {FILE_ANCHOR}{NL}",
        "spec.md": f"# 규격{NL}{NL}## 2.1 안쪽 [{alias_in_anchor}]<!--t478213905566-->{NL}",
        "Works/x/plan.md": (f"# 계획{NL}{NL}앞 [{alias_in_ref}]<!--r478213905566--> · "
                            f"뒤 [tag_tool_design](../../WRONG.md){FILE_REF}{NL}"),
    })


def _plan(root: Path) -> str:
    return (root / "documents" / "Works" / "x" / "plan.md").read_text(encoding="utf-8")


def test_alias_growing_before_a_path_rewrite_keeps_the_link_whole(tmp_path: Path) -> None:
    """실사고 꼴 — 앞 별명이 길어지고 뒤 링크 경로가 바뀐다."""
    root = _one_line(tmp_path, "구성요소 목록", "짧")
    _run(root, "--sync-refs")
    got = _plan(root)
    assert "[구성요소 목록]<!--r478213905566-->" in got, got
    assert f"[tag_tool_design](../../SDD/tool.md){FILE_REF}" in got, got


def test_alias_shrinking_before_a_path_rewrite_keeps_the_link_whole(tmp_path: Path) -> None:
    """반대 방향 — 앞 별명이 짧아져도 뒤 경로가 제자리에 들어간다."""
    root = _one_line(tmp_path, "구성", "아주 길게 틀린 별명")
    _run(root, "--sync-refs")
    got = _plan(root)
    assert "[구성]<!--r478213905566-->" in got, got
    assert f"[tag_tool_design](../../SDD/tool.md){FILE_REF}" in got, got


def test_overlapping_edits_keep_the_link_whole_and_converge(tmp_path: Path) -> None:
    """겹침 — 접두가 별명 밖인 옛 표기에서 별명과 경로가 함께 바뀐다. 바깥만 남기고 다음 실행이 마저 맞춘다.

    🔴 접두형 갈래는 참조를 «통째로» 다시 쓰고, 경로 갈래는 그 «안» 의 경로를 고친다 — 두 편집이 겹친다.
    """
    root = _repo(tmp_path, {
        "documentation_system/spec.md": f"# 규격{NL}{NL}### 3.7 절 {ANCHOR}{NL}",
        "Works/x/plan.md": f"# 계획{NL}{NL}보기 체계 §9.9[구성](../../WRONG.md)<!--r478213905566--> 끝{NL}",
    })
    _run(root, "--sync-refs")
    first = _plan(root)
    assert KEYED_LINK.search(first), f"첫 실행에서 링크가 깨졌다: {first}"
    _run(root, "--sync-refs")
    second = _plan(root)
    assert "(../../documentation_system/spec.md)<!--r478213905566-->" in second, second
    assert "§9.9" not in second, second
    _run(root, "--sync-refs")
    assert _plan(root) == second, "두 번째 실행 뒤에는 더 바뀌는 것이 없어야 한다"


# ── 사람 칸을 가진 생성물 — 생성 구간만 뺀다 ([SDD_tag_tool §3.6] · Q-315) ──────────────
#   🔴 종전에는 `traceability` 를 «통째» 건너뛰어 `Traceability §4` 의 링크 경로가 낡은 채 남았다
#      (2026-10-23 실측 33곳). 경로의 파일이 실재하면 `검사 E3` 도 침묵한다.
#   🔴 생성 구간의 경계는 `gen_traceability` 가 낸다 — 뼈대도 그 상수로 짓는다.

sys.path.insert(0, str(REPO / "scripts"))
import gen_traceability as GT  # noqa: E402

TRACE_STALE = f"[tag_tool_design](WRONG.md){FILE_REF}"
TRACE_FIXED = f"[tag_tool_design](SDD/tool.md){FILE_REF}"


def _trace_repo(tmp: Path, human: str, broken_row: str = "| — | 끊긴 자리가 없다 |") -> Path:
    """실물의 뼈대 — 생성 표 둘과 사람이 쓰는 `§4`."""
    sheet = ("---\ntype: traceability\nupdated: 2026-10-23\nstatus: reviewed\n---\n\n"
             "# 사슬 집계\n\n## 1. 단별 현황\n\n" + GT.HEAD_STAGE + "| SDD | 1 | 1 | 0 |\n\n"
             "## 2. 끊긴 자리\n\n" + GT.HEAD_BROKEN + broken_row + "\n\n"
             "## 4. 이행 선언\n\n" + human + "\n")
    tool = f"# 도구 {FILE_ANCHOR}{NL}{NL}## 3.4 절 {ANCHOR}{NL}"
    return _repo(tmp, {"SDD/tool.md": tool, "Traceability.md": sheet})


def _trace(root: Path) -> str:
    return (root / "documents" / "Traceability.md").read_text(encoding="utf-8")


def test_traceability_human_link_follows_the_file(tmp_path: Path) -> None:
    """`Traceability §4` 의 낡은 경로를 `--sync-refs` 가 맞춘다 — 사람 칸이다."""
    root = _trace_repo(tmp_path, f"보기 {TRACE_STALE}")
    _run(root, "--sync-refs")
    assert f"보기 {TRACE_FIXED}" in _trace(root), _trace(root)


def test_check_reports_a_stale_traceability_link(tmp_path: Path) -> None:
    """물음도 같은 구간을 본다 — `check_all` 10단계가 알려야 한다."""
    root = _trace_repo(tmp_path, f"보기 {TRACE_STALE}")
    _run(root)
    assert _run(root, "--check").returncode == 1
    _run(root, "--sync-refs")
    _run(root)
    _plant(root)
    assert _run(root, "--check").returncode == 0


def test_traceability_generated_rows_are_left_alone(tmp_path: Path) -> None:
    """🔴 대조군 — 생성 행은 생성기의 것이다. 낡은 링크가 있어도 손대지 않는다."""
    row = f"| {TRACE_STALE} | SDD — 아래가 받지 않았다 |"
    root = _trace_repo(tmp_path, f"보기 {TRACE_STALE}", broken_row=row)
    _run(root, "--sync-refs")
    got = _trace(root)
    assert row in got, got
    assert f"보기 {TRACE_FIXED}" in got, got


# 🔴 사람 칸에서도 «경로만» 맞춘다 — 이행 선언 표는 표시 글자를 기계가 읽는다 (결정 5 · A안).
#    실사고(2026-10-23): 별명까지 맞추자 «절» 칸의 `[§3.4]` 가 `[H3코드환기]` 가 되어
#    `check_docs._declaration()` 이 `§N` 을 못 뽑았다 — 요구 114건 중 111쌍의 매핑이 조용히 비었다.
#    위 시험들은 픽스처 별명이 사전 별명과 같아 그것을 못 봤다 — 여기서는 «다르게» 짓는다.

def test_traceability_section_cell_keeps_its_section_number(tmp_path: Path) -> None:
    """«절» 칸 — 경로는 맞추고 `§3.4` 는 그대로 둔다(사전 별명은 `구성`)."""
    root = _trace_repo(tmp_path, "| SR-01 | `tool` | **[§3.4](WRONG.md)<!--r478213905566-->** | 무엇 |")
    _run(root, "--sync-refs")
    got = _trace(root)
    assert "**[§3.4](SDD/tool.md)<!--r478213905566-->**" in got, got


def test_traceability_alias_is_neither_synced_nor_reported(tmp_path: Path) -> None:
    """경로가 맞으면 별명이 사전과 달라도 손대지 않고 `--check` 도 조용하다."""
    line = "보기 [SR-01 받는 절](SDD/tool.md)<!--r478213905566--> 끝"
    root = _trace_repo(tmp_path, line)
    _run(root)
    _plant(root)
    assert _run(root, "--check").returncode == 0
    _run(root, "--sync-refs")
    assert line in _trace(root), _trace(root)


# ── `--sync-refs` 의 물음 출력 · 참조만 맞추기 (DD-TT-04 · Q-453) ─────────────────────
#    2026-11-16 재현(임시 복제본): 틀린 참조 둘에 물음이 파일 이름 한 줄만 찍었고,
#    작업 단계에서 새 계획서 하나의 표기를 맞추자 공유 파일인 사전 두 벌이 바뀌었다.

def _sync_repo(tmp: Path) -> Path:
    root = _repo(tmp, {"a.md": f"# 문서{NL}{NL}{SEC}{NL}",
                       "sub/b.md": f"# 참조{NL}{NL}첫 [틀림하나]<!--r478213905566-->{NL}{NL}"
                                   f"둘 [틀림둘]<!--r478213905566-->{NL}"})
    _run(root)
    return root


def test_sync_refs_check_names_line_and_both_spellings(tmp_path: Path) -> None:
    """물음은 어긋난 참조마다 «파일:줄 — 지금 표기 → 맞출 표기» 를 찍는다."""
    root = _sync_repo(tmp_path)
    r = _run(root, "--sync-refs", "--check")
    out = r.stdout + r.stderr
    assert r.returncode == 1, out
    assert "documents/sub/b.md:3 — [틀림하나]<!--r478213905566--> → " in out, out
    assert "documents/sub/b.md:5 — [틀림둘]<!--r478213905566--> → " in out, out
    assert "[틀림하나]" in (root / "documents" / "sub" / "b.md").read_text(encoding="utf-8")   # 물음은 안 고친다


def test_sync_refs_check_caps_lines_per_file(tmp_path: Path) -> None:
    """파일마다 앞 다섯 줄과 나머지 수."""
    body = NL.join(f"줄{i} [틀림{i}]<!--r478213905566-->{NL}" for i in range(7))
    root = _repo(tmp_path, {"a.md": f"# 문서{NL}{NL}{SEC}{NL}", "sub/b.md": f"# 참조{NL}{NL}{body}"})
    _run(root)
    out = _run(root, "--sync-refs", "--check").stdout
    assert out.count("documents/sub/b.md:") == 5, out
    assert MA.rendered("gen_tags.diff_more", count=2) in out, out


def test_refs_only_fixes_references_and_leaves_dictionaries(tmp_path: Path) -> None:
    """`--refs-only` 는 참조만 맞추고 사전을 쓰지 않는다 — 없이 돌리면 사전이 바뀐다."""
    root = _sync_repo(tmp_path)
    before = _dict_of(root).read_bytes()
    new = root / "documents" / "c.md"
    new.write_bytes(f"# 새{NL}{NL}새 [틀림]<!--r478213905566-->{NL}".encode("utf-8"))
    r = _run(root, "--sync-refs", "--refs-only")
    assert r.returncode == 0, r.stdout + r.stderr
    assert "[틀림]" not in new.read_text(encoding="utf-8")
    assert _dict_of(root).read_bytes() == before
    _run(root, "--sync-refs")
    assert _dict_of(root).read_bytes() != before


def test_parallel_branch_without_refs_only_is_told(tmp_path: Path) -> None:
    """장부에 등록된 병렬 가지에서 사전이 바뀌면 «작업 단계면 --refs-only» 를 알린다(막지 않는다)."""
    root = _sync_repo(tmp_path)
    for args in (["init", "-q", "-b", "w1"], ["config", "user.email", "t@t"], ["config", "user.name", "t"],
                 ["add", "-A"], ["commit", "-qm", "base"]):
        subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True)
    reg = root / ".ledger" / "pending" / "branches" / "w1.json"
    reg.parent.mkdir(parents=True)
    reg.write_text('{"branch": "w1"}', encoding="utf-8")
    (root / "documents" / "c.md").write_bytes(f"# 새{NL}{NL}새 [틀림]<!--r478213905566-->{NL}".encode("utf-8"))
    r = _run(root, "--sync-refs")
    assert r.returncode == 0, r.stdout + r.stderr
    assert MA.has_parts(r.stdout + r.stderr, "gen_tags.parallel_branch"), r.stdout + r.stderr


# ── 고른 파일로 좁힌 전환 (`--convert-links --file` · Q-561 · DD-TT-04 · SR-260) ──────
#   🔴 계획 범위로 묶인 일은 저장소 전체를 고치는 전환을 쓸 수 없었다 — 2026-12-04 `energy_tower`
#      문서 나누기에서 세 번 돌려 세 번 되돌렸다. 고른 파일 밖은 바이트가 그대로여야 한다.
_LINKED = ("---\ntype: reference\nupdated: 2026-09-01\nstatus: reviewed\n---\n\n"
           "## 1. 절 [별명{n}]<!--t33333333333{n}-->\n\n[지도](README.md) 를 본다.\n")


def _narrow_repo(tmp: Path) -> Path:
    root = _repo(tmp, {"README.md": _README_T,
                       "a.md": _LINKED.format(n=1), "b.md": _LINKED.format(n=2)})
    assert _run(root).returncode == 0          # 사전을 먼저 만든다
    return root


def _bytes(root: Path) -> dict:
    return {p: (root / p).read_bytes() for p in ("documents/a.md", "documents/b.md", "documents/Tag.md")}


def test_file_converts_only_the_chosen_file(tmp_path: Path) -> None:
    """★ 고른 문서만 바뀌고, 다른 문서와 Tag 사전은 바이트 그대로다."""
    root = _narrow_repo(tmp_path)
    before = _bytes(root)
    r = _run(root, "--convert-links", "--file", "documents/a.md")
    assert r.returncode == 0, r.stdout + r.stderr
    after = _bytes(root)
    assert "[지도](README.md)<!--r111111111111-->" in after["documents/a.md"].decode("utf-8")
    assert after["documents/b.md"] == before["documents/b.md"]
    assert after["documents/Tag.md"] == before["documents/Tag.md"]


def test_file_accepts_backslash_and_dot_forms(tmp_path: Path) -> None:
    root = _narrow_repo(tmp_path)
    r = _run(root, "--convert-links", "--file", r".\documents\a.md")
    assert r.returncode == 0, r.stdout + r.stderr
    assert "<!--r111111111111-->" in (root / "documents/a.md").read_text(encoding="utf-8")


def test_missing_file_writes_nothing_and_fails(tmp_path: Path) -> None:
    """★ 없는 경로가 하나라도 있으면 고른 다른 파일도 쓰지 않는다 — 실패 코드 · 경로가 출력에 나온다."""
    root = _narrow_repo(tmp_path)
    before = _bytes(root)
    r = _run(root, "--convert-links", "--file", "documents/a.md", "--file", "documents/nope.md")
    assert r.returncode == 1
    assert MA.has_parts(r.stderr, "gen_tags.file_missing")
    assert "documents/nope.md" in r.stderr
    assert MA.has_parts(r.stderr, "gen_tags.file_nothing_written")
    assert _bytes(root) == before


def test_file_outside_the_scan_fails(tmp_path: Path) -> None:
    """있는 파일이라도 전환이 훑지 않는 자리면 «대상 밖» 이다 — 0곳 고침으로 통과하지 않는다."""
    root = _narrow_repo(tmp_path)
    (root / "notes").mkdir()
    (root / "notes" / "x.md").write_bytes(b"[map](../documents/README.md)\n")
    r = _run(root, "--convert-links", "--file", "notes/x.md")
    assert r.returncode == 1
    assert MA.has_parts(r.stderr, "gen_tags.file_out_of_scope")
    assert (root / "notes" / "x.md").read_bytes() == b"[map](../documents/README.md)\n"


def test_file_with_check_prints_places_and_writes_nothing(tmp_path: Path) -> None:
    root = _narrow_repo(tmp_path)
    before = _bytes(root)
    r = _run(root, "--convert-links", "--file", "documents/a.md", "--check")
    assert r.returncode == 0, r.stdout + r.stderr
    assert "documents/a.md:9" in r.stdout
    assert "documents/b.md" not in r.stdout
    assert _bytes(root) == before


def test_file_without_convert_links_fails(tmp_path: Path) -> None:
    root = _narrow_repo(tmp_path)
    before = _bytes(root)
    r = _run(root, "--file", "documents/a.md")
    assert r.returncode == 1
    assert MA.has_parts(r.stderr, "gen_tags.file_needs_mode")
    assert _bytes(root) == before


def test_file_with_both_modes_fails(tmp_path: Path) -> None:
    """쓰는 모드는 하나다 — 전환과 맞추기를 함께 주면 아무것도 쓰지 않는다(Q-565)."""
    root = _narrow_repo(tmp_path)
    before = _bytes(root)
    r = _run(root, "--convert-links", "--sync-refs", "--file", "documents/a.md")
    assert r.returncode == 1
    assert MA.has_parts(r.stderr, "gen_tags.file_needs_mode")
    assert _bytes(root) == before


# ── 고른 파일로 좁힌 맞추기 (`--sync-refs --file` · Q-565 · DD-TT-04 · SR-261) ──────
#   🔴 닻이 옮겨 가면 다른 묶음 문서의 참조 경로까지 바뀐다 — 계획 범위로 묶인 일은 그 파일을 몰래 쓸 수 없다.
#      남은 참조는 확정된 고침이라 «안 맞췄다» 를 알리고 1 로 끝나야 한다.
def _sync_narrow_repo(tmp: Path) -> Path:
    root = _repo(tmp, {"a.md": f"# 문서{NL}{NL}{SEC}{NL}",
                       "b.md": f"# 참조 하나{NL}{NL}첫 [틀림]<!--r478213905566-->{NL}",
                       "c.md": f"# 참조 둘{NL}{NL}둘 [틀림]<!--r478213905566-->{NL}"})
    assert _run(root).returncode == 0          # 사전을 먼저 만든다
    return root


def _sync_bytes(root: Path) -> dict:
    return {p: (root / p).read_bytes() for p in ("documents/b.md", "documents/c.md", "documents/Tag.md")}


def test_sync_file_aligns_only_the_chosen_file_and_reports_the_rest(tmp_path: Path) -> None:
    """★ 고른 문서만 맞추고, 남은 문서는 «파일:줄» 로 알린 뒤 1 — 남은 문서와 사전은 바이트 그대로다."""
    root = _sync_narrow_repo(tmp_path)
    before = _sync_bytes(root)
    r = _run(root, "--sync-refs", "--file", "documents/b.md")
    assert r.returncode == 1, r.stdout + r.stderr
    after = _sync_bytes(root)
    assert "[틀림]" not in after["documents/b.md"].decode("utf-8")
    assert after["documents/c.md"] == before["documents/c.md"]
    assert after["documents/Tag.md"] == before["documents/Tag.md"]
    assert MA.has_parts(r.stdout, "gen_tags.sync_left") and "documents/c.md:3" in r.stdout, r.stdout
    assert MA.rendered("gen_tags.sync_left_hint", count=1) in r.stderr, r.stderr


def test_sync_file_with_every_referrer_chosen_succeeds(tmp_path: Path) -> None:
    """남은 것이 없으면 0 이다 — `--refs-only` 도 맞추기를 뜻하므로 같은 길로 간다."""
    root = _sync_narrow_repo(tmp_path)
    before = _sync_bytes(root)
    r = _run(root, "--refs-only", "--file", "documents/b.md", "--file", "documents/c.md")
    assert r.returncode == 0, r.stdout + r.stderr
    after = _sync_bytes(root)
    assert all("[틀림]" not in after[p].decode("utf-8") for p in ("documents/b.md", "documents/c.md"))
    assert after["documents/Tag.md"] == before["documents/Tag.md"]
    assert not MA.has_parts(r.stdout, "gen_tags.sync_left")


def test_sync_file_missing_or_out_of_scope_writes_nothing(tmp_path: Path) -> None:
    """★ 없는 경로 · 맞추기가 훑지 않는 자리(사전)는 아무것도 쓰지 않고 1 이다."""
    root = _sync_narrow_repo(tmp_path)
    before = _sync_bytes(root)
    r = _run(root, "--sync-refs", "--file", "documents/b.md", "--file", "documents/nope.md")
    assert r.returncode == 1
    assert MA.has_parts(r.stderr, "gen_tags.file_missing") and "documents/nope.md" in r.stderr
    r = _run(root, "--sync-refs", "--file", "documents/Tag.md")
    assert r.returncode == 1
    assert MA.has_parts(r.stderr, "gen_tags.file_out_of_scope")
    assert _sync_bytes(root) == before


def test_sync_file_with_check_splits_chosen_and_left_and_writes_nothing(tmp_path: Path) -> None:
    root = _sync_narrow_repo(tmp_path)
    before = _sync_bytes(root)
    r = _run(root, "--sync-refs", "--file", "documents/b.md", "--check")
    assert r.returncode == 1
    assert MA.rendered("gen_tags.refs_differ", path="documents/b.md") in r.stdout, r.stdout
    assert MA.rendered("gen_tags.sync_left", path="documents/c.md") in r.stdout, r.stdout
    assert _sync_bytes(root) == before


def test_sync_file_refuses_inference(tmp_path: Path) -> None:
    root = _sync_narrow_repo(tmp_path)
    before = _sync_bytes(root)
    for extra in ("--auto-key", "--suggest-refs"):
        r = _run(root, "--sync-refs", extra, "--file", "documents/b.md")
        assert r.returncode == 1
        assert MA.has_parts(r.stderr, "gen_tags.file_with_inference")
    assert _sync_bytes(root) == before


def test_sync_without_file_aligns_the_whole_repository(tmp_path: Path) -> None:
    """고르지 않고 부르면 두 문서가 함께 바뀐다 — 종전 동작."""
    root = _sync_narrow_repo(tmp_path)
    assert _run(root, "--sync-refs").returncode == 0
    for p in ("documents/b.md", "documents/c.md"):
        assert "[틀림]" not in (root / p).read_text(encoding="utf-8")


def test_without_file_the_whole_repository_converts(tmp_path: Path) -> None:
    """고르지 않고 부르면 두 문서가 함께 바뀐다 — 종전 동작."""
    root = _narrow_repo(tmp_path)
    assert _run(root, "--convert-links").returncode == 0
    for p in ("documents/a.md", "documents/b.md"):
        assert "<!--r111111111111-->" in (root / p).read_text(encoding="utf-8")


def test_narrowed_conversion_leaves_the_dictionary_for_the_next_full_run(tmp_path: Path) -> None:
    """사전은 다음 전체 생성이 맞춘다 — `--refs-only` 와 같은 성질이다.

    좁힌 전환 뒤 참조 수가 하나 늘어 `--check` 가 «사전이 낡았다» 로 운다.
    인자 없이 한 번 돌리면 맞고, 그 뒤 `--check` 가 조용하다 — doc-work 의 생성기 차례가 그 자리다.
    """
    root = _narrow_repo(tmp_path)
    assert _run(root, "--convert-links", "--file", "documents/a.md").returncode == 0
    stale = _run(root, "--check")
    assert stale.returncode == 1, stale.stdout + stale.stderr
    docs = {p: p.read_bytes() for p in (root / "documents").rglob("*.md") if p.name != "Tag.md"}
    assert _run(root).returncode == 0
    # 🔴 인자 없는 실행은 사전 «만» 쓴다 — 문서 본문 · 참조 경로는 그대로다(안내가 기대는 성질)
    assert {p: p.read_bytes() for p in docs} == docs
    # 고르지 않은 b.md 의 열쇠 없는 링크와 닻 없는 문서 · 사전은 물음이 남은 몫으로 짚는다(DD-TT-15) — 심기 → 전환 → 물음
    _plant(root)
    assert _run(root, "--convert-links").returncode == 0
    assert _run(root, "--check").returncode == 0


def test_en_root_writes_the_head_row_in_english(tmp_path: Path) -> None:
    """사전의 머리글 표 머리도 문서 언어로 쓴다 — 표지가 없어 `localize` 가 못 받던 자리(DD-RM-91 · Q-590)."""
    root = _repo(tmp_path, {"a.md": "# 문서\n\n## 어떤 절 " + ANCHOR + "\n\n본문.\n"})
    (root / ".doccheck.json").write_text('{"doc_language": "en"}', encoding="utf-8")
    assert _run(root).returncode == 0
    text = _dict_of(root).read_text(encoding="utf-8")
    assert "| Item | Content |" in text and "| 항목 | 내용 |" not in text
    _plant(root)
    assert _run(root, "--check").returncode == 0


def test_ko_root_keeps_the_korean_head_row(tmp_path: Path) -> None:
    root = _repo(tmp_path, {"a.md": "# 문서\n\n## 어떤 절 " + ANCHOR + "\n\n본문.\n"})
    assert _run(root).returncode == 0
    assert "| 항목 | 내용 |" in _dict_of(root).read_text(encoding="utf-8")


# ── 물음이 생성기의 남은 몫을 잰다 · 심기를 고른 파일로 좁힌다 (Q-614 · DD-TT-15 · DD-TT-04 · SR-273 · SR-274 · IT-54) ──
#   🔴 닫기 커밋이 두 생성기를 건너뛰어 닻 · 열쇠가 소리 없이 쌓였다(2026-12-15 · 16 따르는 저장소 셋).
#      물음은 심기 · 전환이 «쓰지 않는 길» 로 낸 것을 그대로 짚고, 아무 파일도 쓰지 않아야 한다.
_FM = "---\ntype: {type}\nupdated: 2026-12-16\nstatus: {status}\n{tag}---\n\n"
_TOP = _FM.format(type="readme", status="reviewed", tag="tag: t111111111111\n") + "# 문서 지도\n"


def _doc(type_: str = "reference", status: str = "draft", tag: str = "", body: str = "# 문서\n") -> str:
    return _FM.format(type=type_, status=status, tag=f"tag: {tag}\n" if tag else "") + body


def _all_bytes(root: Path) -> dict:
    """저장소의 모든 파일 바이트 — 물음 «앞뒤» 를 맞댄다(물음은 쓰지 않는다)."""
    return {q.relative_to(root).as_posix(): q.read_bytes() for q in root.rglob("*") if q.is_file()}


def _left_repo(tmp: Path, files: dict[str, str]) -> Path:
    """닻을 쓰는 저장소 — 사전을 만들고 사전에도 닻을 심어 «남은 몫» 을 고른 문서만으로 둔다."""
    root = _repo(tmp, {"README.md": _TOP, **files})
    assert _run(root).returncode == 0
    assert _run(root, "--plant-anchors", "--file", "documents/Tag.md").returncode == 0
    assert _run(root).returncode == 0          # 좁힌 심기는 사전을 안 쓴다 — 다음 전체 생성이 맞춘다
    return root


_CLOSED = _doc("walkthrough", "closed", "t222222222222", "# 보고\n\n[지도](README.md) 를 본다.\n")


def test_question_fails_on_anchors_and_keys_left_and_writes_nothing(tmp_path: Path) -> None:
    """★ IT-54 (1) 닻 없는 누적 문서 · 박제 문서의 열쇠 없는 링크 → exit 1 · «파일» · «파일:줄» · 쓰지 않는다."""
    root = _left_repo(tmp_path, {"work_task.md": _doc("work_task"), "closed.md": _CLOSED})
    before = _all_bytes(root)
    r = _run(root, "--check")
    assert r.returncode == 1, r.stdout + r.stderr
    assert MA.has_parts(r.stdout, "gen_tags.left_anchor") and "documents/work_task.md" in r.stdout
    # 🔴 박제 문서가 대조군이다 — `검사 D15` 는 그 링크를 건너뛴다
    assert "documents/closed.md:10" in r.stdout, r.stdout
    assert MA.has_parts(r.stdout, "gen_tags.left_hint")
    assert _all_bytes(root) == before


def test_check_all_tag_step_fails_on_the_leftovers(tmp_path: Path) -> None:
    """★ IT-54 (1) 같은 저장소에서 `check_all` 의 «Tag 사전» 단계가 실패로 나온다 — 커밋 전 검사가 실패한다."""
    root = _left_repo(tmp_path, {"work_task.md": _doc("work_task"), "closed.md": _CLOSED})
    p = subprocess.run([sys.executable, str(REPO / "scripts" / "check_all.py"), "--root", str(root), "--quiet"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    step = MA.rendered("check_all.step_tags")
    rows = [ln for ln in (p.stdout + p.stderr).splitlines() if step in ln]
    assert rows and any("exit 1" in ln for ln in rows), p.stdout + p.stderr


def test_question_is_quiet_after_plant_and_convert(tmp_path: Path) -> None:
    """★ IT-54 (2) 심기 → 전환 → 물음 — 두 자리가 나오지 않고 exit 0."""
    root = _left_repo(tmp_path, {"work_task.md": _doc("work_task"), "closed.md": _CLOSED})
    assert _run(root, "--plant-anchors").returncode == 0
    assert _run(root, "--convert-links").returncode == 0
    assert _run(root).returncode == 0
    r = _run(root, "--check")
    assert r.returncode == 0, r.stdout + r.stderr
    assert "documents/work_task.md" not in r.stdout and "documents/closed.md" not in r.stdout


def test_section_text_link_is_a_notice_not_a_failure(tmp_path: Path) -> None:
    """★ IT-54 (3) 표시 글자가 절을 말하는 열쇠 없는 링크만 → 출력되고 exit 0(사람 판단)."""
    body = "# 보고\n\n[§1 지도](README.md) 를 본다.\n"
    root = _left_repo(tmp_path, {"closed.md": _doc("walkthrough", "closed", "t222222222222", body)})
    r = _run(root, "--check")
    assert r.returncode == 0, r.stdout + r.stderr
    assert MA.has_parts(r.stderr, "gen_tags.convert_ask") and "documents/closed.md:10" in r.stderr


def test_floor_places_are_not_reported_and_planting_leaves_them(tmp_path: Path) -> None:
    """★ IT-54 (4) 심기가 빼는 자리(발췌 사본 · frontmatter 없음)와 그리로 가는 열쇠 없는 링크 — 알림으로도 안 나온다."""
    body = "# 보고\n\n[평문](plain.md) · [발췌](Project_Task/module_task/x.md)\n"
    root = _left_repo(tmp_path, {"plain.md": "# 평문\n",
                                 "Project_Task/module_task/x.md": _doc("module_task"),
                                 "closed.md": _doc("walkthrough", "closed", "t222222222222", body)})
    floor = {k: v for k, v in _all_bytes(root).items()
             if k in ("documents/plain.md", "documents/Project_Task/module_task/x.md")}
    r = _run(root, "--check")
    out = r.stdout + r.stderr
    assert r.returncode == 0, out
    assert "plain.md" not in out and "module_task" not in out and "closed.md" not in out
    assert _run(root, "--plant-anchors").returncode == 0
    assert {k: (root / k).read_bytes() for k in floor} == floor
    assert _run(root, "--check").returncode == 0


def _two_repo(tmp: Path) -> Path:
    return _left_repo(tmp, {"a.md": _doc(), "b.md": _doc(), "plain.md": "# 평문\n"})


def _ab(root: Path) -> dict:
    return {k: (root / k).read_bytes() for k in ("documents/a.md", "documents/b.md", "documents/Tag.md")}


def test_plant_file_plants_only_the_chosen_file(tmp_path: Path) -> None:
    """★ IT-54 (5) 둘 중 하나만 고르면 그것만 · 다른 문서와 Tag 사전은 바이트 그대로."""
    root = _two_repo(tmp_path)
    before = _ab(root)
    r = _run(root, "--plant-anchors", "--file", "documents/a.md")
    assert r.returncode == 0, r.stdout + r.stderr
    after = _ab(root)
    assert re.search(r"^tag: t\d{12}$", after["documents/a.md"].decode("utf-8"), re.M)
    assert after["documents/b.md"] == before["documents/b.md"]
    assert after["documents/Tag.md"] == before["documents/Tag.md"]


def test_plant_file_with_a_bad_path_writes_nothing(tmp_path: Path) -> None:
    """★ IT-54 (6) 맞는 경로와 함께 없는 경로 · 대상 밖 경로 → 맞는 문서까지 안 바뀌고 exit 1 · 잘못된 경로가 나온다."""
    root = _two_repo(tmp_path)
    for bad, key in (("documents/nope.md", "gen_tags.file_missing"),
                     ("documents/plain.md", "gen_tags.file_out_of_scope")):
        before = _all_bytes(root)
        r = _run(root, "--plant-anchors", "--file", "documents/a.md", "--file", bad)
        assert r.returncode == 1, r.stdout + r.stderr
        assert MA.has_parts(r.stderr, key) and bad in r.stderr
        assert MA.has_parts(r.stderr, "gen_tags.file_nothing_written")
        assert _all_bytes(root) == before


def test_plant_without_file_plants_the_whole_repository(tmp_path: Path) -> None:
    """★ IT-54 (7) 고르지 않으면 두 문서가 함께 바뀐다."""
    root = _two_repo(tmp_path)
    before = _ab(root)
    assert _run(root, "--plant-anchors").returncode == 0
    after = _ab(root)
    assert after["documents/a.md"] != before["documents/a.md"]
    assert after["documents/b.md"] != before["documents/b.md"]


def test_plant_check_previews_and_writes_nothing(tmp_path: Path) -> None:
    """★ IT-54 (8) `--plant-anchors --check` — 심을 파일만 찍는다 · `--file` 이면 그 하나만 · 바이트 그대로."""
    root = _two_repo(tmp_path)
    before = _all_bytes(root)
    r = _run(root, "--plant-anchors", "--check")
    assert r.returncode == 0, r.stdout + r.stderr
    assert "documents/a.md" in r.stdout and "documents/b.md" in r.stdout
    assert "plain.md" not in r.stdout
    assert MA.has_parts(r.stdout, "gen_tags.plant_would")
    assert not MA.has_parts(r.stdout, "gen_tags.plant_done")
    assert _all_bytes(root) == before
    r = _run(root, "--plant-anchors", "--check", "--file", "documents/a.md")
    assert r.returncode == 0, r.stdout + r.stderr
    assert "documents/a.md" in r.stdout and "documents/b.md" not in r.stdout
    assert _all_bytes(root) == before


def test_file_with_plant_and_convert_fails(tmp_path: Path) -> None:
    """★ IT-54 (9) `--file` 에 쓰는 모드 둘 — 아무것도 안 바뀌고 exit 1."""
    root = _two_repo(tmp_path)
    before = _all_bytes(root)
    r = _run(root, "--plant-anchors", "--convert-links", "--file", "documents/a.md")
    assert r.returncode == 1
    assert MA.has_parts(r.stderr, "gen_tags.file_needs_mode")
    assert _all_bytes(root) == before


def test_leftovers_are_held_before_the_edition(tmp_path: Path) -> None:
    """판 거름 — 그 판 앞의 따르는 저장소는 «돌리되 세지 않는다»(DD-RM-65 · SR-189).

    남은 자리가 그대로 찍히고 · exit 0 · 통과와 다른 표지와 그 판이 함께 나온다.
    """
    root = _left_repo(tmp_path, {"work_task.md": _doc("work_task"), "closed.md": _CLOSED})
    (root / ".doccheck.json").write_text('{"doc_system_version": "v8.351"}', encoding="utf-8")
    before = _all_bytes(root)
    r = _run(root, "--check")
    assert r.returncode == 0, r.stdout + r.stderr
    assert "documents/work_task.md" in r.stdout and "documents/closed.md:10" in r.stdout
    assert MA.has_parts(r.stdout, "gen_tags.left_held") and "v8.352" in r.stdout
    assert "[gen_tags:held count=2 have=v8.351 early=v8.352]" in r.stdout
    assert _all_bytes(root) == before
    (root / ".doccheck.json").write_text('{"doc_system_version": "v8.352"}', encoding="utf-8")
    r = _run(root, "--check")
    assert r.returncode == 1
    assert "[gen_tags:held" not in r.stdout


def test_check_all_marks_the_held_tag_step_apart_from_a_pass(tmp_path: Path) -> None:
    """거른 남은 몫이 있으면 `check_all` 의 «Tag 사전» 줄이 «통과» 가 아니라 판 거름 표지다(SR-189)."""
    root = _left_repo(tmp_path, {"work_task.md": _doc("work_task"), "closed.md": _CLOSED})
    (root / ".doccheck.json").write_text('{"doc_system_version": "v8.351"}', encoding="utf-8")
    p = subprocess.run([sys.executable, str(REPO / "scripts" / "check_all.py"), "--root", str(root), "--quiet"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    step = MA.rendered("check_all.step_tags")
    rows = [ln for ln in p.stdout.splitlines() if step in ln and "v8.352" in ln]
    assert rows, p.stdout
    assert all(MA.rendered("check_all.pass") not in ln for ln in rows), rows


# ── 경로를 못 고친 파일 열쇠 — 풀리면 «죽은 열쇠» 가 아니다 (`Q-622` · [SDD_tag_tool §11.12]<!--r952962551694-->) ──
#   module 만 루트로 돌리면 형제가 없어, 맨 위를 가리키는 파일 열쇠의 경로를 못 고친다.
#   규격 · 캐시 층에서 풀리면 알림 · 캐시 파일이 없으면 루트 «밖» 으로 나가는 것만 보류 · 루트 안은 그대로 결함.

OUT_NUM = "111111111111"            # 이 루트 밖(맨 위)의 파일 닻이라 치는 번호
OUT_LINK = f"[done](../../documents/done.md)<!--r{OUT_NUM}-->"     # documents/ 에서 두 겹 올라가 루트 밖으로
SPEC_LINK = "[README](../../documents/README.md)<!--r788597774391-->"   # 규격 저장소 사전에 있는 파일 닻
IN_LINK = "[gone](gone.md)<!--r222222222222-->"                       # 루트 안 — 어느 층에도 없다


def _module_root(tmp: Path, body: str, cache_rows: list[str] | None) -> Path:
    root = _repo(tmp / "m", {"plan.md": f"# 계획{NL}{NL}{body}{NL}"})
    if cache_rows is not None:
        rows = NL.join(cache_rows)
        (root / "documents" / "Tag_external.md").write_bytes(
            f"# Tag — 밖 이름 캐시{NL}{NL}| 별명 | 번호 | 출처 | 파일 | 절 |{NL}|---|---|---|---|---|{NL}{rows}{NL}".encode("utf-8"))
    _plant(root)
    assert _run(root).returncode == 0
    return root


def _out(r: subprocess.CompletedProcess) -> str:
    return r.stdout + r.stderr


def test_unfixed_file_key_resolved_by_cache_is_a_notice(tmp_path: Path) -> None:
    """캐시에서 풀리는 루트 밖 파일 열쇠 — 죽은 열쇠가 아니라 «경로를 못 고쳤다» 알림 · exit 0."""
    root = _module_root(tmp_path, OUT_LINK,
                        [f"| done | `{OUT_NUM}` | top | documents/done.md | (파일) |"])
    r = _run(root, "--check")
    assert r.returncode == 0, _out(r)
    assert MA.message_head("gen_tags.unfixed_outside") in _out(r), _out(r)
    assert MA.message_head("gen_tags.dead") not in _out(r), _out(r)


def test_unfixed_file_key_resolved_by_spec_dict_is_a_notice(tmp_path: Path) -> None:
    """규격 저장소 사전에서 풀리는 파일 열쇠도 같다 — 캐시가 있어도 없어도."""
    root = _module_root(tmp_path, SPEC_LINK, None)
    r = _run(root, "--check")
    assert r.returncode == 0, _out(r)
    assert MA.message_head("gen_tags.unfixed_outside") in _out(r), _out(r)


def test_no_cache_holds_only_keys_leading_outside(tmp_path: Path) -> None:
    """캐시 파일이 없으면 루트 밖으로 나가는 파일 열쇠는 «판정 보류 N 건» 한 줄 · 세지 않는다 · exit 0."""
    root = _module_root(tmp_path, OUT_LINK, None)
    r = _run(root, "--check")
    assert r.returncode == 0, _out(r)
    assert MA.rendered("gen_tags.pending_no_cache", count=1, cache="documents/Tag_external.md") in _out(r), _out(r)
    assert MA.message_head("gen_tags.dead") not in _out(r), _out(r)


def test_no_cache_still_counts_a_dead_key_inside_the_root(tmp_path: Path) -> None:
    """대조군 — 루트 «안» 을 가리키는데 못 푼 열쇠는 캐시가 없어도 죽은 열쇠다."""
    root = _module_root(tmp_path, IN_LINK, None)
    r = _run(root, "--check")
    assert r.returncode == 1, _out(r)
    assert MA.message_head("gen_tags.dead") in _out(r), _out(r)


def test_cache_present_but_silent_is_still_dead(tmp_path: Path) -> None:
    """대조군 — 캐시 파일이 있는데(비어 있어도) 어느 층에서도 안 풀리면 루트 밖이어도 죽은 열쇠다."""
    root = _module_root(tmp_path, OUT_LINK, [])
    r = _run(root, "--check")
    assert r.returncode == 1, _out(r)
    assert MA.message_head("gen_tags.dead") in _out(r), _out(r)
