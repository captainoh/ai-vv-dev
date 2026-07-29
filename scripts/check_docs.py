#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""문서 서식·정합성 검사기 (공용).

명세: ai_agent_skills/documents/Works/skillization/implementation_plan.md §4
규칙: ai_agent_skills/documents/documentation_system.md §4.6 · §4.2.1 · §4.6.1

  E1  고아 표 행          표가 끊겨 파이프가 글자 그대로 찍힌다
  E2  안 닫힌 코드블록     뒷부분이 통째로 코드로 렌더된다
  E3  깨진 상대 링크       클릭해도 열리지 않는다
  W1  표 칸 수 불일치      내용이 한 칸씩 밀린다
  W2  모호 폭 문자         뷰어마다 폭이 갈린다 (§0.1)
  W3  골격 문서            사슬은 이어졌으나 내용이 비었다 (§4.6.1)
  F1  frontmatter 누락     type·updated·status
  F2  status 규격 밖       §4.2.1 목록 밖의 값
  D1  빈 폴더              체계 §1.1 이 금지

설계 원칙 (계획서 §4.2):
  오탐이 이 스크립트의 최대 적이다. 과잉 보고는 경고를 죽이고,
  더 나쁘게는 '잘못된 수정'을 부른다.
  그래서 "애매하면 보고하지 않는다"가 아니라 **"애매한 이유를 함께 보고한다"**.

읽기 전용이다. --fix 는 없다.
  근거: 자동으로 채우면 근거 없는 값(예: 오늘 날짜)이 들어간다. 명세 8.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

# ── 체계 §4.2.1 status 전체 목록 ───────────────────────────────
VALID_STATUS = {
    "draft", "reviewed", "stale", "skeleton",
    "accepted", "proposed", "superseded",
    "withdrawn", "closed",
}
REQUIRED_FM = ("type", "updated", "status")

# 모호 폭 문자 — 원문자류 (체계 §0.1)
AMBIGUOUS = re.compile(r"[\u2460-\u2473\u2776-\u277F\u278A-\u2793\u24F5-\u24FE]")

# 박제 문서 — W2 가 정당하게 남는 곳 (명세 2)
IMMUTABLE_HINTS = ("Decisions", "Analysis", "walkthrough", "results")

# 변경이력 구역 — 어느 문서든 이 구역은 박제다 (체계 §5.2)
CHANGELOG_HEADING = re.compile(r"^(#{1,6})\s*(변경\s*이력|변경이력|개정\s*이력|Change\s*log|Changelog)", re.I)
ANY_HEADING = re.compile(r"^(#{1,6})\s")

SEVERITY_ERROR = "E"


@dataclass
class Finding:
    code: str
    path: str
    line: int
    message: str
    note: str = ""          # 애매한 이유를 함께 보고한다 (§4.2)

    @property
    def is_error(self) -> bool:
        return self.code.startswith(SEVERITY_ERROR)


@dataclass
class Doc:
    """한 문서를 검사에 필요한 형태로 미리 훑어 둔 것."""
    path: Path
    rel: str
    lines: list[str]
    in_fence: list[bool] = field(default_factory=list)      # 줄별: 코드 펜스 안인가 (명세 1)
    in_changelog: list[bool] = field(default_factory=list)   # 줄별: 변경이력 구역인가 (명세 2)
    frontmatter: dict[str, str] = field(default_factory=dict)
    fm_end: int = 0

    @property
    def immutable(self) -> bool:
        """박제 문서인가 — W2 를 보고하지 않는다."""
        return any(h in self.rel for h in IMMUTABLE_HINTS)


def load(path: Path, root: Path) -> Doc:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    doc = Doc(path=path, rel=str(path.relative_to(root)).replace("\\", "/"), lines=lines)

    # 코드 펜스 — ``` 와 ```` 를 모두 인식한다
    fence = False
    for line in lines:
        if line.lstrip().startswith("```"):
            fence = not fence
            doc.in_fence.append(True)      # 펜스 줄 자체도 '안'으로 본다
        else:
            doc.in_fence.append(fence)

    # 변경이력 구역 — 줄 앵커로 판정한다 (명세 4)
    #   본문에 인용된 '변경이력' 이라는 낱말을 제목으로 오인하지 않으려면 ^# 로 앵커해야 한다.
    in_log, log_level = False, 0
    for i, line in enumerate(lines):
        if doc.in_fence[i]:
            doc.in_changelog.append(in_log)
            continue
        m = CHANGELOG_HEADING.match(line)
        if m:
            in_log, log_level = True, len(m.group(1))
            doc.in_changelog.append(True)
            continue
        h = ANY_HEADING.match(line)
        if h and in_log and len(h.group(1)) <= log_level:
            in_log = False
        doc.in_changelog.append(in_log)

    # frontmatter — 첫 줄이 --- 일 때만
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                doc.fm_end = i
                break
        for line in lines[1:doc.fm_end]:
            m = re.match(r"^([A-Za-z_]+):\s*(.*)$", line)
            if m:
                doc.frontmatter[m.group(1)] = m.group(2).strip()
    return doc


# ── 개별 검사 ──────────────────────────────────────────────────

def strip_quote(s: str) -> str:
    """인용(>) 접두를 벗긴다 — 인용 안의 표도 표다."""
    while s.startswith(">"):
        s = s[1:].lstrip()
    return s


def count_cells(s: str) -> int:
    r"""칸 구분 파이프만 센다. 이스케이프된 \| 는 글자다 (명세 7)."""
    return s.count("|") - s.count("\\|")


def is_separator(s: str) -> bool:
    return bool(re.fullmatch(r"\|[\s:\-|]+\|", s))


def check_tables(doc: Doc) -> list[Finding]:
    """E1 고아 표 행 · W1 칸 수 불일치."""
    out: list[Finding] = []
    block: list[tuple[int, str]] = []

    def flush() -> None:
        if not block:
            return
        rows = [(n, strip_quote(t)) for n, t in block]
        has_sep = any(is_separator(t) for _, t in rows)
        if not has_sep:
            # 표가 아니다 — 구분행이 없으면 파이프가 글자로 찍힌다
            for n, t in rows:
                out.append(Finding("E1", doc.rel, n, "고아 표 행(구분행 없음)", t[:60]))
        else:
            width = count_cells(rows[0][1])
            for n, t in rows:
                if is_separator(t):
                    continue
                c = count_cells(t)
                if c != width:
                    out.append(Finding("W1", doc.rel, n,
                                       f"표 칸 수 불일치 (기대 {width}, 실제 {c})", t[:60]))
        block.clear()

    for i, line in enumerate(doc.lines, 1):
        if doc.in_fence[i - 1]:
            flush()
            continue
        t = strip_quote(line.strip())
        if t.startswith("|") and t.endswith("|") and len(t) > 1:
            block.append((i, line.strip()))
        else:
            flush()
    flush()
    return out


def check_fence(doc: Doc) -> list[Finding]:
    """E2 안 닫힌 코드블록."""
    n = sum(1 for l in doc.lines if l.lstrip().startswith("```"))
    if n % 2:
        return [Finding("E2", doc.rel, len(doc.lines), "코드 펜스가 홀수 — 닫히지 않았다")]
    return []


LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


def check_links(doc: Doc, root: Path) -> list[Finding]:
    """E3 깨진 상대 링크. 코드 펜스 안은 건너뛴다 (명세 1)."""
    out: list[Finding] = []
    for i, line in enumerate(doc.lines, 1):
        if doc.in_fence[i - 1]:
            continue
        # 인라인 코드 안의 링크 예시는 링크가 아니다
        bare = re.sub(r"`[^`]*`", "", line)
        for target in LINK.findall(bare):
            t = target.split("#")[0].strip()
            if not t or re.match(r"^(https?|mailto|file):", t):
                continue
            resolved = (doc.path.parent / t).resolve()
            if resolved.exists():
                continue
            try:
                resolved.relative_to(root.resolve())
                note = ""
            except ValueError:
                # root 밖 — sub repo 단독 환경에서는 정상이다 (체계 §4.9 v7.9)
                note = "root 밖 — sub repo 단독이면 정상"
            out.append(Finding("E3", doc.rel, i, f"깨진 링크: {t}", note))
    return out


def check_ambiguous(doc: Doc) -> list[Finding]:
    """W2 모호 폭 문자. 박제 문서·변경이력 구역·설명용 예시는 제외 (명세 2)."""
    if doc.immutable:
        return []
    out: list[Finding] = []
    for i, line in enumerate(doc.lines, 1):
        if doc.in_changelog[i - 1] or not AMBIGUOUS.search(line):
            continue
        # 백틱 안에만 있으면 '그 문자를 설명하는 예시'다 — 정당하다
        outside = re.sub(r"`[^`]*`", "", line)
        if not AMBIGUOUS.search(outside):
            continue
        found = "".join(sorted(set(AMBIGUOUS.findall(line))))
        out.append(Finding("W2", doc.rel, i, f"모호 폭 문자 {found} — (1) 로 바꾼다",
                           line.strip()[:60]))
    return out


def check_frontmatter(doc: Doc) -> list[Finding]:
    """F1 누락 · F2 status 규격 · W3 골격 문서 (명세 3·5·6)."""
    out: list[Finding] = []
    if not doc.frontmatter:
        return [Finding("F1", doc.rel, 1, "frontmatter 없음")]
    for key in REQUIRED_FM:
        if key not in doc.frontmatter:
            out.append(Finding("F1", doc.rel, 1, f"frontmatter 에 {key} 없음"))
    status = doc.frontmatter.get("status", "")
    if status and status not in VALID_STATUS:
        out.append(Finding("F2", doc.rel, 1,
                           f"status '{status}' 는 체계 §4.2.1 목록 밖",
                           "새 값이 필요하면 체계를 먼저 고친다"))
    # W3 — frontmatter 만 본다. 본문에서 규칙을 설명하는 줄은 골격이 아니다 (명세 6)
    if status == "skeleton":
        out.append(Finding("W3", doc.rel, 1, "골격 문서 — 내용 미작성",
                           "고치라는 뜻이 아니다. Project_Task 예정에 사건 트리거로 등록됐는지 확인"))
    return out


def check_empty_dirs(root: Path, docs_dir: Path) -> list[Finding]:
    """D1 빈 폴더 — 체계 §1.1 이 금지한다."""
    out = []
    for d in sorted(docs_dir.rglob("*")):
        if d.is_dir() and not any(d.iterdir()):
            out.append(Finding("D1", str(d.relative_to(root)).replace("\\", "/"), 0,
                               "빈 폴더 — 지운다(체계 §1.1)"))
    return out


# ── 실행 ───────────────────────────────────────────────────────

def run(root: Path, docs: str) -> list[Finding]:
    docs_dir = root / docs
    if not docs_dir.is_dir():
        print(f"[check_docs] 문서 디렉토리가 없다: {docs_dir}", file=sys.stderr)
        sys.exit(2)
    findings: list[Finding] = []
    for path in sorted(docs_dir.rglob("*.md")):
        doc = load(path, root)
        findings += check_fence(doc)
        findings += check_tables(doc)
        findings += check_links(doc, root)
        findings += check_ambiguous(doc)
        findings += check_frontmatter(doc)
    findings += check_empty_dirs(root, docs_dir)
    return findings


CODE_ORDER = ["E1", "E2", "E3", "F1", "F2", "W1", "W2", "W3", "D1"]
CODE_DESC = {
    "E1": "고아 표 행", "E2": "안 닫힌 코드블록", "E3": "깨진 상대 링크",
    "F1": "frontmatter 누락", "F2": "status 규격 밖",
    "W1": "표 칸 수 불일치", "W2": "모호 폭 문자", "W3": "골격 문서", "D1": "빈 폴더",
}


def report(findings: list[Finding], root: Path, docs: str) -> None:
    total_docs = len(list((root / docs).rglob("*.md")))
    by_code: dict[str, list[Finding]] = {}
    for f in findings:
        by_code.setdefault(f.code, []).append(f)

    print(f"[check_docs] {root}/{docs} — 문서 {total_docs}개")
    if not findings:
        print("  문제 없음")
        return
    for code in CODE_ORDER:
        items = by_code.get(code)
        if not items:
            continue
        kind = "오류" if code.startswith(SEVERITY_ERROR) else "경고"
        print(f"\n  [{code}] {CODE_DESC[code]} — {len(items)}건 ({kind})")
        for f in items:
            loc = f"{f.path}:{f.line}" if f.line else f.path
            print(f"     {loc}")
            print(f"       {f.message}" + (f"   ← {f.note}" if f.note else ""))


def main() -> int:
    ap = argparse.ArgumentParser(description="문서 서식·정합성 검사 (읽기 전용)")
    ap.add_argument("--root", default=".", help="프로젝트 루트 (절대경로 하드코딩 금지)")
    ap.add_argument("--docs", default="documents", help="문서 디렉토리 이름")
    ap.add_argument("--json", action="store_true", help="기계용 출력")
    ap.add_argument("--strict", action="store_true", help="경고(W·F2·D1)도 실패로 본다")
    args = ap.parse_args()

    root = Path(args.root).resolve()
    findings = run(root, args.docs)

    if args.json:
        print(json.dumps([f.__dict__ for f in findings], ensure_ascii=False, indent=2))
    else:
        report(findings, root, args.docs)

    errors = [f for f in findings if f.is_error]
    if errors or (args.strict and findings):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
