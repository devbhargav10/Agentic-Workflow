#!/usr/bin/env python3
"""Validate the repository's Markdown links, fences, and Agent Skill manifests."""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")
FENCE_RE = re.compile(r"^\s*`{3,}")


def markdown_files() -> list[Path]:
    excluded = {".git", ".venv", "node_modules"}
    return sorted(
        path for path in ROOT.rglob("*.md")
        if not any(part in excluded for part in path.relative_to(ROOT).parts)
    )


def validate_markdown(path: Path) -> list[str]:
    errors: list[str] = []
    lines = path.read_text(encoding="utf-8").splitlines()
    in_fence = False
    visible_lines: list[str] = []

    for number, line in enumerate(lines, start=1):
        if FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if not in_fence:
            visible_lines.append(line)
    if in_fence:
        errors.append(f"{path.relative_to(ROOT)}: unclosed triple-backtick fence")

    visible = "\n".join(visible_lines)
    for match in LINK_RE.finditer(visible):
        raw = match.group(1).strip()
        target_text = raw.split(maxsplit=1)[0].strip("<>")
        parsed = urlsplit(target_text)
        if parsed.scheme or parsed.netloc or not parsed.path:
            continue

        target = (path.parent / unquote(parsed.path)).resolve()
        try:
            target.relative_to(ROOT)
        except ValueError:
            errors.append(f"{path.relative_to(ROOT)}: link escapes repository: {target_text}")
            continue

        if target.is_dir():
            target = target / "README.md"
        if not target.exists():
            errors.append(f"{path.relative_to(ROOT)}: broken link: {target_text}")

    return errors


def validate_skill(path: Path) -> list[str]:
    errors: list[str] = []
    content = path.read_text(encoding="utf-8")
    relative = path.relative_to(ROOT)

    if not content.startswith("---\n"):
        return [f"{relative}: missing YAML frontmatter"]

    closing = content.find("\n---", 4)
    if closing < 0:
        return [f"{relative}: unterminated YAML frontmatter"]

    frontmatter = content[4:closing].splitlines()
    values: dict[str, str] = {}
    for line in frontmatter:
        if ":" in line and not line.lstrip().startswith("#"):
            key, value = line.split(":", 1)
            values[key.strip()] = value.strip().strip("'\"")

    expected_name = path.parent.name
    if values.get("name") != expected_name:
        errors.append(f"{relative}: name must match directory '{expected_name}'")
    if not values.get("description"):
        errors.append(f"{relative}: description must be non-empty")
    if len(content[closing + 4:].strip()) < 100:
        errors.append(f"{relative}: skill instructions are unexpectedly short")

    return errors


def main() -> int:
    errors: list[str] = []
    docs = markdown_files()
    for path in docs:
        errors.extend(validate_markdown(path))

    skill_files = sorted(SKILLS_DIR.glob("*/SKILL.md"))
    for path in skill_files:
        errors.extend(validate_skill(path))

    if errors:
        print("Repository validation FAILED:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Repository validation PASSED: {len(docs)} Markdown files, "
          f"{len(skill_files)} skill manifests, no broken local links or unclosed fences.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
