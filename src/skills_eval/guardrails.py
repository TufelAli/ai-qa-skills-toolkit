from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class GuardrailViolation:
    rule_id: str
    severity: str
    line: int
    message: str


_CHECKS: list[tuple[str, str, re.Pattern[str], str]] = [
    (
        "NO_STATIC_SLEEP",
        "ERROR",
        re.compile(r"\b(?:waitForTimeout|Thread\.sleep|time\.sleep)\s*\("),
        "Avoid static sleep/waitForTimeout; use web-first assertions or explicit condition waits.",
    ),
    (
        "NO_RAW_XPATH_IN_TEST",
        "ERROR",
        re.compile(r"""(?:locator|By\.xpath)\(\s*['"]//"""),
        "Avoid raw XPath selectors in test specs; encapsulate semantic locators in Page Objects.",
    ),
    (
        "NO_WEAK_ASSERTION",
        "WARNING",
        re.compile(r"\b(?:toBeTruthy\(\)|assert\s+True\b)"),
        "Avoid weak placeholder assertions; assert exact status, text, or contract fields.",
    ),
    (
        "NO_HARDCODED_SECRET",
        "ERROR",
        re.compile(r"""(?:api_key|token|secret)\s*[:=]\s*['"][A-Za-z0-9_\-]{12,}['"]""", re.IGNORECASE),
        "Potential hardcoded credential detected; inject test secrets via environment variables.",
    ),
]


def audit_test_file(path: str | Path) -> list[GuardrailViolation]:
    file_path = Path(path)
    content = file_path.read_text(encoding="utf-8")
    lines = content.splitlines()
    violations: list[GuardrailViolation] = []

    for idx, line in enumerate(lines, start=1):
        for rule_id, severity, pattern, message in _CHECKS:
            if pattern.search(line):
                violations.append(
                    GuardrailViolation(
                        rule_id=rule_id,
                        severity=severity,
                        line=idx,
                        message=message,
                    )
                )

    if file_path.name.endswith((".spec.ts", ".spec.js")) and not re.search(r"\[(SM|REQ)-\d+\]", content):
        violations.append(
            GuardrailViolation(
                rule_id="REQUIRE_SCENARIO_TAG",
                severity="ERROR",
                line=1,
                message="Test spec must include a [SM-XX] or [REQ-XX] traceability tag in test titles.",
            )
        )
    return violations
