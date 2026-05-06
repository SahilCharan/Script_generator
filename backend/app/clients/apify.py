"""Apify client — run an Amazon scraper actor synchronously and return parsed items."""
import os
from urllib.parse import quote

import httpx


APIFY_BASE = "https://api.apify.com/v2"


async def run_amazon_actor(url: str) -> list[dict]:
    """Run the configured Apify actor against a single Amazon product URL.

    Env:
      APIFY_TOKEN        — API token (required)
      APIFY_ACTOR_ID     — actor slug, default 'junglee~Amazon-crawler'
    """
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        raise RuntimeError("APIFY_TOKEN not set")

    actor = os.environ.get("APIFY_ACTOR_ID", "junglee~Amazon-crawler").replace("/", "~")

    payload = {
        "categoryOrProductUrls": [{"url": url}],
        "startUrls": [{"url": url}],
        "maxItemsPerStartUrl": 1,
        "maxItems": 1,
        "maxReviews": 30,
        "scrapeProductDetails": True,
        "scrapeProductVariantPrices": False,
        "proxyConfiguration": {"useApifyProxy": True},
    }

    endpoint = f"{APIFY_BASE}/acts/{quote(actor, safe='~')}/run-sync-get-dataset-items"
    async with httpx.AsyncClient(timeout=180.0) as c:
        r = await c.post(endpoint, params={"token": token}, json=payload)
        r.raise_for_status()
        data = r.json()

    if isinstance(data, list):
        return data
    return []
