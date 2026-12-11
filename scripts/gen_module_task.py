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
  🔴 **숨은 열쇠는 «번호 기준» 이다** (v8.249 · Q-301) — 글자의 열쇠를 옮기거나 떼지 않고 **대상의 닻에서** 단다.
     발췌 쪽 색인은 자기 닻을 갖고 다시 써도 지킨다(SR-130). 발췌 항목은 사본이라 닻이 없다
     ([체계 §5.3.1]<!--r813540782699--> 배포본 표 — «사본은 닻이 없고 참조는 있다»).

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
import display_language as DL  # noqa: E402
from gen_common import (period_of, same_ignoring_updated, section_key,  # noqa: E402
                        section_label, write_generated)

DOCS = "documents"
TASK_DIR = "Project_Task"
MODULE_DIR = "module_task"
MODULE_ENTRY = "module_task.md"
# 🔴 `early` 를 빼면 지금 실재하는 «유일한» 구간을 못 본다 (2026-08-16).
#    세 저장소가 아직 초기 구간 안에 있어, 숫자만 받으면 생성기가 한 번도 돌지 않는다 —
#    발췌를 통째로 지워도 «이미 최신» 이라 답했다(실측).
SECTION = re.compile(r"^completed_[0-9]+_(?:[0-9]+|early)$")
LINK = re.compile(r"\[([^\]]*)\]\(([^)\s]+?)(#[^)]*)?\)(<!--r\d{12}-->)?")   # 끝은 숨은 열쇠(있으면)
FM_TAG = re.compile(r"^tag: (t\d{12})\r?$", re.M)
NUM_SEEN = re.compile(r"(?:^tag: t|<!--[tr])(\d{12})", re.M)   # 새로 뽑을 때 피할 번호(닻 · 참조)
TITLE = re.compile(r"^#\s+(.+)$", re.M)
DATED_TITLE = re.compile(r"^\d{4}-\d{2}-\d{2}\s*[—-]\s*")
TABLE_HEAD = "| 날짜 | 항목 |\n|---|---|\n"   # 한국어 꼴 — 쓸 때는 `excerpt_head()` 가 문서 언어로 쓴다(Q-590)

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


def file_tag(path: Path) -> str:
    """그 파일의 닻 번호(숫자만) — 없거나 파일이 없으면 빈 문자열. frontmatter 안만 본다."""
    if not path.is_file():
        return ""
    text = path.read_bytes().decode("utf-8", errors="replace")
    end = text.find("\n---", 3) if text.startswith("---") else -1
    m = FM_TAG.search(text[:end] if end > 0 else "")
    return m.group(1)[1:] if m else ""


class IndexNums:
    """발췌 쪽 색인의 닻 번호 — 있으면 «그대로» · 없으면 새로 뽑는다 (SR-130 · v8.249).

    🔴 번호의 주인은 이 생성기 하나다 — `--plant-anchors` 는 `module_task/` 를 건너뛴다.
       다시 쓸 때마다 새로 뽑으면 그것을 가리키던 참조가 죽고 `check_all` 9단계가 늘 운다.
    """

    def __init__(self, root: Path):
        self.root = root
        self.memo: dict[tuple[str, str], str] = {}
        self.seen: set[str] | None = None

    def get(self, module: str, section: str) -> str:
        key = (module, section)
        if key not in self.memo:
            path = self.root / module / DOCS / MODULE_DIR / f"{section}.md"
            self.memo[key] = file_tag(path) or self._mint()
        return self.memo[key]

    def _mint(self) -> str:
        import secrets
        if self.seen is None:                      # 처음 뽑을 때만 훑는다 — 대개는 이미 있다
            self.seen = {m.group(1) for f in self.root.rglob("*.md")
                         for m in NUM_SEEN.finditer(f.read_bytes().decode("utf-8", errors="replace"))}
        while True:
            num = str(secrets.randbelow(9 * 10 ** 11) + 10 ** 11)
            if num not in self.seen and num not in self.memo.values():
                self.seen.add(num)
                return num


def _key(num: str) -> str:
    return f"<!--r{num}-->" if num else ""


def _inside_key(target: Path, key: str) -> str:
    """안쪽 링크의 열쇠 — 원본의 번호가 대상 «안» 의 닻이면 그대로, 아니면 대상의 파일 닻.

    🔴 상위 원본은 루트 간 링크에 번호를 못 단다(열쇠 전환이 자기 루트의 닻만 본다) —
       실측: `triangle_game` 초기 구간에서 backend 로 가는 «경위» 9 개가 번호 없이 왔다.
       대상이 그 module 저장소 안에 있으니 여기서 그 닻을 읽어 단다.
    """
    num = key[5:-3] if key else ""
    if num and target.is_file():
        text = target.read_bytes().decode("utf-8", errors="replace")
        if f"tag: t{num}" in text or f"<!--t{num}-->" in text:
            return key
    return _key(file_tag(target)) or key


def rewrite(body: str, src: Path, dst: Path, root: Path, module: str,
            twin_num: str = "") -> str:
    """링크를 그 저장소 기준으로 다시 쓰고, 밖이면 «평문으로» 낮춘다 — 열쇠는 대상에서 단다."""
    src_dir = posixpath.dirname(src.relative_to(root).as_posix())
    dst_dir = posixpath.dirname(dst.relative_to(root).as_posix())
    prefix = f"{module}/{DOCS}/"

    # 🔴 «구간 색인» 은 양쪽에 짝이 있다 — 상위의 것을 가리키는 링크를 그대로 강등하면
    #    항목 파일마다 있는 「구간」 줄이 전부 평문이 되어, 발췌본 안에서 위로 올라갈 길이 없다.
    #    항목 파일은 짝이 없을 수 있어(발췌 대상이 아니면) 색인 «하나만» 옮긴다.
    section = src.parent.name
    twin = {f"{DOCS}/{TASK_DIR}/{section}.md": f"{module}/{DOCS}/{MODULE_DIR}/{section}.md"}

    def repl(m):
        label, tgt, anchor, key = m.group(1), m.group(2), m.group(3) or "", m.group(4) or ""
        if tgt.startswith(("http", "mailto:", "#")):
            return m.group(0)
        res = posixpath.normpath(posixpath.join(src_dir, tgt))
        # 🔴 짝으로 바꾸면 열쇠도 «짝의 것» 이다 (v8.249) — 상위 색인의 번호를 두면 경로와 번호가
        #    다른 파일을 가리키고, 떼면(v8.248) 사본이 참조를 잃는다(배포본 표 «참조는 있다»).
        if res in twin:
            new = posixpath.relpath(twin[res], dst_dir)
            return f"[{label}]({new}{anchor}){_key(twin_num)}"
        inside = f"{module}/{DOCS}/"
        if res.startswith(inside):
            new = posixpath.relpath(res, dst_dir)
            return f"[{label}]({new}{anchor}){_inside_key(root / res, key)}"
        # 🔴 그 저장소 밖이다 — 링크로 두면 sub 단독에서 깨진다.
        #    지우지 않고 «평문» 으로 낮춘다: 읽는 사람이 경로를 볼 수는 있다.
        #    원본의 번호는 «남긴다» (v8.249) — 그 루트에서 푸는 것은 Q-301 2단계(형제 루트 층)다.
        return f"{label} (`{res}` — 상위 제품){key}"

    _ = prefix
    return LINK.sub(repl, body)


def collect(root: Path, nums: IndexNums | None = None) -> dict[str, dict[str, dict[str, str]]]:
    """{module: {구간: {파일명: 본문}}} — 쓸 것을 전부 만들어 둔다.

    🔴 발췌 항목의 frontmatter 에 `tag:` 를 «넣지 않는다» — 사본이다(배포본 표).
    """
    nums = nums or IndexNums(root)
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
                body = rewrite(text[at:], src, dst, root, m, nums.get(m, sec.name))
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
import struct_words as SW  # noqa: E402 — 구조 낱말은 표에서 고른다(DD-RM-91)
DONE_HEAD = re.compile(SW.heading_name_re("section.done", level=2), re.I)
DONE_COLS = SW.table_head_cells("completed_sections", SW.BASE_LANGUAGE)   # 한국어 꼴


def excerpt_head() -> str:
    """발췌 색인의 표 머리 두 줄 — 묶인 문서 언어로(DD-RM-91 «생성기가 쓰기만 하는 낱말» · Q-590)."""
    return SW.table_head("module_excerpt") + "\n|---|---|\n"


def done_cols_accepted() -> list[list[str]]:
    """진입점 «완료» 표 머리로 받는 꼴 — 문서 언어 꼴 먼저, 그다음 한국어 꼴(DD-RM-91 «다시 찾는 표 머리»)."""
    forms = [SW.table_head_cells("completed_sections"), DONE_COLS]
    return [f for i, f in enumerate(forms) if f not in forms[:i]]
ROW_SECTION = re.compile(rf"\]\((?:\./)?{MODULE_DIR}/(completed_[0-9]+_(?:[0-9]+|early))\.md\)")


def entry_row(section: str, files: dict[str, str], num: str = "") -> str:
    """기간은 그 module 몫의 첫 날짜 ~ 마지막 날짜 — top 구간의 기간이 아니다(Q-295 결정 A).

    구간 이름 · 기간 꼴은 `gen_common` 이 top 색인과 함께 갖는다(v8.246).
    열쇠는 발췌 쪽 색인의 닻이다(v8.249).
    """
    dates = [n.split("_")[1] for n in files]
    return (f"| **{section_label(section)}** | {period_of(dates)} | {len(files)} | "
            f"[{section}]({MODULE_DIR}/{section}.md){_key(num)} |")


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
        return None, DL.t("gen_module_task.no_done_section")
    i = head + 1
    while i < len(lines) and not lines[i].startswith("|"):
        if lines[i].startswith("#"):
            return None, DL.t("gen_module_task.no_done_table")
        i += 1
    start = i
    while i < len(lines) and lines[i].startswith("|"):
        i += 1
    block = lines[start:i]
    cols = [c.strip() for c in block[0].strip().strip("|").split("|")] if block else []
    if len(block) < 2 or cols not in done_cols_accepted():
        return None, DL.t("gen_module_task.bad_done_head", cols=" | ".join(done_cols_accepted()[0]))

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


def index_of(module: str, section: str, files: dict[str, str],
             num: str = "", head_num: str = "") -> str:
    """발췌 쪽 색인 — 머리의 구조 낱말은 문서 언어 표의 첫째로 쓴다(DD-RM-91)."""
    return SW.localize(_index_of(module, section, files, num, head_num))


def _index_of(module: str, section: str, files: dict[str, str],
             num: str = "", head_num: str = "") -> str:
    """발췌 쪽 색인 — 원본이 없는 생성물이라 «자기 닻» 을 갖는다(v8.249). 항목 행에는 열쇠가 없다(사본).

    🔴 짝 폴더 `<구간>/` 의 진입점이라 선언을 단다(v8.278 · Q-338) — 없으면 구간마다 `검사 D40` 이 운다.
    """
    names = sorted(files, reverse=True)
    rows = "".join(
        f"| {n.split('_')[1]} | [{label_of(files[n], n)}]({section}/{n}) |\n"
        for n in names)
    return (f"---\ntype: completed\n"
            f"updated: {max((n.split('_')[1] for n in names), default='')}\n"
            f"status: reviewed\nentrypoint: directory\n"
            + (f"tag: t{num}\n" if num else "") + "---\n\n"
            f"# 완료 이력 — {section_title(section)} · `{module}` 몫\n\n"
            # 🔴 머리글 표 «선언» — `검사 D44` 가 오류로 잰다. 이 산출물의 `type` 은
            #    `completed` 라 «손으로 쓰는» 완료 항목과 같아
            #    `_is_generated()` 의 면제를 못 받는다 — 찍는 쪽이 넣는 것이 맞다.
            f"<!--tag:head_table-->\n"
            f"| 항목 | 내용 |\n|------|------|\n"
            f"| **진입점** | [`module_task`](../{MODULE_ENTRY}){_key(head_num)} |\n"
            f"| **성격** | **생성물**이다 — 상위의 항목 파일에서 만들어진다 |\n\n"
            f"{BANNER}\n---\n\n{excerpt_head()}{rows}")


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
    nums = IndexNums(root)                         # 🔴 한 실행 안에서 항목 · 색인 · 진입점이 같은 번호를 쓴다
    want = collect(root, nums)
    owned = top_sections(root)
    stale: list[str] = []
    wrote: list[str] = []
    broken: list[str] = []

    for module in sorted(module_roots(root)):
        base = root / module / DOCS / MODULE_DIR
        planned: dict[Path, str] = {}
        head_num = file_tag(root / module / DOCS / MODULE_ENTRY)
        for section, files in want.get(module, {}).items():
            for name, text in files.items():
                planned[base / section / name] = text
            planned[base / f"{section}.md"] = index_of(module, section, files,
                                                       nums.get(module, section), head_num)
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
                stale.append(DL.t("gen_module_task.must_delete", path=rel))
                continue
            path.unlink()
            wrote.append(DL.t("gen_module_task.deleted", path=rel))
        if apply:
            for d in sorted((p for p in base.rglob("*") if p.is_dir()), reverse=True):
                if not any(d.iterdir()):
                    d.rmdir()                         # 빈 폴더 금지 ([체계 §2.1]<!--r675127520621-->)

        # 진입점의 «완료» 표 (체계 v8.245) — top 이 구간 폴더를 가질 때만 생성기 몫이 있다.
        if owned:
            point = root / module / DOCS / MODULE_ENTRY
            rel = point.relative_to(root).as_posix()
            cur = point.read_bytes().decode("utf-8")
            rows = {sec: entry_row(sec, files, nums.get(module, sec))
                    for sec, files in want.get(module, {}).items()}
            new, why = entry_table(cur, rows, owned)
            if new is None:
                broken.append(f"{rel} — {why}")      # 🔴 쓰지 않는다(결정 B)
            elif new != cur:
                if not apply:
                    stale.append(DL.t("gen_module_task.done_table", path=rel))
                else:
                    write_generated(point, new)       # 갱신일은 «바뀌었을 때만» 찍힌다
                    wrote.append(DL.t("gen_module_task.done_table", path=rel))

    for b in broken:
        print(DL.t("gen_module_task.no_entry_table", item=b))
    if broken:
        print(DL.t("gen_module_task.table_hint"))
    if stale:
        for rel in stale:
            print(DL.t("gen_module_task.stale", path=rel))
        print(DL.t("gen_common.rerun_without_check"))
        return 1
    if wrote:
        for rel in wrote:
            print(f"[gen_module_task] {rel}")
    elif not broken:
        print(DL.t("gen_module_task.up_to_date", count=len(module_roots(root))))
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
    DL.bind_from_argv()  # 도움말도 표시 언어로 — 만들기 «전» 에 묶는다(DD-RM-88)
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--check", action="store_true", help=DL.t("gen_module_task.help.check"))
    a = ap.parse_args()
    root = Path(a.root).resolve()
    DL.bind(root)
    global DONE_HEAD
    SW.bind_root(root)                                  # 구조 낱말의 문서 언어(DD-RM-91)
    DONE_HEAD = re.compile(SW.heading_name_re("section.done", level=2), re.I)
    # 🔴 루트마다 돈다 — 발췌본은 «그 module 것» 이다(체계 §4.14.2)
    codes = [run(r, apply=not a.check) for r in _doc_roots(root)]
    return max(codes) if codes else 0


if __name__ == "__main__":
    raise SystemExit(main())
