// Skill-guided AI output following selenium-to-playwright-migrator & ai-test-code-reviewer (expected to PASS audit)
import { test, expect } from "../fixtures/auth.fixture";

test("[SM-03] Submit USD wire payment transitions to PENDING_RELEASE", async ({
  authenticatedPaymentsPage,
}) => {
  await authenticatedPaymentsPage.openNewWireForm();
  await authenticatedPaymentsPage.submitWire("USD-NOSTRO-01", "Northwind Clearing", "15000.00");
  await authenticatedPaymentsPage.expectSubmittedStatus("PENDING_RELEASE");
  await expect(authenticatedPaymentsPage.statusBanner).toContainText("PENDING_RELEASE");
});
