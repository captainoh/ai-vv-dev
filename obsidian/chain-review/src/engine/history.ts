// Commit history of one repository for the chain review window (design [DD-SK-14]<!--r884316655371-->).
// Read: each work folder's HEAD and its upstream — never origin/HEAD. The lane layout (which column gets the dot,
// which lines run where) is computed here; the screen only draws it. Commit text stays plain text.
// No new git subcommands: log · diff-tree · show only. No obsidian import: the engine tests run with node.

import { git } from "./git.ts";
import { LANE_CAP, PathRefused, frontmatterType, isChainDoc, parseNameStatus, parseNumstat, readHeadText, revOk, samePath, upstreamOf } from "./collect.ts";
import type { FileChange, Review, WorktreeInfo } from "./collect.ts";
import { allAdded, allRemoved, nearestHeading, parsePorcelain, renumber, wordDiffArgs } from "./worddiff.ts";
import type { Hunk } from "./worddiff.ts";

/** Commits read at first; «more» adds this many again (design DD-SK-14 — the cap is this named constant). */
export const COMMIT_CAP = 200;

export interface Commit {
  sha: string;
  parents: string[];
  author: string;
  date: string; // ISO 8601, as git prints it
  subject: string;
}

/** A name shown at a commit: a work folder's branch (or detached head) or that branch's upstream. */
export interface Tip {
  sha: string;
  label: string;
  kind: "head" | "upstream";
}

/** One row of the graph: the dot's column, and the line pieces above and below it as [fromColumn, toColumn]. */
export interface GraphRow {
  col: number;
  up: Array<[number, number]>;
  down: Array<[number, number]>;
}

export interface History {
  repo: string;
  commits: Commit[];
  rows: GraphRow[];
  width: number; // columns
  tips: Tip[];
  more: boolean; // there are older commits past the limit
}

const FIELD = "\x1f";
const RECORD = "\x1e";

/** Parse `git log --format=%x1e%H%x1f%P%x1f%an%x1f%aI%x1f%s`. */
export function parseLog(out: string): Commit[] {
  const res: Commit[] = [];
  for (const rec of out.split(RECORD)) {
    const t = rec.replace(/^\r?\n/, "").replace(/\r?\n$/, "");
    if (t === "") continue;
    const [sha, parents, author, date, ...rest] = t.split(FIELD);
    if (!sha) continue;
    res.push({
      sha,
      parents: (parents ?? "").split(" ").filter((p) => p !== ""),
      author: author ?? "",
      date: date ?? "",
      subject: rest.join(FIELD),
    });
  }
  return res;
}

/**
 * Lane layout for commits in topological order (children before parents).
 * A column holds the commit it waits for; a commit takes the first column waiting for it (or a free one),
 * columns that also waited for it close into it, its first parent keeps the column, other parents get one each.
 */
export function layoutGraph(commits: readonly Commit[]): { rows: GraphRow[]; width: number } {
  const lanes: Array<string | null> = [];
  const rows: GraphRow[] = [];
  let width = 0;
  const free = () => {
    const i = lanes.indexOf(null);
    if (i >= 0) return i;
    lanes.push(null);
    return lanes.length - 1;
  };
  for (const c of commits) {
    let col = lanes.indexOf(c.sha);
    const isTip = col < 0;
    if (isTip) col = free();
    const up: Array<[number, number]> = [];
    for (let j = 0; j < lanes.length; j++) {
      const w = lanes[j];
      if (w === null) continue;
      if (w === c.sha) {
        up.push([j, col]);
        if (j !== col) lanes[j] = null; // closes into the commit's column
      } else up.push([j, j]);
    }
    const down: Array<[number, number]> = [];
    const passing = new Set<number>();
    for (let j = 0; j < lanes.length; j++) if (j !== col && lanes[j] !== null) passing.add(j);
    lanes[col] = c.parents[0] ?? null;
    if (lanes[col] !== null) down.push([col, col]);
    for (const p of c.parents.slice(1)) {
      let j = lanes.indexOf(p);
      if (j < 0) {
        j = free();
        lanes[j] = p;
      }
      down.push([col, j]);
    }
    for (const j of passing) down.push([j, j]);
    while (lanes.length > 0 && lanes[lanes.length - 1] === null) lanes.pop();
    width = Math.max(width, col + 1, ...down.map(([, t]) => t + 1), ...up.map(([f]) => f + 1));
    rows.push({ col, up, down });
  }
  return { rows, width };
}

/** The refs the history starts from: every work folder's HEAD and its branch's upstream (resolved to commits). */
export async function historyTips(repo: string, worktrees: readonly WorktreeInfo[]): Promise<Tip[]> {
  const tips: Tip[] = [];
  for (const wt of worktrees) {
    if (wt.head) tips.push({ sha: wt.head, label: wt.branch ?? "HEAD", kind: "head" });
    if (!wt.branch) continue;
    const up = await upstreamOf(wt.path, wt.branch);
    if (!up) continue;
    const sha = await revOk(repo, up);
    if (sha && !tips.some((t) => t.kind === "upstream" && t.label === up)) tips.push({ sha, label: up, kind: "upstream" });
  }
  return tips;
}

/** Read up to `limit` commits reachable from the tips, newest first in topological order, and lay them out. */
export async function readHistory(repo: string, tips: readonly Tip[], limit = COMMIT_CAP): Promise<History> {
  const shas = [...new Set(tips.map((t) => t.sha))].filter((s) => /^[0-9a-f]{7,64}$/i.test(s));
  if (shas.length === 0) return { repo, commits: [], rows: [], width: 0, tips: [...tips], more: false };
  const out = await git(repo, "log", [
    "--topo-order",
    `--max-count=${limit + 1}`,
    "--format=%x1e%H%x1f%P%x1f%an%x1f%aI%x1f%s",
    ...shas,
    "--",
  ]);
  const all = parseLog(out);
  const more = all.length > limit;
  const commits = more ? all.slice(0, limit) : all;
  const { rows, width } = layoutGraph(commits);
  return { repo, commits, rows, width, tips: [...tips], more };
}

/**
 * History reads for one review session, guarded like the change lists (design DD-SK-13 «읽는 파일»):
 * only a repository the review read, only a commit in the loaded history, only a file in that commit's list.
 * A commit's file list is read when it is expanded, not before.
 */
export class HistoryBook {
  private review: Review;
  histories = new Map<string, History>();
  private files = new Map<string, FileChange[] | number>();

  constructor(review: Review) {
    this.review = review;
  }

  private report(repo: string) {
    const rep = this.review.reports.find((r) => samePath(r.repo, repo));
    if (!rep) throw new PathRefused(`repository not in the settings: ${repo}`);
    return rep;
  }

  /** Read (or re-read with a larger limit) one repository's history. */
  async load(repo: string, limit = COMMIT_CAP): Promise<History> {
    const rep = this.report(repo);
    const h = await readHistory(rep.repo, await historyTips(rep.repo, rep.worktrees), limit);
    this.histories.set(rep.repo, h);
    return h;
  }

  private commit(repo: string, sha: string): { repo: string; c: Commit } {
    const rep = this.report(repo);
    const c = this.histories.get(rep.repo)?.commits.find((x) => x.sha === sha);
    if (!c) throw new PathRefused(`commit not in the loaded history: ${sha}`);
    return { repo: rep.repo, c };
  }

  /** The changed files of a loaded commit — read on first ask. A number: more files than the cap, none listed. */
  async commitFiles(repo: string, sha: string, cap = LANE_CAP): Promise<FileChange[] | number> {
    const { repo: r, c } = this.commit(repo, sha);
    const key = `${r}\0${sha}`;
    let list = this.files.get(key);
    if (!list) {
      list = await commitFiles(r, c, cap);
      this.files.set(key, list);
    }
    return list;
  }

  /** Word diff of one listed file of a loaded commit. */
  async diff(repo: string, sha: string, rel: string, context = 3): Promise<Hunk[]> {
    const { repo: r, c } = this.commit(repo, sha);
    const list = this.files.get(`${r}\0${sha}`);
    const file = Array.isArray(list) ? list.find((f) => f.path === rel) : undefined;
    if (!file) throw new PathRefused(`not in the commit's file list: ${rel}`);
    const hunks = await commitDiff(r, c, file, context);
    // Line numbers from the old and new text (design DD-SK-13 line-number norm · Phase 294).
    const t = await this.texts(repo, sha, rel);
    return renumber(hunks, t.old, t.neu);
  }

  /**
   * Old and new text of one listed file of a loaded commit, for the rendered form (design DD-SK-18 — the engine
   * compares them itself): the first parent's version and the commit's version, read with `show`; missing → "".
   */
  async texts(repo: string, sha: string, rel: string): Promise<{ old: string; neu: string }> {
    const { repo: r, c } = this.commit(repo, sha);
    const list = this.files.get(`${r}\0${sha}`);
    const file = Array.isArray(list) ? list.find((f) => f.path === rel) : undefined;
    if (!file) throw new PathRefused(`not in the commit's file list: ${rel}`);
    const old = file.status !== "A" && c.parents[0] ? await readHeadText(r, c.parents[0], rel) : null;
    const neu = file.status !== "D" ? await readHeadText(r, c.sha, rel) : null;
    return { old: old ?? "", neu: neu ?? "" };
  }
}

/** The tree a commit is compared with: its first parent, or the empty tree for a root commit. */
function baseArgsFor(c: Commit): string[] {
  return c.parents.length > 0 ? [c.parents[0], c.sha] : ["--no-commit-id", "--root", c.sha]; // one-commit form prints its id first
}

/**
 * Changed files of one commit against its first parent (merge commits too; a root commit against the empty tree).
 * More files than the lane cap: the count only — no document headers are read (design DD-SK-14).
 */
export async function commitFiles(repo: string, c: Commit, cap = LANE_CAP): Promise<FileChange[] | number> {
  const pairs = parseNameStatus(await git(repo, "diff-tree", ["-r", "--name-status", "-z", "--no-renames", ...baseArgsFor(c), "--"]));
  if (pairs.length > cap) return pairs.length;
  const counts = parseNumstat(await git(repo, "diff-tree", ["-r", "--numstat", "-z", "--no-renames", ...baseArgsFor(c), "--"]));
  const files: FileChange[] = [];
  for (const [status, rel] of pairs) {
    let type: string | null = null;
    if (rel.toLowerCase().endsWith(".md")) {
      const rev = status === "D" ? c.parents[0] : c.sha;
      const text = rev ? await readHeadText(repo, rev, rel).catch(() => null) : null;
      type = text === null ? null : frontmatterType(text.slice(0, 4096));
    }
    const n = counts.get(rel) ?? { added: null, removed: null };
    files.push({ path: rel, status, type, chain: isChainDoc(rel, type), added: n.added, removed: n.removed });
  }
  files.sort((a, b) => a.path.localeCompare(b.path));
  return files;
}

/** Word-level diff of one file of one commit. `context` widens it to the whole file (design DD-SK-13 «파일 전체»). */
export async function commitDiff(repo: string, c: Commit, file: FileChange, context = 3): Promise<Hunk[]> {
  let hunks: Hunk[];
  if (c.parents.length === 0 && file.status === "A") hunks = allAdded((await readHeadText(repo, c.sha, file.path)) ?? "");
  else if (file.status === "D" && c.parents[0]) hunks = allRemoved((await readHeadText(repo, c.parents[0], file.path)) ?? "");
  else hunks = parsePorcelain(await git(repo, "diff-tree", ["-r", "-p", ...wordDiffArgs(context), ...baseArgsFor(c), "--", file.path]));
  if (hunks.length > 0 && file.path.toLowerCase().endsWith(".md")) {
    const deleted = file.status === "D";
    const rev = deleted ? c.parents[0] : c.sha;
    const text = rev ? await readHeadText(repo, rev, file.path).catch(() => null) : null;
    if (text !== null) for (const h of hunks) h.title = nearestHeading(text, deleted ? h.oldStart : h.newStart);
  }
  return hunks;
}

/** Context lines that turn a diff into the whole file with its changes marked (design DD-SK-13 «파일 전체»). */
export const WHOLE_FILE_CONTEXT = 1_000_000;
