#!/usr/bin/env bash
# Get item details with the ScrapeBadger eBay Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/item.sh
# Docs: https://docs.scrapebadger.com/api-reference/endpoint/ebay/get-item-detail

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/ebay/items/227309266026" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY" \
  --data-urlencode 'domain=com'
