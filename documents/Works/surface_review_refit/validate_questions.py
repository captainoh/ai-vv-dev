"""Q-387 V2 · V3 — do the edited questions stop the false-positive kinds and keep the right ones?

Reproduction script for this work folder only — not a source of truth (Q-394).
Usage: python -X utf8 validate_questions.py <workspace_root> <out_dir> [--runs 3] [--jobs 4]

For each sample the body of that time is taken from git (`git show <commit>:<path>`),
the prompt is built by the repository's own generator (`gen_surface_prompt.build`)
with the edited `SKILL.md` («new») or with their copies at `OLD_REV` («old» — before the edit), and the reviewer
command from `.surface_check.json` is called with the prompt on its standard input.
Nothing in any repository is written — answers go to <out_dir>.
"""
from __future__ import annotations

import argparse
import json
import re
import shlex
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve()
REPO = HERE.parents[3]                      # documents/Works/<issue>/this.py -> repo root
sys.path.insert(0, str(REPO / "scripts"))
from gen_surface_prompt import LAYER_SKILL, build  # noqa: E402

OLD_REV = "4811aa12"                       # last commit before the question edit
BLOCK = re.compile(r"ITEM\s+(\S+)\s*\nJUDGE\s+(\S+)\s*\nLINES\s+([^\n]*)\nWHY\s+([^\n]*)")

# (id, repo, commit, path, layer, item, lines, expect, prompts)
#   expect «no»  : the item must not cite these lines (false-positive kind)
#   expect «yes» : the item must stay Yes and cite at least one of these lines
SAMPLES = [
    ("F29", "ai_agent_skills", "3b7bf3b8", "documents/SDD/020_SDD_rule_monitoring/100_chain.md",
     "SDD", "C2", [269, 273, 274], "no", ("old", "new")),
    ("F33", "ai_agent_skills", "a9b0a547", "documents/SDD/020_SDD_rule_monitoring/050_thresholds.md",
     "SDD", "C2", [644], "no", ("old", "new")),
    ("F06", "triangle_game", "5a69f2a7", "documents/SDD/050_SDD_Match.md",
     "SDD", "C2", [92, 93, 138], "no", ("old", "new")),
    ("F30", "ai_agent_skills", "3b7bf3b8", "documents/SDD/020_SDD_rule_monitoring/090_tests.md",
     "SDD", "C1", [64], "no", ("new",)),
    ("T12", "ai_agent_skills", "4f5fca66", "documents/SDD/020_SDD_rule_monitoring/033_hook_code.md",
     "SDD", "C1", [120, 743], "no", ("new",)),
    ("F10", "triangle_game", "a84e354f", "documents/SDD/000_SDD_triangle_game.md",
     "SDD", "C2", [87, 88], "yes", ("new",)),
    ("F19", "ai_agent_skills", "a5e87d27", "documents/SDD/020_SDD_rule_monitoring/040_relation.md",
     "SDD", "C1", [147, 150, 170], "yes", ("new",)),
    ("F18", "ai_agent_skills", "277e0698", "documents/SDD/020_SDD_rule_monitoring/031_hook_doc.md",
     "SDD", "C2", [86], "yes", ("new",)),
]


def git_show(ws: Path, repo: str, commit: str, path: str) -> str:
    b = subprocess.run(["git", "-C", str(ws / repo), "show", f"{commit}:{path}"],
                       capture_output=True).stdout
    return b.decode("utf-8", errors="replace").replace("\r\n", "\n")


def old_rules(out: Path) -> Path:
    """Copies of the three SKILL.md at `OLD_REV` — the questions before this edit."""
    root = out / "rules_old"
    for skill in sorted(set(LAYER_SKILL.values())):
        b = subprocess.run(["git", "-C", str(REPO), "show", f"{OLD_REV}:skills/{skill}/SKILL.md"],
                           capture_output=True).stdout
        p = root / "skills" / skill / "SKILL.md"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(b)
    return root


def call(cmd: list[str], prompt: str, cwd: Path) -> str:
    try:
        r = subprocess.run(cmd, input=prompt, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=400, cwd=str(cwd))
        return r.stdout if r.returncode == 0 else f"EXIT {r.returncode}\n{r.stderr[-300:]}"
    except subprocess.TimeoutExpired:
        return "TIMEOUT"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("workspace", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--runs", type=int, default=3)
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--only", nargs="*", default=None, help="sample ids to run (default: all)")
    ap.add_argument("--kinds", nargs="*", default=None, help="override prompt kinds, e.g. old new")
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    cfg = json.loads((REPO / ".surface_check.json").read_text(encoding="utf-8"))
    cmd = shlex.split(cfg["cmd"], posix=False)
    rules = {"new": REPO, "old": old_rules(a.out)}

    jobs = []
    for sid, repo, commit, path, layer, item, lines, expect, kinds in SAMPLES:
        if a.only and sid not in a.only:
            continue
        kinds = a.kinds or kinds
        body = git_show(a.workspace, repo, commit, path)
        for kind in kinds:
            prompt = build(rules[kind], layer, Path(path), body)
            for run in range(1, a.runs + 1):
                jobs.append((sid, kind, run, item, lines, expect, prompt))

    def one(j):
        sid, kind, run, item, lines, expect, prompt = j
        ans = call(cmd, prompt, a.out)
        (a.out / f"{sid}_{kind}_{run}.txt").write_text(ans, encoding="utf-8")
        got = {m.group(1): (m.group(2), m.group(3)) for m in BLOCK.finditer(ans)}
        judge, raw = got.get(item, ("?", ""))
        cited = {int(x) for x in re.findall(r"L(\d+)", raw)}
        hit = sorted(cited & set(lines))
        ok = (not hit) if expect == "no" else (judge == "Yes" and bool(hit))
        return sid, kind, run, item, judge, raw.strip(), hit, "pass" if ok else "fail"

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
