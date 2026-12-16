import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const run = await client.actor('toned_composer_6a3/rss-atom-feed-reader').call({
  feedUrls: ['https://github.blog/feed/', 'https://hnrss.org/frontpage'],
  maxItemsPerFeed: 20,
  onlyNewSinceLastRun: true,
});

const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items.map((i) => `${i.publishedAt} ${i.title}`).join('\n'));
