"""Get keyword suggestions with the ScrapeBadger eBay Scraper API.

Run:  SCRAPEBADGER_API_KEY=your_key python examples/python/autocomplete.py
Docs: https://docs.scrapebadger.com/api-reference/endpoint/ebay/autocomplete
"""

import json
import os

import requests

API_KEY = os.environ["SCRAPEBADGER_API_KEY"]

response = requests.get(
    "https://scrapebadger.com/v1/ebay/autocomplete",
    headers={"X-API-Key": API_KEY},
    params={
        "query": "iphone 15",
        "domain": "com",
    },
    timeout=120,
)
response.raise_for_status()
print(json.dumps(response.json(), indent=2, ensure_ascii=False))
