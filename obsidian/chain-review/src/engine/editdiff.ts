// The colouring of the change view that is itself the editor (design DD-SK-21 · Q-547 plan round 4).
// The editor holds the new text; this module says, from the old text and the editor's text, which new lines are
// added or changed and which words in them, where the deleted lines sit as blocks, which unchanged runs fold, and —
// side by side — where each column needs empty lines so the same line stands level in both.
// Like the rest of the engine it does not import `obsidian` or CodeMirror; Node's built-in test runner covers it.

import { diffTexts, textLines } from "./mdtree.ts";
import type { Range } from "./mdtree.ts";

/** Lines kept on each side of a folded unchanged run — the raw view's three context lines (design DD-SK-13). */
export const EDIT_CONTEXT = 3;

/**
 * Whether the editor shows the whole text unfolded (design DD-SK-21): «whole file» on, or opened from the rendered
 * form — that form is always the whole file and locks «whole file» while it is on (DD-SK-18), so its editor must not
 * fold either (Q-552). With the rendered form off the editor follows «whole file» again.
 */
export function editWhole(wholeFile: boolean, rendered: boolean): boolean {
  return wholeFile || rendered;
}

/** The pause after typing before the view is coloured again — 300 ms with no setting, design DD-SK-21 (measured in Phase 308). */
export const RECOLOUR_PAUSE_MS = 300;

/** A deleted line drawn as a block in the one-line view: its old number, text and coloured word ranges. */
export interface DeletedLine {
  no: number;
  text: string;
  marks: Range[];
}

/** Deleted lines that stand together before new line `before` (one past the last new line: at the end). */
export interface DeletedBlock {
  before: number;
  lines: DeletedLine[];
}

/** A folded unchanged run: new lines [from, to] and, side by side, the old line where it starts. */
export interface Fold {
  from: number;
  to: number;
  oldFrom: number;
}

/** Empty lines one column needs before its line `before` (one past its last line: at the end). */
export interface Gap {
  before: number;
  count: number;
}

export interface EditPlan {
  /** New lines that are added (no old partner) — tinted whole. */
  added: Set<number>;
  /** New lines that replace an old line — tinted, with their words coloured. */
  changed: Set<number>;
  /** Coloured word ranges of each changed or added new line. */
  newMarks: Map<number, Range[]>;
  /** Old lines that are removed or replaced, with their coloured word ranges — the old column side by side. */
  oldChanged: Set<number>;
  oldMarks: Map<number, Range[]>;
  /** The one-line view's deleted blocks — removed and replaced old lines, above the new lines of their run. */
  deleted: DeletedBlock[];
  /** Unchanged runs to fold when «whole file» is off; empty when it is on or nothing changed. */
  folds: Fold[];
  /** Side by side: empty lines in the old column and in the editor so the same line stands level. */
  oldGaps: Gap[];
  newGaps: Gap[];
  /** Characters coloured on each side — the head's counts (design DD-SK-13 · chars). */
  added_chars: number;
  removed_chars: number;
  /** New and old line counts. */
  newLines: number;
  oldLines: number;
}

/**
 * The colouring of the editor for an old text and the editor's text (design DD-SK-21): the engine's whole-file
 * comparison (`diffTexts`) turned into new-line tints, word ranges, deleted blocks, folds and side-by-side gaps.
 * `context` is the lines kept around a folded run; null — «whole file» — folds nothing.
 */
export function editPlan(oldText: string, newText: string, context: number | null = EDIT_CONTEXT): EditPlan {
  const { oldSide, newSide, order } = diffTexts(oldText, newText);
  const a = textLines(oldText);
  const plan: EditPlan = {
    added: new Set(),
    changed: new Set(),
    newMarks: newSide.marks,
    oldChanged: oldSide.changed,
    oldMarks: oldSide.marks,
    deleted: [],
    folds: [],
    oldGaps: [],
    newGaps: [],
    added_chars: sumMarks(newSide.marks),
    removed_chars: sumMarks(oldSide.marks),
    newLines: textLines(newText).length,
    oldLines: a.length,
  };
  // Runs: unchanged lines in a row, or one changed run (removed and added lines between two unchanged lines).
  let p = 0;
  let anyChange = false;
  const same: Array<{ from: number; to: number; oldFrom: number }> = [];
  while (p < order.length) {
    if (!order[p].changed) {
      const start = p;
      while (p < order.length && !order[p].changed) p++;
      same.push({ from: order[start].newNo!, to: order[p - 1].newNo!, oldFrom: order[start].oldNo! });
      continue;
    }
    anyChange = true;
    const dels: number[] = [];
    let adds = 0;
    let firstNew: number | null = null;
    while (p < order.length && order[p].changed) {
      const pr = order[p];
      if (pr.oldNo !== null) dels.push(pr.oldNo);
      if (pr.newNo !== null) {
        adds++;
        if (firstNew === null) firstNew = pr.newNo;
        if (pr.oldNo === null) plan.added.add(pr.newNo);
        else plan.changed.add(pr.newNo);
      }
      p++;
    }
    // Where the run ends on each side: the next unchanged pair's lines, else one past the end.
    const nextOld = p < order.length ? order[p].oldNo! : plan.oldLines + 1;
    const nextNew = p < order.length ? order[p].newNo! : plan.newLines + 1;
    if (dels.length > 0) {
      plan.deleted.push({
        before: firstNew ?? nextNew,
        lines: dels.map((no) => ({ no, text: a[no - 1], marks: oldSide.marks.get(no) ?? [] })),
      });
    }
    if (adds > dels.length) plan.oldGaps.push({ before: nextOld, count: adds - dels.length });
    if (dels.length > adds) plan.newGaps.push({ before: nextNew, count: dels.length - adds });
  }
  if (context !== null && anyChange) {
    for (let k = 0; k < same.length; k++) {
      const r = same[k];
      const head = k === 0 && r.from === 1 ? 0 : context; // nothing changed above: no lines kept on top
      const tail = k === same.length - 1 && r.to === plan.newLines ? 0 : context; // nothing below: none at the bottom
      const from = r.from + head;
      const to = r.to - tail;
      if (to >= from) plan.folds.push({ from, to, oldFrom: r.oldFrom + head });
    }
  }
  return plan;
}

function sumMarks(marks: Map<number, Range[]>): number {
  let n = 0;
  for (const rs of marks.values()) for (const r of rs) n += r.to - r.from;
  return n;
}

/**
 * The new line to put the reading place back at after the editor is coloured again or redrawn: the same line number,
 * held inside the text.
 */
export function clampLine(no: number, lines: number): number {
  return Math.min(Math.max(1, Math.round(no) || 1), Math.max(1, lines));
}
