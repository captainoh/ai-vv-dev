// Word-level diff parsing for the chain review engine (design [DD-SK-13]<!--r437301324414-->).
// Input is `git diff --word-diff=porcelain` output. Output is plain data — the view puts it on screen
// as text only, never as HTML.

import { textLines } from "./mdtree.ts";

export type SegKind = "ctx" | "add" | "del";

export interface Segment {
  kind: SegKind;
  text: string;
}

export interface DiffLine {
  segments: Segment[];
  /** Line number in the old file, or null when the line exists only in the new file. */
  oldNo: number | null;
  /** Line number in the new file, or null when the line exists only in the old file. */
  newNo: number | null;
}

export interface Hunk {
  /** Text after the second `@@` — git's guess at the nearest heading. Not shown (design DD-SK-13). */
  heading: string;
  /** Nearest Markdown heading above the hunk, filled by the collector from the file text. */
  title: string;
  oldStart: number;
  newStart: number;
  lines: DiffLine[];
}

export interface SideLine {
  /** null when the line exists on one side only. */
  left: Segment[] | null;
  right: Segment[] | null;
  leftNo: number | null;
  rightNo: number | null;
}

/** The word regex — a Korean word is the space-separated unit. */
export const WORD_REGEX = "[^[:space:]]+";

/** Arguments that make git emit what `parsePorcelain` reads. */
export function wordDiffArgs(context = 3): string[] {
  return [`--word-diff=porcelain`, `--word-diff-regex=${WORD_REGEX}`, `-U${context}`, "--no-color"];
}

const HUNK_HEAD = /^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@ ?(.*)$/;

/** A line being read, with the kinds of rows seen — an empty added or removed line has no segment. */
interface Building {
  segments: Segment[];
  ctx: boolean;
  add: boolean;
  del: boolean;
}

function fresh(): Building {
  return { segments: [], ctx: false, add: false, del: false };
}

/**
 * Parse porcelain word-diff output of one file into hunks of numbered lines of segments.
 * A line is in the old file when it has context or removed text, in the new file when it has
 * context or added text. A kept empty line comes as an empty context row; a line with nothing seen
 * (a bare «~») is an added or removed empty line — in a hunk with no old lines it is added, in one with
 * no new lines it is removed (2026-11-25 measured). Elsewhere which one it is cannot be told from the row,
 * and it is counted in both as before.
 */
export function parsePorcelain(out: string): Hunk[] {
  const hunks: Hunk[] = [];
  let cur: Hunk | null = null;
  let b = fresh();
  let oldNo = 0;
  let newNo = 0;
  // What a bare «~» line is in this hunk: added (no old lines), removed (no new lines) or not knowable.
  let bare: "add" | "del" | "both" = "both";
  const rows = out.split("\n");
  // A trailing newline leaves one empty row — drop it.
  if (rows.length > 0 && rows[rows.length - 1] === "") rows.pop();

  const finish = () => {
    if (cur === null) return;
    const none = !b.ctx && !b.add && !b.del;
    const inOld = (none && bare !== "add") || b.ctx || b.del;
    const inNew = (none && bare !== "del") || b.ctx || b.add;
    cur.lines.push({ segments: b.segments, oldNo: inOld ? oldNo++ : null, newNo: inNew ? newNo++ : null });
    b = fresh();
  };
  const open = (m: RegExpExecArray) => {
    cur = { heading: m[5] ?? "", title: "", oldStart: Number(m[1]), newStart: Number(m[3]), lines: [] };
    hunks.push(cur);
    oldNo = cur.oldStart;
    newNo = cur.newStart;
    // A count left out means one line (git's hunk header form).
    const oldCount = m[2] === undefined ? 1 : Number(m[2]);
    const newCount = m[4] === undefined ? 1 : Number(m[4]);
    bare = oldCount === 0 ? "add" : newCount === 0 ? "del" : "both";
    b = fresh();
  };

  for (const row of rows) {
    const m = HUNK_HEAD.exec(row);
    if (m) {
      if (cur !== null && b.segments.length > 0) finish();
      open(m);
      continue;
    }
    if (cur === null) continue; // file header rows (diff --git, index, ---, +++)
    if (row.startsWith("diff --git ")) break; // one file at a time
    const tag = row.charAt(0);
    const text = row.slice(1);
    if (tag === "~") finish();
    else if (tag === " ") { b.ctx = true; pushSeg(b, "ctx", text); }
    else if (tag === "+") { b.add = true; pushSeg(b, "add", text); }
    else if (tag === "-") { b.del = true; pushSeg(b, "del", text); }
    // "\ No newline at end of file" — not content
  }
  if (cur !== null && b.segments.length > 0) finish();
  return hunks;
}

function pushSeg(line: { segments: Segment[] }, kind: SegKind, text: string): void {
  if (text === "") return;
  const last = line.segments[line.segments.length - 1];
  if (last && last.kind === kind) {
    last.text += text;
  } else {
    line.segments.push({ kind, text });
  }
}

function splitBody(content: string): string[] | null {
  const body = content.endsWith("\n") ? content.slice(0, -1) : content;
  return body === "" ? null : body.split("\n").map((l) => l.replace(/\r$/, ""));
}

/** A whole file shown as added — for files git does not track yet. */
export function allAdded(content: string): Hunk[] {
  const rows = splitBody(content);
  if (!rows) return [];
  const lines = rows.map((t, i) => ({
    segments: t === "" ? [] : [{ kind: "add" as SegKind, text: t }], oldNo: null, newNo: i + 1,
  }));
  return [{ heading: "", title: "", oldStart: 0, newStart: 1, lines }];
}

/** A whole file shown as removed — for deleted files. */
export function allRemoved(content: string): Hunk[] {
  const rows = splitBody(content);
  if (!rows) return [];
  const lines = rows.map((t, i) => ({
    segments: t === "" ? [] : [{ kind: "del" as SegKind, text: t }], oldNo: i + 1, newNo: null,
  }));
  return [{ heading: "", title: "", oldStart: 1, newStart: 0, lines }];
}

/** Pair a line into left (old: ctx + del) and right (new: ctx + add), each with its line number. */
export function toSide(line: DiffLine): SideLine {
  return {
    left: line.oldNo === null ? null : line.segments.filter((s) => s.kind !== "add"),
    right: line.newNo === null ? null : line.segments.filter((s) => s.kind !== "del"),
    leftNo: line.oldNo,
    rightNo: line.newNo,
  };
}

/** First and last line numbers of a hunk on each side, or null when that side has none. */
export function hunkRange(h: Hunk): { old: [number, number] | null; new: [number, number] | null } {
  const olds = h.lines.map((l) => l.oldNo).filter((n): n is number => n !== null);
  const news = h.lines.map((l) => l.newNo).filter((n): n is number => n !== null);
  return {
    old: olds.length ? [olds[0], olds[olds.length - 1]] : null,
    new: news.length ? [news[0], news[news.length - 1]] : null,
  };
}

/**
 * The nearest Markdown heading above line `lineNo` (1-based) — front matter and fenced code are
 * skipped. Returns "" when there is none. git's own hunk heading does not know Markdown.
 */
export function nearestHeading(text: string, lineNo: number): string {
  const rows = text.split("\n").map((l) => l.replace(/\r$/, ""));
  let i = 0;
  if (rows[0] === "---") {
    for (i = 1; i < rows.length && rows[i] !== "---"; i++) { /* skip front matter */ }
    i++;
  }
  let fence: string | null = null;
  let found = "";
  for (; i < Math.min(lineNo - 1, rows.length); i++) {
    const r = rows[i];
    const f = /^\s*(```+|~~~+)/.exec(r);
    if (f) {
      if (fence === null) fence = f[1].charAt(0);
      else if (f[1].charAt(0) === fence) fence = null;
      continue;
    }
    if (fence === null && /^#{1,6}\s+\S/.test(r)) found = r.trim();
  }
  return found;
}

export interface LineCounts {
  added: number;
  removed: number;
}

/** Count changed characters in hunks (spaces excluded) — used by the view's header. */
export function countChars(hunks: readonly Hunk[]): LineCounts {
  let added = 0;
  let removed = 0;
  for (const h of hunks) {
    for (const l of h.lines) {
      for (const s of l.segments) {
        const n = s.text.replace(/\s/g, "").length;
        if (s.kind === "add") added += n;
        else if (s.kind === "del") removed += n;
      }
    }
  }
  return { added, removed };
}

/** Hidden anchors (`<!--r` + twelve digits + `-->`) — the view shows them as a small mark. */
const ANCHOR = /<!--[rt]\d{12}-->/g;

export interface TextPart {
  anchor: boolean;
  text: string;
}

/** Split a text into plain parts and anchor parts. */
export function splitAnchors(text: string): TextPart[] {
  const parts: TextPart[] = [];
  let at = 0;
  for (const m of text.matchAll(ANCHOR)) {
    const i = m.index ?? 0;
    if (i > at) parts.push({ anchor: false, text: text.slice(at, i) });
    parts.push({ anchor: true, text: m[0] });
    at = i + m[0].length;
  }
  if (at < text.length) parts.push({ anchor: false, text: text.slice(at) });
  return parts;
}

// ---------- line numbers from the engine's line alignment (design DD-SK-13 line-number norm · Phase 294) ----------

/**
 * Renumber word-diff lines from the old and new text (design DD-SK-13 — «몇 행» must hold). git's word diff gives an
 * added or removed empty line as a bare «~» (which side is not in the row) and leaves out removed line breaks, so a
 * removed line and the changed line under it come as one row. Each row's old text and new text are matched to the
 * next lines of the old and new file in turn — a glued row takes as many lines as it joins and gets the first one's
 * number; a bare row is kept when both sides have an empty line waiting, else it belongs to the side that has one
 * (2026-11-26 — the engine's own line comparison may align an empty line differently from git, so it is not asked).
 * The segments are never touched; a hunk that does not match is left as it was.
 */
export function renumber(hunks: Hunk[], oldText: string, newText: string): Hunk[] {
  const a = textLines(oldText);
  const b = textLines(newText);
  return hunks.map((h) => renumberHunk(h, a, b) ?? h);
}

function renumberHunk(h: Hunk, a: string[], b: string[]): Hunk | null {
  let i = Math.max(h.oldStart - 1, 0);
  let j = Math.max(h.newStart - 1, 0);
  // Take the next lines of one side until they join into `text`; null when they do not. Compared without whitespace:
  // a row rebuilt from git's pieces may carry one space more than the line (« write » + «+first» + « before» gives the
  // old side «write  before» — 2026-11-26), which made the whole hunk fall back to git's own numbers.
  const bare = (s: string) => s.replace(/\s+/g, "");
  const take = (lines: string[], at: number, text: string): number | null => {
    if (text === "") return at < lines.length && lines[at] === "" ? at + 1 : null;
    const want = bare(text);
    let acc = "";
    let k = at;
    while (acc.length < want.length && k < lines.length) acc += bare(lines[k++]);
    return acc === want ? k : null;
  };
  const out: DiffLine[] = [];
  for (const l of h.lines) {
    const oldText = l.segments.filter((g) => g.kind !== "add").map((g) => g.text).join("");
    const newText = l.segments.filter((g) => g.kind !== "del").map((g) => g.text).join("");
    if (l.segments.length === 0) {
      // An empty row: kept when both sides have an empty line waiting, else an added or removed one on the side that has.
      if (a[i] === "" && b[j] === "") out.push({ segments: l.segments, oldNo: ++i, newNo: ++j });
      else if (a[i] === "") out.push({ segments: l.segments, oldNo: ++i, newNo: null });
      else if (b[j] === "") out.push({ segments: l.segments, oldNo: null, newNo: ++j });
      else return null;
      continue;
    }
    // An empty line removed (or added) right above a changed line has no row at all in git's output — not even a bare
    // «~» — and would join this row invisibly ("" + text is text), sliding every number below by one. A kept empty line
    // always comes as a row of its own, so an empty line still waiting when a row with text arrives is one git left
    // out: it gets its own row first (2026-11-26 hand check — an empty line removed above a changed heading). The
    // engine's own comparison is no witness here — it may align that empty line with another one.
    if (l.oldNo !== null && oldText !== "") while (a[i] === "" && i < a.length) out.push({ segments: [], oldNo: ++i, newNo: null });
    if (l.newNo !== null && newText !== "") while (b[j] === "" && j < b.length) out.push({ segments: [], oldNo: null, newNo: ++j });
    let oldNo: number | null = null;
    let newNo: number | null = null;
    if (l.oldNo !== null) {
      const next = take(a, i, oldText);
      if (next === null) return null;
      oldNo = i + 1;
      i = next;
    }
    if (l.newNo !== null) {
      const next = take(b, j, newText);
      if (next === null) return null;
      newNo = j + 1;
      j = next;
    }
    out.push({ segments: l.segments, oldNo, newNo });
  }
  return { ...h, lines: out };
}
