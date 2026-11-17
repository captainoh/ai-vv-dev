// Read-only git calls for the chain review engine (design [DD-SK-13]<!--r437301324414-->).
// No shell, an allowlist of read subcommands, optional locks off, no external diff or textconv.
// This file must not import "obsidian" — the engine is tested with `node --test` without a build.

import { execFile } from "node:child_process";

/** Read-only git subcommands the engine may call. Writing commands have no path here. */
export const ALLOWED_SUBCOMMANDS: ReadonlySet<string> = new Set([
  "worktree",
  "rev-parse",
  "merge-base",
  "diff-index", // plumbing: never refreshes or writes the index (porcelain `diff` does — 2026-11-17 probe)
  "diff-tree",
  "ls-files",
  "show",
  "log",
  "symbolic-ref",
]);

/** Subcommands that can run a diff driver — they always get --no-ext-diff --no-textconv. */
const DIFF_LIKE: ReadonlySet<string> = new Set(["diff-index", "diff-tree", "show", "log"]);

/** `worktree` is allowed only for `list` — `add` / `remove` / `prune` write. */
const WORKTREE_READ = new Set(["list"]);

export class GitRefused extends Error {}

export class GitFailed extends Error {
  code: number | null;
  stderr: string;
  constructor(message: string, code: number | null, stderr: string) {
    super(message);
    this.code = code;
    this.stderr = stderr;
  }
}

/** The fixed argument head every call gets — config overrides before the subcommand. */
export function baseArgs(): string[] {
  return [
    "-c", "core.quotepath=false",
    "-c", "core.fsmonitor=false", // a configured fsmonitor is a program — do not run it
    "-c", "color.ui=false",
  ];
}

/** Build the argv for one call, or throw GitRefused. Exported so the tests can check the guard. */
export function buildArgs(sub: string, args: readonly string[]): string[] {
  if (!ALLOWED_SUBCOMMANDS.has(sub)) {
    throw new GitRefused(`git ${sub}: not a read subcommand on the allowlist`);
  }
  if (sub === "worktree" && !WORKTREE_READ.has(args[0] ?? "")) {
    throw new GitRefused(`git worktree ${args[0] ?? ""}: only "worktree list" is allowed`);
  }
  if (args.some((a) => a === "--output" || a.startsWith("--output="))) {
    throw new GitRefused("--output writes a file");
  }
  const extra = DIFF_LIKE.has(sub) ? ["--no-ext-diff", "--no-textconv"] : [];
  return [...baseArgs(), sub, ...extra, ...args];
}

/** Environment for every call — optional locks off so reads never take index.lock. */
export function gitEnv(): Record<string, string | undefined> {
  return {
    ...process.env,
    GIT_OPTIONAL_LOCKS: "0",
    GIT_TERMINAL_PROMPT: "0",
    GIT_PAGER: "cat",
    PAGER: "cat",
  };
}

export interface GitOptions {
  /** Treat these exit codes as success (for example `rev-parse --verify --quiet` → 1). */
  okCodes?: readonly number[];
}

/** Run one read-only git call in `cwd` and return stdout. */
export function git(cwd: string, sub: string, args: readonly string[], opts: GitOptions = {}): Promise<string> {
  const argv = buildArgs(sub, args);
  return new Promise((resolve, reject) => {
    execFile(
      "git",
      argv,
      {
        cwd,
        env: gitEnv(),
        encoding: "utf8",
        maxBuffer: 64 * 1024 * 1024,
        windowsHide: true,
        shell: false,
      },
      (err, stdout, stderr) => {
        if (!err) {
          resolve(stdout);
          return;
        }
        const code = typeof (err as { code?: unknown }).code === "number" ? (err as { code: number }).code : null;
        if (code !== null && (opts.okCodes ?? []).includes(code)) {
          resolve(stdout);
          return;
        }
        reject(new GitFailed(`git ${sub} failed in ${cwd}: ${String(stderr).trim()}`, code, String(stderr)));
      },
    );
  });
}
