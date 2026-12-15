---
name: selenium-to-playwright-migrator
description: Migrate legacy Selenium/Cucumber/SmartSpecs tests into parallel-safe Playwright TypeScript Page Objects without coverage or assertion loss.
---

# Selenium to Playwright Migrator

## When to Use
Use when converting Selenium WebDriver or Cucumber UI suites to Playwright TypeScript.

## Rules
1. Preserve the legacy scenario ID in the Playwright test title (e.g., `[SM-01]`).
2. Replace `Thread.sleep` and `waitForTimeout` with web-first assertions (`await expect(locator).toBeVisible()`).
3. Replace brittle positional XPath selectors with `getByRole`, `getByLabel`, or `getByTestId` inside `pages/*Page.ts`.
4. Ensure parallel worker safety: generate unique per-test entity identifiers instead of mutating shared state.

## Verification
- Zero `waitForTimeout` or raw XPath strings in `tests/*.spec.ts`.
- All legacy assertions remain intact (never downgrade exact checks to `toBeTruthy()`).
- Suite passes under `--workers=4`.
