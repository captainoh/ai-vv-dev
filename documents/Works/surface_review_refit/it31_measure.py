"""Q-387 step 3 — score the IT-31 sheet with the edited questions, per reviewer model.

Reproduction script for this work folder only — not a source of truth (Q-394).
Usage: python -X utf8 it31_measure.py <out_dir> [--runs 3] [--jobs 4] [--models current argon] [--sheet new|old]

The prompt is built by the repository's generator from the working tree (`gen_surface_prompt.build`
with the body), the reviewer command comes from `.surface_check.json` and only its model
argument is swapped. Nothing in the repository is written — answers go to <out_dir>.

Sheets
  old — IT-31 as written up to 2026-11-11: positives on the living documents, scored by anchor
        (heading up to the next heading of the same or a higher level). Measured 2026-11-11.
  new — IT-31 from 2026-11-11: positives on the fixed samples under `tests/fixtures/surface_it31`
        (scored by line — the samples are not edited), negatives on the living documents.
An expected `Yes` counts when the judge is Yes, at least one cited line is in the expected set
and no cited line is in the trap set.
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
FIX = REPO / "tests" / "fixtures" / "surface_it31"
LIVE_OCD = "documents/OCD/000_OCD_ai_agent_skills.md"
LIVE_SYRS = "documents/SyRS/000_SyRS_ai_agent_skills.md"
SYRS_ITEMS = ("C1", "C2", "Y1", "Y2", "Y3", "Y4", "Y5")


def rng(a: int, b: int) -> set[int]:
    return set(range(a, b + 1))


# (name, root, path, layer, {item: (want, expected lines | anchors, trap lines)})
SHEETS = {
    "old": [
        ("OCD", REPO, LIVE_OCD, "OCD", {
            "C1": ("Yes", ["t192621043237", "t693817795199", "t530278252764"], set()),
            "O1": ("Yes", ["t149941077295"], set()),
            "O2": ("No", [], set()), "O3": ("No", [], set()), "C2": ("No", [], set())}),
        ("SyRS", REPO, LIVE_SYRS, "SyRS",
         {**{i: ("No", [], set()) for i in SYRS_ITEMS}, "C2": ("Yes", ["SR-50", "SR-28"], set())}),
    ],
    "new": [
        ("fixOCD", FIX, "documents/OCD/000_OCD_it31.md", "OCD", {
            "C1": ("Yes", rng(8, 33) | rng(74, 87), set()),
            "O1": ("Obs", rng(88, 102), set()),
            "O2": ("No", set(), set()), "O3": ("No", set(), set()), "C2": ("No", set(), set())}),
        ("fixSyRS", FIX, "documents/SyRS/000_SyRS_it31.md", "SyRS",
         {**{i: ("No", set(), set()) for i in SYRS_ITEMS}, "C2": ("Yes", {23, 31}, set())}),
        ("fixSDD", FIX, "documents/SDD/000_SDD_it31.md", "SDD", {
            "C2": ("Obs", {26, 27, 29, 31, 32}, rng(19, 22)),
            "C1": ("No", set(), set())}),
        ("liveOCD", REPO, LIVE_OCD, "OCD", {
            "O2": ("No", set(), set()), "O3": ("No", set(), set()), "C2": ("No", set(), set())}),
        ("liveSyRS", REPO, LIVE_SYRS, "SyRS", {i: ("No", set(), set()) for i in SYRS_ITEMS}),
    ],
}


def anchor_spans(lines: list[str], keys: list[str]) -> set[int]:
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
    ap.add_argument("--sheet", choices=sorted(SHEETS), default="new")
    ap.add_argument("--only", nargs="*", default=None, help="sheet entry names to run")
    ap.add_argument("--rules-rev", default=None,
                    help="build the prompt from the three SKILL.md at this commit (e.g. the questions before the edit)")
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    cfg = json.loads((REPO / ".surface_check.json").read_text(encoding="utf-8"))
    base = shlex.split(cfg["cmd"], posix=False)

    rules = REPO
    if a.rules_rev:
        rules = a.out / f"rules_{a.rules_rev}"
        for skill in ("doc-ocd", "doc-syrs", "doc-sdd"):
            b = subprocess.run(["git", "-C", str(REPO), "show", f"{a.rules_rev}:skills/{skill}/SKILL.md"],
                               capture_output=True).stdout
            p = rules / "skills" / skill / "SKILL.md"
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(b)
    jobs = []
    for name, root, path, layer, expect in SHEETS[a.sheet]:
        if a.only and name not in a.only:
            continue
        src = root / path
        if root == FIX:  # the samples live under docs/ - not a document root (2026-11-11)
            src = root / path.replace("documents/", "docs/", 1)
        body = src.read_text(encoding="utf-8")
        prompt = build(rules, layer, Path(path), body)
        lines = body.split("\n")
        for model in a.models:
            cmd = [MODELS[model] if x == MODELS["current"] else x for x in base]
            for run in range(1, a.runs + 1):
                jobs.append((name, model, run, cmd, prompt, expect, lines))

    def one(j):
        name, model, run, cmd, prompt, expect, lines = j
        t0 = time.time()
        try:
            r = subprocess.run(cmd, input=prompt, capture_output=True, text=True, encoding="utf-8",
                               errors="replace", timeout=600, cwd=str(a.out))
            ans = r.stdout if r.returncode == 0 else f"EXIT {r.returncode}\n{r.stderr[-400:]}"
        except subprocess.TimeoutExpired:
            ans = "TIMEOUT"
        secs = round(time.time() - t0)
        (a.out / f"{name}_{model}_{run}.txt").write_text(ans, encoding="utf-8")
        got = {m.group(1): (m.group(2), m.group(3)) for m in BLOCK.finditer(ans)}
        score, detail = 0, []
        for item, (want, where, trap) in expect.items():
            judge, raw = got.get(item, ("?", ""))
            cited = {int(x) for x in re.findall(r"L(\d+)", raw)}
            if want == "Obs":  # observation only - not scored (2026-11-11)
                detail.append(f"{item}={judge}(obs){('[' + raw.strip() + ']') if judge == 'Yes' else ''}")
                continue
            if want == "No":
                ok = judge == "No"
            else:
                span = anchor_spans(lines, where) if isinstance(where, list) else where
                ok = judge == "Yes" and bool(cited & span) and not (cited & trap)
            score += ok
            detail.append(f"{item}={judge}{'' if ok else '✗'}{('[' + raw.strip() + ']') if judge == 'Yes' else ''}")
        scored = sum(1 for w, _, _ in expect.values() if w != "Obs")
        return name, model, run, secs, f"{score}/{scored}", " ".join(detail)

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
