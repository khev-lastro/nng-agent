#!/usr/bin/env python3
"""
update-articles.py — Refresh the NNg articles index.

Run this monthly (or on demand) to discover new NNg articles published since
the last crawl, append them to references/nng-articles-index.md, and flag
articles that have moved or 404'd so the index doesn't go stale.

This script does NOT scrape article body text — only titles and URLs from the
NNg topic pages. Body text remains pull-on-demand via WebFetch when a review
needs the article. This respects copyright and keeps the index small.

Usage:
    python3 update-articles.py                 # discover new articles, dry-run
    python3 update-articles.py --apply         # write changes to the index
    python3 update-articles.py --check-stale   # also check existing URLs for 404s

Designed to be invoked by a Claude Code agent during the monthly self-review
or by hand. The script does not require any API keys.
"""

from __future__ import annotations

import argparse
import datetime
import re
import sys
import urllib.error
import urllib.request
from html.parser import HTMLParser
from pathlib import Path
from typing import Iterable

INDEX_PATH = Path(__file__).resolve().parent.parent / "references" / "nng-articles-index.md"

# Topic slugs that NNg actually publishes — keep in sync with the index categories.
TOPIC_SLUGS = [
    "information-architecture",
    "navigation",
    "forms",
    "data-tables",
    "dashboards",
    "mobile-and-tablet-design",
    "accessibility",
    "ai",
    "e-commerce",
    "content-strategy",
    "ux-writing",
    "visual-design",
    "interaction-design",
    "user-testing",
    "research-methods",
    "intranets",
    "enterprise-applications",
    "search",
    "errors-and-recovery",
    "trust-and-credibility",
    "psychology",
]

USER_AGENT = "Mozilla/5.0 (compatible; nng-agent/1.0; +local-skill)"
TIMEOUT = 20


class TopicPageParser(HTMLParser):
    """Pulls article links from a NNg topic page.

    NNg topic pages list articles as <a href="/articles/<slug>/"> elements.
    We collect (url, title) tuples by tracking the open <a> tag that points
    at /articles/.
    """

    def __init__(self) -> None:
        super().__init__()
        self._depth = 0
        self._current_href: str | None = None
        self._current_text: list[str] = []
        self.results: list[tuple[str, str]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag != "a":
            return
        href = next((v for k, v in attrs if k == "href" and v), None)
        if href and href.startswith("/articles/") and href != "/articles/":
            self._current_href = href
            self._current_text = []

    def handle_data(self, data: str) -> None:
        if self._current_href is not None:
            self._current_text.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag == "a" and self._current_href is not None:
            text = "".join(self._current_text).strip()
            if text:
                full_url = "https://www.nngroup.com" + self._current_href
                self.results.append((full_url, text))
            self._current_href = None
            self._current_text = []


def fetch(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
        charset = resp.headers.get_content_charset() or "utf-8"
        return resp.read().decode(charset, errors="replace")


def discover_topic_articles(slug: str) -> list[tuple[str, str]]:
    url = f"https://www.nngroup.com/topic/{slug}/"
    try:
        html = fetch(url)
    except urllib.error.HTTPError as exc:
        print(f"  [warn] topic /{slug}/ returned {exc.code}", file=sys.stderr)
        return []
    except Exception as exc:
        print(f"  [warn] topic /{slug}/ failed: {exc}", file=sys.stderr)
        return []
    parser = TopicPageParser()
    parser.feed(html)
    deduped: dict[str, str] = {}
    for url, title in parser.results:
        deduped.setdefault(url, title)
    return sorted(deduped.items())


def existing_urls(index_text: str) -> set[str]:
    return set(re.findall(r"https://www\.nngroup\.com/articles/[a-zA-Z0-9_\-/]+", index_text))


def url_is_alive(url: str) -> bool:
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            return 200 <= resp.status < 400
    except urllib.error.HTTPError as exc:
        return exc.code in (301, 302, 303, 307, 308)
    except Exception:
        return False


def main(argv: Iterable[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--apply", action="store_true", help="Append discovered new articles to the index file.")
    p.add_argument("--check-stale", action="store_true", help="Check that existing URLs in the index still resolve.")
    p.add_argument("--topics", nargs="*", help="Subset of topic slugs to crawl (defaults to all).")
    args = p.parse_args(list(argv) if argv is not None else None)

    if not INDEX_PATH.exists():
        print(f"Index not found at {INDEX_PATH}", file=sys.stderr)
        return 1

    index_text = INDEX_PATH.read_text(encoding="utf-8")
    known = existing_urls(index_text)
    print(f"Index has {len(known)} known article URLs.")

    topics = args.topics or TOPIC_SLUGS
    new_findings: list[tuple[str, str, str]] = []  # (slug, url, title)

    for slug in topics:
        print(f"Crawling topic: {slug}")
        for url, title in discover_topic_articles(slug):
            if url not in known:
                new_findings.append((slug, url, title))

    print(f"\nDiscovered {len(new_findings)} new article(s) not in the index.")
    for slug, url, title in new_findings:
        print(f"  [{slug}] {title}\n    {url}")

    if args.check_stale:
        print("\nChecking existing index URLs for 404s ...")
        dead = [u for u in sorted(known) if not url_is_alive(u)]
        print(f"  {len(dead)} URL(s) failed:")
        for u in dead:
            print(f"    {u}")
    else:
        dead = []

    if args.apply and new_findings:
        today = datetime.date.today().isoformat()
        appendix = ["", "", f"## Newly discovered ({today}) — needs categorization", ""]
        for slug, url, title in new_findings:
            appendix.append(f"- [G?] [{title}]({url}) — discovered under topic `{slug}`; review and re-bucket.")
        new_text = index_text.rstrip() + "\n" + "\n".join(appendix) + "\n"
        INDEX_PATH.write_text(new_text, encoding="utf-8")
        print(f"\nAppended {len(new_findings)} entries to {INDEX_PATH}")

    if args.apply and dead:
        # Don't auto-edit; just emit a stale-list file so the user can address it.
        stale_path = INDEX_PATH.with_name("stale-urls.md")
        stale_path.write_text("# Stale URLs in nng-articles-index.md\n\n" + "\n".join(f"- {u}" for u in dead) + "\n", encoding="utf-8")
        print(f"Wrote stale-URL list to {stale_path}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
