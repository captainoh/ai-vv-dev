// Re-reading without «refresh» (design [DD-SK-17]<!--r453156745323-->): watch the places the review reads,
// gather bursts of change notices into one re-read, never overlap re-reads, and only ever read.
// No obsidian import: the engine tests run with node.

import { watch } from "node:fs";
import type { FSWatcher } from "node:fs";
import * as path from "node:path";
import { git } from "./git.ts";

/** Quiet time after the last notice before re-reading, in ms (design DD-SK-17 — a named constant). */
export const QUIET_MS = 1000;
/** Longest wait from the first notice of a burst — re-read once even if notices never stop, in ms. */
export const LONGEST_WAIT_MS = 10000;

/** Timers the gatherer uses — the tests hand in a fake clock. */
export interface Timers {
  set(fn: () => void, ms: number): unknown;
  clear(handle: unknown): void;
}

const realTimers: Timers = {
  set: (fn, ms) => setTimeout(fn, ms),
  clear: (h) => clearTimeout(h as ReturnType<typeof setTimeout>),
};

/**
 * Gathers change notices into one re-read: after `quietMs` without a notice, or `longestMs` after the first
 * notice of a burst, whichever comes first. A notice during a re-read is kept as one «once more» and re-read
 * after it ends — re-reads never overlap.
 */
export class Gatherer {
  private run: () => Promise<void>;
  private quietMs: number;
  private longestMs: number;
  private timers: Timers;
  private quiet: unknown = null;
  private longest: unknown = null;
  private running = false;
  private onceMore = false;
  private stopped = false;

  constructor(run: () => Promise<void>, quietMs = QUIET_MS, longestMs = LONGEST_WAIT_MS, timers: Timers = realTimers) {
    this.run = run;
    this.quietMs = quietMs;
    this.longestMs = longestMs;
    this.timers = timers;
  }

  /** A change notice. */
  poke(): void {
    if (this.stopped) return;
    if (this.running) {
      this.onceMore = true;
      return;
    }
    if (this.quiet !== null) this.timers.clear(this.quiet);
    this.quiet = this.timers.set(() => void this.fire(), this.quietMs);
    if (this.longest === null) this.longest = this.timers.set(() => void this.fire(), this.longestMs);
  }

  private clearTimers(): void {
    if (this.quiet !== null) this.timers.clear(this.quiet);
    if (this.longest !== null) this.timers.clear(this.longest);
    this.quiet = null;
    this.longest = null;
  }

  private async fire(): Promise<void> {
    this.clearTimers();
    if (this.running || this.stopped) return;
    this.running = true;
    try {
      await this.run();
    } catch {
      // the re-read shows its own failure; the gatherer keeps going
    } finally {
      this.running = false;
    }
    if (this.onceMore) {
      this.onceMore = false;
      this.poke();
    }
  }

  /** Stop for good — pending timers are dropped and later notices ignored. */
  stop(): void {
    this.stopped = true;
    this.onceMore = false;
    this.clearTimers();
  }
}

/** In the git folder only the records of branches and HEAD bring a re-read (commits, branch switches). */
export function isGitRecord(relInGitDir: string): boolean {
  const p = relInGitDir.replace(/\\/g, "/");
  return (
    p === "HEAD" ||
    p === "packed-refs" ||
    p.startsWith("refs/") ||
    /^worktrees\/[^/]+\/HEAD$/.test(p)
  );
}

/** Parse `git ls-files --others --ignored --exclude-standard --directory -z` into ignored paths (folders end with /). */
export function parseIgnored(out: string): string[] {
  return out.split("\0").filter((p) => p !== "");
}

/** Whether a changed path inside a work folder is ignored by git (an ignored file or under an ignored folder). */
export function isIgnored(rel: string, ignored: readonly string[]): boolean {
  const p = rel.replace(/\\/g, "/");
  return ignored.some((ig) => (ig.endsWith("/") ? p === ig.slice(0, -1) || p.startsWith(ig) : p === ig));
}

/** One place watched: a work folder, or a git common folder outside every work folder. */
export interface WatchPlace {
  dir: string; // absolute
  kind: "worktree" | "gitdir";
  /** For a work folder: its own git folder name inside it (".git" for the original folder). */
  ignored: string[];
}

/** The places to watch for a set of work folders: each folder, plus the common git folder when it lies outside. */
export async function watchPlaces(worktrees: readonly string[]): Promise<WatchPlace[]> {
  const places: WatchPlace[] = [];
  const seen = new Set<string>();
  const norm = (p: string) => path.resolve(p).replace(/\\/g, "/").toLowerCase();
  for (const wt of worktrees) {
    const ignored = parseIgnored(
      await git(wt, "ls-files", ["--others", "--ignored", "--exclude-standard", "--directory", "-z"]).catch(() => ""),
    );
    places.push({ dir: path.resolve(wt), kind: "worktree", ignored });
    seen.add(norm(wt));
  }
  for (const wt of worktrees) {
    const common = (await git(wt, "rev-parse", ["--git-common-dir"]).catch(() => "")).trim();
    if (!common) continue;
    const abs = path.resolve(wt, common);
    const inside = [...seen].some((w) => norm(abs).startsWith(w + "/"));
    if (!inside && !seen.has(norm(abs))) {
      places.push({ dir: abs, kind: "gitdir", ignored: [] });
      seen.add(norm(abs));
    }
  }
  return places;
}

/** Whether a notice for `rel` (relative to the watched place) should bring a re-read. */
export function noticeCounts(place: WatchPlace, rel: string | null): boolean {
  if (rel === null) return true; // the OS did not say which file — re-read to be safe
  const p = rel.replace(/\\/g, "/");
  if (place.kind === "gitdir") return isGitRecord(p);
  if (p === ".git" || p.startsWith(".git/")) return isGitRecord(p.slice(".git/".length));
  return !isIgnored(p, place.ignored);
}

/**
 * Watch the places (folders and their subfolders) and poke on every notice that counts.
 * A place that cannot be watched is reported through `onFail` once; the others keep going.
 * The returned function releases every watcher.
 */
export function startWatching(places: readonly WatchPlace[], poke: () => void, onFail: (dir: string, why: string) => void): () => void {
  const watchers: FSWatcher[] = [];
  for (const place of places) {
    try {
      const w = watch(place.dir, { recursive: true, persistent: false }, (_ev, name) => {
        if (noticeCounts(place, name === null ? null : String(name))) poke();
      });
      w.on("error", (e) => onFail(place.dir, String((e as Error)?.message ?? e)));
      watchers.push(w);
    } catch (e) {
      onFail(place.dir, String((e as Error)?.message ?? e));
    }
  }
  return () => {
    for (const w of watchers.splice(0)) w.close();
  };
}

/** Something that runs intervals — a window (the main one or a pop-out). */
export interface IntervalHost {
  setInterval(fn: () => void, ms: number): number;
  clearInterval(id: number): void;
}

/**
 * An interval that remembers the window it was started on and is cleared there. A leaf can move to a pop-out
 * between start and stop; clearing on the leaf's window of the moment then misses it and the timer runs on
 * (2026-11-25 hand check: «읽는 중 5/4 · …초» kept counting after the read had ended).
 */
export class OwnedInterval {
  private host: IntervalHost | null = null;
  private id: number | null = null;

  start(host: IntervalHost, fn: () => void, ms: number): void {
    this.stop();
    this.host = host;
    this.id = host.setInterval(fn, ms);
  }

  stop(): void {
    if (this.host && this.id !== null) this.host.clearInterval(this.id);
    this.host = null;
    this.id = null;
  }

  get running(): boolean {
    return this.id !== null;
  }
}
