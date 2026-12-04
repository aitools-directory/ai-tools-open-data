"""Copy the current CSVs from aitools-directory.com into this repository.

Each data page on the site links the CSV it publishes. This script reads those
pages, downloads each linked CSV, and writes it under data/ with a stable name.
It then rewrites the file table in README.md and adds a CHANGELOG line for every
file that changed. If nothing changed, it changes nothing.

Standard library only. Run from the repository root:  python3 scripts/sync.py
"""
import csv, datetime, io, json, re, sys, time, urllib.request
from pathlib import Path

SITE = "https://www.aitools-directory.com"
UA = "aitools-open-data-sync/1.0 (+https://github.com/aitools-directory/ai-tools-open-data)"
ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

# Pages whose CSV keeps one stable file name here.
FIXED = [
    dict(page=f"{SITE}/ai-tool-graveyard/", prefix="ai-tool-graveyard", out="ai-tool-graveyard.csv",
         label="AI Tool Graveyard",
         what="AI tools that shut down, were retired after an acquisition, or whose website is gone or broken"),
    dict(page=f"{SITE}/renamed-ai-tools/", prefix="renamed-ai-tools", out="renamed-ai-tools.csv",
         label="Renamed AI tools",
         what="AI tools that changed their name, with the old name, the new name and the evidence"),
    dict(page=f"{SITE}/free-tier/", prefix="free-tier-limits", out="free-tier-limits.csv",
         label="Free-tier index",
         what="Free-plan limits for AI tools, one row per limit"),
    dict(page=f"{SITE}/ai-vs-human-employee-cost/", prefix="ai-vs-human-employee-cost", out="ai-vs-human-employee-cost.csv",
         label="AI vs human employee cost",
         what="Cost of one task done by an AI tool versus a US employee, one row per job"),
]
# Monthly price re-check posts: /blog/ai-tool-price-changes-<month>-<year>/, one file per month.
PRICE_POST = re.compile(r"/blog/ai-tool-price-changes-[a-z]+-\d{4}/$")
PRICE_CSV = re.compile(r"ai-tool-price-rechecks-(\d{4}-\d{2})")


def get(url, tries=3):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except Exception as e:
            if i == tries - 1:
                raise RuntimeError(f"{url}: {e}")
            time.sleep(5 * (i + 1))


def csv_links(html, prefix):
    pat = re.compile(r"https://www\.aitools-directory\.com/wp-content/uploads/\d{4}/\d{2}/(" + re.escape(prefix) + r"[^\"'\s<>]*\.csv)")
    found = {m.group(0) for m in pat.finditer(html)}
    return sorted(found)


def check_csv(raw, url):
    text = raw.decode("utf-8-sig")
    rows = list(csv.reader(io.StringIO(text)))
    if len(rows) < 2 or len(rows[0]) < 3:
        raise RuntimeError(f"{url}: does not look like a data CSV ({len(rows)} rows)")
    return len(rows) - 1


def sources():
    out = []
    for s in FIXED:
        html = get(s["page"]).decode("utf-8", "ignore")
        links = csv_links(html, s["prefix"])
        if len(links) != 1:
            raise RuntimeError(f"{s['page']}: expected 1 CSV link starting {s['prefix']}, found {links}")
        out.append(dict(s, csv=links[0]))
        time.sleep(1)
    posts = json.loads(get(f"{SITE}/wp-json/wp/v2/posts?search=ai%20tool%20price%20changes&per_page=50&_fields=link"))
    for p in sorted({p["link"] for p in posts if PRICE_POST.search(p["link"])}):
        html = get(p).decode("utf-8", "ignore")
        links = csv_links(html, "ai-tool-price-rechecks")
        if len(links) != 1:
            raise RuntimeError(f"{p}: expected 1 price re-check CSV link, found {links}")
        month = PRICE_CSV.search(links[0]).group(1)
        out.append(dict(page=p, csv=links[0], out=f"price-rechecks-{month}.csv",
                        label=f"AI tool price changes, {month}",
                        what="Paid-plan prices read twice from vendors' pricing pages to see what moved"))
        time.sleep(1)
    return out


def table(srcs):
    lines = ["| File | What it holds | Rows | Source file on the site | Page |", "|---|---|---|---|---|"]
    for s in srcs:
        lines.append(f"| `data/{s['out']}` | {s['what']} | {s['rows']} | `{s['csv'].rsplit('/', 1)[1]}` | [{s['label']}]({s['page']}) |")
    return "\n".join(lines)


def main():
    today = datetime.date.today().isoformat()
    DATA.mkdir(exist_ok=True)
    srcs, changed = sources(), []
    for s in srcs:
        raw = get(s["csv"])
        s["rows"] = check_csv(raw, s["csv"])
        dest = DATA / s["out"]
        if not dest.exists() or dest.read_bytes() != raw:
            dest.write_bytes(raw)
            changed.append(s)
        time.sleep(1)

    readme = ROOT / "README.md"
    t = readme.read_text()
    new = re.sub(r"(<!-- files:start -->\n).*?(\n<!-- files:end -->)",
                 lambda m: m.group(1) + table(srcs) + m.group(2), t, flags=re.S)
    if new != t and changed:
        readme.write_text(new)

    if changed:
        log = ROOT / "CHANGELOG.md"
        lines = log.read_text().split("\n")
        entry = [f"## {today} (sync)", ""] + [
            f"- `data/{s['out']}`: {s['rows']} rows, from `{s['csv'].rsplit('/', 1)[1]}`." for s in changed] + [""]
        lines[2:2] = entry  # after "# Changelog" and its blank line
        log.write_text("\n".join(lines))

    print(f"{len(srcs)} sources, {len(changed)} changed: " + ", ".join(s["out"] for s in changed))


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("SYNC FAILED:", e, file=sys.stderr)
        sys.exit(1)
