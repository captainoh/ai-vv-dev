"""Q-600 plan: count chain-document lines changed in a window, per repository (read-only git).

Chain documents are the surface-check targets: documents/{MRS,OCD,SyRS,SDD}/ (CHANGELOG files
included - they are chain files the reviewer also reads). Counts come from `git log --numstat
--no-merges` on the checked-out branch of each repository; a line counts once per commit
that adds it, so a line rewritten twice counts twice (the same way the turn-end review saw it).
Usage: python -X utf8 chain_lines.py --workspace <workspace root> [--since ...] [--until ...]
       [--repo NAME ...]
"""
import argparse
import subprocess
from pathlib import Path

CHAIN = ("documents/MRS/", "documents/OCD/", "documents/SyRS/", "documents/SDD/")
REPOS = ("ai_agent_skills", "md_to_video", "triangle_game", "cloudflare_proj",
         "energy_tower", "supabase2", "firebase_proj")

ap = argparse.ArgumentParser()
ap.add_argument("--workspace", required=True, type=Path)
ap.add_argument("--since", default="2026-11-26T00:00")
ap.add_argument("--until", default="2026-12-12T15:55")
ap.add_argument("--repo", action="append")
a = ap.parse_args()

print("repo\tbranch\tcommits\tadded\tdeleted")
total_added = 0
for name in a.repo or REPOS:
    root = a.workspace / name
    branch = subprocess.run(["git", "-C", str(root), "rev-parse", "--abbrev-ref", "HEAD"],
                            capture_output=True, text=True).stdout.strip()
    out = subprocess.run(["git", "-C", str(root), "log", "--no-merges", "--numstat",
                          "--format=@%H", f"--since={a.since}", f"--until={a.until}",
                          "--", *CHAIN],
                         capture_output=True, text=True, encoding="utf-8").stdout
    commits = added = deleted = 0
    for line in out.splitlines():
        if line.startswith("@"):
            commits += 1
        elif line.strip():
            ad, de, _ = line.split("\t", 2)
            if ad != "-":
                added += int(ad)
                deleted += int(de)
    total_added += added
    print(f"{name}\t{branch}\t{commits}\t{added}\t{deleted}")
print(f"total_added\t{total_added}")
