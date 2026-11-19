// Chain Review — Obsidian plugin entry (design [DD-SK-13]<!--r437301324414-->).
// A person sees chain-document changes across many work folders in one window, word by word.
// The plugin only reads: no git writes, no network, no AI calls.

import { App, FileSystemAdapter, Notice, Plugin, PluginSettingTab, Setting } from "obsidian";
import type { WorkspaceLeaf } from "obsidian";
import { existsSync, readdirSync, statSync } from "node:fs";
import * as path from "node:path";
import { ChainReviewView, VIEW_TYPE } from "./view.ts";
import { buildVaultMap, vaultPathFor, vscodeUrl } from "./engine/vault.ts";
import type { VaultLink } from "./engine/vault.ts";
import { afterVSCodeFailure, isOpenable } from "./engine/open.ts";

export type Layout = "inline" | "split";

export interface ChainReviewSettings {
  /** Repository folders, one absolute path each. Empty → every git repository right under the vault. */
  repos: string[];
  /** Show every changed file, not only chain documents. */
  showAll: boolean;
  layout: Layout;
  /** Tree width in pixels, set by dragging the border. Null → the stylesheet's default. */
  treeWidth: number | null;
}

const DEFAULTS: ChainReviewSettings = { repos: [], showAll: false, layout: "inline", treeWidth: null };

export default class ChainReviewPlugin extends Plugin {
  settings: ChainReviewSettings = { ...DEFAULTS };

  async onload(): Promise<void> {
    await this.loadSettings();
    this.registerView(VIEW_TYPE, (leaf) => new ChainReviewView(leaf, this));
    this.addRibbonIcon("git-compare", "Chain Review", () => void this.openView("tab"));
    this.addCommand({ id: "open", name: "검토 화면 열기", callback: () => void this.openView("tab") });
    this.addCommand({ id: "open-window", name: "검토 화면을 새 창으로", callback: () => void this.openView("window") });
    this.addSettingTab(new ChainReviewSettingTab(this.app, this));
  }

  async loadSettings(): Promise<void> {
    const data = (await this.loadData()) as Partial<ChainReviewSettings> | null;
    this.settings = { ...DEFAULTS, ...(data ?? {}) };
    if (!Array.isArray(this.settings.repos)) this.settings.repos = [];
    if (typeof this.settings.treeWidth !== "number" || !Number.isFinite(this.settings.treeWidth)) this.settings.treeWidth = null;
  }

  async saveSettings(): Promise<void> {
    await this.saveData(this.settings);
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
      if (next === "point-to-obsidian") new Notice("VSCode 로 열지 못했습니다 — «Obsidian» 단추로 열 수 있습니다");
      else await this.openWithDefault(abs); // last path — text files only (refuses the rest itself)
    }
  }

  /** The OS default app — the last path, text files only (a script would run). */
  async openWithDefault(abs: string): Promise<void> {
    if (!isOpenable(abs)) {
      new Notice(`글 파일이 아니라 열지 않습니다: ${abs}`);
      return;
    }
    const err = await this.electron().shell.openPath(abs);
    if (err) new Notice(`열지 못했습니다: ${err}`);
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
      .setName("저장소")
      .setDesc("한 줄에 저장소 폴더 하나(절대경로). 비워 두면 보관함 바로 아래의 git 저장소를 읽습니다. 떼어 낸 작업 폴더는 git 이 알려 주므로 적지 않습니다.")
      .addTextArea((ta) => {
        ta.setValue(this.plugin.settings.repos.join("\n")).onChange(async (v) => {
          this.plugin.settings.repos = v.split(/\r?\n/).map((s) => s.trim()).filter((s) => s !== "");
          await this.plugin.saveSettings();
        });
        ta.inputEl.rows = 5;
      });
    new Setting(containerEl)
      .setName("모든 바뀐 파일 보기")
      .setDesc("끄면 사슬 문서(운용 · 요구 · 설계 · 시험과 그 변경이력, 추적 표)만 보입니다.")
      .addToggle((t) =>
        t.setValue(this.plugin.settings.showAll).onChange(async (v) => {
          this.plugin.settings.showAll = v;
          await this.plugin.saveSettings();
        }),
      );
    new Setting(containerEl)
      .setName("diff 보기")
      .addDropdown((d) =>
        d
          .addOption("inline", "한 줄로")
          .addOption("split", "좌우 나란히")
          .setValue(this.plugin.settings.layout)
          .onChange(async (v) => {
            this.plugin.settings.layout = v === "split" ? "split" : "inline";
            await this.plugin.saveSettings();
          }),
      );
  }
}
