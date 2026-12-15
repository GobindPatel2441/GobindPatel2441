"""
Zero-dependency automated GitHub Contribution Telemetry Updater for @GobindPatel2441.
Fetches the live 53-week GitHub contribution calendar, updates
assets/contribution/contributions-data.json, and recompiles the dark/light
neural contribution matrix SVGs.
"""

from __future__ import annotations
import json
from pathlib import Path
import re
import sys
import urllib.request

SCRIPT_DIR = Path(__file__).resolve().parent
ROOT_DIR = SCRIPT_DIR.parent
DATA_FILE = ROOT_DIR / "assets" / "contribution" / "contributions-data.json"
sys.path.insert(0, str(SCRIPT_DIR))

from generate_assets import build_neural_heatmap, write_pair

GITHUB_USER = "GobindPatel2441"


def fetch_contribution_days(username: str = GITHUB_USER) -> list[dict[str, int | str]]:
    url = f"https://github.com/users/{username}/contributions"
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "GobindPatel2441-Profile-Telemetry-Sync/1.0",
            "Accept": "text/html",
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        html_body = resp.read().decode("utf-8", errors="replace")

    pattern = re.compile(r'data-date="([0-9]{4}-[0-9]{2}-[0-9]{2})"[^>]*data-level="([0-4])"')
    by_date: dict[str, int] = {}
    for dt_str, lvl_str in pattern.findall(html_body):
        by_date[dt_str] = int(lvl_str)

    if not by_date:
        raise RuntimeError(f"No contribution cells parsed from {url}")

    return [{"date": k, "level": by_date[k]} for k in sorted(by_date.keys())]


def main() -> None:
    days = fetch_contribution_days()
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    DATA_FILE.write_text(json.dumps(days, indent=2) + "\n", encoding="utf-8")
    write_pair(
        "contribution/neural-heatmap",
        lambda theme: build_neural_heatmap(theme, days_data=days),
    )
    active = sum(1 for d in days if int(d["level"]) > 0)
    print(f"Synced {len(days)} days ({active} active days) -> neural-heatmap(.svg / -light.svg)")


if __name__ == "__main__":
    main()
