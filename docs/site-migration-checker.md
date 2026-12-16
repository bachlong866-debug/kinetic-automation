# Site Migration Checker — canonical, noindex & redirects

Apify Actor: `toned_composer_6a3/migration-release-check`
Store page: https://apify.com/toned_composer_6a3/migration-release-check


<video controls playsinline preload="none" width="100%" poster="video/migration-release-check.jpg"><source src="video/migration-release-check.mp4" type="video/mp4">Your browser does not support the video tag.</video>
*25-second run on real data. No sound needed to follow it.*

Built for the day after a replatform: it answers one question per URL — *will this page keep its
SEO value on the new site?*

## Input

```json
{
  "checks": [
    { "sourceUrl": "https://old.example.com/pricing" },
    { "sourceUrl": "https://old.example.com/blog/post", "expectedCanonical": "https://new.example.com/blog/post" }
  ],
  "timeoutSec": 20
}
```

`expectedCanonical` is optional. When present, the row reports whether the page points at it.

## Output

```json
{
  "id": null,
  "sourceUrl": "https://old.example.com/pricing",
  "finalUrl": "https://new.example.com/pricing",
  "statusCode": 200,
  "verdict": "pass",
  "reasons": [],
  "info": [],
  "canonical": "https://new.example.com/pricing",
  "indexable": true,
  "hops": [
    {"url": "https://old.example.com/pricing", "status": 301},
    {"url": "https://new.example.com/pricing", "status": 200}
  ],
  "durationMs": 136,
  "index": 0
}
```

`verdict` is `pass`, `fail` or `unknown` (blocked, timeout, network error). `canonical` and
`indexable` are present only when the body was fetched and is HTML.

`reasons` carries machine-readable codes: `canonical_missing`, `canonical_mismatch`,
`invalid_canonical`, `http_404`, `redirect_loop`, `too_many_redirects`, `final_url_mismatch`,
`expected_indexable_but_noindex`, `expected_noindex_but_indexable`. `info` carries neutral notes
such as `noindex` or `bot_specific_noindex` — informational, not a failure.

A page counts as failed when the final status is not 2xx, when `noindex` survives on a page that
should be indexed, or when the canonical is missing, malformed or points away from the final URL.

## Fail conditions

- final status not 2xx
- `noindex` present on a page that should be indexed
- canonical missing, or pointing somewhere other than the final URL
- unexpected redirect (final URL differs from the source and you did not ask for a redirect)

## CI usage

Run it after deploy and fail the pipeline when any row has `verdict: "fail"`:

```bash
python examples/python/migration_gate.py --input migration.json
```

## Pricing

$0.002 per URL checked; blocked or unresolvable inputs are free.
