// What the build carries (esbuild.config.mjs): the catalog — language → chain_review.* names (design DD-SK-15) —
// and the stage-section heading words of every language in the structure-word table (design DD-SK-16).
declare module "chain-review-messages" {
  const carried: { books: Record<string, Record<string, string>>; stageWords: string[] };
  export default carried;
}
