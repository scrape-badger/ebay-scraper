#!/usr/bin/env python3
"""Free eBay price checker: eBay sold (or active) listings to CSV or JSON, with a price summary.

    pip install -r requirements.txt
    export SCRAPEBADGER_API_KEY="your_api_key"   # 1,000 free credits: https://scrapebadger.com/auth/signup?utm_source=github&utm_medium=referral&utm_campaign=repos&utm_content=ebay-scraper
    python scrape.py "iphone 15 pro 256gb" --sold --out sold.csv
    python scrape.py "lego 75313" --condition new --pages 2 --out listings.csv

One row per listing: title, price, condition, format, shipping, sold date (with --sold),
bids, seller and link. Prints the lowest, median, average and highest price at the end.
Runs on the ScrapeBadger eBay Scraper API (https://scrapebadger.com/ecommerce-scraper-api/ebay?utm_source=github&utm_medium=referral&utm_campaign=repos&utm_content=ebay-scraper), one request per page of listings.
"""

from __future__ import annotations

import argparse
import asyncio
import csv
import json
import os
import statistics
import sys
from pathlib import Path
from typing import Any

from scrapebadger import (
    AuthenticationError,
    InsufficientCreditsError,
    ScrapeBadger,
    ScrapeBadgerError,
)

COLUMNS = [
    "page",
    "position",
    "item_id",
    "title",
    "price",
    "currency",
    "condition",
    "buying_format",
    "bids",
    "shipping",
    "free_shipping",
    "sold_date",
    "seller_name",
    "seller_feedback_percent",
    "location",
    "url",
]
SORTS = ["best_match", "ending_soonest", "newly_listed", "price_low_to_high", "price_high_to_low"]
CONDITIONS = ["new", "open_box", "refurbished", "used", "for_parts"]


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description="eBay sold or active listings to CSV or JSON, with a price summary.",
        epilog='Example: python scrape.py "iphone 15 pro 256gb" --sold --out sold.csv',
    )
    p.add_argument("query", help='what to search for, e.g. "iphone 15 pro 256gb"')
    p.add_argument("--sold", action="store_true", help="sold listings instead of active ones")
    p.add_argument("--pages", type=int, default=1, help="pages of listings to fetch (default 1)")
    p.add_argument(
        "--per-page", type=int, choices=[60, 120, 240], default=60, help="listings per page"
    )
    p.add_argument(
        "--domain", default="com", help="eBay site: com, co.uk, de, fr, it, es, ca, com.au... "
    )
    p.add_argument("--condition", choices=CONDITIONS, help="only this condition")
    p.add_argument("--sort-by", choices=SORTS, help="sort order (default best_match)")
    p.add_argument("--min-price", type=float, help="lowest price")
    p.add_argument("--max-price", type=float, help="highest price")
    p.add_argument(
        "--out", default="listings.csv", help="output file, .csv or .json (default listings.csv)"
    )
    return p.parse_args()


def row(page: int, item: dict[str, Any]) -> dict[str, Any]:
    price = item.get("price") or {}
    return {
        "page": page,
        "position": item.get("position"),
        "item_id": item.get("item_id"),
        "title": item.get("title"),
        "price": price.get("value"),
        "currency": price.get("currency") or item.get("currency"),
        "condition": item.get("condition"),
        "buying_format": item.get("buying_format"),
        "bids": item.get("bids"),
        "shipping": item.get("shipping"),
        "free_shipping": item.get("free_shipping"),
        "sold_date": item.get("sold_date_at") or item.get("sold_date"),
        "seller_name": item.get("seller_name"),
        "seller_feedback_percent": item.get("seller_feedback_percent"),
        "location": item.get("location"),
        "url": f"https://www.ebay.{item['domain']}/itm/{item['item_id']}"
        if item.get("item_id")
        else item.get("url"),
    }


async def scrape(args: argparse.Namespace, api_key: str) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    seen: set[str] = set()
    async with ScrapeBadger(api_key=api_key) as client:
        search = client.ebay.search.completed if args.sold else client.ebay.search.search
        for page in range(1, args.pages + 1):
            result = await search(
                args.query,
                domain=args.domain,
                page=page,
                per_page=args.per_page,
                sort_by=args.sort_by,
                condition=args.condition,
                min_price=args.min_price,
                max_price=args.max_price,
            )
            data = result.model_dump(mode="json")
            items = data.get("results") or []
            new = 0
            for item in items:
                if item.get("item_id") in seen:
                    continue
                seen.add(item.get("item_id"))
                rows.append(row(page, {**item, "domain": args.domain}))
                new += 1
            print(f"page {page}: {new} listings", file=sys.stderr)
            if not new or not (data.get("pagination") or {}).get("has_more"):
                break
    return rows


def summary(rows: list[dict[str, Any]]) -> str:
    prices = [r["price"] for r in rows if isinstance(r["price"], (int, float))]
    if not prices:
        return "No prices to summarise."
    currency = next((r["currency"] for r in rows if r["currency"]), "")
    return (
        f"{len(prices)} prices in {currency}: lowest {min(prices):.2f}, "
        f"median {statistics.median(prices):.2f}, average {statistics.mean(prices):.2f}, "
        f"highest {max(prices):.2f}"
    )


def save(rows: list[dict[str, Any]], out: Path) -> None:
    if out.suffix.lower() == ".json":
        out.write_text(json.dumps(rows, indent=2, ensure_ascii=False) + "\n")
        return
    with out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    args = parse_args()
    api_key = os.environ.get("SCRAPEBADGER_API_KEY")
    if not api_key:
        print(
            "Set SCRAPEBADGER_API_KEY first. Get a free key (1,000 credits, no card) at "
            "https://scrapebadger.com/auth/signup?utm_source=github&utm_medium=referral&utm_campaign=repos&utm_content=ebay-scraper",
            file=sys.stderr,
        )
        return 2
    try:
        rows = asyncio.run(scrape(args, api_key))
    except AuthenticationError:
        print("The API key was not accepted. Check SCRAPEBADGER_API_KEY.", file=sys.stderr)
        return 1
    except InsufficientCreditsError:
        print("Out of credits. Top up at https://scrapebadger.com/pricing?utm_source=github&utm_medium=referral&utm_campaign=repos&utm_content=ebay-scraper", file=sys.stderr)
        return 1
    except ScrapeBadgerError as exc:
        print(f"The request failed: {exc}", file=sys.stderr)
        return 1
    out = Path(args.out)
    save(rows, out)
    print(summary(rows), file=sys.stderr)
    print(f"Saved {len(rows)} listings to {out}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
