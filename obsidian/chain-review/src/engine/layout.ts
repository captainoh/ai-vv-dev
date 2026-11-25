// Chain Review — pane sizes (design DD-SK-13). No `obsidian` import, so `node --test` can run it.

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
