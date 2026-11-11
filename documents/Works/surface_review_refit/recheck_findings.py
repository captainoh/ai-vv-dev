"""Q-387 re-measure: every Yes verdict in the surface answers log, against the body of that time.

Read-only. Uses only `git log` / `git show` on the workspace repos.
Usage: python -X utf8 recheck_findings.py <answers.jsonl> <workspace_root> [out.tsv]

Body of the time:
  exact  — a commit whose blob gives the logged digest (sha1(text)[:12], text read
           like Path.read_text: universal newlines -> LF).
  approx — no commit matches (the review saw an uncommitted state). The first commit
           after the review time is used; the cited line numbers may be shifted.
Review time: the row's `at`, or for older rows without it the next dated row in the file.
"""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

LOG, WS = sys.argv[1], Path(sys.argv[2])
OUT = sys.argv[3] if len(sys.argv) > 3 else None
BLOCK = re.compile(r"ITEM\s+(\S+)\s*\nJUDGE\s+(\S+)\s*\nLINES\s+([^\n]*)\nWHY\s+([^\n]*)")
HEAD = re.compile(r"^(#{1,6})\s+(.*)")
LABEL = {"통과": "위반", "표시": "위반·후보밖", "오류": "오류"}


def git(repo: Path, *args: str) -> bytes:
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True).stdout


def norm(b: bytes) -> str:
    return b.decode("utf-8", errors="replace").replace("\r\n", "\n").replace("\r", "\n")


def digest(text: str) -> str:
    return hashlib.sha1(text.encode("utf-8")).hexdigest()[:12]


rows = []
for line in open(LOG, encoding="utf-8"):
    try:
        rows.append(json.loads(line))
    except ValueError:
        rows.append(None)

hist_cache: dict = {}


def history(repo: Path, rel: str) -> list[tuple[str, str, str]]:
    key = (str(repo), rel)
    if key not in hist_cache:
        out = []
        for c in git(repo, "log", "--format=%H %cI", "--", rel).decode().splitlines():
            if c.strip():
                sha, when = c.split(" ", 1)
                out.append((sha, when, norm(git(repo, "show", f"{sha}:{rel}"))))
        hist_cache[key] = out          # newest first
    return hist_cache[key]


def section_of(lines: list[str], n: int) -> str:
    for k in range(min(n, len(lines)) - 1, -1, -1):
        m = HEAD.match(lines[k])
        if m:
            return m.group(2)[:50]
    return "-"


out_rows = []
idx = 0
for i, r in enumerate(rows):
    if not r or "verdict" not in r:
        continue
    at = r.get("at") or next((rows[j]["at"] for j in range(i + 1, len(rows))
                              if rows[j] and rows[j].get("at")), "")
    rel = r["source"]
    # a module root logs its own name (`hosting`) — it lives inside another repo
    places = ([(WS / r["repo"], rel)] if (WS / r["repo"]).is_dir() else
              [(WS / host, f"{r['repo']}/{rel}") for host in ("triangle_game", "firebase_proj")] +
              [(WS / "firebase_proj", rel)])
    body, how, hist = None, "none", []
    for repo, path in places:
        h = history(repo, path)
        for sha, when, text in h:
            if digest(text) == r.get("digest"):
                body, how, hist = text, f"exact {repo.name}:{sha[:8]}", h
                break
        if body is not None:
            break
        if not hist and h:
            hist = h
    if body is None:
        later = [(sha, when, text) for sha, when, text in hist if when[:19] >= at[:19]]
        if later:
            sha, when, text = later[-1]          # first commit after the review
            body, how = text, f"approx {sha[:8]}"
    why = {m.group(1): m.group(4).strip() for m in BLOCK.finditer(r.get("answer", ""))}
    for v in r["verdict"]:
        if v["grade"] == "통과" and v["why"] != "Yes":
            continue
        idx += 1
        nums = [int(x) for x in re.findall(r"L(\d+)", v.get("lines", ""))]
        lines = body.split("\n") if body else []
        for n in nums or [0]:
            text = lines[n - 1].strip() if body and 0 < n <= len(lines) else "-"
            out_rows.append([f"F{idx:02d}", at[:16], r["repo"], rel.split("/")[-1], v["item"],
                             LABEL.get(v["grade"], v["grade"]), f"L{n}", how,
                             section_of(lines, n) if body else "-", text[:160],
                             why.get(v["item"], "")[:160]])

cols = ["id", "at", "repo", "file", "item", "screen", "line", "body", "section", "text", "why"]
for o in out_rows:
    print(" | ".join(o))
if OUT:
    with open(OUT, "w", encoding="utf-8", newline="") as fh:
        fh.write("\t".join(cols) + "\n")
        for o in out_rows:
            fh.write("\t".join(x.replace("\t", " ") for x in o) + "\n")
print(f"verdicts {idx} · cited lines {len(out_rows)}")
