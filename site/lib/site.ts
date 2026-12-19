import { HOST, PAGES_BASE_PATH } from "./site-path";

export const SITE_NAME = "DSA and system design patterns in Java";
export const BASE_PATH = process.env.NEXT_PUBLIC_BASE_PATH ?? "";
// Always the published site, so the metadata of a preview build points at the real pages.
export const SITE_URL = `https://${HOST}${PAGES_BASE_PATH}`;
