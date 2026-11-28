import { HOST } from "./site-path";

export const SITE_NAME = "DSA and system design patterns in Java";
export const BASE_PATH = process.env.NEXT_PUBLIC_BASE_PATH ?? "";
export const SITE_URL = `https://${HOST}${BASE_PATH}`;
