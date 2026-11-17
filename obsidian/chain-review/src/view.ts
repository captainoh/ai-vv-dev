// Chain Review — the view: a tree on the left, a word-level diff on the right.
// Every piece of document text goes in as text (createEl/createSpan with `text`) — never as HTML.

import { ItemView, Notice, WorkspaceLeaf } from "obsidian";
import * as path from "node:path";
import { Review } from "./engine/collect.ts";
import type { FileChange, Lane, RepoReport, WorktreeReport } from "./engine/collect.ts";
import { countChars, hunkRange, splitAnchors, toSide } from "./engine/worddiff.ts";
import { TREE_WIDTH_STEP, clampTreeWidth } from "./engine/layout.ts";
import type { Hunk, Segment } from "./engine/worddiff.ts";
import type ChainReviewPlugin from "./main.ts";

export const VIEW_TYPE = "aas-chain-review";

interface Selected {
  repo: string;
  worktree: string;
  lane: Lane;
  file: FileChange;
}

const STATUS_LABEL: Record<string, string> = { A: "새", M: "고침", D: "지움", U: "새(추적 전)" };
const LANE_LABEL: Record<Lane, string> = { uncommitted: "미커밋", committed: "가지의 커밋" };

export class ChainReviewView extends ItemView {
  plugin: ChainReviewPlugin;
  review: Review | null = null;
  selected: Selected | null = null;
  busy = false;
  treeEl!: HTMLElement;
  diffEl!: HTMLElement;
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
      root.createDiv({ cls: "cr-error", text: `검토 화면을 열지 못했다: ${String((e as Error)?.message ?? e)}` });
      return;
    }
    // Do not wait for reading here — Obsidian waits for onOpen, and reading can take long (design DD-SK-13).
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
    const refresh = bar.createEl("button", { text: "새로고침" });
    refresh.addEventListener("click", () => void this.refresh());

    const allLabel = bar.createEl("label", { cls: "cr-check" });
    const all = allLabel.createEl("input", { type: "checkbox" });
    all.checked = this.plugin.settings.showAll;
    allLabel.createSpan({ text: "모든 바뀐 파일" });
    all.addEventListener("change", async () => {
      this.plugin.settings.showAll = all.checked;
      await this.plugin.saveSettings();
      this.renderTree();
    });

    const layout = bar.createEl("select");
    layout.createEl("option", { text: "한 줄로", value: "inline" });
    layout.createEl("option", { text: "좌우 나란히", value: "split" });
    layout.value = this.plugin.settings.layout;
    layout.addEventListener("change", async () => {
      this.plugin.settings.layout = layout.value === "split" ? "split" : "inline";
      await this.plugin.saveSettings();
      void this.renderDiff();
    });

    const pop = bar.createEl("button", { text: "새 창으로" });
    pop.addEventListener("click", () => void this.plugin.openView("window"));

    this.statusEl = bar.createSpan({ cls: "cr-status" });

    const body = root.createDiv({ cls: "cr-body" });
    this.bodyEl = body;
    this.treeEl = body.createDiv({ cls: "cr-tree" });
    this.buildBorder(body.createDiv({ cls: "cr-split-handle" }));
    this.diffEl = body.createDiv({ cls: "cr-diff" });
    this.diffEl.createDiv({ cls: "cr-empty", text: "왼쪽에서 문서를 고르세요." });
    this.applyTreeWidth(this.plugin.settings.treeWidth);
    // Re-hold the kept width when the window or pane changes size (design DD-SK-13 — both panes keep a minimum).
    // From the leaf's own window, so it runs in a pop-out too.
    this.resizeObs = new this.win.ResizeObserver(() => this.applyTreeWidth(this.plugin.settings.treeWidth));
    this.resizeObs.observe(body);
  }

  async onClose(): Promise<void> {
    this.trace("onClose");
    this.stopTicker();
    this.resizeObs?.disconnect();
    this.resizeObs = null;
    this.contentEl.empty();
  }

  private bodyEl: HTMLElement | null = null;
  private resizeObs: ResizeObserver | null = null;

  /** Set the tree width (null → stylesheet default), held inside both panes' minimums. Returns what was applied. */
  private applyTreeWidth(want: number | null): number | null {
    const w = clampTreeWidth(want, this.bodyEl?.clientWidth ?? 0);
    this.treeEl.style.width = w === null ? "" : `${w}px`;
    this.treeEl.style.flex = w === null ? "" : "0 0 auto";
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
    handle.setAttr("aria-label", "목록 폭 — 끌거나 화살표 키");
    handle.tabIndex = 0;
    handle.title = "끌어서 목록 폭을 바꾼다 · 화살표 키 · Home 은 처음 폭";
    let startX = 0;
    let startW = 0;
    let dragging = false;
    handle.addEventListener("pointerdown", (e: PointerEvent) => {
      if (e.button !== 0) return;
      dragging = true;
      startX = e.clientX;
      startW = this.treeEl.getBoundingClientRect().width;
      handle.setPointerCapture(e.pointerId);
      handle.addClass("is-dragging");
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
      const now = this.treeEl.getBoundingClientRect().width;
      let next: number | null;
      if (e.key === "ArrowLeft") next = now - TREE_WIDTH_STEP;
      else if (e.key === "ArrowRight") next = now + TREE_WIDTH_STEP;
      else if (e.key === "Home") next = null;
      else return;
      e.preventDefault();
      void this.keepTreeWidth(this.applyTreeWidth(next));
    });
  }

  private ticker: number | null = null;

  private stopTicker(): void {
    if (this.ticker !== null) this.win.clearInterval(this.ticker);
    this.ticker = null;
  }

  async refresh(): Promise<void> {
    if (this.busy) return;
    this.busy = true;
    this.statusEl.setText("읽는 중…");
    try {
      const repos = this.plugin.repoList();
      if (repos.length === 0) {
        this.statusEl.setText("읽을 저장소가 없습니다 — 설정에서 적으세요.");
        this.treeEl.empty();
        return;
      }
      this.review = new Review(repos);
      void this.plugin.refreshVaultMap(); // symlinks may have changed — rebuild «real path → vault path»
      this.treeEl.empty();
      const t0 = Date.now();
      let at = 0;
      const tick = () => {
        const sec = Math.round((Date.now() - t0) / 1000);
        const name = path.basename(repos[Math.min(at, repos.length - 1)]);
        this.statusEl.setText(`읽는 중 ${at + 1}/${repos.length} · ${name} · ${sec}초`);
      };
      tick();
      this.stopTicker();
      this.ticker = this.win.setInterval(tick, 1000);
      await this.review.refresh((_rep, i) => {
        at = i + 1;
        this.renderTree(); // show each repository as soon as it is read
        if (at < repos.length) tick();
      });
      this.stopTicker();
      this.statusEl.setText(`저장소 ${repos.length}개 · ${Math.round((Date.now() - t0) / 1000)}초 · ${new Date().toLocaleTimeString()}`);
      if (this.selected) await this.renderDiff();
    } catch (e) {
      this.stopTicker();
      this.statusEl.setText(`읽지 못했습니다: ${String((e as Error).message ?? e)}`);
    } finally {
      this.busy = false;
    }
  }

  private visible(files: FileChange[]): FileChange[] {
    return this.plugin.settings.showAll ? files : files.filter((f) => f.chain);
  }

  renderTree(): void {
    const tree = this.treeEl;
    tree.empty();
    const reports: RepoReport[] = this.review?.reports ?? [];
    for (const rep of reports) {
      const repoEl = tree.createEl("details", { cls: "cr-repo" });
      repoEl.open = true;
      const sum = repoEl.createEl("summary", { text: path.basename(rep.repo) });
      sum.title = rep.repo;
      if (rep.error) repoEl.createDiv({ cls: "cr-error", text: rep.error });
      for (const wt of rep.worktrees) this.renderWorktree(repoEl, rep, wt);
    }
  }

  private renderWorktree(parent: HTMLElement, rep: RepoReport, wt: WorktreeReport): void {
    const shown = (["uncommitted", "committed"] as Lane[]).map((l) => this.visible(wt.lanes[l]).length);
    const big = Object.keys(wt.oversize).length > 0;
    const total = shown[0] + shown[1];
    const wtEl = parent.createEl("details", { cls: "cr-wt" });
    wtEl.open = total > 0 || big;
    const label = `${wt.branch ?? "(detached)"} — ${path.basename(wt.path)}${wt.isMain ? " · 원래 폴더" : ""}`;
    const sum = wtEl.createEl("summary", { text: total > 0 ? `${label} (${total})` : `${label} · 변경 없음` });
    sum.title = wt.path;
    if (wt.error) wtEl.createDiv({ cls: "cr-error", text: wt.error });
    if (wt.baseNote) wtEl.createDiv({ cls: "cr-note", text: `가지의 커밋: ${wt.baseNote}` });
    for (const lane of ["uncommitted", "committed"] as Lane[]) {
      const n = wt.oversize[lane];
      if (n !== undefined) {
        wtEl.createDiv({ cls: "cr-note", text: `${LANE_LABEL[lane]}: 파일 ${n}개 — 기준을 확인하라(${wt.baseLabel ?? "기준 없음"})` });
        continue;
      }
      const files = this.visible(wt.lanes[lane]);
      if (files.length === 0) continue;
      const laneName = lane === "committed" && wt.baseLabel ? `${LANE_LABEL[lane]} (${wt.baseLabel} 에서 갈린 뒤)` : LANE_LABEL[lane];
      const laneEl = wtEl.createDiv({ cls: "cr-lane" });
      laneEl.createDiv({ cls: "cr-lane-name", text: laneName });
      for (const f of files) {
        const row = laneEl.createDiv({ cls: "cr-file" });
        if (this.isSelected(rep.repo, wt.path, lane, f)) row.addClass("is-selected");
        row.createSpan({ cls: `cr-badge cr-badge-${f.status}`, text: STATUS_LABEL[f.status] ?? f.status });
        row.createSpan({ cls: "cr-path", text: f.path });
        const counts = row.createSpan({ cls: "cr-counts" });
        // Units next to the counts: the tree counts lines, the diff head counts characters (design DD-SK-13).
        if (f.added !== null) counts.createSpan({ cls: "cr-n-add", text: `+${f.added}줄` });
        if (f.removed !== null) counts.createSpan({ cls: "cr-n-del", text: ` −${f.removed}줄` });
        row.title = `${f.path} · 줄 수`;
        row.addEventListener("click", () => {
          this.selected = { repo: rep.repo, worktree: wt.path, lane, file: f };
          this.renderTree();
          void this.renderDiff();
        });
      }
    }
  }

  private isSelected(repo: string, wt: string, lane: Lane, f: FileChange): boolean {
    const s = this.selected;
    return !!s && s.repo === repo && s.worktree === wt && s.lane === lane && s.file.path === f.path;
  }

  async renderDiff(): Promise<void> {
    const el = this.diffEl;
    const s = this.selected;
    if (!s || !this.review) return;
    el.empty();
    const head = el.createDiv({ cls: "cr-diff-head" });
    head.createSpan({ cls: "cr-diff-title", text: s.file.path });
    head.createSpan({ cls: "cr-diff-lane", text: ` · ${LANE_LABEL[s.lane]} · ${path.basename(s.worktree)}` });
    // Open: two buttons (design DD-SK-13). Obsidian only when a vault path reaches the same file.
    const abs = this.review.absPath(s.repo, s.worktree, s.lane, s.file.path);
    const inObsidian = head.createEl("button", { text: "Obsidian 에서" });
    const inVSCode = head.createEl("button", { text: "VSCode 에서" });
    if (!abs) {
      inObsidian.disabled = true;
      inVSCode.disabled = true;
      inObsidian.title = inVSCode.title = "지운 파일이라 열 문서가 없습니다";
    } else {
      inObsidian.disabled = true;
      inObsidian.title = "보관함 안 자리를 찾는 중…";
      void this.plugin.vaultPathOf(abs).then((rel) => {
        inObsidian.disabled = rel === null;
        inObsidian.title = rel === null ? "보관함 밖 — Obsidian 이 열 수 없다(떼어 낸 작업 폴더 등)" : `보관함의 ${rel}`;
      });
      inObsidian.addEventListener("click", async () => {
        try {
          if (!(await this.plugin.openInObsidian(abs))) new Notice("보관함 밖 — Obsidian 이 열 수 없다");
        } catch (e) {
          new Notice(String((e as Error).message ?? e));
        }
      });
      inVSCode.title = "vscode:// 주소로 연다";
      inVSCode.addEventListener("click", async () => {
        try {
          await this.plugin.openInVSCode(abs);
        } catch (e) {
          new Notice(String((e as Error).message ?? e));
        }
      });
    }
    const countsEl = head.createSpan({ cls: "cr-counts" });

    let hunks: Hunk[];
    try {
      hunks = await this.review.diff(s.repo, s.worktree, s.lane, s.file.path);
    } catch (e) {
      el.createDiv({ cls: "cr-error", text: String((e as Error).message ?? e) });
      return;
    }
    const c = countChars(hunks);
    countsEl.createSpan({ cls: "cr-n-add", text: ` +${c.added}자` });
    countsEl.createSpan({ cls: "cr-n-del", text: ` −${c.removed}자` });
    countsEl.title = "더한 · 지운 글자 수(빈칸 제외)";
    if (hunks.length === 0) {
      el.createDiv({ cls: "cr-empty", text: "글의 차이가 없습니다(줄 끝이나 권한만 바뀌었을 수 있습니다)." });
      return;
    }
    const split = this.plugin.settings.layout === "split";
    for (const h of hunks) {
      // Hunk header: line range on each side and the nearest Markdown heading — not git's heading guess.
      const r = hunkRange(h);
      // The heading goes through the same anchor path as body lines — hidden anchors become a small mark.
      const parts: string[] = [];
      if (r.old) parts.push(`옛 ${r.old[0]}–${r.old[1]}`);
      if (r.new) parts.push(`새 ${r.new[0]}–${r.new[1]}`);
      const hunkEl = el.createDiv({ cls: "cr-hunk" });
      const range = parts.join(" · ");
      if (!h.title) hunkEl.appendText(range || "…");
      else {
        if (range) hunkEl.appendText(`${range} · `);
        this.appendAnchored(hunkEl, h.title);
      }
      const body = el.createDiv({ cls: split ? "cr-split" : "cr-inline" });
      for (const line of h.lines) {
        if (split) {
          const side = toSide(line);
          const left = body.createDiv({ cls: side.left === null ? "cr-cell cr-none" : "cr-cell" });
          this.lineNo(left, side.leftNo);
          this.renderSegments(left.createSpan({ cls: "cr-text" }), side.left ?? []);
          const right = body.createDiv({ cls: side.right === null ? "cr-cell cr-none" : "cr-cell" });
          this.lineNo(right, side.rightNo);
          this.renderSegments(right.createSpan({ cls: "cr-text" }), side.right ?? []);
        } else {
          const row = body.createDiv({ cls: "cr-line" });
          this.lineNo(row, line.oldNo);
          this.lineNo(row, line.newNo);
          this.renderSegments(row.createSpan({ cls: "cr-text" }), line.segments);
        }
      }
    }
  }

  /** A line-number cell — empty when the line is not on that side. Not selectable, so copying takes text only. */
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
