# -*- coding: utf-8 -*-
"""`검사 D69` — 고쳐 나가는 문서가 나눌 만큼 커졌다 (`Q-329`).

설계: [DD-RM-86]<!--r252669589737--> · 설정 열쇠 [설정파일]<!--r284756006030--> 의 `doc_read_bytes`.
요구: [SR-220]<!--r829492292534--> — 검증 칸을 그대로 짝으로 둔다.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402

LF = chr(10)


def _doc(tmp: Path, rel: str, typ: str, size: int, extra: list[str] | None = None,
         status: str = "draft") -> Path:
    head = LF.join(["---", f"type: {typ}", "updated: 2026-11-17", f"status: {status}",
                    *(extra or []), "---", "", "# 제목", ""]) + LF
    body = head + "x" * max(0, size - len(head.encode("utf-8")))
    p = tmp / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(body.encode("utf-8"))
    assert len(p.read_bytes()) == size
    return p


def _d69(tmp: Path, p: Path, cap: int = 1000) -> list:
    doc = C.load(p, tmp)
    return [x for x in C.check_doc_size(doc, C.Thresholds(doc_read_bytes=cap)) if x.code == "D69"]


# ── 뜬다 · 침묵한다 ────────────────────────────────────────────────────────

def test_D69_문턱을_넘긴_갱신형에서_뜬다(tmp_path: Path):
    p = _doc(tmp_path, "documents/SDD/010_SDD_x.md", "sdd", 1001)
    got = _d69(tmp_path, p)
    assert len(got) == 1
    assert "1,001" in got[0].message and "1,000" in got[0].message


def test_D69_문턱_이하는_침묵한다(tmp_path: Path):
    p = _doc(tmp_path, "documents/SDD/010_SDD_x.md", "sdd", 1000)
    assert _d69(tmp_path, p) == []


# ── 빼는 것 넷 ─────────────────────────────────────────────────────────────

def test_D69_생성물_색인은_침묵한다(tmp_path: Path):
    p = _doc(tmp_path, "documents/Works/README.md", "works_index", 5000)
    assert _d69(tmp_path, p) == []


def test_D69_generated_by_가_있으면_침묵한다(tmp_path: Path):
    p = _doc(tmp_path, "documents/glossary_candidates.md", "reference", 5000,
             extra=["generated_by: tools/harvest_glossary.py"])
    assert _d69(tmp_path, p) == []


def test_D69_박제는_침묵한다(tmp_path: Path):
    p = _doc(tmp_path, "documents/Decisions/0001_x.md", "decision", 5000)
    assert _d69(tmp_path, p) == []


def test_D69_누적은_침묵한다(tmp_path: Path):
    p = _doc(tmp_path, "documents/SDD/CHANGELOG.md", "changelog", 5000)
    assert _d69(tmp_path, p) == []


def test_D69_닫힌_작업_묶음_안은_침묵한다(tmp_path: Path):
    _doc(tmp_path, "documents/Works/b/work_plan.md", "work_plan", 300, status="closed")
    p = _doc(tmp_path, "documents/Works/b/tables.md", "reference", 5000)
    assert _d69(tmp_path, p) == []


def test_D69_열린_작업_묶음_안은_뜬다(tmp_path: Path):
    _doc(tmp_path, "documents/Works/b/work_plan.md", "work_plan", 300)
    p = _doc(tmp_path, "documents/Works/b/tables.md", "reference", 5000)
    assert len(_d69(tmp_path, p)) == 1


def test_D69_계획서가_없는_작업_폴더_안은_뜬다(tmp_path: Path):
    p = _doc(tmp_path, "documents/Works/b/tables.md", "reference", 5000)
    assert len(_d69(tmp_path, p)) == 1


def test_D69_이행표는_사람_칸이_있어도_침묵한다(tmp_path: Path):
    # 줄은 생성기가 세우고 칸은 사람이 채운다 — `generated_by` 도 생성물 `type` 도 없다(Q-551)
    p = _doc(tmp_path, C.MIGRATION_TABLE_REL, "reference", 5000, status="reviewed")
    assert _d69(tmp_path, p) == []


def test_D69_이행표_옆의_같은_크기_문서는_뜬다(tmp_path: Path):
    # 빼는 것은 그 경로 «하나» 다 — 같은 폴더 · 같은 `type` 이어도 다른 문서는 운다
    rel = str(Path(C.MIGRATION_TABLE_REL).with_name("migration_notes.md")).replace("\\", "/")
    p = _doc(tmp_path, rel, "reference", 5000, status="reviewed")
    assert len(_d69(tmp_path, p)) == 1


def test_D69_이행표_경로는_한_곳의_상수다():
    # 경로를 검사기에 따로 적지 않는다 — 검사기 · 생성기가 같은 상수를 본다(DD-RM-86 «어기면»)
    import gen_migration_table as G
    import migration_table_path as P
    assert C.MIGRATION_TABLE_REL is P.TABLE_REL
    assert G.TABLE_REL is P.TABLE_REL       # 생성기의 이름은 그대로 — edition_step 이 쓴다(check_all 은 모듈 쪽을 들여온다 · Q-564)


_SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"


def _loaded_after(imports: str) -> set[str]:
    # 깨끗한 프로세스에서 들여온 뒤 실린 모듈 이름 — 단독 실행(`--file`) · hook 경로와 같은 조건
    import json
    import subprocess
    code = (f"import sys, json; sys.path.insert(0, r'{_SCRIPTS}'); {imports}; "
            "print(json.dumps(sorted(sys.modules)))")
    r = subprocess.run([sys.executable, "-I", "-c", code], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return set(json.loads(r.stdout.strip().splitlines()[-1]))


def test_D69_생성기를_들여와도_순환이_없다():
    # 어느 차례로 먼저 들여와도 선다
    for first, second in (("check_docs", "gen_migration_table"), ("gen_migration_table", "check_docs")):
        _loaded_after(f"import {first}; import {second}")


def test_D69_검사기는_생성기_전용_모듈을_싣지_않는다():
    # SDD_RM §22.1 · §23.1 의 경계 — 이행표 경로 때문에 그 경계가 무너지지 않는다(DD-RM-86 «왜»)
    got = _loaded_after("import check_docs")
    assert "gen_common" not in got
    assert "gen_migration_table" not in got


def test_D69_경로_모듈은_표준_라이브러리만_쓴다():
    import ast
    tree = ast.parse((_SCRIPTS / "migration_table_path.py").read_text(encoding="utf-8"))
    names = {a.name.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
    names |= {n.module.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module}
    assert names <= {"__future__"}


def test_D69_문서_루트_밖은_침묵한다(tmp_path: Path):
    p = _doc(tmp_path, "skills/s/references/long.md", "reference", 5000)
    assert _d69(tmp_path, p) == []


# ── 문턱 · 편집 순간 ───────────────────────────────────────────────────────

def test_D69_기본_문턱은_래칫_1차다():
    assert C.Thresholds().doc_read_bytes == 103000


def test_D69_설정_파일로_문턱을_바꾼다(tmp_path: Path):
    (tmp_path / C.CONFIG_NAME).write_text('{"doc_read_bytes": 300}', encoding="utf-8")
    th = C.Thresholds.load(tmp_path, {})
    assert th.doc_read_bytes == 300
    p = _doc(tmp_path, "documents/SDD/010_SDD_x.md", "sdd", 301)
    assert len([x for x in C.check_doc_size(C.load(p, tmp_path), th) if x.code == "D69"]) == 1


def test_D69_설정_열쇠가_전수에_든다():
    assert "doc_read_bytes" in C.config_keys()


def test_D69_편집_순간과_일괄_검사가_같다(tmp_path: Path):
    p = _doc(tmp_path, "documents/SDD/010_SDD_x.md", "sdd", 2001)
    th = C.Thresholds(doc_read_bytes=2000)
    one = [(x.code, x.message) for x in C.run_one(tmp_path, p, th) if x.code == "D69"]
    allr = [(x.code, x.message) for x in C.run(tmp_path, "documents", th) if x.code == "D69"]
    assert one and one == allr


def test_D69_이행표는_편집_순간과_일괄_검사가_함께_침묵한다(tmp_path: Path):
    p = _doc(tmp_path, C.MIGRATION_TABLE_REL, "reference", 2001, status="reviewed")
    th = C.Thresholds(doc_read_bytes=2000)
    assert [x for x in C.run_one(tmp_path, p, th) if x.code == "D69"] == []
    assert [x for x in C.run(tmp_path, "documents", th) if x.code == "D69"] == []


def test_D69_코드가_등재됐다():
    assert "D69" in C.CODE_DESC
    assert "D69" in C.UNIVERSAL_CODES
