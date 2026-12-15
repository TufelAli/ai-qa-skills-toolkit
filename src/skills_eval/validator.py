from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

REQUIRED_SECTIONS = ("## When to Use", "## Rules", "## Verification")


@dataclass(frozen=True)
class SkillValidationResult:
    path: str
    skill_name: str
    valid: bool
    errors: tuple[str, ...]


def _parse_frontmatter(text: str) -> dict[str, str]:
    match = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, flags=re.DOTALL)
    if not match:
        return {}
    meta: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" in line:
            key, val = line.split(":", 1)
            meta[key.strip()] = val.strip()
    return meta


def validate_skill_file(skill_path: str | Path) -> SkillValidationResult:
    path = Path(skill_path)
    text = path.read_text(encoding="utf-8")
    errors: list[str] = []

    meta = _parse_frontmatter(text)
    if not meta:
        errors.append("Missing YAML frontmatter block (--- ... ---)")
    if not meta.get("name"):
        errors.append("Frontmatter missing 'name'")
    if not meta.get("description") or len(meta.get("description", "")) < 20:
        errors.append("Frontmatter 'description' must be at least 20 characters")
    if meta.get("name") and path.parent.name != meta["name"]:
        errors.append(f"Directory '{path.parent.name}' does not match skill name '{meta['name']}'")

    for section in REQUIRED_SECTIONS:
        if section not in text:
            errors.append(f"Missing required section: {section}")

    return SkillValidationResult(
        path=str(path),
        skill_name=meta.get("name", path.parent.name),
        valid=len(errors) == 0,
        errors=tuple(errors),
    )


def validate_all_skills(skills_root: str | Path) -> list[SkillValidationResult]:
    root = Path(skills_root)
    return [validate_skill_file(p) for p in sorted(root.glob("*/SKILL.md"))]
