"""Q-599: cost tally of the surface review window — quota waits, skips, repeated findings.

Read-only. Input is the window copy from extract_window.py and, optionally, the tsv that
surface_review_refit/recheck_findings.py wrote for the same copy.
Usage: python -X utf8 tally_cost.py --window <window.jsonl> [--recheck <recheck.tsv> [--workspace <root>]]

Quota wait: every «몫 소진» failure row carries the reset time «초기화 HH:MM». Its interval is
[at, reset] (reset on the next day when it is earlier than `at`). Intervals are merged per day
and the union length is the wait — the time the reviewer could not be called at all.
"""
import argparse
import collections
import csv
import json
import re
from datetime import datetime, timedelta

ap = argparse.ArgumentParser()
ap.add_argument("--window", required=True)
ap.add_argument("--recheck")
ap.add_argument("--workspace", help="with --recheck: check whether each cited line is still at HEAD")
a = ap.parse_args()

rows = [json.loads(l) for l in open(a.window, encoding="utf-8")]
RESET = re.compile(r"초기화 (\d\d):(\d\d)")


def kind(r):
    return "verdict" if "verdict" in r else "failure" if "failure" in r else "skipped" if "skipped" in r else "other"


# 1. rows by repo and day
print("## rows by repo")
by_repo = collections.defaultdict(collections.Counter)
for r in rows:
    c = by_repo[r["repo"]]
    c[kind(r)] += 1
    c["findings_rows"] += r.get("findings", 0) > 0
    c["nonpass"] += sum(v["grade"] != "통과" or v.get("why") == "Yes" for v in r.get("verdict", []))
for repo, c in sorted(by_repo.items(), key=lambda x: -sum(x[1][k] for k in ("verdict", "failure", "skipped"))):
    print(f"{repo}\tverdict {c['verdict']}\tfailure {c['failure']}\tskipped {c['skipped']}"
          f"\tfindings_rows {c['findings_rows']}\tnonpass_verdicts {c['nonpass']}")

print("\n## rows by day")
by_day = collections.defaultdict(collections.Counter)
for r in rows:
    by_day[r["at"][:10]][kind(r)] += 1
for d, c in sorted(by_day.items()):
    print(f"{d}\tverdict {c['verdict']}\tfailure {c['failure']}\tskipped {c['skipped']}")

# 2. quota wait
print("\n## quota wait (union of [at, reset] per day)")
spans = collections.defaultdict(list)
other_fail = collections.Counter()
for r in rows:
    if "failure" not in r:
        continue
    m = RESET.search(r["failure"])
    if "몫 소진" not in r["failure"] or not m:
        other_fail[r["failure"][:40]] += 1
        continue
    at = datetime.fromisoformat(r["at"])
    end = at.replace(hour=int(m.group(1)), minute=int(m.group(2)), second=0)
    if end < at:
        end += timedelta(days=1)
    spans[r["at"][:10]].append((at, end))
total = timedelta()
long_days = 0
for d, iv in sorted(spans.items()):
    iv.sort()
    merged = []
    for s, e in iv:
        if merged and s <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], e)
        else:
            merged.append([s, e])
    length = sum((e - s for s, e in merged), timedelta())
    total += length
    long_days += length >= timedelta(hours=1)
    print(f"{d}\tfailures {len(iv)}\tspans {len(merged)}\twait {length}\t"
          + " · ".join(f"{s:%H:%M}-{e:%H:%M}" for s, e in merged)
          + "\trepos " + ",".join(sorted({r['repo'] for r in rows if 'failure' in r and r['at'][:10] == d})))
print(f"total wait {total} · days with wait >= 1h: {long_days}")
if other_fail:
    print("other failures:", dict(other_fail))

# 3. skipped «다른 검토가 도는 중» — judged later in the window?
print("\n## skipped rows — was the same file judged later in the window")
later = collections.Counter()
for i, r in enumerate(rows):
    if "skipped" not in r:
        continue
    key = (r["repo"], r["source"])
    hit = any("verdict" in q and (q["repo"], q["source"]) == key and q["at"] >= r["at"] for q in rows[i + 1:])
    later["judged later" if hit else "not judged later"] += 1
print(dict(later), "· reasons", dict(collections.Counter(r.get("reason", "") for r in rows if "skipped" in r)))

# 4. repeated findings — the same cited line text flagged by more than one verdict
if a.recheck:
    print("\n## repeated findings (same repo · file · cited line text)")
    seen = collections.defaultdict(list)
    with open(a.recheck, encoding="utf-8") as fh:
        for o in csv.DictReader(fh, delimiter="\t"):
            if o["text"] not in ("-", ""):
                seen[(o["repo"], o["file"], o["item"], o["text"])].append(o["id"])
    verdict_ids = {i for ids in seen.values() for i in ids}
    first_ids = {ids[0] for ids in seen.values()}
    multi = {k: sorted(set(v)) for k, v in seen.items() if len(set(v)) > 1}
    print(f"cited (line, item) keys {len(seen)} · flagged more than once {len(multi)}"
          f" · verdicts {len(verdict_ids)} · verdicts that flag no new key {len(verdict_ids - first_ids)}")
    for k, v in sorted(multi.items(), key=lambda x: -len(x[1])):
        print(f"{len(v)}\t{k[0]} {k[1]} {k[2]}\t{','.join(v)}\t{k[3][:60]}")

    # 5. still there? — the cited line text (first 40 characters) at the repo's HEAD today
    if a.workspace:
        import subprocess
        from pathlib import Path
        print(f"\n## cited line text still at HEAD (git grep -F, first 40 chars) · {a.workspace}")
        still = collections.Counter()
        for (repo, file, item, text), ids in sorted(seen.items()):
            root = Path(a.workspace) / repo
            if not root.is_dir():
                still["repo not found"] += 1
                continue
            needle = text[:40]
            out = subprocess.run(["git", "-C", str(root), "grep", "-F", "-l", needle, "HEAD", "--", "*" + file],
                                 capture_output=True).stdout.decode("utf-8", "replace").strip()
            still["still at HEAD" if out else "gone or changed"] += 1
            print(f"{'still' if out else 'gone '}\t{repo} {file} {item}\t{','.join(sorted(set(ids)))}\t{needle}")
        print(dict(still))
