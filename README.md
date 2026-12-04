# AI tools open data

Dated records about AI software tools, kept by [AI Tools Directory](https://www.aitools-directory.com/): tools that shut down, tools that changed their names, free-plan limits, and monthly price re-checks.

Every row carries the date we read it and the page we read it from. These facts go out of date, so quote the date along with the figure.

## Files

<!-- files:start -->
| File | What it holds | Rows | Source file on the site | Page |
|---|---|---|---|---|
| `data/ai-tool-graveyard.csv` | AI tools that shut down, were retired after an acquisition, or whose website is gone or broken | 62 | `ai-tool-graveyard-2026-12-04-v2.csv` | [AI Tool Graveyard](https://www.aitools-directory.com/ai-tool-graveyard/) |
| `data/renamed-ai-tools.csv` | AI tools that changed their name, with the old name, the new name and the evidence | 63 | `renamed-ai-tools-2026-12-03-v4.csv` | [Renamed AI tools](https://www.aitools-directory.com/renamed-ai-tools/) |
| `data/free-tier-limits.csv` | Free-plan limits for AI tools, one row per limit | 235 | `free-tier-limits-2026-11-29.csv` | [Free-tier index](https://www.aitools-directory.com/free-tier/) |
| `data/ai-vs-human-employee-cost.csv` | Cost of one task done by an AI tool versus a US employee, one row per job | 22 | `ai-vs-human-employee-cost-2026-12-03-v3.csv` | [AI vs human employee cost](https://www.aitools-directory.com/ai-vs-human-employee-cost/) |
| `data/price-rechecks-2026-11.csv` | Paid-plan prices read twice from vendors' pricing pages to see what moved | 423 | `ai-tool-price-rechecks-2026-11-v2.csv` | [AI tool price changes, 2026-11](https://www.aitools-directory.com/blog/ai-tool-price-changes-november-2026/) |
<!-- files:end -->

Each row in the graveyard and renames files has a `page_anchor` column that links to that row on the site.

## How the data is collected

- **Prices and free-plan limits** are read from each vendor's own pricing page. The `read_date` or `*_read` columns give the date. We don't test or benchmark the tools.
- **`state = verified`** in the free-tier file means the row names its source pricing page and we saved a snapshot of that page when we read it. It doesn't mean a person used the product.
- **Price re-checks** compare two reads of the same plan. `result` is `no change`, `changed`, or `held`. `held` means the later read fell during a sale, so we don't count it as a price change until a later read confirms it.
- **Graveyard and renames rows** cite the evidence we found when we re-checked: the vendor's own notice, a redirect, or a dead site.

The research and drafting are AI-assisted. A person reads the pages before they go live. If a row is wrong, open an issue or use the [contact page](https://www.aitools-directory.com/contact/), and we'll fix it and note the change.

## Updates

This repository updates itself. Every hour a GitHub Action (`.github/workflows/sync.yml`) runs `scripts/sync.py`, which reads each page above, downloads the CSV that page currently links, and commits it if anything changed. Each month's price re-check post adds its own `price-rechecks-YYYY-MM.csv`. The graveyard, renames, free-tier and AI vs human cost files keep the same names, so links to them keep working. Every update is listed in `CHANGELOG.md`, and the git history shows exactly which rows changed.

## Licence

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). You can reuse and adapt the data, including commercially. Credit "AI Tools Directory" and link to https://www.aitools-directory.com/ or to the page for the file you used.
