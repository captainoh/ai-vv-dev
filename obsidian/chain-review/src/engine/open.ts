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

// ---------- links in the rendered form (design DD-SK-18 · requirement SR-244) ----------

/** Where a link of the rendered form goes — decided from the address alone; nothing is read. */
export type LinkTarget =
  | { kind: "file"; rel: string; heading: string | null } // a text file in the same work folder (folder-relative)
  | { kind: "heading"; heading: string } // a heading of the same document
  | { kind: "url"; url: string } // http or https — the default browser
  | { kind: "refuse"; reason: "commit" | "scheme" | "outside" | "not_text" | "empty" };

/**
 * Sort one link of the rendered form (design DD-SK-18): `docRel` is the document's path in its work folder.
 * A relative path is taken from the document's folder and must stay inside the work folder and be a text file;
 * only http and https leave the screen; any other address form is refused. A commit's document opens nothing —
 * the file on disk may differ from that commit. Whether the file exists is left to the one that opens it.
 */
export function classifyLink(href: string, docRel: string, inCommit: boolean): LinkTarget {
  const h = href.trim();
  if (h === "") return { kind: "refuse", reason: "empty" };
  if (inCommit) return { kind: "refuse", reason: "commit" };
  if (/^https?:\/\//i.test(h)) return { kind: "url", url: h };
  if (/^[a-z][a-z0-9+.-]*:/i.test(h)) return { kind: "refuse", reason: "scheme" };
  const hash = h.indexOf("#");
  const rawPath = hash >= 0 ? h.slice(0, hash) : h;
  const frag = hash >= 0 ? decode(h.slice(hash + 1)) : null;
  if (rawPath === "") return frag ? { kind: "heading", heading: frag } : { kind: "refuse", reason: "empty" };
  let p = decode(rawPath).replace(/\\/g, "/");
  const fromRoot = p.startsWith("/");
  if (fromRoot) p = p.replace(/^\/+/, "");
  const joined = path.posix.normalize(fromRoot ? p : path.posix.join(path.posix.dirname(docRel.replace(/\\/g, "/")), p));
  if (joined === ".." || joined.startsWith("../") || path.posix.isAbsolute(joined) || /^[A-Za-z]:/.test(joined)) {
    return { kind: "refuse", reason: "outside" };
  }
  if (!OPENABLE.has(path.posix.extname(joined).toLowerCase())) return { kind: "refuse", reason: "not_text" };
  return { kind: "file", rel: joined, heading: frag };
}

function decode(s: string): string {
  try {
    return decodeURIComponent(s);
  } catch {
    return s;
  }
}
