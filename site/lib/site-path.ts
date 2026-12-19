/** Where GitHub Pages serves the site: the host, and the base path every page is under. */
export const HOST = "wrightm.github.io";
export const PAGES_BASE_PATH = "/dsa-and-system-design-patterns";

/**
 * The base path of one build: GitHub Pages's, unless SITE_BASE_PATH sets another. A pull
 * request's preview on Cloudflare Pages is served from the root, so its build sets it to "".
 */
export function basePath(value: string | undefined): string {
  if (value === undefined) return PAGES_BASE_PATH;
  if (value !== "" && (!value.startsWith("/") || value.endsWith("/"))) {
    throw new Error(
      `SITE_BASE_PATH must be empty, or start with a slash and not end with one, as in /docs; it is ${JSON.stringify(value)}`,
    );
  }
  return value;
}

export const BASE_PATH = basePath(process.env.SITE_BASE_PATH);
