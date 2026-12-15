---
name: requirement-to-bdd-design
description: Translate financial user stories, acceptance criteria, and API specs into executable Gherkin BDD scenarios with negative, boundary, and pairwise test cases.
---

# Requirement to BDD Test Design

## When to Use
Use when turning a Jira user story, regulatory requirement (Payments, Cash Management, Trade Lifecycle, AML), or OpenAPI endpoint spec into BDD scenarios before implementation.

## Rules
1. Tag every scenario with its requirement ID (`@REQ-01`, `@REQ-02`) for end-to-end traceability.
2. Cover four mandatory dimensions per workflow:
   - Happy path state transition
   - Boundary / threshold validation (e.g., zero, negative, max limit)
   - Negative authorization / duplicate idempotency handling
   - Data integrity or downstream persistence check
3. Use `Scenario Outline` + `Examples` (or pairwise reduced combinations) instead of duplicating nearly identical scenarios.
4. Keep step phrasing domain-focused ("the operator submits a USD wire...") rather than UI-coupled ("clicks button #btn-2").

## Verification
- Every acceptance criterion ID in the story maps to at least one `@REQ-XX` scenario.
- Zero hardcoded production credentials or PII in `Examples` tables.
