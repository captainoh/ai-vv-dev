// Screen-text language for the chain review window (design [DD-SK-15]<!--r396503242110-->).
// Text comes from the repository's message catalog scripts/messages/<lang>.json by name (chain_review.<branch>);
// the build carries every language file in that folder, so adding a language adds no code here.
// No obsidian import: the engine tests run with node.

/** One language's catalog: name → sentence with {slot} placeholders. */
export type Book = Record<string, string>;
/** Every carried language, keyed by the catalog file name (ko, en, …). */
export type Books = Record<string, Book>;

/** A sentence still to be put into words: a catalog name plus slot values. The engine returns these, not sentences. */
export interface Msg {
  name: string;
  args?: Record<string, string | number>;
}

export const DEFAULT_LANGUAGE = "ko";
/** Names this window owns in the shared catalog. */
export const NAME_PREFIX = "chain_review.";

/** Candidate spellings of one language value: as given, then its base ("en-GB" → "en"). */
function spellings(value: string | null | undefined): string[] {
  const v = (value ?? "").trim().toLowerCase().replace(/_/g, "-");
  if (!v) return [];
  const base = v.split("-")[0];
  return base && base !== v ? [v, base] : [v];
}

/**
 * Pick the display language: the plugin's «display language» setting → the editor's UI language → Korean.
 * A value with no catalog is passed over to the next in line.
 */
export function pickLanguage(books: Books, setting: string | null | undefined, editorLanguage: string | null | undefined): string {
  for (const value of [setting, editorLanguage]) {
    for (const lang of spellings(value)) if (Object.hasOwn(books, lang)) return lang;
  }
  return DEFAULT_LANGUAGE;
}

/** Fill {slot} placeholders; a slot with no value stays as written. */
export function fill(text: string, args?: Record<string, string | number>): string {
  if (!args) return text;
  return text.replace(/\{([A-Za-z0-9_]+)\}/g, (whole, key: string) => (Object.hasOwn(args, key) ? String(args[key]) : whole));
}

/** A name with no sentence in the chosen catalog comes out as the name itself, so no label is ever empty. */
export function say(book: Book, name: string, args?: Record<string, string | number>): string {
  const text = Object.hasOwn(book, name) ? book[name] : name;
  return fill(text, args);
}

/** Put a Msg into words. */
export function sayMsg(book: Book, msg: Msg): string {
  return say(book, msg.name, msg.args);
}

/** Keep only this window's names — what the build carries from each catalog file. */
export function ownNames(book: Book): Book {
  const out: Book = {};
  for (const [k, v] of Object.entries(book)) if (k.startsWith(NAME_PREFIX)) out[k] = v;
  return out;
}
