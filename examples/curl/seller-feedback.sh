#!/usr/bin/env bash
# Get seller feedback with the ScrapeBadger eBay Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/seller-feedback.sh
# Docs: https://docs.scrapebadger.com/api-reference/endpoint/ebay/get-seller-feedback

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/ebay/sellers/musicmagpie/feedback" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY" \
  --data-urlencode 'domain=com'
