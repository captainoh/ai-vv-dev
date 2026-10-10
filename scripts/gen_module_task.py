#!/usr/bin/env python
"""`module_task` 발췌 생성기 — top 의 완료 항목을 흡수한 module 로 옮긴다.

왜 생성기인가
  종전에는 **사람이 옮겨 적고** 검사 `D7` 이 뒤늦게 짚었다(실측 누락 4건).
  옮기는 일 자체를 기계가 하면 «빠뜨렸나» 를 물을 필요가 없다(체계 §4.14.2 · v8.63).

  🔴 **copy 가 아니다.** 단순 복사로는 셋을 못 한다 —
     (1) 링크가 top 을 가리켜 깨진다 (2) 사라진 항목이 남는다 (3) 어긋남을 못 잡는다.

무엇을 읽나
  `documents/Project_Task/completed_<구간>/entry_*.md` 의 frontmatter `modules:`.
  🔴 **`modules:` 가 없으면 top 전용**이라 옮기지 않는다 — 걸치면 여럿을 적는다.

어디에 쓰나
  `<module>/documents/module_task/completed_<구간>/entry_*.md`
  구간 색인 `…/module_task/completed_<구간>.md` 는 **폴더 옆**에 선다([체계 §4.13.2]<!--r263143846134-->).
  진입점 `<module>/documents/module_task.md` 는 **`## 완료` 표의 행만** 쓴다(체계 v8.245) —
  나머지는 사람 몫이다. 표를 못 찾으면 쓰지 않고 알린다.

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
from gen_common import same_ignoring_updated, write_generated  # noqa: E402

DOCS = "documents"
TASK_DIR = "Project_Task"
MODULE_DIR = "module_task"
MODULE_ENTRY = "module_task.md"
# 🔴 `early` 를 빼면 지금 실재하는 «유일한» 구간을 못 본다 (2026-08-16).
#    세 저장소가 아직 초기 구간 안에 있어, 숫자만 받으면 생성기가 한 번도 돌지 않는다 —
#    발췌를 통째로 지워도 «이미 최신» 이라 답했다(실측).
SECTION = re.compile(r"^completed_[0-9]+_(?:[0-9]+|early)$")
LINK = re.compile(r"\[([^\]]*)\]\(([^)\s]+?)(#[^)]*)?\)")
TITLE = re.compile(r"^#\s+(.+)$", re.M)
DATED_TITLE = re.compile(r"^\d{4}-\d{2}-\d{2}\s*[—-]\s*")
TABLE_HEAD = "| 날짜 | 항목 |\n|---|---|\n"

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

    # 🔴 «구간 색인» 은 양쪽에 짝이 있다 — 상위의 것을 가리키는 링크를 그대로 강등하면
    #    항목 파일마다 있는 「구간」 줄이 전부 평문이 되어, 발췌본 안에서 위로 올라갈 길이 없다.
    #    항목 파일은 짝이 없을 수 있어(발췌 대상이 아니면) 색인 «하나만» 옮긴다.
    section = src.parent.name
    twin = {f"{DOCS}/{TASK_DIR}/{section}.md": f"{module}/{DOCS}/{MODULE_DIR}/{section}.md"}

    def repl(m):
        label, tgt, anchor = m.group(1), m.group(2), m.group(3) or ""
        if tgt.startswith(("http", "mailto:", "#")):
            return m.group(0)
        res = posixpath.normpath(posixpath.join(src_dir, tgt))
        res = twin.get(res, res)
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


def label_of(text: str, name: str) -> str:
    """색인에 쓸 이름 — 항목 파일의 제목을 그대로 쓴다.

    🔴 파일명(`entry_2026-07-20_quizzes_table`)을 라벨로 쓰면 **읽을 수 없다.**
       날짜는 옆 칸이 이미 갖고 있으므로 제목 앞의 날짜는 떼어 낸다.
    """
    m = TITLE.search(text)
    if not m:
        return name[len("entry_"):-3]
    return DATED_TITLE.sub("", m.group(1).strip()).strip()


def section_title(section: str) -> str:
    """`completed_151_180` → `151차 ~ 180차` · `completed_000_early` → `초기 구간`."""
    body = section.replace("completed_", "")
    if body.endswith("_early"):
        return "초기 구간"
    return f"{body.replace('_', '차 ~ ')}차"


# 진입점 `module_task.md` 의 «완료» 표 — 행만 생성기가 쓴다 (체계 §4.14.2 · v8.245 · Q-295).
#   🔴 종전에는 진입점 전체가 «사람 몫» 이라 표가 멈췄다 — 고칠 절차도 재는 검사도 없었다
#      (`triangle_game` 실측 2026-10-10: 표 «2건» · 구간 폴더 24건).
DONE_HEAD = re.compile(r"^##\s+완료\s*$")
DONE_COLS = ["구간", "기간", "항목", "파일"]
ROW_SECTION = re.compile(rf"\]\((?:\./)?{MODULE_DIR}/(completed_[0-9]+_(?:[0-9]+|early))\.md\)")


def section_label(section: str) -> str:
    """`completed_151_180` → `151~180차` · `completed_000_early` → `초기` — top 색인의 꼴."""
    body = section.replace("completed_", "")
    if body.endswith("_early"):
        return "초기"
    a, b = body.split("_")
    return f"{int(a)}~{int(b)}차"


def section_key(section: str) -> int:
    """정렬 열쇠 — 새것이 위로 가게 큰 값을 준다. 초기 구간이 맨 아래다."""
    body = section.replace("completed_", "")
    return -1 if body.endswith("_early") else int(body.split("_")[0])


def period_of(dates: list[str]) -> str:
    """그 module 몫의 첫 날짜 ~ 마지막 날짜 — top 구간의 기간이 아니다(Q-295 결정 A).

    같은 해면 끝을 `MM-DD` 로 줄인다 — top 색인과 같은 꼴이다.
    """
    first, last = min(dates), max(dates)
    if first == last:
        return first
    return f"{first} ~ {last[5:] if first[:4] == last[:4] else last}"


def entry_row(section: str, files: dict[str, str]) -> str:
    dates = [n.split("_")[1] for n in files]
    return (f"| **{section_label(section)}** | {period_of(dates)} | {len(files)} | "
            f"[{section}]({MODULE_DIR}/{section}.md) |")


def entry_table(text: str, rows: dict[str, str],
                owned: set[str]) -> tuple[str | None, str]:
    """진입점의 «완료» 표에서 행만 갈아 끼운다 — (새 본문, 못 쓴 이유).

    🔴 표를 못 찾으면 «쓰지 않고» 이유를 돌려준다(Q-295 결정 B) — 사람이 쓰는 파일에
       자리를 짐작해 넣지 않는다.
    🔴 다시 쓰는 행은 top 이 구간 폴더로 가진 구간(`owned`)뿐이다 — 지우는 범위와 같은 자다.
       손으로 만든 옛 구간의 행과 구간을 못 읽는 행은 남긴다.
    """
    lines = text.splitlines(keepends=True)
    head = next((i for i, ln in enumerate(lines)
                 if DONE_HEAD.match(ln.rstrip("\r\n"))), None)
    if head is None:
        return None, "`## 완료` 절이 없다"
    i = head + 1
    while i < len(lines) and not lines[i].startswith("|"):
        if lines[i].startswith("#"):
            return None, "`## 완료` 절에 표가 없다"
        i += 1
    start = i
    while i < len(lines) and lines[i].startswith("|"):
        i += 1
    block = lines[start:i]
    cols = [c.strip() for c in block[0].strip().strip("|").split("|")] if block else []
    if len(block) < 2 or cols != DONE_COLS:
        return None, f"`## 완료` 표의 머리가 `| {' | '.join(DONE_COLS)} |` 가 아니다"

    eol = "\r\n" if block[0].endswith("\r\n") else "\n"   # 🔴 줄끝은 그 파일의 것을 따른다
    kept: list[tuple[str, str]] = []
    loose: list[str] = []
    for row in block[2:]:
        m = ROW_SECTION.search(row)
        if m and m.group(1) in owned:
            continue                                       # 생성기 몫 — 다시 만든다
        if m:
            kept.append((m.group(1), row.rstrip("\r\n")))
        else:
            loose.append(row.rstrip("\r\n"))               # 구간을 못 읽는 행 — 맨 아래에 둔다
    ordered = sorted([*rows.items(), *kept], key=lambda p: section_key(p[0]), reverse=True)
    body = [row + eol for row in [r for _, r in ordered] + loose]
    return "".join(lines[:start + 2] + body + lines[i:]), ""


def index_of(module: str, section: str, files: dict[str, str]) -> str:
    names = sorted(files, reverse=True)
    rows = "".join(
        f"| {n.split('_')[1]} | [{label_of(files[n], n)}]({section}/{n}) |\n"
        for n in names)
    return (f"---\ntype: completed\n"
            f"updated: {max((n.split('_')[1] for n in names), default='')}\n"
            f"status: reviewed\n---\n\n"
            f"# 완료 이력 — {section_title(section)} · `{module}` 몫\n\n"
            # 🔴 머리글 표 «선언» — `검사 D44` 가 오류로 잰다. 이 산출물의 `type` 은
            #    `completed` 라 «손으로 쓰는» 완료 항목과 같아
            #    `_is_generated()` 의 면제를 못 받는다 — 찍는 쪽이 넣는 것이 맞다.
            f"<!--tag:head_table-->\n"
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
    broken: list[str] = []

    for module in sorted(module_roots(root)):
        base = root / module / DOCS / MODULE_DIR
        planned: dict[Path, str] = {}
        for section, files in want.get(module, {}).items():
            for name, text in files.items():
                planned[base / section / name] = text
            planned[base / f"{section}.md"] = index_of(module, section, files)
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
            # 🔴 갱신일을 빼고 본다 — 매 실행 날짜를 찍으면 멱등이 깨진다(DD-DS-28)
            if cur is not None and same_ignoring_updated(cur.decode("utf-8"), text):
                continue
            rel = path.relative_to(root).as_posix()
            if not apply:
                stale.append(rel)
                continue
            path.parent.mkdir(parents=True, exist_ok=True)
            write_generated(path, text)    # 🔴 줄끝을 안 바꾸고 갱신일을 함께 쓴다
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
                    d.rmdir()                         # 빈 폴더 금지 ([체계 §2.1]<!--r675127520621-->)

        # 진입점의 «완료» 표 (체계 v8.245) — top 이 구간 폴더를 가질 때만 생성기 몫이 있다.
        if owned:
            point = root / module / DOCS / MODULE_ENTRY
            rel = point.relative_to(root).as_posix()
            cur = point.read_bytes().decode("utf-8")
            rows = {sec: entry_row(sec, files) for sec, files in want.get(module, {}).items()}
            new, why = entry_table(cur, rows, owned)
            if new is None:
                broken.append(f"{rel} — {why}")      # 🔴 쓰지 않는다(결정 B)
            elif new != cur:
                if not apply:
                    stale.append(f"{rel} («완료» 표)")
                else:
                    write_generated(point, new)       # 갱신일은 «바뀌었을 때만» 찍힌다
                    wrote.append(f"{rel} («완료» 표)")

    for b in broken:
        print(f"[gen_module_task] 🔴 진입점 표를 못 찾아 쓰지 않았다: {b}")
    if broken:
        print("  `## 완료` 아래에 `| 구간 | 기간 | 항목 | 파일 |` 표를 둔다(체계 §4.14.2)")
    if stale:
        for rel in stale:
            print(f"[gen_module_task] 🔴 발췌가 어긋난다: {rel}")
        print("  --check 없이 다시 실행할 것")
        return 1
    if wrote:
        for rel in wrote:
            print(f"[gen_module_task] {rel}")
    elif not broken:
        print(f"[gen_module_task] 이미 최신 (module {len(module_roots(root))}개)")
    return 1 if broken else 0


# 🔴 «루트마다» 돈다 (Q-125 · 2026-08-27) — 흡수한 하위 저장소의 `documents/` 도 본다.
#    판정을 **베끼지 않는다** — `check_docs.doc_roots_or_self` 가 정본이다.
#    사본을 두면 도구마다 «다른 루트 집합» 을 보게 된다.
def _doc_roots(root: Path) -> list[Path]:
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from check_docs import doc_roots_or_self
        return doc_roots_or_self(root, DOCS)
    except Exception:
        return [root]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--check", action="store_true", help="갱신 필요 여부만 본다")
    a = ap.parse_args()
    root = Path(a.root).resolve()
    # 🔴 루트마다 돈다 — 발췌본은 «그 module 것» 이다(체계 §4.14.2)
    codes = [run(r, apply=not a.check) for r in _doc_roots(root)]
    return max(codes) if codes else 0


if __name__ == "__main__":
    raise SystemExit(main())
