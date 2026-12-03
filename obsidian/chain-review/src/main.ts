// Chain Review — Obsidian plugin entry (design [DD-SK-13]<!--r437301324414-->).
// A person sees chain-document changes across many work folders in one window, word by word.
// The plugin only reads: no git writes, no network, no AI calls.

import { App, FileSystemAdapter, Notice, Plugin, PluginSettingTab, Setting } from "obsidian";
import * as obsidianApi from "obsidian";
import carried from "chain-review-messages";

const books = carried.books;
import type { WorkspaceLeaf } from "obsidian";
import { existsSync, readdirSync, statSync } from "node:fs";
import * as path from "node:path";
import { ChainReviewView, VIEW_TYPE } from "./view.ts";
import { buildVaultMap, vaultPathFor, vscodeUrl } from "./engine/vault.ts";
import type { VaultLink } from "./engine/vault.ts";
import { afterVSCodeFailure, isOpenable } from "./engine/open.ts";
import { asLayout, viewChoices } from "./engine/layout.ts";
import type { Layout } from "./engine/layout.ts";
import { DEFAULT_LANGUAGE, pickLanguage, say, sayMsg } from "./engine/i18n.ts";
import type { Book, Msg } from "./engine/i18n.ts";

export type { Layout } from "./engine/layout.ts";

export type RightTab = "changes" | "progress" | "queue";

export interface ChainReviewSettings {
  /** Repository folders, one absolute path each. Empty → every git repository right under the vault. */
  repos: string[];
  /** Show every changed file, not only chain documents. */
  showAll: boolean;
  layout: Layout;
  /** «Whole file» on or off — kept apart from the layout (design DD-SK-13). */
  wholeFile: boolean;
  /** The rendered form on or off (design DD-SK-18) — off at first, so the raw view is what a view opens with. */
  rendered: boolean;
  /** Re-read without «refresh» when watched places change (design DD-SK-17) — on at first. */
  autoRefresh: boolean;
  /** Tree width in pixels, set by dragging the border. Null → the stylesheet's default. */
  treeWidth: number | null;
  /** Height of the history pane under the tree, set by dragging the border. Null → the stylesheet's default. */
  historyHeight: number | null;
  /** The heading list's width beside the rendered form and the queue tab, set by dragging its border — one value for both (design DD-SK-13). Null → the default. */
  tocWidth: number | null;
  /** The source box's width beside the change view, set by dragging its border (design DD-SK-21). Null → the default. */
  editWidth: number | null;
  /** The old column's share in the side-by-side view, set by dragging its border — one for every document. Null → half and half. */
  splitRatio: number | null;
  /** The right pane's tab — change view or progress view (design DD-SK-13), kept across openings. */
  rightTab: RightTab;
  /** Display language (design DD-SK-15) — a catalog file name such as "en". Empty → follow the editor's UI language. */
  displayLanguage: string;
}

const DEFAULTS: ChainReviewSettings = { repos: [], showAll: false, layout: "inline", wholeFile: false, rendered: false, autoRefresh: true, treeWidth: null, historyHeight: null, splitRatio: null, tocWidth: null, editWidth: null, rightTab: "changes", displayLanguage: "" };

export default class ChainReviewPlugin extends Plugin {
  settings: ChainReviewSettings = { ...DEFAULTS };
  /** The chosen language and its catalog — every screen word comes from here by name. */
  language = DEFAULT_LANGUAGE;
  book: Book = {};

  async onload(): Promise<void> {
    await this.loadSettings();
    this.applyLanguage();
    this.registerView(VIEW_TYPE, (leaf) => new ChainReviewView(leaf, this));
    this.addRibbonIcon("git-compare", "Chain Review", () => void this.openView("tab"));
    this.addCommand({ id: "open", name: this.t("chain_review.command_open"), callback: () => void this.openView("tab") });
    this.addCommand({ id: "open-window", name: this.t("chain_review.command_open_window"), callback: () => void this.openView("window") });
    this.addSettingTab(new ChainReviewSettingTab(this.app, this));
  }

  async loadSettings(): Promise<void> {
    const data = (await this.loadData()) as Partial<ChainReviewSettings> | null;
    this.settings = { ...DEFAULTS, ...(data ?? {}) };
    if (!Array.isArray(this.settings.repos)) this.settings.repos = [];
    if (typeof this.settings.displayLanguage !== "string") this.settings.displayLanguage = "";
    if (typeof this.settings.treeWidth !== "number" || !Number.isFinite(this.settings.treeWidth)) this.settings.treeWidth = null;
    if (typeof this.settings.historyHeight !== "number" || !Number.isFinite(this.settings.historyHeight)) this.settings.historyHeight = null;
    if (typeof this.settings.splitRatio !== "number" || !Number.isFinite(this.settings.splitRatio)) this.settings.splitRatio = null;
    if (typeof this.settings.tocWidth !== "number" || !Number.isFinite(this.settings.tocWidth)) this.settings.tocWidth = null;
    if (typeof this.settings.editWidth !== "number" || !Number.isFinite(this.settings.editWidth)) this.settings.editWidth = null;
    const view = viewChoices(this.settings.layout, this.settings.wholeFile);
    this.settings.layout = view.layout;
    this.settings.wholeFile = view.wholeFile;
    if (typeof this.settings.autoRefresh !== "boolean") this.settings.autoRefresh = true;
    this.settings.rendered = this.settings.rendered === true;
    if (this.settings.rightTab !== "progress" && this.settings.rightTab !== "queue") this.settings.rightTab = "changes";
  }

  async saveSettings(): Promise<void> {
    await this.saveData(this.settings);
  }

  /**
   * Choose the display language (design DD-SK-15): the plugin setting → the editor's UI language → Korean,
   * passing over a language with no carried catalog.
   */
  applyLanguage(): void {
    this.language = pickLanguage(books, this.settings.displayLanguage, editorLanguage());
    this.book = books[this.language] ?? {};
  }

  /** A screen word by catalog name; a name with no sentence comes out as the name itself. */
  t(name: string, args?: Record<string, string | number>): string {
    return say(this.book, name, args);
  }

  /** Put an engine message (a name plus slot values) into words. */
  say(msg: Msg): string {
    return sayMsg(this.book, msg);
  }

  /** Redraw open review views in the newly chosen language. Command names follow on the next plugin load. */
  relabelViews(): void {
    for (const leaf of this.app.workspace.getLeavesOfType(VIEW_TYPE)) {
      if (leaf.view instanceof ChainReviewView) leaf.view.rebuild();
    }
  }

  /**
   * Heading words that name a progress document's stage section, in every language of the structure-word
   * table the build carried (design DD-SK-16) — the repository's document-language setting is not read.
   */
  stageWords(): string[] {
    return carried.stageWords;
  }

  /** Languages with a carried catalog — the setting offers these. */
  languages(): string[] {
    return Object.keys(books).sort();
  }

  /**
   * Open the review (design DD-SK-13 — the same in the main window and pop-outs):
   * reuse a Chain Review leaf already in that place (main area for «tab», a pop-out for «window»),
   * load it if Obsidian left it deferred, and bring it to the front with focus.
   * A deferred leaf that is never loaded stays an empty shell — clicking it opened a new empty tab (2026-11-17).
   */
  async openView(where: "tab" | "window"): Promise<void> {
    const ws = this.app.workspace;
    const inMain = (l: WorkspaceLeaf) => l.getRoot() === ws.rootSplit;
    const existing = ws.getLeavesOfType(VIEW_TYPE);
    const leaf = (where === "window" ? existing.find((l) => !inMain(l)) : existing.find(inMain)) ?? ws.getLeaf(where);
    await leaf.setViewState({ type: VIEW_TYPE, active: true });
    await ws.revealLeaf(leaf);
    if (typeof leaf.loadIfDeferred === "function") await leaf.loadIfDeferred(); // 1.7.2 and later
    ws.setActiveLeaf(leaf, { focus: true });
  }

  /** The vault folder on disk, or null on a non-desktop adapter. */
  vaultBase(): string | null {
    const ad = this.app.vault.adapter;
    return ad instanceof FileSystemAdapter ? ad.getBasePath() : null;
  }

  /** Repositories to read: the settings, or the git repositories right under the vault. */
  repoList(): string[] {
    const listed = this.settings.repos.map((r) => r.trim()).filter((r) => r !== "");
    if (listed.length > 0) return listed;
    const base = this.vaultBase();
    if (!base) return [];
    const found: string[] = [];
    for (const name of readdirSync(base)) {
      if (name.startsWith(".")) continue;
      const dir = path.join(base, name);
      try {
        const dotGit = path.join(dir, ".git");
        if (statSync(dir).isDirectory() && existsSync(dotGit) && statSync(dotGit).isDirectory()) found.push(dir);
      } catch {
        // unreadable entry — skip
      }
    }
    return found.sort();
  }

  /** The vault's symlink map — built once per refresh of the view. */
  vaultMap: VaultLink[] | null = null;

  async refreshVaultMap(): Promise<void> {
    const base = this.vaultBase();
    this.vaultMap = base ? await buildVaultMap(base) : [];
  }

  /** The vault-relative path that reaches the same file, or null (design DD-SK-13 «문서 열기»). */
  async vaultPathOf(abs: string): Promise<string | null> {
    if (!this.vaultMap) await this.refreshVaultMap();
    return vaultPathFor(this.vaultMap ?? [], abs);
  }

  private electron(): { shell: { openPath: (p: string) => Promise<string>; openExternal: (u: string) => Promise<void> } } {
    return (window as unknown as { require: (m: string) => ReturnType<ChainReviewPlugin["electron"]> }).require("electron");
  }

  /** Open in Obsidian — only when a vault path reaches the same file. Returns false when none does. */
  async openInObsidian(abs: string): Promise<boolean> {
    const rel = await this.vaultPathOf(abs);
    if (rel === null) return false;
    await this.app.workspace.openLinkText(rel, "", true);
    return true;
  }

  /**
   * Open in VSCode — a vscode:// link handed to the OS; the plugin starts no process itself.
   * If that fails, the OS default app is used only when Obsidian cannot open the file either (design DD-SK-13).
   */
  async openInVSCode(abs: string): Promise<void> {
    try {
      await this.electron().shell.openExternal(vscodeUrl(abs));
    } catch {
      const next = afterVSCodeFailure(await this.vaultPathOf(abs), abs);
      if (next === "point-to-obsidian") new Notice(this.t("chain_review.notice_vscode_failed"));
      else await this.openWithDefault(abs); // last path — text files only (refuses the rest itself)
    }
  }

  /** The OS default app — the last path, text files only (a script would run). */
  async openWithDefault(abs: string): Promise<void> {
    if (!isOpenable(abs)) {
      new Notice(this.t("chain_review.notice_not_text", { path: abs }));
      return;
    }
    const err = await this.electron().shell.openPath(abs);
    if (err) new Notice(this.t("chain_review.notice_open_failed", { error: err }));
  }
}

/**
 * The editor's UI language. getLanguage() where Obsidian has it; older builds keep it in localStorage
 * ("language", absent for English). Null when neither can be read.
 */
function editorLanguage(): string | null {
  try {
    const fromApi = (obsidianApi as { getLanguage?: () => string }).getLanguage?.();
    if (fromApi) return fromApi;
    return window.localStorage.getItem("language") || "en";
  } catch {
    return null;
  }
}

class ChainReviewSettingTab extends PluginSettingTab {
  plugin: ChainReviewPlugin;

  constructor(app: App, plugin: ChainReviewPlugin) {
    super(app, plugin);
    this.plugin = plugin;
  }

  display(): void {
    const { containerEl } = this;
    containerEl.empty();
    new Setting(containerEl)
      .setName(this.plugin.t("chain_review.setting_language"))
      .setDesc(this.plugin.t("chain_review.setting_language_desc"))
      .addDropdown((d) => {
        d.addOption("", this.plugin.t("chain_review.language_follow_editor"));
        for (const lang of this.plugin.languages()) d.addOption(lang, lang);
        d.setValue(this.plugin.settings.displayLanguage).onChange(async (v) => {
          this.plugin.settings.displayLanguage = v;
          await this.plugin.saveSettings();
          this.plugin.applyLanguage();
          this.plugin.relabelViews();
          this.display();
        });
      });
    new Setting(containerEl)
      .setName(this.plugin.t("chain_review.setting_repos"))
      .setDesc(this.plugin.t("chain_review.setting_repos_desc"))
      .addTextArea((ta) => {
        ta.setValue(this.plugin.settings.repos.join("\n")).onChange(async (v) => {
          this.plugin.settings.repos = v.split(/\r?\n/).map((s) => s.trim()).filter((s) => s !== "");
          await this.plugin.saveSettings();
        });
        ta.inputEl.rows = 5;
      });
    new Setting(containerEl)
      .setName(this.plugin.t("chain_review.setting_show_all"))
      .setDesc(this.plugin.t("chain_review.setting_show_all_desc"))
      .addToggle((t) =>
        t.setValue(this.plugin.settings.showAll).onChange(async (v) => {
          this.plugin.settings.showAll = v;
          await this.plugin.saveSettings();
        }),
      );
    new Setting(containerEl)
      .setName(this.plugin.t("chain_review.setting_layout"))
      .addDropdown((d) =>
        d
          .addOption("inline", this.plugin.t("chain_review.layout_inline"))
          .addOption("split", this.plugin.t("chain_review.layout_split"))
          .setValue(this.plugin.settings.layout)
          .onChange(async (v) => {
            this.plugin.settings.layout = asLayout(v);
            await this.plugin.saveSettings();
          }),
      );
    new Setting(containerEl)
      .setName(this.plugin.t("chain_review.setting_auto_refresh"))
      .setDesc(this.plugin.t("chain_review.setting_auto_refresh_desc"))
      .addToggle((t) =>
        t.setValue(this.plugin.settings.autoRefresh).onChange(async (v) => {
          this.plugin.settings.autoRefresh = v;
          await this.plugin.saveSettings();
          for (const leaf of this.plugin.app.workspace.getLeavesOfType(VIEW_TYPE)) {
            if (leaf.view instanceof ChainReviewView) void leaf.view.armWatching();
          }
        }),
      );
    new Setting(containerEl)
      .setName(this.plugin.t("chain_review.setting_whole_file"))
      .setDesc(this.plugin.t("chain_review.setting_whole_file_desc"))
      .addToggle((t) =>
        t.setValue(this.plugin.settings.wholeFile).onChange(async (v) => {
          this.plugin.settings.wholeFile = v;
          await this.plugin.saveSettings();
        }),
      );
  }
}
