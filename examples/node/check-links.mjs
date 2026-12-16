import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const run = await client.actor('toned_composer_6a3/broken-link-checker').call({
  urls: ['https://example.com', 'https://example.com/definitely-missing'],
  maxHops: 10,
  timeoutSec: 20,
});

const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const row of items.filter((r) => r.status !== 'ok')) {
  console.log(row.statusCode, row.url, 'hops=' + row.hops);
}
