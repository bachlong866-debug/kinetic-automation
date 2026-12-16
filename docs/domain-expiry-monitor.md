# Domain Expiry Monitor — RDAP, DNS & TLS

Keeps a watchlist of client domains from quietly lapsing. Registration data comes from RDAP,
the IETF successor to port-43 WHOIS: HTTP/JSON, no captcha, no scraping.


<video controls playsinline preload="none" width="100%" poster="video/domain-expiry-monitor.jpg"><source src="video/domain-expiry-monitor.mp4" type="video/mp4">Your browser does not support the video tag.</video>
*25-second run on real data. No sound needed to follow it.*

- Actor: <https://apify.com/toned_composer_6a3/domain-expiry-monitor>
- Price: **$0.003 per domain with a verdict**; `unknown` results are free.

## Input

| Field | Type | Default | Notes |
|---|---|---|---|
| `domains` | array of strings | required | Up to 500. Bare domains, URLs or `user@host/path` are normalised to the registrable host. IP literals are rejected. |
| `checks` | array of strings | `["rdap","dns","tls"]` | `rdap` = registrar, dates, registry status, nameservers. `dns` = A/AAAA/MX/NS. `tls` = certificate issuer, validity, hostname match. |
| `warnDays` | integer | `30` | Domains expiring within this window become `warn`. |
| `timeoutSec` | integer | `20` | Per-domain budget across all enabled checks (max 60). |
| `maxDomains` | integer | `200` | Process the first N entries (hard cap 500). |

```json
{
  "domains": ["example.com", "github.com", "https://shop.example.org"],
  "checks": ["rdap", "dns", "tls"],
  "warnDays": 30
}
```

## Output

```json
{
  "input": "github.com",
  "domain": "github.com",
  "registrar": "MarkMonitor Inc.",
  "registeredAt": "2007-10-09T18:20:50.000Z",
  "expiresAt": "2028-10-09T18:20:50.000Z",
  "daysLeft": 663,
  "registryStatus": ["clientDeleteProhibited", "clientTransferProhibited"],
  "nameservers": ["DNS1.P08.NSONE.NET"],
  "dns": {"a": ["140.82.112.3"], "mx": ["10 aspmx.l.google.com"], "ns": ["dns1.p08.nsone.net"]},
  "tls": {"issuer": "DigiCert Inc", "daysLeft": 187, "protocol": "TLSv1.3", "hostnameMatch": true},
  "verdict": "healthy",
  "reasons": [],
  "chargeable": true,
  "checkedAt": "2026-12-16T07:40:12.004Z"
}
```

## Verdict rules

| Verdict | Reasons |
|---|---|
| `critical` | `domain_expired`, `expires_within_7_days`, `registry_hold`, `not_registered`, `tls_expired`, `tls_hostname_mismatch`, `tls_self_signed` |
| `warn` | `expires_soon` (within `warnDays`), `expiry_unknown`, `no_a_record`, `no_https`, `tls_expiring_soon` |
| `healthy` | registered, expiry beyond `warnDays`, certificate valid |
| `unknown` | `invalid_domain`, `ip_not_supported`, `ssrf_blocked`, `rdap_unavailable`, `rdap_rate_limited`, `timeout`, `network_error` |

Only `healthy`, `warn` and `critical` rows are charged.

## Scheduling

Run daily at 06:00 with your client list. Alert when:

- `verdict == "critical"` and `daysLeft < 7` — renew immediately;
- `verdict == "warn"` for two consecutive runs — put it in the client report;
- `reasons` contains `registry_hold` — the registrar needs a transfer auth code or a payment.

Since `not_registered` is reported as `critical`, the same schedule also catches nameservers that
were pointed at a domain which has already dropped.
