// Chain Review — the view: a tree on the left, a word-level diff on the right.
// Every piece of document text goes in as text (createEl/createSpan with `text`) — never as HTML.

import { ItemView, Modal, Notice, Scope, WorkspaceLeaf } from "obsidian";
import type { App } from "obsidian";
import * as path from "node:path";
import { QUEUE_DOC, Review } from "./engine/collect.ts";
import type { FileChange, Lane, RepoReport, WorktreeReport } from "./engine/collect.ts";
import { countChars, hunkRange, splitAnchors, toSide } from "./engine/worddiff.ts";
import { DEFAULT_TOC_WIDTH, GRAPH_COLUMN, GRAPH_ROW, HISTORY_HEIGHT_STEP, TOC_WIDTH_STEP, TREE_WIDTH_STEP, asLayout, clampHistoryHeight, clampSplitRatio, clampTocWidth, clampTreeWidth, findReadingRow, nextHistoryRepo, nextQueueFolder, rowKind, rulerMarks, SPLIT_RATIO_STEP, LINE_NO_COLS, fitTable, tableColumns } from "./engine/layout.ts";
import type { QueuePick, RowKind, RowPlace, TableColumn } from "./engine/layout.ts";
import { COMMIT_CAP, HistoryBook, WHOLE_FILE_CONTEXT } from "./engine/history.ts";
import type { Commit, GraphRow, History } from "./engine/history.ts";
import { ProgressBook } from "./engine/progress.ts";
import { Gatherer, OwnedInterval, startWatching, watchPlaces } from "./engine/watch.ts";
import type { WorkProgress } from "./engine/progress.ts";
import type { Hunk, Segment } from "./engine/worddiff.ts";
import { RENDER_LINE_CAP, marksIn, parseInline, renderPlan, textLines, textPieces } from "./engine/mdtree.ts";
import type { Block, Inline, RenderPlan } from "./engine/mdtree.ts";
import { classifyLink } from "./engine/open.ts";
import { isEditable, openForEdit, saveUncommitted } from "./engine/edit.ts";
import type { EditSource } from "./engine/edit.ts";
import { DiffEditor } from "./editor.ts";
import type { EditPlan } from "./engine/editdiff.ts";
import { editWhole } from "./engine/editdiff.ts";
import type ChainReviewPlugin from "./main.ts";
import type { RightTab } from "./main.ts";

export const VIEW_TYPE = "aas-chain-review";

interface Selected {
  repo: string;
  worktree: string;
  lane: Lane;
  file: FileChange;
  /** Set when the file was picked under a commit in the history (design DD-SK-14) — worktree and lane are unused then. */
  commit: Commit | null;
}

/** Catalog names (design DD-SK-15) — the words come from the chosen language's catalog. */
const STATUS_NAME: Record<string, string> = {
  A: "chain_review.status_added",
  M: "chain_review.status_modified",
  D: "chain_review.status_deleted",
  U: "chain_review.status_untracked",
};
const LANE_NAME: Record<Lane, string> = { uncommitted: "chain_review.lane_uncommitted", committed: "chain_review.lane_committed" };

/**
 * The document in the editor — the change view itself (design DD-SK-21): what the editor last took from disk (the
 * save base), the old text it is compared with, the editor, its notice line and the form it was built in.
 */
interface Editing {
  key: string;
  sel: Selected;
  src: EditSource;
  oldText: string;
  editor: DiffEditor;
  noteEl: HTMLElement;
  split: boolean;
  whole: boolean;
}

/**
 * A yes / no question in Obsidian's own dialog (design DD-SK-21 «묻는다»). Not the browser's `confirm`: in a
 * pop-out window the native dialog left the text box taking no keys afterwards (2026-12-03 screen check). Closing it
 * any other way (Esc, the cross) answers «no».
 */
class AskModal extends Modal {
  private answer = false;
  constructor(app: App, private text: string, private yes: string, private no: string, private done: (yes: boolean) => void) {
    super(app);
  }

  onOpen(): void {
    this.contentEl.createEl("p", { text: this.text });
    const row = this.contentEl.createDiv({ cls: "modal-button-container" });
    const yes = row.createEl("button", { text: this.yes, cls: "mod-cta" });
    const no = row.createEl("button", { text: this.no });
    yes.addEventListener("click", () => {
      this.answer = true;
      this.close();
    });
    no.addEventListener("click", () => this.close());
    yes.focus();
  }

  onClose(): void {
    this.contentEl.empty();
    this.done(this.answer);
  }
}

function ask(app: App, text: string, yes: string, no: string): Promise<boolean> {
  return new Promise((resolve) => new AskModal(app, text, yes, no, resolve).open());
}

/** One key per uncommitted document — repository, work folder and path. */
function editKey(s: Selected): string {
  return `${s.repo}\0${s.worktree}\0${s.file.path}`;
}

export class ChainReviewView extends ItemView {
  plugin: ChainReviewPlugin;
  review: Review | null = null;
  selected: Selected | null = null;
  busy = false;
  leftEl!: HTMLElement;
  treeEl!: HTMLElement;
  historyEl!: HTMLElement;
  diffEl!: HTMLElement;
  diffRowEl!: HTMLElement;
  rulerEl!: HTMLElement;
  /**
   * The rows drawn in the diff, with their kind — the bar's marks are placed from them — and their place
   * (text, line numbers) — a re-read puts the reading row back from it (design DD-SK-17).
   */
  private drawnRows: Array<{ el: HTMLElement; kind: RowKind; place: RowPlace }> = [];
  /** The heading list beside the rendered form (design DD-SK-18). */
  tocEl!: HTMLElement;
  /** Where the change tab's rendered form draws — set in build (design DD-SK-18). */
  private diffTarget!: RenderTarget;
  /** Where the queue tab draws — the same drawing (design DD-SK-19). */
  private queueTarget!: RenderTarget;
  /** The target the drawing helpers write to now — set by whoever starts a drawing. */
  private rt!: RenderTarget;
  /** The queue tab's pane, its body and its heading list (design DD-SK-19). */
  queueEl!: HTMLElement;
  tabQueue!: HTMLElement;
  /** The work folder the queue tab shows — the last chosen document's (design DD-SK-19). */
  private queueFolder: { repo: string; worktree: string } | null = null;
  /** The folder the queue pane shows now — a redraw of the same folder keeps its scroll. */
  private queueShown = "";
  /** Tree folds the person changed — kept while this view lives, so redraws do not undo them (design DD-SK-17). */
  private treeOpen = new Map<string, boolean>();
  /** The tree's scroll to put back while a re-read redraws it (design DD-SK-17); null when not re-reading. */
  private treeTop: number | null = null;
  progressEl!: HTMLElement;
  tabChanges!: HTMLElement;
  tabProgress!: HTMLElement;
  statusEl!: HTMLElement;

  constructor(leaf: WorkspaceLeaf, plugin: ChainReviewPlugin) {
    super(leaf);
    this.plugin = plugin;
    // In a pop-out, stand as a leaf usable as the current tab (design DD-SK-13): another plugin asking
    // getLeaf(false) otherwise makes Obsidian add an empty tab there. Judged on every read — leaves move.
    // ItemView declares `navigation` as a field, so a class accessor would not type-check.
    Object.defineProperty(this, "navigation", { configurable: true, get: () => this.inPopout() });
  }

  /** True when this leaf is in a pop-out — the same container Obsidian's getUnpinnedLeaf judges by. */
  private inPopout(): boolean {
    return this.leaf.getContainer() !== this.app.workspace.rootSplit; // public since 0.15.4 · sidebars → rootSplit
  }

  getViewType(): string {
    return VIEW_TYPE;
  }

  getDisplayText(): string {
    return "Chain Review";
  }

  getIcon(): string {
    return "git-compare";
  }

  async onOpen(): Promise<void> {
    this.trace("onOpen");
    try {
      this.build();
    } catch (e) {
      // Never leave an empty leaf (design DD-SK-13): show why in the leaf and in the Console.
      console.error("[chain-review] onOpen failed", e);
      this.stopTicker();
      this.resizeObs?.disconnect();
      this.resizeObs = null;
      const root = this.contentEl;
      root.empty();
      root.createDiv({ cls: "cr-error", text: this.plugin.t("chain_review.view_open_failed", { error: String((e as Error)?.message ?? e) }) });
      return;
    }
    // Do not wait for reading here — Obsidian waits for onOpen, and reading can take long (design DD-SK-13).
    void this.refresh();
  }

  /** Build again in the current display language (design DD-SK-15) — after the setting changes. */
  rebuild(): void {
    this.stopTicker();
    this.resizeObs?.disconnect();
    this.resizeObs = null;
    this.build();
    void this.refresh();
  }

  /** The window this leaf lives in — the main window or a pop-out. Timers and observers come from here. */
  private get win(): Window & typeof globalThis {
    return this.containerEl.win as Window & typeof globalThis;
  }

  /** One fixed-prefix Console line when the view opens or closes — not on reads or refreshes. */
  private trace(what: "onOpen" | "onClose"): void {
    const where = this.inPopout() ? "새 창" : "본 창";
    const id = String((this.leaf as unknown as { id?: string }).id ?? "?").slice(0, 6);
    console.info(`[chain-review] ${what} · ${where} · ${id}`);
  }

  /** Build the bar, tree, border and diff panes. Throws go to onOpen, which shows them in the leaf. */
  private build(): void {
    const root = this.contentEl;
    root.empty();
    root.addClass("cr-root");

    const bar = root.createDiv({ cls: "cr-bar" });
    const refresh = bar.createEl("button", { text: this.plugin.t("chain_review.refresh") });
    refresh.addEventListener("click", () => void this.refresh());

    const allLabel = bar.createEl("label", { cls: "cr-check" });
    const all = allLabel.createEl("input", { type: "checkbox" });
    all.checked = this.plugin.settings.showAll;
    allLabel.createSpan({ text: this.plugin.t("chain_review.show_all") });
    all.addEventListener("change", async () => {
      this.plugin.settings.showAll = all.checked;
      await this.plugin.saveSettings();
      this.renderTree();
      this.renderHistory();
    });

    const layout = bar.createEl("select");
    layout.createEl("option", { text: this.plugin.t("chain_review.layout_inline"), value: "inline" });
    layout.createEl("option", { text: this.plugin.t("chain_review.layout_split"), value: "split" });
    layout.value = this.plugin.settings.layout;
    layout.addEventListener("change", async () => {
      this.plugin.settings.layout = asLayout(layout.value);
      await this.plugin.saveSettings();
      void this.renderDiff();
    });

    // «Whole file» is its own switch next to the layout (design DD-SK-13 — two choices, kept apart).
    const wholeLabel = bar.createEl("label", { cls: "cr-check" });
    const whole = wholeLabel.createEl("input", { type: "checkbox" });
    whole.checked = this.plugin.settings.wholeFile;
    wholeLabel.createSpan({ text: this.plugin.t("chain_review.layout_whole") });
    whole.addEventListener("change", async () => {
      this.plugin.settings.wholeFile = whole.checked;
      await this.plugin.saveSettings();
      void this.renderDiff();
    });

    // The rendered form — the third choice (design DD-SK-13 · DD-SK-18). It is always the whole file, so «whole file»
    // is not used while it is on.
    const renderLabel = bar.createEl("label", { cls: "cr-check" });
    const rendered = renderLabel.createEl("input", { type: "checkbox" });
    rendered.checked = this.plugin.settings.rendered;
    renderLabel.createSpan({ text: this.plugin.t("chain_review.layout_rendered") });
    // Locked, it is drawn dimmed with the reason as its title — a locked box looked like one that would not turn off
    // (2026-11-26 hand check). What it does is unchanged.
    const lockWhole = (locked: boolean) => {
      whole.disabled = locked;
      wholeLabel.toggleClass("cr-check-locked", locked);
      wholeLabel.title = locked ? this.plugin.t("chain_review.layout_whole_locked") : "";
    };
    lockWhole(rendered.checked);
    rendered.addEventListener("change", async () => {
      this.plugin.settings.rendered = rendered.checked;
      await this.plugin.saveSettings();
      lockWhole(rendered.checked);
      void this.renderDiff();
      if (this.plugin.settings.rightTab === "progress") void this.renderProgress(); // its cells follow the switch (DD-SK-16)
    });

    const pop = bar.createEl("button", { text: this.plugin.t("chain_review.open_window") });
    pop.addEventListener("click", () => void this.plugin.openView("window"));

    this.statusEl = bar.createSpan({ cls: "cr-status" });

    const body = root.createDiv({ cls: "cr-body" });
    this.bodyEl = body;
    // Left: the work-folder tree above, the commit history below, a draggable border between (design DD-SK-13).
    this.leftEl = body.createDiv({ cls: "cr-left" });
    this.treeEl = this.leftEl.createDiv({ cls: "cr-tree" });
    this.buildHistoryBorder(this.leftEl.createDiv({ cls: "cr-hsplit-handle" }));
    this.historyEl = this.leftEl.createDiv({ cls: "cr-history" });
    this.buildBorder(body.createDiv({ cls: "cr-split-handle" }));
    // Right: two tabs — the change view and the progress view (design DD-SK-13 · DD-SK-16). The chosen tab is kept.
    const right = body.createDiv({ cls: "cr-right" });
    const tabs = right.createDiv({ cls: "cr-tabs", attr: { role: "tablist" } });
    this.tabChanges = tabs.createEl("button", { cls: "cr-tab", text: this.plugin.t("chain_review.tab_changes"), attr: { role: "tab" } });
    this.tabProgress = tabs.createEl("button", { cls: "cr-tab", text: this.plugin.t("chain_review.tab_progress"), attr: { role: "tab" } });
    // The third tab — the chosen work folder's queue document (design DD-SK-13 · DD-SK-19).
    this.tabQueue = tabs.createEl("button", { cls: "cr-tab", text: this.plugin.t("chain_review.tab_queue"), attr: { role: "tab" } });
    this.tabChanges.addEventListener("click", () => void this.showTab("changes"));
    this.tabProgress.addEventListener("click", () => void this.showTab("progress"));
    this.tabQueue.addEventListener("click", () => void this.showTab("queue"));
    // The diff and, beside its scrollbar, the bar of change marks (design DD-SK-13).
    this.diffRowEl = right.createDiv({ cls: "cr-diff-row" });
    this.diffEl = this.diffRowEl.createDiv({ cls: "cr-diff" });
    this.diffEl.addEventListener("mousedown", (e) => this.pickColumn(e)); // side by side: choose in one column only
    // Order: diff · border · bar of change marks · heading list (design DD-SK-18). The border sets the list's width
    // (design DD-SK-13 border norm), so dragging it moves the bar and the list together; a hidden list leaves the bar
    // beside the diff.
    this.buildTocBorder(this.diffRowEl.createDiv({ cls: "cr-toc-handle" }));
    this.rulerEl = this.diffRowEl.createDiv({ cls: "cr-ruler" });
    this.tocEl = this.diffRowEl.createDiv({ cls: "cr-toc is-hidden" });
    this.diffEl.createDiv({ cls: "cr-empty", text: this.plugin.t("chain_review.pick_document") });
    this.progressEl = right.createDiv({ cls: "cr-progress" });
    // The queue tab: its document drawn the rendered way, with the same heading list (design DD-SK-19).
    this.queueEl = right.createDiv({ cls: "cr-queue-row" });
    const queueBody = this.queueEl.createDiv({ cls: "cr-queue" });
    this.buildTocBorder(this.queueEl.createDiv({ cls: "cr-toc-handle" }));
    const queueToc = this.queueEl.createDiv({ cls: "cr-toc is-hidden" });
    this.diffTarget = renderTarget(this.diffEl, this.tocEl);
    this.queueTarget = renderTarget(queueBody, queueToc);
    this.rt = this.diffTarget;
    this.applyTocWidth(this.plugin.settings.tocWidth);
    this.applyTab();
    this.applyTreeWidth(this.plugin.settings.treeWidth);
    // Re-hold the kept width when the window or pane changes size (design DD-SK-13 — both panes keep a minimum).
    // From the leaf's own window, so it runs in a pop-out too.
    this.applyHistoryHeight(this.plugin.settings.historyHeight);
    this.watchSize();
  }

  /**
   * Re-place everything that depends on sizes: the tree width and history height (held in their minimums), and —
   * through applyTreeWidth — the column border and the change marks of the diff.
   */
  private relayout(): void {
    this.applyTreeWidth(this.plugin.settings.treeWidth);
    this.applyHistoryHeight(this.plugin.settings.historyHeight);
  }

  /** The diff's width-dependent parts: the side-by-side border (re-holding its minimums) or else the marks alone. */
  private relayoutDiff(): void {
    if (this.splitBorderEl) this.applySplitRatio(this.plugin.settings.splitRatio);
    else this.placeMarks(); // row heights change with the width (wrapped lines)
  }

  /** The window the size observer belongs to — an observer only runs in its own window's rendering. */
  private resizeWin: Window | null = null;

  /**
   * Watch the body's size with an observer of the window the body is in now. A leaf opened «in a new window» is
   * built in the main window and then moved; an observer made there never hears the pop-out's resizes
   * (2026-11-25: the column border stayed put when the window width changed).
   */
  private watchSize(): void {
    const body = this.bodyEl;
    if (!body) return;
    const win = (body.ownerDocument.defaultView ?? this.win) as Window & typeof globalThis;
    if (this.resizeObs && this.resizeWin === win) return;
    this.resizeObs?.disconnect();
    this.resizeWin = win;
    this.resizeObs = new win.ResizeObserver(() => this.relayout());
    this.resizeObs.observe(body);
  }

  /** Obsidian calls this when the leaf's size changes, in whichever window it is. */
  onResize(): void {
    this.watchSize(); // the leaf may have moved to another window since the observer was made
    this.watchTables(); // so may the drawn tables
    this.relayout();
  }

  async onClose(): Promise<void> {
    this.trace("onClose");
    // Closing with unsaved edits asks (design DD-SK-21) — a closing view cannot stay, so the question is «save first?».
    const ed = this.editing;
    const review = this.review;
    const typed = ed ? ed.editor.text() : "";
    this.dropEditKeys();
    ed?.editor.destroy();
    this.editing = null;
    this.stopWatching(); // a closed view keeps no watcher (design DD-SK-17)
    this.stopTicker();
    this.resizeObs?.disconnect();
    this.resizeObs = null;
    this.tableObs?.disconnect();
    this.tableObs = null;
    this.contentEl.empty();
    // Asked after the view is let go — the question never holds the clean-up. Saving goes straight to the engine.
    if (ed && review && typed !== ed.src.text) {
      const t = (k: string) => this.plugin.t(k);
      if (await ask(this.app, t("chain_review.edit_save_on_close"), t("chain_review.edit_save"), t("chain_review.ask_discard"))) {
        try {
          const r = await saveUncommitted(review, ed.sel.repo, ed.sel.worktree, ed.sel.file.path, ed.src, typed);
          if (r.kind === "ok") new Notice(this.plugin.t("chain_review.edit_saved", { name: path.basename(ed.sel.file.path) }));
          else if (r.kind === "changed") new Notice(t("chain_review.edit_changed_refused"));
          else new Notice(this.plugin.t("chain_review.edit_refused", { reason: r.reason }));
        } catch (e) {
          new Notice(String((e as Error).message ?? e));
        }
      }
    }
  }

  private bodyEl: HTMLElement | null = null;
  private resizeObs: ResizeObserver | null = null;

  /** Set the tree width (null → stylesheet default), held inside both panes' minimums. Returns what was applied. */
  private applyTreeWidth(want: number | null): number | null {
    const w = clampTreeWidth(want, this.bodyEl?.clientWidth ?? 0);
    this.leftEl.style.width = w === null ? "" : `${w}px`;
    this.leftEl.style.flex = w === null ? "" : "0 0 auto";
    this.relayoutDiff(); // the diff's width follows the tree's — the body's size may not change at all
    return w;
  }

  private async keepTreeWidth(w: number | null): Promise<void> {
    if (this.plugin.settings.treeWidth === w) return;
    this.plugin.settings.treeWidth = w;
    await this.plugin.saveSettings();
  }

  /**
   * The border between tree and diff: drag it, or focus it and use the arrow keys (Home → default width).
   * The pointer is captured on the border itself, so moves arrive here in a pop-out window too —
   * nothing listens on the global `document`.
   */
  private buildBorder(handle: HTMLElement): void {
    handle.setAttr("role", "separator");
    handle.setAttr("aria-orientation", "vertical");
    handle.setAttr("aria-label", this.plugin.t("chain_review.tree_border_label"));
    handle.tabIndex = 0;
    handle.title = this.plugin.t("chain_review.tree_border_title");
    let startX = 0;
    let startW = 0;
    let dragging = false;
    handle.addEventListener("pointerdown", (e: PointerEvent) => {
      if (e.button !== 0) return;
      dragging = true;
      startX = e.clientX;
      startW = this.leftEl.getBoundingClientRect().width;
      handle.setPointerCapture(e.pointerId);
      handle.addClass("is-dragging");
      handle.focus(); // a click puts the keys on this border — preventDefault would keep focus away
      e.preventDefault();
    });
    handle.addEventListener("pointermove", (e: PointerEvent) => {
      if (dragging) this.applyTreeWidth(startW + (e.clientX - startX));
    });
    const end = (e: PointerEvent) => {
      if (!dragging) return;
      dragging = false;
      if (handle.hasPointerCapture(e.pointerId)) handle.releasePointerCapture(e.pointerId);
      handle.removeClass("is-dragging");
      void this.keepTreeWidth(this.applyTreeWidth(startW + (e.clientX - startX)));
    };
    handle.addEventListener("pointerup", end);
    handle.addEventListener("pointercancel", end);
    handle.addEventListener("keydown", (e: KeyboardEvent) => {
      const now = this.leftEl.getBoundingClientRect().width;
      let next: number | null;
      if (e.key === "ArrowLeft") next = now - TREE_WIDTH_STEP;
      else if (e.key === "ArrowRight") next = now + TREE_WIDTH_STEP;
      else if (e.key === "Home") next = null;
      else return;
      e.preventDefault();
      void this.keepTreeWidth(this.applyTreeWidth(next));
    });
  }

  // ---------- the heading list's border (design DD-SK-13 border norm · DD-SK-18) ----------

  /**
   * Set the heading list's width for both tabs (one value — a CSS variable on the view), held so the list and the body
   * keep their minimums against the row it sits in. Null → the default width.
   */
  private applyTocWidth(want: number | null): number | null {
    const row = this.plugin.settings.rightTab === "queue" ? this.queueEl : this.diffRowEl;
    const rowWidth = row?.getBoundingClientRect().width ?? 0;
    // A row not laid out yet (the view still opening) has no width — keep the kept value as it is.
    const w = rowWidth > 0 ? clampTocWidth(want, rowWidth) : want;
    this.contentEl.style.setProperty("--cr-toc-w", `${w ?? DEFAULT_TOC_WIDTH}px`);
    if (this.plugin.settings.rightTab !== "queue") this.placeMarks(); // headings re-wrap; the marks follow
    return w;
  }

  private async keepTocWidth(w: number | null): Promise<void> {
    if (this.plugin.settings.tocWidth === w) return;
    this.plugin.settings.tocWidth = w;
    await this.plugin.saveSettings();
  }

  /** The heading list's border: drag it, or focus it and use the arrow keys (Home → the default) — like the others. */
  private buildTocBorder(handle: HTMLElement): void {
    handle.setAttr("role", "separator");
    handle.setAttr("aria-orientation", "vertical");
    handle.setAttr("aria-label", this.plugin.t("chain_review.toc_border_label"));
    handle.tabIndex = 0;
    handle.title = this.plugin.t("chain_review.toc_border_title");
    // The list is found in the border's row, not as its next sibling — in the change tab the bar of marks sits between
    // (design DD-SK-18).
    const width = () =>
      handle.parentElement?.querySelector<HTMLElement>(":scope > .cr-toc")?.getBoundingClientRect().width ?? DEFAULT_TOC_WIDTH;
    let startX = 0;
    let startW = 0;
    let dragging = false;
    handle.addEventListener("pointerdown", (e: PointerEvent) => {
      if (e.button !== 0) return;
      dragging = true;
      startX = e.clientX;
      startW = width();
      handle.setPointerCapture(e.pointerId);
      handle.addClass("is-dragging");
      handle.focus();
      e.preventDefault();
    });
    // The list is to the right of its border — moving the border left widens it.
    handle.addEventListener("pointermove", (e: PointerEvent) => {
      if (dragging) this.applyTocWidth(startW - (e.clientX - startX));
    });
    const end = (e: PointerEvent) => {
      if (!dragging) return;
      dragging = false;
      if (handle.hasPointerCapture(e.pointerId)) handle.releasePointerCapture(e.pointerId);
      handle.removeClass("is-dragging");
      void this.keepTocWidth(this.applyTocWidth(startW - (e.clientX - startX)));
    };
    handle.addEventListener("pointerup", end);
    handle.addEventListener("pointercancel", end);
    handle.addEventListener("keydown", (e: KeyboardEvent) => {
      const now = width();
      let next: number | null;
      if (e.key === "ArrowLeft") next = now + TOC_WIDTH_STEP;
      else if (e.key === "ArrowRight") next = now - TOC_WIDTH_STEP;
      else if (e.key === "Home") next = null;
      else return;
      e.preventDefault();
      void this.keepTocWidth(this.applyTocWidth(next));
    });
  }

  // ---------- history pane (design DD-SK-14) ----------

  book: HistoryBook | null = null;
  /** The repository whose history is shown — that of the last press in the tree, the first one until then (design DD-SK-14). */
  private historyRepo: string | null = null;
  private historyLimit = COMMIT_CAP;
  /** Commits whose file list is open. */
  private expanded = new Set<string>();

  /** Set the history height (null → stylesheet default), held so both left panes keep their minimum. */
  private applyHistoryHeight(want: number | null): number | null {
    const h = clampHistoryHeight(want, this.leftEl?.clientHeight ?? 0);
    this.historyEl.style.height = h === null ? "" : `${h}px`;
    this.historyEl.style.flex = h === null ? "" : "0 0 auto";
    return h;
  }

  private async keepHistoryHeight(h: number | null): Promise<void> {
    if (this.plugin.settings.historyHeight === h) return;
    this.plugin.settings.historyHeight = h;
    await this.plugin.saveSettings();
  }

  /** The border between tree and history: drag it, or focus it and use the arrow keys (Home → default height). */
  private buildHistoryBorder(handle: HTMLElement): void {
    handle.setAttr("role", "separator");
    handle.setAttr("aria-orientation", "horizontal");
    handle.setAttr("aria-label", this.plugin.t("chain_review.history_border_label"));
    handle.tabIndex = 0;
    handle.title = this.plugin.t("chain_review.history_border_title");
    let startY = 0;
    let startH = 0;
    let dragging = false;
    handle.addEventListener("pointerdown", (e: PointerEvent) => {
      if (e.button !== 0) return;
      dragging = true;
      startY = e.clientY;
      startH = this.historyEl.getBoundingClientRect().height;
      handle.setPointerCapture(e.pointerId);
      handle.addClass("is-dragging");
      handle.focus(); // a click puts the keys on this border — preventDefault would keep focus away
      e.preventDefault();
    });
    // Dragging up makes the history taller.
    handle.addEventListener("pointermove", (e: PointerEvent) => {
      if (dragging) this.applyHistoryHeight(startH - (e.clientY - startY));
    });
    const end = (e: PointerEvent) => {
      if (!dragging) return;
      dragging = false;
      if (handle.hasPointerCapture(e.pointerId)) handle.releasePointerCapture(e.pointerId);
      handle.removeClass("is-dragging");
      void this.keepHistoryHeight(this.applyHistoryHeight(startH - (e.clientY - startY)));
    };
    handle.addEventListener("pointerup", end);
    handle.addEventListener("pointercancel", end);
    handle.addEventListener("keydown", (e: KeyboardEvent) => {
      const now = this.historyEl.getBoundingClientRect().height;
      let next: number | null;
      if (e.key === "ArrowUp") next = now + HISTORY_HEIGHT_STEP;
      else if (e.key === "ArrowDown") next = now - HISTORY_HEIGHT_STEP;
      else if (e.key === "Home") next = null;
      else return;
      e.preventDefault();
      void this.keepHistoryHeight(this.applyHistoryHeight(next));
    });
  }

  /**
   * Read `want`'s history (default: the shown repository; the first one when it is gone) and draw it. Failures show
   * in the pane. `want` is passed rather than set first, so «another repository» is told from a re-read below.
   */
  private async loadHistory(want: string | null = this.historyRepo): Promise<void> {
    const reports = this.review?.reports ?? [];
    if (!this.book || reports.length === 0) {
      this.historyEl.empty();
      return;
    }
    const repo = want !== null && reports.some((r) => r.repo === want) ? want : reports[0].repo;
    // Same repository (a re-read, «more»): keep the scroll; another repository starts at the top (design DD-SK-17).
    const same = repo === this.historyRepo;
    const top = same ? this.historyEl.scrollTop : 0;
    this.historyRepo = repo;
    // A re-read of the same repository keeps the drawn history until the new one is read (design DD-SK-13);
    // another repository, or an empty pane, says it is reading.
    if (!same || !this.historyEl.hasChildNodes()) {
      this.historyEl.empty();
      this.historyEl.createDiv({ cls: "cr-note", text: this.plugin.t("chain_review.history_reading") });
    }
    try {
      await this.book.load(repo, this.historyLimit);
    } catch (e) {
      this.historyEl.empty();
      this.historyEl.createDiv({ cls: "cr-error", text: this.plugin.t("chain_review.history_failed", { error: String((e as Error).message ?? e) }) });
      return;
    }
    this.renderHistory();
    this.historyEl.scrollTop = top;
  }

  /**
   * Draw the history pane. A failure stays in this pane — it must not stop the tree, the diff or the reading
   * status (2026-11-25 hand check: one drawing error left both the history and the diff empty).
   */
  renderHistory(): void {
    const top = this.historyEl.scrollTop; // the pane's scroll goes back after the redraw (design DD-SK-17)
    try {
      this.drawHistory();
      this.historyEl.scrollTop = top;
    } catch (e) {
      console.error("[chain-review] history drawing failed", e);
      this.historyEl.empty();
      this.historyEl.createDiv({
        cls: "cr-error",
        text: this.plugin.t("chain_review.history_failed", { error: String((e as Error)?.message ?? e) }),
      });
    }
  }

  private drawHistory(): void {
    const el = this.historyEl;
    el.empty();
    const h = this.historyRepo ? this.book?.histories.get(this.historyRepo) : undefined;
    const head = el.createDiv({ cls: "cr-history-head" });
    // No picker here — the tree's last press chooses the repository (design DD-SK-14); the head only names it.
    if (this.historyRepo) {
      const name = head.createSpan({ cls: "cr-history-repo", text: path.basename(this.historyRepo) });
      name.title = this.historyRepo;
    }
    if (!h) return;
    if (h.commits.length === 0) {
      el.createDiv({ cls: "cr-empty", text: this.plugin.t("chain_review.history_empty") });
      return;
    }
    const list = el.createDiv({ cls: "cr-history-list" });
    h.commits.forEach((c, i) => this.renderCommit(list, h, c, h.rows[i]));
    if (h.more) {
      const more = el.createEl("button", { cls: "cr-history-more", text: this.plugin.t("chain_review.history_more") });
      more.addEventListener("click", () => {
        this.historyLimit += COMMIT_CAP;
        void this.loadHistory();
      });
    }
  }

  /** One commit row: the graph cell, names at that commit, subject, short id · author · date — all as text. */
  private renderCommit(list: HTMLElement, h: History, c: Commit, row: GraphRow): void {
    const item = list.createDiv({ cls: "cr-commit" });
    const line = item.createDiv({ cls: "cr-commit-row" });
    if (this.selected?.commit?.sha === c.sha) line.addClass("has-selected");
    this.drawGraph(line, h.width, row);
    for (const t of h.tips.filter((x) => x.sha === c.sha)) {
      line.createSpan({ cls: `cr-tip cr-tip-${t.kind}`, text: t.label });
    }
    line.createSpan({ cls: "cr-commit-subject", text: c.subject });
    line.createSpan({ cls: "cr-commit-meta", text: `${c.sha.slice(0, 8)} · ${c.author} · ${c.date.slice(0, 10)}` });
    line.title = `${c.sha}\n${c.author} · ${c.date}\n${c.subject}`;
    const open = this.expanded.has(c.sha);
    if (open) void this.renderCommitFiles(item, h.repo, c);
    line.addEventListener("click", () => {
      if (this.expanded.has(c.sha)) this.expanded.delete(c.sha);
      else this.expanded.add(c.sha);
      this.renderHistory();
    });
  }

  /** The graph cell of one row — lines above and below the dot, drawn from the engine's layout. */
  private drawGraph(parent: HTMLElement, width: number, row: GraphRow): void {
    const w = Math.max(1, width) * GRAPH_COLUMN;
    const H = GRAPH_ROW;
    const x = (col: number) => col * GRAPH_COLUMN + GRAPH_COLUMN / 2;
    const svg = parent.createSvg("svg", { cls: "cr-graph", attr: { width: w, height: H, viewBox: `0 0 ${w} ${H}` } });
    for (const [from, to] of row.up) {
      svg.createSvg("line", { cls: ["cr-g", `cr-g-${to % 6}`], attr: { x1: x(from), y1: 0, x2: x(to), y2: H / 2 } });
    }
    for (const [from, to] of row.down) {
      svg.createSvg("line", { cls: ["cr-g", `cr-g-${to % 6}`], attr: { x1: x(from), y1: H / 2, x2: x(to), y2: H } });
    }
    svg.createSvg("circle", { cls: ["cr-g-dot", `cr-g-${row.col % 6}`], attr: { cx: x(row.col), cy: H / 2, r: 3.5 } });
  }

  /** A commit's changed files — read when it is expanded (design DD-SK-13 «읽는 때»), filtered like the tree. */
  private async renderCommitFiles(item: HTMLElement, repo: string, c: Commit): Promise<void> {
    const box = item.createDiv({ cls: "cr-commit-files" });
    box.createDiv({ cls: "cr-note", text: this.plugin.t("chain_review.commit_files_reading") });
    let files: FileChange[] | number;
    try {
      files = await this.book!.commitFiles(repo, c.sha);
    } catch (e) {
      box.empty();
      box.createDiv({ cls: "cr-error", text: String((e as Error).message ?? e) });
      return;
    }
    box.empty();
    if (typeof files === "number") {
      box.createDiv({ cls: "cr-note", text: this.plugin.t("chain_review.commit_oversize", { count: files }) });
      return;
    }
    if (files.length === 0) {
      box.createDiv({ cls: "cr-note", text: this.plugin.t("chain_review.commit_unchanged") });
      return;
    }
    const shown = this.visible(files);
    if (shown.length === 0) {
      box.createDiv({ cls: "cr-note", text: this.plugin.t("chain_review.commit_no_files", { count: files.length }) });
      return;
    }
    for (const f of shown) {
      const fileRow = this.fileRow(box, f);
      if (this.selected?.commit?.sha === c.sha && this.selected.file.path === f.path) fileRow.addClass("is-selected");
      fileRow.addEventListener("click", async () => {
        if (!(await this.leaveEdit())) return; // unsaved edits: ask first (DD-SK-21)
        this.selected = { repo, worktree: "", lane: "committed", file: f, commit: c };
        this.chooseQueueFolder({ kind: "commit", repo });
        this.renderTree();
        this.renderHistory();
        void this.renderDiff();
      });
    }
  }

  // ---------- re-reading without «refresh» (design DD-SK-17) ----------

  private gatherer: Gatherer | null = null;
  private releaseWatchers: (() => void) | null = null;

  /** Let go of every watcher and the pending re-read. */
  stopWatching(): void {
    this.releaseWatchers?.();
    this.releaseWatchers = null;
    this.gatherer?.stop();
    this.gatherer = null;
  }

  /**
   * Watch the work folders just read (and a git common folder outside them), when the setting is on.
   * Re-armed after every read — work folders come and go. A place that cannot be watched is said once in the bar.
   */
  async armWatching(): Promise<void> {
    this.stopWatching();
    if (!this.plugin.settings.autoRefresh || !this.review) return;
    const folders = this.review.reports.flatMap((r) => r.worktrees.map((w) => w.path));
    if (folders.length === 0) return;
    const places = await watchPlaces(folders);
    const gatherer = new Gatherer(() => this.refresh());
    const failed: string[] = [];
    this.gatherer = gatherer;
    this.releaseWatchers = startWatching(places, () => gatherer.poke(), (dir) => {
      if (failed.includes(dir)) return;
      failed.push(dir);
      this.statusEl.setText(`${this.statusEl.getText()} · ${this.plugin.t("chain_review.watch_failed", { dir: path.basename(dir) })}`);
    });
  }

  /**
   * After a re-read: a picked document still listed stays picked (its diff is drawn again); one that is gone is
   * let go. A document picked under a commit stays while that commit is still in the history.
   */
  private async keepSelection(): Promise<void> {
    const s = this.selected;
    if (!s || !this.review) return;
    let keep = false;
    try {
      if (s.commit) {
        const list = await this.book!.commitFiles(s.repo, s.commit.sha);
        keep = Array.isArray(list) && list.some((f) => f.path === s.file.path);
      } else {
        this.review.lookup(s.repo, s.worktree, s.lane, s.file.path);
        keep = true;
      }
    } catch {
      keep = false;
    }
    if (keep) return;
    // The document in the editor left the list (committed, deleted) with unsaved edits: keep the editor and its text,
    // and say so — letting go would lose what the person typed (design DD-SK-21). Saving it is refused.
    if (this.editing && this.editing.key === editKey(s) && this.isDirty()) {
      this.editing.noteEl.setText(this.plugin.t("chain_review.edit_gone"));
      this.editing.noteEl.removeClass("is-hidden");
      return;
    }
    this.closeEditor();
    this.selected = null;
    this.diffEl.empty();
    this.drawnRows = [];
    this.rulerEl.empty();
    this.diffEl.createDiv({ cls: "cr-empty", text: this.plugin.t("chain_review.pick_document") });
    this.renderTree();
    this.renderHistory();
  }

  // ---------- right tabs and progress view (design DD-SK-13 · DD-SK-16) ----------

  /** Show the kept tab's pane and mark its button. */
  private applyTab(): void {
    const tab = this.plugin.settings.rightTab;
    const panes: Array<[RightTab, HTMLElement, HTMLElement]> = [
      ["changes", this.diffRowEl, this.tabChanges],
      ["progress", this.progressEl, this.tabProgress],
      ["queue", this.queueEl, this.tabQueue],
    ];
    for (const [name, pane, button] of panes) {
      pane.toggleClass("is-hidden", tab !== name);
      button.toggleClass("is-active", tab === name);
      button.setAttr("aria-selected", String(tab === name));
    }
  }

  /**
   * Switch tabs and keep the choice. Opening the progress tab reads progress (design DD-SK-16 «읽는 때»); opening the
   * queue tab reads the chosen work folder's queue document (design DD-SK-19).
   */
  private async showTab(tab: RightTab): Promise<void> {
    if (tab !== "changes" && !(await this.leaveEdit())) return; // unsaved edits: ask before leaving the change tab (DD-SK-21)
    if (this.plugin.settings.rightTab !== tab) {
      this.plugin.settings.rightTab = tab;
      await this.plugin.saveSettings();
    }
    this.applyTab();
    if (tab === "progress") await this.renderProgress();
    if (tab === "queue") await this.renderQueue();
  }

  /**
   * The chosen work folder follows the person's last press in the lists (design DD-SK-19 — the rule is the engine's
   * `nextQueueFolder`). Redraws the queue tab when it is open and the folder changed; returns whether it changed.
   */
  private chooseQueueFolder(pick: QueuePick): boolean {
    const originalOf = (repo: string) => this.review?.reports.find((r) => r.repo === repo)?.worktrees.find((w) => w.isMain)?.path ?? null;
    const next = nextQueueFolder(this.queueFolder, pick, originalOf);
    const changed = next?.repo !== this.queueFolder?.repo || next?.worktree !== this.queueFolder?.worktree;
    this.queueFolder = next;
    if (changed && this.plugin.settings.rightTab === "queue") void this.renderQueue();
    return changed;
  }

  /**
   * The history pane follows the tree's last press (design DD-SK-14 — the rule is the engine's `nextHistoryRepo`).
   * Another repository is read from the top with the commit cap and no open commits; the same one is left as it is.
   * Returns whether a read started (it draws the pane itself).
   */
  private chooseHistoryRepo(pick: QueuePick): boolean {
    const next = nextHistoryRepo(this.historyRepo, pick);
    if (next === null || next === this.historyRepo) return false;
    this.historyLimit = COMMIT_CAP;
    this.expanded.clear();
    void this.loadHistory(next);
    return true;
  }

  /**
   * A tree line's name as the place to choose a work folder for the queue tab (design DD-SK-19) and the history's
   * repository (design DD-SK-14): pressing the name chooses and does not fold — the triangle before it folds. The tree
   * redraws to show the chosen line.
   */
  private pickableName(summary: HTMLElement, text: string, pick: QueuePick): void {
    const name = summary.createSpan({ cls: "cr-pick", text });
    name.title = this.plugin.t("chain_review.queue_pick_title");
    name.addEventListener("click", (ev) => {
      ev.preventDefault(); // a click inside <summary> would fold it — the name only chooses
      ev.stopPropagation();
      const folderChanged = this.chooseQueueFolder(pick);
      this.chooseHistoryRepo(pick);
      if (folderChanged) this.renderTree();
    });
  }

  /**
   * Draw the chosen work folder's queue document the rendered way (design DD-SK-19): the same drawing and heading list
   * as the rendered change view, no changes; links are relative to that document. Keeps the scroll on a redraw.
   */
  async renderQueue(): Promise<void> {
    const tgt = this.queueTarget;
    const el = tgt.scrollEl;
    // Read first, then empty and draw in one go — the tab is never blank while the file is read (design DD-SK-13).
    const chosen = this.queueFolder;
    let read: { text: string; cut: boolean } | null = null;
    let readError: string | null = null;
    if (chosen && this.review) {
      try {
        read = await this.review.queueText(chosen.repo, chosen.worktree);
      } catch (e) {
        readError = String((e as Error).message ?? e);
      }
      if (this.queueFolder !== chosen) return; // another folder was chosen while reading — its own draw follows
    }
    // The same folder again (a re-read): the scroll goes back after the redraw (design DD-SK-17); another folder starts at the top.
    const key = this.queueFolder ? `${this.queueFolder.repo}\0${this.queueFolder.worktree}` : "";
    const top = key === this.queueShown ? el.scrollTop : 0;
    this.queueShown = key;
    el.empty();
    tgt.tocEl.empty();
    tgt.tocEl.addClass("is-hidden");
    tgt.headingEls.clear();
    const f = this.queueFolder;
    if (!f || !this.review) {
      el.createDiv({ cls: "cr-empty", text: this.plugin.t("chain_review.queue_pick") });
      return;
    }
    const folder = path.basename(f.worktree);
    const head = el.createDiv({ cls: "cr-diff-head" });
    head.createSpan({ cls: "cr-diff-title", text: QUEUE_DOC });
    const wt = this.review.reports.find((r) => r.repo === f.repo)?.worktrees.find((w) => w.path === f.worktree);
    head.createSpan({
      cls: "cr-diff-lane",
      text: ` · ${this.plugin.t(wt?.isMain ? "chain_review.worktree_label_original" : "chain_review.worktree_label", {
        branch: wt?.branch ?? this.plugin.t("chain_review.detached"),
        folder,
      })}`,
    });
    if (readError !== null) {
      el.createDiv({ cls: "cr-error", text: readError });
      return;
    }
    if (!read) {
      el.createDiv({ cls: "cr-empty", text: this.plugin.t("chain_review.queue_missing", { folder }) });
      return;
    }
    const abs = path.join(f.worktree, ...QUEUE_DOC.split("/"));
    // Open: the same two buttons as the change tab (design DD-SK-13 «문서 열기»).
    const inObsidian = head.createEl("button", { text: this.plugin.t("chain_review.open_in_obsidian") });
    const inVSCode = head.createEl("button", { text: this.plugin.t("chain_review.open_in_vscode") });
    inObsidian.addEventListener("click", async () => {
      try {
        if (!(await this.plugin.openInObsidian(abs))) new Notice(this.plugin.t("chain_review.outside_vault"));
      } catch (e) {
        new Notice(String((e as Error).message ?? e));
      }
    });
    inVSCode.addEventListener("click", async () => {
      try {
        await this.plugin.openInVSCode(abs);
      } catch (e) {
        new Notice(String((e as Error).message ?? e));
      }
    });
    if (read.cut) el.createDiv({ cls: "cr-note", text: this.plugin.t("chain_review.queue_cut") });
    tgt.link = { worktree: f.worktree, docRel: QUEUE_DOC, inCommit: false };
    const before = this.rt;
    this.rt = tgt;
    try {
      this.drawRendered(el, renderPlan(read.text, read.text), null, false, false); // a reading tab — no line numbers
    } finally {
      this.rt = before;
    }
    el.scrollTop = top;
  }

  /**
   * Read and draw the progress of the work each work folder is changing — repository → work folder of git →
   * work folder (Works / Feature) → its documents' heads. Everything goes in as text.
   */
  async renderProgress(): Promise<void> {
    const el = this.progressEl;
    if (!this.review) return;
    const top = el.scrollTop; // the pane's scroll goes back after the redraw (design DD-SK-17)
    // A re-read keeps the drawn progress until the new one is built, then swaps it in (design DD-SK-13);
    // an empty pane says it is reading.
    if (!el.hasChildNodes()) el.createDiv({ cls: "cr-note", text: this.plugin.t("chain_review.progress_reading") });
    const book = new ProgressBook(this.review, { stageWords: this.plugin.stageWords() });
    const box = el.ownerDocument.createElement("div"); // this leaf's own document — a pop-out has its own
    for (const rep of this.review.reports) {
      const repoEl = this.foldable(box, "cr-prog-repo", `r\0${rep.repo}`, "cr-prog-repo-name", path.basename(rep.repo));
      for (const wt of rep.worktrees) {
        const wtEl = this.foldable(
          repoEl,
          "cr-prog-wt",
          `w\0${wt.path}`,
          "cr-prog-wt-name",
          this.plugin.t(wt.isMain ? "chain_review.worktree_label_original" : "chain_review.worktree_label", {
            branch: wt.branch ?? this.plugin.t("chain_review.detached"),
            folder: path.basename(wt.path),
          }),
        );
        let read: { works: WorkProgress[]; unlisted: boolean };
        try {
          read = await book.read(rep.repo, wt.path);
        } catch (e) {
          wtEl.createDiv({ cls: "cr-error", text: String((e as Error).message ?? e) });
          continue;
        }
        if (read.unlisted) wtEl.createDiv({ cls: "cr-note", text: this.plugin.t("chain_review.progress_unlisted") });
        if (read.works.length === 0) {
          wtEl.createDiv({ cls: "cr-note", text: this.plugin.t("chain_review.progress_none") });
          continue;
        }
        for (const w of read.works) this.renderWork(wtEl, wt.path, w);
      }
    }
    el.empty();
    el.appendChild(box);
    el.scrollTop = top;
  }

  private renderWork(parent: HTMLElement, wtPath: string, w: WorkProgress): void {
    const workKey = `k\0${wtPath}\0${w.folder.rel}`;
    const workEl = this.foldable(parent, "cr-prog-work", workKey, "cr-prog-folder", w.folder.rel);
    if (w.problem) workEl.createDiv({ cls: "cr-error", text: this.plugin.say(w.problem) });
    for (const d of w.docs) {
      const docEl = this.foldable(workEl, "cr-prog-doc", `${workKey}\0${d.rel}`, "cr-prog-title", d.title ?? path.posix.basename(d.rel));
      docEl.createDiv({
        cls: "cr-prog-meta",
        text: this.plugin.t("chain_review.progress_meta", { file: path.posix.basename(d.rel), status: d.status ?? "-", updated: d.updated ?? "-" }),
      });
      // The rendered form on: the cells are drawn the rendered way, links relative to this document (design DD-SK-16).
      const cells = this.plugin.settings.rendered ? { ...renderTarget(this.progressEl, this.progressEl), link: { worktree: wtPath, docRel: d.rel, inCommit: false } } : null;
      if (d.head) this.textTable(docEl, d.head, cells);
      if (d.stage) this.textTable(docEl, d.stage, cells);
      if (d.cut) docEl.createDiv({ cls: "cr-note", text: this.plugin.t("chain_review.progress_cut") });
    }
    if (w.overCap > 0) workEl.createDiv({ cls: "cr-note", text: this.plugin.t("chain_review.progress_over_cap", { count: w.overCap }) });
  }

  /**
   * Progress folds closed by the person — kept while this view lives, so re-reads (refresh, auto re-read) keep them;
   * a new view starts expanded (design DD-SK-16 — four levels: repository, work folder of git, work folder, document).
   */
  private progressClosed = new Set<string>();

  /** A foldable block: a <details> whose summary is plain text. Open unless the person closed it. */
  private foldable(parent: HTMLElement, cls: string, key: string, summaryCls: string, summary: string): HTMLElement {
    const d = parent.createEl("details", { cls: `cr-fold ${cls}` });
    d.open = !this.progressClosed.has(key);
    d.createEl("summary", { cls: summaryCls, text: summary });
    d.addEventListener("toggle", () => {
      if (d.open) this.progressClosed.delete(key);
      else this.progressClosed.add(key);
    });
    return d;
  }

  /**
   * A progress table — the first row is the header. Without `rendered` the cells are plain text; with it each cell is
   * drawn by the rendered form's inline drawing (marks, links, inline code, anchors with Tag Peek labels) and its links
   * open relative to that target's document (design DD-SK-16 · SR-246).
   */
  private textTable(parent: HTMLElement, rows: string[][], rendered: RenderTarget | null = null): void {
    const table = parent.createEl("table", { cls: rendered ? "cr-prog-table cr-prog-cells" : "cr-prog-table" });
    rows.forEach((r, i) => {
      const tr = table.createEl("tr");
      for (const c of r) {
        const cell = tr.createEl(i === 0 ? "th" : "td");
        if (!rendered) {
          cell.setText(c);
          continue;
        }
        const before = this.rt; // a link remembers the target it was drawn in — this document's
        this.rt = rendered;
        try {
          this.drawInline(cell, parseInline(c, 0, 0, true), NO_MARKS, "add");
        } finally {
          this.rt = before;
        }
      }
    });
  }

  /** The reading-progress timer — cleared on the window it was started on (the leaf may have moved). */
  private ticker = new OwnedInterval();

  private stopTicker(): void {
    this.ticker.stop();
  }

  async refresh(): Promise<void> {
    if (this.busy) return;
    this.busy = true;
    this.statusEl.setText(this.plugin.t("chain_review.reading"));
    try {
      const repos = this.plugin.repoList();
      if (repos.length === 0) {
        this.statusEl.setText(this.plugin.t("chain_review.no_repos"));
        this.treeEl.empty();
        return;
      }
      // Keep where the person is reading — the diff row at the top and the tree's scroll (design DD-SK-17).
      const reading = this.selected ? this.readingPlace() : null;
      const was = this.selected;
      this.treeTop = this.treeEl.scrollTop;
      // The first open attaches each repository as it is read; a re-read keeps the lists on screen until everything
      // is read, then redraws them at once (design DD-SK-13 — no blank lists for seconds on refresh).
      const first = !this.review;
      const next = new Review(repos);
      if (first) {
        this.review = next;
        this.treeEl.empty();
      }
      void this.plugin.refreshVaultMap(); // symlinks may have changed — rebuild «real path → vault path»
      const t0 = Date.now();
      let at = 0;
      const tick = () => {
        const sec = Math.round((Date.now() - t0) / 1000);
        const name = path.basename(repos[Math.min(at, repos.length - 1)]);
        this.statusEl.setText(this.plugin.t("chain_review.reading_progress", { at: at + 1, total: repos.length, name, sec }));
      };
      tick();
      this.stopTicker();
      this.ticker.start(this.win, tick, 1000);
      await next.refresh((_rep, i) => {
        at = i + 1;
        if (first) this.renderTree(); // the first open: show each repository as soon as it is read
        if (at < repos.length) tick();
      });
      this.stopTicker();
      this.review = next; // everything read — the lists switch to it now
      // History: read at the same times as the change lists — open and «refresh» (design DD-SK-13).
      this.book = new HistoryBook(this.review);
      await this.loadHistory();
      await this.keepSelection(); // keep what is still there, let go of what is gone (design DD-SK-17)
      this.renderTree(); // one redraw with the new lists — folds, the chosen line and the scroll are kept
      this.statusEl.setText(
        this.plugin.t("chain_review.read_done", {
          count: repos.length,
          sec: Math.round((Date.now() - t0) / 1000),
          time: new Date().toLocaleTimeString(),
        }),
      );
      // The same document still chosen: draw it back at the reading place; a let-go choice has nothing to keep.
      if (this.selected) await this.renderDiff(this.selected === was ? reading : null);
      if (this.plugin.settings.rightTab === "progress") await this.renderProgress();
      if (this.plugin.settings.rightTab === "queue") await this.renderQueue();
      await this.armWatching();
    } catch (e) {
      this.stopTicker();
      this.statusEl.setText(this.plugin.t("chain_review.read_failed", { error: String((e as Error).message ?? e) }));
    } finally {
      this.stopTicker(); // whatever happened, the bar stops counting when the read ends
      this.treeTop = null;
      this.busy = false;
    }
  }

  private visible(files: FileChange[]): FileChange[] {
    return this.plugin.settings.showAll ? files : files.filter((f) => f.chain);
  }

  renderTree(): void {
    const tree = this.treeEl;
    // The scroll goes back after the redraw — during a re-read, the scroll from before the tree was emptied (DD-SK-17).
    const top = this.treeTop ?? tree.scrollTop;
    tree.empty();
    const reports: RepoReport[] = this.review?.reports ?? [];
    for (const rep of reports) {
      const repoEl = tree.createEl("details", { cls: "cr-repo" });
      this.keepFold(repoEl, `r\0${rep.repo}`, true);
      const sum = repoEl.createEl("summary");
      this.pickableName(sum, path.basename(rep.repo), { kind: "repo", repo: rep.repo }); // its original work folder
      sum.title = rep.repo;
      if (rep.error) repoEl.createDiv({ cls: "cr-error", text: rep.error });
      for (const wt of rep.worktrees) this.renderWorktree(repoEl, rep, wt);
    }
    tree.scrollTop = top;
  }

  /**
   * A tree fold: open as the person last left it while this view lives, else `byDefault` (design DD-SK-17 —
   * redraws do not undo the person's folds).
   */
  private keepFold(d: HTMLDetailsElement, key: string, byDefault: boolean): void {
    const initial = this.treeOpen.get(key) ?? byDefault;
    d.open = initial;
    // Opening it here fires one «toggle» later — that one is ours, not the person's, so it is not kept.
    let ours = initial;
    d.addEventListener("toggle", () => {
      if (ours && d.open === initial) {
        ours = false;
        return;
      }
      ours = false;
      this.treeOpen.set(key, d.open);
    });
  }

  private renderWorktree(parent: HTMLElement, rep: RepoReport, wt: WorktreeReport): void {
    const shown = (["uncommitted", "committed"] as Lane[]).map((l) => this.visible(wt.lanes[l]).length);
    const big = Object.keys(wt.oversize).length > 0;
    const total = shown[0] + shown[1];
    const wtEl = parent.createEl("details", { cls: "cr-wt" });
    this.keepFold(wtEl, `w\0${wt.path}`, total > 0 || big);
    const label = this.plugin.t(wt.isMain ? "chain_review.worktree_label_original" : "chain_review.worktree_label", {
      branch: wt.branch ?? this.plugin.t("chain_review.detached"),
      folder: path.basename(wt.path),
    });
    // A work folder with changes reads in another colour than «no change» — the same test that picks the label.
    const chosen = this.queueFolder?.repo === rep.repo && this.queueFolder.worktree === wt.path;
    const sum = wtEl.createEl("summary", { cls: [total > 0 ? "cr-wt-changed" : "", chosen ? "is-chosen" : ""].join(" ").trim() || undefined });
    this.pickableName(sum, this.plugin.t(total > 0 ? "chain_review.worktree_count" : "chain_review.worktree_unchanged", { label, total }), {
      kind: "worktree",
      repo: rep.repo,
      worktree: wt.path,
    });
    sum.title = wt.path;
    if (wt.error) wtEl.createDiv({ cls: "cr-error", text: wt.error });
    if (wt.baseNote) wtEl.createDiv({ cls: "cr-note", text: this.plugin.t("chain_review.base_note", { note: this.plugin.say(wt.baseNote) }) });
    for (const lane of ["uncommitted", "committed"] as Lane[]) {
      const n = wt.oversize[lane];
      if (n !== undefined) {
        wtEl.createDiv({ cls: "cr-note", text: this.plugin.t("chain_review.lane_oversize", {
            lane: this.plugin.t(LANE_NAME[lane]),
            count: n,
            base: wt.baseLabel ?? this.plugin.t("chain_review.no_base"),
          }),
        });
        continue;
      }
      const files = this.visible(wt.lanes[lane]);
      if (files.length === 0) continue;
      const laneName =
        lane === "committed" && wt.baseLabel
          ? this.plugin.t("chain_review.lane_since", { lane: this.plugin.t(LANE_NAME[lane]), base: wt.baseLabel })
          : this.plugin.t(LANE_NAME[lane]);
      const laneEl = wtEl.createDiv({ cls: "cr-lane" });
      laneEl.createDiv({ cls: "cr-lane-name", text: laneName });
      for (const f of files) {
        const row = this.fileRow(laneEl, f);
        if (this.isSelected(rep.repo, wt.path, lane, f)) row.addClass("is-selected");
        row.addEventListener("click", async () => {
          if (!(await this.leaveEdit())) return; // unsaved edits: ask first (DD-SK-21)
          this.selected = { repo: rep.repo, worktree: wt.path, lane, file: f, commit: null };
          const pick: QueuePick = { kind: "document", repo: rep.repo, worktree: wt.path };
          this.chooseQueueFolder(pick);
          this.renderTree();
          // Another repository's history is read and drawn by the pick; else redraw to move the chosen-commit mark.
          if (!this.chooseHistoryRepo(pick)) this.renderHistory();
          void this.renderDiff();
        });
      }
    }
  }

  /** One file row — status, path, line counts. The same in the tree and under a commit. */
  private fileRow(parent: HTMLElement, f: FileChange): HTMLElement {
    const row = parent.createDiv({ cls: "cr-file" });
    row.createSpan({ cls: `cr-badge cr-badge-${f.status}`, text: STATUS_NAME[f.status] ? this.plugin.t(STATUS_NAME[f.status]) : f.status });
    row.createSpan({ cls: "cr-path", text: f.path });
    const counts = row.createSpan({ cls: "cr-counts" });
    // Units next to the counts: the tree counts lines, the diff head counts characters (design DD-SK-13).
    if (f.added !== null) counts.createSpan({ cls: "cr-n-add", text: this.plugin.t("chain_review.lines_added", { n: f.added }) });
    if (f.removed !== null) counts.createSpan({ cls: "cr-n-del", text: " " + this.plugin.t("chain_review.lines_removed", { n: f.removed }) });
    row.title = this.plugin.t("chain_review.lines_title", { path: f.path });
    return row;
  }

  private isSelected(repo: string, wt: string, lane: Lane, f: FileChange): boolean {
    const s = this.selected;
    return !!s && !s.commit && s.repo === repo && s.worktree === wt && s.lane === lane && s.file.path === f.path;
  }

  /**
   * Draw the chosen document's diff. `keep` is the reading place taken before a re-read (design DD-SK-17) —
   * given, the same row goes back to the same height; not given (a new choice), the diff starts at the top.
   */
  /**
   * What the change pane needs, read before anything is emptied (design DD-SK-13): the old and new text for the
   * rendered form, and the word diff for the raw view (also when the rendered form is too large to draw). `hunks`
   * is null for a commit's document with no history book; `error` is the read failure's message.
   */
  // ---------- editing an uncommitted document (design DD-SK-21 · requirement SR-250) ----------

  private editing: Editing | null = null;

  /**
   * Before the change tab shows something else: with unsaved edits, ask whether to drop them. Returns whether the
   * caller may go on; the edit state is cleared when it may.
   */
  private async leaveEdit(): Promise<boolean> {
    const ed = this.editing;
    if (!ed || !this.isDirty()) return true;
    if (!(await this.askDiscard())) {
      this.focusAfterAsk(ed); // stayed — back to typing
      return false;
    }
    if (this.editing !== ed) return true;
    ed.editor.setText(ed.src.text); // dropped — the editor holds what it last took from disk
    ed.noteEl.addClass("is-hidden");
    return true;
  }

  /**
   * After the dialog closed: the focus goes back to the editor (2026-12-03 check — after «머물기» the keys went
   * nowhere). On the next frame, after the dialog has given focus back to where it was opened from (a button).
   */
  private focusAfterAsk(ed: Editing): void {
    this.win.requestAnimationFrame(() => {
      if (this.editing === ed && ed.editor.host.isConnected) ed.editor.focus();
    });
  }

  /** «Drop the unsaved edits?» in Obsidian's dialog — yes drops, no stays. */
  private askDiscard(): Promise<boolean> {
    const t = (k: string) => this.plugin.t(k);
    return ask(this.app, t("chain_review.edit_discard_confirm"), t("chain_review.ask_discard"), t("chain_review.ask_stay"));
  }

  /**
   * Ctrl+S / Cmd+S for the editor (design DD-SK-21 — inside the editor only). Obsidian's key handler runs in the
   * window's capture phase and takes Mod+S for its own save before the editor hears it, and a scope does not hand a
   * matched key on to its parent — so this scope holding the one key is put up only while the editor has focus.
   */
  private editKeys: Scope | null = null;
  private editKeysUp = false;

  private raiseEditKeys(): void {
    if (this.editKeysUp) return;
    if (!this.editKeys) {
      this.editKeys = new Scope(this.app.scope);
      this.editKeys.register(["Mod"], "s", () => {
        void this.saveEdit();
        return false;
      });
    }
    this.app.keymap.pushScope(this.editKeys);
    this.editKeysUp = true;
  }

  private dropEditKeys(): void {
    if (!this.editKeysUp || !this.editKeys) return;
    this.app.keymap.popScope(this.editKeys);
    this.editKeysUp = false;
  }

  /** The editor holds text the disk does not have. */
  private isDirty(): boolean {
    const ed = this.editing;
    return !!ed && ed.editor.text() !== ed.src.text;
  }


  /** No editable document in the change view: the editor goes. */
  private closeEditor(): void {
    this.dropEditKeys();
    this.editing?.editor.destroy();
    this.editing = null;
  }

  /** The rendered form of an editable document turned into the editor for this document only (design DD-SK-21). */
  private rawFor: string | null = null;

  /**
   * Whether the chosen document is drawn as the editor (design DD-SK-21): an uncommitted, not deleted Markdown file,
   * unless the rendered form is on — then only after a block was pressed, or while it holds unsaved edits.
   */
  private editorFor(s: Selected): boolean {
    if (s.commit || !isEditable(s.lane, s.file)) return false;
    const key = editKey(s);
    if (this.rawFor !== null && this.rawFor !== key) this.rawFor = null; // another document — the rendered form again
    if (!this.plugin.settings.rendered || this.rawFor === key) return true;
    return this.editing?.key === key && this.isDirty();
  }

  /**
   * Read what the editor needs: the old text (git) and — unless the editor holds unsaved edits — the file on disk,
   * the save base at «the document is chosen» and «a re-read brings a new text» (design DD-SK-21 three moments).
   */
  private async editData(s: Selected): Promise<DiffData> {
    const review = this.review!;
    const ed = this.editing && this.editing.key === editKey(s) ? this.editing : null;
    const dirty = !!ed && this.isDirty();
    try {
      const texts = await review.texts(s.repo, s.worktree, s.lane, s.file.path);
      const src = dirty ? null : await openForEdit(review, s.repo, s.worktree, s.file.path);
      return { texts, hunks: null, error: null, edit: true, src };
    } catch (e) {
      // Gone from the list with unsaved edits: keep drawing the editor on the last comparison so nothing is lost.
      if (ed && dirty) return { texts: { old: ed.oldText, neu: ed.src.text }, hunks: null, error: null, edit: true, src: null };
      return { texts: null, hunks: null, error: String((e as Error).message ?? e) };
    }
  }

  /**
   * The change view as the editor (design DD-SK-21): «저장» and «되돌리기» in the head, a notice line, then the
   * editor — the same one again for the same document (its text, cursor and undo stay), coloured on the new old text.
   */
  private drawEditor(el: HTMLElement, head: HTMLElement, s: Selected, oldText: string, src: EditSource | null | undefined, countsEl: HTMLElement, keep: ReadingPlace | null): void {
    const key = editKey(s);
    const split = this.plugin.settings.layout === "split";
    const whole = editWhole(this.plugin.settings.wholeFile, this.plugin.settings.rendered); // rendered form: no folds (Q-552)
    const t = (k: string) => this.plugin.t(k);
    const save = head.createEl("button", { text: t("chain_review.edit_save"), cls: "mod-cta" });
    save.title = t("chain_review.edit_save_title");
    const revert = head.createEl("button", { text: t("chain_review.edit_revert") });
    revert.title = t("chain_review.edit_revert_title");
    save.addEventListener("click", () => void this.saveEdit());
    revert.addEventListener("click", () => void this.revertEdit());
    const noteEl = el.createDiv({ cls: "cr-note cr-edit-note is-hidden" });
    let ed = this.editing && this.editing.key === key ? this.editing : null;
    if (!ed && this.editing) this.closeEditor();
    const make = (text: string) =>
      new DiffEditor(el, {
        text,
        oldText,
        split,
        whole,
        hooks: {
          label: t("chain_review.edit_editor_label"),
          foldLabel: (n) => this.plugin.t("chain_review.edit_fold", { n }),
          onChange: () => {},
          onFocus: () => this.raiseEditKeys(),
          onBlur: () => this.dropEditKeys(),
          onColoured: (plan) => this.editColoured(plan, countsEl),
        },
      });
    if (!ed) {
      if (!src) return; // nothing read from disk — a read error was drawn instead
      ed = { key, sel: s, src, oldText, editor: make(src.text), noteEl, split, whole };
      this.editing = ed;
    } else {
      ed.sel = s;
      ed.noteEl = noteEl;
      ed.oldText = oldText;
      const dirty = this.isDirty();
      if (!dirty && src && src.raw !== ed.src.raw) {
        ed.src = src; // «a re-read brings a new text» — the next save's base
        ed.editor.setText(src.text);
      }
      if (ed.split !== split || ed.whole !== whole) {
        // Another layout: a new editor on the same text (the person's typing stays).
        const text = ed.editor.text();
        this.dropEditKeys();
        ed.editor.destroy();
        ed.editor = make(text);
        ed.split = split;
        ed.whole = whole;
      } else {
        el.appendChild(ed.editor.host);
        ed.editor.setOld(oldText);
      }
      if (dirty) void this.checkEditStale();
    }
    ed.editor.colour();
    if (split) {
      this.buildSplitBorder(el.createDiv({ cls: "cr-split-border" }));
      this.applySplitRatio(this.plugin.settings.splitRatio);
    } else {
      this.placeMarks();
    }
    this.putReadingBack(keep);
    // The editor measures its lines after layout — place the marks and the reading line again on the next frame.
    this.win.requestAnimationFrame(() => {
      if (this.editing !== ed) return;
      if (this.splitBorderEl) this.applySplitRatio(this.plugin.settings.splitRatio);
      else this.placeMarks();
      this.putReadingBack(keep);
    });
  }

  /** After each colouring: the head's character counts and the bar's marks follow the editor's text. */
  private editColoured(plan: EditPlan, countsEl: HTMLElement): void {
    countsEl.empty();
    countsEl.createSpan({ cls: "cr-n-add", text: " " + this.plugin.t("chain_review.chars_added", { n: plan.added_chars }) });
    countsEl.createSpan({ cls: "cr-n-del", text: " " + this.plugin.t("chain_review.chars_removed", { n: plan.removed_chars }) });
    countsEl.title = this.plugin.t("chain_review.chars_title");
    if (this.editing?.editor.host.isConnected) this.placeMarks();
  }

  /**
   * An editable document in the rendered form: pressing a block turns this document alone into the editor at that
   * block's line (design DD-SK-21 · DD-SK-18). Links, anchors and a text choice keep their own meaning.
   */
  private offerRawEdit(el: HTMLElement, s: Selected): void {
    if (s.commit || !isEditable(s.lane, s.file)) return;
    const body = el.querySelector<HTMLElement>(":scope > .cr-r");
    if (!body) return;
    body.addClass("cr-r-editable");
    body.addEventListener("click", async (e: MouseEvent) => {
      const at = elementOf(e.target);
      if (!at || at.closest("a, button, .cr-r-link, .cr-anchor, .cr-r-mark, summary")) return;
      const choice = body.ownerDocument.getSelection();
      // Choosing text to copy in this view, not starting to edit. A choice left elsewhere (the lists, the head) is
      // not this press's — it does not hold the press back.
      if (choice && !choice.isCollapsed && choice.anchorNode && body.contains(choice.anchorNode)) return;
      const line = pressedLine(at) ?? 1;
      const key = editKey(s);
      this.rawFor = key;
      await this.renderDiff();
      if (this.editing?.key === key) this.editing.editor.focusLine(line);
    });
  }

  /** Take the file from disk again into an untouched editor — the new text becomes the next save's base. */
  private async reloadEdit(ed: Editing): Promise<void> {
    if (!this.review) return;
    let src: EditSource;
    try {
      src = await openForEdit(this.review, ed.sel.repo, ed.sel.worktree, ed.sel.file.path);
    } catch {
      ed.noteEl.setText(this.plugin.t("chain_review.edit_gone"));
      ed.noteEl.removeClass("is-hidden");
      return;
    }
    if (this.editing !== ed || this.isDirty()) return; // typed meanwhile — keep it
    ed.noteEl.addClass("is-hidden");
    if (src.raw === ed.src.raw) return;
    ed.src = src;
    ed.editor.setText(src.text);
    ed.editor.colour();
  }

  /** «되돌리기»: drop the editor's edits (asking first) and take the file from disk again. */
  private async revertEdit(): Promise<void> {
    const ed = this.editing;
    if (!ed) return;
    if (this.isDirty()) {
      const drop = await this.askDiscard();
      this.focusAfterAsk(ed); // either answer — the person goes on in the editor
      if (!drop) return;
    }
    if (this.editing !== ed) return;
    ed.editor.setText(ed.src.text);
    ed.editor.colour();
    await this.reloadEdit(ed);
  }

  /** The file changed on disk under unsaved edits (a re-read found it): one notice line above the editor — it stays. */
  private async checkEditStale(): Promise<void> {
    const ed = this.editing;
    if (!ed || !this.review) return;
    let now: string | null = null;
    try {
      now = (await openForEdit(this.review, ed.sel.repo, ed.sel.worktree, ed.sel.file.path)).raw;
    } catch {
      now = null; // no longer listed or editable — saving will be refused
    }
    if (this.editing !== ed) return;
    if (now === ed.src.raw) return;
    ed.noteEl.setText(this.plugin.t(now === null ? "chain_review.edit_gone" : "chain_review.edit_changed_on_disk"));
    ed.noteEl.removeClass("is-hidden");
  }

  /** Save: the engine compares the file with what the editor last took from disk and writes only if it is unchanged. */
  private async saveEdit(): Promise<void> {
    const ed = this.editing;
    if (!ed || !this.review) return;
    let r: Awaited<ReturnType<typeof saveUncommitted>>;
    try {
      r = await saveUncommitted(this.review, ed.sel.repo, ed.sel.worktree, ed.sel.file.path, ed.src, ed.editor.text());
    } catch (e) {
      new Notice(String((e as Error).message ?? e));
      return;
    }
    if (r.kind === "changed") {
      ed.noteEl.setText(this.plugin.t("chain_review.edit_changed_refused"));
      ed.noteEl.removeClass("is-hidden");
      return;
    }
    if (r.kind === "refused") {
      ed.noteEl.setText(this.plugin.t("chain_review.edit_refused", { reason: r.reason }));
      ed.noteEl.removeClass("is-hidden");
      return;
    }
    // Saved: the editor stays and takes the written file as its new base; the change view is drawn again from git at
    // the same reading place, and the person is reminded to tell the coordinator (OC-0041 flow 7).
    ed.src = r.src;
    if (this.editing === ed && !this.isDirty()) ed.noteEl.addClass("is-hidden");
    const said = this.plugin.t("chain_review.edit_saved", { name: path.basename(ed.sel.file.path) });
    this.statusEl.setText(said);
    new Notice(said);
    if (this.selected === ed.sel) {
      // The lists still hold the counts read before the save — the watcher's re-read (DD-SK-17) brings them in.
      await this.renderDiff(this.readingPlace());
    }
  }

  private async diffData(s: Selected): Promise<DiffData> {
    const review = this.review!;
    let texts: { old: string; neu: string } | null = null;
    if (this.editorFor(s)) return this.editData(s);
    try {
      if (this.plugin.settings.rendered) {
        texts = s.commit && this.book ? await this.book.texts(s.repo, s.commit.sha, s.file.path) : await review.texts(s.repo, s.worktree, s.lane, s.file.path);
        if (Math.max(textLines(texts.old).length, textLines(texts.neu).length) <= RENDER_LINE_CAP) return { texts, hunks: null, error: null };
      }
      // «Whole file» is the same diff with every line as context (design DD-SK-13 — changed files only).
      const context = this.plugin.settings.wholeFile ? WHOLE_FILE_CONTEXT : 3;
      if (s.commit) {
        if (!this.book) return { texts, hunks: null, error: null };
        return { texts, hunks: await this.book.diff(s.repo, s.commit.sha, s.file.path, context), error: null };
      }
      return { texts, hunks: await review.diff(s.repo, s.worktree, s.lane, s.file.path, context), error: null };
    } catch (e) {
      return { texts: null, hunks: null, error: String((e as Error).message ?? e) };
    }
  }

  /** Draw the change view — for an editable document the view is the editor (design DD-SK-21). */
  async renderDiff(keep: ReadingPlace | null = null): Promise<void> {
    await this.drawDiff(keep);
  }

  private async drawDiff(keep: ReadingPlace | null): Promise<void> {
    const el = this.diffEl;
    const s = this.selected;
    if (!s || !this.review) {
      this.closeEditor();
      return;
    }
    // Read first, then empty and draw in one go — the pane is never blank while git is read (design DD-SK-13).
    const data = await this.diffData(s);
    if (this.selected !== s) return; // another document was chosen while reading — its own draw follows
    if (!data.edit && this.editing && !(this.editing.key === editKey(s) && this.isDirty())) this.closeEditor();
    // Emptying the pane takes the editor out of the page and its focus with it: a redraw while the person types (a save,
    // a re-read) gives the focus and cursor back below, or the next keys and Mod+S go elsewhere (2026-12-03 check).
    const typing = this.editing?.editor.hasFocus() ? this.editing : null;
    el.empty();
    this.drawnRows = [];
    this.rulerEl.empty();
    this.splitBorderEl = null;
    const head = el.createDiv({ cls: "cr-diff-head" });
    head.createSpan({ cls: "cr-diff-title", text: s.file.path });
    const where = s.commit
      ? ` · ${s.commit.sha.slice(0, 8)} · ${s.commit.subject}`
      : ` · ${this.plugin.t(LANE_NAME[s.lane])} · ${path.basename(s.worktree)}`;
    head.createSpan({ cls: "cr-diff-lane", text: where });
    // Open: two buttons (design DD-SK-13). Obsidian only when a vault path reaches the same file.
    // A commit's file is not opened — the file on disk may differ from that commit.
    const abs = s.commit ? null : this.review.absPath(s.repo, s.worktree, s.lane, s.file.path);
    const inObsidian = head.createEl("button", { text: this.plugin.t("chain_review.open_in_obsidian") });
    const inVSCode = head.createEl("button", { text: this.plugin.t("chain_review.open_in_vscode") });
    if (!abs) {
      inObsidian.disabled = true;
      inVSCode.disabled = true;
      inObsidian.title = inVSCode.title = this.plugin.t(
        s.commit ? "chain_review.commit_not_opened" : "chain_review.deleted_nothing_to_open",
      );
    } else {
      inObsidian.disabled = true;
      inObsidian.title = this.plugin.t("chain_review.finding_vault_path");
      void this.plugin.vaultPathOf(abs).then((rel) => {
        inObsidian.disabled = rel === null;
        inObsidian.title = 
          rel === null ? this.plugin.t("chain_review.outside_vault_title") : this.plugin.t("chain_review.in_vault", { path: rel });
      });
      inObsidian.addEventListener("click", async () => {
        try {
          if (!(await this.plugin.openInObsidian(abs))) new Notice(this.plugin.t("chain_review.outside_vault"));
        } catch (e) {
          new Notice(String((e as Error).message ?? e));
        }
      });
      inVSCode.title = this.plugin.t("chain_review.vscode_title");
      inVSCode.addEventListener("click", async () => {
        try {
          await this.plugin.openInVSCode(abs);
        } catch (e) {
          new Notice(String((e as Error).message ?? e));
        }
      });
    }
    const countsEl = head.createSpan({ cls: "cr-counts" });

    // The rendered form (design DD-SK-18): the engine reads old and new text and compares them itself.
    this.tocEl.empty();
    this.tocEl.addClass("is-hidden");
    this.diffTarget.headingEls.clear();
    this.diffTarget.link = { worktree: s.worktree, docRel: s.file.path, inCommit: !!s.commit };
    this.rt = this.diffTarget;
    if (data.error !== null) {
      el.createDiv({ cls: "cr-error", text: data.error });
      return;
    }
    if (data.edit && data.texts) {
      this.drawEditor(el, head, s, data.texts.old, data.src, countsEl, keep);
      if (typing && this.editing === typing) typing.editor.focus();
      return;
    }
    if (data.texts) {
      const texts = data.texts;
      const lines = Math.max(textLines(texts.old).length, textLines(texts.neu).length);
      if (lines <= RENDER_LINE_CAP) {
        this.drawRendered(el, renderPlan(texts.old, texts.neu), countsEl);
        this.offerRawEdit(el, s);
        if (this.plugin.settings.layout === "split") {
          // The same column border as the raw view — drag, arrow keys, Home, one ratio for all (design DD-SK-18).
          this.buildSplitBorder(el.createDiv({ cls: "cr-split-border" }));
          this.applySplitRatio(this.plugin.settings.splitRatio); // also places the marks
          this.putReadingBack(keep);
          this.win.requestAnimationFrame(() => {
            if (this.splitBorderEl) this.applySplitRatio(this.plugin.settings.splitRatio);
            this.putReadingBack(keep);
          });
        } else {
          this.placeMarks();
          this.putReadingBack(keep);
        }
        return;
      }
      // Too large to draw: the raw view, with the reason (design DD-SK-18 size cap).
      el.createDiv({ cls: "cr-note", text: this.plugin.t("chain_review.rendered_too_big", { lines, cap: RENDER_LINE_CAP }) });
    }

    const hunks = data.hunks;
    if (!hunks) return; // a commit's document with no history book — nothing to draw
    const c = countChars(hunks);
    countsEl.createSpan({ cls: "cr-n-add", text: " " + this.plugin.t("chain_review.chars_added", { n: c.added }) });
    countsEl.createSpan({ cls: "cr-n-del", text: " " + this.plugin.t("chain_review.chars_removed", { n: c.removed }) });
    countsEl.title = this.plugin.t("chain_review.chars_title");
    if (hunks.length === 0) {
      el.createDiv({ cls: "cr-empty", text: this.plugin.t("chain_review.no_text_change") });
      return;
    }
    const split = this.plugin.settings.layout === "split";
    for (const h of hunks) {
      // Hunk header: line range on each side and the nearest Markdown heading — not git's heading guess.
      const r = hunkRange(h);
      // The heading goes through the same anchor path as body lines — hidden anchors become a small mark.
      const parts: string[] = [];
      if (r.old) parts.push(this.plugin.t("chain_review.range_old", { from: r.old[0], to: r.old[1] }));
      if (r.new) parts.push(this.plugin.t("chain_review.range_new", { from: r.new[0], to: r.new[1] }));
      const hunkEl = el.createDiv({ cls: "cr-hunk" });
      const range = parts.join(" · ");
      if (!h.title) hunkEl.appendText(range || "…");
      else {
        if (range) hunkEl.appendText(`${range} · `);
        this.appendAnchored(hunkEl, h.title);
      }
      const body = el.createDiv({ cls: split ? "cr-split" : "cr-inline" });
      for (const line of h.lines) {
        const kind = rowKind(line.oldNo, line.newNo, line.segments.some((g) => g.kind !== "ctx"));
        if (split) {
          const side = toSide(line);
          const left = body.createDiv({ cls: side.left === null ? "cr-cell cr-none" : side.right === null ? "cr-cell cr-row-del" : "cr-cell" });
          this.lineNo(left, side.leftNo);
          this.renderSegments(left.createSpan({ cls: "cr-text" }), side.left ?? []);
          const right = body.createDiv({ cls: side.right === null ? "cr-cell cr-none" : side.left === null ? "cr-cell cr-row-add" : "cr-cell" });
          this.lineNo(right, side.rightNo);
          this.renderSegments(right.createSpan({ cls: "cr-text" }), side.right ?? []);
          this.drawnRows.push({ el: left, kind, place: rowPlace(side.leftNo, side.rightNo, side.right ?? side.left ?? []) }); // one grid row — the left cell gives its place
        } else {
          // A whole removed or added line gets a line tint (the person's pictures) — words inside stay marked.
          const row = body.createDiv({ cls: line.newNo === null ? "cr-line cr-row-del" : line.oldNo === null ? "cr-line cr-row-add" : "cr-line" });
          this.lineNo(row, line.oldNo);
          this.lineNo(row, line.newNo);
          this.renderSegments(row.createSpan({ cls: "cr-text" }), line.segments);
          const side = toSide(line);
          this.drawnRows.push({ el: row, kind, place: rowPlace(line.oldNo, line.newNo, side.right ?? side.left ?? []) });
        }
      }
    }
    if (split) {
      this.buildSplitBorder(el.createDiv({ cls: "cr-split-border" }));
      this.applySplitRatio(this.plugin.settings.splitRatio); // also places the marks
      this.putReadingBack(keep);
      // A pane laid out after this (a pop-out still opening) has no width yet — place again on the next frame.
      this.win.requestAnimationFrame(() => {
        if (this.splitBorderEl) this.applySplitRatio(this.plugin.settings.splitRatio);
        this.putReadingBack(keep); // the ratio can change row heights — put the reading row back again
      });
    } else {
      this.placeMarks();
      this.putReadingBack(keep);
    }
  }

  // ---------- the rendered form (design DD-SK-18) ----------

  /**
   * Draw a rendering plan: unchanged groups once, changed groups old above new (one line) or in two columns (side by
   * side). Every element is a fixed kind; every text goes in as text. Fills the heading list.
   * `numbered`: each block carries the line where it starts in its own source on the left (design DD-SK-18 — the
   * change view only; the queue tab reads without them).
   */
  private drawRendered(el: HTMLElement, plan: RenderPlan, countsEl: HTMLElement | null, split = this.plugin.settings.layout === "split", numbered = true): void {
    const sum = (side: RenderPlan["oldSide"]) => [...side.marks.values()].flat().reduce((n, r) => n + (r.to - r.from), 0);
    if (countsEl) {
      countsEl.createSpan({ cls: "cr-n-add", text: " " + this.plugin.t("chain_review.chars_added", { n: sum(plan.newSide) }) });
      countsEl.createSpan({ cls: "cr-n-del", text: " " + this.plugin.t("chain_review.chars_removed", { n: sum(plan.oldSide) }) });
      countsEl.title = this.plugin.t("chain_review.chars_title");
    }
    const body = el.createDiv({ cls: "cr-r" });
    this.fittedTables = [];
    const cols = tableColumns(plan.groups); // one source table drawn in pieces keeps one set of column widths
    for (const g of plan.groups) {
      if (g.kind === "same") {
        // Side by side shows the unchanged blocks in both columns, like the raw view's context lines, so the
        // column border and ratio hold for the whole pane (design DD-SK-18 · DD-SK-13 border norm).
        const box = body.createDiv({ cls: split ? "cr-r-same cr-r-split" : "cr-r-same" });
        // Line numbers: the left (old) column counts in the old text, the right one and one-line in the new text.
        if (split) this.drawBlocks(box.createDiv({ cls: "cr-r-col" }), g.blocks, plan, plan.newSide, false, cols, numbered ? g.oldFrom : null);
        this.drawBlocks(split ? box.createDiv({ cls: "cr-r-col" }) : box, g.blocks, plan, plan.newSide, true, cols, numbered ? g.blocks.map((b) => b.from) : null);
        const first = g.blocks[0];
        if (first && this.rt === this.diffTarget) this.drawnRows.push({ el: box, kind: "ctx", place: { text: blockText(first), oldNo: null, newNo: first.from } });
        continue;
      }
      const wrap = body.createDiv({ cls: split ? "cr-r-changed cr-r-split" : "cr-r-changed" });
      const oldBox = wrap.createDiv({ cls: "cr-r-old" });
      const newBox = wrap.createDiv({ cls: "cr-r-new" });
      this.drawBlocks(oldBox, g.old, plan, plan.oldSide, false, cols, numbered ? g.old.map((b) => b.from) : null);
      this.drawBlocks(newBox, g.neu, plan, plan.newSide, true, cols, numbered ? g.neu.map((b) => b.from) : null);
      const kind: RowKind = g.old.length && g.neu.length ? "chg" : g.old.length ? "del" : "add";
      const lead = g.neu[0] ?? g.old[0];
      if (this.rt === this.diffTarget) this.drawnRows.push({ el: wrap, kind, place: { text: lead ? blockText(lead) : "", oldNo: g.old[0]?.from ?? null, newNo: g.neu[0]?.from ?? null } });
    }
    this.drawToc(plan.headings);
    this.fitTables();
    this.watchTables();
  }

  /** Watches the drawn tables' boxes — see watchTables. */
  private tableObs: ResizeObserver | null = null;

  /**
   * Refit the tables whenever a table's box changes width. A diff drawn while its tab is hidden has boxes 0 wide, so
   * fitTables skips them, and showing the tab is no size change of the leaf (2026-11-26 hand check: side by side chosen
   * on the progress tab, then «변경» — the first picture kept one letter per line). The observer is the boxes' own
   * window's: one made in another window never hears them (watchSize).
   */
  private watchTables(): void {
    this.tableObs?.disconnect();
    this.tableObs = null;
    const live = this.fittedTables.filter((t) => t.box.isConnected);
    if (live.length === 0) return;
    const win = (live[0].box.ownerDocument.defaultView ?? this.win) as Window & typeof globalThis;
    const widths = new WeakMap<Element, number>();
    this.tableObs = new win.ResizeObserver((entries) => {
      let changed = false;
      for (const e of entries) {
        if (widths.get(e.target) !== e.contentRect.width) changed = true; // heights change with every refit — not those
        widths.set(e.target, e.contentRect.width);
      }
      if (changed) this.fitTables();
    });
    for (const t of live) this.tableObs.observe(t.box);
  }

  /** The rendered form's drawn tables with their columns — their pixel widths follow the box width (fitTables). */
  private fittedTables: Array<{ box: HTMLElement; table: HTMLElement; no: HTMLElement | null; cols: HTMLElement[]; widths: TableColumn[] }> = [];

  /**
   * Give every drawn table its columns in pixels for the width its box has now: each column at least its longest word,
   * a table wider than its box scrolls sideways in that box (layout.ts fitColumns). Called after drawing and on every
   * width change (placeMarks) — the rows' heights follow, so the marks are placed after.
   */
  private fitTables(): void {
    const live = this.fittedTables.filter((t) => t.table.isConnected);
    this.fittedTables = live;
    if (live.length === 0) return;
    // One screen column in the table's own font: ten digits measured once per pass.
    const probe = live[0].table.ownerDocument.createElement("span");
    probe.textContent = "0000000000";
    probe.style.cssText = "position:absolute;visibility:hidden;white-space:nowrap";
    live[0].box.appendChild(probe);
    const colPx = probe.getBoundingClientRect().width / 10 || 8;
    probe.remove();
    for (const t of live) {
      const width = t.box.clientWidth;
      if (width <= 0) continue;
      const fit = fitTable(t.widths, width, colPx, t.no !== null);
      if (t.no) t.no.style.width = `${fit.no.toFixed(1)}px`;
      t.cols.forEach((c, i) => (c.style.width = `${fit.cols[i].toFixed(1)}px`));
      t.table.style.width = `${fit.table.toFixed(1)}px`;
    }
  }

  /**
   * Blocks of one side into `parent` — consecutive table rows share a table, list items keep their mark.
   * `nos[i]`, when given, is the line `blocks[i]` starts at in its own source: it goes on the left of the block, and of
   * each table row in a column that stays put when the table scrolls sideways (design DD-SK-18 line numbers).
   */
  private drawBlocks(parent: HTMLElement, blocks: Block[], plan: RenderPlan, side: RenderPlan["oldSide"], headings: boolean, cols: Map<Block, TableColumn[]>, nos: Array<number | null> | null = null): void {
    const kind: "add" | "del" = headings ? "add" : "del"; // the new side (and unchanged blocks) colours added words
    let table: { id: number; el: HTMLElement } | null = null;
    for (let i = 0; i < blocks.length; i++) {
      const b = blocks[i];
      const no = nos ? nos[i] ?? null : null;
      if (b.kind !== "row") table = null;
      // A numbered block sits in a line of its own: the number on the left, the block beside it. Indents stay inside.
      let at = parent;
      if (nos && b.kind !== "row") {
        at = parent.createDiv({ cls: "cr-r-line" });
        at.createSpan({ cls: "cr-no cr-r-no", text: no === null ? "" : String(no) }); // the raw view's number look
        at = at.createDiv({ cls: "cr-r-body" });
      }
      let host: HTMLElement;
      switch (b.kind) {
        case "heading":
          host = at.createEl(`h${Math.min(Math.max(b.level ?? 1, 1), 6)}` as "h1", { cls: "cr-r-h" });
          this.drawInline(host, b.inline ?? [], side, kind);
          if (headings) this.rt.headingEls.set(b.from, host);
          break;
        case "para":
          host = at.createEl("p", { cls: "cr-r-p" });
          this.drawInline(host, b.inline ?? [], side, kind);
          break;
        case "item":
          host = at.createDiv({ cls: "cr-r-item" });
          host.style.paddingLeft = `${1.2 * ((b.depth ?? 0) + 1)}em`;
          host.createSpan({ cls: "cr-r-mark", text: b.ordered ? b.marker ?? "1." : "•" });
          this.drawInline(host, b.inline ?? [], side, kind);
          break;
        case "row": {
          if (!table || table.id !== b.table) {
            // The table sits in its own box, which scrolls sideways when the columns' minimums are wider than it.
            const box = parent.createDiv({ cls: "cr-r-table-box" });
            table = { id: b.table ?? 0, el: box.createEl("table", { cls: "cr-r-table" }) };
            // Fixed column widths from the whole source table — a changed row drawn apart lines up with the rest.
            // The shares hold until fitTables puts pixels in (each column at least its longest word).
            const widths = cols.get(b);
            if (widths) {
              const group = table.el.createEl("colgroup");
              // The line-number column first, as wide as the blocks' number column; fitTables gives it pixels too.
              const noCol = nos ? group.createEl("col") : null;
              if (noCol) noCol.style.width = `${LINE_NO_COLS}ch`;
              const colEls = widths.map((w) => {
                const col = group.createEl("col");
                col.style.width = `${w.share.toFixed(2)}%`;
                return col;
              });
              this.fittedTables.push({ box, table: table.el, no: noCol, cols: colEls, widths });
            }
          }
          host = table.el.createEl("tr");
          if (nos) host.createEl(b.header ? "th" : "td", { cls: "cr-no cr-r-no", text: no === null ? "" : String(no) });
          for (const c of b.cells ?? []) this.drawInline(host.createEl(b.header ? "th" : "td"), c, side, kind);
          break;
        }
        case "quote":
          host = at.createDiv({ cls: b.callout ? "cr-r-quote cr-r-callout" : "cr-r-quote" });
          host.style.marginLeft = `${(b.depth ?? 0) * 1.2}em`;
          if (b.callout) host.createSpan({ cls: "cr-r-callout-kind", text: b.callout.toUpperCase() });
          this.drawInline(host, b.inline ?? [], side, kind);
          break;
        case "code":
        case "front": {
          host = at.createEl("pre", { cls: b.kind === "front" ? "cr-r-code cr-r-front" : "cr-r-code" });
          for (const l of b.lines ?? []) {
            const row = host.createDiv();
            this.drawPiece(row, { text: l.text, line: l.line, col: 0, len: l.text.length }, side, kind);
            if (l.text === "") row.appendText(" ");
          }
          break;
        }
        case "hr":
          host = at.createEl("hr");
          break;
      }
    }
  }

  /** Inline pieces as fixed elements — text as text, coloured ranges as spans, links as text with the address beside. */
  private drawInline(parent: HTMLElement, xs: Inline[], side: RenderPlan["oldSide"], kind: "add" | "del"): void {
    // Tag Peek labels go where Obsidian puts them (design DD-SK-18): a link right before a reference (form 3) and an
    // «[alias]» right before one (form 2) carry the label; the reference's own mark carries it only otherwise (form 4).
    let labelled = -1; // index of a reference whose label went on the piece before it
    for (let i = 0; i < xs.length; i++) {
      const x = xs[i];
      const next = xs[i + 1];
      const nextRef = next && next.k === "anchor" ? refNum(next.text) : null;
      if (x.k === "text") {
        const alias = nextRef && x.len === x.text.length ? /\[([^\[\]]+)\]$/.exec(x.text) : null;
        if (alias) {
          const cut = x.text.length - alias[0].length;
          if (cut > 0) this.drawPiece(parent, { text: x.text.slice(0, cut), line: x.line, col: x.col, len: cut }, side, kind);
          const span = parent.createSpan({ cls: "cr-r-alias" });
          this.drawPiece(span, { text: alias[0], line: x.line, col: x.col + cut, len: alias[0].length }, side, kind);
          this.labelForTagPeek(span, nextRef);
          labelled = i + 1;
        } else this.drawPiece(parent, x, side, kind);
      } else if (x.k === "code") this.drawPiece(parent.createEl("code"), x, side, kind);
      else if (x.k === "anchor") {
        const a = parent.createSpan({ cls: marksIn(x, side.marks).length ? "cr-anchor cr-r-hit" : "cr-anchor", text: "#" });
        a.title = x.text;
        if (labelled !== i) this.labelForTagPeek(a, refNum(x.text));
      } else if (x.k === "strong") this.drawInline(parent.createEl("strong"), x.children, side, kind);
      else if (x.k === "em") this.drawInline(parent.createEl("em"), x.children, side, kind);
      else if (x.k === "del") this.drawInline(parent.createEl("del"), x.children, side, kind);
      else if (x.k === "link") {
        // Coloured as the theme colours links in reading view — an outside address gets the outside-link colour.
        const l = parent.createSpan({ cls: /^https?:\/\//i.test(x.href) ? "cr-r-link cr-r-link-ext" : "cr-r-link" });
        l.title = x.href; // the address beside; a click opens it by where it points (design DD-SK-18 · SR-244)
        const href = x.href;
        const tgt = this.rt; // the pane this link was drawn in — its document is the link's base
        l.addEventListener("click", (ev) => {
          ev.preventDefault();
          void this.openLink(href, tgt); // a labelled link never gets here — Tag Peek takes the click to the section
        });
        this.drawInline(l, x.children, side, kind);
        if (nextRef) {
          this.labelForTagPeek(l, nextRef); // form 3 — the link text carries the label, as in Obsidian
          labelled = i + 1;
        }
      } else if (x.k === "br") parent.createEl("br");
    }
  }

  /** One text piece with its coloured ranges (design DD-SK-18 — words laid by source line and column). */
  private drawPiece(parent: HTMLElement, p: { text: string; line: number; col: number; len: number }, side: RenderPlan["oldSide"], kind: "add" | "del"): void {
    const ranges = marksIn(p, side.marks);
    let at = 0;
    for (const r of ranges) {
      if (r.from > at) parent.appendText(p.text.slice(at, r.from));
      parent.createSpan({ cls: `cr-seg cr-${kind}`, text: p.text.slice(r.from, r.to) });
      at = r.to;
    }
    if (at < p.text.length) parent.appendText(p.text.slice(at));
  }

  /**
   * A reference number (`<!--r…-->`) gets the sibling plugin Tag Peek's label, so pointing at it shows its section and
   * a click goes there (design DD-SK-18 · DD-TT-14 — found by name, one call). No Tag Peek: the mark stays as it is.
   */
  private labelForTagPeek(el: HTMLElement, num: string | null): void {
    if (!num) return;
    const peek = (this.app as unknown as { plugins?: { getPlugin?: (id: string) => unknown } }).plugins?.getPlugin?.("tag-peek") as
      | { attach?: (node: HTMLElement, ref: { num: string }) => void; ready?: boolean }
      | null
      | undefined;
    if (!peek || typeof peek.attach !== "function") return;
    const label = (): boolean => {
      if (peek.ready === false) return false; // the index is still being built — a label now would read «no anchor»
      try {
        peek.attach!(el, { num });
      } catch (e) {
        console.error("[chain-review] Tag Peek label failed", e); // the mark stays a plain mark
      }
      return true;
    };
    if (label()) return;
    // Label on the first pointer entry once the index is ready (design DD-SK-18) — the pointer entry comes before
    // Tag Peek's own mouseover, so that hover already shows the popup.
    const onEnter = () => {
      if (label()) el.removeEventListener("pointerenter", onEnter);
    };
    el.addEventListener("pointerenter", onEnter);
  }

  /**
   * Open a link of the rendered form by where it points (design DD-SK-18 · SR-244): a text file of the same work folder
   * the way «문서 열기» does (Obsidian when the vault reaches it, else VSCode), a heading of the same document in the
   * rendered form, http and https in the default browser; anything else is refused with the reason. Nothing is read.
   */
  private async openLink(href: string, tgt: RenderTarget): Promise<void> {
    const s = tgt.link;
    if (!s) return;
    const t = classifyLink(href, s.docRel, s.inCommit);
    if (t.kind === "refuse") {
      new Notice(this.plugin.t(`chain_review.link_refused_${t.reason}`, { href }));
      return;
    }
    if (t.kind === "url") {
      this.win.open(t.url, "_blank");
      return;
    }
    if (t.kind === "heading") {
      this.scrollToHeading(t.heading, tgt);
      return;
    }
    const abs = path.join(s.worktree, ...t.rel.split("/"));
    try {
      if (!(await this.plugin.openInObsidian(abs))) await this.plugin.openInVSCode(abs);
    } catch (e) {
      new Notice(String((e as Error).message ?? e));
    }
  }

  /** Scroll the rendered form to the heading a `#…` link names — compared without marks, case and spacing. */
  private scrollToHeading(name: string, tgt: RenderTarget): void {
    const key = (t: string) => t.replace(/<!--[^>]*-->/g, "").replace(/[*_`]/g, "").replace(/[\s-]+/g, " ").trim().toLowerCase();
    const want = key(name);
    const hit = tgt.heads.find((h) => key(h.text) === want);
    const target = hit ? tgt.headingEls.get(hit.line) : undefined;
    if (!target) {
      new Notice(this.plugin.t("chain_review.link_heading_missing", { heading: name }));
      return;
    }
    scrollBelowHead(tgt.scrollEl, target);
  }

  /** The heading list: open or closed as the person left it, changed sections marked, a click scrolls there. */
  private drawToc(heads: RenderPlan["headings"]): void {
    const tgt = this.rt;
    const toc = tgt.tocEl;
    toc.empty();
    tgt.heads = heads;
    if (heads.length === 0) return;
    toc.removeClass("is-hidden");
    const d = toc.createEl("details", { cls: "cr-toc-fold" });
    d.open = tgt.tocOpen;
    d.addEventListener("toggle", () => (tgt.tocOpen = d.open));
    d.createEl("summary", { text: this.plugin.t("chain_review.rendered_toc") });
    const list = d.createDiv({ cls: "cr-toc-list" });
    for (const h of heads) {
      const item = list.createDiv({ cls: h.changed ? "cr-toc-item is-changed" : "cr-toc-item" });
      item.style.paddingLeft = `${(h.level - 1) * 0.9 + 0.3}em`;
      this.appendAnchored(item, h.text);
      if (h.changed) item.title = this.plugin.t("chain_review.rendered_toc_changed");
      item.addEventListener("click", () => {
        const target = tgt.headingEls.get(h.line);
        if (!target) return;
        scrollBelowHead(tgt.scrollEl, target);
      });
    }
  }

  /** The row at the top of the diff pane now and its height there — taken before a re-read (design DD-SK-17). */
  private readingPlace(): ReadingPlace | null {
    const ed = this.editing;
    if (ed && ed.editor.host.isConnected) {
      const at = ed.editor.topLine(this.diffEl);
      return { place: { text: "", oldNo: null, newNo: at.line }, offset: at.offset, line: at.line };
    }
    const top = this.diffEl.getBoundingClientRect().top;
    for (const r of this.drawnRows) {
      if (!r.el.isConnected) continue;
      const box = r.el.getBoundingClientRect();
      if (box.bottom > top) return { place: r.place, offset: box.top - top };
    }
    return null;
  }

  /** Scroll so the redrawn row matching the reading place sits at the same height (design DD-SK-17). */
  private putReadingBack(keep: ReadingPlace | null): void {
    if (!keep) return;
    const ed = this.editing;
    if (ed && ed.editor.host.isConnected) {
      if (keep.line !== undefined || keep.place.newNo !== null) ed.editor.putLine(this.diffEl, keep.line ?? keep.place.newNo!, keep.offset);
      return;
    }
    const rows = this.drawnRows.filter((r) => r.el.isConnected);
    const i = findReadingRow(rows.map((r) => r.place), keep.place);
    if (i < 0) return;
    const now = rows[i].el.getBoundingClientRect().top - this.diffEl.getBoundingClientRect().top;
    this.diffEl.scrollTop += now - keep.offset;
  }

  // ---------- the border between the side-by-side columns (design DD-SK-13 border norm) ----------

  private splitBorderEl: HTMLElement | null = null;

  /** The first side-by-side grid — its width is what the ratio divides. */
  private firstSplit(): HTMLElement | null {
    return this.diffEl.querySelector<HTMLElement>(".cr-split, .cr-r-split, .cr-ed-split"); // raw, rendered or editor side by side
  }

  /**
   * Set the old column's share (null → half and half), held so both columns keep their minimum, for every grid
   * in the diff; then put the full-height border between the columns and re-place the change marks.
   */
  private applySplitRatio(want: number | null): number | null {
    const grid = this.firstSplit();
    const r = clampSplitRatio(want, grid?.clientWidth ?? 0);
    this.diffEl.style.setProperty("--cr-split-cols", r === null ? "1fr 1fr" : `${r}fr ${1 - r}fr`);
    const border = this.splitBorderEl;
    const cell = grid?.firstElementChild as HTMLElement | null;
    if (border && grid && cell) {
      const gap = parseFloat((grid.ownerDocument.defaultView ?? window).getComputedStyle(grid).columnGap) || 0; // the leaf's own window
      // From on-screen places, inside the scrolled diff — independent of which ancestor is the offset parent.
      const x = cell.getBoundingClientRect().right - this.diffEl.getBoundingClientRect().left + this.diffEl.scrollLeft + gap / 2;
      border.style.left = `${x - 3}px`;
      border.style.height = `${this.diffEl.scrollHeight}px`;
    }
    this.placeMarks(); // lines re-wrap when the columns change
    return r;
  }

  private async keepSplitRatio(r: number | null): Promise<void> {
    if (this.plugin.settings.splitRatio === r) return;
    this.plugin.settings.splitRatio = r;
    await this.plugin.saveSettings();
  }

  /** The column border: drag it, or focus it and use the arrow keys (Home → half and half) — like the other borders. */
  private buildSplitBorder(handle: HTMLElement): void {
    this.splitBorderEl = handle;
    handle.setAttr("role", "separator");
    handle.setAttr("aria-orientation", "vertical");
    handle.setAttr("aria-label", this.plugin.t("chain_review.split_border_label"));
    handle.tabIndex = 0;
    handle.title = this.plugin.t("chain_review.split_border_title");
    let dragging = false;
    const ratioAt = (x: number): number | null => {
      const grid = this.firstSplit();
      if (!grid) return null;
      const rect = grid.getBoundingClientRect();
      return rect.width > 0 ? (x - rect.left) / rect.width : null;
    };
    handle.addEventListener("pointerdown", (e: PointerEvent) => {
      if (e.button !== 0) return;
      dragging = true;
      handle.setPointerCapture(e.pointerId);
      handle.addClass("is-dragging");
      handle.focus(); // a click puts the keys on this border — preventDefault would keep focus away
      e.preventDefault();
    });
    handle.addEventListener("pointermove", (e: PointerEvent) => {
      if (dragging) this.applySplitRatio(ratioAt(e.clientX));
    });
    const end = (e: PointerEvent) => {
      if (!dragging) return;
      dragging = false;
      if (handle.hasPointerCapture(e.pointerId)) handle.releasePointerCapture(e.pointerId);
      handle.removeClass("is-dragging");
      void this.keepSplitRatio(this.applySplitRatio(ratioAt(e.clientX)));
    };
    handle.addEventListener("pointerup", end);
    handle.addEventListener("pointercancel", end);
    handle.addEventListener("keydown", (e: KeyboardEvent) => {
      const now = this.plugin.settings.splitRatio ?? 0.5;
      let next: number | null;
      if (e.key === "ArrowLeft") next = now - SPLIT_RATIO_STEP;
      else if (e.key === "ArrowRight") next = now + SPLIT_RATIO_STEP;
      else if (e.key === "Home") next = null;
      else return;
      e.preventDefault();
      void this.keepSplitRatio(this.applySplitRatio(next));
    });
  }

  /**
   * Put the change marks on the bar beside the diff scrollbar (design DD-SK-13): placed by the drawn rows'
   * places in the scrolled content, three colours, a click scrolls there. Re-placed when the size changes.
   */
  private placeMarks(): void {
    this.fitTables(); // every width change comes here — table columns first, the rows' heights follow them
    const bar = this.rulerEl;
    if (!bar) return;
    bar.empty();
    const total = this.diffEl.scrollHeight;
    const rows = this.drawnRows
      .filter((r) => r.el.isConnected)
      .map((r) => ({ top: r.el.offsetTop, height: r.el.offsetHeight, kind: r.kind }));
    // The editor draws only the lines in sight — its rows come from its own line coordinates (design DD-SK-21).
    const ed = this.editing;
    if (ed && ed.editor.host.isConnected) rows.push(...ed.editor.markRows(this.diffEl));
    for (const m of rulerMarks(rows, total)) {
      const mark = bar.createDiv({ cls: ["cr-mark", `cr-mark-${m.kind}`] });
      mark.style.top = `${(m.top * 100).toFixed(3)}%`;
      mark.style.height = `max(3px, ${(m.height * 100).toFixed(3)}%)`;
      mark.title = this.plugin.t(`chain_review.mark_${m.kind}`);
      mark.addEventListener("click", () => {
        this.diffEl.scrollTo({ top: Math.max(0, m.target - this.diffEl.clientHeight / 3) });
      });
    }
  }

  /** A line-number cell — empty when the line is not on that side. Not selectable, so copying takes text only. */
  /**
   * Side by side, a text choice stays in the column it started in (design DD-SK-13 choosing and copying): pressing in
   * an old or new column marks the diff so that the other column takes no choice until the next press (styles.css
   * `.cr-pick-old` · `.cr-pick-new`). The raw view's cells alternate old · new in the grid; the rendered form's row
   * boxes hold the old column then the new one. A press anywhere else clears the mark. Nothing is copied here — the
   * browser copies what is chosen.
   */
  private pickColumn(e: MouseEvent): void {
    if (e.button !== 0) return;
    const at = elementOf(e.target);
    let side: "old" | "new" | null = null;
    const cell = at?.closest(".cr-split > .cr-cell");
    if (cell?.parentElement) side = Array.prototype.indexOf.call(cell.parentElement.children, cell) % 2 === 0 ? "old" : "new";
    else {
      const col = at?.closest(".cr-r-split > *");
      if (col?.parentElement) side = col.parentElement.firstElementChild === col ? "old" : "new";
    }
    this.diffEl.toggleClass("cr-pick-old", side === "old");
    this.diffEl.toggleClass("cr-pick-new", side === "new");
  }

  private lineNo(target: HTMLElement, n: number | null): void {
    target.createSpan({ cls: "cr-no", text: n === null ? "" : String(n) });
  }

  /** Put segments in as text. Hidden anchors become a small mark with the anchor in its tooltip. */
  private renderSegments(target: HTMLElement, segs: Segment[]): void {
    if (segs.length === 0) {
      target.createSpan({ text: " " });
      return;
    }
    for (const seg of segs) this.appendAnchored(target.createSpan({ cls: `cr-seg cr-${seg.kind}` }), seg.text);
  }

  /** Put text in as text; each hidden anchor becomes a small «#» with the anchor in its tooltip. */
  private appendAnchored(target: HTMLElement, text: string): void {
    for (const part of splitAnchors(text)) {
      if (part.anchor) {
        const a = target.createSpan({ cls: "cr-anchor", text: "#" });
        a.title = part.text;
      } else {
        target.appendText(part.text);
      }
    }
  }
}

/** A drawn row's place: its line numbers and the text of its side (new side when it has one). */
function rowPlace(oldNo: number | null, newNo: number | null, segs: Segment[]): RowPlace {
  return { text: segs.map((g) => g.text).join(""), oldNo, newNo };
}

/** Where a re-read should put the diff back: the reading row's place and its height inside the diff pane. */
interface ReadingPlace {
  place: RowPlace;
  offset: number;
  /** The editor's new line at the top — set when the change view was the editor (design DD-SK-21). */
  line?: number;
}

/** What the change pane needs before drawing — `edit`: drawn as the editor, `src` the file read from disk for it. */
interface DiffData {
  texts: { old: string; neu: string } | null;
  hunks: Hunk[] | null;
  error: string | null;
  edit?: boolean;
  src?: EditSource | null;
}

/**
 * The new line a press in the rendered form points at (design DD-SK-21 «블록을 누르면 그 줄에서»): a block's own
 * line number on the new side or in an unchanged group; on the old side, the first new line of that group.
 */
/**
 * The element an event came from. Not `instanceof Element`: a leaf in a pop-out window holds elements of that
 * window's own `Element`, and the main window's class does not match them (Obsidian's pop-out guidance — 2026-12-03
 * third screen check: pressing a block in the rendered one-line form did nothing in a pop-out after the app reload).
 */
function elementOf(t: EventTarget | null): Element | null {
  return t !== null && (t as Node).nodeType === 1 ? (t as Element) : null;
}

function pressedLine(t: Element): number | null {
  const num = (el: Element | null | undefined) => {
    const n = parseInt(el?.textContent ?? "", 10);
    return Number.isFinite(n) && n > 0 ? n : null;
  };
  const same = t.closest(".cr-r-same");
  const oldCol = !!t.closest(".cr-r-old") || (!!same && same.classList.contains("cr-r-split") && t.closest(".cr-r-col") === same.firstElementChild);
  if (!oldCol) {
    const line = t.closest(".cr-r-line");
    const n = num(line?.querySelector(":scope > .cr-r-no"));
    if (n !== null) return n;
  }
  const group = t.closest(".cr-r-changed, .cr-r-same");
  return num(group?.querySelector(".cr-r-new .cr-r-no, .cr-r-same.cr-r-split > .cr-r-col:last-child .cr-r-no, .cr-r-same:not(.cr-r-split) .cr-r-no"));
}

/** The drawn text of a block — its text pieces, or its lines for a code block — to find it again after a re-read. */
function blockText(b: Block): string {
  if (b.kind === "code" || b.kind === "front") return (b.lines ?? []).map((l) => l.text).join("\n");
  return textPieces(b).map((p) => p.text).join("");
}

/**
 * Where a rendered drawing goes (design DD-SK-18 · DD-SK-19): the pane it scrolls in, its heading list, the drawn
 * headings by line, whether the list is open, and the document its links are relative to.
 */
interface RenderTarget {
  scrollEl: HTMLElement;
  tocEl: HTMLElement;
  headingEls: Map<number, HTMLElement>;
  heads: RenderPlan["headings"];
  tocOpen: boolean;
  link: { worktree: string; docRel: string; inCommit: boolean } | null;
}

function renderTarget(scrollEl: HTMLElement, tocEl: HTMLElement): RenderTarget {
  return { scrollEl, tocEl, headingEls: new Map(), heads: [], tocOpen: true, link: null };
}

/** The number of a reference anchor (`<!--r…-->`), or null for a section anchor or anything else. */
function refNum(anchor: string): string | null {
  const m = /^<!--r(\d{12,})-->$/.exec(anchor);
  return m ? m[1] : null;
}

/**
 * Scroll a pane so `target` sits just under the pane's sticky head row (design DD-SK-18 — a heading reached from the
 * heading list or a `#…` link is not hidden under the document · buttons row).
 */
function scrollBelowHead(pane: HTMLElement, target: HTMLElement): void {
  const head = Array.from(pane.children).find((c) => c.classList.contains("cr-diff-head")) as HTMLElement | undefined;
  const cover = head ? head.getBoundingClientRect().height : 0;
  pane.scrollTop += target.getBoundingClientRect().top - pane.getBoundingClientRect().top - cover - 4;
}

/** A side with nothing changed — progress cells are drawn the rendered way with no change marks (design DD-SK-16). */
const NO_MARKS: RenderPlan["oldSide"] = { text: "", changed: new Set(), marks: new Map() };
