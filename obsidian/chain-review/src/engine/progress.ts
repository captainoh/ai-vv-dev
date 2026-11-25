// Progress of the work each work folder is changing (design [DD-SK-16]<!--r346509778346-->).
// «In-progress work» = the work folders its changed files touch: documents/Works/<work>/ and
// documents/Implementation/<Unit>/<Feature>/. Only two named documents are read there — work_task.md and
// feature_task/phase_NN.md that are not closed — and only their head. No obsidian import: tested with node.

import { open, readdir } from "node:fs/promises";
import * as path from "node:path";
import { PathRefused, safeRelPath, samePath } from "./collect.ts";
import type { Review, WorktreeReport } from "./collect.ts";
import type { Msg } from "./i18n.ts";

/** The structure-word name of the stage section in a progress document (design DD-SK-16). */
export const STAGE_NAME = "section.stages";

/** A structure-word entry is one word or a list of words. */
export function wordsOf(entry: unknown): string[] {
  if (typeof entry === "string") return entry.trim() ? [entry.trim()] : [];
  if (Array.isArray(entry)) return entry.filter((w): w is string => typeof w === "string" && w.trim() !== "").map((w) => w.trim());
  return [];
}

/** Progress documents read in one work folder at most (design DD-SK-16 — the cap is this named constant). */
export const PROGRESS_DOC_CAP = 300;
/** Bytes read from the start of one progress document — its head (design DD-SK-16). */
export const PROGRESS_HEAD_BYTES = 32 * 1024;

export type WorkKind = "works" | "feature";

export interface WorkFolder {
  rel: string; // repository-relative, forward slashes, no trailing slash
  kind: WorkKind;
}

/** One table as rows of cells, each cell plain text (shown as text, never as HTML). */
export type Table = string[][];

export interface ProgressDoc {
  rel: string;
  title: string | null;
  status: string | null;
  updated: string | null;
  head: Table | null; // every row of the head table
  stage: Table | null; // the stage table of a work_task.md, when found
  /** The head did not fit in PROGRESS_HEAD_BYTES. */
  cut: boolean;
}

export interface WorkProgress {
  folder: WorkFolder;
  docs: ProgressDoc[];
  /** Documents left unread past the cap. */
  overCap: number;
  /** Why nothing could be shown — never an empty pane (design DD-SK-16). */
  problem: Msg | null;
}

export interface ProgressOptions {
  docCap?: number;
  headBytes?: number;
  /** Heading words that name the stage section, in every carried language. Empty → no stage table. */
  stageWords?: readonly string[];
}

/** The work folders a list of changed paths touches, in path order. */
export function workFoldersOf(paths: readonly string[]): WorkFolder[] {
  const seen = new Map<string, WorkFolder>();
  for (const p of paths) {
    const s = p.split("/");
    const i = s.indexOf("documents");
    if (i < 0) continue;
    if (s[i + 1] === "Works" && s.length > i + 3) {
      const rel = s.slice(0, i + 3).join("/");
      seen.set(rel, { rel, kind: "works" });
    } else if (s[i + 1] === "Implementation" && s.length > i + 4) {
      const rel = s.slice(0, i + 4).join("/");
      seen.set(rel, { rel, kind: "feature" });
    }
  }
  return [...seen.values()].sort((a, b) => a.rel.localeCompare(b.rel));
}

/** Phase file names in a feature_task folder, newest number first. */
export function phaseNames(names: readonly string[]): string[] {
  const num = (n: string) => Number(/^phase_(\d+)/.exec(n)?.[1] ?? -1);
  return names.filter((n) => /^phase_\d+(?:_[A-Za-z0-9_-]+)?\.md$/.test(n)).sort((a, b) => num(b) - num(a));
}

function splitRow(line: string): string[] {
  const t = line.trim().replace(/^\|/, "").replace(/\|$/, "");
  const cells: string[] = [];
  let cur = "";
  for (let i = 0; i < t.length; i++) {
    if (t[i] === "\\" && t[i + 1] === "|") {
      cur += "|";
      i++;
    } else if (t[i] === "|") {
      cells.push(cur.trim());
      cur = "";
    } else cur += t[i];
  }
  cells.push(cur.trim());
  return cells;
}

/** Tables in order: [first line index, rows] — the divider row (|---|) is dropped. Code fences are skipped. */
function tables(lines: readonly string[]): Array<{ at: number; end: number; rows: Table }> {
  const out: Array<{ at: number; end: number; rows: Table }> = [];
  let fence = false;
  let cur: { at: number; end: number; rows: Table } | null = null;
  lines.forEach((l, i) => {
    if (/^\s*(```|~~~)/.test(l)) fence = !fence;
    if (!fence && l.trimStart().startsWith("|")) {
      if (!cur) cur = { at: i, end: i, rows: [] };
      cur.end = i;
      if (!/^\s*\|?(\s*:?-+:?\s*\|)+\s*(:?-+:?\s*)?$/.test(l)) cur.rows.push(splitRow(l)); // drop the divider row
    } else if (cur) {
      out.push(cur);
      cur = null;
    }
  });
  if (cur) out.push(cur);
  return out;
}

function front(text: string, key: string): string | null {
  const t = text.replace(/^﻿/, "");
  if (!t.startsWith("---")) return null;
  const end = t.indexOf("\n---", 3);
  if (end < 0) return null;
  const m = new RegExp(`^${key}:\\s*["']?([^"'\\r\\n]*?)["']?\\s*$`, "m").exec(t.slice(3, end));
  return m ? m[1] : null;
}

/** A heading's words without its marks and leading number ("## 3. 단계" → "단계"). */
function headingText(line: string): string {
  return line.replace(/^#+\s*/, "").replace(/^[0-9.]+\s+/, "").replace(/\s*(\[[^\]]*\]\s*)?(<!--.*?-->)?\s*$/, "").trim();
}

/**
 * Read the head of one progress document text: title, status, updated, every head-table row, and —
 * for a work_task.md — the first table under a heading named by one of `stageWords`.
 * `complete` false: the text was cut at the byte cap, so a table that runs to the end may be partial.
 */
export function parseHead(rel: string, text: string, complete: boolean, stageWords: readonly string[]): ProgressDoc {
  const lines = text.split(/\r?\n/);
  const all = tables(lines);
  const titleLine = lines.find((l) => /^#{1,6}\s/.test(l)) ?? null;
  const headT = all[0] ?? null;
  let stage: Table | null = null;
  let stageEnd = -1;
  if (stageWords.length > 0 && path.posix.basename(rel) === "work_task.md") {
    const words = new Set(stageWords.map((w) => w.trim()));
    const h = lines.findIndex((l) => /^#{2,6}\s/.test(l) && words.has(headingText(l)));
    if (h >= 0) {
      const t = all.find((x) => x.at > h);
      const nextHeading = lines.findIndex((l, i) => i > h && /^#{1,6}\s/.test(l));
      if (t && (nextHeading < 0 || t.at < nextHeading)) {
        stage = t.rows;
        stageEnd = t.end;
      }
    }
  }
  const lastUsed = Math.max(headT?.end ?? -1, stageEnd);
  const cut = !complete && (headT === null || lastUsed >= lines.length - 2);
  return {
    rel,
    title: titleLine ? headingText(titleLine) : null,
    status: front(text, "status"),
    updated: front(text, "updated"),
    head: headT ? headT.rows : null,
    stage,
    cut,
  };
}

/** Read the first `bytes` of a file. `complete` tells whether that was the whole file. */
async function readHead(abs: string, bytes: number): Promise<{ text: string; complete: boolean }> {
  const fh = await open(abs, "r");
  try {
    const size = (await fh.stat()).size;
    const buf = Buffer.alloc(Math.min(bytes, size));
    const { bytesRead } = await fh.read(buf, 0, buf.length, 0);
    let text = buf.toString("utf8", 0, bytesRead);
    if (bytesRead < size) text = text.replace(/[^\n]*$/, ""); // drop the cut line
    return { text, complete: bytesRead >= size };
  } finally {
    await fh.close();
  }
}

/** The progress of one work folder inside one work folder of git (worktree). Reads only the named documents. */
export async function readWork(wtPath: string, folder: WorkFolder, opts: ProgressOptions = {}): Promise<WorkProgress> {
  const cap = opts.docCap ?? PROGRESS_DOC_CAP;
  const bytes = opts.headBytes ?? PROGRESS_HEAD_BYTES;
  const words = opts.stageWords ?? [];
  const res: WorkProgress = { folder, docs: [], overCap: 0, problem: null };
  let rels: string[];
  if (folder.kind === "works") rels = [`${folder.rel}/work_task.md`];
  else {
    let names: string[];
    try {
      names = await readdir(safeRelPath(wtPath, `${folder.rel}/feature_task`));
    } catch {
      res.problem = { name: "chain_review.progress_missing", args: { why: "feature_task/" } };
      return res;
    }
    rels = phaseNames(names).map((n) => `${folder.rel}/feature_task/${n}`);
  }
  let read = 0;
  for (const rel of rels) {
    if (read >= cap) {
      res.overCap = rels.length - read;
      break;
    }
    read++;
    let head: { text: string; complete: boolean };
    try {
      head = await readHead(safeRelPath(wtPath, rel), bytes);
    } catch {
      if (folder.kind === "works") res.problem = { name: "chain_review.progress_missing", args: { why: "work_task.md" } };
      continue;
    }
    const doc = parseHead(rel, head.text, head.complete, words);
    if (folder.kind === "feature" && doc.status === "closed") continue; // a closed Phase is finished work
    res.docs.push(doc);
  }
  if (!res.problem && res.docs.length === 0 && res.overCap === 0 && folder.kind === "works") {
    res.problem = { name: "chain_review.progress_missing", args: { why: "work_task.md" } };
  }
  return res;
}

/**
 * Progress reads for one review session, guarded like the other reads (design DD-SK-13 «읽는 파일»):
 * only a work folder of git the review listed, only work folders its listed changes touch.
 */
export class ProgressBook {
  private review: Review;
  private opts: ProgressOptions;

  constructor(review: Review, opts: ProgressOptions = {}) {
    this.review = review;
    this.opts = opts;
  }

  private worktree(repo: string, worktree: string): WorktreeReport {
    const rep = this.review.reports.find((r) => samePath(r.repo, repo));
    if (!rep) throw new PathRefused(`repository not in the settings: ${repo}`);
    const wt = rep.worktrees.find((w) => samePath(w.path, worktree));
    if (!wt) throw new PathRefused(`work folder not listed by git: ${worktree}`);
    return wt;
  }

  /** The progress of every work this work folder is changing. A lane over the cap gives no list — say so. */
  async read(repo: string, worktree: string): Promise<{ works: WorkProgress[]; unlisted: boolean }> {
    const wt = this.worktree(repo, worktree);
    const paths = [...wt.lanes.uncommitted, ...wt.lanes.committed].map((f) => f.path);
    const works: WorkProgress[] = [];
    for (const folder of workFoldersOf(paths)) works.push(await readWork(wt.path, folder, this.opts));
    return { works, unlisted: Object.keys(wt.oversize).length > 0 };
  }
}
