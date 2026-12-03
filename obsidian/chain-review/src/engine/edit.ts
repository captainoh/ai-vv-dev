// Editing an uncommitted document from the review screen (design DD-SK-21 · requirement SR-250).
// The one place the plugin writes a file: the listed uncommitted Markdown file the person chose, and nothing else.
// No git is called here — the write is a plain file write, so no lock file appears in the work folder.
// Like the rest of the engine this module does not import `obsidian`; Node's built-in test runner covers it.

import { readFile, writeFile } from "node:fs/promises";

import { PathRefused, type FileChange, type Lane, type Review } from "./collect.ts";

/**
 * What the source box last took from disk: the raw file as read, and the line-end and BOM form to write back.
 * The box takes it when its document is chosen, when a re-read brings a new text, and after a save (DD-SK-21).
 */
export interface EditSource {
  /** The file exactly as the box last took it — compared again right before writing. */
  raw: string;
  /** The text the box shows: BOM taken off, CRLF turned into LF (a text box gives LF back). */
  text: string;
  eol: "\n" | "\r\n";
  bom: boolean;
}

export type SaveResult =
  | { kind: "ok"; src: EditSource } // written — `src` is what the box now holds as on disk, the next save's base
  | { kind: "changed" } // the file is not what the box was opened from — nothing written
  | { kind: "refused"; reason: string }; // not an editable file — nothing written

const BOM = "﻿";

/** Only a listed, not deleted, Markdown file of the uncommitted lane can be edited (DD-SK-21 first norm). */
export function isEditable(lane: Lane, file: Pick<FileChange, "path" | "status">): boolean {
  return lane === "uncommitted" && file.status !== "D" && file.path.toLowerCase().endsWith(".md");
}

/** Split a raw file into what the box shows and the form to write back. */
export function toBox(raw: string): EditSource {
  const bom = raw.startsWith(BOM);
  const body = bom ? raw.slice(BOM.length) : raw;
  const eol: "\n" | "\r\n" = body.includes("\r\n") ? "\r\n" : "\n";
  return { raw, text: body.replace(/\r\n/g, "\n"), eol, bom };
}

/** The box text written back in the file's own line-end and BOM form. */
export function fromBox(text: string, src: Pick<EditSource, "eol" | "bom">): string {
  const lf = text.replace(/\r\n/g, "\n");
  const body = src.eol === "\r\n" ? lf.replace(/\n/g, "\r\n") : lf;
  return (src.bom ? BOM : "") + body;
}

/** The editable file's absolute path — throws PathRefused if it is not listed or not editable. */
function editablePath(review: Review, repo: string, worktree: string, rel: string): string {
  const { file } = review.lookup(repo, worktree, "uncommitted", rel);
  if (!isEditable("uncommitted", file)) throw new PathRefused(`not an editable document: ${rel}`);
  const abs = review.absPath(repo, worktree, "uncommitted", rel);
  if (!abs) throw new PathRefused(`deleted file: ${rel}`);
  return abs;
}

/** Fill the box: read the listed uncommitted Markdown file as it is on disk now. */
export async function openForEdit(review: Review, repo: string, worktree: string, rel: string): Promise<EditSource> {
  return toBox(await readFile(editablePath(review, repo, worktree, rel), "utf8"));
}

/**
 * Save the box. Right before writing, read the file again and compare it with what the box last took from disk
 * (`src`): if anything changed in between (a worker AI session wrote it), write nothing and say so — no merging.
 * Otherwise write that one file, keeping its line ends and BOM. No temp file and rename: a temp file would
 * show in the work folder's `git status` and wake the watchers for a moment.
 */
export async function saveUncommitted(
  review: Review, repo: string, worktree: string, rel: string, src: EditSource, text: string,
): Promise<SaveResult> {
  let abs: string;
  try {
    abs = editablePath(review, repo, worktree, rel);
  } catch (e) {
    if (e instanceof PathRefused) return { kind: "refused", reason: e.message };
    throw e;
  }
  let now: string;
  try {
    now = await readFile(abs, "utf8");
  } catch (e) {
    if ((e as NodeJS.ErrnoException).code === "ENOENT") return { kind: "changed" };
    throw e;
  }
  if (now !== src.raw) return { kind: "changed" };
  const written = fromBox(text, src);
  await writeFile(abs, written, "utf8");
  return { kind: "ok", src: toBox(written) };
}
