# Broken Link Checker — bulk URL status & redirect chains

Apify Actor: `toned_composer_6a3/broken-link-checker`
Store page: https://apify.com/toned_composer_6a3/broken-link-checker


<video controls playsinline preload="none" width="100%" poster="video/broken-link-checker.jpg"><source src="video/broken-link-checker.mp4" type="video/mp4">Your browser does not support the video tag.</video>
*25-second run on real data. No sound needed to follow it.*

Finds dead links across thousands of URLs and explains *why* each one failed: status code,
full redirect chain, loops, hop limit and HTTPS downgrades.

## Input

| Field | Type | Default | Notes |
|---|---|---|---|
| `urls` | string[] | `[]` | Up to 10,000 public HTTP(S) URLs |
| `sitemapUrls` | string[] | `[]` | `sitemap.xml` or sitemap index; indexes are expanded two levels deep |
| `maxUrls` | integer | 1000 | Hard cap applied after sitemap expansion |
| `maxHops` | integer | 10 | Redirect hops before the run marks a loop |
| `timeoutSec` | integer | 15 | Per-request timeout, 1–60 |
| `followRedirects` | boolean | true | Set to false to report the first response only |
| `userAgent` | string | `RedirectStatusAuditor/1.0` | Printable ASCII only |

If both `urls` and `sitemapUrls` are given, the two sets are merged and deduplicated.

## Output

One row per URL, plus `sitemap-error` rows when a sitemap could not be read.

```json
{
  "url": "https://example.com/old-page",
  "finalUrl": "https://example.com/new-page",
  "statusCode": 200,
  "status": "ok",
  "hops": 1,
  "chain": [
    {"hop": 0, "url": "https://example.com/old-page", "statusCode": 301, "location": "https://example.com/new-page"},
    {"hop": 1, "url": "https://example.com/new-page", "statusCode": 200}
  ],
  "downgrade": false,
  "httpsUpgrade": false,
  "redirectLoop": false,
  "elapsedMs": 214,
  "charged": true,
  "error": null
}
```

`status` is one of `ok`, `redirect`, `error`, `blocked`, `unknown`. Always branch on `status` or
`statusCode`, not on the presence of a field.

## What counts as a problem

- `status` non-2xx / non-3xx (404, 410, 500 …)
- redirect chain longer than `maxHops`, or a URL visited twice (loop)
- `https → http` downgrade anywhere in the chain
- `4xx/5xx` on the final URL even when the first response was a redirect

## Sitemap mode

```json
{ "sitemapUrls": ["https://example.com/sitemap.xml"], "maxUrls": 2000 }
```

Index files (`<sitemapindex>`) are followed two levels deep, `<loc>` values are decoded and
deduplicated. A sitemap that returns 404 or invalid XML produces a `sitemap-error` row and the
run still finishes with a summary instead of failing.

## Pricing

$0.002 per audited URL. Rows with `charged: false` are free: SSRF-blocked targets, timeouts and
invalid input.
