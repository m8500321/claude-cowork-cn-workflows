---
name: cowork-literature-matrix
description: Compare multiple local research PDFs into a source-cited Markdown matrix and TSV export without hallucinating citations or merging incompatible evaluation metrics.
---

# Cowork Literature Matrix Skill

Use this skill when the user wants to compare 3–10 academic papers or technical reports in a local folder and produce an auditable literature review matrix.

## Workflow

1. Scan all PDF and Markdown papers in the target folder and list discovered files before summarizing.
2. Extract for each paper: title, research question, core method, datasets/benchmarks, headline metrics (with baselines), stated limitations, and methodology caveats.
3. Attach exact source citations `[filename, p.X / Table Y]` to every numeric claim. Mark missing items as `Not stated in source` rather than inferring.
4. Flag evaluation protocol mismatches (different datasets, prompt settings, or hardware) in a dedicated caveat column.
5. Output `literature_matrix.md` and `literature_matrix.tsv`, followed by a human verification checklist for multi-page tables or ambiguous figures.
