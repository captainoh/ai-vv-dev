// Which way to open a document after the person's chosen path failed (design [DD-SK-13]<!--r437301324414--> «문서 열기»).
// The OS default app is the last path: only when neither Obsidian nor VSCode can open the file, and only for text files.
// This file must not import "obsidian" — it is tested with `node --test`.

import * as path from "node:path";

/** Extensions the OS default app may open — never anything that could run. */
export const OPENABLE: ReadonlySet<string> = new Set([".md", ".txt", ".yaml", ".yml", ".json", ".csv"]);

/** True when the OS default app may open this file (a text file — a script would run). */
export function isOpenable(fileAbs: string): boolean {
  return OPENABLE.has(path.extname(fileAbs).toLowerCase());
}

/** What to do after the VSCode path failed. */
export type AfterVSCode =
  | "point-to-obsidian" // Obsidian can still open it — tell the person, do not open another app
  | "default" // neither path works — the OS default app, a text file
  | "refuse"; // neither path works and the file could run — tell the person, open nothing

/**
 * The VSCode path failed. `vaultRel` is the vault path that reaches the same file, or null.
 * Obsidian is not opened in VSCode's place — the person chose VSCode; we only say the other button works.
 */
export function afterVSCodeFailure(vaultRel: string | null, fileAbs: string): AfterVSCode {
  if (vaultRel !== null) return "point-to-obsidian";
  return isOpenable(fileAbs) ? "default" : "refuse";
}
