import fs from "node:fs";
import path from "node:path";
import type { Definition, Image, Link, Nodes, Root } from "mdast";
import { fromMarkdown } from "mdast-util-from-markdown";
import { gfm } from "micromark-extension-gfm";
import { ANIMATION_IMAGE } from "../animation-name";
import { posix } from "../posix";
import { type Article, BRANCH, GITHUB, pagePath } from "./articles";
import { catalogueFiles } from "./catalogue";

// Not in the repository: a URL with a scheme, a fragment only, or a protocol-relative URL. Unlike
// EXTERNAL in lib/page-links.ts, a path from the root is not skipped: it fails as leaving the repository.
const EXTERNAL = /^([a-z][a-z0-9+.-]*:|#|\/\/)/i;

/** Where collect copies an article's ordinary images, under `public/`. */
export const IMAGES_DIR = "generated/images";

/**
 * Plain text, such as a title or summary, made safe to put in a link's text or a table cell:
 * `[` and `]` cannot end or start a link, and `|` cannot split a GFM table row.
 */
export function markdownText(text: string): string {
  return text.replace(/[[\]|]/g, (c) => `\\${c}`);
}

/** Repo-relative source path to the docs-relative page it becomes. */
export function buildPages(articles: Article[], repoRoot: string): Map<string, string> {
  const pages = new Map<string, string>();
  for (const article of articles) pages.set(article.sourcePath, pagePath(article));
  pages.set("topics/README.md", "catalogue/index.md");
  for (const file of catalogueFiles(repoRoot)) pages.set(`topics/${file}`, `catalogue/${file}`);
  return pages;
}

/**
 * The Markdown as GitHub reads it, CommonMark plus GFM, with source positions. GFM's syntax decides
 * what is code, a link or a footnote; its tree nodes (tables, footnotes, bare URLs) are left out,
 * since links inside them are still found and a bare URL is never relative.
 */
function parse(markdown: string): Root {
  return fromMarkdown(markdown, { extensions: [gfm()] });
}

/** Every node in the tree, parents before their children. */
function* allNodes(node: Nodes): Generator<Nodes> {
  yield node;
  if ("children" in node) for (const child of node.children) yield* allNodes(child);
}

/** Each `![alt](animations/<name>.svg)` image outside code: its name (no extension) and alt text. */
export function animationImages(markdown: string): { name: string; alt: string }[] {
  return [...allNodes(parse(markdown))].flatMap((node) => {
    const name = node.type === "image" ? ANIMATION_IMAGE.exec(node.url)?.[1] : undefined;
    return name === undefined ? [] : [{ name, alt: (node as Image).alt! }];
  });
}

/** The error for an animation image with empty alt text, shared with the remark plugin. */
export function missingAlt(article: string, name: string): string {
  return `${article}: animations/${name}.svg needs alt text: it names the animation for screen readers`;
}

/**
 * Where a node's URL is written in the source, as [start, end) offsets. The URL comes after the
 * label: `](` for an inline link or image, `]:` for a definition, then optional spaces and `<`.
 * It must be followed by `>`, `)`, whitespace or the end, which rules out a title that repeats it.
 */
function urlSpan(markdown: string, node: Link | Image | Definition, shown: string): [number, number] {
  const start = node.position!.start.offset!;
  const text = markdown.slice(start, node.position!.end.offset!);
  const marker = node.type === "definition" ? "]:" : "](";
  for (let at = text.indexOf(marker); at !== -1; at = text.indexOf(marker, at + 1)) {
    let from = at + 2;
    while (/\s/.test(text.charAt(from))) from++;
    if (text.charAt(from) === "<") from++;
    if (text.startsWith(node.url, from) && /^(?:[>)\s]|$)/.test(text.slice(from + node.url.length))) {
      return [start + from, start + from + node.url.length];
    }
  }
  throw new Error(`${shown}: cannot find the link target ${node.url} as written; write it without escapes or entities`);
}

/**
 * Rewrites the link, image and definition targets in a Markdown file that is moving into the docs
 * tree, and lists the ordinary images it needs copied, as repo-relative paths. Only the target
 * text changes: everything else stays byte for byte, and code is never touched.
 * `sourceFile` is absolute; `pagePath` is the docs-relative path of the page it becomes.
 *
 * - A link to a published page becomes a relative link to that page.
 * - A link to anything else in the repository goes to it on GitHub.
 * - An image under `animations/` is left for the remark plugin, which makes it a player.
 * - Any other image is served from the site, at `/generated/images/<repo path>`.
 */
export function rewriteLinks(
  markdown: string,
  sourceFile: string,
  pagePath: string,
  pages: Map<string, string>,
  repoRoot: string,
): { markdown: string; images: string[] } {
  const root = path.resolve(repoRoot);
  const shown = posix(path.relative(root, sourceFile));
  const images = new Set<string>();

  const rewrite = (target: string, image: boolean): string | null => {
    if (EXTERNAL.test(target)) return null;
    const hash = target.indexOf("#");
    const rawPath = hash === -1 ? target : target.slice(0, hash);
    const suffix = hash === -1 || hash === target.length - 1 ? "" : target.slice(hash);

    const resolved = path.resolve(path.dirname(sourceFile), rawPath);
    const relative = path.relative(root, resolved);
    if (relative.startsWith("..") || path.isAbsolute(relative)) {
      throw new Error(`${shown}: link leaves the repository: ${target}`);
    }
    let repoPath = posix(relative);
    if (image) {
      if (!fs.existsSync(resolved) || !fs.statSync(resolved).isFile()) {
        throw new Error(`${shown}: image not found: ${target}`);
      }
      images.add(repoPath);
      return `/${IMAGES_DIR}/${repoPath}${suffix}`;
    }
    if (!fs.existsSync(resolved)) throw new Error(`${shown}: broken link: ${target}`);

    const isDir = fs.statSync(resolved).isDirectory();
    if (isDir && pages.has(posix(path.join(relative, "README.md")))) repoPath = `${repoPath}/README.md`;
    const page = pages.get(repoPath);
    if (page !== undefined) return `${path.posix.relative(path.posix.dirname(pagePath), page)}${suffix}`;
    return `${GITHUB}/${isDir ? "tree" : "blob"}/${BRANCH}/${repoPath}${suffix}`;
  };

  const nodes = [...allNodes(parse(markdown))];
  // A definition an image uses is an image too. Identifiers are already normalised.
  const imageIds = new Set<string>();
  for (const node of nodes) if (node.type === "imageReference") imageIds.add(node.identifier);
  const edits: { span: [number, number]; url: string }[] = [];
  for (const node of nodes) {
    if (node.type !== "link" && node.type !== "image" && node.type !== "definition") continue;
    const image = node.type === "definition" ? imageIds.has(node.identifier) : node.type === "image";
    const animation = image ? ANIMATION_IMAGE.exec(node.url)?.[1] : undefined;
    if (animation !== undefined) {
      if (node.type === "image") continue;
      const file = `animations/${animation}.svg`;
      throw new Error(`${shown}: write ${file} as an inline image, ![alt](${file}), not through a reference`);
    }
    const url = rewrite(node.url, image);
    if (url !== null) edits.push({ span: urlSpan(markdown, node, shown), url });
  }

  let out = markdown;
  for (const { span, url } of edits.sort((a, b) => b.span[0] - a.span[0])) {
    out = out.slice(0, span[0]) + url + out.slice(span[1]);
  }
  return { markdown: out, images: [...images] };
}
