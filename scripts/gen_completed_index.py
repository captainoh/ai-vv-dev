#!/usr/bin/env python
"""`Project_Task.md` 의 «완료» 절 생성기 — 구간 파일에서 색인 표를 다시 쓴다.

왜 생성기인가 ([체계 §4.13.2]<!--r263143846134--> · v8.246 · Q-297)
  그 절에 사람이 단 주석은 구간 파일(`Project_Task/completed_*`)의 사실과 겹친다.
  겹친 쪽만 손으로 고치므로 어긋난다 — 2026-10-10 실측(세 저장소)에서
  항목 수 · 기간 · «찼다» · 행 순서가 구간 파일과 달랐다.
  종전의 `검사 D30` 은 «항목 수» 만, 그것도 초기 구간을 빼고 쟀다.

무엇을 읽나
  `documents/Project_Task/completed_<구간>.md` — 같은 이름의 폴더가 있으면 그 안의 `entry_*.md`,
  없으면(옛 단일 파일) 그 파일의 `- **날짜**` 글머리. 항목 «수» 는 그 개수다(차수 번호의 개수가 아니다).

어디에 쓰나
  `documents/Project_Task.md` 의 `## … 완료` 제목 다음 줄부터 다음 `##` 제목이나 `---` 줄 앞까지.
  🔴 그 밖은 사람 몫이라 한 글자도 건드리지 않는다.
  🔴 제목이 없으면 쓰지 않고 알린다 — 사람이 쓰는 파일에 자리를 짐작해 넣지 않는다.

사용
  python scripts/gen_completed_index.py --root <저장소 루트>
  python scripts/gen_completed_index.py --root . --check   # 어긋나면 exit 1
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
import display_language as DL  # noqa: E402
from gen_common import period_of, section_key, section_label, write_generated  # noqa: E402
import struct_words as SW  # noqa: E402 — 병기 · 문서 언어 낱말을 받는 제목(DD-RM-59 · DD-RM-91)

DOCS = "documents"
TASK_FILE = "Project_Task.md"
TASK_DIR = "Project_Task"
MODULE_ENTRY = "module_task.md"
SECTION = re.compile(r"^completed_(\d+)_(\d+|early)$")
DONE_HEAD = re.compile(SW.heading_name_re("section.done", level=2), re.I)   # `## 3. 완료 (Done)` 도 받는다 — 병기 때문에 쓰기를 거부하지 않는다
# 🔴 `\r` 를 받는다 — 작업 트리의 문서가 CRLF 일 수 있다(시험이 그 자리에서 잡았다 · 2026-10-10).
FM_TAG = re.compile(r"^tag: (t\d{12,})\r?$", re.M)
BULLET = re.compile(r"^- \*\*(\d{4}-\d{2}-\d{2})")
ENTRY = re.compile(r"^entry_(\d{4}-\d{2}-\d{2})_")

BANNER = ("> **이 절은 생성물이다** — `gen_completed_index.py` 가 `Project_Task/` 의 구간 파일에서 "
          "다시 쓴다(체계 `v8.246`). 손으로 고치지 않는다.")
TABLE_HEAD = ["| 구간 | 기간 | 항목 | 파일 |", "|---|---|---:|---|"]   # 한국어 꼴 — 쓸 때는 `table_head()` 가 문서 언어로(Q-590)


def table_head() -> list[str]:
    """«완료» 표 머리 두 줄 — 묶인 문서 언어로(DD-RM-91 «다시 찾는 표 머리» · `completed_sections`)."""
    return [SW.table_head("completed_sections"), TABLE_HEAD[1]]
NONE_YET = "**아직 없다** — 마감한 작업이 생기면 `Project_Task/` 에 구간이 서고 이 표가 생긴다."
# 🔴 흡수한 module 의 저장소만 — 상위의 발췌가 같은 이름으로 서면 두 계열이 헷갈린다(결정 E).
RULE_THREE = ("> **완료 구간은 상위와 겹치지 않게 이름 짓는다** — 상위의 발췌가 "
              "`module_task/completed_*` 에 서므로 같은 이름이면 두 계열이 헷갈린다(체계 `v8.166` 운영 규칙 3).")


def _key_of(text: str) -> str:
    """그 구간 파일의 «파일 닻» — 없으면 빈 문자열.

    🔴 열쇠 없이 내면 아무도 못 붙인다 — 손으로 붙이면 다음 생성에 지워진다.
    """
    if not text.startswith("---"):
        return ""
    end = text.find("\n---", 3)
    m = FM_TAG.search(text[3:end] if end != -1 else "")
    return f"<!--r{m.group(1)[1:]}-->" if m else ""


def sections(docs: Path) -> list[tuple[str, int, list[str], str]]:
    """[(구간 이름, 항목 수, 항목 날짜들, 열쇠)]."""
    base = docs / TASK_DIR
    if not base.is_dir():
        return []
    out = []
    for f in sorted(base.glob("completed_*.md")):
        if not SECTION.match(f.stem):
            continue
        text = f.read_bytes().decode("utf-8")
        folder = base / f.stem
        if folder.is_dir():
            names = sorted(p.name for p in folder.glob("entry_*.md"))
            dates = [m.group(1) for n in names if (m := ENTRY.match(n))]
            count = len(names)
        else:                                       # 옛 단일 파일 — 항목이 글머리로 선다
            dates = [m.group(1) for ln in text.splitlines() if (m := BULLET.match(ln))]
            count = len(dates)
        out.append((f.stem, count, dates, _key_of(text)))
    return out


def capacity(section: str) -> int | None:
    """구간 폭 — 초기 구간은 폭이 없다."""
    m = SECTION.match(section)
    return None if m.group(2) == "early" else int(m.group(2)) - int(m.group(1)) + 1


def rows(secs: list[tuple[str, int, list[str], str]]) -> list[str]:
    """권고안 A~F(2026-10-10) — 새것이 위. 가장 높은 번호 구간만 볼드이고, 덜 찼으면 기간을 연다.

    🔴 초기 구간은 볼드도 열린 기간도 받지 않는다 — 나누는 날 닫혔다([초기구간]<!--r555925399849--> · v8.247).
       유일한 구간이어도 같다. 종전에는 «새 항목은 여기» 로 찍었고, 빠진 번호 구간은 `검사 W12` 가 알린다.
    """
    out = []
    for i, (name, count, dates, key) in enumerate(
            sorted(secs, key=lambda s: section_key(s[0]), reverse=True)):
        cap = capacity(name)
        full = cap is not None and count >= cap
        top = i == 0 and cap is not None
        label = f"**{section_label(name)}**" if top else section_label(name)
        out.append(f"| {label} | {period_of(dates, open_end=top and not full)} | "
                   f"{count}{' — 찼다' if full else ''} | [{name}]({TASK_DIR}/{name}.md){key} |")
    return out


def block(secs: list[tuple[str, int, list[str], str]], module: bool) -> list[str]:
    if secs:
        return [BANNER, "", *table_head(), *rows(secs)]
    return [BANNER, "", NONE_YET, *(["", RULE_THREE] if module else [])]


def rewrite(text: str, body: list[str]) -> tuple[str | None, str]:
    """«완료» 절의 몸을 갈아 끼운다 — (새 본문, 못 쓴 이유)."""
    lines = text.splitlines(keepends=True)
    head = next((i for i, ln in enumerate(lines) if DONE_HEAD.match(ln.rstrip("\r\n"))), None)
    if head is None:
        return None, DL.t("gen_completed.no_heading")
    eol = "\r\n" if lines[head].endswith("\r\n") else "\n"   # 🔴 줄끝은 그 파일의 것을 따른다
    if not lines[head].endswith("\n"):
        lines[head] += eol
    end = head + 1
    while end < len(lines) and not (lines[end].startswith("## ")
                                    or lines[end].rstrip("\r\n") == "---"):
        end += 1
    made = [eol] + [ln + eol for ln in body] + ([eol] if end < len(lines) else [])
    return "".join(lines[:head + 1] + made + lines[end:]), ""


def run(root: Path, apply: bool) -> int:
    docs = root / DOCS
    task = docs / TASK_FILE
    if not task.is_file():
        print(DL.t("gen_completed.up_to_date_none"))
        return 0
    rel = task.relative_to(root).as_posix()
    cur = task.read_bytes().decode("utf-8")
    new, why = rewrite(cur, block(sections(docs), (docs / MODULE_ENTRY).is_file()))
    if new is None:
        print(DL.t("gen_completed.not_written", path=rel, why=why))
        print(DL.t("gen_completed.heading_hint"))
        return 1
    if new == cur:
        print(DL.t("gen_completed.up_to_date"))
        return 0
    if not apply:
        print(DL.t("gen_completed.stale", path=rel))
        print(DL.t("gen_common.rerun_without_check"))
        return 1
    write_generated(task, new)                    # 갱신일은 «바뀌었을 때만» 찍힌다
    print(DL.t("gen_completed.written", path=rel))
    return 0


# 🔴 «루트마다» 돈다 — 흡수한 하위 저장소의 `documents/` 도 본다.
#    판정을 **베끼지 않는다** — `check_docs.doc_roots_or_self` 가 정본이다.
def _doc_roots(root: Path) -> list[Path]:
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from check_docs import doc_roots_or_self
        return doc_roots_or_self(root, DOCS)
    except Exception:
        return [root]


def main() -> int:
    DL.bind_from_argv()  # 도움말도 표시 언어로 — 만들기 «전» 에 묶는다(DD-RM-88)
    ap = argparse.ArgumentParser(description=DL.t("gen_completed.help.description"))
    ap.add_argument("--root", default=".")
    ap.add_argument("--check", action="store_true", help=DL.t("gen_completed.help.check"))
    a = ap.parse_args()
    root = Path(a.root).resolve()
    DL.bind(root)
    global DONE_HEAD
    SW.bind_root(root)                                  # 구조 낱말의 문서 언어(DD-RM-91)
    DONE_HEAD = re.compile(SW.heading_name_re("section.done", level=2), re.I)
    codes = [run(r, apply=not a.check) for r in _doc_roots(root)]
    return max(codes) if codes else 0


if __name__ == "__main__":
    raise SystemExit(main())
