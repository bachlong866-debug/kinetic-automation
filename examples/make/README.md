# Make (Integromat)

1. Add an **HTTP > Make a request** module.
2. URL: `https://api.apify.com/v2/acts/toned_composer_6a3~site-health-checker/run-sync-get-dataset-items`
3. Method: POST, Body type: JSON, Body:

```json
{"domains": ["example.com"], "checks": ["status", "tls", "headers"]}
```

4. Add header `Authorization: Bearer <APIFY_TOKEN>` or append `?token=<APIFY_TOKEN>`.
5. Map the response array into an Iterator and filter `verdict != healthy`.

Timeouts: keep runs small (a few hundred URLs) because Make caps module execution time.
