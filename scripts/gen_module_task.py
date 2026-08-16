#!/usr/bin/env python
"""`module_task` 발췌 생성기 — top 의 완료 항목을 흡수한 module 로 옮긴다.

왜 생성기인가
  종전에는 **사람이 옮겨 적고** 검사 `D7` 이 뒤늦게 짚었다(실측 누락 4건).
  옮기는 일 자체를 기계가 하면 «빠뜨렸나» 를 물을 필요가 없다(체계 §3.13.2 · v8.63).

  🔴 **copy 가 아니다.** 단순 복사로는 셋을 못 한다 —
     (1) 링크가 top 을 가리켜 깨진다 (2) 사라진 항목이 남는다 (3) 어긋남을 못 잡는다.

무엇을 읽나
  `documents/Project_Task/completed_<구간>/entry_*.md` 의 frontmatter `modules:`.
  🔴 **`modules:` 가 없으면 top 전용**이라 옮기지 않는다 — 걸치면 여럿을 적는다.

어디에 쓰나
  `<module>/documents/module_task/completed_<구간>/entry_*.md`
  구간 색인 `…/module_task/completed_<구간>.md` 는 **폴더 옆**에 선다(체계 §3.12.2).

링크는 어떻게 하나
  그 저장소 «안» 을 가리키면 상대경로를 다시 쓰고,
  **밖을 가리키면 평문으로 낮춘다** — 경로는 남긴다. 깨진 링크보다 낫다.

사용
  python scripts/gen_module_task.py --root <저장소 루트>
  python scripts/gen_module_task.py --root . --check   # 어긋나면 exit 1
"""
from __future__ import annotations

import argparse
import posixpath
import re
import sys
from pathlib import Path

DOCS = "documents"
TASK_DIR = "Project_Task"
MODULE_DIR = "module_task"
MODULE_ENTRY = "module_task.md"
SECTION = re.compile(r"^completed_[0-9]+_[0-9]+$")
LINK = re.compile(r"\[([^\]]*)\]\(([^)\s]+?)(#[^)]*)?\)")
TABLE_HEAD = "| 날짜 | 항목 | 파일 |\n|---|---|---|\n"

BANNER = (
    "> **상위 제품의 완료 기록에서 발췌한 것이다** — 이 파일은 **생성물**이다.\n"
    "> 고치려면 상위의 항목 파일을 고치고 `gen_module_task.py` 를 다시 돌린다.\n"
)


def frontmatter(text: str) -> tuple[dict, int]:
    """첫 `---` 블록만 본다. (필드, 본문 시작 오프셋)."""
    if not text.startswith("---"):
        return {}, 0
    end = text.find("\n---", 3)
    if end == -1:
        return {}, 0
    fm = {}
    for line in text[3:end].splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
    return fm, end + len("\n---\n")


def modules_of(fm: dict) -> list[str]:
    """`modules: [a, b]` 를 읽는다. 없으면 빈 목록 — top 전용이다."""
    raw = fm.get("modules", "").strip()
    if not raw:
        return []
    return [m.strip() for m in raw.strip("[]").split(",") if m.strip()]


def module_roots(root: Path) -> set[str]:
    """흡수한 module — `<이름>/documents/module_task.md` 가 있는 곳."""
    return {p.parent.parent.name
            for p in root.glob(f"*/{DOCS}/{MODULE_ENTRY}") if p.is_file()}


def rewrite(body: str, src: Path, dst: Path, root: Path, module: str) -> str:
    """링크를 그 저장소 기준으로 다시 쓰고, 밖이면 «평문으로» 낮춘다."""
    src_dir = posixpath.dirname(src.relative_to(root).as_posix())
    dst_dir = posixpath.dirname(dst.relative_to(root).as_posix())
    prefix = f"{module}/{DOCS}/"

    def repl(m):
        label, tgt, anchor = m.group(1), m.group(2), m.group(3) or ""
        if tgt.startswith(("http", "mailto:", "#")):
            return m.group(0)
        res = posixpath.normpath(posixpath.join(src_dir, tgt))
        inside = f"{module}/{DOCS}/"
        if res.startswith(inside):
            new = posixpath.relpath(res, dst_dir)
            return f"[{label}]({new}{anchor})"
        # 🔴 그 저장소 밖이다 — 링크로 두면 sub 단독에서 깨진다.
        #    지우지 않고 «평문» 으로 낮춘다: 읽는 사람이 경로를 볼 수는 있다.
        return f"{label} (`{res}` — 상위 제품)"

    _ = prefix
    return LINK.sub(repl, body)


def collect(root: Path) -> dict[str, dict[str, dict[str, str]]]:
    """{module: {구간: {파일명: 본문}}} — 쓸 것을 전부 만들어 둔다."""
    base = root / DOCS / TASK_DIR
    out: dict[str, dict[str, dict[str, str]]] = {}
    if not base.is_dir():
        return out
    mods = module_roots(root)
    for sec in sorted(p for p in base.iterdir() if p.is_dir() and SECTION.match(p.name)):
        for src in sorted(sec.glob("entry_*.md")):
            text = src.read_bytes().decode("utf-8")
            fm, at = frontmatter(text)
            for m in modules_of(fm):
                if m not in mods:
                    continue                       # 그런 module 이 없다 — 조용히 넘긴다
                dst = (root / m / DOCS / MODULE_DIR / sec.name / src.name)
                head = (f"---\ntype: completed_entry\n"
                        f"updated: {fm.get('updated', '')}\n"
                        f"status: {fm.get('status', 'reviewed')}\n---\n\n")
                body = rewrite(text[at:], src, dst, root, m)
                out.setdefault(m, {}).setdefault(sec.name, {})[src.name] = (
                    head + BANNER + "\n" + body.lstrip("\n"))
    return out


def index_of(module: str, section: str, names: list[str]) -> str:
    rows = "".join(
        f"| {n.split('_')[1]} | [{n[len('entry_'):-3]}]({section}/{n}) | `{n}` |\n"
        for n in sorted(names, reverse=True))
    return (f"---\ntype: completed\nupdated: {names and names[0].split('_')[1] or ''}\n"
            f"status: reviewed\n---\n\n"
            f"# 완료 이력 — {section.replace('completed_', '').replace('_', '차 ~ ')}차"
            f" · `{module}` 몫\n\n"
            f"| 항목 | 내용 |\n|------|------|\n"
            f"| **진입점** | [`module_task`](../{MODULE_ENTRY}) |\n"
            f"| **성격** | **생성물**이다 — 상위의 항목 파일에서 만들어진다 |\n\n"
            f"{BANNER}\n---\n\n{TABLE_HEAD}{rows}")


def top_sections(root: Path) -> set[str]:
    """top 이 «구간 폴더로» 가진 것 — 생성기가 관리하는 범위다.

    🔴 `want` 로 잡으면 안 된다. 그 module 의 마지막 항목이 지워졌을 때
       구간이 계획에서 사라져 **비워진 폴더를 못 치운다**(실측 시험).
    """
    base = root / DOCS / TASK_DIR
    if not base.is_dir():
        return set()
    return {p.name for p in base.iterdir() if p.is_dir() and SECTION.match(p.name)}


def run(root: Path, apply: bool) -> int:
    want = collect(root)
    owned = top_sections(root)
    stale: list[str] = []
    wrote: list[str] = []

    for module in sorted(module_roots(root)):
        base = root / module / DOCS / MODULE_DIR
        planned: dict[Path, str] = {}
        for section, files in want.get(module, {}).items():
            for name, text in files.items():
                planned[base / section / name] = text
            planned[base / f"{section}.md"] = index_of(module, section, list(files))
        # 🔴 삭제는 «top 이 가진 구간» 안으로만 한다 (2026-08-16).
        #    범위를 안 좁히면 손으로 만든 옛 구간까지 삼킨다 — top 에 항목 파일이
        #    아직 없는 저장소에서는 계획이 비어 «전부» 지워진다(실측).
        #    그렇다고 `want` 로 좁히면 마지막 항목이 지워졌을 때 빈 폴더가 남는다.
        have: set[Path] = set()
        if base.is_dir():
            for sec in owned:
                have |= {p for p in (base / sec).rglob("*.md")}
                idx = base / f"{sec}.md"
                if idx.is_file():
                    have.add(idx)

        for path, text in sorted(planned.items()):
            cur = path.read_bytes() if path.is_file() else None
            if cur == text.encode("utf-8"):
                continue
            rel = path.relative_to(root).as_posix()
            if not apply:
                stale.append(rel)
                continue
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(text.encode("utf-8"))    # 🔴 write_bytes — 줄끝을 안 바꾼다
            wrote.append(rel)

        for path in sorted(have - set(planned)):
            rel = path.relative_to(root).as_posix()
            if not apply:
                stale.append(f"{rel} (지워야 한다)")
                continue
            path.unlink()
            wrote.append(f"{rel} (지웠다)")
        if apply:
            for d in sorted((p for p in base.rglob("*") if p.is_dir()), reverse=True):
                if not any(d.iterdir()):
                    d.rmdir()                         # 빈 폴더 금지 (체계 §1.1)

    if stale:
        for rel in stale:
            print(f"[gen_module_task] 🔴 발췌가 어긋난다: {rel}")
        print("  --check 없이 다시 실행할 것")
        return 1
    if wrote:
        for rel in wrote:
            print(f"[gen_module_task] {rel}")
    else:
        print(f"[gen_module_task] 이미 최신 (module {len(module_roots(root))}개)")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--check", action="store_true", help="갱신 필요 여부만 본다")
    a = ap.parse_args()
    return run(Path(a.root).resolve(), apply=not a.check)


if __name__ == "__main__":
    raise SystemExit(main())
