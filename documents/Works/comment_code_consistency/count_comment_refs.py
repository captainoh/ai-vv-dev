#!/usr/bin/env python
"""코드 «주석» 이 인용한 것을 정본과 대조한다 — 물음 (2)의 재료.

이 저장소의 주석은 설명이 아니라 «판단 기록» 이다 — 규격 절·요구·검사 코드·판 번호를
인용한다. 문서가 코드를 근거로 삼는 방향은 `check_doc_staleness` 가 재는데,
**코드가 문서를 인용하는 방향은 아무도 안 잰다.** 그 빈자리를 재는 일회용 도구다.

세는 규칙
  (1) 대상은 `scripts/`·`hooks/`·`tests/`·`install/`·`skills/`·`adapters/` 의 .py·.ps1
      🔴 `documents/Works/*/count_*.py` 는 «박제» 라 뺀다 — 그때의 측정을 적는다(체계 §6.4)
  (2) 주석은 «#» 줄과 파이썬 docstring 이다. 코드 줄은 안 본다
  (3) 인용은 계열별 정규식으로 거두고, 계열마다 «정본» 이 따로 있다
  (4) 제외 셋 — 시험 합성 자료 · 번호 없는 제목 · 역사 서술
      🔴 제외는 «지운다» 가 아니라 «표시한다» — 판정은 사람이 한다

사용
  python count_comment_refs.py --root <저장소 루트> [--list <계열>]
"""
from __future__ import annotations

import argparse
import ast
import collections
import re
import sys
from pathlib import Path

SRC_DIRS = ("scripts", "hooks", "tests", "install", "skills", "adapters")
SRC_EXT = (".py", ".ps1")
SKIP_PARTS = {"__pycache__", ".git", "node_modules", ".pytest_cache"}

# ── 계열별 인용 정규식 ────────────────────────────────────────────
PATTERNS = {
    # 🔴 «표지가 한 번만» 붙는다 — `체계 §5.6.1 · §3.12.3` 처럼 둘째부터는 맨 `§` 다.
    #    표지를 요구하면 그 뒤가 통째로 안 보인다 — 회차 A 에서 7건을 놓쳤다(2026-08-30).
    #    그래서 «체계 §» 가 한 번이라도 나온 줄» 이면 그 줄의 맨 `§N` 도 함께 거둔다.
    "체계 §":  re.compile(r"(?:체계\s*)?§\s*(\d+(?:\.\d+)*)"),
    "요구 SR": re.compile(r"\bSR-(\d+)\b"),
    "검사코드": re.compile(r"검사\s*`?([EFWLRD]\d{1,2})`?"),
    "판 v":    re.compile(r"\bv([78]\.\d+)\b"),
    "대기열 Q": re.compile(r"\bQ-(\d+)\b"),
    "ADR-DS":  re.compile("ADR-DS-([0-9]{4})"),
    "ADR":     re.compile("(?<!DS-)ADR-([0-9]{4})"),
}
# 🔴 두 이름공간을 «가른다» — `ADR-DS-0021`(체계)과 `ADR-0021`(이 저장소)은 다른 문서다.
#    번호로만 합치면 한쪽에만 있는 것이 «있다» 로 판정된다.
# 🔴 `Phase N` 은 대조하지 «않는다» — 어느 Feature 의 것인지 주석이 안 밝히는 자리가 많아
#    정본을 고를 수 없다. 못 재는 것을 잰 척하지 않는다.

# ── 제외 표시 ────────────────────────────────────────────────────
#   🔴 «역사 서술» 은 낱말로 가른다. 완전하지 않다 — 그래서 지우지 않고 표시만 한다.
HISTORY = re.compile(r"뺐다|빼다|대체|회수|철회|종전|옛 |이전에|없앴|지웠|였다|했었|되돌")
FIXTURE_DIR = "tests/"
# 🔴 «번호 없는 제목» — 체계 §9·§9 는 파일 전체를 뜻하고 그 파일은 번호 없는 제목을 쓴다.
#    그 사실을 «주석 스스로» 밝히고 있으면 제외로 표시한다.
NO_NUMBER = re.compile(r"번호 없는 제목|폐기 번호")
# 🔴 «다른 표지» — 한 줄에 `체계 §5.3.1 · SDD §2.3` 처럼 계열이 섞인다.
#    표지가 있는 줄만 본다는 규칙만으로는 뒤엣것을 체계 것으로 오독한다(실측 1건).
OTHER_MARK = ("SDD", "SyRS", "OCD", "MRS", "ADR", "계획서", "명세", "SyRS_", "이 문서")
# 🔴 «예시 문자열» — 백틱 안에서 «표기 변환» 을 보이는 자리다. 인용이 아니라 «자료» 다.
BACKTICKED = re.compile(r"`[^`]*`")


def comment_lines(path: Path) -> list[tuple[int, str]]:
    """(줄 번호, 주석 텍스트) — «#» 줄과 docstring."""
    txt = path.read_text(encoding="utf-8", errors="replace")
    out = [(i, l) for i, l in enumerate(txt.split("\n"), 1) if l.strip().startswith("#")]
    if path.suffix != ".py":
        return out
    try:
        tree = ast.parse(txt)
    except SyntaxError:
        return out
    for node in ast.walk(tree):
        if not isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            continue
        doc = ast.get_docstring(node)
        if not doc:
            continue
        base = getattr(node, "lineno", 1)
        out += [(base + k, l) for k, l in enumerate(doc.split("\n"))]
    return sorted(out)


def sources(root: Path) -> list[Path]:
    out = []
    for d in SRC_DIRS:
        for p in sorted((root / d).rglob("*")):
            if p.suffix in SRC_EXT and p.is_file() and not (SKIP_PARTS & set(p.parts)):
                out.append(p)
    return out


# ── 정본 ────────────────────────────────────────────────────────
def truths(root: Path) -> dict[str, set[str]]:
    docs = root / "documents"
    secs = set()
    for p in (docs / "documentation_system").glob("*.md"):
        for m in re.finditer(r"^#{2,6}\s+(\d+(?:\.\d+)*)", p.read_text(encoding="utf-8"), re.M):
            secs.add(m.group(1))
    syrs = (docs / "SyRS" / "SyRS.md").read_text(encoding="utf-8")
    srs = {m.group(1) for m in re.finditer(r"\*\*SR-(\d+)\*\*", syrs)}
    sys.path.insert(0, str(root / "scripts"))
    import check_docs as C                              # noqa: E402
    def _adr(d: Path) -> set[str]:
        return {m.group(1) for f in d.glob("*.md")
                if (m := re.search(r"(\d{4})", f.name))}
    adr_ds = _adr(docs / "documentation_system" / "Decisions")
    adr_repo = _adr(docs / "Decisions")
    vers = set()
    chg = (docs / "documentation_system" / "CHANGELOG.md").read_text(encoding="utf-8")
    for m in re.finditer(r"`v([78]\.\d+)`", chg):
        vers.add(m.group(1))
    qs = set()
    for p in list(docs.glob("Project_Task.md")) + list(docs.glob("Project_Task/**/*.md")):
        qs |= {m.group(1) for m in re.finditer(r"Q-(\d+)", p.read_text(encoding="utf-8"))}
    return {"체계 §": secs, "요구 SR": srs, "검사코드": set(C.CODE_ORDER),
            "판 v": vers, "대기열 Q": qs,
            "ADR-DS": adr_ds, "ADR": adr_repo}


def scan(root: Path) -> tuple[list[dict], collections.Counter]:
    truth = truths(root)
    rows: list[dict] = []
    seen = collections.Counter()
    for p in sources(root):
        rel = p.relative_to(root).as_posix()
        for lineno, text in comment_lines(p):
            has_marker = "체계 §" in text or "체계 §" in text.replace(" ", "")
            for kind, pat in PATTERNS.items():
                if kind == "체계 §" and not has_marker:
                    continue          # 맨 `§` 는 `SDD §2.3` 일 수도 있다 — 표지가 있는 줄만
                for m in pat.finditer(text):
                    val = m.group(1)
                    if kind == "체계 §":
                        before = text[max(0, m.start() - 12):m.start()].rstrip()
                        if any(before.endswith(w) for w in OTHER_MARK):
                            continue          # 남의 계열이다 — 세지도 않는다
                    seen[kind] += 1
                    if val in truth[kind]:
                        continue
                    why = []
                    # 🔴 「시험 자리」는 «제외가 아니라 맥락» 이다 (2026-08-30 판정).
                    #    제외로 두면 tests/ 의 인용이 통째로 묻혀 진짜 결함이 안 보인다 —
                    #    실측: 그렇게 뒀더니 «남는 것 0» 이 되어 낡은 절 번호 3건이 숨었다.
                    ctx = "시험자리" if rel.startswith(FIXTURE_DIR) else "—"
                    if BACKTICKED.search(text) and any(
                            val in b for b in BACKTICKED.findall(text)):
                        why.append("예시문자열")
                    if kind == "요구 SR" and len(val) != 2:
                        why.append("자릿수밖")           # SR-99 · SR-0001 꼴
                    if HISTORY.search(text):
                        why.append("역사서술")
                    if NO_NUMBER.search(text):
                        why.append("번호없는제목")
                    rows.append({"kind": kind, "val": val, "rel": rel,
                                 "line": lineno, "why": "·".join(why) or "—",
                                 "ctx": ctx, "text": text.strip()[:120]})
    return rows, seen


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True)
    ap.add_argument("--list", help="이 계열의 후보를 전부 낸다")
    a = ap.parse_args()
    root = Path(a.root).resolve()
    rows, seen = scan(root)

    print(f"대상 {len(sources(root))}파일 · 인용 {sum(seen.values()):,}건\n")
    print(f"{'계열':<8}{'인용':>7}{'정본밖':>7}{'제외표시':>9}{'남는것':>7}")
    for kind in PATTERNS:
        cand = [r for r in rows if r["kind"] == kind]
        marked = [r for r in cand if r["why"] != "—"]
        print(f"{kind:<8}{seen[kind]:>7}{len(cand):>7}{len(marked):>9}{len(cand)-len(marked):>7}")
    tot = len(rows)
    mk = sum(1 for r in rows if r["why"] != "—")
    print(f"{'합계':<8}{sum(seen.values()):>7}{tot:>7}{mk:>9}{tot-mk:>7}")

    if a.list:
        print(f"\n=== {a.list} — 후보 전량 ===")
        for r in rows:
            if r["kind"] != a.list:
                continue
            print(f"  [{r['why']}|{r['ctx']}] {r['rel']}:{r['line']}  {r['kind']} {r['val']}")
            print(f"      {r['text']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
