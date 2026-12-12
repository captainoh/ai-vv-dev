"""Q-599: copy the rows of the surface answers log that fall in one time window.

Read-only on the input. Rows are copied verbatim (original line text) unless --fill-why
rewrites a row whose verdicts lack `why` (then the row is re-serialised).
Rows that do not parse as JSON have no `at` and cannot be windowed — only counted.
Usage: python -X utf8 extract_window.py --input <answers.jsonl> --output <copy.jsonl>
                                         [--since 2026-11-26T00:00] [--until 2026-12-12T15:55]
"""
import argparse
import json

ap = argparse.ArgumentParser()
ap.add_argument("--input", required=True)
ap.add_argument("--output", required=True)
ap.add_argument("--since", default="2026-11-26T00:00")
ap.add_argument("--until", default="2026-12-12T15:55")
ap.add_argument("--fill-why", action="store_true",
                help="give `why: No` to verdicts that lack it — only grade 통과 with an empty answer; "
                     "recheck_findings.py (2026-11-11) reads v['why'] on every verdict")
a = ap.parse_args()

kept = bad = outside = filled = 0
with open(a.input, encoding="utf-8") as src, open(a.output, "w", encoding="utf-8", newline="") as dst:
    for line in src:
        try:
            r = json.loads(line)
        except ValueError:
            bad += 1
            continue
        if a.since <= r.get("at", "") < a.until:
            if a.fill_why and any("why" not in v for v in r.get("verdict", [])):
                for v in r["verdict"]:
                    if "why" not in v:
                        assert v["grade"] == "통과" and not r.get("answer"), (r["at"], v)
                        v["why"] = "No"
                        filled += 1
                line = json.dumps(r, ensure_ascii=False)
            dst.write(line if line.endswith("\n") else line + "\n")
            kept += 1
        else:
            outside += 1
print(f"window {a.since} .. {a.until} · kept {kept} · outside {outside} · unreadable {bad}"
      + (f" · why filled {filled}" if a.fill_why else ""))
