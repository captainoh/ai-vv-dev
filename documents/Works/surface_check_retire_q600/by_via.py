"""Q-600 plan: split the Q-599 window of the surface answer log by `via` (hook vs direct).

Read-only. The window is the one Q-599 fixed (2026-11-26T00:00 <= at < 2026-12-12T15:55),
so the totals match that analysis (verdict 359 · failure 173 · skipped 197 · non-pass 63).
A verdict counts as non-pass when its grade is not «통과» or its answer is `Yes`
(the same rule as surface_value_remeasure_q599/tally_cost.py).
Usage: python -X utf8 by_via.py --input <workspace>/.surface_answers.jsonl
"""
import argparse
import collections
import json

ap = argparse.ArgumentParser()
ap.add_argument("--input", required=True)
ap.add_argument("--since", default="2026-11-26T00:00")
ap.add_argument("--until", default="2026-12-12T15:55")
a = ap.parse_args()

tally = collections.defaultdict(collections.Counter)
unreadable = 0
for line in open(a.input, encoding="utf-8"):
    try:
        r = json.loads(line)
    except ValueError:
        unreadable += 1
        continue
    if not (a.since <= r.get("at", "") < a.until):
        continue
    c = tally[r.get("via", "?")]
    kind = ("verdict" if "verdict" in r else "failure" if "failure" in r
            else "skipped" if "skipped" in r else "other")
    c[kind] += 1
    nonpass = sum(v.get("grade") != "통과" or v.get("why") == "Yes" for v in r.get("verdict", []))
    c["nonpass_verdicts"] += nonpass
    c["rows_with_nonpass"] += nonpass > 0

for via, c in sorted(tally.items()):
    print(via, dict(c))
print("unreadable (whole log, window unknown)", unreadable)
