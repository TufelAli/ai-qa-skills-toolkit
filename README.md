# AI QA Skills Toolkit & Guardrail Evaluator

Reusable **AI agent skills (`SKILL.md`)**, cross-tool rules (**Cursor** & **GitHub Copilot**), and a **Python static guardrail evaluator** for enforcing SDET standards on AI-generated test automation.

## Included Skills (`skills/`)

| Skill | Purpose |
|---|---|
| `requirement-to-bdd-design` | Turns user stories & regulatory rules into tagged Gherkin scenarios |
| `selenium-to-playwright-migrator` | Migrates Selenium/Cucumber tests to parallel-safe Playwright Page Objects |
| `flaky-test-remediator` | Diagnoses timing, selector, and shared-state flake |
| `ai-test-code-reviewer` | Pre-merge audit gate for AI-generated test code |

## Cross-Tool Adapters (`adapters/`)

- `adapters/cursor/rules/qa-automation.mdc` — Cursor project rules
- `adapters/copilot/copilot-instructions.md` — GitHub Copilot custom instructions

## Quick Start

```bash
# Run unit tests & naive-vs-skill-guided guardrail evaluation
python -m unittest discover -s tests -v

# Validate all SKILL.md definitions
PYTHONPATH=src python -m skills_eval validate-skills --skills-dir skills

# Audit an AI-generated test file
PYTHONPATH=src python -m skills_eval audit evals/skill_guided_sample.spec.ts
```
