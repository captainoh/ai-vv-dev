#!/usr/bin/env python3
"""번호 장부 — 사슬 안 번호를 조정자 AI 세션이 발급하고, 들이기에서 장부 밖 번호를 막는다.

설계: [SDD_RM §25]<!--r220421373998--> (DD-RM-79) · 병렬 후보 [SDD_RM §25.6]<!--r507461917199--> (DD-RM-80)
요구: [SR-209]<!--r810789761507--> · [SR-210]<!--r216233988305--> · [SR-211]<!--r268627642010-->

명령(조정자 AI 세션은 저장소 밖에서 `--root <저장소>` 로 부른다)
  claim [--takeover]                       주인 조정자를 적는다 · 넘겨받는다
  open-branch <가지> [--plan <계획서>] [--allow-overlap <사유>]
  reserve <Q|SR|OC|DD|Phase> --branch <가지> [--abbr RM] [--feature <Unit>/<Feature>] [--purpose …]
  release <별명>                            쓰지 않은 커밋 전 발급을 지운다
  list                                      누구나 — 주인 · 병렬 가지 · 발급 · 정리할 것
  land [--branch <가지>]                    들이는 작업자 — 그 가지 몫을 커밋본 자리로 옮겨 적는다
  candidates [--plan <계획서> …]            병렬 후보 — 세 겹의 확신도
  check                                     `check_all` 20단계 — 들이기 검사

장부의 꼴 — 커밋하지 않는 것은 모두 `pending/` 안이다(그 자리만 무시 규칙에 든다)
  .ledger/pending/owner.json               주인 조정자
  .ledger/pending/branches/<가지>.json     병렬 가지 · 계획서 · 겹침을 넘긴 사유
  .ledger/pending/<공간>/<별명>.json       커밋 전 발급
  .ledger/<공간>/<별명>.json               커밋본 — 들이는 작업자가 «Ledger: …» 로 커밋한다

🔴 호출자 확인은 실수 방지이지 인증이 아니다([SR-210]<!--r216233988305-->).
🔴 막는 것은 «등록된 병렬 가지» 뿐이다 — 핑퐁 가지 · 따르는 저장소 · `main` 은 해당 없음이다.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

LEDGER = ".ledger"
PENDING = "pending"
BRANCHES = "branches"
OWNER = "owner.json"
SESSION_ENV = "CLAUDE_CODE_HOST_SESSION_ID"
#: 조정자 AI 세션의 작업 폴더에 두는 표지 파일 — 저장소 밖이다([SDD_RM §25]<!--r220421373998--> 호출자 확인 (2))
MARKER = ".number_ledger_session"
MAIN = "main"
CHANGELOG = "CHANGELOG.md"            # 사슬 층 변경이력 — 겹침에서 뺀다(DD-RM-80)
KINDS = ("Q", "SR", "OC", "DD", "Phase")
ALIAS = re.compile(r"^(?:(Q|SR|OC)-(\d+)|DD-([A-Z]+)-(\d+)|Phase-([\w.\-]+?)-(\d+))$")
PHASE_FILE = re.compile(r"^documents/Implementation/(.+)/feature_task/phase_(\d+)(?:_[^/]+)?\.md$")
EXIT_REFUSE = 3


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


def branch_files(repo: Path, branch: str) -> set[str] | None:
    """그 가지가 `main` 과의 분기점 뒤로 고친 파일 — 실제 겹(높음)."""
    rc, base = git(repo, "merge-base", MAIN, branch)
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
        if not d.is_dir() or d.name in (PENDING, BRANCHES):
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
        print(f"[장부] 멈춤 — 호출자를 알 수 없다: 환경변수 {SESSION_ENV} 도 표지 파일 {MARKER} 도 없다. "
              f"조정자 AI 세션의 작업 폴더에 {MARKER} 를 두고 세션 id 한 줄을 적는다")
        return None
    own = read_json(pend(orig) / OWNER).get("owner")
    if not own:
        print(f"[장부] 거부 — 주인 조정자가 없다. 먼저: number_ledger.py --root {orig} claim")
        return None
    if own != me:
        print(f"[장부] 거부 — 주인 조정자가 아니다(주인 {own} · 부른 세션 {me}). "
              f"교대로 넘겨받는 것이면: number_ledger.py --root {orig} claim --takeover")
        return None
    return me


# ── 번호 세기 ([SDD_RM §25]<!--r220421373998--> 25.2) ──────────────────────
def alias_of(kind: str, n: int, width: int, abbr: str = "", feature: str = "") -> str:
    if kind == "Q":
        return f"Q-{n}"
    if kind in ("SR", "OC"):
        return f"{kind}-{n:0{width}d}"
    if kind == "DD":
        return f"DD-{abbr}-{n:0{width}d}"
    return f"Phase-{feature.strip('/').replace('/', '.')}-{n}"


def same_kind(alias: str, kind: str, abbr: str, feature: str) -> int | None:
    """그 별명이 이 계열이면 번호, 아니면 None."""
    m = ALIAS.match(alias)
    if not m:
        return None
    if kind in ("Q", "SR", "OC"):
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
    pat = {"Q": r"^Q-(\d+)$", "SR": r"^SR-(\d+)$", "OC": r"^OC-(\d+)$"}.get(kind) \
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


def cleanup(orig: Path) -> list[str]:
    """커밋본이 생긴 커밋 전 발급을 지운다 — 장부 폴더에만 쓴다."""
    gone = []
    for f, _ in entries(orig, committed=False):
        if (orig / LEDGER / f.parent.name / f.name).is_file():
            f.unlink()
            gone.append(f.stem)
    return gone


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
        if "/" in tok or tok.endswith((".py", ".md", ".ps1", ".json")):
            hit = [c for c in (tok, f"scripts/{tok}", f"hooks/{tok}") if (repo / c).is_file()]
            (files.add(hit[0]) if hit else loose.add(tok))
    return files, loose


def num_paths(repo: Path) -> dict:
    from gen_tags import dict_rows, DOCS, INDEX  # noqa: PLC0415
    out = {}
    for r in dict_rows(repo / DOCS / INDEX):
        out[r["num"]] = (Path(DOCS) / r["path"]).as_posix()
    return out


def plan_targets(repo: Path, plan: Path, num_to_path: dict) -> tuple[set[str], set[str]]:
    """계획서 머리글 «변경 대상» 칸 — 계획 겹(중)."""
    if not plan.is_file():
        return set(), {str(plan)}
    for line in plan.read_text(encoding="utf-8").splitlines():
        if line.startswith("|") and "변경 대상" in line:
            cell = line.split("|", 2)[-1]
            return _resolve(repo, plan.parent, cell, num_to_path)
    return set(), {"«변경 대상» 칸이 없다"}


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
    return {p for p in a & b if Path(p).name != CHANGELOG}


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
        layer = "실제"
        if d.get("plan"):
            pf, _ = plan_targets(orig, orig / d["plan"], num_to_path)
            if pf - files:
                layer = "실제+계획"
            files |= pf
        out.append((b, files, layer))
    return out


# ── 명령 ───────────────────────────────────────────────────────────────
def cmd_claim(orig: Path, a) -> int:
    me = caller_id()
    if not me:
        print(f"[장부] 멈춤 — 호출자를 알 수 없다: 환경변수 {SESSION_ENV} 도 표지 파일 {MARKER} 도 없다")
        return EXIT_REFUSE
    p = pend(orig) / OWNER
    cur = read_json(p)
    own = cur.get("owner")
    if own and own != me and not a.takeover:
        print(f"[장부] 거부 — 주인이 이미 있다({own}). 교대로 넘겨받는 것이면 --takeover")
        return EXIT_REFUSE
    prev = cur.get("previous", [])
    if own and own != me:
        prev.append({"owner": own, "until": now()})
    write_json(p, {"owner": me, "since": cur.get("since") if own == me else now(), "previous": prev})
    print(f"[장부] 주인 조정자 {me}" + (f" · 넘겨받음(옛 주인 {own})" if own and own != me else ""))
    cleanup(orig)
    return 0


def cmd_open_branch(orig: Path, a) -> int:
    me = need_owner(orig)
    if not me:
        return EXIT_REFUSE
    n2p = num_paths(orig)
    mine = branch_files(orig, a.branch) or set()
    if a.plan:
        pf, loose = plan_targets(orig, (orig / a.plan), n2p)
        mine |= pf
        if loose:
            print(f"[장부] 계획 겹에서 못 푼 것: {', '.join(sorted(loose))}")
    hits = {}
    for b, files, layer in open_set(orig, n2p, skip=a.branch):
        o = overlap(mine, files)
        if o:
            hits[b] = (sorted(o), layer)
    if hits and not a.allow_overlap:
        print(f"[장부] 거부 — 열린 가지와 같은 파일을 고친다({a.branch}):")
        for b, (o, layer) in hits.items():
            print(f"  {b} ({layer}): {', '.join(o)}")
        print(f"  넘기려면 사람의 결정을 받은 뒤: open-branch {a.branch} --allow-overlap \"<사유>\"")
        return EXIT_REFUSE
    write_json(pend(orig) / BRANCHES / f"{safe_branch(a.branch)}.json", {
        "branch": a.branch, "opened_at": now(), "by": me, "plan": a.plan or "",
        "allow_overlap": a.allow_overlap or "",
        "overlap": {b: o for b, (o, _) in hits.items()}})
    print(f"[장부] 병렬 가지 {a.branch} 를 열었다" +
          (f" · 겹침을 넘김 — 사유: {a.allow_overlap}" if hits else ""))
    return 0


def cmd_reserve(orig: Path, a) -> int:
    me = need_owner(orig)
    if not me:
        return EXIT_REFUSE
    if a.kind == "DD" and not a.abbr:
        print("[장부] DD 는 --abbr 가 있어야 한다(예: --abbr RM)")
        return 2
    if a.kind == "Phase" and not a.feature:
        print("[장부] Phase 는 --feature <Unit>/<Feature> 가 있어야 한다")
        return 2
    if not (pend(orig) / BRANCHES / f"{safe_branch(a.branch)}.json").is_file():
        print(f"[장부] 거부 — {a.branch} 는 병렬 가지가 아니다. 먼저: open-branch {a.branch}")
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
    return 0


def cmd_release(orig: Path, a) -> int:
    if not need_owner(orig):
        return EXIT_REFUSE
    sp = space_token(a.space)
    p = pend(orig) / sp / f"{a.alias}.json"
    if (orig / LEDGER / sp / f"{a.alias}.json").is_file():
        print(f"[장부] 거부 — {a.alias} 는 이미 커밋되었다")
        return EXIT_REFUSE
    if not p.is_file():
        print(f"[장부] {a.alias} 는 커밋 전 발급에 없다")
        return 1
    p.unlink()
    print(f"[장부] {a.alias} 를 지웠다 — 쓴 적 없는 번호는 없던 것이다")
    return 0


def cmd_list(orig: Path, a) -> int:
    o = read_json(pend(orig) / OWNER)
    print(f"[장부] {orig}")
    print(f"  주인 조정자: {o.get('owner', '없다')}" +
          (f" (옛 주인 {len(o.get('previous', []))})" if o.get("previous") else ""))
    bdir = pend(orig) / BRANCHES
    for f in sorted(bdir.glob("*.json")) if bdir.is_dir() else []:
        d = read_json(f)
        why = f" · 겹침을 넘김 — 사유: {d['allow_overlap']}" if d.get("allow_overlap") else ""
        print(f"  병렬 가지: {d.get('branch')} (연 때 {d.get('opened_at')}){why}")
    for f, d in entries(orig, committed=False):
        done = (orig / LEDGER / f.parent.name / f.name).is_file()
        print(f"  커밋 전: {f.stem} → {d.get('branch')}" + (" · 정리할 것(커밋본 있음)" if done else ""))
    for f, d in entries(orig, committed=True):
        print(f"  커밋본: {f.stem} → {d.get('branch')}")
    return 0


def cmd_land(root: Path, orig: Path, a) -> int:
    b = a.branch or current_branch(root)
    n = 0
    for f, d in entries(orig, committed=False):
        if d.get("branch") != b:
            continue
        dst = root / LEDGER / f.parent.name / f.name
        write_json(dst, d)
        n += 1
    print(f"[장부] {b} 몫 {n}건을 커밋본 자리에 적었다" +
          (" — «Ledger: …» 로 커밋한다" if n else ""))
    return 0


def cmd_candidates(orig: Path, a) -> int:
    n2p = num_paths(orig)
    opened = open_set(orig, n2p)
    plans = []
    for p in a.plan or []:
        pf, loose = plan_targets(orig, orig / p, n2p)
        plans.append((p, pf, "계획", loose))
    groups = [(b, f, layer, set()) for b, f, layer in opened] + plans
    rank = {"실제": 3, "실제+계획": 2, "계획": 2, "추정": 1}
    conf = {3: "높음", 2: "중", 1: "낮음"}
    print("[병렬 후보] 짝마다 — 여는 것은 사람이다")
    for i, (x, fx, lx, _) in enumerate(groups):
        for y, fy, ly, _ in groups[i + 1:]:
            o = overlap(fx, fy)
            c = conf[min(rank[lx], rank[ly])]
            print(f"  {x} · {y}: " + (f"겹침: {', '.join(sorted(o))}" if o else "함께 열 수 있음")
                  + f" (확신도 {c})")
    for q, fq, loose in queue_items(orig, n2p):
        hit = [f"{x}({', '.join(sorted(overlap(fq, fx)))})" for x, fx, _, _ in groups if overlap(fq, fx)]
        print(f"  {q}: " + (f"겹침: {'; '.join(hit)}" if hit else "열린 묶음과 함께 열 수 있음")
              + " (확신도 낮음 — 추정)" + (f" · 못 푼 것 {len(loose)}" if loose else ""))
    for p, _, _, loose in plans:
        if loose:
            print(f"  {p}: 계획 겹에서 못 푼 것 {', '.join(sorted(loose))}")
    return 0


# ── 들이기 검사 (check_all 20단계) ──────────────────────────────────────
def skip_reason(root: Path) -> str | None:
    """«해당 없음» 이나 «못 봄» 이면 그 까닭 — 아니면 None(검사한다)."""
    orig = original_root(root)
    if orig is None:
        if (root / LEDGER).is_dir():
            return "건너뜀 — 원래 작업 폴더를 못 찾아 커밋 전 장부를 볼 수 없다(다른 장치)"
        return "장부가 없다 — 이 저장소는 번호 장부를 쓰지 않는다"
    if not (orig / LEDGER).is_dir() and not (root / LEDGER).is_dir():
        return "장부가 없다 — 이 저장소는 번호 장부를 쓰지 않는다"
    b = current_branch(root)
    if not (pend(orig) / BRANCHES / f"{safe_branch(b)}.json").is_file():
        if not pend(orig).is_dir() and (root / LEDGER).is_dir():
            return "건너뜀 — 커밋 전 장부가 이 장치에 없다(다른 장치이거나 정리됨)"
        return f"병렬 가지가 아니다({b or '가지 없음'}) — 강제하지 않는다"
    return None


def dict_aliases(text: str) -> set[str]:
    from check_docs import DICT_FULL  # noqa: PLC0415
    out = set()
    for line in text.split("\n"):
        m = DICT_FULL.match(line)
        if m and ALIAS.match(m["alias"].strip()):
            out.add(m["alias"].strip())
    return out


def new_aliases(root: Path) -> set[str]:
    """`main` 과의 분기점 뒤로 새로 생긴 번호 — 사전의 별명 · 새 Phase 파일."""
    rc, base = git(root, "merge-base", MAIN, "HEAD")
    if rc:
        return set()
    base = base.strip()
    tag = "documents/Tag.md"
    rc, old = git(root, "show", f"{base}:{tag}")
    cur_p = root / tag
    cur = cur_p.read_text(encoding="utf-8") if cur_p.is_file() else ""
    out = dict_aliases(cur) - (dict_aliases(old) if rc == 0 else set())
    _, added = git(root, "diff", "--name-only", "--diff-filter=A", base)
    _, others = git(root, "ls-files", "--others", "--exclude-standard")
    for rel in {*added.split(), *others.split()}:
        m = PHASE_FILE.match(rel.strip())
        if m:
            out.add(f"Phase-{m.group(1).replace('/', '.')}-{int(m.group(2))}")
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
    bad = sorted(x for x in fresh if mine.get(x) != b)
    reason = read_json(pend(orig) / BRANCHES / f"{safe_branch(b)}.json").get("allow_overlap")
    if reason:
        print(f"[장부] 이 가지는 겹침을 넘겨 열렸다 — 사유: {reason}")
    for x in bad:
        who = mine.get(x)
        print(f"[장부] 오류 — {x} 는 장부에 이 가지({b}) 몫으로 없다"
              + (f"(장부는 {who} 몫)" if who else "")
              + " · 조정자 AI 세션에게 reserve 를 청한다(SR-209)")
    unlanded = [f.stem for f, d in entries(orig, False) if d.get("branch") == b
                and not (root / LEDGER / f.parent.name / f.name).is_file()]
    for x in unlanded:
        print(f"[장부] warning — {x} 가 아직 커밋본 자리에 없다 — number_ledger.py land 뒤 «Ledger: …» 커밋")
    unused = sorted(k for k, v in mine.items() if v == b and k not in fresh)
    for x in unused:
        print(f"[장부] warning — {x} 는 이 가지 몫으로 나갔는데 문서에 안 쓰였다 — 쓰지 않으면 조정자가 release")
    if not bad:
        print(f"[장부] 통과 — 새 번호 {len(fresh)}개가 모두 이 가지 몫이다")
    return 1 if bad else 0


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
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--root", default=".", help="저장소(작업 폴더) — 조정자는 늘 준다")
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
    r = sub.add_parser("reserve", parents=[common])
    r.add_argument("kind", choices=KINDS)
    r.add_argument("--branch", required=True)
    r.add_argument("--abbr")
    r.add_argument("--feature")
    r.add_argument("--space", default=".")
    r.add_argument("--purpose")
    rl = sub.add_parser("release", parents=[common])
    rl.add_argument("alias")
    rl.add_argument("--space", default=".")
    sub.add_parser("list", parents=[common])
    la = sub.add_parser("land", parents=[common])
    la.add_argument("--branch")
    cd = sub.add_parser("candidates", parents=[common])
    cd.add_argument("--plan", nargs="*")
    sub.add_parser("check", parents=[common])
    a = ap.parse_args(argv)
    root = Path(a.root).resolve()
    if a.cmd == "check":
        return cmd_check(root, a)
    orig = original_root(root)
    if orig is None:
        print(f"[장부] {root} 의 원래 작업 폴더를 찾지 못했다 — git 저장소인가")
        return 2
    return {"claim": lambda: cmd_claim(orig, a), "open-branch": lambda: cmd_open_branch(orig, a),
            "reserve": lambda: cmd_reserve(orig, a), "release": lambda: cmd_release(orig, a),
            "list": lambda: cmd_list(orig, a), "land": lambda: cmd_land(root, orig, a),
            "candidates": lambda: cmd_candidates(orig, a)}[a.cmd]()


if __name__ == "__main__":
    sys.exit(main())
