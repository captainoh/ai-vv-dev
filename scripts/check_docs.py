#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""문서 서식·정합성 검사기 (공용).

명세: ai_agent_skills/documents/Works/skillization/implementation_plan.md §4
규칙: ai_agent_skills/documents/documentation_system.md §4.6 · §4.2.1 · §4.2.2 · §4.6.1 · §5.2 · §5.3

  E1  고아 표 행          표가 끊겨 파이프가 글자 그대로 찍힌다
  E2  안 닫힌 코드블록     뒷부분이 통째로 코드로 렌더된다
  E3  깨진 상대 링크       클릭해도 열리지 않는다
  W1  표 칸 수 불일치      내용이 한 칸씩 밀린다
  W2  모호 폭 문자         뷰어마다 폭이 갈린다 (§0.1)
  W3  골격 문서            사슬은 이어졌으나 내용이 비었다 (§4.6.1)
  W4  closed 누락          종료된 issue 인데 status 가 closed 가 아니다 (§4.2.1)
  L1  type ↔ 폴더 불일치   수명주기를 type 에서 유도하므로 뒤바뀐다 (§4.2.2)
  L3  정정 배너 누락       status: corrected 인데 배너가 없다 (§5.3)
  F1  frontmatter 누락     type·updated·status
  F2  status 규격 밖       §4.2.1 목록 밖의 값
  F3  frontmatter 필드 규격 밖  §4.2 목록 밖의 «키» (F2 는 값만 본다)
  D1  빈 폴더              체계 §1.1 이 금지

수명주기 판정 (v7.12 · 체계 §4.2.2):
  경로 문자열이 아니라 **type + status** 로 판정한다.
  경로에는 종료 여부가 적혀 있지 않아, 종료된 Works/ 계획서를 갱신형으로 오판했다.
  2026-07-30 실측 — W2 48건 중 17건(35%)이 그 오탐이었다.

  한계 — 구역 단위(체계 §5.2)는 아직 문서 단위로 근사한다.
  누적형 문서의 '머리글 표'(갱신 구역)는 검사에서 빠진다. 작은 구역이라 감수한다.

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
    "withdrawn", "closed", "corrected",
}
REQUIRED_FM = ("type", "updated", "status")

# ── 체계 §4.2 frontmatter 필드 전체 목록 (F3) ──────────────────
#   F2 는 status 의 '값'만 본다. 키를 안 보면 규격 밖 필드가 조용히 늘어난다.
#   2026-07-30 실측: lifecycle(중복 2건) · relates(미등재 6건) 이 그렇게 쌓여 있었다.
VALID_FIELDS = {
    "type", "updated", "status", "source", "id",
    "implements", "verifies", "status_impl", "verdict",
    "supersedes", "relates", "session", "generated_by",
}

# ── 체계 §4.2 type 전체 목록 (F4) ──────────────────────────────
#   F2 는 status 의 '값', F3 는 '키' 를 본다. type 의 '값' 은 아무도 안 봤다.
#   2026-07-30 감사: 규격 밖 type 을 써도 조용히 통과했고,
#   TYPE_LIFECYCLE 에 없는 값은 .get(t, UPDATE) 로 갱신형이 되어 박제 판정이 뒤집힌다.
VALID_TYPE = {
    "mrs", "ocd", "syrs", "sdd", "plan", "test", "test_result",
    "decision", "analysis", "reference", "guide", "log", "report",
    "runbook", "moc", "stub",
}

# 모호 폭 문자 — 원문자류 (체계 §0.1)
AMBIGUOUS = re.compile(r"[\u2460-\u2473\u2776-\u277F\u278A-\u2793\u24F5-\u24FE]")

# ── 수명주기 유도 — type 이 정본이다 (체계 §4.2.2) ──────────────
#   v7.11 까지는 경로 문자열로 박제를 판정했다. 경로에는 종료 여부가 없어
#   종료된 Works/ 계획서를 갱신형으로 오판했다 (2026-07-30 실측: W2 48건 중 17건 오탐).
UPDATE, APPEND, FROZEN = "갱신", "누적", "박제"

TYPE_LIFECYCLE = {
    "mrs": UPDATE, "ocd": UPDATE, "syrs": UPDATE, "sdd": UPDATE,
    "test": UPDATE, "reference": UPDATE, "guide": UPDATE, "moc": UPDATE,
    "stub": UPDATE,
    "log": APPEND,
    "decision": FROZEN, "analysis": FROZEN, "test_result": FROZEN, "report": FROZEN,
    # "plan"·"runbook" 은 문맥 의존 — status: closed 로 가른다 (아래 lifecycle)
    #   runbook 은 체계 §4.2 에 처음부터 있었으나 이 표에 없어 .get(t, UPDATE) 로
    #   갱신형이 됐다 — 닫힌 세션 handoff 가 박제로 판정되지 않았다 (2026-07-30 감사).
}

# 파일명 예외 — type 으로 유도되지 않는 것 (체계 §4.2.2)
NAME_LIFECYCLE = {"glossary.md": APPEND}

# 폴더 → 허용 type (L1). 'stub' 은 어디에나 놓일 수 있다 (체계 §4.10)
FOLDER_TYPES = {
    "MRS": {"mrs"}, "OCD": {"ocd"}, "SyRS": {"syrs"},
    "System_Design": {"sdd"},
    "Implementation": {"plan", "log"},
    "Integration_Test": {"test", "test_result"},
    # 🆕 `reference` 추가 — issue 가 «조회용 산출물» 을 낼 수 있다(대응표·후보 목록 등).
    #    수명주기가 `plan` 과 같은 «갱신» 이라 박제/갱신이 뒤바뀔 위험이 없다.
    #    실측(2026-07-30 triangle_game): 마이그레이션 issue 의 `분류표.md`.
    "Works": {"plan", "log", "report", "reference"},
    "Decisions": {"decision"},
    "Analysis": {"analysis"},
    "Reference": {"reference"},
    "Guide": {"guide"},
}
ROOT_TYPES = {"moc", "log", "reference", "guide"}

# 정정 배너 — status: corrected 는 배너를 함께 가져야 한다 (체계 §5.3 · L3)
CORRECTION_BANNER = re.compile(r"^\s*>.*정정")

# 변경이력 구역 — 어느 문서든 이 구역은 누적이다 (체계 §4.1 · §5.2)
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
    def name(self) -> str:
        return self.rel.rsplit("/", 1)[-1]

    @property
    def lifecycle(self) -> str:
        """수명주기를 type + status 에서 유도한다 (체계 §4.2.2)."""
        if self.name in NAME_LIFECYCLE:
            return NAME_LIFECYCLE[self.name]
        t = self.frontmatter.get("type", "")
        if t in ("plan", "runbook"):
            # plan   — Works/ 는 종료 시 박제, Implementation/ 은 Feature 생애 동안 갱신 (§3.4·§3.7.1)
            # runbook — 세션 handoff 는 살아 있는 동안 갱신, 닫히면 박제 (§1.4)
            return FROZEN if self.frontmatter.get("status") == "closed" else UPDATE
        return TYPE_LIFECYCLE.get(t, UPDATE)

    @property
    def frozen_lines(self) -> bool:
        """이미 쓴 줄을 고치지 않는 문서인가 — W2 를 보고하지 않는다.

        박제와 누적 모두 '기존 줄 불변'이다 (체계 §5).
        누적형의 '머리글 표'(갱신 구역)는 이 근사에서 빠진다 — 모듈 docstring 의 한계 참조.
        """
        return self.lifecycle in (FROZEN, APPEND)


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
    """W2 모호 폭 문자. 박제·누적 문서·변경이력 구역·설명용 예시는 제외 (명세 2 · 체계 §5)."""
    if doc.frozen_lines:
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
    # F3 — 규격 밖 «키». F2 는 status 의 값만 본다 (체계 §4.2)
    for key in doc.frontmatter:
        if key not in VALID_FIELDS:
            out.append(Finding("F3", doc.rel, 1,
                               f"frontmatter 필드 '{key}' 는 체계 §4.2 목록 밖",
                               "새 필드가 필요하면 체계를 먼저 고친다. 중복이면 지운다"))
    status = doc.frontmatter.get("status", "")
    if status and status not in VALID_STATUS:
        out.append(Finding("F2", doc.rel, 1,
                           f"status '{status}' 는 체계 §4.2.1 목록 밖",
                           "새 값이 필요하면 체계를 먼저 고친다"))
    # F4 — 규격 밖 «type 값». 수명주기를 여기서 유도하므로(§4.2.2) 틀리면 박제 판정이 뒤집힌다
    doctype = doc.frontmatter.get("type", "")
    if doctype and doctype not in VALID_TYPE:
        out.append(Finding("F4", doc.rel, 1,
                           f"type '{doctype}' 는 체계 §4.2 목록 밖",
                           "새 종류가 필요하면 §4.2 목록·§4.2.2 유도 표·이 검사기를 함께 고친다"))
    # W3 — frontmatter 만 본다. 본문에서 규칙을 설명하는 줄은 골격이 아니다 (명세 6)
    if status == "skeleton":
        out.append(Finding("W3", doc.rel, 1, "골격 문서 — 내용 미작성",
                           "고치라는 뜻이 아니다. Project_Task 예정에 사건 트리거로 등록됐는지 확인"))
    # L3 — 정정은 배너와 함께여야 한다. 없으면 틀린 본문이 먼저 읽힌다 (체계 §5.3)
    if status == "corrected":
        head = doc.lines[doc.fm_end + 1:doc.fm_end + 26]
        if not any(CORRECTION_BANNER.match(l) for l in head):
            out.append(Finding("L3", doc.rel, doc.fm_end + 1,
                               "status: corrected 인데 정정 배너가 없다",
                               "본문 앞 25행 안에 '> … 정정 …' 배너를 둔다 — 체계 §5.3"))
    return out


def check_placement(doc: Doc) -> list[Finding]:
    """L1 type ↔ 폴더 불일치 (체계 §4.2.2).

    수명주기를 type 에서 유도하므로, type 이 틀리면 박제와 갱신이 뒤바뀐다.
    """
    t = doc.frontmatter.get("type", "")
    if not t or t == "stub":            # stub 은 어디에나 놓인다 (체계 §4.10)
        return []
    # 🆕 README.md 는 «어느 폴더에 있어도» 그 폴더의 문서 지도다 → moc 을 허용한다.
    #    실측(2026-07-30 triangle_game): Implementation/<Unit>/README.md 8건이
    #    Unit 색인 역할인데 L1 이 걸렸다. 폴더 규칙보다 «파일의 역할» 이 우선한다.
    name = doc.rel.split("/")[-1]
    if name == "README.md" and t == "moc":
        return []
    # 🆕 glossary 는 체계 §4.2.2 가 «명시한 예외» 다 — `type: reference` 인데 누적이다.
    #    Unit 단위 용어집(`Implementation/<Unit>/glossary.md`)도 같은 것이므로 면제한다.
    if name.startswith("glossary") and t == "reference":
        return []
    parts = doc.rel.split("/")          # 예: documents/Works/<issue>/plan.md
    if len(parts) < 3:
        allowed, where = ROOT_TYPES, "문서 루트"
    else:
        folder = parts[1]
        if folder not in FOLDER_TYPES:
            return []                   # 모르는 폴더는 판정하지 않는다 (오탐 방지 — 명세 §4.2)
        allowed, where = FOLDER_TYPES[folder], f"{folder}/"
    if t in allowed:
        return []
    return [Finding("L1", doc.rel, 1, f"type '{t}' 는 {where} 에 맞지 않는다",
                    f"허용: {', '.join(sorted(allowed))} — 체계 §4.2.2")]


COMPLETED_SECTION = re.compile(r"^#{2,3}\s*\d*\.?\s*완료")


def check_closed_issues(root: Path, docs_dir: Path) -> list[Finding]:
    """W4 종료된 issue 인데 status 가 closed 가 아니다 (체계 §4.2.1).

    종료 판정의 정본은 Project_Task.md 의 '완료' 구역이다 (체계 §3.13).
    폴더 구조로는 종료를 알 수 없다 — 그것이 v7.11 오탐의 원인이었다.
    """
    task = docs_dir / "Project_Task.md"
    if not task.is_file():
        return []
    done, level, issues = False, 0, set()
    for line in task.read_text(encoding="utf-8").splitlines():
        h = ANY_HEADING.match(line)
        if h:
            if COMPLETED_SECTION.match(line):
                done, level = True, len(h.group(1))
                continue
            if done and len(h.group(1)) <= level:
                done = False
        if not done:
            continue
        for target in LINK.findall(line):
            m = re.search(r"Works/([^/)]+)/", target)
            if m:
                issues.add(m.group(1))

    out: list[Finding] = []
    for issue in sorted(issues):
        for path in sorted((docs_dir / "Works" / issue).glob("*.md")):
            fm = load(path, root).frontmatter
            # report·decision 등은 type 만으로 박제가 확정된다 — closed 가 필요 없다 (§4.2.2)
            if fm.get("type") not in ("plan", "log"):
                continue
            if fm.get("status") != "closed":
                out.append(Finding("W4", str(path.relative_to(root)).replace("\\", "/"), 1,
                                   f"종료된 issue 인데 status='{fm.get('status')}'",
                                   "Project_Task 완료 구역에 등재됐다 — closed 로 바꾼다"))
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
        findings += check_placement(doc)
    findings += check_closed_issues(root, docs_dir)
    findings += check_empty_dirs(root, docs_dir)
    return findings


CODE_ORDER = ["E1", "E2", "E3", "F1", "F2", "F3", "F4", "W1", "W2", "W3", "W4", "L1", "L3", "D1"]
CODE_DESC = {
    "E1": "고아 표 행", "E2": "안 닫힌 코드블록", "E3": "깨진 상대 링크",
    "F1": "frontmatter 누락", "F2": "status 규격 밖", "F3": "frontmatter 필드 규격 밖",
    "F4": "type 규격 밖",
    "W1": "표 칸 수 불일치", "W2": "모호 폭 문자", "W3": "골격 문서",
    "W4": "closed 누락", "L1": "type ↔ 폴더 불일치", "L3": "정정 배너 누락",
    "D1": "빈 폴더",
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
    ap.add_argument("--strict", action="store_true", help="경고(W·L·F2·D1)도 실패로 본다")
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
