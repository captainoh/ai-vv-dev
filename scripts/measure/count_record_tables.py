#!/usr/bin/env python
# 옮겨 옴(2026-11-13 · Q-394): documents/Works/record_table_column/count_record_tables.py — 거기 원본은 그때의 것(박제)으로 둔다. 세는 규칙을 고칠 자리는 여기다.
"""열 방향 「기록 표」의 모수와 «해악» 을 잰다 — `Project_Task` Q-105 의 근거.

두 가지를 잰다.

  (1) 모수 — 「어디」를 **열 머리글**로 둔 표와 그 데이터 행
      `RECORD_ROW` 는 «첫 칸 라벨» 로만 기록 행을 가르므로 이 표를 못 본다.

  (2) 해악 — 그 행의 «별명» 이 실제로 갱신된 적이 있나
      🔴 지금 파일만 보면 알 수 없다. 이미 동기화되어 흔적이 없기 때문이다.
      git 이력에서 «닻 번호는 그대로인데 별명만 바뀐» 줄을 찾는다.

사용
  python count_record_tables.py --root <저장소 루트> [--history]
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))   # scripts/ — 표시 언어 사전
import display_language as DL  # noqa: E402

HDR_KEY = "어디"
TAGREF = re.compile(r"<!--r(\d{12,})-->")
ALIAS = re.compile(r"\[([^\[\]\n]+)\](?:\([^)\n]*\))?<!--r(\d{12,})-->")
SECREF = re.compile(r"§\d")
SEP = set("-:| ")

# 박제 — 그 안의 기록은 «그때의 사실» 이고, 갱신되면 거짓이 된다
FROZEN_TYPE = {"analysis", "decision", "walkthrough", "completed", "completed_entry",
               "changelog", "changelog_index", "changelog_entry", "phase"}


def frontmatter(lines: list[str]) -> dict[str, str]:
    out: dict[str, str] = {}
    if not lines or lines[0].strip() != "---":
        return out
    for l in lines[1:40]:
        if l.strip() == "---":
            break
        if ":" in l:
            k, v = l.split(":", 1)
            out[k.strip()] = v.strip()
    return out


def is_frozen(fm: dict[str, str]) -> bool:
    return fm.get("type", "") in FROZEN_TYPE or fm.get("status", "") == "closed"


def tables(lines: list[str]):
    """(머리글 줄번호, 데이터 줄번호들) — 머리글 셀에 「어디」가 있는 표만."""
    fence = False
    i = 0
    while i < len(lines):
        l = lines[i]
        if l.lstrip().startswith("```"):
            fence = not fence
            i += 1
            continue
        if fence or not l.startswith("|"):
            i += 1
            continue
        cells = [c.strip().strip("*") for c in l.strip().strip("|").split("|")]
        nxt = lines[i + 1] if i + 1 < len(lines) else ""
        if HDR_KEY in cells and nxt.startswith("|") and set(nxt) <= SEP:
            j = i + 2
            body = []
            while j < len(lines) and lines[j].startswith("|"):
                body.append(j)
                j += 1
            yield i, body
            i = j
            continue
        i += 1


def scan(root: Path) -> dict:
    r = {"tables": 0, "live_tables": 0, "rows": 0,
         "rows_tag": 0, "rows_sec_nokey": 0, "files": set()}
    for p in sorted((root / "documents").rglob("*.md")):
        lines = p.read_text(encoding="utf-8").split("\n")
        fm = frontmatter(lines)
        for _, body in tables(lines):
            r["tables"] += 1
            r["files"].add(p.as_posix())
            if not is_frozen(fm):
                r["live_tables"] += 1
            for n in body:
                r["rows"] += 1
                if TAGREF.search(lines[n]):
                    r["rows_tag"] += 1
                elif SECREF.search(lines[n]):
                    r["rows_sec_nokey"] += 1
    return r


def history(root: Path, files: list[str]) -> list[tuple[str, str, str, str]]:
    """닻 번호는 그대로인데 «별명» 만 바뀐 커밋을 찾는다.

    🔴 이것이 이 판정의 급소다 — 지금 파일은 이미 동기화되어 흔적이 없다.
    """
    hits = []
    for f in files:
        try:
            patch = subprocess.run(
                ["git", "log", "-p", "--follow", "--format=%H%x09%s", "--", f],
                cwd=root, capture_output=True, text=True, encoding="utf-8",
                errors="replace").stdout
        except OSError:
            continue
        commit = subj = ""
        old: dict[str, str] = {}
        for line in patch.split("\n"):
            if "\t" in line and re.match(r"^[0-9a-f]{40}\t", line):
                commit, _, subj = line.partition("\t")
                old = {}
                continue
            if line.startswith("-") and not line.startswith("---"):
                for m in ALIAS.finditer(line):
                    old[m.group(2)] = m.group(1)
            elif line.startswith("+") and not line.startswith("+++"):
                for m in ALIAS.finditer(line):
                    was = old.get(m.group(2))
                    if was is not None and was != m.group(1):
                        hits.append((f, commit[:8], f"{was} → {m.group(1)}", subj))
    return hits


def main() -> int:
    DL.bind_from_argv()  # 도움말도 표시 언어로 — 만들기 «전» 에 묶는다(DD-RM-88)
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True, type=Path)
    ap.add_argument("--history", action="store_true", help=DL.t("measure.count_record_tables.help.history"))
    a = ap.parse_args()
    DL.bind(a.root.resolve())

    r = scan(a.root)
    print(DL.t("measure.rt_tables", tables=r["tables"], docs=len(r["files"])))
    print(DL.t("measure.rt_live", count=r["live_tables"]))
    print(DL.t("measure.rt_rows", count=r["rows"]))
    print(DL.t("measure.rt_rows_tag", count=r["rows_tag"]))
    print(DL.t("measure.rt_rows_sec", count=r["rows_sec_nokey"]))

    if a.history:
        print()
        hits = history(a.root, sorted(r["files"]))
        print(DL.t("measure.rt_history", count=len(hits)))
        # 🔴 «커밋별» 로 묶는 것이 판정선이다 — 한 번의 일괄 개명과 «되풀이 갱신» 은 다른 것이다.
        by: dict[str, list] = {}
        for f, c, ch, subj in hits:
            by.setdefault((c, subj), []).append((f, ch))
        print()
        print(DL.t("measure.rt_by_commit", count=len(by)))
        for (c, subj), rows in sorted(by.items(), key=lambda kv: -len(kv[1])):
            print(DL.t("measure.rt_commit_row", commit="%-9s" % c, count="%4d" % len(rows), subject=subj[:60]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
