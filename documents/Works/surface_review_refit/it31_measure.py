"""Q-387 step 3 — score the IT-31 sheet with the edited questions, per reviewer model.

Reproduction script for this work folder only — not a source of truth (Q-394).
Usage: python -X utf8 it31_measure.py <out_dir> [--runs 3] [--jobs 4] [--models current argon]

The prompt is built by the repository's generator from the working tree (`gen_surface_prompt.build`
with the body), the reviewer command comes from `.surface_check.json` and only its model
argument is swapped. An expected `Yes` counts when the judge is Yes and at least one cited
line falls inside an expected section (the anchor's heading up to the next heading of the
same or a higher level). Nothing in the repository is written — answers go to <out_dir>.
"""
from __future__ import annotations

import argparse
import json
import re
import shlex
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve()
REPO = HERE.parents[3]
sys.path.insert(0, str(REPO / "scripts"))
from gen_surface_prompt import build  # noqa: E402

BLOCK = re.compile(r"ITEM\s+(\S+)\s*\nJUDGE\s+(\S+)\s*\nLINES\s+([^\n]*)\nWHY\s+([^\n]*)")
HEAD = re.compile(r"^(#{1,6})\s")
MODELS = {"current": "gemini-3.8-flash", "argon": "gemini-4-argon"}

# IT-31 as written on 2026-11-11 — item: («Yes», [anchor tags]) or («No», [])
SHEET = [
    ("documents/OCD/000_OCD_ai_agent_skills.md", "OCD", {
        "C1": ("Yes", ["t192621043237", "t693817795199", "t530278252764"]),
        "O1": ("Yes", ["t149941077295"]),
        "O2": ("No", []), "O3": ("No", []), "C2": ("No", []),
    }),
    ("documents/SyRS/000_SyRS_ai_agent_skills.md", "SyRS", {
        "C2": ("Yes", ["SR-50", "SR-28"]),
        "C1": ("No", []), "Y1": ("No", []), "Y2": ("No", []), "Y3": ("No", []),
        "Y4": ("No", []), "Y5": ("No", []),
    }),
]


def spans(lines: list[str], keys: list[str]) -> set[int]:
    out: set[int] = set()
    for k in keys:
        for i, l in enumerate(lines):
            m = HEAD.match(l)
            if m and k in l:
                lvl = len(m.group(1))
                j = i + 1
                while j < len(lines):
                    m2 = HEAD.match(lines[j])
                    if m2 and len(m2.group(1)) <= lvl:
                        break
                    j += 1
                out |= set(range(i + 1, j + 1))
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("out", type=Path)
    ap.add_argument("--runs", type=int, default=3)
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--models", nargs="*", default=list(MODELS))
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    cfg = json.loads((REPO / ".surface_check.json").read_text(encoding="utf-8"))
    base = shlex.split(cfg["cmd"], posix=False)

    jobs = []
    for path, layer, expect in SHEET:
        body = (REPO / path).read_text(encoding="utf-8")
        prompt = build(REPO, layer, Path(path), body)
        lines = body.split("\n")
        for model in a.models:
            cmd = [MODELS[model] if x == MODELS["current"] else x for x in base]
            for run in range(1, a.runs + 1):
                jobs.append((path, model, run, cmd, prompt, expect, lines))

    def one(j):
        path, model, run, cmd, prompt, expect, lines = j
        t0 = time.time()
        try:
            r = subprocess.run(cmd, input=prompt, capture_output=True, text=True, encoding="utf-8",
                               errors="replace", timeout=600, cwd=str(a.out))
            ans = r.stdout if r.returncode == 0 else f"EXIT {r.returncode}\n{r.stderr[-400:]}"
        except subprocess.TimeoutExpired:
            ans = "TIMEOUT"
        secs = round(time.time() - t0)
        name = Path(path).stem.split("_")[1]
        (a.out / f"{name}_{model}_{run}.txt").write_text(ans, encoding="utf-8")
        got = {m.group(1): (m.group(2), m.group(3)) for m in BLOCK.finditer(ans)}
        score, detail = 0, []
        for item, (want, keys) in expect.items():
            judge, raw = got.get(item, ("?", ""))
            cited = {int(x) for x in re.findall(r"L(\d+)", raw)}
            ok = judge == want and (want == "No" or bool(cited & spans(lines, keys)))
            score += ok
            detail.append(f"{item}={judge}{'' if ok else '✗'}")
        return name, model, run, secs, f"{score}/{len(expect)}", " ".join(detail)

    with ThreadPoolExecutor(max_workers=a.jobs) as ex:
        results = list(ex.map(one, jobs))
    with (a.out / "results.tsv").open("w", encoding="utf-8", newline="") as fh:
        for r in results:
            line = "\t".join(str(x) for x in r)
            fh.write(line + "\n")
            print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
