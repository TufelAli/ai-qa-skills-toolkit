from __future__ import annotations

import argparse
import sys
from pathlib import Path

from skills_eval.guardrails import audit_test_file
from skills_eval.validator import validate_all_skills


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate AI QA Skills and audit AI-generated tests")
    sub = parser.add_subparsers(dest="command", required=True)

    val_p = sub.add_parser("validate-skills", help="Validate SKILL.md definitions")
    val_p.add_argument("--skills-dir", default="skills")

    audit_p = sub.add_parser("audit", help="Audit an AI-generated test file against SDET guardrails")
    audit_p.add_argument("target", help="Path to test file")

    args = parser.parse_args()
    if args.command == "validate-skills":
        results = validate_all_skills(args.skills_dir)
        failed = [r for r in results if not r.valid]
        for res in results:
            status = "PASS" if res.valid else f"FAIL ({'; '.join(res.errors)})"
            print(f"[{status}] {res.skill_name} -> {res.path}")
        return 1 if failed or not results else 0

    violations = audit_test_file(Path(args.target))
    if not violations:
        print(f"[PASS] 0 guardrail violations in {args.target}")
        return 0
    for v in violations:
        print(f"[{v.severity}] {v.rule_id} (L{v.line}): {v.message}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
