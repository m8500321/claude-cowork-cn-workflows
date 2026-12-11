#!/usr/bin/env python3
"""Validate repository structure, LICENSE, workflows, and Agent Skills."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    errors: list[str] = []

    for required in ("LICENSE", "README.md", "CONTRIBUTING.md", "docs/index.html"):
        if not (ROOT / required).is_file():
            errors.append(f"Missing required file: {required}")

    license_text = (ROOT / "LICENSE").read_text(encoding="utf-8") if (ROOT / "LICENSE").is_file() else ""
    if "MIT License" not in license_text:
        errors.append("LICENSE file does not contain MIT License header")

    workflows = sorted((ROOT / "workflows").glob("*.md"))
    if len(workflows) < 4:
        errors.append(f"Expected at least 4 workflow files, found {len(workflows)}")
    for wf in workflows:
        text = wf.read_text(encoding="utf-8")
        if "## 完整 Prompt" not in text:
            errors.append(f"{wf.name}: missing '## 完整 Prompt' section")

    skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
    if len(skills) < 4:
        errors.append(f"Expected at least 4 SKILL.md files, found {len(skills)}")
    for sk in skills:
        text = sk.read_text(encoding="utf-8")
        if not text.startswith("---\n") or "name:" not in text or "description:" not in text:
            errors.append(f"{sk}: missing valid YAML frontmatter (name/description)")

    if errors:
        print("Validation FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1

    print(f"Validation PASSED: {len(workflows)} workflows, {len(skills)} skills, LICENSE & Pages OK.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
