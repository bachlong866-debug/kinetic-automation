"""Fail a deploy when a page keeps a stale canonical or a leftover noindex.

Usage: python migration_gate.py migration.json
Input file: {"checks": [{"sourceUrl": "...", "expectedCanonical": "..."}]}
"""
import json
import os
import sys

from apify_client import ApifyClient

ACTOR = "toned_composer_6a3/migration-release-check"


def main() -> int:
    payload = json.load(open(sys.argv[1], encoding="utf-8"))
    client = ApifyClient(os.environ["APIFY_TOKEN"])

    run = client.actor(ACTOR).call(run_input=payload)
    checked, failed = 0, []
    for row in client.dataset(run["defaultDatasetId"]).iterate_items():
        checked += 1
        if row.get("verdict") == "fail":
            failed.append(row)

    for row in failed:
        print("FAIL", row["sourceUrl"], "| status", row.get("statusCode"),
              "| indexable", row.get("indexable"), "| canonical", row.get("canonical"),
              "| reasons", ",".join(row.get("reasons") or []))

    print(f"\n{len(failed)} of {checked} URLs failed")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
