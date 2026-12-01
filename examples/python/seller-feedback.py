"""Get seller feedback with the ScrapeBadger eBay Scraper API.

Run:  SCRAPEBADGER_API_KEY=your_key python examples/python/seller-feedback.py
Docs: https://docs.scrapebadger.com/api-reference/endpoint/ebay/get-seller-feedback
"""

import json
import os

import requests

API_KEY = os.environ["SCRAPEBADGER_API_KEY"]

username = "musicmagpie"

response = requests.get(
    f"https://scrapebadger.com/v1/ebay/sellers/{username}/feedback",
    headers={"X-API-Key": API_KEY},
    params={
        "domain": "com",
    },
    timeout=120,
)
response.raise_for_status()
print(json.dumps(response.json(), indent=2, ensure_ascii=False))
