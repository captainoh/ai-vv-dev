// The catalog the build carries (esbuild.config.mjs → design DD-SK-15): language → chain_review.* names.
declare module "chain-review-messages" {
  const books: Record<string, Record<string, string>>;
  export default books;
}
