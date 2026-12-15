---
name: flaky-test-remediator
description: Diagnose timing, locator drift, and shared-state flakiness in UI/API automation suites and apply deterministic fixes.
---

# Flaky Test Remediator

## When to Use
Use when a test passes only on retry, fails intermittently in CI, or shows `TimeoutError` / `StaleElementReferenceException`.

## Rules
1. Classify the root cause first: async race condition, non-unique locator, shared test data collision, or unstable downstream dependency.
2. Replace sleep/retry workarounds with deterministic state synchronization (waiting on `role="status"` / API response / URL transition).
3. Isolate test data per worker/run using dynamic IDs or dedicated test fixtures.
4. Stub external volatile services via WireMock/route interception when testing UI/API error handling.

## Verification
- Re-run the stabilized test with `--repeat-each=10` (Playwright) or repeated CI execution with zero retries needed.
