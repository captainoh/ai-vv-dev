"""Q-599 candidate 1: was each judged review a «format-only» change?

Read-only. Uses only `git log` / `git show` on the workspace repos.
Usage: python -X utf8 format_only.py --window <window.jsonl> --workspace <root> [--recheck <tsv>]

Body that was reviewed: the commit whose blob gives the logged digest (exact), otherwise the
first commit after the review (approx) — the same rule as surface_review_refit/recheck_findings.py.
Previous state: the file in the commit right before that body's commit (git, not the review cache).
Format-only: the word sequences are equal after table pipes, emphasis marks (* _ `), and
whitespace are dropped and table rule cells (---, :--:) are ignored. No previous commit -> not.
--loose is a post-hoc variant, not the planned definition (see the Q-599 analysis, 4.4).
"""
import argparse
import collections
import csv
import hashlib
import json
import re
import subprocess
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("--window", required=True)
ap.add_argument("--workspace", required=True)
ap.add_argument("--recheck")
ap.add_argument("--loose", action="store_true",
                help="post-hoc only (not the planned definition): also drop the frontmatter, "
                     "the «## 변경이력» section and quote markers before comparing")
a = ap.parse_args()
WS = Path(a.workspace)


def git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True).stdout


def norm(b):
    return b.decode("utf-8", errors="replace").replace("\r\n", "\n").replace("\r", "\n")


def digest(text):
    return hashlib.sha1(text.encode("utf-8")).hexdigest()[:12]


CHANGELOG = re.compile(r"^## 변경이력.*?(?=^## |\Z)", re.M | re.S)


def words(text):
    if a.loose:
        text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)   # frontmatter (updated: …)
        text = CHANGELOG.sub("", text)                              # the changelog section
        text = text.replace(">", " ")                               # quote markers
    return [w for w in re.sub(r"[|*_`]", " ", text).split() if not re.fullmatch(r":?-{3,}:?", w)]


hist_cache = {}


def history(repo, rel):
    key = (str(repo), rel)
    if key not in hist_cache:
        out = []
        for c in git(repo, "log", "--format=%H %cI", "--", rel).decode().splitlines():
            if c.strip():
                sha, when = c.split(" ", 1)
                out.append((sha, when, norm(git(repo, "show", f"{sha}:{rel}"))))
        hist_cache[key] = out            # newest first
    return hist_cache[key]


def places(r):
    rel = r["source"]
    if (WS / r["repo"]).is_dir():
        return [(WS / r["repo"], rel)]
    return [(WS / h, f"{r['repo']}/{rel}") for h in ("triangle_game", "firebase_proj")] + [(WS / "firebase_proj", rel)]


rows = [json.loads(l) for l in open(a.window, encoding="utf-8")]
result = collections.Counter()
by_repo = collections.defaultdict(collections.Counter)
fmt_rows = []
for r in rows:
    if "verdict" not in r:
        continue
    found = None
    for repo, rel in places(r):
        h = history(repo, rel)
        for k, (sha, when, text) in enumerate(h):
            if digest(text) == r.get("digest"):
                found = ("exact", h, k)
                break
        if found:
            break
        later = [k for k, (sha, when, text) in enumerate(h) if when[:19] >= r["at"][:19]]
        if later and not found:
            found = ("approx", h, later[-1])
    if not found:
        cls = "unknown"
    else:
        how, h, k = found
        if k + 1 >= len(h):
            cls = f"{how}:new_file"
        else:
            same = words(h[k][2]) == words(h[k + 1][2])
            cls = f"{how}:{'format_only' if same else 'content'}"
    result[cls] += 1
    by_repo[r["repo"]][cls] += 1
    if cls.endswith("format_only"):
        fmt_rows.append((r["at"], r["repo"], r["source"]))

total = sum(result.values())
print(f"judged rows {total}")
for k, v in sorted(result.items()):
    print(f"{k}\t{v}")
fo = sum(v for k, v in result.items() if k.endswith("format_only"))
print(f"format_only {fo} / {total} = {fo / total:.1%}" if total else "no rows")
print("\n## by repo")
for repo, c in sorted(by_repo.items()):
    print(repo, dict(c))

if a.recheck:
    print("\n## findings on format-only reviews (from the recheck tsv)")
    keys = {(at[:16], repo, src.split("/")[-1]) for at, repo, src in fmt_rows}
    with open(a.recheck, encoding="utf-8") as fh:
        hits = sorted({o["id"] for o in csv.DictReader(fh, delimiter="\t")
                       if (o["at"], o["repo"], o["file"]) in keys})
    print(f"verdicts on format-only reviews: {len(hits)} {' '.join(hits)}")
