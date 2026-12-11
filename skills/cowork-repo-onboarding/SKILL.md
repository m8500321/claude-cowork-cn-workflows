---
name: cowork-repo-onboarding
description: Generate a verified 10-minute developer ONBOARDING.md for an unfamiliar codebase with architecture diagram, real run commands, directory map, and secret-safe env inventory.
---

# Cowork Repo Onboarding Skill

Use this skill when onboarding onto a legacy or unfamiliar repository and producing an accurate developer guide.

## Workflow

1. Read `README.md`, package/build manifests (`package.json`, `pyproject.toml`, `go.mod`, `Cargo.toml`, `Makefile`), CI workflows, and main entry points.
2. Verify every command, file path, and symbol mentioned in the output against actual files in the repository.
3. Document required environment variable names and purposes without ever reading or copying real secret values from `.env` files.
4. Generate `ONBOARDING.md` containing: architecture overview (Mermaid), local setup & run commands, directory responsibility table, test/CI guide, and common startup troubleshooting.
