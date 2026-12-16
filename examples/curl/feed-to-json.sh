#!/usr/bin/env bash
set -euo pipefail

curl -s "https://api.apify.com/v2/acts/toned_composer_6a3~rss-atom-feed-reader/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"feedUrls":["https://github.blog/feed/"],"maxItemsPerFeed":5}' > feed.json
jq -r '.[] | "\(.publishedAt) \(.title)"' feed.json
