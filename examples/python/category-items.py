"""Browse a category with the ScrapeBadger eBay Scraper API.

Run:  SCRAPEBADGER_API_KEY=your_key python examples/python/category-items.py
Docs: https://docs.scrapebadger.com/api-reference/endpoint/ebay/browse-category
"""

import json
import os

import requests

API_KEY = os.environ["SCRAPEBADGER_API_KEY"]

category_id = "139971"

response = requests.get(
    f"https://scrapebadger.com/v1/ebay/categories/{category_id}/items",
    headers={"X-API-Key": API_KEY},
    params={
        "domain": "com",
    },
    timeout=120,
)
response.raise_for_status()
print(json.dumps(response.json(), indent=2, ensure_ascii=False))
