#!/usr/bin/env bash
# Check a list of URLs and print only the problems.
set -euo pipefail

curl -s "https://api.apify.com/v2/acts/toned_composer_6a3~broken-link-checker/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"urls":["https://example.com","https://example.com/definitely-missing"],"timeoutSec":20}' \
| jq -r '.[] | select(.status != "ok") | "\(.statusCode) \(.url)"'
