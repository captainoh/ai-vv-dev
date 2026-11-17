// Engine tests for the chain review plugin — run with `node --test` (no build, no npm packages).
// They plant a real git repository in a temp folder and call real git; nothing is mocked.

import { test } from "node:test";
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { mkdtempSync, mkdirSync, writeFileSync, readdirSync, statSync, existsSync, rmSync, unlinkSync, utimesSync } from "node:fs";
import { tmpdir } from "node:os";
import * as path from "node:path";

import { ALLOWED_SUBCOMMANDS, GitRefused, buildArgs, gitEnv } from "../src/engine/git.ts";
import {
  CHAIN_TYPES,
  LANE_CAP,
  collectRepo,
  PathRefused,
  Review,
  frontmatterType,
  isChainDoc,
  parseNameStatus,
  parseWorktrees,
  safeRelPath,
} from "../src/engine/collect.ts";
import { allAdded, countChars, parsePorcelain, splitAnchors, toSide } from "../src/engine/worddiff.ts";

/** A made-up hidden anchor — built from pieces so the doc checker does not read it as a reference. */
const FAKE = "<!--" + "r" + "1234567890" + "12" + "-->";

// ---------- helpers ----------

const ENV = {
  ...process.env,
  GIT_AUTHOR_NAME: "t",
  GIT_AUTHOR_EMAIL: "t@example.invalid",
  GIT_COMMITTER_NAME: "t",
  GIT_COMMITTER_EMAIL: "t@example.invalid",
  GIT_CONFIG_NOSYSTEM: "1",
};

function g(cwd: string, ...args: string[]): string {
  return execFileSync("git", args, { cwd, env: ENV, encoding: "utf8" });
}

function put(root: string, rel: string, text: string): void {
  const abs = path.join(root, rel);
  mkdirSync(path.dirname(abs), { recursive: true });
  writeFileSync(abs, text, "utf8");
}

function doc(type: string, body: string): string {
  return `---\ntype: ${type}\nupdated: 2026-11-17\n---\n\n# T\n\n${body}\n`;
}

interface Fixture {
  root: string;
  repo: string;
  wtUncommitted: string; // original folder with uncommitted changes
  wtBranch: string; // second work folder with commits on its branch
}

function plant(): Fixture {
  const root = mkdtempSync(path.join(tmpdir(), "chain-review-test-"));
  const repo = path.join(root, "repo");
  mkdirSync(repo);
  g(repo, "init", "-q", "-b", "main");
  put(repo, "documents/OCD/000_OCD.md", doc("ocd", "사람이 검토 화면을 연다.\n\n둘째 문단."));
  put(repo, "documents/SyRS/000_SyRS.md", doc("syrs", "요구 하나."));
  put(repo, "documents/SyRS/CHANGELOG.md", doc("changelog", "- 처음"));
  put(repo, "documents/Works/x/work_plan.md", doc("work_plan", "계획."));
  put(repo, "documents/CHANGELOG.md", doc("changelog", "- 사슬 밖"));
  put(repo, "documents/Traceability.md", doc("traceability", "| a | b |"));
  put(repo, "notes.md", "no frontmatter\n");
  g(repo, "add", "-A");
  g(repo, "commit", "-q", "-m", "base");

  // second work folder on its own branch, with a committed chain change
  const wtBranch = path.join(root, "wt-branch");
  g(repo, "worktree", "add", "-q", "-b", "feat", wtBranch);
  put(wtBranch, "documents/SyRS/000_SyRS.md", doc("syrs", "요구 하나를 고쳤다."));
  put(wtBranch, "documents/SDD/010_new.md", doc("sdd", "새 설계."));
  g(wtBranch, "add", "-A");
  g(wtBranch, "commit", "-q", "-m", "feat");

  // original folder: uncommitted edits, one untracked new chain doc, one deletion
  put(repo, "documents/OCD/000_OCD.md", doc("ocd", `사람이 검토 화면을 <script>alert(1)</script> 연다.${FAKE}\n\n둘째\t문단.`));
  put(repo, "documents/SyRS/010_fragment.md", doc("syrs", "새 조각."));
  put(repo, "documents/Works/x/work_plan.md", doc("work_plan", "계획을 고쳤다."));
  put(repo, "documents/CHANGELOG.md", doc("changelog", "- 사슬 밖 고침"));
  unlinkSync(path.join(repo, "documents/Traceability.md"));
  return { root, repo, wtUncommitted: repo, wtBranch };
}

/** Every file under .git with size and mtime — to prove the engine wrote nothing. */
function snapshot(dir: string): Map<string, string> {
  const out = new Map<string, string>();
  const walk = (d: string) => {
    for (const name of readdirSync(d)) {
      const p = path.join(d, name);
      const st = statSync(p);
      if (st.isDirectory()) walk(p);
      else out.set(path.relative(dir, p), `${st.size}:${st.mtimeMs}`);
    }
  };
  walk(dir);
  return out;
}

// ---------- pure parsing ----------

test("parsePorcelain: context, added, removed, heading, empty line", () => {
  const out = [
    "diff --git a/x.md b/x.md",
    "index 1..2 100644",
    "--- a/x.md",
    "+++ b/x.md",
    "@@ -1,3 +1,3 @@ ## 제목",
    " 사람이 ",
    "-옛",
    "+새",
    "  글을 본다.",
    "~",
    "~",
    "+더한 줄",
    "~",
    "",
  ].join("\n");
  const hunks = parsePorcelain(out);
  assert.equal(hunks.length, 1);
  assert.equal(hunks[0].heading, "## 제목");
  assert.equal(hunks[0].lines.length, 3);
  assert.deepEqual(hunks[0].lines[0].segments, [
    { kind: "ctx", text: "사람이 " },
    { kind: "del", text: "옛" },
    { kind: "add", text: "새" },
    { kind: "ctx", text: " 글을 본다." },
  ]);
  assert.deepEqual(hunks[0].lines[1].segments, []);
  assert.deepEqual(toSide(hunks[0].lines[0]), {
    left: [{ kind: "ctx", text: "사람이 " }, { kind: "del", text: "옛" }, { kind: "ctx", text: " 글을 본다." }],
    right: [{ kind: "ctx", text: "사람이 " }, { kind: "add", text: "새" }, { kind: "ctx", text: " 글을 본다." }],
  });
  assert.deepEqual(toSide(hunks[0].lines[2]), { left: null, right: [{ kind: "add", text: "더한 줄" }] });
  assert.deepEqual(countChars(hunks), { added: 4, removed: 1 });
});

test("splitAnchors keeps anchors apart from text", () => {
  assert.deepEqual(splitAnchors(`가 [SR-1]${FAKE} 나`), [
    { anchor: false, text: "가 [SR-1]" },
    { anchor: true, text: FAKE },
    { anchor: false, text: " 나" },
  ]);
});

test("frontmatterType and isChainDoc", () => {
  assert.equal(frontmatterType(doc("syrs", "x")), "syrs");
  assert.equal(frontmatterType("no frontmatter"), null);
  assert.ok(isChainDoc("documents/OCD/a.md", "ocd"));
  assert.ok(isChainDoc("documents/Traceability.md", "traceability"));
  assert.ok(isChainDoc("documents/SyRS/CHANGELOG.md", "changelog"));
  assert.ok(!isChainDoc("documents/CHANGELOG.md", "changelog"));
  assert.ok(!isChainDoc("documents/Works/x/work_plan.md", "work_plan"));
  assert.ok(!isChainDoc("notes.md", null));
  assert.deepEqual([...CHAIN_TYPES].sort(), ["mrs", "ocd", "sdd", "syrs", "test"]);
});

test("parseWorktrees marks the first entry as the original folder", () => {
  const out = "worktree /a\nHEAD 1\nbranch refs/heads/main\n\nworktree /b\nHEAD 2\ndetached\n\n";
  assert.deepEqual(parseWorktrees(out), [
    { path: "/a", head: "1", branch: "main", isMain: true },
    { path: "/b", head: "2", branch: null, isMain: false },
  ]);
  assert.deepEqual(parseNameStatus("M\0a.md\0D\0b c.md\0"), [["M", "a.md"], ["D", "b c.md"]]);
});

// ---------- guards ----------

test("git guard: only read subcommands, diff drivers off, locks off", () => {
  for (const bad of ["add", "commit", "checkout", "stash", "reset", "push", "fetch", "config", "gc", "update-index", "status"]) {
    assert.throws(() => buildArgs(bad, []), GitRefused, bad);
  }
  assert.throws(() => buildArgs("worktree", ["add", "x"]), GitRefused);
  assert.throws(() => buildArgs("worktree", ["remove", "x"]), GitRefused);
  assert.throws(() => buildArgs("diff", ["HEAD"]), GitRefused); // porcelain diff can write the index
  assert.throws(() => buildArgs("diff-index", ["--output=x.txt"]), GitRefused);
  const argv = buildArgs("diff-index", ["HEAD"]);
  assert.ok(argv.includes("--no-ext-diff") && argv.includes("--no-textconv"));
  assert.ok(argv.includes("core.quotepath=false") && argv.includes("core.fsmonitor=false"));
  assert.equal(gitEnv().GIT_OPTIONAL_LOCKS, "0");
  assert.ok(!ALLOWED_SUBCOMMANDS.has("status"));
});

test("safeRelPath refuses absolute and parent paths", () => {
  const root = path.resolve("/tmp/r");
  assert.throws(() => safeRelPath(root, "../x.md"), PathRefused);
  assert.throws(() => safeRelPath(root, "a/../../x.md"), PathRefused);
  assert.throws(() => safeRelPath(root, "C:/x.md"), PathRefused);
  assert.throws(() => safeRelPath(root, "/etc/passwd"), PathRefused);
  assert.equal(safeRelPath(root, "a/b.md"), path.join(root, "a", "b.md"));
});

// ---------- against a real repository ----------

test("collects both work folders, both lanes, chain filter, word diff — and writes nothing", async () => {
  const fx = plant();
  try {
    const gitDir = path.join(fx.repo, ".git");
    const before = snapshot(gitDir);
    const statusBefore = [g(fx.repo, "status", "--porcelain"), g(fx.wtBranch, "status", "--porcelain")];
    // status above may refresh the index itself. Make the index stale again (same content, new time)
    // so a git read without GIT_OPTIONAL_LOCKS=0 would rewrite it — then take the snapshot.
    const stale = path.join(fx.repo, "documents/SyRS/000_SyRS.md");
    const later = new Date(Date.now() + 5000);
    utimesSync(stale, later, later);
    const base = snapshot(gitDir);
    void before;

    const review = new Review([fx.repo]);
    const [rep] = await review.refresh();
    assert.equal(rep.error, undefined);
    assert.equal(rep.worktrees.length, 2);

    const main = rep.worktrees.find((w) => w.isMain)!;
    const feat = rep.worktrees.find((w) => !w.isMain)!;
    assert.equal(feat.branch, "feat");

    const unc = new Map(main.lanes.uncommitted.map((f) => [f.path, f]));
    assert.equal(unc.get("documents/OCD/000_OCD.md")?.status, "M");
    assert.equal(unc.get("documents/OCD/000_OCD.md")?.chain, true);
    assert.equal(unc.get("documents/SyRS/010_fragment.md")?.status, "U"); // untracked new chain doc
    assert.equal(unc.get("documents/SyRS/010_fragment.md")?.chain, true);
    assert.equal(unc.get("documents/Traceability.md")?.status, "D"); // deleted — type from HEAD
    assert.equal(unc.get("documents/Traceability.md")?.chain, true);
    assert.equal(unc.get("documents/Works/x/work_plan.md")?.chain, false);
    assert.equal(unc.get("documents/CHANGELOG.md")?.chain, false);
    assert.equal(main.lanes.committed.length, 0); // no remote → no base for the original folder
    assert.equal(main.base, null);

    assert.equal(feat.baseLabel, "main");
    assert.equal(feat.lanes.uncommitted.length, 0);
    const com = new Map(feat.lanes.committed.map((f) => [f.path, f]));
    assert.equal(com.get("documents/SyRS/000_SyRS.md")?.status, "M");
    assert.equal(com.get("documents/SDD/010_new.md")?.status, "A");
    assert.ok([...com.values()].every((f) => f.chain));

    // word diff of a tracked edit: script tag, anchor, Korean and tab stay plain text
    const hunks = await review.diff(fx.repo, fx.repo, "uncommitted", "documents/OCD/000_OCD.md");
    const all = hunks.flatMap((h) => h.lines.flatMap((l) => l.segments));
    const added = all.filter((s) => s.kind === "add").map((s) => s.text).join(" ");
    assert.ok(added.includes("<script>alert(1)</script>"), added);
    assert.ok(added.includes(FAKE), added);
    assert.ok(all.some((s) => s.text.includes("\t")), "tab kept");

    // untracked file shows as all added; committed lane diffs against the merge base
    const newDoc = await review.diff(fx.repo, fx.repo, "uncommitted", "documents/SyRS/010_fragment.md");
    assert.ok(newDoc[0].lines.every((l) => l.segments.every((s) => s.kind === "add")));
    const featDiff = await review.diff(fx.repo, fx.wtBranch, "committed", "documents/SyRS/000_SyRS.md");
    const featSegs = featDiff.flatMap((h) => h.lines.flatMap((l) => l.segments));
    assert.ok(featSegs.some((s) => s.kind === "add" && s.text.includes("고쳤다")));

    // path guard
    await assert.rejects(review.diff(fx.repo, fx.repo, "uncommitted", "notes.md"), PathRefused); // not changed
    await assert.rejects(review.diff(fx.repo, fx.repo, "uncommitted", "../x.md"), PathRefused);
    await assert.rejects(review.diff(path.join(fx.root, "other"), fx.repo, "uncommitted", "documents/OCD/000_OCD.md"), PathRefused);
    await assert.rejects(review.diff(fx.repo, fx.root, "uncommitted", "documents/OCD/000_OCD.md"), PathRefused);

    // nothing written: same .git files, same sizes and times, no index.lock, same status
    const after = snapshot(gitDir);
    assert.deepEqual([...after.entries()].sort(), [...base.entries()].sort());
    assert.ok(!existsSync(path.join(gitDir, "index.lock")));
    assert.deepEqual([g(fx.repo, "status", "--porcelain"), g(fx.wtBranch, "status", "--porcelain")], statusBefore);
  } finally {
    rmSync(fx.root, { recursive: true, force: true });
  }
});

test("allAdded keeps blank lines as empty lines", () => {
  const h = allAdded("a\n\nb\n");
  assert.equal(h[0].lines.length, 3);
  assert.deepEqual(h[0].lines[1].segments, []);
});

// ---------- base branch: no branch name is fixed (design DD-SK-13 fourth revision) ----------

/**
 * A repository whose remote default branch is `main` (old) while the original work folder works on
 * `main2` with upstream `origin/main2`, everything pushed — the triangle_game shape (2026-11-17).
 */
function plantMain2(): { root: string; repo: string; wt: string } {
  const root = mkdtempSync(path.join(tmpdir(), "chain-review-main2-"));
  const bare = path.join(root, "remote.git");
  const repo = path.join(root, "repo");
  mkdirSync(repo);
  g(root, "init", "-q", "--bare", bare);
  g(repo, "init", "-q", "-b", "main");
  put(repo, "documents/SDD/000_SDD.md", doc("sdd", "옛 설계."));
  g(repo, "add", "-A");
  g(repo, "commit", "-q", "-m", "old main");
  g(repo, "remote", "add", "origin", bare);
  g(repo, "push", "-q", "origin", "main");
  g(repo, "checkout", "-q", "-b", "main2");
  for (let i = 0; i < 4; i++) put(repo, `documents/SDD/0${i + 1}0_part.md`, doc("sdd", `조각 ${i}.`));
  g(repo, "add", "-A");
  g(repo, "commit", "-q", "-m", "main2 work");
  g(repo, "push", "-q", "-u", "origin", "main2");
  g(repo, "remote", "set-head", "origin", "main"); // origin/HEAD → origin/main (stale default)
  const wt = path.join(root, "wt-fix");
  g(repo, "worktree", "add", "-q", "-b", "fix", wt);
  put(wt, "documents/SDD/050_fix.md", doc("sdd", "고침."));
  g(wt, "add", "-A");
  g(wt, "commit", "-q", "-m", "fix");
  return { root, repo, wt };
}

test("original folder on main2 starts from its upstream, not origin/HEAD", async () => {
  const fx = plantMain2();
  try {
    const rep = await collectRepo(fx.repo);
    const main = rep.worktrees.find((w) => w.isMain)!;
    assert.equal(main.branch, "main2");
    assert.equal(main.baseLabel, "origin/main2");
    assert.equal(main.baseNote, null);
    assert.equal(main.lanes.committed.length, 0); // everything pushed — not the 4 files since origin/main
  } finally {
    rmSync(fx.root, { recursive: true, force: true });
  }
});

test("a detached work folder starts from the original folder's branch", async () => {
  const fx = plantMain2();
  try {
    const rep = await collectRepo(fx.repo);
    const wt = rep.worktrees.find((w) => !w.isMain)!;
    assert.equal(wt.baseLabel, "main2");
    assert.deepEqual(wt.lanes.committed.map((f) => f.path), ["documents/SDD/050_fix.md"]);
  } finally {
    rmSync(fx.root, { recursive: true, force: true });
  }
});

test("no upstream: the committed lane is empty and says so", async () => {
  const fx = plant(); // no remote at all
  try {
    const rep = await collectRepo(fx.repo);
    const main = rep.worktrees.find((w) => w.isMain)!;
    assert.equal(main.base, null);
    assert.equal(main.baseNote, "원격 없음");
    assert.equal(main.lanes.committed.length, 0);
  } finally {
    rmSync(fx.root, { recursive: true, force: true });
  }
});

test("a lane over the cap is not read file by file", async () => {
  const fx = plant();
  try {
    const rep = await collectRepo(fx.repo, { laneCap: 2 });
    const main = rep.worktrees.find((w) => w.isMain)!;
    assert.equal(main.lanes.uncommitted.length, 0);
    assert.ok((main.oversize.uncommitted ?? 0) > 2);
    assert.equal(LANE_CAP, 500);
  } finally {
    rmSync(fx.root, { recursive: true, force: true });
  }
});
