// Bundle src/main.ts into main.js for Obsidian. main.js is a build result and stays out of git.
// Usage: node esbuild.config.mjs  (npm run build)
import esbuild from "esbuild";
import { builtinModules } from "node:module";

await esbuild.build({
  entryPoints: ["src/main.ts"],
  bundle: true,
  format: "cjs",
  platform: "node",
  target: "es2022",
  outfile: "main.js",
  external: ["obsidian", "electron", ...builtinModules, ...builtinModules.map((m) => `node:${m}`)],
  logLevel: "info",
  sourcemap: false,
  treeShaking: true,
});
