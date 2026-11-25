// Chain Review — pane sizes (design DD-SK-13). No `obsidian` import, so `node --test` can run it.

/** Change view: one line · side by side · whole file (design DD-SK-13 — whole file for changed files only). */
export type Layout = "inline" | "split" | "whole";

export function asLayout(v: unknown): Layout {
  return v === "split" || v === "whole" ? v : "inline";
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
