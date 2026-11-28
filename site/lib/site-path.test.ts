import fs from "node:fs";
import path from "node:path";
import { describe, expect, it } from "vitest";
import { BASE_PATH, HOST } from "./site-path";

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
    expect(BASE_PATH).toBe("/dsa-and-system-design-patterns");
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
        return text.includes(BASE_PATH.slice(1)) || text.includes(HOST);
      })
      .map((file) => path.relative(SITE, file).split(path.sep).join("/"));
    expect(spelled).toEqual([]);
  });
});
