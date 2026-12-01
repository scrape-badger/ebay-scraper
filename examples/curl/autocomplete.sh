#!/usr/bin/env bash
# Get keyword suggestions with the ScrapeBadger eBay Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/autocomplete.sh
# Docs: https://docs.scrapebadger.com/api-reference/endpoint/ebay/autocomplete

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/ebay/autocomplete" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY" \
  --data-urlencode 'query=iphone 15' \
  --data-urlencode 'domain=com'
