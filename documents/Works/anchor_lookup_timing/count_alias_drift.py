#!/usr/bin/env python
"""«닻 그대로 · 별명만 바뀐» 자리를 저장소 «전체» 이력에서 센다 — Q-131 의 근거.

세는 규칙
  (1) 별명 참조 `[별명](경로)?<!--r번호-->` 를 한 줄에서 뽑는다.
  (2) 한 커밋의 «같은 파일» 안에서 «같은 번호» 의 별명이 - 와 + 로 갈리면 «바뀐 것» 이다.
  (3) 범위는 별명 표기가 태어난 커밋부터다 — 그 앞에는 바뀔 별명이 없다.

🔴 이 계측이 답하는 것은 «오배정이 이력에 남았나» 이지 «지금 있나» 가 아니다.
  `--sync-refs` 가 매번 맞춰 놓으므로 «현재 상태로는 언제나 0» 이다.

🔴 커밋별로 묶는 것이 판정선이다 — 한 번의 «일괄 개명» 과 «되풀이 갱신» 은 다른 것이다.
  일괄 개명은 사람이 뜻을 갖고 한 것이고, 흩어진 변경이라야 «조용한 드리프트» 다.

사용
  python count_alias_drift.py --root <저장소> [--since <커밋>]
"""
from __future__ import annotations

import argparse
import re
import subprocess
from pathlib import Path

ALIAS = re.compile(r"\[([^\[\]\n]+)\](?:\([^)\n]*\))?<!--r(\d{12,})-->")
BIRTH = "c49ce2aa"          # 별명 표기가 태어난 커밋 (v8.107 · 2026-08-21)


def scan(root: Path, since: str) -> tuple[int, dict]:
    patch = subprocess.run(
        ["git", "log", "-p", "--format=%H%x09%s", f"{since}..HEAD", "--", "*.md"],
        cwd=root, capture_output=True, text=True, encoding="utf-8",
        errors="replace").stdout
    commits = subprocess.run(
        ["git", "rev-list", "--count", f"{since}..HEAD"],
        cwd=root, capture_output=True, text=True).stdout.strip()

    by: dict[tuple[str, str], list[tuple[str, str]]] = {}
    commit = subj = rel = ""
    old: dict[str, str] = {}
    for line in patch.split("\n"):
        if re.match(r"^[0-9a-f]{40}\t", line):
            commit, _, subj = line.partition("\t")
            old = {}
            continue
        if line.startswith("+++ b/"):
            rel = line[6:]
            old = {}
            continue
        if line.startswith("-") and not line.startswith("---"):
            for m in ALIAS.finditer(line):
                old[m.group(2)] = m.group(1)
        elif line.startswith("+") and not line.startswith("+++"):
            for m in ALIAS.finditer(line):
                was = old.get(m.group(2))
                if was is not None and was != m.group(1):
                    by.setdefault((commit[:8], subj), []).append(
                        (rel, f"{was} → {m.group(1)}"))
    return int(commits or 0), by


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True, type=Path)
    ap.add_argument("--since", default=BIRTH)
    a = ap.parse_args()

    n, by = scan(a.root, a.since)
    total = sum(len(v) for v in by.values())
    print("범위 %s..HEAD — 커밋 %d" % (a.since, n))
    print("«닻 그대로 · 별명만 바뀐» 자리 %d · 커밋 %d" % (total, len(by)))
    print()
    for (c, subj), rows in sorted(by.items(), key=lambda kv: -len(kv[1])):
        print("  %-9s %4d건  %s" % (c, len(rows), subj[:66]))
        if len(rows) <= 3:
            for rel, ch in rows:
                print("              · %s  %s" % (rel.replace("documents/", ""), ch))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
