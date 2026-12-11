---
name: cowork-safe-folder-organizer
description: Safely classify and rename messy local project folders using a two-step preview-first workflow with zero deletion, rollback log CSV, and root INDEX.md.
---

# Cowork Safe Folder Organizer Skill

Use this skill when the user wants to organize a cluttered local directory of documents, spreadsheets, and notes without risking data loss or broken references.

## Workflow

1. **Read-only preview first**: Scan files (excluding hidden/system directories and `.git`) and propose a folder taxonomy plus `YYYYMMDD-keyword.ext` naming plan.
2. Present a Markdown preview table showing: Original Path, Proposed Path, Classification Reason, and Conflict/Duplicate Risk.
3. **Wait for explicit user confirmation** before moving or renaming any file.
4. Never delete files; move suspected duplicates into `99-review-duplicates/` for manual inspection.
5. After execution, generate `INDEX.md` (categorized directory map with one-line summaries) and `rename_log.csv` for easy rollback.
