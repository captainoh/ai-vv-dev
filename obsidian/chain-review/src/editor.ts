// Chain Review — the change view that is itself the editor (design DD-SK-21 · Q-547 plan round 4).
// A bare CodeMirror 6 editor holds the document's new text; the engine's colouring (engine/editdiff.ts) is laid on it
// as decorations: added and changed lines tinted, changed words coloured, deleted lines as blocks that take no cursor,
// unchanged runs folded. Side by side, the old text stands read-only on the left with empty lines put in so the same
// line stands level in both columns; both columns scroll with the pane they are in.
// CodeMirror comes from Obsidian at run time (the build keeps `@codemirror/*` outside the bundle); Obsidian's own
// Markdown editor is not used — other plugins' extensions run inside that one (design DD-SK-21 · DD-SK-13).

import { EditorState, StateEffect, StateField } from "@codemirror/state";
import type { Extension, Range as CmRange, Text } from "@codemirror/state";
import { Decoration, EditorView, WidgetType, keymap, lineNumbers } from "@codemirror/view";
import type { DecorationSet } from "@codemirror/view";
import { EDIT_CONTEXT, RECOLOUR_PAUSE_MS, editPlan } from "./engine/editdiff.ts";
import type { DeletedLine, EditPlan, Fold, Gap } from "./engine/editdiff.ts";
import type { Range } from "./engine/mdtree.ts";
import type { RowKind } from "./engine/layout.ts";

/** What the view gives the editor: its words, and what to do on typing, focus and leaving focus. */
export interface EditorHooks {
  /** «… N lines unchanged» on a folded run. */
  foldLabel(n: number): string;
  /** The editable column's label for screen readers. */
  label: string;
  onChange(): void;
  onFocus(): void;
  onBlur(): void;
  /** After each colouring — the head's counts and the bar's marks follow. */
  onColoured(plan: EditPlan): void;
}

/**
 * Undo and redo — `@codemirror/commands` is given to plugins by Obsidian (1.15.1 · 2026-12-03) but is not among the
 * packages the build types against, so it is taken at run time and the editor works without it if it is not there.
 */
function historyExtension(): Extension[] {
  try {
    // eslint-disable-next-line @typescript-eslint/no-require-imports
    const cmds = require("@codemirror/commands") as {
      history: () => Extension;
      historyKeymap: readonly unknown[];
      defaultKeymap: readonly unknown[];
      indentWithTab?: unknown;
    };
    return [cmds.history(), keymap.of([...cmds.defaultKeymap, ...cmds.historyKeymap] as never)];
  } catch {
    return [];
  }
}

/** One side's decorations — replaced whole each time the view is coloured again, mapped through typing between. */
const setDecos = StateEffect.define<DecorationSet>();
const decoField = StateField.define<DecorationSet>({
  create: () => Decoration.none,
  update(decos, tr) {
    for (const e of tr.effects) if (e.is(setDecos)) return e.value;
    return decos.map(tr.changes);
  },
  provide: (f) => EditorView.decorations.from(f),
});

/** Deleted lines: a block above the new run, old numbers on the left, coloured words — no cursor, not copied. */
class DeletedWidget extends WidgetType {
  constructor(private lines: DeletedLine[]) {
    super();
  }
  eq(other: DeletedWidget): boolean {
    return other.lines.length === this.lines.length && other.lines.every((l, i) => l.no === this.lines[i].no && l.text === this.lines[i].text);
  }
  toDOM(view: EditorView): HTMLElement {
    const doc = view.dom.ownerDocument;
    const box = doc.createElement("div");
    box.className = "cr-ed-deleted";
    box.setAttribute("aria-hidden", "true");
    for (const l of this.lines) {
      const row = box.appendChild(doc.createElement("div"));
      row.className = "cr-ed-deleted-line";
      const no = row.appendChild(doc.createElement("span"));
      no.className = "cr-ed-deleted-no";
      no.textContent = String(l.no);
      const text = row.appendChild(doc.createElement("span"));
      text.className = "cr-ed-deleted-text";
      markedText(text, l.text, l.marks, "cr-del");
    }
    return box;
  }
  ignoreEvent(): boolean {
    return true;
  }
}

/** Empty lines put in so the same line stands level in both columns (side by side). */
class GapWidget extends WidgetType {
  constructor(private count: number) {
    super();
  }
  eq(other: GapWidget): boolean {
    return other.count === this.count;
  }
  toDOM(view: EditorView): HTMLElement {
    const doc = view.dom.ownerDocument;
    const box = doc.createElement("div");
    box.className = "cr-ed-gap";
    box.setAttribute("aria-hidden", "true");
    for (let i = 0; i < this.count; i++) {
      const line = box.appendChild(doc.createElement("div"));
      line.className = "cr-ed-gap-line";
      line.textContent = "​"; // one line's height in the editor's own font
    }
    return box;
  }
  get estimatedHeight(): number {
    return -1;
  }
  ignoreEvent(): boolean {
    return true;
  }
}

/** A folded unchanged run — pressing it opens it (in both columns). */
class FoldWidget extends WidgetType {
  constructor(private n: number, private label: string, private key: number, private open: (key: number) => void) {
    super();
  }
  eq(other: FoldWidget): boolean {
    return other.n === this.n && other.key === this.key && other.label === this.label;
  }
  toDOM(view: EditorView): HTMLElement {
    const el = view.dom.ownerDocument.createElement("div");
    el.className = "cr-ed-fold";
    el.textContent = this.label;
    el.addEventListener("mousedown", (e) => {
      e.preventDefault();
      this.open(this.key);
    });
    return el;
  }
  ignoreEvent(): boolean {
    return false;
  }
}

/** Text with coloured ranges — every piece goes in as text. */
function markedText(parent: HTMLElement, text: string, marks: Range[], cls: string): void {
  const doc = parent.ownerDocument;
  let at = 0;
  for (const r of marks) {
    if (r.from > at) parent.appendChild(doc.createTextNode(text.slice(at, r.from)));
    const span = parent.appendChild(doc.createElement("span"));
    span.className = cls;
    span.textContent = text.slice(r.from, r.to);
    at = r.to;
  }
  if (at < text.length || text === "") parent.appendChild(doc.createTextNode(at < text.length ? text.slice(at) : "​"));
}

/** The position at the start of line `no` (one past the last line: the end of the text) and the side to sit on. */
function lineStart(doc: Text, no: number): { pos: number; side: number } {
  if (no > doc.lines) return { pos: doc.length, side: 1 };
  return { pos: doc.line(Math.max(1, no)).from, side: -1 };
}

/** Marks for the bar beside the pane: rows in the pane's scrolled content, with their kind. */
export interface MarkRow {
  top: number;
  height: number;
  kind: RowKind;
}

/**
 * The change view as an editor. The new text is in `view`; side by side the old text is in `oldView` (read-only).
 * `colour()` lays the engine's plan on both; typing colours again after a pause; `setOld` / `setText` take a new
 * comparison base or a new text from disk.
 */
export class DiffEditor {
  readonly host: HTMLElement;
  readonly view: EditorView;
  readonly oldView: EditorView | null;
  private oldText: string;
  private plan: EditPlan | null = null;
  /** Folds the person opened — by the new line where the run starts. Kept while colouring again; cleared on redraw. */
  private opened = new Set<number>();
  private timer: number | null = null;
  private readonly win: Window;

  constructor(
    parent: HTMLElement,
    opts: { text: string; oldText: string; split: boolean; whole: boolean; hooks: EditorHooks },
  ) {
    this.oldText = opts.oldText;
    this.whole = opts.whole;
    this.hooks = opts.hooks;
    const doc = parent.ownerDocument;
    this.win = doc.defaultView ?? window;
    this.host = parent.createDiv({ cls: opts.split ? "cr-ed cr-ed-split" : "cr-ed" });
    const base: Extension[] = [lineNumbers(), decoField];
    if (opts.split) {
      // Read-only old text on the left, the editor on the right (answer (ii)). No wrapping in either column, so a
      // line is one line high on both sides and the empty lines keep them level; each column scrolls sideways.
      const oldHost = this.host.createDiv({ cls: "cr-ed-col cr-ed-old" });
      this.oldView = new EditorView({
        parent: oldHost,
        state: EditorState.create({ doc: opts.oldText, extensions: [...base, EditorState.readOnly.of(true), EditorView.editable.of(false)] }),
      });
    } else {
      this.oldView = null;
    }
    const newHost = opts.split ? this.host.createDiv({ cls: "cr-ed-col cr-ed-new" }) : this.host;
    this.view = new EditorView({
      parent: newHost,
      state: EditorState.create({
        doc: opts.text,
        extensions: [
          ...base,
          ...historyExtension(),
          opts.split ? [] : EditorView.lineWrapping,
          EditorView.contentAttributes.of({ "aria-label": opts.hooks.label, spellcheck: "false" }),
          EditorView.updateListener.of((u) => {
            if (u.docChanged) {
              this.hooks.onChange();
              this.schedule();
            }
            if (u.focusChanged) (u.view.hasFocus ? this.hooks.onFocus : this.hooks.onBlur)();
          }),
        ],
      }),
    });
  }

  private whole: boolean;
  private hooks: EditorHooks;

  /** The editor's text now. */
  text(): string {
    return this.view.state.doc.toString();
  }

  /** Colour again after a pause in typing (design DD-SK-21 «치다가 멈추면»). */
  private schedule(): void {
    if (this.timer !== null) this.win.clearTimeout(this.timer);
    this.timer = this.win.setTimeout(() => {
      this.timer = null;
      this.colour();
    }, RECOLOUR_PAUSE_MS);
  }

  /** Lay the engine's comparison of the old text and the editor's text on both columns. Returns the plan. */
  colour(): EditPlan {
    const plan = editPlan(this.oldText, this.text(), this.whole ? null : EDIT_CONTEXT);
    this.plan = plan;
    const closed = plan.folds.filter((f) => !this.opened.has(f.from));
    this.view.dispatch({ effects: setDecos.of(this.newDecos(plan, closed)) });
    if (this.oldView) this.oldView.dispatch({ effects: setDecos.of(this.oldDecos(plan, closed)) });
    this.hooks.onColoured(plan);
    return plan;
  }

  /** The last colouring — the head's counts and the bar's marks read it. */
  current(): EditPlan | null {
    return this.plan;
  }

  /** A new comparison base (the change view drawn again from git) — opened folds start closed again. */
  setOld(oldText: string): void {
    this.oldText = oldText;
    this.opened.clear();
    if (this.oldView && this.oldView.state.doc.toString() !== oldText) {
      this.oldView.dispatch({ changes: { from: 0, to: this.oldView.state.doc.length, insert: oldText } });
    }
  }

  /** A new text from disk into an untouched editor — the cursor stays on its line. */
  setText(text: string): void {
    if (text === this.text()) return;
    const st = this.view.state;
    const line = st.doc.lineAt(st.selection.main.head).number;
    const lines = text === "" ? 1 : text.split("\n").length;
    this.view.dispatch({ changes: { from: 0, to: st.doc.length, insert: text } });
    const now = this.view.state.doc;
    this.view.dispatch({ selection: { anchor: now.line(Math.min(line, lines, now.lines)).from } });
  }

  private openFold(start: number): void {
    this.opened.add(start);
    this.colour();
  }

  private newDecos(plan: EditPlan, closed: Fold[]): DecorationSet {
    const doc = this.view.state.doc;
    const out: Array<CmRange<Decoration>> = [];
    const lineOk = (no: number) => no >= 1 && no <= doc.lines;
    for (const no of plan.added) if (lineOk(no)) out.push(Decoration.line({ class: "cr-ed-add" }).range(doc.line(no).from));
    for (const no of plan.changed) if (lineOk(no)) out.push(Decoration.line({ class: "cr-ed-chg" }).range(doc.line(no).from));
    for (const [no, rs] of plan.newMarks) {
      if (!lineOk(no)) continue;
      const l = doc.line(no);
      for (const r of rs) {
        const from = l.from + Math.min(r.from, l.length);
        const to = l.from + Math.min(r.to, l.length);
        if (to > from) out.push(Decoration.mark({ class: "cr-add" }).range(from, to));
      }
    }
    if (this.oldView) {
      for (const g of plan.newGaps) out.push(gapDeco(doc, g));
    } else {
      for (const b of plan.deleted) {
        const at = lineStart(doc, b.before);
        out.push(Decoration.widget({ widget: new DeletedWidget(b.lines), block: true, side: at.side }).range(at.pos));
      }
    }
    for (const f of closed) {
      if (!lineOk(f.from) || !lineOk(f.to)) continue;
      const widget = new FoldWidget(f.to - f.from + 1, this.hooks.foldLabel(f.to - f.from + 1), f.from, (k) => this.openFold(k));
      out.push(Decoration.replace({ widget, block: true }).range(doc.line(f.from).from, doc.line(f.to).to));
    }
    return Decoration.set(out, true);
  }

  private oldDecos(plan: EditPlan, closed: Fold[]): DecorationSet {
    const doc = this.oldView!.state.doc;
    const out: Array<CmRange<Decoration>> = [];
    const lineOk = (no: number) => no >= 1 && no <= doc.lines;
    for (const no of plan.oldChanged) if (lineOk(no)) out.push(Decoration.line({ class: "cr-ed-del" }).range(doc.line(no).from));
    for (const [no, rs] of plan.oldMarks) {
      if (!lineOk(no)) continue;
      const l = doc.line(no);
      for (const r of rs) {
        const from = l.from + Math.min(r.from, l.length);
        const to = l.from + Math.min(r.to, l.length);
        if (to > from) out.push(Decoration.mark({ class: "cr-del" }).range(from, to));
      }
    }
    for (const g of plan.oldGaps) out.push(gapDeco(doc, g));
    // The same runs fold on the left — an unchanged run is as long on both sides.
    for (const f of closed) {
      const from = f.oldFrom;
      const to = f.oldFrom + (f.to - f.from);
      if (!lineOk(from) || !lineOk(to)) continue;
      const widget = new FoldWidget(to - from + 1, this.hooks.foldLabel(to - from + 1), f.from, (k) => this.openFold(k));
      out.push(Decoration.replace({ widget, block: true }).range(doc.line(from).from, doc.line(to).to));
    }
    return Decoration.set(out, true);
  }

  /**
   * Rows for the bar of change marks, in the scrolled content of `pane`: changed runs of the editor (added, changed)
   * and the deleted blocks (design DD-SK-13 bar · DD-SK-21 «편집기의 줄 좌표로»).
   */
  markRows(pane: HTMLElement): MarkRow[] {
    const plan = this.plan;
    if (!plan) return [];
    const v = this.view;
    const doc = v.state.doc;
    const shift = v.documentTop - pane.getBoundingClientRect().top + pane.scrollTop;
    const rows: MarkRow[] = [];
    const at = (no: number, kind: RowKind) => {
      if (no < 1 || no > doc.lines) return;
      const b = v.lineBlockAt(doc.line(no).from);
      rows.push({ top: shift + b.top, height: b.height, kind });
    };
    const lines = [...[...plan.added].map((n) => [n, "add"] as const), ...[...plan.changed].map((n) => [n, "chg"] as const)];
    lines.sort((x, y) => x[0] - y[0]);
    for (const [no, kind] of lines) at(no, kind);
    for (const b of plan.deleted) {
      const p = lineStart(doc, b.before);
      const blk = v.lineBlockAt(p.pos);
      rows.push({ top: shift + (p.side < 0 ? blk.top : blk.bottom) - 1, height: 2, kind: "del" });
    }
    rows.sort((x, y) => x.top - y.top);
    return rows;
  }

  /** The new line at the top of `pane` and its height there — kept over a redraw (design DD-SK-17). */
  topLine(pane: HTMLElement): { line: number; offset: number } {
    const v = this.view;
    const top = pane.getBoundingClientRect().top;
    const b = v.lineBlockAtHeight(top - v.documentTop);
    return { line: v.state.doc.lineAt(b.from).number, offset: v.documentTop + b.top - top };
  }

  /** Scroll `pane` so new line `no` sits at `offset` from its top. */
  putLine(pane: HTMLElement, no: number, offset: number): void {
    const v = this.view;
    const doc = v.state.doc;
    const b = v.lineBlockAt(doc.line(Math.min(Math.max(1, no), doc.lines)).from);
    pane.scrollTop += v.documentTop + b.top - pane.getBoundingClientRect().top - offset;
  }

  /** Put the cursor at the start of new line `no`, show it and take focus (a block pressed in the rendered form). */
  focusLine(no: number): void {
    const doc = this.view.state.doc;
    const pos = doc.line(Math.min(Math.max(1, no), doc.lines)).from;
    this.opened.clear();
    for (const f of this.plan?.folds ?? []) if (no >= f.from && no <= f.to) this.opened.add(f.from);
    this.colour();
    this.view.dispatch({ selection: { anchor: pos }, effects: EditorView.scrollIntoView(pos, { y: "center" }) });
    this.focus();
  }

  /** Whether the person's keys go to the editor now. */
  hasFocus(): boolean {
    return this.view.hasFocus;
  }

  /**
   * Take focus with the cursor where it was (after a redraw put the editor back, or a dialog closed). The view is told
   * at once as well — its keys (Mod+S) must not wait for the editor's own focus report.
   */
  focus(): void {
    this.view.focus();
    if (this.view.hasFocus) this.hooks.onFocus();
  }

  destroy(): void {
    if (this.timer !== null) this.win.clearTimeout(this.timer);
    this.timer = null;
    this.view.destroy();
    this.oldView?.destroy();
    this.host.remove();
  }
}

function gapDeco(doc: Text, g: Gap): CmRange<Decoration> {
  const at = lineStart(doc, g.before);
  return Decoration.widget({ widget: new GapWidget(g.count), block: true, side: at.side }).range(at.pos);
}
