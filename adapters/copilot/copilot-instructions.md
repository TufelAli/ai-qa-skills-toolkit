# GitHub Copilot QA Automation Instructions

When generating or refactoring automated tests in this repository:
1. Prefer `getByRole`, `getByLabel`, and `getByTestId` locators inside Page Objects.
2. Never emit `waitForTimeout`, `Thread.sleep`, or `time.sleep` for synchronization.
3. Preserve scenario/requirement tags (`[SM-XX]`, `[REQ-XX]`) in test names.
4. Always include negative and boundary assertions (400/409/422 or validation alerts) alongside happy paths.
5. Run the static guardrail audit (`python -m skills_eval audit <file>`) before opening a PR.
