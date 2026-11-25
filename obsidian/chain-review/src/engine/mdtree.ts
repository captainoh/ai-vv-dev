// The rendered form of the chain review engine (design [DD-SK-18]<!--r633947974302-->): Markdown text is parsed into
// blocks and inline pieces of fixed kinds only — there is no HTML node, so no text of the document ever becomes an
// element name or attribute. Every text piece keeps its source line and column, so the word-level diff can be laid
// on the drawn text. Node standard library only — no `obsidian`, no package (design DD-SK-18 first norm).


/** An inline piece. Text-like pieces keep their source line (1-based) and column (0-based) and source length. */
export type Inline =
  | { k: "text"; text: string; line: number; col: number; len: number }
  | { k: "code"; text: string; line: number; col: number; len: number }
  | { k: "anchor"; text: string; line: number; col: number; len: number }
  | { k: "strong"; children: Inline[] }
  | { k: "em"; children: Inline[] }
  | { k: "link"; href: string; children: Inline[] }
  | { k: "br" };

export type BlockKind = "front" | "heading" | "para" | "item" | "row" | "quote" | "code" | "hr";

/** A block: one heading, paragraph, list item, table row, quote line, code block, rule or the front matter. */
export interface Block {
  kind: BlockKind;
  /** Source lines the block covers, 1-based, inclusive. */
  from: number;
  to: number;
  /** heading: 1..6 */
  level?: number;
  /** item, quote: nesting depth from 0 */
  depth?: number;
  /** item: numbered list, and its mark as written (`-`, `1.`) */
  ordered?: boolean;
  marker?: string;
  /** quote: the call-out kind on its first line (`> [!NOTE]`), lower case */
  callout?: string;
  /** row: the table it belongs to (rows of one table share it) and whether it is the header row */
  table?: number;
  header?: boolean;
  cells?: Inline[][];
  /** heading, para, item, quote */
  inline?: Inline[];
  /** code, front: the raw lines */
  lang?: string;
  lines?: Array<{ text: string; line: number }>;
}

const FENCE = /^\s*(```+|~~~+)\s*([^`\s]*)/;
const HEADING = /^(#{1,6})\s+(.*?)\s*$/;
const RULE = /^ {0,3}([-*_])( *\1){2,} *$/;
const ITEM = /^(\s*)([-*+]|\d+[.)])\s+(.*)$/;
const QUOTE = /^(\s*(?:>\s?)+)(.*)$/;
// A separator cell is one dash or more, with an optional colon each side (GFM) — «:-:» and «--:» count too.
const TABLE_SEP = /^\s*\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)*\|?\s*$/;
const ANCHOR = /^<!--[rt]\d{12}-->/;
const LINK = /^\[([^\]]*)\]\(([^)\s]+)\)/;
const BR = /^<br\s*\/?>/i;

/** Parse Markdown text into blocks of the fixed kinds (design DD-SK-18). Anything outside them stays text. */
export function parseBlocks(text: string): Block[] {
  const rows = text.split("\n").map((r) => r.replace(/\r$/, ""));
  if (rows.length > 0 && rows[rows.length - 1] === "" && text.endsWith("\n")) rows.pop();
  const blocks: Block[] = [];
  let i = 0;
  const at = (n: number) => n + 1; // row index → line number
  if (rows[0] === "---") {
    let j = 1;
    while (j < rows.length && rows[j] !== "---") j++;
    if (j < rows.length) {
      blocks.push({ kind: "front", from: 1, to: at(j), lines: rows.slice(0, j + 1).map((t, n) => ({ text: t, line: at(n) })) });
      i = j + 1;
    }
  }
  let tableId = 0;
  let para: Block | null = null;
  let item: Block | null = null;
  const end = () => {
    para = null;
    item = null;
  };
  for (; i < rows.length; i++) {
    const r = rows[i];
    const line = at(i);
    if (r.trim() === "") {
      end();
      continue;
    }
    const f = FENCE.exec(r);
    if (f) {
      end();
      const mark = f[1];
      const lines: Array<{ text: string; line: number }> = [];
      let j = i + 1;
      for (; j < rows.length; j++) {
        const close = FENCE.exec(rows[j]);
        if (close && close[1].charAt(0) === mark.charAt(0) && close[1].length >= mark.length && close[2] === "") break;
        lines.push({ text: rows[j], line: at(j) });
      }
      blocks.push({ kind: "code", from: line, to: at(Math.min(j, rows.length - 1)), lang: f[2], lines });
      i = j;
      continue;
    }
    const h = HEADING.exec(r);
    if (h) {
      end();
      const start = r.indexOf(h[2]);
      blocks.push({ kind: "heading", from: line, to: line, level: h[1].length, inline: parseInline(h[2], line, start, false) });
      continue;
    }
    if (RULE.test(r)) {
      end();
      blocks.push({ kind: "hr", from: line, to: line });
      continue;
    }
    if (r.trimStart().startsWith("|")) {
      end();
      const prev = blocks[blocks.length - 1];
      const inTable = !!prev && prev.kind === "row" && prev.to === line - 1;
      // Only a table's first row can be its header, and only the line right under that header is its separator —
      // a data row of lone dashes («| - | - |») further down stays a row.
      const isHeader = !inTable && i + 1 < rows.length && rows[i + 1].trimStart().startsWith("|") && TABLE_SEP.test(rows[i + 1]);
      const table = inTable ? prev.table! : ++tableId;
      if (inTable && prev.header && prev.from === prev.to && TABLE_SEP.test(r)) {
        prev.to = line; // the separator belongs to the header row above it
        continue;
      }
      blocks.push({ kind: "row", from: line, to: line, table, header: isHeader, cells: parseCells(r, line) });
      continue;
    }
    const q = QUOTE.exec(r);
    if (q && r.trimStart().startsWith(">")) {
      end();
      const depth = (q[1].match(/>/g) ?? []).length - 1;
      const col = q[1].length;
      const c = /^\[!(\w+)\][+-]?\s*(.*)$/.exec(q[2]);
      if (c) {
        const start = col + q[2].indexOf(c[2]);
        blocks.push({ kind: "quote", from: line, to: line, depth, callout: c[1].toLowerCase(), inline: parseInline(c[2], line, start, false) });
      } else blocks.push({ kind: "quote", from: line, to: line, depth, inline: parseInline(q[2], line, col, false) });
      continue;
    }
    const m = ITEM.exec(r);
    if (m) {
      para = null;
      const col = r.length - m[3].length; // the item text runs to the end of the line
      item = { kind: "item", from: line, to: line, depth: Math.floor(m[1].replace(/\t/g, "  ").length / 2), ordered: /\d/.test(m[2]), marker: m[2], inline: parseInline(m[3], line, col, false) };
      blocks.push(item);
      continue;
    }
    const lead = r.length - r.trimStart().length;
    const cont = item as Block | null;
    if (cont && lead > 0) {
      // A continuation line of a list item — joined with a space, as Markdown does.
      cont.to = line;
      cont.inline!.push({ k: "text", text: " ", line, col: lead, len: 0 }, ...parseInline(r.trimStart(), line, lead, false));
      continue;
    }
    const p = para as Block | null;
    if (p) {
      p.to = line;
      p.inline!.push({ k: "text", text: " ", line, col: lead, len: 0 }, ...parseInline(r.trimStart(), line, lead, false));
      continue;
    }
    item = null;
    para = { kind: "para", from: line, to: line, inline: parseInline(r.trimStart(), line, lead, false) };
    blocks.push(para);
  }
  return blocks;
}

/** Table cells of one row line, split on unescaped `|`. A `<br>` inside a cell is a line break. */
function parseCells(r: string, line: number): Inline[][] {
  const cells: Inline[][] = [];
  let i = r.indexOf("|") + 1;
  let start = i;
  let tick = false;
  for (; i <= r.length; i++) {
    const ch = r.charAt(i);
    if (ch === "`") tick = !tick;
    if (i === r.length || (ch === "|" && r.charAt(i - 1) !== "\\" && !tick)) {
      const raw = r.slice(start, i);
      if (i === r.length && raw.trim() === "") break; // nothing after the last bar
      const lead = raw.length - raw.trimStart().length;
      cells.push(parseInline(raw.trim(), line, start + lead, true));
      start = i + 1;
    }
  }
  return cells;
}

/**
 * Inline pieces of one source line part `s` starting at column `col`. Only the fixed kinds are recognised —
 * hidden anchors, inline code, links (kept as text with the address beside), `**strong**`, `*em*`, and `<br>` when
 * `br` (table cells). Everything else — raw HTML, embeds, images, maths — stays text.
 */
export function parseInline(s: string, line: number, col: number, br: boolean): Inline[] {
  const out: Inline[] = [];
  let buf = "";
  let bufCol = col;
  let bufLen = 0;
  const flush = () => {
    if (buf !== "") out.push({ k: "text", text: buf, line, col: bufCol, len: bufLen });
    buf = "";
    bufLen = 0;
  };
  let i = 0;
  while (i < s.length) {
    const rest = s.slice(i);
    const here = col + i;
    const a = ANCHOR.exec(rest);
    if (a) {
      flush();
      out.push({ k: "anchor", text: a[0], line, col: here, len: a[0].length });
      i += a[0].length;
      bufCol = col + i;
      continue;
    }
    if (rest.charAt(0) === "`") {
      const ticks = /^`+/.exec(rest)![0];
      const close = rest.indexOf(ticks, ticks.length);
      if (close > 0) {
        flush();
        out.push({ k: "code", text: rest.slice(ticks.length, close), line, col: here + ticks.length, len: close - ticks.length });
        i += close + ticks.length;
        bufCol = col + i;
        continue;
      }
    }
    if (br) {
      const b = BR.exec(rest);
      if (b) {
        flush();
        out.push({ k: "br" });
        i += b[0].length;
        bufCol = col + i;
        continue;
      }
    }
    if (rest.startsWith("![")) {
      // An image stays text — it is not drawn and its address is not read (design DD-SK-18).
      const img = LINK.exec(rest.slice(1));
      if (img) {
        if (buf === "") bufCol = here;
        buf += "!" + img[0];
        bufLen += 1 + img[0].length;
        i += 1 + img[0].length;
        continue;
      }
    }
    const l = LINK.exec(rest);
    if (l) {
      flush();
      out.push({ k: "link", href: l[2], children: parseInline(l[1], line, here + 1, br) });
      i += l[0].length;
      bufCol = col + i;
      continue;
    }
    if (rest.startsWith("**")) {
      const close = rest.indexOf("**", 2);
      if (close > 2) {
        flush();
        out.push({ k: "strong", children: parseInline(rest.slice(2, close), line, here + 2, br) });
        i += close + 2;
        bufCol = col + i;
        continue;
      }
    }
    if (rest.charAt(0) === "*" && rest.charAt(1) !== "*" && rest.charAt(1) !== " ") {
      const close = rest.indexOf("*", 1);
      if (close > 1 && rest.charAt(close - 1) !== " ") {
        flush();
        out.push({ k: "em", children: parseInline(rest.slice(1, close), line, here + 1, br) });
        i += close + 1;
        bufCol = col + i;
        continue;
      }
    }
    if (rest.charAt(0) === "\\" && rest.length > 1 && /[\\`*_|[\]#<>-]/.test(rest.charAt(1))) {
      // An escaped mark: shown as the mark alone, two source characters.
      flush();
      out.push({ k: "text", text: rest.charAt(1), line, col: here, len: 2 });
      i += 2;
      bufCol = col + i;
      continue;
    }
    if (buf === "") bufCol = here;
    buf += rest.charAt(0);
    bufLen += 1;
    i += 1;
  }
  flush();
  return out;
}

// ---------- headings (design DD-SK-18 — the heading list comes from the source `#` lines) ----------

export interface HeadingEntry {
  level: number;
  /** The heading's source text after the `#` marks — hidden anchors are kept for the screen to shrink. */
  text: string;
  line: number;
}

/** The heading list of parsed blocks: `#` lines only — code blocks and front matter are blocks of their own. */
export function headingList(blocks: Block[], text: string): HeadingEntry[] {
  const rows = text.split("\n");
  return blocks
    .filter((b) => b.kind === "heading")
    .map((b) => ({ level: b.level!, text: (HEADING.exec(rows[b.from - 1].replace(/\r$/, "")) ?? ["", "", ""])[2], line: b.from }));
}

// ---------- laying the changes on the rendered form (design DD-SK-18) ----------

/** A changed source range on one line: columns [from, to). */
export interface Range {
  from: number;
  to: number;
}

/** One side of a whole-file diff: its text, its changed lines and the changed ranges on each line. */
export interface Side {
  text: string;
  changed: Set<number>;
  marks: Map<number, Range[]>;
}

/** A group of the drawn form: unchanged blocks drawn once (new side), or changed blocks drawn old and new. */
export type Group = { kind: "same"; blocks: Block[] } | { kind: "changed"; old: Block[]; neu: Block[]; at: number };

export interface RenderPlan {
  oldSide: Side;
  newSide: Side;
  groups: Group[];
  /** Changed blocks whose change is in marks only — nothing drawn to colour (design DD-SK-18 «꾸밈만 바뀌었다»). */
  markupOnly: Set<Block>;
  headings: Array<HeadingEntry & { changed: boolean }>;
}

/** One line of the comparison: its numbers on each side and whether it changed. */
export interface Pair {
  oldNo: number | null;
  newNo: number | null;
  changed: boolean;
}

/** Lines of a text — a trailing newline does not make an extra empty line; a carriage return is dropped. */
export function textLines(text: string): string[] {
  const rows = text.split("\n").map((r) => r.replace(/\r$/, ""));
  if (rows.length > 0 && rows[rows.length - 1] === "" && text.endsWith("\n")) rows.pop();
  return text === "" ? [] : rows;
}

/**
 * Lines above which the rendered form is not drawn — the raw view is kept with a note (design DD-SK-18 size cap).
 * A safety cap only (design DD-SK-18 — settled 2026-11-25): the largest chain document has 2,911 lines.
 */
export const RENDER_LINE_CAP = 20_000;

/** Edit distance beyond which the line comparison stops and treats the middle as one replaced run. */
export const LINE_DIFF_LIMIT = 2000;

/**
 * Line comparison of two texts (design DD-SK-18 — the engine compares old and new text itself): Myers' O(ND) after
 * trimming the common head and tail. Returns per line «eq» · «del» · «add» in order.
 */
export function diffLines(a: string[], b: string[]): Array<"eq" | "del" | "add"> {
  let head = 0;
  while (head < a.length && head < b.length && a[head] === b[head]) head++;
  let tail = 0;
  while (tail < a.length - head && tail < b.length - head && a[a.length - 1 - tail] === b[b.length - 1 - tail]) tail++;
  const x = a.slice(head, a.length - tail);
  const y = b.slice(head, b.length - tail);
  const mid = myers(x, y);
  return [...Array(head).fill("eq"), ...mid, ...Array(tail).fill("eq")];
}

function myers(a: string[], b: string[]): Array<"eq" | "del" | "add"> {
  const n = a.length;
  const m = b.length;
  if (n === 0) return Array(m).fill("add");
  if (m === 0) return Array(n).fill("del");
  const max = n + m;
  const off = max;
  let v = new Int32Array(2 * max + 2);
  const trace: Int32Array[] = [];
  for (let d = 0; d <= max; d++) {
    if (d > LINE_DIFF_LIMIT) return [...Array(n).fill("del"), ...Array(m).fill("add")];
    trace.push(v.slice());
    for (let k = -d; k <= d; k += 2) {
      let px: number;
      if (k === -d || (k !== d && v[off + k - 1] < v[off + k + 1])) px = v[off + k + 1];
      else px = v[off + k - 1] + 1;
      let py = px - k;
      while (px < n && py < m && a[px] === b[py]) {
        px++;
        py++;
      }
      v[off + k] = px;
      if (px >= n && py >= m) return backtrack(trace, v, n, m, off, d);
    }
  }
  return [];
}

function backtrack(trace: Int32Array[], last: Int32Array, n: number, m: number, off: number, d: number): Array<"eq" | "del" | "add"> {
  const out: Array<"eq" | "del" | "add"> = [];
  let x = n;
  let y = m;
  for (let s = d; s > 0; s--) {
    const v = trace[s];
    const k = x - y;
    const prevK = k === -s || (k !== s && v[off + k - 1] < v[off + k + 1]) ? k + 1 : k - 1;
    const prevX = v[off + prevK];
    const prevY = prevX - prevK;
    while (x > prevX && y > prevY) {
      out.push("eq");
      x--;
      y--;
    }
    if (x === prevX) {
      out.push("add");
      y--;
    } else {
      out.push("del");
      x--;
    }
  }
  while (x > 0 && y > 0) {
    out.push("eq");
    x--;
    y--;
  }
  void last;
  return out.reverse();
}

/** Word pieces of a line: runs of non-space (words) and runs of space, with their columns. */
function words(line: string): Array<{ text: string; col: number; word: boolean }> {
  return Array.from(line.matchAll(/\s+|\S+/g), (m) => ({ text: m[0], col: m.index ?? 0, word: !/^\s/.test(m[0]) }));
}

/** Token pairs beyond which a changed line pair is coloured whole instead of word by word. */
export const WORD_DIFF_LIMIT = 250_000;

/**
 * The changed word ranges of a changed line pair (design DD-SK-18 — words split on spaces, like the git word regex
 * of the original view): the longest common run of words is kept, every other word is coloured on its side.
 */
export function diffWords(oldLine: string, newLine: string): { old: Range[]; neu: Range[] } {
  const a = words(oldLine).filter((w) => w.word);
  const b = words(newLine).filter((w) => w.word);
  const whole = (line: string): Range[] => (line.trim() === "" ? [] : [{ from: 0, to: line.length }]);
  if (a.length * b.length > WORD_DIFF_LIMIT) return { old: whole(oldLine), neu: whole(newLine) };
  const lcs = Array.from({ length: a.length + 1 }, () => new Int32Array(b.length + 1));
  for (let i = a.length - 1; i >= 0; i--)
    for (let j = b.length - 1; j >= 0; j--) lcs[i][j] = a[i].text === b[j].text ? lcs[i + 1][j + 1] + 1 : Math.max(lcs[i + 1][j], lcs[i][j + 1]);
  const keepA = new Set<number>();
  const keepB = new Set<number>();
  for (let i = 0, j = 0; i < a.length && j < b.length; ) {
    if (a[i].text === b[j].text) {
      keepA.add(i++);
      keepB.add(j++);
    } else if (lcs[i + 1][j] >= lcs[i][j + 1]) i++;
    else j++;
  }
  const ranges = (ws: typeof a, keep: Set<number>): Range[] => {
    const out: Range[] = [];
    ws.forEach((w, i) => {
      if (keep.has(i)) return;
      const last = out[out.length - 1];
      // Neighbouring coloured words join across the space between them.
      if (last && i > 0 && !keep.has(i - 1)) last.to = w.col + w.text.length;
      else out.push({ from: w.col, to: w.col + w.text.length });
    });
    return out;
  };
  return { old: ranges(a, keepA), neu: ranges(b, keepB) };
}

/**
 * Both sides of a comparison the engine makes itself from the old and new text (design DD-SK-18): changed lines on
 * each side, the coloured word ranges of each changed line, and the lines in order. Removed and added lines of one
 * run are paired in order — a pair is compared word by word; an unpaired line is coloured whole.
 */
export function diffTexts(oldText: string, newText: string): { oldSide: Side; newSide: Side; order: Pair[] } {
  const a = textLines(oldText);
  const b = textLines(newText);
  const ops = diffLines(a, b);
  const oldSide: Side = { text: a.join("\n"), changed: new Set(), marks: new Map() };
  const newSide: Side = { text: b.join("\n"), changed: new Set(), marks: new Map() };
  const order: Pair[] = [];
  let i = 0;
  let j = 0;
  for (let p = 0; p < ops.length; ) {
    if (ops[p] === "eq") {
      order.push({ oldNo: ++i, newNo: ++j, changed: false });
      p++;
      continue;
    }
    const dels: number[] = [];
    const adds: number[] = [];
    while (p < ops.length && ops[p] !== "eq") {
      if (ops[p] === "del") dels.push(++i);
      else adds.push(++j);
      p++;
    }
    const k = Math.min(dels.length, adds.length);
    for (let q = 0; q < Math.max(dels.length, adds.length); q++) {
      const o = q < dels.length ? dels[q] : null;
      const n = q < adds.length ? adds[q] : null;
      if (o !== null) oldSide.changed.add(o);
      if (n !== null) newSide.changed.add(n);
      if (q < k) {
        const w = diffWords(a[o! - 1], b[n! - 1]);
        if (w.old.length) oldSide.marks.set(o!, w.old);
        if (w.neu.length) newSide.marks.set(n!, w.neu);
      } else if (o !== null && a[o - 1].trim() !== "") oldSide.marks.set(o, [{ from: 0, to: a[o - 1].length }]);
      else if (n !== null && b[n - 1].trim() !== "") newSide.marks.set(n, [{ from: 0, to: b[n - 1].length }]);
      order.push({ oldNo: o, newNo: n, changed: true });
    }
  }
  return { oldSide, newSide, order };
}

/** Which block covers each line (index into blocks), -1 for none. */
function blockIndex(blocks: Block[], lines: number): Int32Array {
  const at = new Int32Array(lines + 2).fill(-1);
  blocks.forEach((b, i) => {
    for (let n = b.from; n <= b.to && n < at.length; n++) at[n] = i;
  });
  return at;
}

/**
 * The drawing plan of a whole-file diff (design DD-SK-18): blocks touched by a changed line are joined into changed
 * groups (old blocks and new blocks), everything else is drawn once from the new side.
 */
export function renderPlan(oldText: string, newText: string): RenderPlan {
  const { oldSide, newSide, order } = diffTexts(oldText, newText);
  const oldBlocks = parseBlocks(oldSide.text);
  const newBlocks = parseBlocks(newSide.text);
  const oldAt = blockIndex(oldBlocks, oldSide.text.split("\n").length);
  const newAt = blockIndex(newBlocks, newSide.text.split("\n").length);
  const touchOld = new Set<number>();
  const touchNew = new Set<number>();
  for (const n of oldSide.changed) if (oldAt[n] >= 0) touchOld.add(oldAt[n]);
  for (const n of newSide.changed) if (newAt[n] >= 0) touchNew.add(newAt[n]);
  // A line in a touched block on either side touches its block on the other side too — until nothing grows.
  const lineTouched = (o: Pair) =>
    o.changed || (o.oldNo !== null && touchOld.has(oldAt[o.oldNo])) || (o.newNo !== null && touchNew.has(newAt[o.newNo]));
  for (let grown = true; grown; ) {
    grown = false;
    for (const o of order) {
      if (!lineTouched(o)) continue;
      if (o.oldNo !== null && oldAt[o.oldNo] >= 0 && !touchOld.has(oldAt[o.oldNo])) {
        touchOld.add(oldAt[o.oldNo]);
        grown = true;
      }
      if (o.newNo !== null && newAt[o.newNo] >= 0 && !touchNew.has(newAt[o.newNo])) {
        touchNew.add(newAt[o.newNo]);
        grown = true;
      }
    }
  }
  const groups: Group[] = [];
  let lastNew = 0;
  for (const o of order) {
    const touched = lineTouched(o);
    let g = groups[groups.length - 1];
    if (touched) {
      if (!g || g.kind !== "changed") {
        g = { kind: "changed", old: [], neu: [], at: o.newNo ?? lastNew + 1 };
        groups.push(g);
      }
      if (o.oldNo !== null && oldAt[o.oldNo] >= 0 && !g.old.includes(oldBlocks[oldAt[o.oldNo]])) g.old.push(oldBlocks[oldAt[o.oldNo]]);
      if (o.newNo !== null && newAt[o.newNo] >= 0 && !g.neu.includes(newBlocks[newAt[o.newNo]])) g.neu.push(newBlocks[newAt[o.newNo]]);
    } else if (o.newNo !== null && newAt[o.newNo] >= 0) {
      if (!g || g.kind !== "same") {
        g = { kind: "same", blocks: [] };
        groups.push(g);
      }
      const b = newBlocks[newAt[o.newNo]];
      if (!g.blocks.includes(b)) g.blocks.push(b);
    }
    if (o.newNo !== null) lastNew = o.newNo;
  }
  const markupOnly = new Set<Block>();
  for (const g of groups) {
    if (g.kind !== "changed") continue;
    // A new block whose drawn text equals an old block's in the same group changed in marks only (a word that
    // gained «**» comes from git as a replaced word, so its ranges meet drawn text; this catches it).
    const unpaired = [...g.old];
    for (const b of g.neu) {
      const i = unpaired.findIndex((o) => drawnText([o]) === drawnText([b]));
      if (i < 0) continue;
      markupOnly.add(b);
      markupOnly.add(unpaired[i]);
      unpaired.splice(i, 1);
    }
    for (const [blocks, side] of [[g.old, oldSide], [g.neu, newSide]] as const) {
      for (const b of blocks) if (!markupOnly.has(b) && isChanged(b, side) && !hasDrawnMark(b, side)) markupOnly.add(b);
    }
  }
  const heads = headingList(newBlocks, newSide.text);
  const headings = heads.map((h, i) => {
    const next = i + 1 < heads.length ? heads[i + 1].line : Number.MAX_SAFE_INTEGER;
    const changed = groups.some(
      (g) => g.kind === "changed" && ((g.at >= h.line && g.at < next) || g.neu.some((b) => b.from < next && b.to >= h.line)),
    );
    return { ...h, changed };
  });
  return { oldSide, newSide, groups, markupOnly, headings };
}

/** What a reader sees of blocks: their text pieces and code lines, with the kind of each block. */
function drawnText(blocks: Block[]): string {
  return blocks
    .map((b) => `${b.kind}:${b.kind === "code" || b.kind === "front" ? (b.lines ?? []).map((l) => l.text).join("\n") : textPieces(b).map((p) => p.text).join("")}`)
    .join("\n");
}

function isChanged(b: Block, side: Side): boolean {
  for (let n = b.from; n <= b.to; n++) if (side.changed.has(n)) return true;
  return false;
}

/** Text-like pieces of a block, in order. */
export function textPieces(b: Block): Array<Extract<Inline, { line: number }>> {
  const out: Array<Extract<Inline, { line: number }>> = [];
  const walk = (xs: Inline[]) => {
    for (const x of xs) {
      if (x.k === "text" || x.k === "code" || x.k === "anchor") out.push(x);
      else if (x.k === "strong" || x.k === "em" || x.k === "link") walk(x.children);
    }
  };
  if (b.inline) walk(b.inline);
  if (b.cells) for (const c of b.cells) walk(c);
  return out;
}

/** A changed block has something drawn to colour: a coloured range meets a text piece, or it is a code / front line. */
function hasDrawnMark(b: Block, side: Side): boolean {
  if (b.kind === "code" || b.kind === "front") {
    for (const l of b.lines ?? []) if (side.marks.has(l.line) || side.changed.has(l.line)) return true;
    return false;
  }
  for (const p of textPieces(b)) if (marksIn(p, side.marks).length > 0) return true;
  return false;
}

/**
 * The ranges of one text piece to colour, in the piece's own text offsets (design DD-SK-18 — the word-level diff laid
 * on the drawn text by source line and column). A piece whose text is not its source one to one (an escaped mark)
 * is coloured whole when any range meets it.
 */
export function marksIn(p: { line: number; col: number; len: number; text: string }, marks: Map<number, Range[]>): Range[] {
  const ranges = marks.get(p.line);
  if (!ranges || p.len === 0) return [];
  const out: Range[] = [];
  for (const r of ranges) {
    const from = Math.max(r.from, p.col);
    const to = Math.min(r.to, p.col + p.len);
    if (from >= to) continue;
    if (p.len !== p.text.length) return [{ from: 0, to: p.text.length }];
    out.push({ from: from - p.col, to: to - p.col });
  }
  return out;
}
