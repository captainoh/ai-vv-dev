// Chain Review — pane sizes (design DD-SK-13). No `obsidian` import, so `node --test` can run it.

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
