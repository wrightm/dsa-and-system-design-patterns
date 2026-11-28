import { createMDX } from "fumadocs-mdx/next";
import type { NextConfig } from "next";
import { BASE_PATH } from "./lib/site-path";

const config: NextConfig = {
  output: "export",
  basePath: BASE_PATH,
  trailingSlash: true,
  reactStrictMode: true,
  // A static export has no image optimiser, so an article's images are served as they are.
  images: { unoptimized: true },
  // The pages read it through lib/site.ts; tests run without one, as if served from the root.
  env: { NEXT_PUBLIC_BASE_PATH: BASE_PATH },
};

export default createMDX()(config);
