#!/usr/bin/env bash
# Show domains expiring in the next 45 days.
set -euo pipefail
: "${APIFY_TOKEN:?set APIFY_TOKEN}"

curl -s "https://api.apify.com/v2/acts/toned_composer_6a3~domain-expiry-monitor/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"domains":["example.com","github.com"],"warnDays":45}' \
| jq -r '.[] | select(.verdict != "healthy") | "\(.verdict)\t\(.domain)\t\(.daysLeft // "?")"'
