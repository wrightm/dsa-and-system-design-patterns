import fs from "node:fs";
import path from "node:path";
import { afterEach, describe, expect, it, vi } from "vitest";
import { BASE_PATH, HOST, PAGES_BASE_PATH, basePath } from "./site-path";

const SITE = path.resolve(import.meta.dirname, "..");
// Hand-written code and config: what builds, serves, tests and records the site.
const FOLDERS = ["app", "components", "lib", "remotion", "scripts", "e2e"];
const SOURCE = /\.(?:ts|tsx|mjs)$/;

function sourcesIn(dir: string): string[] {
  return fs.readdirSync(dir, { withFileTypes: true }).flatMap((entry) => {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) return sourcesIn(full);
    return SOURCE.test(entry.name) && !/\.test\.[^.]+$/.test(entry.name) ? [full] : [];
  });
}

describe("where the site is served", () => {
  it("is GitHub Pages, under the repository's name", () => {
    expect(HOST).toBe("wrightm.github.io");
    expect(PAGES_BASE_PATH).toBe("/dsa-and-system-design-patterns");
    expect(BASE_PATH).toBe(PAGES_BASE_PATH);
  });

  it("is written down once: no other source spells out the base path or the host", () => {
    const files = [
      ...FOLDERS.flatMap((folder) => sourcesIn(path.join(SITE, folder))),
      ...fs.readdirSync(SITE).filter((f) => SOURCE.test(f)).map((f) => path.join(SITE, f)),
    ];
    expect(files.map((f) => path.relative(SITE, f))).toEqual(expect.arrayContaining(["playwright.config.ts", "e2e/pages.spec.ts"]));
    const spelled = files
      .filter((file) => file !== path.join(SITE, "lib/site-path.ts"))
      .filter((file) => {
        // The repository's GitHub URL shares the name but is not where the site is served.
        const text = fs.readFileSync(file, "utf8").replaceAll("github.com/wrightm/dsa-and-system-design-patterns", "");
        return text.includes(PAGES_BASE_PATH.slice(1)) || text.includes(HOST);
      })
      .map((file) => path.relative(SITE, file).split(path.sep).join("/"));
    expect(spelled).toEqual([]);
  });
});

describe("the base path of one build", () => {
  afterEach(() => vi.unstubAllEnvs());

  it("is GitHub Pages's unless SITE_BASE_PATH sets another", () => {
    expect(basePath(undefined)).toBe("/dsa-and-system-design-patterns");
    expect(basePath("")).toBe("");
    expect(basePath("/docs")).toBe("/docs");
    expect(basePath("/a/b")).toBe("/a/b");
  });

  it("is read from SITE_BASE_PATH when the module loads, so a preview build can serve from the root", async () => {
    vi.resetModules();
    vi.stubEnv("SITE_BASE_PATH", "");
    expect((await import("./site-path")).BASE_PATH).toBe("");
  });

  it("refuses a path every link would get wrong", () => {
    for (const value of ["docs", "/docs/", "/"]) {
      expect(() => basePath(value)).toThrow(
        `SITE_BASE_PATH must be empty, or start with a slash and not end with one, as in /docs; it is ${JSON.stringify(value)}`,
      );
    }
  });
});
