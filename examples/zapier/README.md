# Zapier

Zapier cannot call an Actor synchronously for long runs, so use the async pattern:

1. **Webhooks by Zapier → POST**
   `https://api.apify.com/v2/acts/toned_composer_6a3~broken-link-checker/runs?token=<TOKEN>`
   with the input JSON as body. The response contains `data.id` (the run ID).
2. **Delay** (2–5 minutes, depending on size).
3. **Webhooks → GET** `https://api.apify.com/v2/actor-runs/<runId>/dataset/items?token=<TOKEN>`
   and continue with your filter/notification steps.

For scheduled monitoring, prefer an Apify **task schedule** plus the Zapier *Webhook* trigger on
run completion instead of polling.
