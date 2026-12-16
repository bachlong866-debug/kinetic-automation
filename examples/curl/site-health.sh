#!/usr/bin/env bash
set -euo pipefail

curl -s "https://api.apify.com/v2/acts/toned_composer_6a3~site-health-checker/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"domains":["example.com","expired.badssl.com"],"timeoutSec":20}' \
| jq -r '.[] | "\(.verdict) \(.input) tls=\(.tls.daysLeft // "-")d \(.reasons // [])"'
