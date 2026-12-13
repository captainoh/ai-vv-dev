#!/usr/bin/env python3
"""번호 장부 — 사슬 안 번호를 조정자 AI 세션이 발급하고, 들이기에서 장부 밖 번호를 막는다.

설계: [SDD_RM §25]<!--r220421373998--> (DD-RM-79) · 병렬 후보 [SDD_RM §25.6]<!--r507461917199--> (DD-RM-80)
      · 스케줄 · 상한 [SDD_RM §25.7]<!--r429800395921--> (DD-RM-81) · 계획 밖 [SDD_RM §25.8]<!--r185256378122--> (DD-RM-82)
      · 분류 안 번호 [SDD_RM §25.9]<!--r194256215620--> (DD-RM-103)
요구: [SR-209]<!--r810789761507--> · [SR-210]<!--r216233988305--> · [SR-211]<!--r268627642010-->
      · [SR-212]<!--r254033739609--> · [SR-213]<!--r459211321895--> · [SR-262]<!--r594860086099-->

명령(조정자 AI 세션은 저장소 밖에서 `--root <저장소>` 로 부른다)
  claim [--takeover]                       주인 조정자를 적는다 · 넘겨받는다
  schedule --plan <계획서> …                의존 그래프 · 물결 · 들이기 순서 — 여는 것은 사람이다
  limit [--set <N> --by <사람의 원문>]      이 장치의 함께 열 수 상한 · 추천값 · 지난 회차
  open-branch <가지> [--plan <계획서>] [--allow-overlap <사유>] [--allow-unscheduled <사유>]
  reserve <Q|SR|OC|IT|DD|Phase> --branch <가지> [--abbr RM] [--feature <Unit>/<Feature>] [--purpose …]
          [--category AB]                   분류 번호를 켠 project 의 SR · OC · IT — 그 큰 분류 안 다음 번호
  release <별명>                            쓰지 않은 커밋 전 발급을 지운다
  close-branch <가지>                       들이기 단계를 마친 가지를 내리고 그 회차를 남긴다
  list                                      누구나 — 주인 · 병렬 가지 · 발급 · 정리할 것
  land [--branch <가지>]                    들이기 단계의 작업자 — 그 가지 몫을 커밋본 자리로 옮겨 적는다
  candidates [--plan <계획서> …]            병렬 후보 — 세 겹의 확신도
  check                                     `check_all` 20단계 — 들이기 검사 · 계획 밖 파일

장부의 꼴 — 커밋하지 않는 것은 모두 `pending/` 안이다(그 자리만 무시 규칙에 든다)
  .ledger/pending/owner.json               주인 조정자
  .ledger/pending/branches/<가지>.json     병렬 가지 · 계획서 · 겹침 · 스케줄을 넘긴 사유 · 물결
  .ledger/pending/closed/<가지>-<때>.json  닫은 회차 — 연 때 · 닫은 때 · 그때의 상한 · 받은 번호
  .ledger/pending/schedule.json            마지막으로 짠 물결 · 들이기 순서
  .ledger/pending/<공간>/<별명>.json       커밋 전 발급
  .ledger/<공간>/<별명>.json               커밋본 — 들이기 단계의 작업자가 «Ledger: …» 로 커밋한다
함께 열 수 상한은 장치 설정(`.surface_check.json` · git 밖)의 열쇠 `parallel_bundle_limit` 이다.

🔴 호출자 확인은 실수 방지이지 인증이 아니다([SR-210]<!--r216233988305-->).
🔴 막는 것은 «등록된 병렬 가지» 뿐이다 — 핑퐁 가지 · 따르는 저장소 · 기준 가지(원래 작업 폴더가 꺼낸 가지 · DD-RM-79)는 해당 없음이다.
🔴 `land` 는 들이기 단계에 든 가지가 꺼내진 작업 폴더에만 쓴다 — 원래 작업 폴더에 쓰면 fast-forward 가 멈춘다(Q-459).
"""
from __future__ import annotations

import argparse
import json
import os
import posixpath
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import display_language as DL  # noqa: E402
import struct_words as SW  # noqa: E402 — 구조 낱말은 표에서 고른다(DD-RM-91)

LEDGER = ".ledger"
PENDING = "pending"
BRANCHES = "branches"
CLOSED = "closed"
SCHEDULE = "schedule.json"
OWNER = "owner.json"
#: 장치 설정의 열쇠 — 표면 검토 설정 파일 안에서도 뜻이 드러나게(DD-RM-81 · 조정 쪽 결정 C10)
LIMIT_KEY = "parallel_bundle_limit"
#: 계획 밖으로 세지 않는 것 — 모든 묶음이 들이기에서 고치는 공유 파일 · 생성물(DD-RM-82)
SHARED_FILES = {"documents/Project_Task.md", "documents/Tag.md", "documents/documentation_system/Tag.md",
                "documents/Works/README.md", "documents/.doc_provenance.json", "documents/.doc_warnings.json",
                "documents/metrics.md"}
SHARED_PREFIX = ("documents/Project_Task/", ".ledger/")
SHARED_SUFFIX = ("/feature_task.md",)
SESSION_ENV = "CLAUDE_CODE_HOST_SESSION_ID"
#: 조정자 AI 세션의 작업 폴더에 두는 표지 파일 — 저장소 밖이다([SDD_RM §25]<!--r220421373998--> 호출자 확인 (2))
MARKER = ".number_ledger_session"
CHANGELOG = "CHANGELOG.md"            # 사슬 층 변경이력 — 겹침에서 뺀다(DD-RM-80)
KINDS = ("Q", "SR", "OC", "IT", "DD", "Phase")   # IT — 시험 항목(Q-496 · SR-221)
ALIAS = re.compile(r"^(?:(Q|SR|OC|IT)-(\d+)|DD-([A-Z]+)-(\d+)|Phase-([\w.\-]+?)-(\d+))$")
PHASE_FILE = re.compile(r"^documents/Implementation/(.+)/feature_task/phase_(\d+)(?:_[^/]+)?\.md$")
EXIT_REFUSE = 3
CATEGORY_KINDS = {"SR": "syrs", "OC": "ocd", "IT": "test"}   # 분류 번호를 받는 계열 → 문서 type(DD-RM-103)
CATEGORY_ARG = re.compile(r"^\d{2}$")


# ── git ────────────────────────────────────────────────────────────────
def git(root: Path, *args: str) -> tuple[int, str]:
    try:
        r = subprocess.run(["git", "-C", str(root), *args], capture_output=True,
                           text=True, encoding="utf-8", errors="replace", timeout=30)
    except Exception as e:                          # noqa: BLE001
        return 1, str(e)
    return r.returncode, r.stdout


def original_root(root: Path) -> Path | None:
    """원래 작업 폴더 — `git worktree list` 의 첫 줄(DD-RM-79 · 떼어 낸 폴더에서도 같다)."""
    rc, out = git(root, "worktree", "list", "--porcelain")
    if rc:
        return None
    for line in out.splitlines():
        if line.startswith("worktree "):
            p = Path(line[len("worktree "):].strip())
            return p if p.is_dir() else None
    return None


def current_branch(root: Path) -> str:
    rc, out = git(root, "rev-parse", "--abbrev-ref", "HEAD")
    return out.strip() if rc == 0 else ""


def base_branch(repo: Path) -> str | None:
    """기준 가지 — 원래 작업 폴더가 꺼낸 가지 · 가지 없이(detached) 있으면 None(DD-RM-79 · Q-458).

    🔴 이름을 박지 않는다 — `main` 고정은 기본 가지가 `main2` 인 저장소에서 거짓 겹침을 냈다.
       `origin/HEAD` 도 쓰지 않는다 — 낡은 값을 가리킨 저장소가 있었다(2026-11-17).
    """
    orig = original_root(repo) or repo
    rc, out = git(orig, "symbolic-ref", "--short", "-q", "HEAD")
    return (out.strip() or None) if rc == 0 else None


def need_base(orig: Path) -> str | None:
    """장부를 고치는 명령의 문 — 기준 가지가 없으면 거부를 찍고 None."""
    b = base_branch(orig)
    if not b:
        print(DL.t("ledger.detached_refuse", orig=orig))
    return b


def branch_worktree(repo: Path, branch: str) -> Path | None:
    """그 가지가 꺼내진 작업 폴더 — 없으면 None."""
    rc, out = git(repo, "worktree", "list", "--porcelain")
    path = None
    for line in out.splitlines() if rc == 0 else []:
        if line.startswith("worktree "):
            path = Path(line[len("worktree "):].strip())
        elif line.strip() == f"branch refs/heads/{branch}":
            return path
    return None


def branch_files(repo: Path, branch: str) -> set[str] | None:
    """그 가지가 기준 가지와의 분기점 뒤로 고친 파일 — 실제 겹(높음)."""
    bb = base_branch(repo)
    if not bb:
        return None
    rc, base = git(repo, "merge-base", bb, branch)
    if rc:
        return None
    rc, out = git(repo, "diff", "--name-only", base.strip(), branch)
    return {l.strip() for l in out.splitlines() if l.strip()} if rc == 0 else None


# ── 장부 자리 ───────────────────────────────────────────────────────────
def space_token(space: str) -> str:
    s = (space or ".").strip().strip("/")
    return "root" if s in ("", ".") else s.replace("/", ".")


def safe_branch(b: str) -> str:
    return b.replace("/", "__")


def pend(base: Path) -> Path:
    return base / LEDGER / PENDING


def read_json(p: Path) -> dict:
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:                               # noqa: BLE001
        return {}


def write_json(p: Path, data: dict, exclusive: bool = False) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    with open(p, "x" if exclusive else "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def entries(base: Path, committed: bool) -> list[tuple[Path, dict]]:
    """발급 파일 — 커밋 전(`pending/<공간>/`) 또는 커밋본(`<공간>/`)."""
    top = pend(base) if not committed else base / LEDGER
    out: list[tuple[Path, dict]] = []
    if not top.is_dir():
        return out
    for d in sorted(top.iterdir()):
        if not d.is_dir() or d.name in (PENDING, BRANCHES, CLOSED):
            continue
        for f in sorted(d.glob("*.json")):
            if ALIAS.match(f.stem):
                out.append((f, read_json(f)))
    return out


def now() -> str:
    return datetime.now().isoformat(timespec="seconds")


# ── 호출자 확인 ([SR-210]<!--r216233988305--> — 실수 방지) ──────────────────
def caller_id() -> str | None:
    v = os.environ.get(SESSION_ENV, "").strip()
    if v:
        return v
    m = Path.cwd() / MARKER
    if m.is_file():
        line = m.read_text(encoding="utf-8").strip().splitlines()
        return line[0].strip() if line else None
    return None


def need_owner(orig: Path) -> str | None:
    """주인 조정자 AI 세션인가 — 아니면 거부하고 다음 명령을 찍는다."""
    me = caller_id()
    if not me:
        print(DL.t("ledger.caller_unknown_hint", env=SESSION_ENV, marker=MARKER))
        return None
    own = read_json(pend(orig) / OWNER).get("owner")
    if not own:
        print(DL.t("ledger.no_owner", orig=orig))
        return None
    if own != me:
        print(DL.t("ledger.not_owner", owner=own, caller=me, orig=orig))
        return None
    return me


# ── 번호 세기 ([SDD_RM §25]<!--r220421373998--> 25.2) ──────────────────────
def alias_of(kind: str, n: int, width: int, abbr: str = "", feature: str = "") -> str:
    if kind == "Q":
        return f"Q-{n}"
    if kind in ("SR", "OC", "IT"):
        return f"{kind}-{n:0{width}d}"
    if kind == "DD":
        return f"DD-{abbr}-{n:0{width}d}"
    return f"Phase-{feature.strip('/').replace('/', '.')}-{n}"


def same_kind(alias: str, kind: str, abbr: str, feature: str) -> int | None:
    """그 별명이 이 계열이면 번호, 아니면 None."""
    m = ALIAS.match(alias)
    if not m:
        return None
    if kind in ("Q", "SR", "OC", "IT"):
        return int(m.group(2)) if m.group(1) == kind else None
    if kind == "DD":
        return int(m.group(4)) if m.group(3) == abbr else None
    feat = feature.strip("/").replace("/", ".")
    return int(m.group(6)) if m.group(5) == feat else None


def issued_max(orig: Path, kind: str, abbr: str, feature: str) -> tuple[int, int]:
    """원래 작업 폴더의 발급 최대와 자리수 — 닻 방식([DD-RM-57]<!--r722696399683-->)."""
    if kind == "Phase":
        from gen_work_task_index import next_phase  # noqa: PLC0415
        n, _ = next_phase(orig / "documents" / "Implementation" / feature)
        return n - 1, 0
    from gen_tags import alias_issued, dict_rows, scan, DOCS, INDEX  # noqa: PLC0415
    pat = {"Q": r"^Q-(\d+)$", "SR": r"^SR-(\d+)$", "OC": r"^OC-(\d+)$", "IT": r"^IT-(\d+)$"}.get(kind) \
        or rf"^DD-{re.escape(abbr)}-(\d+)$"
    rx = re.compile(pat)
    anchors, _ = scan(orig)
    got = alias_issued(orig, anchors, rx)
    width = max((len(m.group(1)) for r in dict_rows(orig / DOCS / INDEX)
                 if (m := rx.match(r["alias"]))), default=1 if kind == "Q" else 2)
    return (got[-1][0] if got else 0), width


def ledger_max(bases: list[Path], kind: str, abbr: str, feature: str) -> int:
    top = 0
    for b in bases:
        for committed in (False, True):
            for f, _ in entries(b, committed):
                n = same_kind(f.stem, kind, abbr, feature)
                if n is not None:
                    top = max(top, n)
    return top


# ── 분류 안 번호 ([SDD_RM §25.9]<!--r194256215620--> · DD-RM-103) ─────────────────
def category_on(orig: Path) -> bool:
    """«켰나» — `검사 D70` 과 같은 판정(모르는 값은 끈 것)."""
    import check_docs as C  # noqa: PLC0415
    return C.chain_id_scheme(orig) is not None


def _doc_type(path: Path) -> str:
    """frontmatter 의 `type` 만 — 문서를 통째로 읽지 않는다."""
    try:
        with path.open(encoding="utf-8", errors="replace") as fh:
            if fh.readline().strip() != "---":
                return ""
            for _ in range(60):
                line = fh.readline()
                if not line or line.strip() == "---":
                    return ""
                if line.startswith("type:"):
                    return line.split(":", 1)[1].strip()
    except OSError:
        pass
    return ""


def category_tables(orig: Path, kind: str) -> set[str] | None:
    """그 계열 진입 파일들의 분류표를 합친 것 — 표가 하나도 없으면 None.

    진입 파일 찾기 · 분류표 읽기는 `검사 D70` 의 것을 그대로 부른다(두 벌로 짜지 않는다).
    진입 파일이 여럿이면 어느 한 표에라도 있으면 받는다(사람 결정 2026-12-10).
    """
    import check_docs as C  # noqa: PLC0415
    from types import SimpleNamespace  # noqa: PLC0415
    want = CATEGORY_KINDS[kind]
    docs = orig / "documents"
    seen: set[Path] = set()
    for p in (C.iter_docs(docs) if docs.is_dir() else []):
        if _doc_type(p) == want:
            seen.add(C._chain_entry_file(SimpleNamespace(path=p), orig))
    tables = [t for e in sorted(seen) if (t := C._category_table(e)) is not None]
    return set().union(*tables) if tables else None


def category_max(orig: Path, kind: str, cat: str) -> int:
    """원래 작업 폴더와 장부에서 그 분류 안 순번 최대 — 닻 방식([DD-RM-57]<!--r722696399683-->)을 접두만 좁힌다."""
    from gen_tags import alias_issued, scan  # noqa: PLC0415
    rx = re.compile(rf"^{kind}-{cat}(\d{{2}})$")
    anchors, _ = scan(orig)
    got = alias_issued(orig, anchors, rx)
    top = got[-1][0] if got else 0
    for committed in (False, True):
        for f, _ in entries(orig, committed):
            m = rx.match(f.stem)
            if m:
                top = max(top, int(m.group(1)))
    return top


def cleanup(orig: Path) -> list[str]:
    """커밋본이 생긴 커밋 전 발급을 지운다 — 장부 폴더에만 쓴다."""
    gone = []
    for f, _ in entries(orig, committed=False):
        if (orig / LEDGER / f.parent.name / f.name).is_file():
            f.unlink()
            gone.append(f.stem)
    return gone


# ── 함께 열 수 상한 ([SDD_RM §25.7]<!--r429800395921--> · DD-RM-81) ────────────
def cores() -> int:
    return os.cpu_count() or 1


def memory_gb() -> int | None:
    """이 장치의 실제 메모리(GB) — 못 읽으면 None(추천은 코어로만)."""
    try:
        if os.name == "nt":
            import ctypes  # noqa: PLC0415

            class _MS(ctypes.Structure):
                _fields_ = [("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong),
                            ("ullTotalPhys", ctypes.c_ulonglong), ("ullAvailPhys", ctypes.c_ulonglong),
                            ("ullTotalPageFile", ctypes.c_ulonglong), ("ullAvailPageFile", ctypes.c_ulonglong),
                            ("ullTotalVirtual", ctypes.c_ulonglong), ("ullAvailVirtual", ctypes.c_ulonglong),
                            ("ullAvailExtendedVirtual", ctypes.c_ulonglong)]
            s = _MS()
            s.dwLength = ctypes.sizeof(_MS)
            if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(s)):
                return None
            return round(s.ullTotalPhys / 2**30)
        return round(os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") / 2**30)
    except Exception:                               # noqa: BLE001
        return None


def recommend(lang: str | None = None) -> tuple[int, str]:
    """추천값 — max(1, min(코어 ÷ 8, 메모리 GB ÷ 16)). 🔴 나눗수는 재지 않은 어림이다(설계의 «미정»).

    근거 문장은 표시 언어로 — `lang` 을 주면 그 언어로(장치 설정 파일에 쓰는 근거는 한국어 그대로 · 문서 언어는 묶음 3).
    """
    c, m = cores(), memory_gb()
    n = max(1, c // 8 if m is None else min(c // 8, m // 16))
    name = "ledger.recommend_basis" if m is not None else "ledger.recommend_basis_no_memory"
    why = DL.message(name, lang, cores=c, memory=m) if lang else DL.t(name, cores=c, memory=m)
    return n, why


def config_path(orig: Path) -> Path:
    """장치 설정 파일 — 찾는 함수는 하나다([DD-RM-77]<!--r170893669089-->). 없으면 원래 작업 폴더에 둔다."""
    import device_config  # noqa: PLC0415
    return device_config.find(orig) or orig / device_config.SURFACE_CONFIG


def read_limit(orig: Path) -> dict | None:
    v = read_json(config_path(orig)).get(LIMIT_KEY)
    return v if isinstance(v, dict) and isinstance(v.get("value"), int) and v["value"] >= 1 else None


def limit_hint(orig: Path) -> str:
    n, why = recommend()
    return DL.t("ledger.limit_hint", n=n, basis=why, path=config_path(orig), orig=orig)


def open_branches(orig: Path) -> list[dict]:
    bdir = pend(orig) / BRANCHES
    return [read_json(f) for f in sorted(bdir.glob("*.json"))] if bdir.is_dir() else []


# ── 계획서 머리글 행 — 스케줄의 재료 (DD-RM-81) ──────────────────────────────
HEAD_ROW = re.compile(r"^\|\s*\*\*(.+?)\*\*\s*\|(.*)\|\s*$")
# 🔴 끊는 자리는 «영문자 · 숫자가 아닌 곳» 이다([SDD_RM §25.7]<!--r429800395921--> · Q-506) — `\b` 는 한글을 낱말 글자로
#    보아 `SR-12의` 를 오류 없이 놓쳤다(2026-11-20 실측). 시험 항목(`IT`)도 사슬 항목이다.
CHAIN_ID = re.compile(r"(?<![A-Za-z0-9])(?:(?:SR|OC|IT)-\d+|DD-[A-Z]+-\d+)(?![0-9])")


def plan_rows(plan: Path) -> dict[str, str]:
    """머리글 행 — 이름 → 칸. 🔴 같은 이름의 행은 « · » 로 이어 붙인다([SDD_RM §25.6]<!--r507461917199-->).

    첫 행만 두면 둘째 행부터 오류 없이 사라진다 — md_to_video 묶음 D 의 «변경 대상» 넷 행(2026-11-18).
    """
    out: dict[str, str] = {}
    if plan.is_file():
        for line in plan.read_text(encoding="utf-8").splitlines():
            m = HEAD_ROW.match(line)
            if m:
                k = m.group(1).strip()
                out[k] = f"{out[k]} · {m.group(2)}" if k in out else m.group(2)
    return out


def _first(cell: str, name: str) -> int:
    """칸 안에서 그 이름의 낱말이 처음 나오는 자리 — 없으면 -1."""
    low = cell.casefold()
    hits = [i for i in (low.find(w.casefold()) for w in SW.words(name)) if i >= 0]
    return min(hits) if hits else -1


def _named_cells(rows: dict[str, str], name: str) -> list[str]:
    """이름이 그 낱말과 «같은» 머리글 행의 칸들 — 끝 괄호 병기는 뗀다(DD-RM-91).

    🔴 «포함» 으로 찾지 않는다([SDD_RM §25.7]<!--r429800395921--> · Q-567) — 이름이 정해진 행(«변경 대상» · «판 올림 예측»)은
       그 낱말을 품은 다른 행(«판 올림 때 더할 파일»)을 읽으면 안 된다. 2026-12-05 실측: 그 행이 앞에 와 «판정 못 함» 이 났다.
    """
    names = SW.words(name)
    return [v for k, v in rows.items() if SW.strip_gloss(k).strip() in names]


def plan_deps(rows: dict[str, str]) -> tuple[set[str], set[str]]:
    """«제공 · 필요» 행 — 백틱 낱말. «제공» 뒤 · «필요» 뒤로 가른다.

    🔴 행은 «이름» 으로 찾는다 — 두 낱말이 «함께» 든 행만([SDD_RM §25.7]<!--r429800395921--> · Q-452).
       낱말 하나로 찾으면 위에 있는 «필요한 번호» 행을 읽어 «제공» 이 오류 없이 사라졌다(2026-11-16 재현).
    """
    # 행 이름 · 칸 안의 가름 낱말은 표의 이름으로 찾는다 — 문서 언어 낱말 · 한국어 낱말(DD-RM-91)
    cell = next((v for k, v in rows.items() if SW.has(k, "label.provides") and SW.has(k, "label.needs")), "")
    ip, ineed = _first(cell, "label.provides"), _first(cell, "label.needs")
    prov = cell[ip:(ineed if ineed > ip else None)] if ip >= 0 else ""
    need = cell[ineed:(ip if ip > ineed else None)] if ineed >= 0 else ""
    return set(TICK.findall(prov)), set(TICK.findall(need))


def plan_chain(rows: dict[str, str]) -> set[str]:
    return set(CHAIN_ID.findall(next((v for k, v in rows.items() if SW.has(k, "label.chain_items")), "")))


def plan_bumps(rows: dict[str, str]) -> bool | None:
    """«판 올림 예측» 칸의 첫 마디(첫 « — » 앞) — 올림이면 True · 안 올림이면 False · 그 밖이면 None(판정 못 함).

    🔴 칸 «어디든» 의 낱말로 읽지 않는다([SDD_RM §25.7]<!--r429800395921--> · Q-452) — 칸에 인용한 남의
       «안 올림» 예측이 이 묶음의 판 올림을 뒤집었다(2026-11-16 재현 · 같은 날 다른 묶음의 계획 단계).
    """
    # 🔴 행 이름만 표로 찾는다 — 칸의 값(«올림» · «안 올림»)은 구조 낱말이 아니라 값이라 한국어로 읽는다
    cells = _named_cells(rows, "label.edition_forecast")
    if not cells:
        return None
    cell = cells[0]
    head = cell.split("—", 1)[0].strip()
    if head.startswith("안 올"):
        return False
    if head.startswith(("올림", "올린다")):
        return True
    return None


# ── 계획 겹 · 추정 겹 (DD-RM-80) ─────────────────────────────────────────
LINK = re.compile(r"\]\(([^)\s#]+)")
REF = re.compile(r"<!--r(\d{12,})-->")
TICK = re.compile(r"`([^`\s]+)`")


def _resolve(repo: Path, here: Path, text: str, num_to_path: dict) -> tuple[set[str], set[str]]:
    files, loose = set(), set()
    for m in LINK.finditer(text):
        p = (here / m.group(1)).resolve()
        try:
            files.add(p.relative_to(repo.resolve()).as_posix())
        except ValueError:
            loose.add(m.group(1))
    for m in REF.finditer(text):
        p = num_to_path.get(m.group(1))
        (files.add(p) if p else loose.add("r" + m.group(1)))
    for m in TICK.finditer(text):
        tok = m.group(1)
        if "/" in tok or file_name(tok):
            hit = [c for c in (tok, f"scripts/{tok}", f"hooks/{tok}") if (repo / c).is_file()]
            # 🔴 «/» 없는 아직 없는 이름도 저장소 루트 기준 경로다([SDD_RM §25.6]<!--r507461917199-->) — 지울 루트
            #    파일(triangle_game `Q-229` 의 `AGENTS.md`)이 «못 푼 것» 이 되었다(2026-11-18)
            if tok.endswith("/") and tok.strip("/"):
                # 🔴 «/» 로 끝나면 폴더 대상 — 그 아래 경로를 품는다([SDD_RM §25.6]<!--r507461917199--> · Q-491).
                #    끝 «/» 를 떼면 글자 하나가 되어 그 아래 Phase 파일과 겹치지 않았다(2026-11-19 Phase 268 · 239)
                files.add(tok.strip("/") + "/")
                continue
            files.add(hit[0] if hit else tok.strip("/"))   # 아직 없으면 «새로 만듦»(겹침 판정에도 든다)
    return files, loose


def under(path: str, folder: str) -> bool:
    """`path` 가 폴더 대상 `folder`(끝 «/») 아래에 있나 — 글자 접두가 아니라 경로 접두다."""
    return folder.endswith("/") and path != folder and path.startswith(folder)


#: 파일 이름으로 받는 확장자 — 함수 이름(`number_ledger.base_branch`) · 판 번호(`v8.306`)를 파일로 받지 않는다
FILE_EXT = (".py", ".md", ".ps1", ".json", ".yaml", ".yml", ".toml", ".txt", ".sh", ".cfg", ".ini", ".js", ".ts")
DOT_NAME = re.compile(r"^\.[A-Za-z][\w.\-]*$")


def file_name(tok: str) -> bool:
    """«/» 없는 낱말이 파일 이름인가 — 알려진 확장자이거나 점으로 시작하는 이름(`.gitignore`)."""
    return tok.endswith(FILE_EXT) or bool(DOT_NAME.match(tok))


def num_paths(repo: Path) -> dict:
    from gen_tags import dict_rows, DOCS, INDEX  # noqa: PLC0415
    out = {}
    for r in dict_rows(repo / DOCS / INDEX):
        # 🔴 저장소 루트 기준으로 정규화한다([SDD_RM §25.6]<!--r507461917199--> · Q-452) — 사전의 경로는 `documents/`
        #    기준이라 그 밖(skill · 스크립트)은 `documents/../skills/…` 로 남아 같은 파일이 겹침 · 계획 밖에서 어긋났다.
        out[r["num"]] = posixpath.normpath((Path(DOCS) / r["path"]).as_posix())
    return out


def plan_at(orig: Path, p: str) -> tuple[Path, Path]:
    """계획서 자리 — 상대경로면 원래 작업 폴더 기준, 절대경로면 그 파일을 품은 작업 폴더가 기준이다.

    🔴 계획 단계의 계획서는 `main` 이 아니라 작업자의 가지에 있다 — 조정자는 그 작업 폴더의 절대경로를 넘긴다
       (2026-11-14 `W21` 재현 검증에서 찾음). 원래 작업 폴더 기준으로 풀면 링크가 «못 푼 것» 이 된다.
    """
    pp = Path(p)
    if not pp.is_absolute():
        return orig, orig / p
    rc, top = git(pp.parent, "rev-parse", "--show-toplevel") if pp.parent.is_dir() else (1, "")
    return (Path(top.strip()) if rc == 0 and top.strip() else orig), pp


def worktrees(repo: Path) -> list[tuple[Path, str]]:
    """이 저장소의 작업 폴더 — (자리, 꺼낸 가지). 가지 없이(detached) 있으면 가지는 빈 글이다."""
    rc, out = git(repo, "worktree", "list", "--porcelain")
    if rc:
        return []
    found: list[tuple[Path, str]] = []
    for line in out.splitlines():
        if line.startswith("worktree "):
            found.append((Path(line[len("worktree "):].strip()), ""))
        elif line.startswith("branch refs/heads/") and found:
            found[-1] = (found[-1][0], line[len("branch refs/heads/"):].strip())
    return found


def branch_plan(orig: Path, branch: str, plan: str) -> tuple[Path, Path]:
    """등록한 계획서를 «그 가지의 작업 폴더 판» 으로 푼다 — (저장소, 계획서)([DD-RM-82] · [DD-RM-80] · `Q-606`).

    🔴 계획서는 계획 단계부터 가지에서만 자란다 — 원래 작업 폴더에는 착수 들이기의 첫 꼴만 있다.
       원래 폴더의 절대경로로 등록하면 그 낡은 사본을 읽어, 묶음 자신의 계획서 · 진척과 가지에서 더한 대상이
       «계획 밖» 이 되었다(2026-12-13 `md_to_video` 묶음 «가» · «나»).
    등록 글자는 바꾸지 않는다 — 스케줄의 물결이 받은 글자로 맞춘다. 읽을 때만 푼다:
    절대경로면 그것을 품은 작업 폴더 기준 상대 자리로 바꾸고, 그 가지가 꺼내진 작업 폴더에 그 자리 파일이 있으면 그것을 읽는다.
    어느 작업 폴더에도 없는 절대경로이거나 가지의 작업 폴더에 파일이 없으면 `plan_at` 그대로다.
    """
    trees = worktrees(orig)
    rel: str | None = plan
    if Path(plan).is_absolute():
        rel = None
        for top, _ in trees:
            try:
                rel = Path(plan).resolve().relative_to(top.resolve()).as_posix()
                break
            except (ValueError, OSError):
                continue
    if rel is not None:
        here = next((top for top, b in trees if b == branch), None)
        if here is not None and (here / rel).is_file():
            return here, here / rel
    return plan_at(orig, plan)


def in_history(root: Path, needle: str, rev: str = "HEAD", paths: tuple[str, ...] = ("documents",)) -> bool | None:
    """`needle` 글자가 `rev` 까지의 이력 어느 커밋에 들고 나었나(`git log -S`) — git 이 답하지 못하면 None.

    장부의 «닫기인가»(`history_closed`)와 `검사 D55` 의 «이어받은 닻인가» 가 함께 쓴다(`Q-607`).
    이력 조회는 번호 하나에 수 초가 걸릴 수 있다 — 부르는 쪽이 지적 후보에만 묻는다.
    """
    rc, hit = git(root, "log", "-S", needle, "--format=%h", "-1", rev, "--", *paths)
    if rc:
        return None
    return bool(hit.strip())


def plan_targets(repo: Path, plan: Path, num_to_path: dict) -> tuple[set[str], set[str]]:
    """계획서 머리글 «변경 대상» 칸 — 계획 겹(중)."""
    if not plan.is_file():
        return set(), {str(plan)}
    rows = plan_rows(plan)
    # 🔴 «변경 대상» 행은 표의 이름으로 찾는다 — 문서 언어 낱말 · 한국어 낱말 · 병기를 받는다(DD-RM-91)
    cell = " · ".join(_named_cells(rows, "label.change_target")) or None
    if cell is None:
        return set(), {DL.t("ledger.no_target_row")}
    return _resolve(repo, plan.parent, cell, num_to_path)


SHARED_ROW = "label.shared_files"               # 표의 이름 — 한국어 낱말 «들이기 단계에서 고칠 공유 파일»(DD-RM-91)


def plan_shared(repo: Path, plan: Path, num_to_path: dict) -> tuple[set[str], tuple[str, ...]]:
    """계획서 «들이기 단계에서 고칠 공유 파일» 행 — (파일, 폴더 접두). 계획 밖에서만 «계획 안» 으로 센다.

    🔴 겹침 판정에는 넣지 않는다 — 공유 파일은 모든 묶음이 들이기에서 고친다([SDD_RM §25.8]<!--r185256378122-->).
    """
    names = SW.words(SHARED_ROW)
    cell = " · ".join(v for k, v in plan_rows(plan).items() if SW.strip_gloss(k).strip() in names) or None
    if cell is None:
        return set(), ()
    files, _ = _resolve(repo, plan.parent, cell, num_to_path)
    # 끝 «/» 백틱은 `_resolve` 가 이미 폴더 대상(`x/`)으로 준다 · 이 행만은 끝 «/» 없는 있는 폴더도 접두로 받는다
    dirs = tuple(dict.fromkeys(f if f.endswith("/") else f"{f}/" for f in files
                               if f.endswith("/") or (repo / f).is_dir()))
    return files, dirs


def queue_items(repo: Path, num_to_path: dict) -> list[tuple[str, set[str], set[str]]]:
    """`Project_Task` 예정 표 — 추정 겹(낮음)."""
    task = repo / "documents" / "Project_Task.md"
    out = []
    if not task.is_file():
        return out
    for line in task.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\|\s*\[(Q-\d+)\]<!--t\d{12,}-->\s*\|(.*)$", line)
        if m:
            f, loose = _resolve(repo, task.parent, m.group(2), num_to_path)
            out.append((m.group(1), f, loose))
    return out


def overlap(a: set[str], b: set[str]) -> set[str]:
    """겹친 경로 — 같은 경로와, 한쪽 폴더 대상(끝 «/») 아래의 다른 쪽 경로([SDD_RM §25.6]<!--r507461917199-->)."""
    hit = (a & b) | {q for q in b for d in a if under(q, d)} | {p for p in a for d in b if under(p, d)}
    return {p for p in hit if Path(p).name != CHANGELOG}


def open_set(orig: Path, num_to_path: dict, skip: str = "") -> list[tuple[str, set[str], str]]:
    """열린 병렬 가지 — (이름, 파일, 겹)."""
    out = []
    bdir = pend(orig) / BRANCHES
    for f in sorted(bdir.glob("*.json")) if bdir.is_dir() else []:
        d = read_json(f)
        b = d.get("branch", "")
        if not b or b == skip:
            continue
        files = branch_files(orig, b) or set()
        layer = "실제"                              # 겹의 이름 — 열쇠다 · 화면에는 layer_label 로
        if d.get("plan"):
            pf, _ = plan_targets(*branch_plan(orig, b, d["plan"]), num_to_path)
            if pf - files:
                layer = "실제+계획"
            files |= pf
        out.append((b, files, layer))
    return out


# ── 명령 ───────────────────────────────────────────────────────────────
#: 무시 규칙에 넣을 줄 — 이 저장소 `.gitignore` 의 꼴(커밋본 자리 `.ledger/<공간>/` 는 덮지 않는다)
IGNORE_LINES = ("# 번호 장부의 «커밋하지 않는 자리» — 주인 · 병렬 가지 · 커밋 전 발급",
                f"{LEDGER}/{PENDING}/")


def layer_label(layer: str) -> str:
    """겹의 이름(열쇠)을 화면 낱말로."""
    return DL.t({"실제": "ledger.layer_actual", "실제+계획": "ledger.layer_actual_plan"}.get(layer, layer))


def warn_unignored(orig: Path) -> None:
    """`.ledger/pending/` 이 그 저장소의 무시 규칙에 드나 — 안 들면 막지 않고 넣을 줄을 찍는다([SDD_RM §25]<!--r220421373998--> 의 25.1).

    🔴 장부가 `.gitignore` 를 고치지 않는다 — 그 저장소의 파일이다. md_to_video 가 그 줄 없이 쓰다
       2026-11-18 묶음 C 들이기에서 손으로 더했다(커밋 전 발급이 미커밋 변경으로 보였다).
    """
    rc, _ = git(orig, "check-ignore", "-q", f"{LEDGER}/{PENDING}/")
    if rc == 0:
        return
    print(DL.t("ledger.unignored", pending=f"{LEDGER}/{PENDING}", gitignore=orig / ".gitignore"))
    for line in IGNORE_LINES:
        print(f"  {line}")


def cmd_claim(orig: Path, a) -> int:
    me = caller_id()
    if not me:
        print(DL.t("ledger.caller_unknown", env=SESSION_ENV, marker=MARKER))
        return EXIT_REFUSE
    p = pend(orig) / OWNER
    cur = read_json(p)
    own = cur.get("owner")
    if own and own != me and not a.takeover:
        print(DL.t("ledger.owner_exists", owner=own))
        return EXIT_REFUSE
    prev = cur.get("previous", [])
    if own and own != me:
        prev.append({"owner": own, "until": now()})
    write_json(p, {"owner": me, "since": cur.get("since") if own == me else now(), "previous": prev})
    print(DL.t("ledger.owner_taken_over", owner=me, previous=own) if own and own != me
          else DL.t("ledger.owner_set", owner=me))
    cleanup(orig)
    warn_unignored(orig)
    return 0


def cmd_open_branch(orig: Path, a) -> int:
    me = need_owner(orig)
    if not me:
        return EXIT_REFUSE
    n2p = num_paths(orig)
    mine = branch_files(orig, a.branch) or set()
    if a.plan:
        pf, loose = plan_targets(*plan_at(orig, a.plan), n2p)
        mine |= pf
        if loose:
            print(DL.t("ledger.plan_unresolved", items=", ".join(sorted(loose))))
    hits = {}
    for b, files, layer in open_set(orig, n2p, skip=a.branch):
        o = overlap(mine, files)
        if o:
            hits[b] = (sorted(o), layer)
    if hits and not a.allow_overlap:
        print(DL.t("ledger.overlap_refuse", branch=a.branch))
        for b, (o, layer) in hits.items():
            print(f"  {b} ({layer_label(layer)}): {', '.join(o)}")
        print(DL.t("ledger.overlap_pass_hint", branch=a.branch))
        return EXIT_REFUSE
    # 🔴 함께 열 수 상한 — 사람이 장치마다 정한다 · 정하지 않았으면 묻고 열지 않는다(DD-RM-81 · H4 (가))
    lim = read_limit(orig)
    if not lim:
        print(DL.t("ledger.limit_unset_refuse", hint=limit_hint(orig)))
        return EXIT_REFUSE
    others = [d.get("branch") for d in open_branches(orig) if d.get("branch") != a.branch]
    if len(others) >= lim["value"]:
        print(DL.t("ledger.limit_full_refuse", limit=lim["value"], branches=", ".join(others)))
        return EXIT_REFUSE
    # 🔴 스케줄을 건너뛴 열기는 사유로만(DD-RM-81)
    sched = read_json(pend(orig) / SCHEDULE)
    wave = next((i + 1 for i, w in enumerate(sched.get("waves", [])) if a.plan and a.plan in w), None)
    if wave is None and not a.allow_unscheduled:
        print(DL.t("ledger.unscheduled_refuse", branch=a.branch, orig=orig))
        return EXIT_REFUSE
    _, base = git(orig, "rev-parse", base_branch(orig) or "HEAD")
    write_json(pend(orig) / BRANCHES / f"{safe_branch(a.branch)}.json", {
        "branch": a.branch, "opened_at": now(), "by": me, "plan": a.plan or "",
        "base": base.strip(), "wave": wave,
        "allow_overlap": a.allow_overlap or "", "allow_unscheduled": a.allow_unscheduled or "",
        "overlap": {b: o for b, (o, _) in hits.items()}})
    details = branch_details(a.allow_overlap if hits else "", a.allow_unscheduled if wave is None else "", wave)
    print(DL.t("ledger.branch_opened", branch=a.branch, details=details))
    warn_unignored(orig)
    return 0


def branch_details(overlap_reason, unscheduled_reason, wave) -> str:
    """병렬 가지의 덧붙임(겹침 · 스케줄을 넘긴 사유 · 물결) — 낱낱이 사전의 이름이다."""
    out = DL.t("ledger.detail_wave", wave=wave) if wave else ""
    if overlap_reason:
        out += DL.t("ledger.detail_overlap_passed", reason=overlap_reason)
    if unscheduled_reason:
        out += DL.t("ledger.detail_unscheduled", reason=unscheduled_reason)
    return out


def cmd_limit(orig: Path, a) -> int:
    if a.set is not None:
        if not need_owner(orig):
            return EXIT_REFUSE
        if a.set < 1 or not a.by:
            print(DL.t("ledger.limit_set_usage"))
            return 2
        p = config_path(orig)
        d = read_json(p)
        n, why = recommend(DL.DEFAULT_LANGUAGE)       # 🔴 파일에 쓰는 근거 — 문서 언어(묶음 3)까지 한국어 그대로
        d[LIMIT_KEY] = {"value": a.set, "by": a.by, "at": now(), "recommended": n, "basis": why}
        write_json(p, d)
        print(DL.t("ledger.limit_written", limit=a.set, path=p, recommended=n))
        return 0
    lim = read_limit(orig)
    print(DL.t("ledger.limit_header", path=config_path(orig)))
    if lim:
        print(DL.t("ledger.limit_now", limit=lim["value"], at=lim.get("at", "?"), by=lim.get("by", "?")))
    else:
        print(DL.t("ledger.limit_now_unset"))
    n, why = recommend()
    print(DL.t("ledger.limit_recommend", n=n, basis=why))
    cdir = pend(orig) / CLOSED
    rounds = [read_json(f) for f in sorted(cdir.glob("*.json"))] if cdir.is_dir() else []
    for r in rounds[-5:]:
        print(DL.t("ledger.limit_past_round", branch=r.get("branch"), opened=r.get("opened_at"),
                   closed=r.get("closed_at"), limit=r.get("limit")))
    print(DL.t("ledger.limit_change_hint"))
    return 0


def cmd_schedule(orig: Path, a) -> int:
    """의존 그래프 · 물결 · 들이기 순서([SDD_RM §25.7]<!--r429800395921-->) — 여는 것은 사람이다."""
    me = need_owner(orig)
    if not me:
        return EXIT_REFUSE
    n2p = num_paths(orig)
    items: dict[str, dict] = {}
    for p in a.plan:
        prepo, pp = plan_at(orig, p)
        if not pp.is_file():
            print(DL.t("ledger.plan_missing", plan=p))
            return 2
        files, _ = plan_targets(prepo, pp, n2p)
        rows = plan_rows(pp)
        prov, need = plan_deps(rows)
        items[p] = {"files": files, "prov": prov, "need": need, "chain": plan_chain(rows), "bump": plan_bumps(rows)}
    # 🔴 열린 가지는 «물결 1 · 열려 있음» 으로 함께 찍는다([SDD_RM §25.7]<!--r429800395921-->) — 넘기지 않아도 등록한
    #    계획서로 · 넘긴 계획서가 그 가지의 것(같은 파일)이면 그 자리로 센다. 다시 짜면 자기 가지와 «겹침» 으로
    #    읽히고(2026-11-15 IndexError), 빼면 그 «제공» 을 기다릴 묶음이 물결 1 로 나온다.
    pinned: dict[str, str] = {}                  # 계획서(등록한 글자) → 열린 가지
    prev_order = read_json(pend(orig) / SCHEDULE).get("merge_order", [])
    note: dict[str, list[str]] = {}
    opened_rows = sorted(open_branches(orig), key=lambda d: (
        prev_order.index(d["plan"]) if d.get("plan") in prev_order else len(prev_order), d.get("opened_at", "")))
    for d in opened_rows:
        dp, b = d.get("plan", ""), d.get("branch", "")
        if not dp:
            continue                              # 계획서 없이 연 가지 — «지금 열린 가지» 줄에만
        dpath = plan_at(orig, dp)[1]
        same = [p for p in list(items) if p not in pinned and plan_at(orig, p)[1].resolve() == dpath.resolve()]
        for p in same:
            if p != dp:
                note.setdefault(dp, []).append(DL.t("ledger.schedule_note_same_plan", plan=p, branch=b))
            items[dp] = items.pop(p)
        if dp not in items:
            if not dpath.is_file():
                print(DL.t("ledger.open_plan_unreadable", branch=b, plan=dp))
                continue
            files, _ = plan_targets(*plan_at(orig, dp), n2p)
            rows = plan_rows(dpath)
            prov, need = plan_deps(rows)
            items[dp] = {"files": files, "prov": prov, "need": need, "chain": plan_chain(rows),
                         "bump": plan_bumps(rows)}
        pinned[dp] = b
    keys = list(pinned) + [p for p in a.plan if p in items and p not in pinned]
    # 열린 묶음의 «필요» 는 보지 않는다 — 이미 열렸다
    before = {p: set() if p in pinned else {q for q in items if q != p and items[q]["prov"] & items[p]["need"]}
              for p in items}
    order, left = [], dict(before)
    while left:
        ready = [p for p in keys if p in left and not (left[p] - set(order))]
        if not ready:
            print(DL.t("ledger.schedule_cycle", plans=", ".join(left)))
            return 2
        order.append(ready[0])
        del left[ready[0]]
    opened = open_set(orig, n2p)

    def clash(p: str, q: str) -> list[str]:
        why = sorted(overlap(items[p]["files"], items[q]["files"]))
        return why + sorted(items[p]["chain"] & items[q]["chain"])

    lim = read_limit(orig)
    cap = lim["value"] if lim else None
    waves: list[list[str]] = []
    placed: dict[str, int] = {}
    for p in order:
        if p in pinned:                          # 열린 묶음 — 물결 1 · 새로 짜지 않는다
            while not waves:
                waves.append([])
            waves[0].append(p)
            placed[p] = 0
            note.setdefault(p, []).insert(0, DL.t("ledger.schedule_note_open", branch=pinned[p]))
            continue
        w = max([placed[q] + 1 for q in before[p]], default=0)
        if before[p]:
            note.setdefault(p, []).append(DL.t("ledger.schedule_note_wait", plans=", ".join(sorted(before[p]))))
        busy = [b for b, f, _ in opened if overlap(items[p]["files"], f)]
        if busy:
            w = max(w, 1)
            note.setdefault(p, []).append(DL.t("ledger.schedule_note_busy", branches=", ".join(busy)))
        while True:
            # 🔴 «필요한 만큼» 덧붙인다 — 열린 가지와 겹친 묶음이 맨 앞이면 w 가 물결 수보다 둘 크다
            while w >= len(waves):
                waves.append([])
            hit = [q for q in waves[w] if clash(p, q)]
            # 열린 가지는 상한을 이미 차지한다 — 물결 1 의 «열려 있음» 을 두 번 세지 않는다
            full = cap is not None and len([q for q in waves[w] if q not in pinned]) + (
                len(opened) if w == 0 else 0) >= cap
            if hit or full:
                if hit:
                    note.setdefault(p, []).append(DL.t("ledger.schedule_note_clash", plans=", ".join(hit)))
                w += 1
                continue
            break
        waves[w].append(p)
        placed[p] = w
    # 🔴 맨 뒤의 빈 물결만 걷는다 — 물결 1 은 «지금 열 수 있는 무리» 다. 비어도 남겨야 열린 가지를
    #    기다리는 묶음이 물결 1 로 당겨지지 않는다([SDD_RM §25.7]<!--r429800395921-->)
    while waves and not waves[-1]:
        waves.pop()
    merge = [p for w in waves for p in w]
    write_json(pend(orig) / SCHEDULE, {"at": now(), "by": me, "plans": list(items), "waves": waves,
                                       "merge_order": merge, "limit": cap})
    print(DL.t("ledger.schedule_head"))
    print(DL.t("ledger.limit_line", limit=cap, at=lim.get("at")) if lim else
          DL.t("ledger.schedule_limit_unset", hint=limit_hint(orig)))
    if opened:
        print(DL.t("ledger.schedule_open_now", branches=", ".join(b for b, _, _ in opened)))
    for i, w in enumerate(waves):
        print(DL.t("ledger.schedule_wave", n=i + 1, plans=" · ".join(w)) if w else
              DL.t("ledger.schedule_wave_empty", n=i + 1))
        for p in w:
            if p in note:
                notes = " / ".join(note[p])
                print(f"    {p} — {notes}")
    print(DL.t("ledger.schedule_merge_order", order=" → ".join(merge)))
    bumps = [p for p in merge if items[p]["bump"]]
    for x, y in zip(merge, merge[1:]):
        if items[x]["bump"] and items[y]["bump"]:
            print(DL.t("ledger.schedule_bump_adjacent", first=x, second=y))
    if bumps:
        print(DL.t("ledger.schedule_bumps", plans=", ".join(bumps)))
    unknown = [p for p in merge if items[p]["bump"] is None]
    if unknown:
        print(DL.t("ledger.schedule_bump_unknown", plans=", ".join(unknown)))
    print(DL.t("ledger.schedule_open_hint"))
    return 0


def cmd_close_branch(orig: Path, a) -> int:
    """들이기 단계를 마친 가지를 내린다 — 그 회차를 `closed/` 에 남기고 정리할 발급을 지운다(DD-RM-79)."""
    if not need_owner(orig):
        return EXIT_REFUSE
    bf = pend(orig) / BRANCHES / f"{safe_branch(a.branch)}.json"
    if not bf.is_file():
        print(DL.t("ledger.not_parallel_branch", branch=a.branch))
        return 1
    left = [f.stem for f, d in entries(orig, committed=False) if d.get("branch") == a.branch
            and not (orig / LEDGER / f.parent.name / f.name).is_file()]
    if left:
        print(DL.t("ledger.close_unlanded_refuse", aliases=", ".join(left)))
        return EXIT_REFUSE
    d = read_json(bf)
    lim = read_limit(orig)
    nums = sorted(f.stem for f, e in entries(orig, committed=True)
                  if e.get("branch") == a.branch and e.get("issued_at", "") >= d.get("opened_at", ""))
    stamp = datetime.now().strftime("%Y%m%dT%H%M%S")
    write_json(pend(orig) / CLOSED / f"{safe_branch(a.branch)}-{stamp}.json", {
        "branch": a.branch, "plan": d.get("plan", ""), "opened_at": d.get("opened_at"), "closed_at": now(),
        "wave": d.get("wave"), "limit": lim["value"] if lim else None, "numbers": nums})
    bf.unlink()
    cleanup(orig)
    print(DL.t("ledger.branch_closed", branch=a.branch, count=len(nums)))
    return 0


def cmd_reserve(orig: Path, a) -> int:
    me = need_owner(orig)
    if not me:
        return EXIT_REFUSE
    if a.kind == "DD" and not a.abbr:
        print(DL.t("ledger.dd_needs_abbr"))
        return 2
    if a.kind == "Phase" and not a.feature:
        print(DL.t("ledger.phase_needs_feature"))
        return 2
    cat = getattr(a, "category", None)
    # 분류 안 번호 — 인자를 고치면 되는 거절은 2, 장부 · 분류표의 상태로 거절은 3 (DD-RM-103)
    if cat is not None and a.kind not in CATEGORY_KINDS:
        print(DL.t("ledger.category_not_for_kind", kind=a.kind))
        return 2
    on = a.kind in CATEGORY_KINDS and category_on(orig)
    if cat is not None and not on:
        print(DL.t("ledger.category_off"))
        return 2
    if on and cat is None:
        tables = category_tables(orig, a.kind)
        print(DL.t("ledger.category_required", kind=a.kind,
                   categories=" · ".join(sorted(tables)) if tables else "—"))
        return 2
    if cat is not None and (not CATEGORY_ARG.match(cat) or cat == "00"):
        print(DL.t("ledger.category_bad", category=cat))
        return 2
    if not (pend(orig) / BRANCHES / f"{safe_branch(a.branch)}.json").is_file():
        print(DL.t("ledger.reserve_not_parallel", branch=a.branch))
        return EXIT_REFUSE
    if cat is not None:
        return reserve_in_category(orig, a, me, cat)
    planned = False
    if a.kind == "Phase":
        impl = orig / "documents" / "Implementation"
        feat = a.feature.strip("/")
        # 🔴 두 마디 꼴을 먼저 본다 — 폴더가 없어도 받게 되어 폴더 검사가 겸하던 꼴 검사가 따로 선다(DD-RM-79 · Q-518)
        shape = len(feat.split("/")) == 2 and feat.split("/")[0] not in ("documents", "Implementation")
        if shape and not (impl / feat / "feature_task").is_dir():
            planned = planned_feature(orig, a.branch, feat)
        if not shape or not ((impl / feat / "feature_task").is_dir() or planned):
            feats = sorted(p.parent.relative_to(impl).as_posix() for p in impl.glob("*/*/feature_task"))
            shown = ", ".join(feats[:20]) + (" …" if len(feats) > 20 else "")
            print(DL.t("ledger.feature_missing", feature=a.feature, features=shown, branch=a.branch))
            return EXIT_REFUSE
    cleanup(orig)
    top, width = issued_max(orig, a.kind, a.abbr or "", a.feature or "")
    n = max(top, ledger_max([orig], a.kind, a.abbr or "", a.feature or "")) + 1
    sp = space_token(a.space)
    while True:
        alias = alias_of(a.kind, n, width, a.abbr or "", a.feature or "")
        p = pend(orig) / sp / f"{alias}.json"
        if (orig / LEDGER / sp / f"{alias}.json").is_file():
            n += 1
            continue
        try:
            write_json(p, {"alias": alias, "kind": a.kind, "space": sp, "branch": a.branch,
                           "issued_at": now(), "by": me, "purpose": a.purpose or ""}, exclusive=True)
            break
        except FileExistsError:                    # 동시 호출 — 다음 번호로(배타 생성이 잠금이다)
            n += 1
    print(alias)
    if planned:
        print(DL.t("ledger.new_feature_from_plan", feature=a.feature, branch=a.branch))
    return 0


def reserve_in_category(orig: Path, a, me: str, cat: str) -> int:
    """분류 번호를 켠 project 에서 그 큰 분류 안의 다음 번호를 낸다 ([SDD_RM §25.9]<!--r194256215620--> · DD-RM-103)."""
    import check_docs as C  # noqa: PLC0415
    tables = category_tables(orig, a.kind)
    if tables is None or cat not in tables:
        print(DL.t("ledger.category_not_in_table", kind=a.kind, category=cat,
                   categories=" · ".join(sorted(tables)) if tables else "—"))
        return EXIT_REFUSE
    cleanup(orig)
    serial = category_max(orig, a.kind, cat) + 1
    sp = space_token(a.space)
    while True:
        if serial > 99:                            # 자릿수를 늘리지 않는다 — 새 분류를 연다(DD-RM-99)
            print(DL.t("ledger.category_full", kind=a.kind, category=cat))
            return EXIT_REFUSE
        alias = f"{a.kind}-{cat}{serial:02d}"
        p = pend(orig) / sp / f"{alias}.json"
        if (orig / LEDGER / sp / f"{alias}.json").is_file():
            serial += 1
            continue
        try:
            write_json(p, {"alias": alias, "kind": a.kind, "space": sp, "branch": a.branch,
                           "issued_at": now(), "by": me, "purpose": a.purpose or "",
                           "category": cat}, exclusive=True)
            break
        except FileExistsError:                    # 동시 호출 — 다음 번호로(배타 생성이 잠금이다)
            serial += 1
    print(alias)
    if serial >= C.CATEGORY_SERIAL_THRESHOLD:     # `검사 D70` 과 같은 문턱 · 같은 권고
        print(DL.t("ledger.category_threshold", kind=a.kind, category=cat, limit=C.CATEGORY_SERIAL_THRESHOLD))
    return 0


def planned_feature(orig: Path, branch: str, feature: str) -> bool:
    """그 가지의 등록 계획서 «변경 대상» 에 `documents/Implementation/<feature>/` 아래 경로가 있나([DD-RM-79] · Q-518).

    병렬 가지가 만드는 새 Feature 는 들이기 전에는 원래 작업 폴더에 없다 — 폴더만 보고 거부하면
    조정자가 원래 작업 폴더에 빈 폴더를 만들어 우회한다(2026-11-20 묶음 2-1).
    """
    plan = read_json(pend(orig) / BRANCHES / f"{safe_branch(branch)}.json").get("plan", "")
    if not plan:
        return False
    repo, path = branch_plan(orig, branch, plan)   # 가지에서 더한 새 Feature 도 받는다(Q-606)
    targets, _ = plan_targets(repo, path, num_paths(repo))
    home = f"documents/Implementation/{feature}/"
    return any(t.startswith(home) for t in targets)


def cmd_release(orig: Path, a) -> int:
    if not need_owner(orig):
        return EXIT_REFUSE
    sp = space_token(a.space)
    p = pend(orig) / sp / f"{a.alias}.json"
    if (orig / LEDGER / sp / f"{a.alias}.json").is_file():
        print(DL.t("ledger.release_committed", alias=a.alias))
        return EXIT_REFUSE
    if not p.is_file():
        print(DL.t("ledger.release_absent", alias=a.alias))
        return 1
    p.unlink()
    print(DL.t("ledger.released", alias=a.alias))
    return 0


def cmd_list(orig: Path, a) -> int:
    o = read_json(pend(orig) / OWNER)
    print(DL.t("ledger.list_head", orig=orig))
    owner = o.get("owner") or DL.t("ledger.owner_none")
    print(DL.t("ledger.list_owner_previous", owner=owner, count=len(o["previous"])) if o.get("previous") else
          DL.t("ledger.list_owner", owner=owner))
    bdir = pend(orig) / BRANCHES
    for f in sorted(bdir.glob("*.json")) if bdir.is_dir() else []:
        d = read_json(f)
        details = list_details(d)
        print(DL.t("ledger.list_branch", branch=d.get("branch"), opened=d.get("opened_at"), details=details))
    lim = read_limit(orig)
    print(DL.t("ledger.limit_line", limit=lim["value"], at=lim.get("at")) if lim else
          DL.t("ledger.list_limit_unset"))
    for f, d in entries(orig, committed=False):
        done = (orig / LEDGER / f.parent.name / f.name).is_file()
        print(DL.t("ledger.list_pending_done" if done else "ledger.list_pending", alias=f.stem, branch=d.get("branch")))
    for f, d in entries(orig, committed=True):
        print(DL.t("ledger.list_committed", alias=f.stem, branch=d.get("branch")))
    return 0


def list_details(d: dict) -> str:
    """목록의 덧붙임 — 차례는 겹침 · 스케줄 · 물결(열 때의 알림과 차례가 다르다)."""
    out = DL.t("ledger.detail_overlap_passed", reason=d["allow_overlap"]) if d.get("allow_overlap") else ""
    out += DL.t("ledger.detail_unscheduled", reason=d["allow_unscheduled"]) if d.get("allow_unscheduled") else ""
    out += DL.t("ledger.detail_wave", wave=d["wave"]) if d.get("wave") else ""
    return out


def cmd_land(root: Path, orig: Path, a) -> int:
    b = a.branch or current_branch(root)
    # 🔴 들이기 단계에 든 가지가 꺼내진 작업 폴더에만 쓴다 — 원래 작업 폴더에 쓰면 커밋본이 추적 안 된 파일로 남아
    #    fast-forward 가 «untracked would be overwritten» 으로 멈춘다(DD-RM-79 · Q-459 · 2026-11-17)
    here = current_branch(root)
    if here != b:
        wt = branch_worktree(orig, b)
        shown = here or DL.t("ledger.no_branch")
        print(DL.t("ledger.land_wrong_folder", root=root, here=shown, branch=b, worktree=wt) if wt else
              DL.t("ledger.land_no_worktree", root=root, here=shown, branch=b))
        return EXIT_REFUSE
    n = 0
    for f, d in entries(orig, committed=False):
        if d.get("branch") != b:
            continue
        dst = root / LEDGER / f.parent.name / f.name
        write_json(dst, d)
        n += 1
    print(DL.t("ledger.landed" if n else "ledger.landed_none", branch=b, count=n))
    return 0


def cmd_candidates(orig: Path, a) -> int:
    n2p = num_paths(orig)
    opened = open_set(orig, n2p)
    plans = []
    for p in a.plan or []:
        pf, loose = plan_targets(*plan_at(orig, p), n2p)
        plans.append((p, pf, "계획", loose))
    groups = [(b, f, layer, set()) for b, f, layer in opened] + plans
    rank = {"실제": 3, "실제+계획": 2, "계획": 2, "추정": 1}
    conf = {3: DL.t("ledger.confidence_high"), 2: DL.t("ledger.confidence_mid"), 1: DL.t("ledger.confidence_low")}
    print(DL.t("ledger.candidates_head"))
    for i, (x, fx, lx, _) in enumerate(groups):
        for y, fy, ly, _ in groups[i + 1:]:
            o = overlap(fx, fy)
            c = conf[min(rank[lx], rank[ly])]
            print(DL.t("ledger.candidate_overlap", first=x, second=y, files=", ".join(sorted(o)), confidence=c) if o
                  else DL.t("ledger.candidate_free", first=x, second=y, confidence=c))
    # 🔴 추정 겹은 겹침이 있을 때만 찍는다 — 대기열 수만큼 «함께 열 수 있음» 이 쌓이면 겹침 줄이 묻힌다(DD-RM-80)
    for q, fq, loose in queue_items(orig, n2p):
        hit = [f"{x}({', '.join(sorted(overlap(fq, fx)))})" for x, fx, _, _ in groups if overlap(fq, fx)]
        if hit:
            print(DL.t("ledger.candidate_queue_overlap", item=q, hits="; ".join(hit)))
    for p, pf, _, loose in plans:
        made = sorted(f for f in pf if not (orig / f).exists())
        if made:
            print(DL.t("ledger.candidate_new_files", plan=p, files=", ".join(made)))
        if loose:
            print(DL.t("ledger.candidate_unresolved", plan=p, items=", ".join(sorted(loose))))
    return 0


# ── 들이기 검사 (check_all 20단계) ──────────────────────────────────────
def skip_reason(root: Path) -> str | None:
    """«해당 없음» 이나 «못 봄» 이면 그 까닭 — 아니면 None(검사한다)."""
    orig = original_root(root)
    if orig is None:
        if (root / LEDGER).is_dir():
            return DL.t("ledger.skip_no_original")
        return DL.t("ledger.skip_no_ledger")
    if not (orig / LEDGER).is_dir() and not (root / LEDGER).is_dir():
        return DL.t("ledger.skip_no_ledger")
    if not base_branch(root):
        return DL.t("ledger.skip_detached", orig=orig)
    b = current_branch(root)
    if not (pend(orig) / BRANCHES / f"{safe_branch(b)}.json").is_file():
        if not pend(orig).is_dir() and (root / LEDGER).is_dir():
            return DL.t("ledger.skip_no_pending")
        return DL.t("ledger.skip_not_parallel", branch=b or DL.t("ledger.no_branch"))
    return None


def dict_alias_nums(text: str) -> dict[str, str]:
    """사전의 장부 별명 → 닻 번호(12자리 숫자)."""
    from check_docs import DICT_FULL  # noqa: PLC0415
    out: dict[str, str] = {}
    for line in text.split("\n"):
        m = DICT_FULL.match(line)
        if m and ALIAS.match(m["alias"].strip()):
            out[m["alias"].strip()] = m["num"]
    return out


def dict_aliases(text: str) -> set[str]:
    return set(dict_alias_nums(text))


#: 문서에 박힌 닻 — 절 닻 `<!--t번호-->` 과 파일 닻 `tag: t번호`(완료 항목이 이어받으면 파일 닻이 된다)
BASE_ANCHOR_PATTERNS = ("<!--t[0-9]{12,}-->", "^tag: t[0-9]{12,}")
ANCHOR_NUM = re.compile(r"t(\d{12,})")


def base_anchors(root: Path, base: str) -> set[str] | None:
    """분기점 커밋의 `documents/` 에 있던 닻 번호 — git 이 답하지 못하면 None([SDD_RM §25]<!--r220421373998-->)."""
    args = ["grep", "-h", "-o", "-E"]
    for p in BASE_ANCHOR_PATTERNS:
        args += ["-e", p]
    rc, out = git(root, *args, base, "--", "documents")
    if rc == 1 and not out.strip():                 # 찾은 것이 없다 — 실패가 아니다
        return set()
    if rc:
        return None
    return set(ANCHOR_NUM.findall(out))


def new_aliases(root: Path) -> set[str]:
    """기준 가지와의 분기점 뒤로 새로 생긴 번호 — 분기점에 닻이 없던 사전 별명 · 새 Phase 파일.

    🔴 사전에 «새로 생긴 행» 이 다 발급은 아니다 — 닫은 대기열 항목(`Q-581`)과 분기점에 사전이 없던
       project 의 seed 작성예시(`Q-580`)는 닻이 분기점 문서에 이미 있다([SDD_RM §25]<!--r220421373998--> · DD-RM-79).
       git 이 분기점의 닻을 못 모으면 사전 행만 견주는 판정으로 돌아간다 — 덜 막는 쪽으로 새지 않게.
    """
    bb = base_branch(root)
    if not bb:
        return set()
    rc, base = git(root, "merge-base", bb, "HEAD")
    if rc:
        return set()
    base = base.strip()
    tag = "documents/Tag.md"
    rc, old = git(root, "show", f"{base}:{tag}")
    cur_p = root / tag
    cur = cur_p.read_text(encoding="utf-8") if cur_p.is_file() else ""
    seen = dict_aliases(old) if rc == 0 else set()
    known = base_anchors(root, base)
    out = {a for a, n in dict_alias_nums(cur).items()
           if a not in seen and (known is None or n not in known)}
    _, added = git(root, "diff", "--name-only", "--diff-filter=A", base)
    _, others = git(root, "ls-files", "--others", "--exclude-standard")
    for rel in {*added.split(), *others.split()}:
        m = PHASE_FILE.match(rel.strip())
        if m:
            out.add(f"Phase-{m.group(1).replace('/', '.')}-{int(m.group(2))}")
    return out


def history_closed(root: Path, aliases: set[str]) -> set[str]:
    """후보 가운데 그 닻 번호가 기준 가지 이력의 `documents/` 에 한 번이라도 있던 별명 — 발급이 아니라 닫기다.

    🔴 착수 커밋이 예정 행을 지우면 그 착수가 들어간 뒤의 분기점에는 닻이 없고 이력에만 남는다
       ([SDD_RM §25]<!--r220421373998--> 25.4 · `Q-591`). 이력 조회는 번호 하나에 수 초라 장부에 이 가지 몫이
       아닌 후보에만 묻는다. git 이 답하지 못하면 그 후보를 넣지 않는다 — 덜 막는 쪽으로 새지 않게.
    """
    bb = base_branch(root)
    tag = root / "documents" / "Tag.md"
    if not bb or not aliases or not tag.is_file():
        return set()
    nums = dict_alias_nums(tag.read_text(encoding="utf-8"))
    out: set[str] = set()
    for alias in aliases:
        n = nums.get(alias)
        if not n:                                   # 새 Phase 파일 — 사전의 닻이 없다
            continue
        if in_history(root, f"t{n}", bb):
            out.add(alias)
    return out


def cmd_check(root: Path, a) -> int:
    why = skip_reason(root)
    if why:
        print(why)
        return 0
    orig = original_root(root)
    b = current_branch(root)
    mine = {}
    for base, committed in ((orig, False), (orig, True), (root, True)):
        for f, d in entries(base, committed):
            mine.setdefault(f.stem, d.get("branch"))
    fresh = new_aliases(root)
    fresh -= history_closed(root, {x for x in fresh if mine.get(x) != b})
    bad = sorted(x for x in fresh if mine.get(x) != b)
    reason = read_json(pend(orig) / BRANCHES / f"{safe_branch(b)}.json").get("allow_overlap")
    if reason:
        print(DL.t("ledger.check_overlap_reason", reason=reason))
    for x in bad:
        who = mine.get(x)
        print(DL.t("ledger.check_not_mine_owner", alias=x, branch=b, owner=who) if who else
              DL.t("ledger.check_not_mine", alias=x, branch=b))
    unlanded = [f.stem for f, d in entries(orig, False) if d.get("branch") == b
                and not (root / LEDGER / f.parent.name / f.name).is_file()]
    for x in unlanded:
        print(DL.t("ledger.check_unlanded", alias=x))
    # 🔴 «안 쓰인 번호» 는 이 가지를 연 뒤의 발급만 · 기준 가지에 들어간 번호는 쓰인 것이다(DD-RM-79 · 2026-11-14 관찰)
    opened_at = read_json(pend(orig) / BRANCHES / f"{safe_branch(b)}.json").get("opened_at", "")
    issued = {f.stem: d.get("issued_at", "") for base, c in ((orig, False), (orig, True), (root, True))
              for f, d in entries(base, c)}
    landed = main_used(root)
    unused = sorted(k for k, v in mine.items() if v == b and k not in fresh and k not in landed
                    and issued.get(k, "") >= opened_at)
    for x in unused:
        print(DL.t("ledger.check_unused", alias=x))
    for x in outside_plan(root, b):
        print(DL.t("ledger.check_outside_plan", path=x))
    if not bad:
        print(DL.t("ledger.check_pass", count=len(fresh)))
    return 1 if bad else 0


def main_used(root: Path) -> set[str]:
    """기준 가지에 이미 들어간 번호 — 사전의 별명 ∪ 장부 커밋본(DD-RM-79)."""
    bb = base_branch(root)
    if not bb:
        return set()
    rc, tag = git(root, "show", f"{bb}:documents/Tag.md")
    out = dict_aliases(tag) if rc == 0 else set()
    rc, names = git(root, "ls-tree", "-r", "--name-only", bb, "--", LEDGER)
    if rc == 0:
        out |= {Path(n).stem for n in names.split() if ALIAS.match(Path(n).stem)}
    return out


def changed_files(root: Path) -> set[str]:
    """기준 가지와의 분기점 뒤로 고친 파일 ∪ 아직 커밋하지 않은 것 — 작업 중에도 본다(DD-RM-82)."""
    out: set[str] = set()
    bb = base_branch(root)
    rc, base = git(root, "merge-base", bb, "HEAD") if bb else (1, "")
    if rc == 0:
        _, d = git(root, "diff", "--name-only", base.strip())
        out |= {x.strip() for x in d.splitlines() if x.strip()}
    _, st = git(root, "status", "--porcelain", "-z", "--untracked-files=all")
    for rec in st.split("\0"):
        if len(rec) > 3:
            out.add(rec[3:].strip())
    return out


def outside_plan(root: Path, branch: str) -> list[str]:
    """계획서 «변경 대상» 밖 파일 — 알리기만 한다([SDD_RM §25.8]<!--r185256378122-->)."""
    orig = original_root(root) or root
    plan = read_json(pend(orig) / BRANCHES / f"{safe_branch(branch)}.json").get("plan", "")
    if not plan:
        return []
    # 🔴 등록 글자가 어느 꼴이든 그 가지의 작업 폴더 판을 읽는다(Q-606) — 원래 작업 폴더의 절대경로로 등록하면
    #    상대 자리로 못 바꿔 원래 폴더의 낡은 사본을 읽고, «자기 폴더» 견줌도 절대경로 글자라 늘 실패했다.
    repo, path = branch_plan(orig, branch, plan)
    if not path.is_file():
        return []
    n2p = num_paths(root)
    targets, _ = plan_targets(repo, path, n2p)
    # 🔴 계획서의 공유 파일 행 «과» 고정 목록 — 행이 고정 목록을 줄이지 않는다(늘 깔린다 · [SDD_RM §25.8]<!--r185256378122-->)
    shared, shared_dirs = plan_shared(repo, path, n2p)
    try:
        home = path.resolve().parent.relative_to(repo.resolve()).as_posix() + "/"
    except ValueError:                              # 어느 작업 폴더에도 없는 계획서 — 세지 않을 자기 폴더가 없다
        home = "\0"
    folders = tuple(t for t in targets if t.endswith("/"))   # 폴더 대상은 그 아래 파일을 품는다(Q-491)
    out = []
    for f in sorted(changed_files(root)):
        if (f in targets or f.startswith(folders) or Path(f).name == CHANGELOG or f in SHARED_FILES or f in shared or f.startswith(home)
                or f.startswith(SHARED_PREFIX + shared_dirs) or f.endswith(SHARED_SUFFIX)):
            continue
        out.append(f)
    return out


def ledger_queue_numbers(root: Path) -> set[int]:
    """장부가 발급한 대기열 번호 — `검사 D55` 가 «발급됨» 으로 센다(DD-RM-79)."""
    out: set[int] = set()
    orig = original_root(root)
    for base in {b for b in (orig, root) if b is not None}:
        for committed in (False, True):
            for f, _ in entries(base, committed):
                m = ALIAS.match(f.stem)
                if m and m.group(1) == "Q":
                    out.add(int(m.group(2)))
    return out


def main(argv: list[str] | None = None) -> int:
    DL.bind_from_argv(argv)  # 도움말도 표시 언어로 — 만들기 «전» 에 묶는다(DD-RM-88)
    ap = argparse.ArgumentParser(description=DL.t("ledger.help.description"))
    ap.add_argument("--root", default=".", help=DL.t("ledger.help.root"))
    # 🔴 `--root` 를 명령 «뒤» 에도 받는다 — `check_all` 은 루트를 맨 끝에 붙인다.
    #    명령 쪽 기본값을 두지 않는다(SUPPRESS) — 두면 앞에서 준 값을 덮는다(overwrite).
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--root", default=argparse.SUPPRESS)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("claim", parents=[common])
    c.add_argument("--takeover", action="store_true")
    o = sub.add_parser("open-branch", parents=[common])
    o.add_argument("branch")
    o.add_argument("--plan")
    o.add_argument("--allow-overlap", dest="allow_overlap")
    o.add_argument("--allow-unscheduled", dest="allow_unscheduled")
    sc = sub.add_parser("schedule", parents=[common])
    # 🔴 `--plan` 을 여러 번 주어도 모두 받는다([SDD_RM §25.7]<!--r429800395921--> · Q-452) — `nargs` 만이면 뒤가 앞을 덮어 계획서가 오류 없이 빠졌다
    sc.add_argument("--plan", nargs="+", action="extend", required=True)
    lm = sub.add_parser("limit", parents=[common])
    lm.add_argument("--set", type=int)
    lm.add_argument("--by")
    cb = sub.add_parser("close-branch", parents=[common])
    cb.add_argument("branch")
    r = sub.add_parser("reserve", parents=[common])
    r.add_argument("kind", choices=KINDS)
    r.add_argument("--branch", required=True)
    r.add_argument("--abbr")
    r.add_argument("--feature")
    r.add_argument("--space", default=".")
    r.add_argument("--purpose")
    r.add_argument("--category", help="분류 번호를 켠 project 의 SR · OC · IT — 큰 분류 두 자리(DD-RM-103)")
    rl = sub.add_parser("release", parents=[common])
    rl.add_argument("alias")
    rl.add_argument("--space", default=".")
    sub.add_parser("list", parents=[common])
    la = sub.add_parser("land", parents=[common])
    la.add_argument("--branch")
    cd = sub.add_parser("candidates", parents=[common])
    cd.add_argument("--plan", nargs="*", action="extend")
    sub.add_parser("check", parents=[common])
    a = ap.parse_args(argv)
    root = Path(a.root).resolve()
    DL.bind(root)
    SW.bind_root(root)                                  # 구조 낱말의 문서 언어(DD-RM-91)
    if a.cmd == "check":
        return cmd_check(root, a)
    orig = original_root(root)
    if orig is None:
        print(DL.t("ledger.no_original", root=root))
        return 2
    # 🔴 장부를 고치는 명령은 기준 가지가 있어야 한다 — 가지 없는 원래 작업 폴더에서는 거부(DD-RM-79)
    writes = a.cmd in ("claim", "open-branch", "reserve", "release", "close-branch", "schedule", "land") \
        or (a.cmd == "limit" and a.set is not None)
    if writes and not need_base(orig):
        return EXIT_REFUSE
    return {"claim": lambda: cmd_claim(orig, a), "open-branch": lambda: cmd_open_branch(orig, a),
            "reserve": lambda: cmd_reserve(orig, a), "release": lambda: cmd_release(orig, a),
            "list": lambda: cmd_list(orig, a), "land": lambda: cmd_land(root, orig, a),
            "schedule": lambda: cmd_schedule(orig, a), "limit": lambda: cmd_limit(orig, a),
            "close-branch": lambda: cmd_close_branch(orig, a),
            "candidates": lambda: cmd_candidates(orig, a)}[a.cmd]()


if __name__ == "__main__":
    sys.exit(main())
