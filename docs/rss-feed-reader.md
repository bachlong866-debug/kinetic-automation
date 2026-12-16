# RSS Feed Reader & RSS to JSON

Apify Actor: `toned_composer_6a3/rss-atom-feed-reader`
Store page: https://apify.com/toned_composer_6a3/rss-atom-feed-reader


<video controls playsinline preload="none" width="100%" poster="video/rss-atom-feed-reader.jpg"><source src="video/rss-atom-feed-reader.mp4" type="video/mp4">Your browser does not support the video tag.</video>
*25-second run on real data. No sound needed to follow it.*

Reads RSS 2.0, Atom 1.0 and JSON Feed 1.1 and writes one dataset row per entry. Remembers what it
already returned, so a scheduled run only gives you new items.

## Input

```json
{
  "feedUrls": ["https://github.blog/feed/", "https://hnrss.org/frontpage"],
  "maxItemsPerFeed": 50,
  "onlyNewSinceLastRun": true
}
```

If you pass a normal web page URL, the Actor follows `<link rel="alternate" type="application/rss+xml">`
autodiscovery once.

## Output

```json
{
  "feedUrl": "https://github.blog/feed/",
  "title": "GitHub availability report: November 2026",
  "link": "https://github.blog/news-insights/company-news/github-availability-report-november-2026/",
  "publishedAt": "2026-12-15T16:00:00.000Z",
  "author": "GitHub Staff",
  "categories": ["news-insights"],
  "id": "https://github.blog/?p=123456",
  "feedTitle": "GitHub Blog",
  "feedType": "rss2",
  "source": "https://github.blog/feed/",
  "isNew": true,
  "fetchedAt": "2026-12-16T07:22:04.120Z",
  "charged": true,
  "summary": "Plain-text summary of the entry..."
}
```

## Dedupe state

Seen GUIDs are stored per feed in the run's key-value store. With `onlyNewSinceLastRun: true`
you must keep the same store between runs — either use a named store or run on a schedule from
the same Actor task.

## Typical pipelines

- competitor news monitoring → digest email or Slack
- changelog aggregation for developer docs
- podcast/YouTube feed → transcript pipeline
- any feed → vector store for RAG

## Pricing

$0.001 per item written. Empty feeds and feeds that fail to parse cost nothing.
