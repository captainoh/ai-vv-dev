// Engine tests for the chain review plugin — run with `node --test` (no build, no npm packages).
// They plant a real git repository in a temp folder and call real git; nothing is mocked.

import { test } from "node:test";
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { realpathSync, mkdtempSync, mkdirSync, writeFileSync, readFileSync, readdirSync, statSync, existsSync, rmSync, unlinkSync, utimesSync, symlinkSync } from "node:fs";
import { tmpdir } from "node:os";
import * as path from "node:path";

import { ALLOWED_SUBCOMMANDS, GitRefused, buildArgs, gitEnv } from "../src/engine/git.ts";
import {
  CHAIN_TYPES,
  LANE_CAP,
  QUEUE_READ_CAP,
  collectRepo,
  PathRefused,
  Review,
  frontmatterType,
  isChainDoc,
  parseNameStatus,
  parseWorktrees,
  safeRelPath,
} from "../src/engine/collect.ts";
import { allAdded, allRemoved, countChars, hunkRange, nearestHeading, parsePorcelain, splitAnchors, toSide, wordDiffArgs, renumber } from "../src/engine/worddiff.ts";
import { buildVaultMap, vaultPathFor, vscodeUrl } from "../src/engine/vault.ts";
import { MIN_DIFF_WIDTH, MIN_PANE_HEIGHT, MIN_TOC_WIDTH, MIN_TREE_WIDTH, asLayout, clampHistoryHeight, clampSplitRatio, clampTocWidth, clampTreeWidth, findReadingRow, rowKind, nextHistoryRepo, nextQueueFolder, rulerMarks, fitColumns, fitTable, LINE_NO_COLS, tableColumns, textWidth, TABLE_CELL_CAP, TABLE_CELL_PAD_PX, viewChoices, MIN_SPLIT_COLUMN } from "../src/engine/layout.ts";
import { EDIT_CONTEXT, editPlan, editWhole } from "../src/engine/editdiff.ts";
import { afterVSCodeFailure, classifyLink, isOpenable } from "../src/engine/open.ts";
import { diffLines, diffTexts, diffWords, headingList, marksIn, parseBlocks, parseInline, renderPlan, textPieces } from "../src/engine/mdtree.ts";
import { DEFAULT_LANGUAGE, NAME_PREFIX, fill, ownNames, pickLanguage, say, sayMsg } from "../src/engine/i18n.ts";
import { fromBox, isEditable, openForEdit, saveUncommitted, toBox } from "../src/engine/edit.ts";
import type { Books } from "../src/engine/i18n.ts";
import { COMMIT_CAP, HistoryBook, WHOLE_FILE_CONTEXT, historyTips, layoutGraph, parseLog, readHistory } from "../src/engine/history.ts";
import { Gatherer, OwnedInterval, isGitRecord, isIgnored, noticeCounts, startWatching, watchPlaces } from "../src/engine/watch.ts";
import type { Timers } from "../src/engine/watch.ts";
import { ProgressBook, STAGE_NAME, parseHead, phaseNames, readWork, wordsOf, workFoldersOf } from "../src/engine/progress.ts";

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
  // real path: the engine reads only the work folders git lists (real paths) — the macOS temp folder is a link (2026-11-30 Mac round)
  const root = mkdtempSync(path.join(realpathSync(tmpdir()), "chain-review-test-"));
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
    leftNo: 1,
    rightNo: 1,
  });
  assert.deepEqual(toSide(hunks[0].lines[2]), { left: null, right: [{ kind: "add", text: "더한 줄" }], leftNo: null, rightNo: 3 });
  assert.deepEqual(countChars(hunks), { added: 4, removed: 1 });
});

test("splitAnchors keeps anchors apart from text", () => {
  assert.deepEqual(splitAnchors(`가 [SR-1]${FAKE} 나`), [
    { anchor: false, text: "가 [SR-1]" },
    { anchor: true, text: FAKE },
    { anchor: false, text: " 나" },
  ]);
});

test("splitAnchors splits a t anchor at the end of a hunk heading (design DD-SK-13 sixth revision)", () => {
  const tAnchor = "<!--" + "t" + "1234567890" + "12" + "-->";
  assert.deepEqual(splitAnchors(`### OC-0012 · 새 장치에 작업공간을 세운다 [OC-0012]${tAnchor}`), [
    { anchor: false, text: "### OC-0012 · 새 장치에 작업공간을 세운다 [OC-0012]" },
    { anchor: true, text: tAnchor },
  ]);
});

test("clampTreeWidth holds both panes' minimums", () => {
  const body = 1000;
  assert.equal(clampTreeWidth(null, body), null); // never dragged → stylesheet default
  assert.equal(clampTreeWidth(Number.NaN, body), null);
  assert.equal(clampTreeWidth(50, body), MIN_TREE_WIDTH); // narrower than the tree minimum
  assert.equal(clampTreeWidth(400.4, body), 400);
  assert.equal(clampTreeWidth(990, body), body - MIN_DIFF_WIDTH); // would squeeze the diff
  assert.equal(clampTreeWidth(300, MIN_TREE_WIDTH + MIN_DIFF_WIDTH - 50), MIN_TREE_WIDTH); // body too narrow for both
  assert.equal(clampTreeWidth(300, 0), MIN_TREE_WIDTH); // body not laid out yet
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

    // old and new text for the rendered form (design DD-SK-18): HEAD and the file on disk, base and HEAD
    const ocd = await review.texts(fx.repo, fx.repo, "uncommitted", "documents/OCD/000_OCD.md");
    assert.ok(ocd.old.includes("사람이 검토 화면을 연다.") && ocd.neu.includes("<script>alert(1)</script>"));
    assert.equal((await review.texts(fx.repo, fx.repo, "uncommitted", "documents/SyRS/010_fragment.md")).old, ""); // untracked
    assert.equal((await review.texts(fx.repo, fx.repo, "uncommitted", "documents/Traceability.md")).neu, ""); // deleted
    const featTexts = await review.texts(fx.repo, fx.wtBranch, "committed", "documents/SyRS/000_SyRS.md");
    assert.ok(featTexts.old.includes("요구 하나.") && featTexts.neu.includes("요구 하나를 고쳤다."));
    assert.equal((await review.texts(fx.repo, fx.wtBranch, "committed", "documents/SDD/010_new.md")).old, ""); // added on the branch
    await assert.rejects(review.texts(fx.repo, fx.repo, "uncommitted", "notes.md"), PathRefused); // not in the list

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
    assert.deepEqual(main.baseNote, { name: "chain_review.base_no_remote" });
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

// ---------- line numbers, hunk titles, opening (design DD-SK-13 fifth revision) ----------

test("line numbers: context in both, removed only old, added only new, empty removed line counts", () => {
  const out = [
    "@@ -10,5 +20,5 @@ source: [a, b]",
    " 앞 문맥",
    "~",
    "-지운 줄",
    "~",
    "-",
    "~",
    "+더한 줄",
    "~",
    " 가운데 ",
    "-옛",
    "+새",
    "~",
    "",
  ].join("\n");
  const [h] = parsePorcelain(out);
  assert.deepEqual(h.lines.map((l) => [l.oldNo, l.newNo]), [
    [10, 20], // context
    [11, null], // removed line
    [12, null], // removed EMPTY line — no segment, still an old line
    [null, 21], // added line
    [13, 22], // changed in place
  ]);
  assert.deepEqual(hunkRange(h), { old: [10, 13], new: [20, 22] });
  assert.equal(h.title, ""); // git's heading "source: [a, b]" is kept aside, not used as the title
  assert.deepEqual(allAdded("a\nb\n")[0].lines.map((l) => [l.oldNo, l.newNo]), [[null, 1], [null, 2]]);
  assert.deepEqual(allRemoved("a\nb\n")[0].lines.map((l) => [l.oldNo, l.newNo]), [[1, null], [2, null]]);
});

test("nearestHeading skips front matter and fenced code", () => {
  const text = ["---", "type: sdd", "source: [a, b]", "---", "", "# T", "", "## Sec", "", "```", "# not a heading", "```", "body", "line"].join("\n");
  assert.equal(nearestHeading(text, 14), "## Sec");
  assert.equal(nearestHeading(text, 7), "# T");
  assert.equal(nearestHeading(text, 3), "");
});

test("a real edit: numbers match the file and the title is the Markdown heading", async () => {
  const fx = plant();
  try {
    const rel = "documents/SDD/010_new.md";
    const body = ["---", "type: sdd", "source: [a, b]", "---", "", "# T", "", "## Sec", "", "line1", "line2", "line3", "line4", "line5", "line6"].join("\n") + "\n";
    put(fx.repo, rel, body);
    g(fx.repo, "add", "-A");
    g(fx.repo, "commit", "-q", "-m", "numbered");
    put(fx.repo, rel, body.replace("line4", "LINE4")); // line 13 of the file
    const review = new Review([fx.repo]);
    await review.refresh();
    const [h] = await review.diff(fx.repo, fx.repo, "uncommitted", rel);
    const changed = h.lines.find((l) => l.segments.some((s) => s.kind === "add"))!;
    assert.equal(changed.oldNo, 13);
    assert.equal(changed.newNo, 13);
    assert.equal(h.title, "## Sec"); // git alone would have said "line3" or "source: [a, b]"
  } finally {
    rmSync(fx.root, { recursive: true, force: true });
  }
});

test("vault map: a file reached through a vault link maps to the vault path; outside it does not", async () => {
  const root = mkdtempSync(path.join(tmpdir(), "chain-review-vault-"));
  try {
    const vault = path.join(root, "vault");
    const repoDocs = path.join(root, "repo", "documents");
    const worktree = path.join(root, "worktrees", "wt", "documents");
    mkdirSync(path.join(vault, ".obsidian"), { recursive: true });
    mkdirSync(path.join(vault, "0.Project_Documents"), { recursive: true });
    mkdirSync(repoDocs, { recursive: true });
    mkdirSync(worktree, { recursive: true });
    put(repoDocs, "SDD/a.md", "x\n");
    put(worktree, "SDD/a.md", "x\n"); // same name, different file — must NOT map
    put(vault, "local.md", "y\n");
    symlinkSync(repoDocs, path.join(vault, "0.Project_Documents", "repo"), "junction");
    const map = await buildVaultMap(vault);
    assert.equal(await vaultPathFor(map, path.join(repoDocs, "SDD", "a.md")), "0.Project_Documents/repo/SDD/a.md");
    assert.equal(await vaultPathFor(map, path.join(vault, "local.md")), "local.md");
    assert.equal(await vaultPathFor(map, path.join(worktree, "SDD", "a.md")), null);
  } finally {
    rmSync(root, { recursive: true, force: true });
  }
});

test("vscodeUrl keeps the drive letter and encodes spaces and Korean", () => {
  if (process.platform === "win32") {
    assert.equal(vscodeUrl("C:\\My Data\\문서\\a#b.md"), "vscode://file/C:/My%20Data/%EB%AC%B8%EC%84%9C/a%23b.md");
  } else {
    assert.equal(vscodeUrl("/home/me/My Data/a.md"), "vscode://file/home/me/My%20Data/a.md");
  }
});

test("after VSCode fails, Obsidian is pointed to when the vault reaches the file — no other app opens", () => {
  assert.equal(afterVSCodeFailure("0.Project_Documents/repo/SDD/a.md", "C:/w/repo/SDD/a.md"), "point-to-obsidian");
  // even a file the default app must never run — Obsidian can still show it
  assert.equal(afterVSCodeFailure("repo/scripts/x.ps1", "C:/w/repo/scripts/x.ps1"), "point-to-obsidian");
});

test("after VSCode fails and the vault does not reach the file, only a text file goes to the default app", () => {
  assert.equal(afterVSCodeFailure(null, "C:/wt/SDD/a.md"), "default");
  assert.equal(afterVSCodeFailure(null, "C:/wt/conf/A.YAML"), "default");
  assert.equal(afterVSCodeFailure(null, "C:/wt/scripts/x.ps1"), "refuse");
  assert.equal(afterVSCodeFailure(null, "C:/wt/scripts/x.py"), "refuse");
  assert.equal(isOpenable("a.md"), true);
  assert.equal(isOpenable("a.exe"), false);
});

// ---------- screen-text language (design DD-SK-15) ----------
// Tests assert names, not sentences. The one sentence check is «the Korean catalog says what the screen said before».

const CATALOG_DIR = path.resolve(import.meta.dirname, "..", "..", "..", "scripts", "messages");

/** The catalogs as the build carries them: every language file, chain_review.* names only. */
function carried(dir = CATALOG_DIR): Books {
  const books: Books = {};
  for (const f of readdirSync(dir)) {
    if (!f.endsWith(".json")) continue;
    books[f.slice(0, -5)] = ownNames(JSON.parse(readFileSync(path.join(dir, f), "utf8")));
  }
  return books;
}

/** Every chain_review.* name the plugin source asks for. */
function namesInSource(): Set<string> {
  const names = new Set<string>();
  const walk = (d: string) => {
    for (const e of readdirSync(d)) {
      const p = path.join(d, e);
      if (statSync(p).isDirectory()) walk(p);
      else if (p.endsWith(".ts")) {
        for (const m of readFileSync(p, "utf8").matchAll(/"(chain_review\.[a-z_]+)"/g)) names.add(m[1]);
      }
    }
  };
  walk(path.resolve(import.meta.dirname, "..", "src"));
  return names;
}

test("language: setting → editor → Korean, passing over a language with no catalog", () => {
  const books: Books = { ko: {}, en: {}, ja: {} };
  assert.equal(pickLanguage(books, "ja", "en"), "ja");
  assert.equal(pickLanguage(books, "", "en"), "en");
  assert.equal(pickLanguage(books, null, "en-GB"), "en"); // a regional value falls back to its base
  assert.equal(pickLanguage(books, "xx", "en"), "en"); // setting has no catalog → editor
  assert.equal(pickLanguage(books, "xx", "yy"), DEFAULT_LANGUAGE); // neither → Korean
  assert.equal(pickLanguage(books, undefined, null), DEFAULT_LANGUAGE);
});

test("language: a missing name comes out as the name; slots fill and unknown slots stay", () => {
  const book = { "chain_review.a": "A {x} {y}" };
  assert.equal(say(book, "chain_review.a", { x: 1 }), "A 1 {y}");
  assert.equal(say(book, "chain_review.none"), "chain_review.none");
  assert.equal(sayMsg(book, { name: "chain_review.a", args: { x: "p", y: "q" } }), "A p q");
  assert.equal(fill("{a}{a}", { a: 2 }), "22");
});

test("language: every name the source asks for is in every carried catalog", () => {
  const books = carried();
  assert.ok(books.ko && books.en, "ko and en catalogs are carried");
  const used = namesInSource();
  assert.ok(used.size > 0);
  for (const [lang, book] of Object.entries(books)) {
    for (const name of used) assert.ok(Object.hasOwn(book, name), `${lang} lacks ${name}`);
    for (const name of Object.keys(book)) assert.ok(name.startsWith(NAME_PREFIX));
  }
});

test("language: the build carries only this window's names", () => {
  assert.deepEqual(ownNames({ "chain_review.x": "1", "D1.desc": "2" }), { "chain_review.x": "1" });
});

test("language: one more catalog file adds a language with no code change", () => {
  const dir = mkdtempSync(path.join(tmpdir(), "cr-lang-"));
  try {
    for (const f of readdirSync(CATALOG_DIR)) writeFileSync(path.join(dir, f), readFileSync(path.join(CATALOG_DIR, f)));
    const zz: Record<string, string> = {};
    for (const k of Object.keys(carried().ko)) zz[k] = "ZZ " + k;
    writeFileSync(path.join(dir, "zz.json"), JSON.stringify(zz));
    const books = carried(dir);
    const lang = pickLanguage(books, "zz", null);
    assert.equal(lang, "zz");
    assert.equal(say(books[lang], "chain_review.refresh"), "ZZ chain_review.refresh");
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});

/** The screen text before the move to the catalog: name, slot values, what the screen said. */
const BEFORE_MOVE: [string, Record<string, string | number> | undefined, string][] = [
  ["chain_review.command_open", undefined, "검토 화면 열기"],
  ["chain_review.command_open_window", undefined, "검토 화면을 새 창으로"],
  ["chain_review.notice_vscode_failed", undefined, "VSCode 로 열지 못했습니다 — «Obsidian» 단추로 열 수 있습니다"],
  ["chain_review.notice_not_text", { path: "P" }, "글 파일이 아니라 열지 않습니다: P"],
  ["chain_review.notice_open_failed", { error: "E" }, "열지 못했습니다: E"],
  ["chain_review.setting_repos", undefined, "저장소"],
  ["chain_review.setting_show_all", undefined, "모든 바뀐 파일 보기"],
  ["chain_review.setting_layout", undefined, "diff 보기"],
  ["chain_review.layout_inline", undefined, "한 줄로"],
  ["chain_review.layout_split", undefined, "좌우 나란히"],
  ["chain_review.status_added", undefined, "새"],
  ["chain_review.status_modified", undefined, "고침"],
  ["chain_review.status_deleted", undefined, "지움"],
  ["chain_review.status_untracked", undefined, "새(추적 전)"],
  ["chain_review.lane_uncommitted", undefined, "미커밋"],
  ["chain_review.lane_committed", undefined, "가지의 커밋"],
  ["chain_review.view_open_failed", { error: "E" }, "검토 화면을 열지 못했다: E"],
  ["chain_review.refresh", undefined, "새로고침"],
  ["chain_review.show_all", undefined, "모든 바뀐 파일"],
  ["chain_review.open_window", undefined, "새 창으로"],
  ["chain_review.pick_document", undefined, "왼쪽에서 문서를 고르세요."],
  ["chain_review.tree_border_label", undefined, "목록 폭 — 끌거나 화살표 키"],
  ["chain_review.tree_border_title", undefined, "끌어서 목록 폭을 바꾼다 · 화살표 키 · Home 은 처음 폭"],
  ["chain_review.reading", undefined, "읽는 중…"],
  ["chain_review.no_repos", undefined, "읽을 저장소가 없습니다 — 설정에서 적으세요."],
  ["chain_review.reading_progress", { at: 1, total: 2, name: "r", sec: 3 }, "읽는 중 1/2 · r · 3초"],
  ["chain_review.read_done", { count: 2, sec: 3, time: "T" }, "저장소 2개 · 3초 · T"],
  ["chain_review.read_failed", { error: "E" }, "읽지 못했습니다: E"],
  ["chain_review.detached", undefined, "(detached)"],
  ["chain_review.worktree_label_original", { branch: "main", folder: "f" }, "main — f · 원래 폴더"],
  ["chain_review.worktree_label", { branch: "b", folder: "f" }, "b — f"],
  ["chain_review.worktree_count", { label: "L", total: 3 }, "L (3)"],
  ["chain_review.worktree_unchanged", { label: "L" }, "L · 변경 없음"],
  ["chain_review.base_note", { note: "N" }, "가지의 커밋: N"],
  ["chain_review.base_detached", undefined, "가지 없음(detached)"],
  ["chain_review.base_no_remote", undefined, "원격 없음"],
  ["chain_review.base_no_original_branch", undefined, "원래 폴더의 가지 없음"],
  ["chain_review.base_ref_missing", { ref: "R" }, "R 를 찾지 못함"],
  ["chain_review.base_no_merge_base", { ref: "R" }, "R 와 갈린 점 없음"],
  ["chain_review.lane_oversize", { lane: "미커밋", count: 9, base: "기준 없음" }, "미커밋: 파일 9개 — 기준을 확인하라(기준 없음)"],
  ["chain_review.no_base", undefined, "기준 없음"],
  ["chain_review.lane_since", { lane: "가지의 커밋", base: "origin/main" }, "가지의 커밋 (origin/main 에서 갈린 뒤)"],
  ["chain_review.lines_added", { n: 4 }, "+4줄"],
  ["chain_review.lines_removed", { n: 4 }, "−4줄"],
  ["chain_review.lines_title", { path: "a.md" }, "a.md · 줄 수"],
  ["chain_review.open_in_obsidian", undefined, "Obsidian 에서"],
  ["chain_review.open_in_vscode", undefined, "VSCode 에서"],
  ["chain_review.deleted_nothing_to_open", undefined, "지운 파일이라 열 문서가 없습니다"],
  ["chain_review.finding_vault_path", undefined, "보관함 안 자리를 찾는 중…"],
  ["chain_review.outside_vault_title", undefined, "보관함 밖 — Obsidian 이 열 수 없다(떼어 낸 작업 폴더 등)"],
  ["chain_review.in_vault", { path: "a.md" }, "보관함의 a.md"],
  ["chain_review.outside_vault", undefined, "보관함 밖 — Obsidian 이 열 수 없다"],
  ["chain_review.vscode_title", undefined, "vscode:// 주소로 연다"],
  ["chain_review.chars_added", { n: 5 }, "+5자"],
  ["chain_review.chars_removed", { n: 5 }, "−5자"],
  ["chain_review.chars_title", undefined, "더한 · 지운 글자 수(빈칸 제외)"],
  ["chain_review.no_text_change", undefined, "글의 차이가 없습니다(줄 끝이나 권한만 바뀌었을 수 있습니다)."],
  ["chain_review.range_old", { from: 1, to: 2 }, "옛 1–2"],
  ["chain_review.range_new", { from: 1, to: 2 }, "새 1–2"],
];

test("language: the Korean catalog says what the screen said before the move (the one sentence check)", () => {
  const ko = carried().ko;
  for (const [name, args, before] of BEFORE_MOVE) assert.equal(say(ko, name, args), before, name);
});

// ---------- commit history (design DD-SK-14) ----------

/** main with a side branch merged back (--no-ff), then one more commit: root → a → (b on side) → merge → c. */
function plantMerge(): { root: string; repo: string; sha: Record<string, string> } {
  const root = mkdtempSync(path.join(tmpdir(), "chain-review-hist-"));
  const repo = path.join(root, "repo");
  mkdirSync(repo);
  g(repo, "init", "-q", "-b", "main");
  const head = () => g(repo, "rev-parse", "HEAD").trim();
  const sha: Record<string, string> = {};
  put(repo, "documents/SyRS/000_SyRS.md", doc("syrs", "처음."));
  put(repo, "notes.md", "n\n");
  g(repo, "add", "-A");
  g(repo, "commit", "-q", "-m", "root");
  sha.root = head();
  put(repo, "documents/SDD/000_SDD.md", doc("sdd", "a."));
  g(repo, "add", "-A");
  g(repo, "commit", "-q", "-m", "a");
  sha.a = head();
  g(repo, "checkout", "-q", "-b", "side");
  put(repo, "documents/SyRS/000_SyRS.md", doc("syrs", "곁가지에서 고침."));
  g(repo, "add", "-A");
  g(repo, "commit", "-q", "-m", "b on side");
  sha.b = head();
  g(repo, "checkout", "-q", "main");
  put(repo, "notes.md", "n2\n");
  g(repo, "add", "-A");
  g(repo, "commit", "-q", "-m", "main moves");
  sha.m = head();
  g(repo, "merge", "-q", "--no-ff", "-m", "merge side", "side");
  sha.merge = head();
  put(repo, "documents/SDD/000_SDD.md", doc("sdd", "c."));
  g(repo, "add", "-A");
  g(repo, "commit", "-q", "-m", "c");
  sha.c = head();
  return { root, repo, sha };
}

test("history: parseLog keeps a subject with field marks inside as text", () => {
  const out = "\x1ea1\x1fp1 p2\x1fme\x1f2026-11-25T00:00:00+09:00\x1fsub\x1fject\n\x1eb2\x1f\x1fyou\x1f2026-11-24T00:00:00+09:00\x1f<b>x</b>\n";
  const cs = parseLog(out);
  assert.equal(cs.length, 2);
  assert.deepEqual(cs[0].parents, ["p1", "p2"]);
  assert.equal(cs[0].subject, "sub\x1fject");
  assert.deepEqual(cs[1].parents, []);
  assert.equal(cs[1].subject, "<b>x</b>");
});

test("history: lane layout — a merge opens a second column that closes at the branch point", () => {
  const C = (sha: string, ...parents: string[]) => ({ sha, parents, author: "", date: "", subject: sha });
  // newest first: c → merge(m, b) → m → b → a → root
  const { rows, width } = layoutGraph([C("c", "merge"), C("merge", "m", "b"), C("m", "a"), C("b", "a"), C("a", "root"), C("root")]);
  assert.equal(width, 2);
  assert.deepEqual(rows.map((r) => r.col), [0, 0, 0, 1, 0, 0]);
  assert.deepEqual(rows[1].down.sort(), [[0, 0], [0, 1]]); // merge: first parent stays, second opens column 1
  assert.deepEqual(rows[4].up.sort(), [[0, 0], [1, 0]]); // a: column 1 closes into it
  assert.deepEqual(rows[5].down, []); // root: nothing below
});

test("history: read from work folder heads and upstreams only — not origin/HEAD", async () => {
  const fx = plantMain2();
  try {
    // a commit only origin/HEAD (origin/main) reaches
    const oldMain = g(fx.repo, "rev-parse", "origin/main").trim();
    const tree = g(fx.repo, "rev-parse", `${oldMain}^{tree}`).trim();
    const stray = g(fx.repo, "commit-tree", tree, "-p", oldMain, "-m", "only on origin/main").trim();
    g(fx.repo, "update-ref", "refs/remotes/origin/main", stray);
    const rep = await collectRepo(fx.repo);
    const tips = await historyTips(fx.repo, rep.worktrees);
    assert.deepEqual(tips.map((t) => `${t.kind}:${t.label}`).sort(), ["head:fix", "head:main2", "upstream:origin/main2"]);
    const h = await readHistory(fx.repo, tips);
    assert.ok(!h.commits.some((c) => c.sha === stray), "origin/HEAD's own commit is not read");
    assert.equal(h.more, false);
  } finally {
    rmSync(fx.root, { recursive: true, force: true });
  }
});

test("history: the limit holds and says there is more", async () => {
  const fx = plantMerge();
  try {
    const rep = await collectRepo(fx.repo);
    const tips = await historyTips(fx.repo, rep.worktrees);
    const h = await readHistory(fx.repo, tips, 3);
    assert.equal(h.commits.length, 3);
    assert.equal(h.more, true);
    assert.ok(COMMIT_CAP > 3);
  } finally {
    rmSync(fx.root, { recursive: true, force: true });
  }
});

test("history: a commit compares with its first parent — merge too; a root commit with the empty tree", async () => {
  const fx = plantMerge();
  try {
    const review = new Review([fx.repo]);
    await review.refresh();
    const book = new HistoryBook(review);
    await book.load(fx.repo);
    assert.deepEqual((await book.commitFiles(fx.repo, fx.sha.merge)).map((f) => f.path), ["documents/SyRS/000_SyRS.md"]);
    const root = await book.commitFiles(fx.repo, fx.sha.root);
    assert.deepEqual(root.map((f) => `${f.status}:${f.path}:${f.chain}`), ["A:documents/SyRS/000_SyRS.md:true", "A:notes.md:false"]);
    await book.commitFiles(fx.repo, fx.sha.c); // a file list is read on expand, before its diff
    const hunks = await book.diff(fx.repo, fx.sha.c, "documents/SDD/000_SDD.md");
    assert.ok(hunks.length > 0);
    // Old and new text of a commit's file (design DD-SK-18): the root commit's file has no old side.
    const t = await book.texts(fx.repo, fx.sha.c, "documents/SDD/000_SDD.md");
    assert.ok(t.neu.length > 0);
    assert.equal((await book.texts(fx.repo, fx.sha.root, "documents/SyRS/000_SyRS.md")).old, "");
    await assert.rejects(book.texts(fx.repo, fx.sha.c, "notes.md"), PathRefused);
  } finally {
    rmSync(fx.root, { recursive: true, force: true });
  }
});

test("history: only a loaded commit and a file in its list are read", async () => {
  const fx = plantMerge();
  try {
    const review = new Review([fx.repo]);
    await review.refresh();
    const book = new HistoryBook(review);
    await assert.rejects(book.load(path.join(fx.root, "elsewhere")), PathRefused);
    await book.load(fx.repo, 2); // c and merge only
    await assert.rejects(book.commitFiles(fx.repo, fx.sha.root), PathRefused); // not loaded
    await assert.rejects(book.diff(fx.repo, fx.sha.c, "documents/SDD/000_SDD.md"), PathRefused); // list not read yet
    await book.commitFiles(fx.repo, fx.sha.c);
    await assert.rejects(book.diff(fx.repo, fx.sha.c, "notes.md"), PathRefused); // not changed in c
  } finally {
    rmSync(fx.root, { recursive: true, force: true });
  }
});

test("whole file: a wide context gives every line of the changed file, changes marked", async () => {
  const fx = plantMerge();
  try {
    const review = new Review([fx.repo]);
    await review.refresh();
    const book = new HistoryBook(review);
    await book.load(fx.repo);
    await book.commitFiles(fx.repo, fx.sha.c);
    const narrow = await book.diff(fx.repo, fx.sha.c, "documents/SDD/000_SDD.md");
    const whole = await book.diff(fx.repo, fx.sha.c, "documents/SDD/000_SDD.md", WHOLE_FILE_CONTEXT);
    assert.equal(whole.length, 1);
    assert.equal(whole[0].oldStart, 1);
    const text = g(fx.repo, "show", `${fx.sha.c}:documents/SDD/000_SDD.md`);
    const newLines = whole[0].lines.filter((l) => l.newNo !== null).length;
    assert.equal(newLines, text.split("\n").length - 1);
    assert.ok(narrow.length >= 1);
  } finally {
    rmSync(fx.root, { recursive: true, force: true });
  }
});

test("history: a commit with more files than the cap gives the count, no list", async () => {
  const fx = plantMerge();
  try {
    const review = new Review([fx.repo]);
    await review.refresh();
    const book = new HistoryBook(review);
    await book.load(fx.repo);
    assert.equal(await book.commitFiles(fx.repo, fx.sha.root, 1), 2);
    await assert.rejects(book.diff(fx.repo, fx.sha.root, "notes.md"), PathRefused);
  } finally {
    rmSync(fx.root, { recursive: true, force: true });
  }
});

test("layout: history height keeps both left panes; layout value falls back to one line", () => {
  assert.equal(clampHistoryHeight(null, 600), null);
  assert.equal(clampHistoryHeight(10, 600), MIN_PANE_HEIGHT);
  assert.equal(clampHistoryHeight(590, 600), 600 - MIN_PANE_HEIGHT);
  assert.equal(clampHistoryHeight(200, 100), MIN_PANE_HEIGHT);
  assert.equal(asLayout("whole"), "inline"); // «whole» is no longer a layout
  assert.equal(asLayout("split"), "split");
  assert.equal(asLayout("x"), "inline");
  // two choices kept apart (design DD-SK-13); the old third value moves to one line + whole file
  assert.deepEqual(viewChoices("whole", undefined), { layout: "inline", wholeFile: true });
  assert.deepEqual(viewChoices("split", true), { layout: "split", wholeFile: true });
  assert.deepEqual(viewChoices("inline", "yes"), { layout: "inline", wholeFile: false });
  assert.deepEqual(viewChoices(undefined, undefined), { layout: "inline", wholeFile: false });
});

test("screen: no createSvg gets a class string with a space (Obsidian adds it as one token and throws)", () => {
  // 2026-11-25 hand check: `cls: "cr-g cr-g-0"` on createSvg threw in classList.add and left history and diff empty.
  // Obsidian is not loaded here, so this reads the source: give several classes as an array.
  const src = readFileSync(path.resolve(import.meta.dirname, "..", "src", "view.ts"), "utf8");
  const calls = [...src.matchAll(/createSvg\([^;]*?cls:\s*(["`])([^"`]*)\1/g)];
  assert.ok(calls.length > 0, "the graph still draws with createSvg");
  for (const m of calls) assert.ok(!/\s/.test(m[2]), `createSvg cls with a space: ${m[2]}`);
});

// ---------- progress view (design DD-SK-16) ----------

const WT_DOC = [
  "---", "type: work_task", "updated: 2026-11-25", "status: draft", "---", "",
  "# 진척 — 일 X", "", "<!--tag:head_table-->", "| 항목 | 내용 |", "|---|---|",
  "| **현재 단계** | 2 — 멈춤 «X 승인» |", "| **차단 요소** | 없음 \\| 정말 |", "", "## 조정 기록", "",
  "| 날짜 | 누가 |", "|---|---|", "| 1 | 2 |", "", "## 단계", "", "| # | 단계 | 상태 |", "|:-:|---|---|",
  "| 1 | 계획 | 끝 |", "| 2 | 작업 | 진행 |", "", "## 기록", "", "본문.", "",
].join("\n");

const phaseDoc = (n: number, status: string) =>
  `---\ntype: phase\nupdated: 2026-11-25\nstatus: ${status}\n---\n\n## Phase ${n} — 일\n\n| 항목 | 내용 |\n|---|---|\n| **상태** | ${status} |\n`;

test("progress: work folders from changed paths; phase names newest first", () => {
  assert.deepEqual(
    workFoldersOf([
      "documents/Works/x/walkthrough.md",
      "documents/Works/x/work_plan.md",
      "documents/Implementation/skills/doc/feature_task/phase_02.md",
      "documents/Implementation/skills/feature_plan.md", // no Feature level
      "documents/SyRS/000.md",
      "documents/Works/README.md", // not inside a work folder
    ]),
    [
      { rel: "documents/Implementation/skills/doc", kind: "feature" },
      { rel: "documents/Works/x", kind: "works" },
    ],
  );
  assert.deepEqual(phaseNames(["phase_9.md", "phase_100.md", "notes.md", "phase_01_skeleton.md", "phase_10.md"]), [
    "phase_100.md", "phase_10.md", "phase_9.md", "phase_01_skeleton.md",
  ]);
});

test("progress: the head — title, status, updated, every head-table row, and the stage table by its heading word", () => {
  const d = parseHead("documents/Works/x/work_task.md", WT_DOC, true, ["단계", "Stages"]);
  assert.equal(d.title, "진척 — 일 X");
  assert.equal(d.status, "draft");
  assert.equal(d.updated, "2026-11-25");
  assert.deepEqual(d.head, [["항목", "내용"], ["**현재 단계**", "2 — 멈춤 «X 승인»"], ["**차단 요소**", "없음 | 정말"]]);
  assert.deepEqual(d.stage, [["#", "단계", "상태"], ["1", "계획", "끝"], ["2", "작업", "진행"]]);
  assert.equal(d.cut, false);
  assert.equal(parseHead("documents/Works/x/work_task.md", WT_DOC, true, []).stage, null); // no words → no stage table
  const cut = parseHead("documents/Works/x/work_task.md", WT_DOC.slice(0, WT_DOC.indexOf("| 2 | 작업")), false, ["단계"]);
  assert.equal(cut.cut, true); // the stage table ran into the byte cap
});

test("progress: only work_task.md and open phase files are read; closed phases and other files are not", async () => {
  const fx = plant();
  try {
    const wt = fx.wtBranch;
    put(wt, "documents/Works/x/work_task.md", WT_DOC);
    put(wt, "documents/Works/x/secret.md", "---\nstatus: draft\n---\n# 비밀\n");
    put(wt, "documents/Implementation/skills/doc/feature_task/phase_01.md", phaseDoc(1, "closed"));
    put(wt, "documents/Implementation/skills/doc/feature_task/phase_02.md", phaseDoc(2, "draft"));
    put(wt, "documents/Implementation/skills/doc/feature_plan.md", "# 계획\n");
    g(wt, "add", "-A");
    g(wt, "commit", "-q", "-m", "base docs");
    put(wt, "documents/Works/x/walkthrough.md", "# 결과\n"); // the change touches work x — work_task.md itself is unchanged
    put(wt, "documents/Implementation/skills/doc/feature_plan.md", "# 계획 고침\n");
    const before = snapshot(path.join(fx.repo, ".git"));
    const review = new Review([fx.repo]);
    await review.refresh();
    const book = new ProgressBook(review, { stageWords: ["단계"] });
    const { works } = await book.read(fx.repo, wt);
    assert.deepEqual(works.map((w) => w.folder.rel), ["documents/Implementation/skills/doc", "documents/Works/x"]);
    const feat = works[0];
    assert.deepEqual(feat.docs.map((d) => d.rel), ["documents/Implementation/skills/doc/feature_task/phase_02.md"]);
    const work = works[1];
    assert.deepEqual(work.docs.map((d) => d.rel), ["documents/Works/x/work_task.md"]);
    assert.equal(work.docs[0].stage?.length, 3);
    assert.deepEqual(snapshot(path.join(fx.repo, ".git")), before, "progress reads write nothing under .git");
    await assert.rejects(book.read(fx.repo, path.join(fx.root, "nowhere")), PathRefused);
  } finally {
    rmSync(fx.root, { recursive: true, force: true });
  }
});

test("progress: caps — documents past the count cap are counted; a missing work_task.md says so", async () => {
  const root = mkdtempSync(path.join(tmpdir(), "chain-review-prog-"));
  try {
    for (let i = 1; i <= 5; i++) put(root, `documents/Implementation/u/f/feature_task/phase_0${i}.md`, phaseDoc(i, "draft"));
    const r = await readWork(root, { rel: "documents/Implementation/u/f", kind: "feature" }, { docCap: 2 });
    assert.deepEqual(r.docs.map((d) => path.posix.basename(d.rel)), ["phase_05.md", "phase_04.md"]);
    assert.equal(r.overCap, 3);
    const none = await readWork(root, { rel: "documents/Works/gone", kind: "works" });
    assert.deepEqual(none.problem, { name: "chain_review.progress_missing", args: { why: "work_task.md" } });
    const big = await readWork(root, { rel: "documents/Implementation/u/f", kind: "feature" }, { headBytes: 40 });
    assert.ok(big.docs.every((d) => d.cut), "a head over the byte cap is marked cut");
  } finally {
    rmSync(root, { recursive: true, force: true });
  }
});

test("progress: every language of the structure-word table names the stage section, and those words find it", () => {
  const dir = path.resolve(import.meta.dirname, "..", "..", "..", "scripts", "struct_vocab");
  const words: string[] = [];
  for (const f of readdirSync(dir).filter((n) => n.endsWith(".json"))) {
    const w = wordsOf(JSON.parse(readFileSync(path.join(dir, f), "utf8"))[STAGE_NAME]);
    assert.ok(w.length > 0, `${f} lacks ${STAGE_NAME}`);
    words.push(...w);
  }
  assert.equal(parseHead("documents/Works/x/work_task.md", WT_DOC, true, words).stage?.length, 3);
  const en = WT_DOC.replace("## 단계", "## Stages");
  assert.equal(parseHead("documents/Works/x/work_task.md", en, true, words).stage?.length, 3);
});

// ---------- re-reading without «refresh» (design DD-SK-17) ----------

/** A fake clock: timers run only when the test moves time on. */
function fakeClock() {
  let now = 0;
  let id = 0;
  const due = new Map<number, { at: number; fn: () => void }>();
  const timers: Timers = {
    set: (fn, ms) => {
      due.set(++id, { at: now + ms, fn });
      return id;
    },
    clear: (h) => void due.delete(h as number),
  };
  const advance = async (ms: number) => {
    const end = now + ms;
    for (;;) {
      const next = [...due.entries()].filter(([, t]) => t.at <= end).sort((a, b) => a[1].at - b[1].at)[0];
      if (!next) break;
      now = next[1].at;
      due.delete(next[0]);
      next[1].fn();
      await new Promise((r) => setImmediate(r));
    }
    now = end;
  };
  return { timers, advance };
}

test("watch: a burst of notices gives one re-read after the quiet time; a never-ending burst still re-reads by the longest wait", async () => {
  const c = fakeClock();
  let runs = 0;
  const g = new Gatherer(async () => void runs++, 1000, 5000, c.timers);
  g.poke();
  await c.advance(500);
  g.poke();
  await c.advance(500);
  g.poke();
  await c.advance(999);
  assert.equal(runs, 0); // still inside the quiet time of the last notice
  await c.advance(1);
  assert.equal(runs, 1);
  for (let t = 0; t < 6000; t += 500) {
    g.poke(); // notices every 0.5 s never leave a quiet second
    await c.advance(500);
  }
  assert.ok(runs >= 2, "the longest wait forced a re-read during the endless burst");
  g.stop();
  g.poke();
  await c.advance(10000);
  const after = runs;
  await c.advance(10000);
  assert.equal(runs, after, "stopped — no more re-reads");
});

test("watch: re-reads never overlap — notices during one become a single «once more»", async () => {
  const c = fakeClock();
  let running = 0;
  let max = 0;
  let runs = 0;
  let release: (() => void) | null = null;
  const g = new Gatherer(
    () =>
      new Promise<void>((done) => {
        runs++;
        running++;
        max = Math.max(max, running);
        release = () => {
          running--;
          done();
        };
      }),
    100,
    1000,
    c.timers,
  );
  g.poke();
  await c.advance(100);
  assert.equal(runs, 1);
  g.poke();
  g.poke();
  g.poke(); // three notices while reading
  await c.advance(1000);
  assert.equal(runs, 1, "no second read while the first runs");
  release!();
  await new Promise((r) => setImmediate(r));
  await c.advance(100);
  assert.equal(runs, 2, "one more read after it ends, not three");
  release!();
  assert.equal(max, 1);
});

test("watch: only branch and HEAD records in the git folder, and nothing git ignores, bring a re-read", () => {
  for (const p of ["HEAD", "packed-refs", "refs/heads/main", "refs/remotes/origin/x", "worktrees/wt1/HEAD"]) assert.ok(isGitRecord(p), p);
  for (const p of ["index", "objects/ab/cd", "logs/HEAD", "worktrees/wt1/index", "FETCH_HEAD"]) assert.ok(!isGitRecord(p), p);
  const ig = ["node_modules/", "main.js"];
  assert.ok(isIgnored("node_modules/x/y.js", ig));
  assert.ok(isIgnored("main.js", ig));
  assert.ok(!isIgnored("documents/a.md", ig));
  const wt = { dir: "/r", kind: "worktree" as const, ignored: ig };
  assert.ok(noticeCounts(wt, "documents/a.md"));
  assert.ok(!noticeCounts(wt, "node_modules/x.js"));
  assert.ok(noticeCounts(wt, ".git/refs/heads/main"));
  assert.ok(!noticeCounts(wt, ".git/index"));
  assert.ok(noticeCounts(wt, null), "no file name — re-read to be safe");
  assert.ok(!noticeCounts({ dir: "/g", kind: "gitdir", ignored: [] }, "objects/x"));
});

test("watch: a real change in a work folder brings a notice; an ignored one does not; released watchers stay quiet; .git unchanged", async () => {
  const fx = plant();
  try {
    put(fx.repo, ".gitignore", "build/\n");
    mkdirSync(path.join(fx.repo, "build"));
    const places = await watchPlaces([fx.repo, fx.wtBranch]);
    assert.ok(places.some((p) => p.kind === "worktree" && p.ignored.includes("build/")));
    let pokes = 0;
    const fails: string[] = [];
    const before = snapshot(path.join(fx.repo, ".git"));
    const stop = startWatching(places, () => void pokes++, (d) => fails.push(d));
    assert.deepEqual(fails, []);
    const wait = (ms: number) => new Promise((r) => setTimeout(r, ms));
    await wait(200);
    put(fx.repo, "build/out.txt", "x");
    await wait(600);
    assert.equal(pokes, 0, "an ignored folder brings no notice");
    put(fx.wtBranch, "documents/SyRS/000_SyRS.md", doc("syrs", "또 고침."));
    for (let i = 0; i < 30 && pokes === 0; i++) await wait(100);
    assert.ok(pokes > 0, "a changed document brings a notice");
    stop();
    const n = pokes;
    put(fx.wtBranch, "documents/SyRS/000_SyRS.md", doc("syrs", "세 번째."));
    await wait(600);
    assert.equal(pokes, n, "released — no notice");
    assert.deepEqual(snapshot(path.join(fx.repo, ".git")), before, "watching wrote nothing under .git");
  } finally {
    rmSync(fx.root, { recursive: true, force: true });
  }
});

// ---------- change marks beside the scrollbar (design DD-SK-13) ----------

test("marks: row kinds — added, removed, changed (words differ on a line on both sides), unchanged", () => {
  assert.equal(rowKind(null, 3, true), "add");
  assert.equal(rowKind(4, null, true), "del");
  assert.equal(rowKind(4, 3, true), "chg");
  assert.equal(rowKind(4, 3, false), "ctx");
});

test("marks: placed by drawn-row order, touching rows of a kind joined, unchanged rows give none", () => {
  const rows = [
    { top: 0, height: 20, kind: "ctx" as const },
    { top: 20, height: 20, kind: "add" as const },
    { top: 40, height: 40, kind: "add" as const }, // a wrapped line is taller — still joined
    { top: 80, height: 20, kind: "del" as const },
    { top: 100, height: 20, kind: "ctx" as const },
    { top: 120, height: 20, kind: "chg" as const },
  ];
  const m = rulerMarks(rows, 200);
  assert.deepEqual(m.map((x) => x.kind), ["add", "del", "chg"]);
  assert.deepEqual(m.map((x) => [x.top, x.height, x.target]), [[0.1, 0.3, 20], [0.4, 0.1, 80], [0.6, 0.1, 120]]);
  assert.deepEqual(rulerMarks([], 200), []);
  assert.deepEqual(rulerMarks(rows, 0), [], "nothing drawn — no marks");
});

test("split border: the old column's share keeps both columns at their minimum; none or too narrow means half and half", () => {
  assert.equal(clampSplitRatio(null, 1000), null);
  assert.equal(clampSplitRatio(0.7, 1000), 0.7);
  assert.equal(clampSplitRatio(0.01, 1000), MIN_SPLIT_COLUMN / 1000);
  assert.equal(clampSplitRatio(0.99, 1000), 1 - MIN_SPLIT_COLUMN / 1000);
  assert.equal(clampSplitRatio(0.7, 2 * MIN_SPLIT_COLUMN - 1), null, "too narrow for both — half and half");
  assert.equal(clampSplitRatio(Number.NaN, 1000), null);
});

test("timer: an interval is cleared on the window it was started on, even after the leaf moved", () => {
  const host = (name: string, log: string[]) => ({
    setInterval: () => {
      log.push(`${name}:set`);
      return 7;
    },
    clearInterval: (id: number) => void log.push(`${name}:clear:${id}`),
  });
  const log: string[] = [];
  const main = host("main", log);
  const popout = host("popout", log);
  const t = new OwnedInterval();
  t.start(main, () => {}, 1000);
  assert.ok(t.running);
  // the leaf is now in the pop-out — stopping must still clear on the main window
  void popout;
  t.stop();
  assert.deepEqual(log, ["main:set", "main:clear:7"]);
  assert.ok(!t.running);
  t.stop(); // twice is fine
  assert.equal(log.length, 2);
});

test("layout: the reading row is found again after a re-read (design DD-SK-17)", () => {
  const P = (text: string, oldNo: number | null, newNo: number | null) => ({ text, oldNo, newNo });
  const before = [P("# Title", 1, 1), P("", 2, 2), P("first paragraph", 3, 3), P("", 4, 4), P("second paragraph", 5, 5)];
  // Nothing changed: the same row.
  assert.equal(findReadingRow(before, P("second paragraph", 5, 5)), 4);
  // Two lines added above: the same text wins over the old line number.
  const grown = [P("# Title", 1, 1), P("new line", null, 2), P("another", null, 3), P("", 2, 4), P("first paragraph", 3, 5), P("", 4, 6), P("second paragraph", 5, 7)];
  assert.equal(findReadingRow(grown, P("first paragraph", 3, 3)), 4);
  // Same text twice: the one whose line number is nearest.
  const twice = [P("same", 1, 1), P("x", 2, 2), P("same", 3, 9)];
  assert.equal(findReadingRow(twice, P("same", 8, 8)), 2);
  // The text is gone: the same new-side line number, then the same old-side line number.
  const edited = [P("# Title", 1, 1), P("rewritten", null, 3), P("old", 3, null), P("tail", 4, 4)];
  assert.equal(findReadingRow(edited, P("first paragraph", 3, 3)), 1);
  assert.equal(findReadingRow([P("a", 7, null), P("b", 9, 9)], P("gone", 7, null)), 0);
  // Neither: the nearest line number.
  assert.equal(findReadingRow([P("a", 1, 1), P("b", 10, 10), P("c", 20, 20)], P("gone", 12, 12)), 1);
  // A blank line is not matched by its text.
  assert.equal(findReadingRow([P("", 1, 1), P("x", 2, 2), P("", 30, 30)], P("", 29, 29)), 2);
  // No rows: nothing to put back.
  assert.equal(findReadingRow([], P("x", 1, 1)), -1);
});

test("worddiff: an added or removed empty line of a new or deleted file has a number on one side only", () => {
  // Measured 2026-11-25: a kept empty line is " " then «~»; an added or removed one is a bare «~».
  const added = ["--- /dev/null", "+++ b/new.md", "@@ -0,0 +1,5 @@", "+x", "~", "~", "+y", "~", "~", "+z", "~", ""].join("\n");
  const [a] = parsePorcelain(added);
  assert.deepEqual(a.lines.map((l) => [l.oldNo, l.newNo]), [[null, 1], [null, 2], [null, 3], [null, 4], [null, 5]]);
  assert.deepEqual(hunkRange(a), { old: null, new: [1, 5] });
  const removed = ["--- a/old.md", "+++ /dev/null", "@@ -1,5 +0,0 @@", "-x", "~", "~", "-y", "~", "~", "-z", "~", ""].join("\n");
  const [r] = parsePorcelain(removed);
  assert.deepEqual(r.lines.map((l) => [l.oldNo, l.newNo]), [[1, null], [2, null], [3, null], [4, null], [5, null]]);
  assert.deepEqual(hunkRange(r), { old: [1, 5], new: null });
  // A kept empty line stays on both sides.
  const kept = ["@@ -1,3 +1,3 @@", " a", "~", " ", "~", "-b", "+c", "~", ""].join("\n");
  const [k] = parsePorcelain(kept);
  assert.deepEqual(k.lines.map((l) => [l.oldNo, l.newNo]), [[1, 1], [2, 2], [3, 3]]);
});

// ---------- the rendered form (design DD-SK-18) ----------

test("mdtree: blocks of the fixed kinds; raw HTML, embeds and images stay text", () => {
  const text = [
    "---", "type: sdd", "---", "", "# Title <!--t123456789012-->", "", "first line", "second line", "",
    "- one", "  - two", "1. three", "", "| a | b |", "|---|---|", "| x<br>y | p \\| q |", "",
    "> [!NOTE] Look", "> plain quote", "", "```js", "# not a heading", "```", "", "---", "",
    "<script>alert(1)</script> ![[other]] ![img](https://x/y.png) [link](a.md) **bold** *em* `code`",
  ].join("\n") + "\n";
  const b = parseBlocks(text);
  assert.deepEqual(b.map((x) => x.kind), ["front", "heading", "para", "item", "item", "item", "row", "row", "quote", "quote", "code", "hr", "para"]);
  assert.equal(b[1].level, 1);
  assert.deepEqual(b[1].inline!.map((x) => x.k), ["text", "anchor"]);
  assert.deepEqual([b[2].from, b[2].to], [7, 8]);
  assert.deepEqual(b.slice(3, 6).map((x) => [x.depth, x.ordered]), [[0, false], [1, false], [0, true]]);
  assert.equal(b[6].header, true);
  assert.deepEqual([b[6].from, b[6].to], [14, 15]); // the separator belongs to the header row
  assert.equal(b[6].table, b[7].table);
  assert.deepEqual(b[7].cells![0].map((x) => x.k), ["text", "br", "text"]); // <br> in a cell is a line break
  assert.deepEqual(textPieces({ ...b[7], cells: [b[7].cells![1]] }).map((p) => p.text).join(""), "p | q");
  assert.equal(b[8].callout, "note");
  assert.equal(b[10].lang, "js");
  const last = b[12].inline!;
  // Only the fixed kinds: the script tag, the embed and the image are text; the link keeps its address beside.
  assert.equal(last[0].k, "text");
  assert.ok((last[0] as { text: string }).text.startsWith("<script>alert(1)</script> ![[other]] ![img](https://x/y.png) "));
  assert.deepEqual(last.filter((x) => x.k !== "text").map((x) => x.k), ["link", "strong", "em", "code"]);
  assert.equal((last.find((x) => x.k === "link") as { href: string }).href, "a.md");
  // The heading list leaves the code block's «#» line and the front matter out.
  assert.deepEqual(headingList(b, text).map((h) => [h.level, h.line]), [[1, 5]]);
});

test("mdtree: changes laid on the rendered form — a table cell word, a removed paragraph, a marks-only change", () => {
  const oldText = ["# A", "", "| k | v |", "|---|---|", "| x | old word |", "", "## B", "", "gone one", "gone two", "", "plain text here", ""].join("\n");
  const newText = ["# A", "", "| k | v |", "|---|---|", "| x | new word |", "", "## B", "", "plain **text** here", ""].join("\n");
  const plan = renderPlan(oldText, newText);
  const changed = plan.groups.filter((g) => g.kind === "changed");
  assert.ok(changed.length >= 2);
  // The table row: the changed word is coloured on each side.
  const row = changed.flatMap((g) => (g.kind === "changed" ? g.neu : [])).find((b) => b.kind === "row")!;
  const cell = textPieces(row).find((p) => p.text.includes("new"))!;
  assert.deepEqual(marksIn(cell, plan.newSide.marks).map((r) => cell.text.slice(r.from, r.to)), ["new"]);
  const oldRow = changed.flatMap((g) => (g.kind === "changed" ? g.old : [])).find((b) => b.kind === "row")!;
  const oldCell = textPieces(oldRow).find((p) => p.text.includes("old"))!;
  assert.deepEqual(marksIn(oldCell, plan.oldSide.marks).map((r) => oldCell.text.slice(r.from, r.to)), ["old"]);
  // The removed paragraph is an old block only; the paragraph that only gained «**» still sits in a changed group,
  // old above new — coloured as changed with no note beside it (design DD-SK-18 · 2026-11-26 «(가) 색은 그대로»).
  const olds = changed.flatMap((g) => (g.kind === "changed" ? g.old : []));
  assert.ok(olds.some((b) => b.kind === "para" && b.from === 9 && b.to === 10));
  const bolded = changed.find((g) => g.kind === "changed" && g.neu.some((b) => b.kind === "para" && b.inline?.some((x) => x.k === "strong")));
  assert.ok(bolded && bolded.kind === "changed" && bolded.old.some((b) => b.kind === "para"));
  assert.equal("markupOnly" in plan, false);
  // Both headings' sections hold a change.
  assert.deepEqual(plan.headings.map((h) => [h.level, h.changed]), [[1, true], [2, true]]);
  // The old side is the old text itself — git's word diff glued «gone two» and «plain text here» into one line.
  assert.equal(plan.oldSide.text, oldText.replace(/\n$/, ""));
});

test("mdtree: strikethrough is a fixed kind — heading, paragraph, table cell, inside bold (design DD-SK-18 · 2026-12-03 Q-555)", () => {
  const text = [
    "### ~~SR-0124~~ · 옛 요구 (2026-11-30 철회) [SR-0124]<!--t123456789012-->", "",
    "**요구**: ~~옛 문장~~ — 철회 사유.", "",
    "| a | b |", "|---|---|", "| ~~x~~ | y |", "",
    "**~~굵은 취소~~** 와 ~~**취소 굵게**~~", "",
  ].join("\n") + "\n";
  const b = parseBlocks(text);
  // The heading: the ID is struck through, the anchor stays an anchor after it.
  const h = b.find((x) => x.kind === "heading")!.inline!;
  assert.equal(h[0].k, "del");
  assert.deepEqual(textPieces({ kind: "para", inline: [h[0]] } as never).map((p) => p.text), ["SR-0124"]);
  assert.ok(h.some((x) => x.k === "anchor"));
  // The paragraph: strong label, then the struck sentence.
  const p = b.filter((x) => x.kind === "para")[0].inline!;
  assert.deepEqual(p.map((x) => x.k), ["strong", "text", "del", "text"]);
  // A table cell.
  const row = b.filter((x) => x.kind === "row")[1];
  assert.equal(row.cells![0][0].k, "del");
  // Bold and strikethrough nest either way.
  const mix = b.filter((x) => x.kind === "para")[1].inline!;
  assert.equal(mix[0].k, "strong");
  assert.equal((mix[0] as { children: Array<{ k: string }> }).children[0].k, "del");
  const last = mix[mix.length - 1] as { k: string; children: Array<{ k: string }> };
  assert.equal(last.k, "del");
  assert.equal(last.children[0].k, "strong");
});

test("mdtree: what is not strikethrough stays text — single tilde, unclosed, spaced marks, code, crossing lines (design DD-SK-18 · Q-555)", () => {
  const kinds = (s: string) => parseInline(s, 0, 0, false).map((x) => x.k);
  // A single tilde is a range mark (`SR-10`~`SR-12`), never strikethrough.
  assert.deepEqual(kinds("SR-10~SR-12 그리고 ~약~"), ["text"]);
  // Unclosed, or a space just inside a mark: stays text.
  assert.deepEqual(kinds("~~열림만 있다"), ["text"]);
  assert.deepEqual(kinds("~~ 띄움 ~~"), ["text"]);
  assert.deepEqual(kinds("~~~~"), ["text"]);
  // Inside code it is code.
  assert.deepEqual(parseInline("`~~a~~`", 0, 0, false).map((x) => x.k), ["code"]);
  // Across two source lines it stays text on both — the known limit.
  const b = parseBlocks("~~첫 줄\n둘째 줄~~\n");
  assert.ok(b.every((x) => (x.inline ?? []).every((y) => y.k !== "del")));
});

test("mdtree: a change inside strikethrough is coloured like any other word (design DD-SK-18 · Q-555)", () => {
  const oldText = ["**요구**: ~~옛 문장~~ 그대로.", ""].join("\n");
  const newText = ["**요구**: ~~새 문장~~ 그대로.", ""].join("\n");
  const plan = renderPlan(oldText, newText);
  const neu = plan.groups.flatMap((g) => (g.kind === "changed" ? g.neu : []));
  const piece = neu.flatMap((blk) => textPieces(blk)).find((p) => p.text.includes("새"))!;
  assert.ok(piece, "the struck text is walked by textPieces");
  assert.deepEqual(marksIn(piece, plan.newSide.marks).map((r) => piece.text.slice(r.from, r.to)), ["새"]);
});

test("mdtree: the engine's own comparison — lines by Myers, words inside a changed pair", () => {
  // A removed empty line and two added ones in one run (the case git's word diff cannot number — Phase 293 · 294).
  const { order } = diffTexts(["p", "", "q", ""].join("\n"), ["p", "q", "", "", "r", ""].join("\n"));
  assert.deepEqual(order.map((o) => [o.oldNo, o.newNo, o.changed]), [[1, 1, false], [2, null, true], [3, 2, false], [null, 3, true], [null, 4, true], [null, 5, true]]);
  assert.deepEqual(diffLines(["a", "b", "c"], ["a", "x", "c"]), ["eq", "del", "add", "eq"]);
  // Words: the common run is kept; neighbouring changed words join across the space between them.
  const w = diffWords("keep the old two words end", "keep the brand new words end");
  assert.deepEqual(w.old.map((r) => "keep the old two words end".slice(r.from, r.to)), ["old two"]);
  assert.deepEqual(w.neu.map((r) => "keep the brand new words end".slice(r.from, r.to)), ["brand new"]);
  // Empty texts and an untouched text.
  assert.deepEqual(diffTexts("", "a\n").order.map((o) => [o.oldNo, o.newNo]), [[null, 1]]);
  assert.equal(diffTexts("a\nb\n", "a\nb\n").order.every((o) => !o.changed), true);
});

test("worddiff: line numbers from the old and new text — glued rows and mixed empty lines (Phase 294)", () => {
  const dir = mkdtempSync(path.join(tmpdir(), "cr-num-"));
  try {
    const cases: Array<[string, string]> = [
      // a removed line glued to the changed line under it (git leaves the removed line breaks out)
      [["# A", "", "## B", "", "gone one", "gone two", "", "plain text here", "tail", ""].join("\n"), ["# A", "", "## B", "", "plain **text** here", "tail", ""].join("\n")],
      // an empty line removed in one place and two added in another — bare rows of both kinds in one hunk
      [["p", "", "q", "end", ""].join("\n"), ["p", "q", "", "", "r", "end", ""].join("\n")],
    ];
    for (const [oldText, newText] of cases) {
      writeFileSync(path.join(dir, "old.md"), oldText);
      writeFileSync(path.join(dir, "new.md"), newText);
      let out = "";
      try {
        execFileSync("git", ["-c", "core.autocrlf=false", "diff", "--no-index", ...wordDiffArgs(1_000_000), "old.md", "new.md"], { cwd: dir, encoding: "utf8" });
      } catch (e) {
        out = (e as { stdout: string }).stdout; // --no-index exits 1 when the files differ
      }
      const raw = parsePorcelain(out);
      const fixed = renumber(raw, oldText, newText);
      const oldRows = oldText.replace(/\n$/, "").split("\n");
      const newRows = newText.replace(/\n$/, "").split("\n");
      for (const l of fixed[0].lines) {
        const o = l.segments.filter((g) => g.kind !== "add").map((g) => g.text).join("");
        const n = l.segments.filter((g) => g.kind !== "del").map((g) => g.text).join("");
        // Each numbered row starts at the line its number says; the last row of each side is the file's last line.
        if (l.oldNo !== null) assert.ok(o.startsWith(oldRows[l.oldNo - 1]), `old ${l.oldNo}: ${o}`);
        if (l.newNo !== null) assert.ok(n.startsWith(newRows[l.newNo - 1]), `new ${l.newNo}: ${n}`);
      }
      const lastOld = Math.max(...fixed[0].lines.map((l) => l.oldNo ?? 0));
      const lastNew = Math.max(...fixed[0].lines.map((l) => l.newNo ?? 0));
      assert.equal(lastOld, oldRows.length);
      assert.equal(lastNew, newRows.length);
      // The words are what git gave — untouched.
      assert.deepEqual(fixed[0].lines.map((l) => l.segments), raw[0].lines.map((l) => l.segments));
    }
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});

test("open: links of the rendered form are sorted from the address alone (design DD-SK-18 · SR-244)", () => {
  const doc = "documents/Works/x/work_plan.md";
  assert.deepEqual(classifyLink("../../Project_Task.md", doc, false), { kind: "file", rel: "documents/Project_Task.md", heading: null });
  assert.deepEqual(classifyLink("work_task.md#단계", doc, false), { kind: "file", rel: "documents/Works/x/work_task.md", heading: "단계" });
  assert.deepEqual(classifyLink("%EA%B3%84%ED%9A%8D.md", doc, false), { kind: "file", rel: "documents/Works/x/계획.md", heading: null });
  assert.deepEqual(classifyLink("#1. 배경", doc, false), { kind: "heading", heading: "1. 배경" });
  assert.deepEqual(classifyLink("https://example.com/a", doc, false), { kind: "url", url: "https://example.com/a" });
  for (const bad of ["javascript:alert(1)", "file:///C:/x.md", "obsidian://open?x"]) assert.deepEqual(classifyLink(bad, doc, false), { kind: "refuse", reason: "scheme" });
  assert.deepEqual(classifyLink("../../../../../etc/passwd.md", doc, false), { kind: "refuse", reason: "outside" });
  assert.deepEqual(classifyLink("../../../scripts/run.ps1", doc, false), { kind: "refuse", reason: "not_text" });
  assert.deepEqual(classifyLink("work_task.md", doc, true), { kind: "refuse", reason: "commit" });
  assert.deepEqual(classifyLink("  ", doc, false), { kind: "refuse", reason: "empty" });
});

test("review: the queue document of a chosen work folder — on disk, per folder, missing, refused, cut at a line end (DD-SK-19)", async () => {
  const fx = plant();
  try {
    put(fx.repo, "documents/Project_Task.md", "# 원래\n\n| a | b |\n");
    g(fx.repo, "add", "documents/Project_Task.md");
    g(fx.repo, "commit", "-q", "-m", "queue");
    put(fx.repo, "documents/Project_Task.md", "# 원래\n\n| a | b |\n| 미커밋 | 줄 |\n"); // an uncommitted edit shows
    put(fx.wtBranch, "documents/Project_Task.md", "# 가지\n"); // the branch folder has its own
    const gitDir = path.join(fx.repo, ".git");
    const review = new Review([fx.repo]);
    await review.refresh();
    const before = snapshot(gitDir);
    assert.ok((await review.queueText(fx.repo, fx.repo))!.text.includes("| 미커밋 | 줄 |"));
    assert.equal((await review.queueText(fx.repo, fx.wtBranch))!.text, "# 가지\n");
    unlinkSync(path.join(fx.wtBranch, "documents/Project_Task.md"));
    assert.equal(await review.queueText(fx.repo, fx.wtBranch), null); // none there
    await assert.rejects(review.queueText(fx.repo, fx.root), PathRefused); // not a work folder git lists
    await assert.rejects(review.queueText(path.join(fx.root, "other"), fx.repo), PathRefused);
    // Over the cap: cut at the last line end before it.
    const line = "x".repeat(99) + "\n";
    put(fx.repo, "documents/Project_Task.md", line.repeat(Math.ceil(QUEUE_READ_CAP / line.length) + 5));
    const big = (await review.queueText(fx.repo, fx.repo))!;
    assert.equal(big.cut, true);
    assert.ok(big.text.length <= QUEUE_READ_CAP && big.text.endsWith("\n"));
    assert.deepEqual([...snapshot(gitDir).entries()].sort(), [...before.entries()].sort()); // nothing written
  } finally {
    rmSync(fx.root, { recursive: true, force: true });
  }
});

test("layout: the heading list's width keeps its minimum and the body's (design DD-SK-13 border norm)", () => {
  assert.equal(clampTocWidth(null, 1000), null); // never moved / Home → the default width
  assert.equal(clampTocWidth(50, 1000), MIN_TOC_WIDTH);
  assert.equal(clampTocWidth(300, 1000), 300);
  assert.equal(clampTocWidth(900, 1000), 1000 - MIN_DIFF_WIDTH); // the body keeps its minimum
  assert.equal(clampTocWidth(200, 300), MIN_TOC_WIDTH); // too narrow for both — the list keeps its minimum
});

test("editor colouring: added and changed lines, words, deleted blocks above the new run (design DD-SK-21)", () => {
  const oldText = "# 제목\n하나\n둘 옛 글\n셋\n넷\n";
  const newText = "# 제목\n하나\n둘 새 글\n더한 줄\n넷\n";
  const p = editPlan(oldText, newText, null);
  assert.deepEqual([...p.changed], [3, 4]); // «둘» and «셋» → «둘 새 글» and «더한 줄» — paired in order
  assert.deepEqual([...p.added], []);
  assert.deepEqual(p.newMarks.get(3), [{ from: 2, to: 3 }]); // only «새» is coloured on the changed line
  assert.deepEqual(p.deleted, [{ before: 3, lines: [
    { no: 3, text: "둘 옛 글", marks: [{ from: 2, to: 3 }] },
    { no: 4, text: "셋", marks: [{ from: 0, to: 1 }] },
  ] }]);
  assert.deepEqual(p.folds, []); // «whole file» — nothing folds
  assert.deepEqual([p.oldGaps, p.newGaps], [[], []]); // two for two — level without gaps
  assert.deepEqual([p.added_chars, p.removed_chars], [1 + 4, 1 + 1]);
});

test("editor colouring: side-by-side gaps keep the same line level in both columns (design DD-SK-21 · answer (ii))", () => {
  const p = editPlan("가\n나\n다\n", "가\n새1\n새2\n새3\n다\n", null);
  assert.deepEqual([...p.changed, ...p.added], [2, 3, 4]); // «나» pairs with «새1»; «새2» · «새3» are added
  assert.deepEqual(p.oldGaps, [{ before: 3, count: 2 }]); // two empty lines in the old column before «다»
  assert.deepEqual(p.newGaps, []);
  const q = editPlan("가\n나\n다\n라\n", "가\n라\n", null);
  assert.deepEqual(q.deleted, [{ before: 2, lines: [{ no: 2, text: "나", marks: [{ from: 0, to: 1 }] }, { no: 3, text: "다", marks: [{ from: 0, to: 1 }] }] }]);
  assert.deepEqual(q.newGaps, [{ before: 2, count: 2 }]); // the editor gets two empty lines where the old ones were
  const end = editPlan("가\n나\n", "가\n", null);
  assert.deepEqual(end.deleted, [{ before: 2, lines: [{ no: 2, text: "나", marks: [{ from: 0, to: 1 }] }] }]); // at the end
});

test("editor colouring: unchanged runs fold to three lines each side unless «whole file» (design DD-SK-21)", () => {
  const rows = (n: number, w: string) => Array.from({ length: n }, (_, i) => `${w}${i + 1}`);
  const before = [...rows(10, "위"), "옛", ...rows(10, "아래")].join("\n") + "\n";
  const after = [...rows(10, "위"), "새", ...rows(10, "아래")].join("\n") + "\n";
  const p = editPlan(before, after);
  // Top run 1–10 keeps lines 8–10; bottom run 12–21 keeps 12–14. No lines kept beyond the file's ends.
  assert.deepEqual(p.folds, [{ from: 1, to: 10 - EDIT_CONTEXT, oldFrom: 1 }, { from: 12 + EDIT_CONTEXT, to: 21, oldFrom: 12 + EDIT_CONTEXT }]);
  assert.deepEqual(editPlan(before, after, null).folds, []); // «whole file» on
  assert.deepEqual(editPlan(before, before).folds, []); // nothing changed — nothing folds, the whole text stays open
  const short = editPlan("가\n나\n다\n라\n", "가\n나\n다\n마\n");
  assert.deepEqual(short.folds, []); // three lines above the change — nothing left to fold
});

test("editor opened from the rendered form does not fold, whatever «whole file» says (design DD-SK-21 · Q-552)", () => {
  assert.equal(editWhole(false, false), false); // raw view, «whole file» off — fold
  assert.equal(editWhole(true, false), true); // raw view, «whole file» on
  assert.equal(editWhole(false, true), true); // rendered form — always the whole file, «whole file» is locked
  assert.equal(editWhole(true, true), true);
  const rows = (n: number, w: string) => Array.from({ length: n }, (_, i) => `${w}${i + 1}`);
  const before = [...rows(10, "위"), "옛", ...rows(10, "아래")].join("\n") + "\n";
  const after = [...rows(10, "위"), "새", ...rows(10, "아래")].join("\n") + "\n";
  const plan = (wholeFile: boolean, rendered: boolean) => editPlan(before, after, editWhole(wholeFile, rendered) ? null : EDIT_CONTEXT);
  assert.deepEqual(plan(false, true).folds, []); // the reported fault: folds appeared here
  assert.equal(plan(false, false).folds.length, 2); // turning the rendered form off follows «whole file» again
});

test("rendered form: a changed table row gets its whole table's column widths (design DD-SK-18)", () => {
  const head = "| 날짜 | 누가 | 무엇 |\n|---|---|---|\n";
  const oldText = `# 표\n\n${head}| 1 | 가 | 짧은 글 |\n| 2 | 나 | 옛 줄 |\n| 3 | 다 | 그대로 |\n`;
  const newText = `# 표\n\n${head}| 1 | 가 | 짧은 글 |\n| 2 | 나 | 아주 길게 늘어난 새 줄의 글 |\n| 3 | 다 | 그대로 |\n`;
  const plan = renderPlan(oldText, newText);
  const changed = plan.groups.find((g) => g.kind === "changed");
  assert.ok(changed && changed.kind === "changed" && changed.old.length === 1 && changed.neu.length === 1);
  const cols = tableColumns(plan.groups);
  const rows = plan.groups.flatMap((g) => (g.kind === "same" ? g.blocks : [...g.old, ...g.neu])).filter((b) => b.kind === "row");
  assert.equal(rows.length, 5); // header, 1, old 2, new 2, 3 — drawn in three pieces
  const first = cols.get(rows[0])!;
  for (const r of rows) assert.deepEqual(cols.get(r), first, `row at line ${r.from}`);
  assert.equal(first.length, 3);
  assert.ok(Math.abs(first.reduce((a, x) => a + x.share, 0) - 100) < 1e-9);
  assert.ok(first[2].share > first[0].share); // the text column is wider than the date column
  // A table removed whole (no new rows beside it, nothing around) keeps its own widths.
  const gone = tableColumns(renderPlan("| a | b |\n|---|---|\n| 1 | 2 |\n", "").groups);
  assert.equal(gone.size, 2);
});

test("rendered form: a table's separator line is never drawn as a row (design DD-SK-18)", () => {
  const cellText = (b: { cells?: Array<Array<{ text?: string }>> }) =>
    (b.cells ?? []).map((c) => c.map((x) => x.text ?? "").join("")).join("|");
  for (const sep of ["|:-:|---|---|", "|--:|---|:--:|", "|:--|-|--:|", "| - | - | - |", "|---|---|---|"]) {
    const table = `| a | b | c |\n${sep}\n| 1 | 2 | 3 |\n| - | - | - |\n`;
    const rows = parseBlocks(table).filter((b) => b.kind === "row");
    assert.equal(rows.length, 3, sep); // header, «1 2 3», and the lone-dash data row
    assert.equal(rows[0].header, true, sep);
    assert.equal(rows[0].to, 2, sep); // the separator belongs to the header
    assert.equal(rows.filter((b) => b.header).length, 1, sep);
    assert.equal(cellText(rows[2]), "-|-|-", sep); // a data row of lone dashes below the separator stays a row
    // Unchanged and changed tables alike: no drawn row is the separator.
    for (const [o, n] of [[table, table], [table, table.replace("| 1 | 2 | 3 |", "| 1 | 2 | 새 |")]]) {
      const plan = renderPlan(o, n);
      const drawn = plan.groups.flatMap((g) => (g.kind === "same" ? g.blocks : [...g.old, ...g.neu])).filter((b) => b.kind === "row");
      assert.ok(!drawn.some((b) => b.from === 2), `${sep} — separator line drawn as a row`);    }
  }
  // A line after a table that only looks like a separator but is a rule («---») does not make a header.
  const ruled = parseBlocks("| x | y |\n---\n");
  assert.equal(ruled.filter((b) => b.kind === "row" && b.header).length, 0);
});

test("queue tab: the last pressed in the lists picks the work folder (design DD-SK-19)", () => {
  const originals: Record<string, string> = { "/r/a": "/r/a", "/r/b": "/r/b" };
  const originalOf = (repo: string) => originals[repo] ?? null;
  const wtA2 = { repo: "/r/a", worktree: "/w/a-2" };
  // Nothing chosen yet: a work folder line, a repository line, a document, a commit each pick something.
  assert.deepEqual(nextQueueFolder(null, { kind: "worktree", repo: "/r/a", worktree: "/w/a-2" }, originalOf), wtA2);
  assert.deepEqual(nextQueueFolder(null, { kind: "repo", repo: "/r/b" }, originalOf), { repo: "/r/b", worktree: "/r/b" });
  assert.deepEqual(nextQueueFolder(null, { kind: "document", repo: "/r/a", worktree: "/w/a-2" }, originalOf), wtA2);
  assert.deepEqual(nextQueueFolder(null, { kind: "commit", repo: "/r/a" }, originalOf), { repo: "/r/a", worktree: "/r/a" });
  // A repository line always goes to the original work folder, even over another folder of the same repository.
  assert.deepEqual(nextQueueFolder(wtA2, { kind: "repo", repo: "/r/a" }, originalOf), { repo: "/r/a", worktree: "/r/a" });
  // A commit of the same repository keeps the chosen folder; another repository's commit takes its original folder.
  assert.deepEqual(nextQueueFolder(wtA2, { kind: "commit", repo: "/r/a" }, originalOf), wtA2);
  assert.deepEqual(nextQueueFolder(wtA2, { kind: "commit", repo: "/r/b" }, originalOf), { repo: "/r/b", worktree: "/r/b" });
  // The last pressed wins: a work folder line after a repository line.
  const afterRepo = nextQueueFolder(null, { kind: "repo", repo: "/r/a" }, originalOf);
  assert.deepEqual(nextQueueFolder(afterRepo, { kind: "worktree", repo: "/r/a", worktree: "/w/a-2" }, originalOf), wtA2);
  // An unknown original: a repository line keeps what was chosen, a commit with nothing to keep gives nothing.
  assert.deepEqual(nextQueueFolder(wtA2, { kind: "repo", repo: "/r/x" }, originalOf), wtA2);
  assert.equal(nextQueueFolder(null, { kind: "commit", repo: "/r/x" }, originalOf), null);
});

test("history pane: the last pressed in the tree picks the repository (design DD-SK-14)", () => {
  // A repository line, a work folder line and a document each give their repository — over another one too.
  assert.equal(nextHistoryRepo(null, { kind: "repo", repo: "/r/b" }), "/r/b");
  assert.equal(nextHistoryRepo("/r/a", { kind: "worktree", repo: "/r/b", worktree: "/w/b-2" }), "/r/b");
  assert.equal(nextHistoryRepo("/r/a", { kind: "document", repo: "/r/b", worktree: "/w/b-2" }), "/r/b");
  // Another line of the same repository gives the same repository (the view then does not re-read).
  assert.equal(nextHistoryRepo("/r/a", { kind: "worktree", repo: "/r/a", worktree: "/w/a-2" }), "/r/a");
  // A document from commit history keeps the shown repository; with nothing shown yet it stays unset.
  assert.equal(nextHistoryRepo("/r/a", { kind: "commit", repo: "/r/a" }), "/r/a");
  assert.equal(nextHistoryRepo(null, { kind: "commit", repo: "/r/a" }), null);
});

test("progress tab: a head-table cell parses into the rendered form's pieces (design DD-SK-16 · SR-246)", () => {
  const text = [
    "---",
    "type: phase",
    "status: draft",
    "---",
    "",
    "## Phase 9 — 예 (2026-11-26)",
    "",
    "| 항목 | 내용 |",
    "|------|------|",
    "| **상위** | [계획서](../feature_plan.md)<!--r682138365086--> · 설계 [DD-SK-19]<!--r437622590010--> |",
    "| **변경 대상** | `view.ts` · `layout.ts` |",
    "",
  ].join("\n");
  const doc = parseHead("x/feature_task/phase_9.md", text, true, ["단계"]);
  assert.ok(doc.head);
  const [head, upper, files] = doc.head!;
  assert.deepEqual(head, ["항목", "내용"]);
  // «**상위**» is strong; the cell beside it holds a link, a reference anchor and an alias with its anchor.
  assert.equal(parseInline(upper[0], 0, 0, true)[0].k, "strong");
  const cell = parseInline(upper[1], 0, 0, true);
  const kinds = cell.map((x) => x.k);
  assert.ok(kinds.includes("link"));
  assert.equal(kinds.filter((k) => k === "anchor").length, 2);
  const link = cell.find((x) => x.k === "link") as Extract<(typeof cell)[number], { k: "link" }>;
  assert.equal(link.href, "../feature_plan.md");
  // Inline code stays code — not a link, not plain text.
  assert.deepEqual(parseInline(files[1], 0, 0, true).filter((x) => x.k === "code").map((x) => (x as { text: string }).text), ["view.ts", "layout.ts"]);
});

test("rendered form: a short head column keeps its longest word beside a long path (design DD-SK-18 · 2026-11-26)", () => {
  assert.equal(textWidth("항목"), 4);
  assert.equal(textWidth("a b"), 3);
  const paths = Array.from({ length: 12 }, (_, i) => `\`obsidian/chain-review/src/part_${i}.ts\``).join(" · ");
  const text = `| 항목 | 내용 |\n|------|------|\n| **변경 대상** | ${paths} |\n| **상위** | [계획서](../feature_plan.md)<!--r682138365086--> |\n`;
  const plan = renderPlan(text, text);
  const cols = tableColumns(plan.groups);
  const widths = [...cols.values()][0];
  assert.equal(widths.length, 2);
  // «변경» · «대상» are 4 columns each, the whole «변경 대상» 9 — the head column gets at least its longest word's
  // share against a capped long column, so no word is split letter by letter.
  const share = (100 * textWidth("변경")) / (textWidth("변경") + TABLE_CELL_CAP);
  assert.ok(widths[0].share >= share, `head column ${widths[0].share.toFixed(1)}% < ${share.toFixed(1)}%`);
  assert.ok(widths[0].share >= (100 * 9) / (9 + TABLE_CELL_CAP) - 1e-9); // its whole text, counted in screen columns
  assert.ok(widths[1].share > widths[0].share);
  assert.equal(widths[0].min, textWidth("변경")); // its longest word, apart from its share
});

test("rendered form: a short column keeps its word in pixels however narrow the box (Phase 298 · 2026-11-26 hand check)", () => {
  // The shape of the case table in SDD_skills §5.5.4<!--r682768128807--> (055_coordinate.md): a short head column beside four long ones. As a share alone «case» got 2.4% — 15px in half a
  // pane, one letter per line.
  const long = "사람이 여는 문 · 시작(사람의 말 · 카드) · 자리(작업 폴더를 사람이 말한다) · 권한(작업자 창에서 승인)";
  const text = `| case | 길 | 환경 | 문 | 누가 |\n|:-:|---|---|---|---|\n| 1 | ${long} | ${long} | ${long} | ${long} |\n`;
  const plan = renderPlan(text, text);
  const widths = [...tableColumns(plan.groups).values()][0];
  assert.equal(widths[0].min, 4); // «case»
  assert.ok(widths[0].share < 5);
  const colPx = 8;
  const floor = (i: number) => widths[i].min * colPx + TABLE_CELL_PAD_PX;
  for (const box of [600, 1200]) {
    const px = fitColumns(widths, box, colPx);
    assert.ok(px[0] >= floor(0) - 1e-9, `box ${box}: «case» ${px[0].toFixed(1)}px < ${floor(0)}px`);
    px.forEach((x, i) => assert.ok(x >= floor(i) - 1e-9, `box ${box}: column ${i}`));
    const sum = px.reduce((a, x) => a + x, 0);
    if (widths.reduce((a, _, i) => a + floor(i), 0) <= box) assert.ok(Math.abs(sum - box) < 1e-6); // fills the box
    assert.ok(px[1] > px[0]); // a long column still gets more by its share
  }
  // Minimums wider than the box: every column at its minimum — the table is wider and scrolls sideways.
  const tight = fitColumns(widths, 100, colPx);
  tight.forEach((x, i) => assert.equal(x, floor(i)));
  // Pieces of one table in boxes of one width get the same pixels — they still line up.
  assert.deepEqual(fitColumns(widths, 600, colPx), fitColumns(widths, 600, colPx));
});

test("worddiff: a removed empty line right above a changed line keeps its own old number (Phase 294 · 2026-11-26 hand check)", () => {
  // git's word diff leaves such an empty line out entirely — no row, not even a bare «~» — and its old number must not
  // slide onto the changed line under it (seen: every old number below it was one too small).
  const dir = mkdtempSync(path.join(tmpdir(), "cr-num-"));
  try {
    const oldRows = ["# A", "", "- cause two", "", "### what to do — write before", "", "- one", "- two", "- three", "- test", "", "### done", "tail"];
    const newRows = ["# A", "", "- cause two", "### what to do — write first before", "", "- one", "- two", "- three", "- added for the check", "- test", "", "### done", "tail"];
    const oldText = oldRows.join("\n") + "\n";
    const newText = newRows.join("\n") + "\n";
    writeFileSync(path.join(dir, "old.md"), oldText);
    writeFileSync(path.join(dir, "new.md"), newText);
    let out = "";
    try {
      execFileSync("git", ["-c", "core.autocrlf=false", "diff", "--no-index", ...wordDiffArgs(3), "old.md", "new.md"], { cwd: dir, encoding: "utf8" });
    } catch (e) {
      out = (e as { stdout: string }).stdout; // --no-index exits 1 when the files differ
    }
    const raw = parsePorcelain(out);
    const fixed = renumber(raw, oldText, newText);
    const rows = fixed.flatMap((h) => h.lines);
    // Every old number from the first to the last row appears once, in order — none skipped, none doubled.
    const olds = rows.map((l) => l.oldNo).filter((n): n is number => n !== null);
    for (let k = 1; k < olds.length; k++) assert.equal(olds[k], olds[k - 1] + 1, `old numbers ${olds.join(",")}`);
    const news = rows.map((l) => l.newNo).filter((n): n is number => n !== null);
    for (let k = 1; k < news.length; k++) assert.equal(news[k], news[k - 1] + 1, `new numbers ${news.join(",")}`);
    // The removed empty line is a row of its own (old 4 only); the changed heading is old 5 / new 4.
    assert.ok(rows.some((l) => l.oldNo === 4 && l.newNo === null && l.segments.length === 0));
    assert.ok(rows.some((l) => l.oldNo === 6 && l.newNo === 5 && l.segments.length === 0)); // the kept empty line under it stays one row
    const head = rows.find((l) => l.segments.some((g) => g.text.includes("### what")))!;
    assert.deepEqual([head.oldNo, head.newNo], [5, 4]);
    // Each numbered row is that very line of its side.
    for (const l of rows) {
      const o = l.segments.filter((g) => g.kind !== "add").map((g) => g.text).join("");
      const n = l.segments.filter((g) => g.kind !== "del").map((g) => g.text).join("");
      if (l.oldNo !== null && l.segments.length) assert.equal(o.replace(/\s+/g, " ").trim(), oldRows[l.oldNo - 1].replace(/\s+/g, " ").trim(), `old ${l.oldNo}`);
      if (l.newNo !== null && l.segments.length) assert.equal(n.replace(/\s+/g, " ").trim(), newRows[l.newNo - 1].replace(/\s+/g, " ").trim(), `new ${l.newNo}`);
    }
    // The words are what git gave — the rows git gave are untouched.
    assert.deepEqual(rows.filter((l) => l.segments.length).map((l) => l.segments), raw.flatMap((h) => h.lines).filter((l) => l.segments.length).map((l) => l.segments));
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});

// ---------- line numbers of the rendered form (design DD-SK-18 · Phase 299) ----------

test("mdtree: unchanged blocks carry their old start line — lines added above shift the new numbers only", () => {
  const oldText = ["# A", "", "keep one", "", "| k | v |", "|---|---|", "| x | y |", ""].join("\n");
  const newText = ["# A", "", "added", "", "more", "", "keep one", "", "| k | v |", "|---|---|", "| x | y |", ""].join("\n");
  const plan = renderPlan(oldText, newText);
  const same = plan.groups.flatMap((g) => (g.kind === "same" ? g.blocks.map((b, i) => [b, g.oldFrom[i]] as const) : []));
  const at = (pred: (b: (typeof same)[number][0]) => boolean) => same.find(([b]) => pred(b))!;
  // The paragraph: new line 7, old line 3 — side by side the left column shows 3, the right one 7.
  const [para, paraOld] = at((b) => b.kind === "para" && b.from === 7);
  assert.equal(para.from, 7);
  assert.equal(paraOld, 3);
  // Table rows: the header row counts from its own line (the separator belongs to it), the body row from its line.
  const [head, headOld] = at((b) => b.kind === "row" && !!b.header);
  assert.deepEqual([head.from, headOld], [9, 5]);
  const [row, rowOld] = at((b) => b.kind === "row" && !b.header);
  assert.deepEqual([row.from, rowOld], [11, 7]);
  // A block above every change keeps the same number on both sides.
  const [title, titleOld] = at((b) => b.kind === "heading");
  assert.deepEqual([title.from, titleOld], [1, 1]);
  // One old line per unchanged block — the arrays stay side by side.
  for (const g of plan.groups) if (g.kind === "same") assert.equal(g.oldFrom.length, g.blocks.length);
});

test("mdtree: changed blocks number in their own source — a removed line right above a changed one", () => {
  // The form git's word diff glues into one line (design DD-SK-13 line numbers, 2026-11-25): numbers come from the texts.
  const oldText = ["# A", "", "gone", "old tail", "", "after", ""].join("\n");
  const newText = ["# A", "", "new tail", "", "after", ""].join("\n");
  const plan = renderPlan(oldText, newText);
  const changed = plan.groups.filter((g) => g.kind === "changed");
  const olds = changed.flatMap((g) => (g.kind === "changed" ? g.old : []));
  const news = changed.flatMap((g) => (g.kind === "changed" ? g.neu : []));
  assert.deepEqual(olds.map((b) => b.from), [3]); // «gone» + «old tail» is one paragraph starting at old line 3
  assert.deepEqual(news.map((b) => b.from), [3]);
  const after = plan.groups.flatMap((g) => (g.kind === "same" ? g.blocks.map((b, i) => [b.from, g.oldFrom[i]]) : [])).find(([n]) => n === 5);
  assert.deepEqual(after, [5, 6]); // «after»: new 5, old 6
});

test("mdtree: a block's number is its first line — list items, a paragraph over lines, a code block, the front matter", () => {
  const text = ["---", "type: sdd", "---", "", "- one", "- two", "  more", "", "line a", "line b", "", "```ts", "x", "```", ""].join("\n");
  const plan = renderPlan(text, text);
  const blocks = plan.groups.flatMap((g) => (g.kind === "same" ? g.blocks : []));
  assert.deepEqual(blocks.map((b) => [b.kind, b.from]), [["front", 1], ["item", 5], ["item", 6], ["para", 9], ["code", 12]]);
  // Nothing changed: each old start line is the same line.
  const olds = plan.groups.flatMap((g) => (g.kind === "same" ? g.oldFrom : []));
  assert.deepEqual(olds, [1, 5, 6, 9, 12]);
});

test("layout: a numbered table gives its number column LINE_NO_COLS screen columns and fits the rest beside it", () => {
  const widths = tableColumns(renderPlan("| a | b |\n|---|---|\n| 1 | 2 |\n", "| a | b |\n|---|---|\n| 1 | 2 |\n").groups).values().next().value!;
  const colPx = 8;
  const plain = fitTable(widths, 400, colPx, false);
  assert.equal(plain.no, 0);
  assert.deepEqual(plain.cols, fitColumns(widths, 400, colPx));
  const numbered = fitTable(widths, 400, colPx, true);
  assert.equal(numbered.no, LINE_NO_COLS * colPx);
  assert.deepEqual(numbered.cols, fitColumns(widths, 400 - LINE_NO_COLS * colPx, colPx));
  assert.equal(numbered.table, 400); // the columns fill what is left — the table is as wide as its box
  // Too narrow: the minimums stand, the table grows past its box and scrolls; the number column keeps its width.
  const tight = fitTable(widths, 20, colPx, true);
  assert.equal(tight.no, LINE_NO_COLS * colPx);
  assert.ok(tight.table > 20);
  assert.equal(tight.table, tight.no + tight.cols.reduce((a, x) => a + x, 0));
});

// ---------- editing an uncommitted document (design DD-SK-21 · requirement SR-250) ----------

test("edit: what can be edited — uncommitted, not deleted, Markdown only (DD-SK-21)", () => {
  assert.equal(isEditable("uncommitted", { path: "documents/a.md", status: "M" }), true);
  assert.equal(isEditable("uncommitted", { path: "documents/new.MD", status: "U" }), true); // a new file git does not know
  assert.equal(isEditable("uncommitted", { path: "documents/a.md", status: "D" }), false); // deleted
  assert.equal(isEditable("committed", { path: "documents/a.md", status: "M" }), false); // branch commits
  assert.equal(isEditable("uncommitted", { path: "scripts/x.py", status: "M" }), false); // not Markdown
});

test("edit: the box shows LF without BOM and the save keeps the file's line ends and BOM", () => {
  const crlf = toBox("﻿# T\r\n\r\n본문\r\n");
  assert.deepEqual([crlf.text, crlf.eol, crlf.bom], ["# T\n\n본문\n", "\r\n", true]);
  assert.equal(fromBox("# T\n\n고침\n", crlf), "﻿# T\r\n\r\n고침\r\n");
  const lf = toBox("# T\n본문\n");
  assert.deepEqual([lf.text, lf.eol, lf.bom], ["# T\n본문\n", "\n", false]);
  assert.equal(fromBox("# T\r\n고침\n", lf), "# T\n고침\n"); // a stray CRLF from the box is not kept
});

test("review: save an uncommitted document — that file only, .git untouched, a changed file refused, unlisted refused (DD-SK-21)", async () => {
  const fx = plant();
  try {
    const gitDir = path.join(fx.repo, ".git");
    const review = new Review([fx.repo]);
    await review.refresh();
    const before = snapshot(gitDir);
    const ocd = "documents/OCD/000_OCD.md";
    const fresh = "documents/SyRS/010_fragment.md"; // untracked new chain document

    // Edit and save: only that file changes.
    const src = await openForEdit(review, fx.repo, fx.repo, ocd);
    assert.equal((await saveUncommitted(review, fx.repo, fx.repo, ocd, src, src.text + "\n사람이 더한 줄.\n")).kind, "ok");
    assert.ok(readFileSync(path.join(fx.repo, ocd), "utf8").endsWith("사람이 더한 줄.\n"));
    const src2 = await openForEdit(review, fx.repo, fx.repo, fresh);
    assert.equal((await saveUncommitted(review, fx.repo, fx.repo, fresh, src2, "# 새 조각 고침\n")).kind, "ok");
    assert.equal(readFileSync(path.join(fx.repo, fresh), "utf8"), "# 새 조각 고침\n");

    // Changed since the box opened (a worker AI session wrote it): nothing written.
    const src3 = await openForEdit(review, fx.repo, fx.repo, ocd);
    put(fx.repo, ocd, "작업자가 쓴 글\n");
    assert.deepEqual(await saveUncommitted(review, fx.repo, fx.repo, ocd, src3, "사람의 글\n"), { kind: "changed" });
    assert.equal(readFileSync(path.join(fx.repo, ocd), "utf8"), "작업자가 쓴 글\n");

    // Not editable: a committed-lane document, a deleted file, a file outside the list, a path leaving the folder.
    const committed = "documents/SyRS/000_SyRS.md";
    const branchText = readFileSync(path.join(fx.wtBranch, committed), "utf8");
    const r1 = await saveUncommitted(review, fx.repo, fx.wtBranch, committed, toBox(branchText), "x\n");
    assert.equal(r1.kind, "refused");
    assert.equal(readFileSync(path.join(fx.wtBranch, committed), "utf8"), branchText);
    assert.equal((await saveUncommitted(review, fx.repo, fx.repo, "documents/Traceability.md", toBox(""), "x\n")).kind, "refused");
    assert.equal((await saveUncommitted(review, fx.repo, fx.repo, "notes.md", toBox("no frontmatter\n"), "x\n")).kind, "refused");
    assert.equal((await saveUncommitted(review, fx.repo, fx.repo, "../outside.md", toBox(""), "x\n")).kind, "refused");
    assert.equal(existsSync(path.join(fx.root, "outside.md")), false);
    await assert.rejects(openForEdit(review, fx.repo, fx.repo, "documents/Traceability.md"), PathRefused);

    assert.deepEqual([...snapshot(gitDir).entries()].sort(), [...before.entries()].sort()); // no git, no lock file
  } finally {
    rmSync(fx.root, { recursive: true, force: true });
  }
});

test("review: two saves in a row — the box takes the saved text as its base, so the second save writes too (DD-SK-21)", async () => {
  const fx = plant();
  try {
    const review = new Review([fx.repo]);
    await review.refresh();
    const ocd = "documents/OCD/000_OCD.md";
    put(fx.repo, ocd, "﻿# 운용\r\n첫 줄\r\n"); // BOM and CRLF — the base must keep the written form
    const src = await openForEdit(review, fx.repo, fx.repo, ocd);
    const first = await saveUncommitted(review, fx.repo, fx.repo, ocd, src, "# 운용\n첫 고침\n");
    assert.equal(first.kind, "ok");
    if (first.kind !== "ok") return;
    assert.equal(first.src.raw, readFileSync(path.join(fx.repo, ocd), "utf8")); // the new base is the file as written
    assert.deepEqual([first.src.text, first.src.eol, first.src.bom], ["# 운용\n첫 고침\n", "\r\n", true]);
    // The second save compares with the text the box last took (after the first save) — not with the first opening.
    const second = await saveUncommitted(review, fx.repo, fx.repo, ocd, first.src, "# 운용\n둘째 고침\n");
    assert.equal(second.kind, "ok");
    assert.equal(readFileSync(path.join(fx.repo, ocd), "utf8"), "﻿# 운용\r\n둘째 고침\r\n");
    // Comparing with the first opening instead would refuse it — the false refusal the base rule prevents.
    assert.deepEqual(await saveUncommitted(review, fx.repo, fx.repo, ocd, src, "# 운용\n셋째\n"), { kind: "changed" });
  } finally {
    rmSync(fx.root, { recursive: true, force: true });
  }
});
