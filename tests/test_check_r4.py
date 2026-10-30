# -*- coding: utf-8 -*-
"""`검사 R4`·`R5` — 문서가 «없는 코드 심볼» 을 · 아는 언어가 없다 (SR-46 · SR-19).

🔴 2026-09-10 에 두 코드로 «갈랐다» — 종전에는 둘 다 `R4` 였다.

🔴 `검사 R3` 의 거울상이다 — 저쪽은 소스 → 문서 절, 이쪽은 문서 → 코드 심볼.
   가르는 것은 «낱말» 이 아니라 «구역» 이다(변경이력 · 생성물 · 대기열).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402

LF = chr(10)
SRC = "SOURCE_LANGS = 1" + LF + "def source_files():" + LF + "    pass" + LF


def _write(p: Path, text: str) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(text.replace(LF, chr(10)).encode("utf-8"))


def _run(tmp: Path, body: str, fm: str = "type: sdd" + LF + "status: draft") -> list:
    _write(tmp / "scripts" / "tool.py", SRC)
    _write(tmp / "documents" / "d.md", "---" + LF + fm + LF + "---" + LF + LF + body)
    return C.check_doc_symbols(tmp, tmp / "documents")


def test_dead_symbol(tmp_path):
    """본 시험 — 코드에 없는 이름을 살아 있는 것처럼 적으면 알린다."""
    f = _run(tmp_path, "계열 지도는 `ID_PATTERNS` 가 갖는다." + LF)
    assert [x.code for x in f] == ["R4"]


def test_live_symbol(tmp_path):
    """대조군 — 선언된 이름에는 침묵한다."""
    assert _run(tmp_path, "표는 `SOURCE_LANGS` 가 갖는다." + LF) == []


def test_three_shapes(tmp_path):
    """본 시험 — 세 모양을 다 본다(선행 밑줄 · 전대문자 · 호출 표기)."""
    body = "`_gone` 과 `GONE_X` 와 `gone_fn()` 이다." + LF
    assert len(_run(tmp_path, body)) == 3


def test_file_name_shape_is_silent(tmp_path):
    """대조군 — 파일·문서 이름 꼴은 안 본다. 넓히면 512건이 전건 오탐이었다."""
    assert _run(tmp_path, "`check_all` 과 `md_to_video` 를 본다." + LF) == []


def test_stdlib_is_silent(tmp_path):
    """대조군 — 표준 라이브러리는 이 저장소가 선언하지 않는다."""
    assert _run(tmp_path, "`write_bytes()` 로 적는다." + LF) == []


def test_changelog_zone_is_silent(tmp_path):
    """대조군 — 변경이력 «구역» 은 역사 서술이다. 낱말이 아니라 구역으로 가른다."""
    body = "## 변경이력" + LF + LF + "- `ID_PATTERNS` 를 지웠다." + LF
    assert _run(tmp_path, body) == []


def test_frozen_doc_is_silent(tmp_path):
    """대조군 — 박제는 그때의 사실이다."""
    fm = "type: walkthrough" + LF + "status: closed"
    assert _run(tmp_path, "`ID_PATTERNS` 가 있었다." + LF, fm=fm) == []


def test_doc_name_is_silent(tmp_path):
    """대조군 — 문서 이름은 코드 이름이 아니다. 번호 앞머리를 떼도 같다 (2026-10-30 · Phase 265)."""
    _write(tmp_path / "documents" / "SDD" / "070_SDD_UI.md", "# UI" + LF)
    _write(tmp_path / "documents" / "GUIDE_MAIN.md", "# 안내" + LF)
    assert _run(tmp_path, "`SDD_UI` 와 `070_SDD_UI` 와 `GUIDE_MAIN` 을 본다." + LF) == []


def test_doc_name_does_not_hide_other_names(tmp_path):
    """대조군 — 문서 이름과 «같은» 이름만 뺀다. 비슷한 이름은 여전히 운다."""
    _write(tmp_path / "documents" / "SDD" / "070_SDD_UI.md", "# UI" + LF)
    f = _run(tmp_path, "`SDD_UI_X` 를 본다." + LF)
    assert [x.code for x in f] == ["R4"]


def test_fence_is_silent(tmp_path):
    """대조군 — 코드 펜스 안은 예시다."""
    body = "```" + LF + "`ID_PATTERNS`" + LF + "```" + LF
    assert _run(tmp_path, body) == []


def test_declaration_not_mention(tmp_path):
    """🔴 본 시험 — 주석의 «언급» 은 선언이 아니다.

    `SKILL_REF`·`TAG_NEST` 가 실제로 이 꼴이었다 — 주석이 *«지웠다»* 라고
    말하는 자리에만 남아, `grep` 으로 세면 「있다」가 되고 검사가 침묵한다.
    """
    _write(tmp_path / "scripts" / "tool.py",
           SRC + "# 🔴 `GONE_X` 를 지웠다 — 부르는 곳이 없었다." + LF)
    _write(tmp_path / "documents" / "d.md",
           "---" + LF + "type: sdd" + LF + "status: draft" + LF + "---" + LF + LF
           + "`GONE_X` 가 갖는다." + LF)
    assert [x.code for x in C.check_doc_symbols(tmp_path, tmp_path / "documents")] == ["R4"]


def test_env_read_counts_as_declaration(tmp_path):
    """🔴 본 시험 — 환경 변수는 «읽는 자리» 가 선언이다 (2026-10-11).

    코드는 그 이름을 문자열로만 갖는다(`os.environ.get("X")`). 종전에는 선언으로 안 거둬
    `md_to_video` 의 `GOOGLE_TTS_API_KEY` · `GOOGLE_APPLICATION_CREDENTIALS` 가 «코드에 없다» 로 11건 떴다.
    """
    _write(tmp_path / "scripts" / "tool.py", SRC
           + 'key = os.environ.get("TTS_API_KEY")' + LF
           + 'path = os.getenv("SA_CREDENTIALS", "")' + LF
           + 'home = os.environ["APP_HOME_DIR"]' + LF)
    _write(tmp_path / "documents" / "d.md",
           "---" + LF + "type: sdd" + LF + "status: draft" + LF + "---" + LF + LF
           + "`TTS_API_KEY` · `SA_CREDENTIALS` · `APP_HOME_DIR` 를 둔다." + LF)
    assert C.check_doc_symbols(tmp_path, tmp_path / "documents") == []


def test_env_read_in_comment_is_not_declaration(tmp_path):
    """대조군 — 주석 안의 읽기는 선언이 아니다(`test_declaration_not_mention` 과 같은 선)."""
    _write(tmp_path / "scripts" / "tool.py", SRC + '# os.environ.get("GONE_KEY") 는 지웠다' + LF)
    _write(tmp_path / "documents" / "d.md",
           "---" + LF + "type: sdd" + LF + "status: draft" + LF + "---" + LF + LF
           + "`GONE_KEY` 를 둔다." + LF)
    assert [x.code for x in C.check_doc_symbols(tmp_path, tmp_path / "documents")] == ["R4"]


def test_env_name_only_in_message_is_not_declaration(tmp_path):
    """대조군 — 안내 문자열에 이름이 «나오는» 것은 읽기가 아니다 — 읽는 줄을 지우면 운다."""
    _write(tmp_path / "scripts" / "tool.py", SRC + 'die("Set OLD_API_KEY first")' + LF)
    _write(tmp_path / "documents" / "d.md",
           "---" + LF + "type: sdd" + LF + "status: draft" + LF + "---" + LF + LF
           + "`OLD_API_KEY` 를 둔다." + LF)
    assert [x.code for x in C.check_doc_symbols(tmp_path, tmp_path / "documents")] == ["R4"]


def test_tests_dir_counts_as_declaration(tmp_path):
    """대조군 — `tests/` 의 helper 는 실물이다(`R3` 와 축이 반대다)."""
    _write(tmp_path / "scripts" / "tool.py", SRC)
    _write(tmp_path / "tests" / "helpers.py", "def turn_fixture():" + LF + "    pass" + LF)
    _write(tmp_path / "documents" / "d.md",
           "---" + LF + "type: sdd" + LF + "status: draft" + LF + "---" + LF + LF
           + "`turn_fixture()` 를 쓴다." + LF)
    assert C.check_doc_symbols(tmp_path, tmp_path / "documents") == []


# ── `검사 R5` · SR-19 — 언어가 달라도 «조용히 꺼지지» 않는다 ──────────────

def test_unknown_language_is_reported(tmp_path):
    """🔴 본 시험 — 아는 언어가 없으면 «침묵하지 않는다».

    0건은 «깨끗함» 과 구별되지 않는다. 2026-08-05 에 `D3` 가 그 꼴로 꺼졌다.
    """
    # 🔴 `dart` 는 2026-09-01 에 아는 언어가 됐다(Phase 185) — 아직 «모르는» 것으로 바꿨다
    _write(tmp_path / "scripts" / "main.rb", "def main; end" + LF)
    f = C.check_lang_coverage(tmp_path)
    assert [x.code for x in f] == ["R5"]


def test_known_language_is_silent(tmp_path):
    """대조군 — 아는 언어가 하나라도 있으면 조용하다."""
    _write(tmp_path / "scripts" / "tool.py", SRC)
    assert C.check_lang_coverage(tmp_path) == []


def test_powershell_is_read(tmp_path):
    """🔴 본 시험 — `.ps1` 을 읽는다. `install/` 이 그래서 통째로 안 보였다."""
    _write(tmp_path / "install" / "a.ps1", "function Get-Thing {}" + LF)
    assert C.check_lang_coverage(tmp_path) == []
    assert [f.name for f in C.source_files(tmp_path)] == ["a.ps1"]


# ── 🔴 갈림 자체를 지킨다 (2026-09-10) ─────────────────────────────────

def test_세_검사가_서로_다른_코드를_낸다(tmp_path):
    """🔴 본 시험 — 한 코드로 합치면 «규격이 정의한 뜻» 과 갈라진다.

    등재처는 `R4` 를 「없는 코드 심볼」로만 정의한다. 나머지 둘을 같은 코드로 내면
    화면의 코드를 규격에서 찾았을 때 다른 설명이 나오고, 고침 안내도 쓸 수 없다.
    래칫이 셋을 «합산» 하는 것이 더 조용한 갈래다(`SDD` §2.3).
    """
    _write(tmp_path / "scripts" / "main.rb", "def main; end" + LF)
    assert [x.code for x in C.check_lang_coverage(tmp_path)] == ["R5"]

    root = tmp_path / "b"
    _write(root / "scripts" / "tool.py", SRC)
    for i in range(C.OUT_OF_LIST_MIN):
        _write(root / "app" / f"m{i}.py", "x = 1" + LF)
    assert [x.code for x in C.check_src_coverage(root)] == ["R6"]

    body = "`_no_such_symbol` 을 쓴다." + LF
    assert [x.code for x in _run(tmp_path / "c", body)] == ["R4"]


def test_세_코드가_전수_목록에_있다():
    """등재처 여섯 중 «코드 안» 셋 — 빠지면 `검사 D3`·`D28` 이 조용히 헛돈다."""
    for code in ("R4", "R5", "R6"):
        assert code in C.CODE_ORDER, code
        assert code in C.CODE_DESC, code
        assert code in C.UNIVERSAL_CODES, code
