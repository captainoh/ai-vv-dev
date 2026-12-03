// Bundle src/main.ts into main.js for Obsidian. main.js is a build result and stays out of git.
// Usage: node esbuild.config.mjs  (npm run build)
//
// The screen text (design DD-SK-15) is carried here: every scripts/messages/<lang>.json of this repository,
// keeping only the chain_review.* names, becomes the module "chain-review-messages".
// The plugin runs from a vault, so it cannot read the repository's catalog at run time.
import esbuild from "esbuild";
import { builtinModules } from "node:module";
import { readdirSync, readFileSync } from "node:fs";
import * as path from "node:path";
import { fileURLToPath } from "node:url";
import { ownNames } from "./src/engine/i18n.ts";
import { STAGE_NAME, wordsOf } from "./src/engine/progress.ts";

const HERE = path.dirname(fileURLToPath(import.meta.url));
const CATALOG_DIR = path.resolve(HERE, "..", "..", "scripts", "messages");
// The structure-word table (design DD-SK-16): the stage-section heading words, from every language file.
const VOCAB_DIR = path.resolve(HERE, "..", "..", "scripts", "struct_vocab");

/** Stage heading words of every language in the structure-word table — no per-language line. */
function stageWords() {
  const words = new Set();
  for (const file of readdirSync(VOCAB_DIR)) {
    if (!file.endsWith(".json")) continue;
    for (const w of wordsOf(JSON.parse(readFileSync(path.join(VOCAB_DIR, file), "utf8"))[STAGE_NAME])) words.add(w);
  }
  return [...words].sort();
}

/** Every language file in the catalog folder — the file name is the language. No per-language line. */
function carriedBooks() {
  const books = {};
  for (const file of readdirSync(CATALOG_DIR)) {
    if (!file.endsWith(".json")) continue;
    const all = JSON.parse(readFileSync(path.join(CATALOG_DIR, file), "utf8"));
    books[file.slice(0, -".json".length)] = ownNames(all);
  }
  return books;
}

const messages = {
  name: "chain-review-messages",
  setup(build) {
    build.onResolve({ filter: /^chain-review-messages$/ }, (args) => ({ path: args.path, namespace: "chain-review-messages" }));
    build.onLoad({ filter: /.*/, namespace: "chain-review-messages" }, () => ({
      contents: JSON.stringify({ books: carriedBooks(), stageWords: stageWords() }),
      loader: "json",
      watchDirs: [CATALOG_DIR, VOCAB_DIR],
    }));
  },
};

await esbuild.build({
  entryPoints: ["src/main.ts"],
  bundle: true,
  format: "cjs",
  platform: "node",
  target: "es2022",
  outfile: "main.js",
  // CodeMirror is Obsidian's: the editor of the change view (design DD-SK-21) takes the one Obsidian gives plugins.
  external: ["obsidian", "electron", "@codemirror/*", ...builtinModules, ...builtinModules.map((m) => `node:${m}`)],
  plugins: [messages],
  logLevel: "info",
  sourcemap: false,
  treeShaking: true,
});
