---
name: cowork-claude-56-audit
description: Audit a local workspace for Claude Opus 5.6 / Sonnet 5.6 breaking changes (budget_tokens, thinking.disabled, temperature/top_p/top_k, between_tools, strict schema nullable, dynamic effort cache-busting) and generate a safe migration report under 02_Deliverables/.
---

# Cowork Claude 5.6 Audit Skill

When invoked on a local project folder:

1. Read files strictly read-only from `01_Input/` or the specified source directory.
2. Flag every occurrence of `budget_tokens`, `thinking.disabled`, `between_tools`, `temperature`/`top_p`/`top_k`, `"nullable": true`, and mid-session `output_config.effort` mutations.
3. Preserve backward compatibility for legacy 5.5 models.
4. Write a concise migration checklist and unified diff into `02_Deliverables/claude-56-migration-audit.md`.
