import { createMDX } from "fumadocs-mdx/next";

const basePath = "/dsa-and-system-design-patterns";

/** @type {import('next').NextConfig} */
const config = {
  output: "export",
  basePath,
  trailingSlash: true,
  reactStrictMode: true,
  // A static export has no image optimiser, so an article's images are served as they are.
  images: { unoptimized: true },
  env: { NEXT_PUBLIC_BASE_PATH: basePath },
};

export default createMDX()(config);
