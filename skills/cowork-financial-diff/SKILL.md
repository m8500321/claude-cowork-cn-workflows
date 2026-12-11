---
name: cowork-financial-diff
description: Extract and compare multi-year financial metrics and MD&A risk factor changes across local annual reports into Markdown and Excel-ready CSV with accounting-basis checks.
---

# Cowork Financial Report Comparison Skill

Use this skill when analyzing multiple annual/quarterly financial reports or industry whitepapers stored in a local workspace.

## Workflow

1. Inventory all report files and identify reporting period, currency, and unit scale (thousands, millions, billions) for each document.
2. Extract revenue, net income, gross margin, operating cash flow, and R&D spend with exact `[filename, p.X]` citations.
3. Explicitly call out accounting standard changes, scope changes, or GAAP vs. Non-GAAP differences instead of silently combining incomparable figures.
4. Compare management risk disclosures across periods into Added, Strengthened, and Softened categories.
5. Write `financial_comparison.md` and UTF-8 `metrics.csv` (`N/A` for missing values; never estimate).
