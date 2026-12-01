"""Get item reviews with the ScrapeBadger eBay Scraper API.

Run:  SCRAPEBADGER_API_KEY=your_key python examples/python/item-reviews.py
Docs: https://docs.scrapebadger.com/api-reference/endpoint/ebay/get-item-reviews
"""

import json
import os

import requests

API_KEY = os.environ["SCRAPEBADGER_API_KEY"]

item_id = "227309266026"

response = requests.get(
    f"https://scrapebadger.com/v1/ebay/items/{item_id}/reviews",
    headers={"X-API-Key": API_KEY},
    params={
        "domain": "com",
    },
    timeout=120,
)
response.raise_for_status()
print(json.dumps(response.json(), indent=2, ensure_ascii=False))
