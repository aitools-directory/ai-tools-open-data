# AI tools open data

Dated records about AI software tools, kept by [AI Tools Directory](https://www.aitools-directory.com/): tools that shut down, tools that changed their names, free-plan limits, and monthly price re-checks.

Every row carries the date we read it and the page we read it from. These facts go out of date, so quote the date along with the figure.

## Files

| File | What it holds | Rows | Last read | Page |
|---|---|---|---|---|
| `data/ai-tool-graveyard.csv` | AI tools that shut down, were retired after an acquisition, or whose website is gone or broken | 60 | re-checked 3 Dec 2026 | [AI Tool Graveyard](https://www.aitools-directory.com/ai-tool-graveyard/) |
| `data/renamed-ai-tools.csv` | AI tools that changed their name, with the old name, the new name and the evidence | 63 | checked up to 3 Dec 2026 | [Renamed AI tools](https://www.aitools-directory.com/renamed-ai-tools/) |
| `data/free-tier-limits.csv` | Free-plan limits for 90 AI tools, one row per limit | 235 | read in November 2026 | [Free-tier index](https://www.aitools-directory.com/free-tier/) |
| `data/price-rechecks-2026-11.csv` | 423 paid-plan prices from 73 vendors, read twice to see what moved | 423 | 20 Oct to 30 Nov 2026 | [AI tool price changes, November 2026](https://www.aitools-directory.com/blog/ai-tool-price-changes-november-2026/) |

Each row in the graveyard and renames files has a `page_anchor` column that links to that row on the site.

## How the data is collected

- **Prices and free-plan limits** are read from each vendor's own pricing page. The `read_date` or `*_read` columns give the date. We don't test or benchmark the tools.
- **`state = verified`** in the free-tier file means the row names its source pricing page and we saved a snapshot of that page when we read it. It doesn't mean a person used the product.
- **Price re-checks** compare two reads of the same plan. `result` is `no change`, `changed`, or `held`. `held` means the later read fell during a sale, so we don't count it as a price change until a later read confirms it.
- **Graveyard and renames rows** cite the evidence we found when we re-checked: the vendor's own notice, a redirect, or a dead site.

The research and drafting are AI-assisted. A person reads the pages before they go live. If a row is wrong, open an issue or use the [contact page](https://www.aitools-directory.com/contact/), and we'll fix it and note the change.

## Updates

We add a new price re-check file each month and refresh the other three when their pages change. File names for the graveyard, renames and free-tier data stay the same, so links keep working. See `CHANGELOG.md`.

## Licence

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). You can reuse and adapt the data, including commercially. Credit "AI Tools Directory" and link to https://www.aitools-directory.com/ or to the page for the file you used.
