"""Refresh dynamic stats (commit count, years of Android, stars) and latest blog posts in README.md + stats SVGs.

Reads the shared snapshot produced by raghavsatyadev.github.io's `stats` branch (`github.json`)
and the portfolio Atom feed (`blog/feed.xml`). Pure stdlib, safe to run in GitHub Actions.
"""
import argparse
import datetime as dt
import json
import re
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

import gen_assets

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
STATS_URL = "https://raw.githubusercontent.com/raghavsatyadev/raghavsatyadev.github.io/stats/github.json"
FEED_URL = "https://raghavsatyadev.github.io/blog/feed.xml"
ANDROID_START = dt.date(2016, 8, 1)
USER_AGENT = "raghavsatyadev-profile-updater"


def fetch_text(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=20) as res:
        return res.read().decode("utf-8")


def compute_years() -> int:
    today = dt.date.today()
    return max(10, int((today - ANDROID_START).days // 365.2425))


def parse_blog_feed(xml_text: str, limit: int = 3) -> list[tuple[str, str, str]]:
    ns = {"a": "http://www.w3.org/2005/Atom"}
    root = ET.fromstring(xml_text)
    posts = []
    for entry in root.findall("a:entry", ns)[:limit]:
        title = (entry.findtext("a:title", "", ns) or "").strip()
        summary = (entry.findtext("a:summary", "", ns) or "").strip()
        link = ""
        for lnk in entry.findall("a:link", ns):
            href = lnk.attrib.get("href", "")
            if href and lnk.attrib.get("rel", "alternate") == "alternate":
                link = href
                break
        if title and link:
            posts.append((title, link, summary))
    return posts


def update_readme(years: int, commits_label: str, moreapps_stars: int | None, posts: list[tuple[str, str, str]]):
    text = README.read_text(encoding="utf-8")

    # Update stats alt text
    new_alt = (
        f'{years} years of Android; {commits_label} commits with AI agents since September 2026 '
        f'(Claude Code, Antigravity, now T3 Code)'
    )
    text = re.sub(
        r'(<img alt=")[^"]*(" src="assets/stats-light\.svg")',
        rf"\g<1>{new_alt}\g<2>",
        text,
    )

    # Update MoreApps star count if available
    if moreapps_stars is not None and moreapps_stars > 0:
        text = re.sub(
            r'(\[MoreApps\]\(https://github\.com/raghavsatyadev/MoreApps\) ⭐ )\d+',
            rf"\g<1>{moreapps_stars}",
            text,
        )

    # Update Latest writing block from Atom feed
    if posts:
        lines = []
        for title, link, summary in posts:
            line = f"- [**{title}**]({link})"
            if summary:
                line += f": {summary}"
            lines.append(line)
        block = "<!-- BLOG-POSTS:START -->\n" + "\n".join(lines) + "\n<!-- BLOG-POSTS:END -->"
        text = re.sub(
            r"<!-- BLOG-POSTS:START -->.*?<!-- BLOG-POSTS:END -->",
            block,
            text,
            flags=re.DOTALL,
        )

    README.write_text(text, encoding="utf-8", newline="\n")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--stats", help="Optional local github.json path instead of fetching remote")
    parser.add_argument("--feed", help="Optional local feed.xml path instead of fetching remote")
    args = parser.parse_args()

    stats_data = {}
    try:
        raw = Path(args.stats).read_text(encoding="utf-8") if args.stats else fetch_text(STATS_URL)
        stats_data = json.loads(raw)
    except Exception as exc:
        print(f"Warning: could not load github.json ({exc}); keeping fallback commit count")

    years = int(stats_data.get("yearsOfAndroid") or compute_years())
    commits_label = stats_data.get("commitsLabel") or "1.7k+"
    moreapps_stars = (stats_data.get("repos") or {}).get("MoreApps", {}).get("stars")

    posts = []
    try:
        feed_xml = Path(args.feed).read_text(encoding="utf-8") if args.feed else fetch_text(FEED_URL)
        posts = parse_blog_feed(feed_xml, limit=3)
    except Exception as exc:
        print(f"Warning: could not load blog feed ({exc}); keeping existing writing section")

    gen_assets.OUT.mkdir(exist_ok=True)
    for name, theme in gen_assets.THEMES.items():
        (gen_assets.OUT / f"stats-{name}.svg").write_text(
            gen_assets.stats(theme, years=years, commits_label=commits_label),
            encoding="utf-8",
            newline="\n",
        )

    update_readme(years, commits_label, moreapps_stars, posts)
    print(f"Updated profile: {years} yrs, {commits_label} commits, {len(posts)} blog posts")


if __name__ == "__main__":
    main()
