# Site Health Checker — SSL, DNS & security headers

Apify Actor: `toned_composer_6a3/site-health-checker`
Store page: https://apify.com/toned_composer_6a3/site-health-checker


<video controls playsinline preload="none" width="100%" poster="video/site-health-checker.jpg"><source src="video/site-health-checker.mp4" type="video/mp4">Your browser does not support the video tag.</video>
*25-second run on real data. No sound needed to follow it.*

Batch audit of up to 200 domains per run: HTTP status, redirects, TLS certificate, DNS records
and security headers, condensed into one `healthy` / `warn` / `critical` verdict.

## Input

```json
{
  "domains": ["example.com", "https://shop.example.com/path", "expired.badssl.com"],
  "checks": ["status", "redirects", "tls", "dns", "headers"],
  "timeoutSec": 20,
  "maxDomains": 200
}
```

Bare domains are checked over HTTPS. Private, loopback and link-local addresses are blocked
(SSRF protection), so the Actor is safe to expose to other agents.

## Output

```json
{
  "input": "example.com",
  "finalUrl": "https://example.com/",
  "statusCode": 200,
  "tls": {"valid": true, "issuer": "SSL Corporation", "daysLeft": 69, "protocol": "TLSv1.3", "hostnameMatch": true},
  "dns": {"a": ["104.20.23.154"], "aaaa": ["2606:4700:10::6814:179a"], "mx": ["0 ."], "ns": ["elliott.ns.cloudflare.com"]},
  "headers": {"hsts": false, "csp": false, "xContentTypeOptions": false, "server": "cloudflare"},
  "verdict": "warn",
  "ok": true,
  "reasons": ["no_hsts"],
  "chargeable": true,
  "checkedAt": "2026-12-16T07:20:11.482Z"
}
```

## Verdict rules

| Verdict | When |
|---|---|
| `critical` | certificate expired / hostname mismatch / self-signed, DNS failure, status ≥ 400 |
| `warn` | certificate expires in under 30 days, missing HSTS or CSP, redirect loop, slow response |
| `healthy` | 2xx, valid certificate with more than 30 days left, HSTS and CSP present |
| `unknown` | blocked, timed out or unresolvable — always free |

## Monitoring recipe

Schedule daily, keep a key-value store of first-seen dates, and alert when `tls.daysLeft < 21`
or `verdict != healthy` for two consecutive runs (avoids flapping).

## Pricing

$0.003 per domain with a verdict. `unknown` rows cost nothing.
