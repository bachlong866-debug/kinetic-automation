# n8n

Two ways to use these Actors in n8n:

1. **HTTP Request node** (works on every plan) — POST to
   `https://api.apify.com/v2/acts/toned_composer_6a3~broken-link-checker/run-sync-get-dataset-items?token=...`
   with the JSON input as body, authentication *None* (the token is in the URL) or
   *Header Auth* with `Authorization: Bearer <token>` on the async endpoint.
2. **Apify node** — install the Apify community node, pick the Actor by name and map the input
   fields with an expression.

Typical flow: *Cron → Apify (Broken Link Checker, sitemapUrls) → Filter (ok = false) → Slack*.
Keep `maxUrls` low (500–1000) for interactive flows so a single execution stays under the default
timeout.
