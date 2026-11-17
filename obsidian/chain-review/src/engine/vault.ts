// Where a file lives inside an Obsidian vault, and the VSCode link for a file (design [DD-SK-13]<!--r437301324414-->).
// A vault often reaches repository documents through symlinks (or Windows junctions); comparing path
// text alone misses them. This file must not import "obsidian" — it is tested with `node --test`.

import { lstat, readdir, realpath } from "node:fs/promises";
import * as path from "node:path";

export interface VaultLink {
  /** Real (resolved) folder on disk. */
  real: string;
  /** The same folder as a vault-relative path with forward slashes ("" for the vault itself). */
  vaultRel: string;
}

function norm(p: string): string {
  const s = path.resolve(p).replace(/\\/g, "/").replace(/\/+$/, "");
  return process.platform === "win32" ? s.toLowerCase() : s;
}

/**
 * The vault itself and every symlinked folder at its top level or one level down, resolved.
 * Dot folders (.obsidian, .git, …) are skipped. Longest real paths come first so the deepest link wins.
 */
export async function buildVaultMap(vaultBase: string): Promise<VaultLink[]> {
  const links: VaultLink[] = [{ real: await realpath(vaultBase), vaultRel: "" }];
  const visit = async (dirAbs: string, dirRel: string, depth: number) => {
    let names: string[];
    try {
      names = await readdir(dirAbs);
    } catch {
      return;
    }
    for (const name of names) {
      if (name.startsWith(".")) continue;
      const abs = path.join(dirAbs, name);
      const rel = dirRel === "" ? name : `${dirRel}/${name}`;
      try {
        const st = await lstat(abs);
        if (st.isSymbolicLink()) {
          links.push({ real: await realpath(abs), vaultRel: rel });
        } else if (st.isDirectory() && depth < 1) {
          await visit(abs, rel, depth + 1);
        }
      } catch {
        // a broken link or unreadable entry — skip it
      }
    }
  };
  await visit(vaultBase, "", 0);
  links.sort((a, b) => norm(b.real).length - norm(a.real).length);
  return links;
}

/**
 * The vault-relative path of a file, or null when no vault folder reaches the same real file.
 * Resolves the file first, so a path through any link maps to the same place.
 */
export async function vaultPathFor(map: readonly VaultLink[], fileAbs: string): Promise<string | null> {
  let real: string;
  try {
    real = await realpath(fileAbs);
  } catch {
    return null;
  }
  const r = norm(real);
  for (const link of map) {
    const base = norm(link.real);
    if (r === base || r.startsWith(base + "/")) {
      const rest = path.resolve(real).replace(/\\/g, "/").slice(path.resolve(link.real).replace(/\\/g, "/").replace(/\/+$/, "").length).replace(/^\//, "");
      return link.vaultRel === "" ? rest : rest === "" ? link.vaultRel : `${link.vaultRel}/${rest}`;
    }
  }
  return null;
}

/** `vscode://file/<path>` for an absolute path — each segment encoded, a drive letter kept as is. */
export function vscodeUrl(fileAbs: string): string {
  const segs = path.resolve(fileAbs).replace(/\\/g, "/").split("/");
  const enc = segs.map((s, i) => (i === 0 && /^[A-Za-z]:$/.test(s) ? s : encodeURIComponent(s)));
  const joined = enc.join("/");
  return `vscode://file/${joined.startsWith("/") ? joined.slice(1) : joined}`;
}
