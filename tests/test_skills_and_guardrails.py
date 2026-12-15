from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from skills_eval.guardrails import audit_test_file  # noqa: E402
from skills_eval.validator import validate_all_skills  # noqa: E402


class SkillsAndGuardrailsTests(unittest.TestCase):
    def test_all_skills_pass_schema_and_section_validation(self) -> None:
        results = validate_all_skills(ROOT / "skills")
        self.assertEqual(len(results), 4)
        for res in results:
            self.assertTrue(res.valid, f"{res.skill_name} failed: {res.errors}")

    def test_adapters_exist_for_cursor_and_copilot(self) -> None:
        self.assertTrue((ROOT / "adapters" / "cursor" / "rules" / "qa-automation.mdc").exists())
        self.assertTrue((ROOT / "adapters" / "copilot" / "copilot-instructions.md").exists())

    def test_guardrail_catches_naive_ai_anti_patterns(self) -> None:
        violations = audit_test_file(ROOT / "evals" / "naive_ai_sample.spec.ts")
        rule_ids = {v.rule_id for v in violations}
        self.assertIn("NO_STATIC_SLEEP", rule_ids)
        self.assertIn("NO_RAW_XPATH_IN_TEST", rule_ids)
        self.assertIn("NO_WEAK_ASSERTION", rule_ids)
        self.assertIn("REQUIRE_SCENARIO_TAG", rule_ids)

    def test_guardrail_passes_skill_guided_sample(self) -> None:
        violations = audit_test_file(ROOT / "evals" / "skill_guided_sample.spec.ts")
        self.assertEqual(violations, [])


if __name__ == "__main__":
    unittest.main()
