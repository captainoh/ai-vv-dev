// Chain Review — pane sizes (design DD-SK-13). No `obsidian` import, so `node --test` can run it.

import type { Block, Group, Inline } from "./mdtree.ts";

/** Change view layout: one line · side by side. «Whole file» is a separate switch (design DD-SK-13). */
export type Layout = "inline" | "split";

export function asLayout(v: unknown): Layout {
  return v === "split" ? "split" : "inline";
}

/**
 * The two change-view choices from stored settings. An older setting kept «whole» as a third layout value —
 * it becomes one line with «whole file» on, so a person who chose it sees the same view.
 */
export function viewChoices(layout: unknown, wholeFile: unknown): { layout: Layout; wholeFile: boolean } {
  if (layout === "whole") return { layout: "inline", wholeFile: true };
  return { layout: asLayout(layout), wholeFile: wholeFile === true };
}

/** Narrowest the tree may get — narrower and the border could not be grabbed again. */
export const MIN_TREE_WIDTH = 160;

/** Narrowest the diff may get when the tree is widened. */
export const MIN_DIFF_WIDTH = 240;

/** One keyboard step on the border (arrow keys). */
export const TREE_WIDTH_STEP = 16;

/**
 * The tree width to use: `want` held between the tree minimum and «body width minus the diff minimum».
 * When the body is narrower than both minimums together, the tree gets its minimum.
 * `want` null (never dragged) stays null — the stylesheet's default width applies.
 */
export function clampTreeWidth(want: number | null, bodyWidth: number): number | null {
  if (want === null || !Number.isFinite(want)) return null;
  const max = Math.max(MIN_TREE_WIDTH, bodyWidth - MIN_DIFF_WIDTH);
  return Math.round(Math.min(Math.max(want, MIN_TREE_WIDTH), max));
}

/** Lowest either left pane (tree above, history below) may get — lower and the border could not be grabbed again. */
export const MIN_PANE_HEIGHT = 80;

/** One keyboard step on the border between tree and history (arrow keys). */
export const HISTORY_HEIGHT_STEP = 16;

/**
 * The history pane height (design DD-SK-13 — the border between the left panes is dragged and kept):
 * `want` held so both left panes keep MIN_PANE_HEIGHT. Null (never dragged) stays null — the stylesheet's default.
 */
export function clampHistoryHeight(want: number | null, leftHeight: number): number | null {
  if (want === null || !Number.isFinite(want)) return null;
  const max = Math.max(MIN_PANE_HEIGHT, leftHeight - MIN_PANE_HEIGHT);
  return Math.round(Math.min(Math.max(want, MIN_PANE_HEIGHT), max));
}

/** Column width and row height of the commit graph, in pixels — the screen draws, the engine lays out. */
export const GRAPH_COLUMN = 12;
export const GRAPH_ROW = 22;

// ---------- change marks beside the diff scrollbar (design DD-SK-13) ----------

/** What one drawn diff row is: added, removed, changed (both old and new line, words differ) or unchanged. */
export type RowKind = "add" | "del" | "chg" | "ctx";

/** The kind of a drawn row from its old/new line numbers and whether any word inside was added or removed. */
export function rowKind(oldNo: number | null, newNo: number | null, wordsChanged: boolean): RowKind {
  if (oldNo === null && newNo !== null) return "add";
  if (newNo === null && oldNo !== null) return "del";
  return wordsChanged ? "chg" : "ctx";
}

/** A drawn row's place in the scrolled content, in pixels. */
export interface DrawnRow {
  top: number;
  height: number;
  kind: RowKind;
}

/** One mark on the bar: where (0..1 of the bar), how tall (0..1), what kind. */
export interface Mark {
  top: number;
  height: number;
  kind: Exclude<RowKind, "ctx">;
  /** Pixel offset in the content to scroll to. */
  target: number;
}

/**
 * Marks for the bar, placed by drawn-row order (design DD-SK-13 — one bar, side by side too, hunk view too).
 * Touching rows of the same kind become one mark; unchanged rows give none.
 */
export function rulerMarks(rows: readonly DrawnRow[], total: number): Mark[] {
  if (total <= 0) return [];
  const marks: Mark[] = [];
  let cur: { top: number; bottom: number; kind: Exclude<RowKind, "ctx"> } | null = null;
  const flush = () => {
    if (!cur) return;
    marks.push({ top: cur.top / total, height: (cur.bottom - cur.top) / total, kind: cur.kind, target: cur.top });
    cur = null;
  };
  for (const r of rows) {
    if (r.kind === "ctx") {
      flush();
      continue;
    }
    if (cur && cur.kind === r.kind && r.top <= cur.bottom + 1) cur.bottom = Math.max(cur.bottom, r.top + r.height);
    else {
      flush();
      cur = { top: r.top, bottom: r.top + r.height, kind: r.kind };
    }
  }
  flush();
  return marks;
}

// ---------- the border between the side-by-side columns (design DD-SK-13 border norm) ----------

/** Narrowest either side-by-side column may get — the same as the tree's minimum. */
export const MIN_SPLIT_COLUMN = MIN_TREE_WIDTH;

/** One keyboard step on the column border, as a share of the width. */
export const SPLIT_RATIO_STEP = 0.05;

/**
 * The old column's share of the side-by-side width: `want` held so both columns keep MIN_SPLIT_COLUMN.
 * Null (never moved, or Home) stays null — half and half. Too narrow for both minimums → half and half.
 */
export function clampSplitRatio(want: number | null, width: number): number | null {
  if (want === null || !Number.isFinite(want)) return null;
  if (width < 2 * MIN_SPLIT_COLUMN) return null;
  const lo = MIN_SPLIT_COLUMN / width;
  return Math.min(Math.max(want, lo), 1 - lo);
}

// ---------- keeping the reading place on a re-read (design DD-SK-17) ----------

/** What a drawn diff row says about its place: its text and its line numbers on each side. */
export interface RowPlace {
  text: string;
  oldNo: number | null;
  newNo: number | null;
}

/**
 * Which redrawn row to put back where the reading row was (design DD-SK-17): the same text first (a blank or
 * whitespace-only line is not matched by text; among several, the one whose line number is nearest), then the same
 * line number (new side, else old side), then the nearest line number. -1 when there are no rows.
 */
export function findReadingRow(rows: RowPlace[], anchor: RowPlace): number {
  if (rows.length === 0) return -1;
  const no = (r: RowPlace): number | null => r.newNo ?? r.oldNo;
  const want = no(anchor);
  const distance = (r: RowPlace): number => {
    const n = no(r);
    return want === null || n === null ? Number.MAX_SAFE_INTEGER : Math.abs(n - want);
  };
  const nearest = (idx: number[]): number => idx.reduce((best, i) => (distance(rows[i]) < distance(rows[best]) ? i : best), idx[0]);
  if (anchor.text.trim() !== "") {
    const same = rows.flatMap((r, i) => (r.text === anchor.text ? [i] : []));
    if (same.length > 0) return nearest(same);
  }
  if (anchor.newNo !== null) {
    const i = rows.findIndex((r) => r.newNo === anchor.newNo);
    if (i >= 0) return i;
  }
  if (anchor.oldNo !== null) {
    const i = rows.findIndex((r) => r.oldNo === anchor.oldNo);
    if (i >= 0) return i;
  }
  if (want === null) return 0;
  return nearest(rows.map((_, i) => i));
}

// ---------- the border of the heading list (design DD-SK-13 border norm · DD-SK-18) ----------

/** Narrowest the heading list may get — narrower and its headings could not be read or the border grabbed. */
export const MIN_TOC_WIDTH = 120;

/** The heading list's width before anyone moved its border (Home goes back to it). */
export const DEFAULT_TOC_WIDTH = 220;

/** One keyboard step on the heading list's border. */
export const TOC_WIDTH_STEP = 16;

/**
 * The heading list's width: `want` held between its minimum and «row width minus the body's minimum»
 * (MIN_DIFF_WIDTH — the same minimum the diff keeps against the tree). Null (never moved, or Home) stays null.
 */
export function clampTocWidth(want: number | null, rowWidth: number): number | null {
  if (want === null || !Number.isFinite(want)) return null;
  const max = Math.max(MIN_TOC_WIDTH, rowWidth - MIN_DIFF_WIDTH);
  return Math.min(Math.max(want, MIN_TOC_WIDTH), max);
}

// ---------- the border of the source box (design DD-SK-13 border norm · DD-SK-21) ----------

/** Narrowest the source box beside the change view may get — narrower and a line of the text could not be read. */
export const MIN_EDIT_WIDTH = 200;

/** The source box's width before anyone moved its border (Home goes back to it). */
export const DEFAULT_EDIT_WIDTH = 440;

/** One keyboard step on the source box's border. */
export const EDIT_WIDTH_STEP = 16;

/**
 * The source box's width: `want` held between its minimum and «row width minus the change view's minimum»
 * (MIN_DIFF_WIDTH — the change view stays readable beside it). Null (never moved, or Home) stays null.
 */
export function clampEditWidth(want: number | null, rowWidth: number): number | null {
  if (want === null || !Number.isFinite(want)) return null;
  const max = Math.max(MIN_EDIT_WIDTH, rowWidth - MIN_DIFF_WIDTH);
  return Math.min(Math.max(want, MIN_EDIT_WIDTH), max);
}

// ---------- one table in pieces (design DD-SK-18 — changed rows sit in their table) ----------

/** A cell's share of the width counts its text up to this many columns — a long cell does not starve the rest. */
export const TABLE_CELL_CAP = 40;

/** A narrow column (a number, a mark) still gets this many columns' share. */
export const TABLE_CELL_FLOOR = 3;

/**
 * The longest unbreakable word a column keeps on one line, in columns — a longer one (a run with no space) may break.
 * Words are counted outside inline code: a path in code breaks anywhere.
 */
export const TABLE_WORD_CAP = 24;

/** A cell's padding and border in pixels (styles.css `.cr-r-table td` — 6px each side, one border) — added to its words. */
export const TABLE_CELL_PAD_PX = 14;

/** One drawn column: its share of the table (percent) and the screen columns its longest word needs. */
export interface TableColumn {
  share: number;
  min: number;
}

/**
 * Column widths (share and minimum) for every table row of a rendering plan. A changed row is drawn apart from its unchanged
 * neighbours (old above new, or in two columns), so one source table becomes several drawn tables. Each piece gets
 * the widths of the whole table it came from — the drawn columns line up across pieces. An old row belongs to the
 * table of the new rows beside it in its changed group, else the table touching that group above or below.
 */
export function tableColumns(groups: Group[]): Map<Block, TableColumn[]> {
  const isRow = (b: Block | undefined): b is Block => !!b && b.kind === "row";
  const newKey = (b: Block) => `n${b.table ?? 0}`;
  const oldKeys = new Map<number, string>();
  const keyOf = new Map<Block, string>();
  for (let i = 0; i < groups.length; i++) {
    const g = groups[i];
    if (g.kind === "same") {
      for (const b of g.blocks) if (isRow(b)) keyOf.set(b, newKey(b));
      continue;
    }
    for (const b of g.neu) if (isRow(b)) keyOf.set(b, newKey(b));
    const prev = groups[i - 1];
    const next = groups[i + 1];
    const above = prev && prev.kind === "same" ? prev.blocks[prev.blocks.length - 1] : undefined;
    const below = next && next.kind === "same" ? next.blocks[0] : undefined;
    const beside = g.neu.find(isRow) ?? (isRow(above) ? above : isRow(below) ? below : undefined);
    for (const b of g.old) {
      if (!isRow(b)) continue;
      const t = b.table ?? 0;
      if (!oldKeys.has(t)) oldKeys.set(t, beside ? newKey(beside) : `o${t}`);
      keyOf.set(b, oldKeys.get(t)!);
    }
  }
  const weights = new Map<string, number[]>();
  const mins = new Map<string, number[]>();
  for (const [b, key] of keyOf) {
    const w = weights.get(key) ?? [];
    const m = mins.get(key) ?? [];
    (b.cells ?? []).forEach((c, j) => {
      // Its text's share — a share alone can still leave a short column narrower than its word (a 5-column table in
      // half a pane: «case» got 2.4%, 15px — 2026-11-26 hand check), so the longest word is kept apart as a minimum
      // that fitColumns holds in pixels.
      const n = Math.min(Math.max(inlineWidth(c), TABLE_CELL_FLOOR), TABLE_CELL_CAP);
      const word = Math.min(longestWord(c), TABLE_WORD_CAP);
      w[j] = Math.max(w[j] ?? TABLE_CELL_FLOOR, n, word);
      m[j] = Math.max(m[j] ?? 1, word);
    });
    weights.set(key, w);
    mins.set(key, m);
  }
  const widths = new Map<string, TableColumn[]>();
  for (const [key, w] of weights) {
    const sum = w.reduce((a, x) => a + x, 0) || 1;
    const m = mins.get(key)!;
    widths.set(key, w.map((x, j) => ({ share: (100 * x) / sum, min: m[j] ?? 1 })));
  }
  const out = new Map<Block, TableColumn[]>();
  for (const [b, key] of keyOf) out.set(b, widths.get(key)!);
  return out;
}

/**
 * Pixel widths of a table's columns in a box `width` pixels wide, one screen column being `colPx` pixels: each column
 * keeps its share, but never less than its longest word plus the cell's padding. Columns held at their minimum leave
 * the rest of the width to the others by their shares. When the minimums alone are wider than the box, the columns get
 * their minimums and the table is wider than the box (it scrolls sideways there). Pieces of one table in boxes of one
 * width get the same widths — the columns still line up. The browser cannot do this itself: a fixed-layout table
 * ignores a column width that mixes percent with a length (Chromium 156, 2026-11-26 probe — `max(%, …)`,
 * `calc(% + px)` fall back to equal columns).
 */
export function fitColumns(cols: TableColumn[], width: number, colPx: number): number[] {
  const floor = cols.map((c) => c.min * colPx + TABLE_CELL_PAD_PX);
  const held = new Set<number>();
  for (;;) {
    const free = width - [...held].reduce((a, i) => a + floor[i], 0);
    const open = cols.map((_, i) => i).filter((i) => !held.has(i));
    const shares = open.reduce((a, i) => a + cols[i].share, 0);
    const short = open.filter((i) => (shares > 0 ? (cols[i].share / shares) * free : 0) < floor[i]);
    if (short.length === 0 && open.length > 0) {
      return cols.map((c, i) => (held.has(i) ? floor[i] : (c.share / shares) * free));
    }
    if (short.length === 0) return floor;
    for (const i of short) held.add(i);
    if (held.size === cols.length) return floor;
  }
}

/**
 * Screen columns of the rendered form's line-number column (design DD-SK-18 line numbers): five digits — the
 * rendered form's line cap is 20,000 — and a gap before the text. Blocks and table rows use the same width, so the
 * numbers stand in one vertical line.
 */
export const LINE_NO_COLS = 6;

/**
 * Pixel widths of a drawn table in a box `width` pixels wide: the line-number column (0 when the table has none), the
 * text columns (fitColumns over what is left), and the whole table — never narrower than the box, wider when the
 * columns' minimums do not fit (it scrolls sideways; the number column stays put on the left).
 */
export function fitTable(cols: TableColumn[], width: number, colPx: number, numbered: boolean): { no: number; cols: number[]; table: number } {
  const no = numbered ? LINE_NO_COLS * colPx : 0;
  const px = fitColumns(cols, Math.max(width - no, 0), colPx);
  return { no, cols: px, table: Math.max(width, no + px.reduce((a, x) => a + x, 0)) };
}

/** Screen columns of a text: a wide character (Hangul, CJK, full width) takes two, others one. */
export function textWidth(s: string): number {
  let n = 0;
  for (const ch of s) {
    const c = ch.codePointAt(0)!;
    const wide = (c >= 0x1100 && c <= 0x115f) || (c >= 0x2e80 && c <= 0xa4cf) || (c >= 0xac00 && c <= 0xd7a3) || (c >= 0xf900 && c <= 0xfaff) || (c >= 0xfe30 && c <= 0xfe4f) || (c >= 0xff00 && c <= 0xff60) || (c >= 0xffe0 && c <= 0xffe6);
    n += wide ? 2 : 1;
  }
  return n;
}

function inlineWidth(xs: Inline[]): number {
  let n = 0;
  for (const x of xs) {
    if (x.k === "text" || x.k === "code" || x.k === "anchor") n += x.k === "anchor" ? 1 : textWidth(x.text);
    else if (x.k !== "br") n += inlineWidth(x.children);
  }
  return n;
}

/** The widest space-separated word of a cell's text, outside inline code (a path in code may break anywhere). */
function longestWord(xs: Inline[]): number {
  let best = 0;
  let run = 0; // a word may run across pieces («**변경** 대상» → «변경» then « 대상»)
  const walk = (ys: Inline[]) => {
    for (const x of ys) {
      if (x.k === "text") {
        const parts = x.text.split(/\s+/);
        parts.forEach((p, i) => {
          if (i > 0) run = 0;
          run += textWidth(p);
          best = Math.max(best, run);
        });
      } else if (x.k === "strong" || x.k === "em" || x.k === "link") walk(x.children);
      else run = 0; // code, anchor, line break end a word
    }
  };
  walk(xs);
  return best;
}

// ---------- the queue tab's work folder (design DD-SK-19) ----------

/** A work folder the queue tab reads `documents/Project_Task.md` from. */
export interface QueueFolder {
  repo: string;
  worktree: string;
}

/** What the person last pressed in the review screen's lists — each one picks the queue tab's work folder its own way. */
export type QueuePick =
  | { kind: "worktree"; repo: string; worktree: string } // a work folder line's name
  | { kind: "repo"; repo: string } // a repository line's name — its original work folder
  | { kind: "document"; repo: string; worktree: string } // a document in a work folder
  | { kind: "commit"; repo: string }; // a document picked from commit history

/**
 * The queue tab's work folder after a pick (design DD-SK-19): the last pressed wins. A work folder line or a document
 * gives its work folder; a repository line gives that repository's original work folder; a document from commit
 * history keeps the chosen folder when it is the same repository's, else (another repository, or none yet) that
 * repository's original work folder. `originalOf` names a repository's original work folder, null when unknown.
 */
export function nextQueueFolder(current: QueueFolder | null, pick: QueuePick, originalOf: (repo: string) => string | null): QueueFolder | null {
  if (pick.kind === "worktree" || pick.kind === "document") return { repo: pick.repo, worktree: pick.worktree };
  if (pick.kind === "commit" && current && current.repo === pick.repo) return current;
  const original = originalOf(pick.repo);
  if (original) return { repo: pick.repo, worktree: original };
  return pick.kind === "repo" ? current : null;
}

// ---------- the history pane's repository (design DD-SK-14) ----------

/**
 * The history pane's repository after a pick (design DD-SK-14): the same presses as the queue tab's — a repository
 * line, a work folder line or a document gives its repository; a document from commit history keeps the shown one
 * (it is that repository's already). Null stays null until something is pressed — the view then shows the first.
 */
export function nextHistoryRepo(current: string | null, pick: QueuePick): string | null {
  return pick.kind === "commit" ? current : pick.repo;
}
