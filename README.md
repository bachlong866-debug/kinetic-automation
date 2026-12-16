# Kinetic Automation — Apify Actors

Small, reliable, pay-per-result web utilities for developers, SEO teams and AI agents.
No headless browser, no logins, no cookies. Every Actor blocks private and link-local
targets, so it is safe to call from scripts, schedulers and agents.

| Actor | What it solves | Pricing |
|---|---|---|
| [Broken Link Checker](https://apify.com/toned_composer_6a3/broken-link-checker) ([docs](docs/broken-link-checker.md)) | Finds 404/410 dead links, traces 301/302/307/308 chains, redirect loops and HTTPS downgrades. Accepts a URL list **or a `sitemap.xml`**. | $0.002 per URL |
| [Site Migration Checker](https://apify.com/toned_composer_6a3/migration-release-check) ([docs](docs/site-migration-checker.md)) | Audits canonical tags, `noindex` (meta + `X-Robots-Tag`) and redirect chains after a domain, CMS or hosting migration. | $0.002 per URL |
| [Site Health Checker](https://apify.com/toned_composer_6a3/site-health-checker) ([docs](docs/site-health-checker.md)) | One verdict per domain from HTTP status, redirects, TLS expiry, DNS records and security headers. | $0.003 per domain |
| [RSS Feed Reader](https://apify.com/toned_composer_6a3/rss-atom-feed-reader) ([docs](docs/rss-feed-reader.md)) | Converts RSS 2.0, Atom 1.0 and JSON Feed into clean dataset rows, deduplicated between scheduled runs. | $0.001 per item |
| [Domain Expiry Monitor](https://apify.com/toned_composer_6a3/domain-expiry-monitor) ([docs](docs/domain-expiry-monitor.md)) | Registration, expiration and registry status via RDAP, plus DNS and TLS, so a client domain never lapses unnoticed. | $0.003 per domain |

Unreachable, unresolvable or blocked targets are **free** — you pay only for results.

## Quick start

### Python

```bash
pip install apify-client
```

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")

run = client.actor("toned_composer_6a3/broken-link-checker").call(run_input={
    "sitemapUrls": ["https://example.com/sitemap.xml"],
    "maxUrls": 2000,
})

for row in client.dataset(run["defaultDatasetId"]).iterate_items():
    if row["status"] != "ok":
        print(row["statusCode"], row["url"], row["status"])
```

### JavaScript / TypeScript

```bash
npm install apify-client
```

```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const run = await client.actor('toned_composer_6a3/site-health-checker').call({
  domains: ['example.com', 'expired.badssl.com'],
  checks: ['status', 'redirects', 'tls', 'dns', 'headers'],
});

const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const row of items.filter((r) => r.verdict === 'critical')) {
  console.log(row.input, row.reasons);
}
```

### cURL

```bash
curl -s "https://api.apify.com/v2/acts/toned_composer_6a3~broken-link-checker/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"urls":["https://example.com","https://example.com/missing"],"timeoutSec":20}'
```

## Common workflows

- **Nightly dead-link sweep** — schedule the Broken Link Checker against your sitemap at 02:00, post failures to Slack. See [`examples/github-actions/link-check.yml`](examples/github-actions/link-check.yml).
- **Post-migration QA** — run the Site Migration Checker on the old URL list the day after deploy, fail the release if any page keeps a stale canonical.
- **Certificate watchlist** — feed a list of client domains to the Site Health Checker daily and alert when `daysLeft` drops below 21.
- **Content pipeline** — pull competitor RSS feeds into a dataset, dedupe between runs, and hand new items to your digest generator.
- **Domain renewal watchlist** — daily Domain Expiry Monitor run; alert at `daysLeft < 30` and on `registry_hold`.
- **AI agents** — all five Actors are callable through the [Apify MCP server](https://docs.apify.com/platform/integrations/mcp), so Claude, Cursor or any MCP client can check links and feeds as a tool.

## Documentation

- [`docs/broken-link-checker.md`](docs/broken-link-checker.md) — inputs, outputs, redirect handling, sitemap expansion
- [`docs/site-migration-checker.md`](docs/site-migration-checker.md) — canonical/noindex semantics and CI usage
- [`docs/site-health-checker.md`](docs/site-health-checker.md) — verdict rules, TLS/DNS/header fields
- [`docs/rss-feed-reader.md`](docs/rss-feed-reader.md) — feed formats, dedupe state, scheduling
- [`docs/domain-expiry-monitor.md`](docs/domain-expiry-monitor.md) — RDAP fields, verdict rules, renewal playbook
- [`docs/keywords.md`](docs/keywords.md) — the searches these Actors are built to answer

## Pricing model

Pay-per-result (PPE). A run never charges for a URL it could not audit, and dataset rows are
written even when a charge is declined, so your report is never silently empty.

## Support

Open an issue in this repository with the Actor name, the run ID and the input you used
(minus anything sensitive). We usually reply within two business days.

## License

Documentation and example code in this repository are MIT licensed. The Actors themselves run
on Apify infrastructure; their source is not distributed here.
