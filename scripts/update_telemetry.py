"""
Refresh Gobind Patel's GitHub contribution matrix from the public GitHub profile page.
Fetches daily contribution levels and GitHub's displayed last-year contribution total,
regenerates both theme SVGs, and bumps README image URLs to avoid stale image caching.
"""
from __future__ import annotations
from datetime import datetime, timezone
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
import urllib.request

SCRIPT_DIR = Path(__file__).resolve().parent
ROOT_DIR = SCRIPT_DIR.parent
DATA_FILE = ROOT_DIR / "assets" / "contribution" / "contributions-data.json"
README_FILE = ROOT_DIR / "README.md"
sys.path.insert(0, str(SCRIPT_DIR))
from generate_assets import build_neural_heatmap, write_pair

GITHUB_USER = "GobindPatel2441"
CONTRIBUTIONS_URL = f"https://github.com/users/{GITHUB_USER}/contributions"


class ContributionPageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.days: dict[str, int] = {}
        self.text_parts: list[str] = []

    def handle_starttag(self, tag: str, attrs) -> None:
        attr = dict(attrs)
        date, level = attr.get("data-date"), attr.get("data-level")
        if date and level is not None and re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
            if level.isdigit() and 0 <= int(level) <= 4:
                self.days[date] = int(level)

    def handle_data(self, data: str) -> None:
        if data.strip():
            self.text_parts.append(data.strip())


def fetch_contribution_data() -> tuple[list[dict[str, int | str]], int]:
    request = urllib.request.Request(
        CONTRIBUTIONS_URL,
        headers={
            "User-Agent": "Mozilla/5.0 (compatible; GobindPatelProfileTelemetry/2.0)",
            "Accept": "text/html",
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        html = response.read().decode("utf-8", errors="replace")

    parser = ContributionPageParser()
    parser.feed(html)
    if len(parser.days) < 300:
        raise RuntimeError(
            f"GitHub returned only {len(parser.days)} contribution dates; "
            "refusing to overwrite the last known-good visualization."
        )

    page_text = " ".join(parser.text_parts)
    total_match = re.search(
        r"([\d,]+)\s+contributions?\s+in\s+the\s+last\s+year",
        page_text,
        flags=re.IGNORECASE,
    )
    if not total_match:
        stripped = re.sub(r"<[^>]+>", " ", html)
        stripped = re.sub(r"\s+", " ", stripped)
        total_match = re.search(
            r"([\d,]+)\s+contributions?\s+in\s+the\s+last\s+year",
            stripped,
            flags=re.IGNORECASE,
        )
    if not total_match:
        raise RuntimeError(
            "Could not read GitHub's displayed last-year contribution total; "
            "refusing to publish a misleading count."
        )

    total = int(total_match.group(1).replace(",", ""))
    days = [{"date": date, "level": parser.days[date]} for date in sorted(parser.days)]
    latest_date = datetime.strptime(days[-1]["date"], "%Y-%m-%d").date()
    today_utc = datetime.now(timezone.utc).date()
    if (today_utc - latest_date).days > 2:
        raise RuntimeError(
            f"Contribution calendar is stale (latest date {latest_date}); "
            "refusing to publish stale data."
        )
    return days, total


def update_readme_cache_version(version: str) -> None:
    readme = README_FILE.read_text(encoding="utf-8")
    pattern = r'(\./assets/contribution/neural-heatmap(?:-light)?\.svg)(?:\?v=[^"\s]+)?'
    updated, replacements = re.subn(
        pattern, lambda match: f"{match.group(1)}?v={version}", readme
    )
    if replacements < 2:
        raise RuntimeError(
            "Expected dark and light neural heatmap references in README.md; "
            "cache version was not updated."
        )
    README_FILE.write_text(updated, encoding="utf-8")


def main() -> None:
    days, total = fetch_contribution_data()
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    DATA_FILE.write_text(json.dumps(days, indent=2) + "\n", encoding="utf-8")
    write_pair(
        "contribution/neural-heatmap",
        lambda theme: build_neural_heatmap(
            theme, days_data=days, total_contributions=total
        ),
    )
    version = datetime.now(timezone.utc).strftime("%Y%m%d%H%M")
    update_readme_cache_version(version)
    active_days = sum(1 for day in days if int(day["level"]) > 0)
    print(
        f"Refreshed {len(days)} dates; {total} total contributions; "
        f"{active_days} active days; image cache version {version}."
    )


if __name__ == "__main__":
    main()
