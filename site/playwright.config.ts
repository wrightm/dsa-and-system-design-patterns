import { defineConfig, devices } from "@playwright/test";
import { BASE_PATH } from "./lib/site-path";

const port = 4173;
const local = `http://localhost:${port}${BASE_PATH}/`;

// SMOKE_ORIGIN points the same tests at a deployed copy (the origin only, no path), so the
// live site is checked after each deploy. Without it they run against `pnpm serve` on out/.
const liveOrigin = process.env.SMOKE_ORIGIN;
const site = liveOrigin ? `${liveOrigin.replace(/\/$/, "")}${BASE_PATH}/` : local;

export default defineConfig({
  testDir: "e2e",
  forbidOnly: !!process.env.CI,
  reporter: "list",
  use: { baseURL: site },
  projects: [{ name: "chromium", use: { ...devices["Desktop Chrome"] } }],
  webServer: liveOrigin
    ? undefined
    : {
        command: "pnpm serve",
        url: local,
        reuseExistingServer: !process.env.CI,
      },
});
