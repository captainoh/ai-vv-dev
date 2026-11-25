// Collect worktrees and changed files for the chain review engine (design [DD-SK-13]<!--r437301324414-->).
// Reads only. A file diff is read only for a path that the last collect listed (the path guard).

import { readFile } from "node:fs/promises";
import * as path from "node:path";
import { git } from "./git.ts";
import { allAdded, allRemoved, nearestHeading, parsePorcelain, renumber, wordDiffArgs } from "./worddiff.ts";
import type { Hunk } from "./worddiff.ts";
import type { Msg } from "./i18n.ts";

/** Must equal `scripts/check_docs.py` CHAIN_TYPES — tests/test_chain_review_plugin.py compares them. */
export const CHAIN_TYPES: ReadonlySet<string> = new Set(["mrs", "ocd", "syrs", "sdd", "test"]);

/** Folders whose changelog files count as chain documents. */
export const CHAIN_DIRS: readonly string[] = ["MRS", "OCD", "SyRS", "SDD", "Integration_Test"];

/** The trace table is reviewed with the chain layers (coordinator decision 2026-11-17). */
export const EXTRA_TYPES: ReadonlySet<string> = new Set(["traceability"]);

export type Lane = "uncommitted" | "committed";

/** A = added · M = modified · D = deleted · U = not yet tracked by git (new file). */
export type Status = "A" | "M" | "D" | "U";

export interface FileChange {
  path: string; // repository-relative, forward slashes
  status: Status;
  type: string | null; // frontmatter `type`, or null
  chain: boolean;
  added: number | null; // changed lines (git numstat) — null for binary
  removed: number | null;
}

export interface WorktreeInfo {
  path: string; // absolute, as git prints it
  head: string;
  branch: string | null; // short name, null when detached
  isMain: boolean; // the first entry of `git worktree list` — the original work folder
}

export interface WorktreeReport extends WorktreeInfo {
  base: string | null; // commit the "committed" lane starts from
  baseLabel: string | null;
  /** Why there is no base — for example "원격 없음". Null when there is one. */
  baseNote: Msg | null;
  lanes: Record<Lane, FileChange[]>;
  /** A lane with more files than the cap: its file count. Its file list is left empty. */
  oversize: Partial<Record<Lane, number>>;
  error?: string;
}

/** A lane with more files than this is not read file by file (design DD-SK-13 «읽는 때»). */
export const LANE_CAP = 500;

/** The queue document of a work folder (design DD-SK-19) — a fixed name, read even when it did not change. */
export const QUEUE_DOC = "documents/Project_Task.md";

/**
 * Bytes of the queue document read at most (design DD-SK-19 cap — settled 2026-11-26 under delegation):
 * this repository's queue document is 34,729 bytes, its largest version in git history 78,144 bytes, the largest
 * of three following repositories 42,679 bytes.
 */
export const QUEUE_READ_CAP = 256 * 1024;

export interface CollectOptions {
  laneCap?: number;
}

export interface RepoReport {
  repo: string;
  worktrees: WorktreeReport[];
  error?: string;
}

/** Parse `git worktree list --porcelain`. Bare and prunable entries are skipped. */
export function parseWorktrees(out: string): WorktreeInfo[] {
  const res: WorktreeInfo[] = [];
  let cur: { path?: string; head?: string; branch?: string | null; bare?: boolean; prunable?: boolean } = {};
  let entries = 0; // git lists the original work folder first
  const flush = () => {
    if (cur.path) {
      if (!cur.bare && !cur.prunable) {
        res.push({ path: cur.path, head: cur.head ?? "", branch: cur.branch ?? null, isMain: entries === 0 });
      }
      entries += 1;
    }
    cur = {};
  };
  for (const row of out.split("\n")) {
    const line = row.replace(/\r$/, "");
    if (line === "") {
      flush();
      continue;
    }
    if (line.startsWith("worktree ")) cur.path = line.slice("worktree ".length);
    else if (line.startsWith("HEAD ")) cur.head = line.slice("HEAD ".length);
    else if (line.startsWith("branch ")) cur.branch = line.slice("branch ".length).replace(/^refs\/heads\//, "");
    else if (line === "detached") cur.branch = null;
    else if (line === "bare") cur.bare = true;
    else if (line.startsWith("prunable")) cur.prunable = true;
  }
  flush();
  return res;
}

/** Split NUL-separated `--name-status -z --no-renames` output into [status, path] pairs. */
export function parseNameStatus(out: string): Array<[Status, string]> {
  const parts = out.split("\0").filter((p) => p !== "");
  const res: Array<[Status, string]> = [];
  for (let i = 0; i + 1 < parts.length; i += 2) {
    const s = parts[i].charAt(0);
    const st: Status = s === "A" ? "A" : s === "D" ? "D" : "M";
    res.push([st, parts[i + 1]]);
  }
  return res;
}

/** Parse NUL-separated `--numstat -z --no-renames` output into path → counts. */
export function parseNumstat(out: string): Map<string, { added: number | null; removed: number | null }> {
  const map = new Map<string, { added: number | null; removed: number | null }>();
  for (const rec of out.split("\0")) {
    if (rec === "") continue;
    const m = /^(\d+|-)\t(\d+|-)\t(.*)$/s.exec(rec);
    if (!m) continue;
    map.set(m[3], {
      added: m[1] === "-" ? null : Number(m[1]),
      removed: m[2] === "-" ? null : Number(m[2]),
    });
  }
  return map;
}

/** Read the frontmatter `type` from the first lines of a markdown text. */
export function frontmatterType(text: string): string | null {
  const t = text.replace(/^﻿/, "");
  if (!t.startsWith("---")) return null;
  const end = t.indexOf("\n---", 3);
  if (end < 0) return null;
  const head = t.slice(3, end);
  const m = /^type:\s*["']?([A-Za-z0-9_\-]+)["']?\s*$/m.exec(head);
  return m ? m[1].toLowerCase() : null;
}

/** Whether a document is a chain document for the review screen. */
export function isChainDoc(relPath: string, type: string | null): boolean {
  if (!relPath.toLowerCase().endsWith(".md") || type === null) return false;
  if (CHAIN_TYPES.has(type) || EXTRA_TYPES.has(type)) return true;
  if (type === "changelog") {
    const segs = relPath.split("/");
    const i = segs.indexOf("documents");
    return i >= 0 && i + 1 < segs.length - 1 && CHAIN_DIRS.includes(segs[i + 1]);
  }
  return false;
}

/** Reject anything that is not a plain relative path inside the folder. */
export function safeRelPath(root: string, rel: string): string {
  if (rel === "" || rel.includes("\0") || path.isAbsolute(rel) || /^[A-Za-z]:/.test(rel)) {
    throw new PathRefused(`not a relative path: ${rel}`);
  }
  const segs = rel.split(/[\\/]/);
  if (segs.some((s) => s === "..")) throw new PathRefused(`path leaves the folder: ${rel}`);
  const abs = path.resolve(root, rel);
  const relBack = path.relative(path.resolve(root), abs);
  if (relBack.startsWith("..") || path.isAbsolute(relBack)) throw new PathRefused(`path leaves the folder: ${rel}`);
  return abs;
}

export class PathRefused extends Error {}

export async function revOk(cwd: string, ref: string): Promise<string | null> {
  const out = await git(cwd, "rev-parse", ["--verify", "--quiet", `${ref}^{commit}`], { okCodes: [1] });
  const sha = out.trim();
  return sha === "" ? null : sha;
}

export interface Base {
  base: string | null;
  label: string | null;
  note: Msg | null;
}

/** The upstream of a local branch (`origin/main2`), or null when it has none. */
export async function upstreamOf(cwd: string, branch: string): Promise<string | null> {
  const out = await git(cwd, "rev-parse", ["--abbrev-ref", "--symbolic-full-name", `${branch}@{upstream}`], { okCodes: [128] });
  const name = out.trim();
  return name === "" ? null : name;
}

/**
 * The commit the "committed" lane starts from (design DD-SK-13 — no branch name is fixed):
 * the original work folder starts from its branch's upstream; a detached work folder starts from
 * where it parted from the branch the original work folder has checked out. `origin/HEAD` is not used.
 */
export async function findBase(wt: WorktreeInfo, originalBranch: string | null): Promise<Base> {
  let ref: string | null;
  if (wt.isMain) {
    if (!wt.branch) return { base: null, label: null, note: { name: "chain_review.base_detached" } };
    ref = await upstreamOf(wt.path, wt.branch);
    if (!ref) return { base: null, label: null, note: { name: "chain_review.base_no_remote" } };
  } else {
    if (!originalBranch) return { base: null, label: null, note: { name: "chain_review.base_no_original_branch" } };
    ref = originalBranch;
  }
  const sha = await revOk(wt.path, ref);
  if (!sha) return { base: null, label: ref, note: { name: "chain_review.base_ref_missing", args: { ref } } };
  const mb = (await git(wt.path, "merge-base", [sha, "HEAD"], { okCodes: [1] })).trim();
  if (!mb) return { base: null, label: ref, note: { name: "chain_review.base_no_merge_base", args: { ref } } };
  return { base: mb, label: ref, note: null };
}

export async function readHeadText(cwd: string, rev: string, rel: string): Promise<string | null> {
  const out = await git(cwd, "show", [`${rev}:${rel}`], { okCodes: [128] });
  return out === "" ? null : out;
}

async function typeOf(wt: string, rel: string, lane: Lane, status: Status, base: string | null): Promise<string | null> {
  if (!rel.toLowerCase().endsWith(".md")) return null;
  let text: string | null = null;
  try {
    if (lane === "uncommitted") {
      if (status === "D") text = await readHeadText(wt, "HEAD", rel);
      else text = await readFile(safeRelPath(wt, rel), "utf8");
    } else {
      if (status === "D") text = base ? await readHeadText(wt, base, rel) : null;
      else text = await readHeadText(wt, "HEAD", rel);
    }
  } catch {
    return null;
  }
  return text === null ? null : frontmatterType(text.slice(0, 4096));
}

async function laneFiles(wt: WorktreeInfo, lane: Lane, base: string | null, cap: number): Promise<FileChange[] | number> {
  let pairs: Array<[Status, string]> = [];
  let counts = new Map<string, { added: number | null; removed: number | null }>();
  if (lane === "uncommitted") {
    // diff-index does not refresh the index, so a file touched but unchanged shows in --name-status.
    // --numstat compares content — keep only what it lists.
    counts = parseNumstat(await git(wt.path, "diff-index", ["--numstat", "-z", "--no-renames", "HEAD", "--"]));
    pairs = parseNameStatus(await git(wt.path, "diff-index", ["--name-status", "-z", "--no-renames", "HEAD", "--"]))
      .filter(([, p]) => counts.has(p));
    const untracked = (await git(wt.path, "ls-files", ["--others", "--exclude-standard", "-z"]))
      .split("\0")
      .filter((p) => p !== "");
    for (const p of untracked) pairs.push(["U", p]);
  } else {
    if (!base) return [];
    pairs = parseNameStatus(await git(wt.path, "diff-tree", ["-r", "--name-status", "-z", "--no-renames", base, "HEAD", "--"]));
    counts = parseNumstat(await git(wt.path, "diff-tree", ["-r", "--numstat", "-z", "--no-renames", base, "HEAD", "--"]));
  }
  // Too many files: do not read headers one by one — report the count instead.
  if (pairs.length > cap) return pairs.length;
  const files: FileChange[] = [];
  for (const [status, rel] of pairs) {
    const type = await typeOf(wt.path, rel, lane, status, base);
    let c = counts.get(rel) ?? { added: null, removed: null };
    if (status === "U") {
      try {
        const text = await readFile(safeRelPath(wt.path, rel), "utf8");
        const n = text === "" ? 0 : text.split("\n").length - (text.endsWith("\n") ? 1 : 0);
        c = { added: n, removed: 0 };
      } catch {
        c = { added: null, removed: null };
      }
    }
    files.push({ path: rel, status, type, chain: isChainDoc(rel, type), added: c.added, removed: c.removed });
  }
  files.sort((a, b) => a.path.localeCompare(b.path));
  return files;
}

/** Collect one repository: every worktree git knows, each split into two lanes. */
export async function collectRepo(repo: string, opts: CollectOptions = {}): Promise<RepoReport> {
  const cap = opts.laneCap ?? LANE_CAP;
  let infos: WorktreeInfo[];
  try {
    infos = parseWorktrees(await git(repo, "worktree", ["list", "--porcelain"]));
  } catch (e) {
    return { repo, worktrees: [], error: String((e as Error).message ?? e) };
  }
  const originalBranch = infos.find((w) => w.isMain)?.branch ?? null;
  const worktrees: WorktreeReport[] = [];
  for (const wt of infos) {
    try {
      const b = await findBase(wt, originalBranch);
      const lanes: Record<Lane, FileChange[]> = { uncommitted: [], committed: [] };
      const oversize: Partial<Record<Lane, number>> = {};
      for (const lane of ["uncommitted", "committed"] as Lane[]) {
        const r = await laneFiles(wt, lane, b.base, cap);
        if (typeof r === "number") oversize[lane] = r;
        else lanes[lane] = r;
      }
      worktrees.push({ ...wt, base: b.base, baseLabel: b.label, baseNote: b.note, lanes, oversize });
    } catch (e) {
      worktrees.push({
        ...wt, base: null, baseLabel: null, baseNote: null,
        lanes: { uncommitted: [], committed: [] }, oversize: {}, error: String((e as Error).message ?? e),
      });
    }
  }
  return { repo, worktrees };
}

/** The review session: the repositories it was given and the last collect — the path guard reads it. */
export class Review {
  repos: string[];
  reports: RepoReport[] = [];
  opts: CollectOptions;

  constructor(repos: readonly string[], opts: CollectOptions = {}) {
    this.repos = repos.map((r) => path.resolve(r));
    this.opts = opts;
  }

  /** Read every repository in turn. `onRepo` runs as each one finishes, so a view can show it at once. */
  async refresh(onRepo?: (rep: RepoReport, index: number, total: number) => void): Promise<RepoReport[]> {
    this.reports = [];
    for (let i = 0; i < this.repos.length; i++) {
      const rep = await collectRepo(this.repos[i], this.opts);
      this.reports.push(rep);
      onRepo?.(rep, i, this.repos.length);
    }
    return this.reports;
  }

  /**
   * The queue document of one listed work folder (design DD-SK-19 · DD-SK-13 fourth read list): its
   * `documents/Project_Task.md` on disk — uncommitted edits included — read up to QUEUE_READ_CAP bytes and cut at the
   * last line end before the cap. null when the folder has none. No git; a repo or folder not listed is refused.
   */
  async queueText(repo: string, worktree: string): Promise<{ text: string; cut: boolean } | null> {
    const rep = this.reports.find((r) => samePath(r.repo, repo));
    if (!rep) throw new PathRefused(`repository not in the settings: ${repo}`);
    const wt = rep.worktrees.find((w) => samePath(w.path, worktree));
    if (!wt) throw new PathRefused(`work folder not listed by git: ${worktree}`);
    let buf: Buffer;
    try {
      buf = await readFile(safeRelPath(wt.path, QUEUE_DOC));
    } catch (e) {
      if ((e as NodeJS.ErrnoException).code === "ENOENT") return null;
      throw e;
    }
    if (buf.length <= QUEUE_READ_CAP) return { text: buf.toString("utf8"), cut: false };
    const head = buf.subarray(0, QUEUE_READ_CAP);
    const end = head.lastIndexOf(0x0a); // cut at the last line end, so a table or list is not broken mid-line
    return { text: head.subarray(0, end > 0 ? end + 1 : head.length).toString("utf8"), cut: true };
  }

  /** Find a listed file — throws PathRefused if the repo, worktree or path was not listed. */
  lookup(repo: string, worktree: string, lane: Lane, rel: string): { wt: WorktreeReport; file: FileChange } {
    const rep = this.reports.find((r) => samePath(r.repo, repo));
    if (!rep) throw new PathRefused(`repository not in the settings: ${repo}`);
    const wt = rep.worktrees.find((w) => samePath(w.path, worktree));
    if (!wt) throw new PathRefused(`work folder not listed by git: ${worktree}`);
    const file = wt.lanes[lane].find((f) => f.path === rel);
    if (!file) throw new PathRefused(`not in the changed-file list: ${rel}`);
    safeRelPath(wt.path, rel);
    return { wt, file };
  }

  /**
   * Old and new text of one listed file, for the rendered form (design DD-SK-18 — the engine compares them itself).
   * Uncommitted: `HEAD` and the file on disk; branch commits: the base and `HEAD`. A side that does not exist is "".
   * Only `show` and a read of the listed path — the file list and the git allow-list stay as they are.
   */
  async texts(repo: string, worktree: string, lane: Lane, rel: string): Promise<{ old: string; neu: string }> {
    const { wt, file } = this.lookup(repo, worktree, lane, rel);
    let old: string | null;
    let neu: string | null;
    if (lane === "uncommitted") {
      old = file.status === "U" || file.status === "A" ? null : await readHeadText(wt.path, "HEAD", rel);
      neu = file.status === "D" ? null : await readFile(safeRelPath(wt.path, rel), "utf8");
    } else {
      old = file.status !== "A" && wt.base ? await readHeadText(wt.path, wt.base, rel) : null;
      neu = file.status !== "D" ? await readHeadText(wt.path, "HEAD", rel) : null;
    }
    return { old: old ?? "", neu: neu ?? "" };
  }

  /** Word-level diff of one listed file. `context` widens it to the whole file (design DD-SK-13 «파일 전체»). */
  async diff(repo: string, worktree: string, lane: Lane, rel: string, context = 3): Promise<Hunk[]> {
    const { wt, file } = this.lookup(repo, worktree, lane, rel);
    let hunks: Hunk[];
    if (file.status === "U") {
      hunks = allAdded(await readFile(safeRelPath(wt.path, rel), "utf8"));
    } else if (lane === "uncommitted") {
      if (file.status === "D") hunks = allRemoved((await readHeadText(wt.path, "HEAD", rel)) ?? "");
      else hunks = parsePorcelain(await git(wt.path, "diff-index", ["-p", ...wordDiffArgs(context), "HEAD", "--", rel]));
    } else {
      if (!wt.base) return [];
      hunks = parsePorcelain(await git(wt.path, "diff-tree", ["-r", "-p", ...wordDiffArgs(context), wt.base, "HEAD", "--", rel]));
    }
    // Line numbers from the old and new text — git's word diff glues lines and hides which side an empty one is on.
    // A new or deleted file read whole above is numbered already.
    if (file.status !== "U" && !(lane === "uncommitted" && file.status === "D")) {
      const t = await this.texts(repo, worktree, lane, rel);
      hunks = renumber(hunks, t.old, t.neu); // design DD-SK-13 line-number norm (Phase 294)
    }
    await this.fillTitles(wt, lane, file, rel, hunks);
    return hunks;
  }

  /**
   * Hunk titles: the nearest Markdown heading above each hunk, read from the new text
   * (the old text for a deleted file) — git's own hunk heading is not used (design DD-SK-13).
   */
  private async fillTitles(wt: WorktreeReport, lane: Lane, file: FileChange, rel: string, hunks: Hunk[]): Promise<void> {
    if (hunks.length === 0 || !rel.toLowerCase().endsWith(".md")) return;
    let text: string | null = null;
    const deleted = file.status === "D";
    try {
      if (deleted) text = await readHeadText(wt.path, lane === "uncommitted" ? "HEAD" : (wt.base ?? "HEAD"), rel);
      else if (lane === "uncommitted") text = await readFile(safeRelPath(wt.path, rel), "utf8");
      else text = await readHeadText(wt.path, "HEAD", rel);
    } catch {
      return;
    }
    if (text === null) return;
    for (const h of hunks) h.title = nearestHeading(text, deleted ? h.oldStart : h.newStart);
  }

  /** Absolute path of a listed file (for "open"). Deleted files have none. */
  absPath(repo: string, worktree: string, lane: Lane, rel: string): string | null {
    const { wt, file } = this.lookup(repo, worktree, lane, rel);
    if (file.status === "D") return null;
    return safeRelPath(wt.path, rel);
  }
}

export function samePath(a: string, b: string): boolean {
  const na = path.resolve(a).replace(/\\/g, "/");
  const nb = path.resolve(b).replace(/\\/g, "/");
  return process.platform === "win32" ? na.toLowerCase() === nb.toLowerCase() : na === nb;
}
