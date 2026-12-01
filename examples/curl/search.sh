#!/usr/bin/env bash
# Search active listings with the ScrapeBadger eBay Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/search.sh
# Docs: https://docs.scrapebadger.com/api-reference/endpoint/ebay/search

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/ebay/search" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY" \
  --data-urlencode 'query=iphone 15 pro' \
  --data-urlencode 'domain=com'
