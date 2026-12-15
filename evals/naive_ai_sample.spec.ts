// Representative naive AI output before applying SDET skill guardrails (expected to FAIL audit)
import { test, expect } from "@playwright/test";

test("submit wire payment", async ({ page }) => {
  await page.goto("/login");
  await page.locator("//input[@id='operator-id']").fill("operator01");
  await page.waitForTimeout(3000);
  const statusText = await page.locator("//p[@id='wire-status']").textContent();
  expect(statusText).toBeTruthy();
});
