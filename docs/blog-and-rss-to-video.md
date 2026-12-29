# Blog post and RSS feed to video

Send the link of an article as `idea`. The page is read, a new script of the length you ask for is written from it, and the finished short comes back.

## One article to one short

```bash
curl -s https://genmagic.co/api/v1/shorts \
  -H "Authorization: Bearer $GENMAGIC_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"idea": "https://example.com/blog/my-post", "duration": 30, "max_cost_cents": 200}'
```

A page that cannot be read answers `400` and costs nothing. Send the text of the article as `idea` instead.

## Every new post of an RSS or Atom feed, from the command line

The `genmagic` command follows a feed and remembers which posts are done, so run it as often as you like. The first run films only the newest post.

```bash
# What would it cost? Makes nothing.
npx genmagic feed https://example.com/feed.xml --estimate

# Film what is new, at most one post a run, never above $2 each
npx genmagic feed https://example.com/feed.xml --seconds 30 --limit 1 --max-cents 200 --dir shorts
```

## On GitHub Actions, every morning

```yaml
name: Blog to shorts
on:
  schedule:
    - cron: "17 8 * * *"
  workflow_dispatch:
concurrency: blog-to-shorts
permissions:
  contents: write
jobs:
  shorts:
    runs-on: ubuntu-latest
    timeout-minutes: 60
    steps:
      - uses: actions/checkout@v7
      - uses: founden-bot/blog-to-shorts@v1
        with:
          api-key: ${{ secrets.GENMAGIC_API_KEY }}
          feed: https://example.com/feed.xml
          seconds: 30
          max-cents: 200
```

Its settings and outputs: https://github.com/founden-bot/blog-to-shorts

## A whole list of links in Python

```python
import os, requests

BASE = "https://genmagic.co/api/v1"
HEADERS = {"Authorization": f"Bearer {os.environ['GENMAGIC_API_KEY']}"}
links = ["https://genmagic.co/blog/ai-shorts-api"]

for link in links:
    price = requests.post(f"{BASE}/shorts", headers=HEADERS, json={"idea": link, "duration": 20, "estimate_only": True}, timeout=120)
    price.raise_for_status()
    print(link, price.json()["estimated_cost_cents"], "cents")
```

Take `estimate_only` out to make them. Give each one an `Idempotency-Key` header of its own (the link does nicely), so a script that runs again does not pay twice.
