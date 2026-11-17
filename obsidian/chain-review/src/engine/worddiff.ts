// Word-level diff parsing for the chain review engine (design [DD-SK-13]<!--r437301324414-->).
// Input is `git diff --word-diff=porcelain` output. Output is plain data — the view puts it on screen
// as text only, never as HTML.

export type SegKind = "ctx" | "add" | "del";

export interface Segment {
  kind: SegKind;
  text: string;
}

export interface DiffLine {
  segments: Segment[];
}

export interface Hunk {
  /** Text after the second `@@` — git's guess at the nearest heading. Empty if none. */
  heading: string;
  oldStart: number;
  newStart: number;
  lines: DiffLine[];
}

export interface SideLine {
  /** null when the line exists on one side only. */
  left: Segment[] | null;
  right: Segment[] | null;
}

/** The word regex — a Korean word is the space-separated unit. */
export const WORD_REGEX = "[^[:space:]]+";

/** Arguments that make git emit what `parsePorcelain` reads. */
export function wordDiffArgs(context = 3): string[] {
  return [`--word-diff=porcelain`, `--word-diff-regex=${WORD_REGEX}`, `-U${context}`, "--no-color"];
}

const HUNK_HEAD = /^@@ -(\d+)(?:,\d+)? \+(\d+)(?:,\d+)? @@ ?(.*)$/;

/** Parse porcelain word-diff output of one file into hunks of lines of segments. */
export function parsePorcelain(out: string): Hunk[] {
  const hunks: Hunk[] = [];
  let cur: Hunk | null = null;
  let line: DiffLine = { segments: [] };
  const rows = out.split("\n");
  // A trailing newline leaves one empty row — drop it.
  if (rows.length > 0 && rows[rows.length - 1] === "") rows.pop();

  for (const row of rows) {
    if (cur === null) {
      const m = HUNK_HEAD.exec(row);
      if (m) {
        cur = { heading: m[3] ?? "", oldStart: Number(m[1]), newStart: Number(m[2]), lines: [] };
        hunks.push(cur);
        line = { segments: [] };
      }
      continue; // file header rows (diff --git, index, ---, +++)
    }
    const m = HUNK_HEAD.exec(row);
    if (m) {
      if (line.segments.length > 0) cur.lines.push(line);
      cur = { heading: m[3] ?? "", oldStart: Number(m[1]), newStart: Number(m[2]), lines: [] };
      hunks.push(cur);
      line = { segments: [] };
      continue;
    }
    if (row.startsWith("diff --git ")) {
      // A second file in the same output — the engine asks for one file at a time, so stop here.
      break;
    }
    const tag = row.charAt(0);
    const text = row.slice(1);
    if (tag === "~") {
      cur.lines.push(line);
      line = { segments: [] };
    } else if (tag === " ") {
      pushSeg(line, "ctx", text);
    } else if (tag === "+") {
      pushSeg(line, "add", text);
    } else if (tag === "-") {
      pushSeg(line, "del", text);
    } else if (tag === "\\") {
      // "\ No newline at end of file" — not content
    }
  }
  if (cur !== null && line.segments.length > 0) cur.lines.push(line);
  return hunks;
}

function pushSeg(line: DiffLine, kind: SegKind, text: string): void {
  if (text === "") return;
  const last = line.segments[line.segments.length - 1];
  if (last && last.kind === kind) {
    last.text += text;
  } else {
    line.segments.push({ kind, text });
  }
}

/** A whole file shown as added — for files git does not track yet. */
export function allAdded(content: string): Hunk[] {
  const body = content.endsWith("\n") ? content.slice(0, -1) : content;
  if (body === "") return [];
  const lines = body.split("\n").map((t) => ({ segments: t === "" ? [] : [{ kind: "add" as SegKind, text: t.replace(/\r$/, "") }] }));
  return [{ heading: "", oldStart: 0, newStart: 1, lines }];
}

/** A whole file shown as removed — for deleted files. */
export function allRemoved(content: string): Hunk[] {
  const body = content.endsWith("\n") ? content.slice(0, -1) : content;
  if (body === "") return [];
  const lines = body.split("\n").map((t) => ({ segments: t === "" ? [] : [{ kind: "del" as SegKind, text: t.replace(/\r$/, "") }] }));
  return [{ heading: "", oldStart: 1, newStart: 0, lines }];
}

/** Pair a line into left (old: ctx + del) and right (new: ctx + add). */
export function toSide(line: DiffLine): SideLine {
  const hasCtx = line.segments.some((s) => s.kind === "ctx");
  const hasAdd = line.segments.some((s) => s.kind === "add");
  const hasDel = line.segments.some((s) => s.kind === "del");
  const left = line.segments.filter((s) => s.kind !== "add");
  const right = line.segments.filter((s) => s.kind !== "del");
  if (line.segments.length === 0) return { left: [], right: [] }; // an empty context line
  return {
    left: hasCtx || hasDel ? left : null,
    right: hasCtx || hasAdd ? right : null,
  };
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
