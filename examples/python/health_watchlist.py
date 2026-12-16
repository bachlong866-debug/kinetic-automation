"""Daily certificate + header watchlist.

Usage: python health_watchlist.py domains.txt
Each line: a bare domain or URL. Prints domains that need attention.
"""
import os
import sys

from apify_client import ApifyClient

ACTOR = "toned_composer_6a3/site-health-checker"


def main() -> int:
    domains = [line.strip() for line in open(sys.argv[1], encoding="utf-8") if line.strip()]
    client = ApifyClient(os.environ["APIFY_TOKEN"])

    run = client.actor(ACTOR).call(run_input={
        "domains": domains,
        "checks": ["status", "redirects", "tls", "dns", "headers"],
        "maxDomains": 200,
    })

    for row in client.dataset(run["defaultDatasetId"]).iterate_items():
        days = (row.get("tls") or {}).get("daysLeft")
        if row.get("verdict") != "healthy":
            print(f"{row['verdict']:8} {row['input']:35} tls_days={days} reasons={row.get('reasons')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
