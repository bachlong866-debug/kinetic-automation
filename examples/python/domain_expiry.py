"""Check a client watchlist for domains that are about to lapse.

pip install apify-client
export APIFY_TOKEN=...
python domain_expiry.py
"""

import os
import sys

from apify_client import ApifyClient

ACTOR = "toned_composer_6a3/domain-expiry-monitor"

WATCHLIST = [
    "example.com",
    "github.com",
    "anthropic.com",
]


def main() -> int:
    client = ApifyClient(os.environ["APIFY_TOKEN"])
    run = client.actor(ACTOR).call(run_input={
        "domains": WATCHLIST,
        "checks": ["rdap", "dns", "tls"],
        "warnDays": 45,
        "maxDomains": 200,
    })

    rows = list(client.dataset(run["defaultDatasetId"]).iterate_items())
    expiring = [row for row in rows if row.get("verdict") in {"warn", "critical"}]

    for row in sorted(expiring, key=lambda r: (r.get("daysLeft") is None, r.get("daysLeft") or 0)):
        print(f"{row['verdict'].upper():8} {row['domain']}  days={row.get('daysLeft')} "
              f"reason={','.join(row.get('reasons') or [])}")

    print(f"\n{len(expiring)} of {len(rows)} domains need attention")
    return 1 if any(r["verdict"] == "critical" for r in rows) else 0


if __name__ == "__main__":
    sys.exit(main())
