"""Check every URL in a sitemap and print the broken ones.

Usage: python check_links.py https://example.com/sitemap.xml
"""
import os
import sys

from apify_client import ApifyClient

ACTOR = "toned_composer_6a3/broken-link-checker"


def main() -> int:
    sitemap = sys.argv[1] if len(sys.argv) > 1 else "https://example.com/sitemap.xml"
    client = ApifyClient(os.environ["APIFY_TOKEN"])

    run = client.actor(ACTOR).call(run_input={
        "sitemapUrls": [sitemap],
        "maxUrls": 2000,
        "timeoutSec": 20,
    })

    broken = 0
    for row in client.dataset(run["defaultDatasetId"]).iterate_items():
        if row.get("type") == "sitemap-error":
            print("sitemap error:", row)
            continue
        if row.get("status") != "ok":
            broken += 1
            print(f"{row.get('statusCode')!s:>4} {row['url']}  status={row.get('status')} hops={row.get('hops')}")

    print(f"\n{broken} problem URLs · run {run['id']}")
    return 1 if broken else 0


if __name__ == "__main__":
    raise SystemExit(main())
