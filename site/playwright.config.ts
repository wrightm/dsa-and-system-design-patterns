import { defineConfig, devices } from "@playwright/test";
import { BASE_PATH } from "./lib/site-path";

const port = 4173;
const site = `http://localhost:${port}${BASE_PATH}/`;

export default defineConfig({
  testDir: "e2e",
  forbidOnly: !!process.env.CI,
  reporter: "list",
  use: { baseURL: site },
  projects: [{ name: "chromium", use: { ...devices["Desktop Chrome"] } }],
  webServer: {
    command: "pnpm serve",
    url: site,
    reuseExistingServer: !process.env.CI,
  },
});
