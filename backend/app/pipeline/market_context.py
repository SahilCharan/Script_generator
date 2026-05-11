"""Stage 3 — Amazon product + reviews via Apify → summarize with Claude."""
import json
import re

from app.clients.anthropic_client import client, has_anthropic_key, MODEL_HAIKU
from app.clients.apify import run_amazon_actor


def _strip_html(value: object) -> object:
    """Recursively strip HTML tags from strings in any nested structure."""
    if isinstance(value, str):
        cleaned = re.sub(r"<[^>]+>", " ", value)  # remove tags
        cleaned = re.sub(r"&[a-zA-Z]+;", " ", cleaned)  # decode entities naively
        return " ".join(cleaned.split())  # collapse whitespace
    if isinstance(value, list):
        return [_strip_html(v) for v in value]
    if isinstance(value, dict):
        return {k: _strip_html(v) for k, v in value.items()}
    return value


SUMMARIZE_PROMPT = """Given this Amazon product data (title, features, description, reviews), extract JSON:
{
  "product_title": "full product title",
  "category": "category / niche",
  "price_tier": "value | mid | premium | luxury",
  "key_features": ["3-6 concrete features"],
  "top_pain_points": ["recurring complaints from reviews"],
  "emotional_hooks": ["what delighted buyers mention most"],
  "review_sentiment": "one-paragraph recurring-theme summary"
}
Return JSON only, no prose, no fences."""


def _compress_apify_item(item: dict) -> dict:
    """Keep only fields useful to the LLM — Apify items are huge."""
    reviews = item.get("reviews") or item.get("productReviews") or []
    compact_reviews = []
    for r in reviews[:30]:
        if not isinstance(r, dict):
            continue
        compact_reviews.append({
            "rating": r.get("ratingScore") or r.get("rating") or r.get("stars"),
            "title": r.get("reviewTitle") or r.get("title"),
            "text": (r.get("reviewDescription") or r.get("text") or r.get("body") or "")[:600],
        })

    return {
        "title": item.get("title") or item.get("productTitle"),
        "brand": item.get("brand"),
        "price": item.get("price") or item.get("finalPrice"),
        "categories": item.get("categories") or item.get("breadCrumbs"),
        "features": item.get("features") or item.get("bulletPoints") or item.get("featureBullets"),
        "description": (item.get("description") or item.get("productDescription") or "")[:2000],
        "rating": item.get("stars") or item.get("rating"),
        "review_count": item.get("reviewsCount") or item.get("reviewCount"),
        "reviews": compact_reviews,
    }


async def analyze_market(url: str | None, brand_name: str) -> dict:
    if not url:
        return {
            "product_title": brand_name,
            "category": "unknown",
            "price_tier": "mid",
            "key_features": [],
            "top_pain_points": [],
            "emotional_hooks": [],
            "review_sentiment": "no amazon url supplied",
            "_note": "no url",
        }

    try:
        items = await run_amazon_actor(url)
    except Exception as e:
        return {
            "product_title": brand_name,
            "category": "unknown",
            "price_tier": "mid",
            "key_features": [],
            "top_pain_points": [],
            "emotional_hooks": [],
            "review_sentiment": "scrape failed",
            "_note": f"apify error: {e}",
        }

    if not items:
        return {
            "product_title": brand_name,
            "category": "unknown",
            "price_tier": "mid",
            "key_features": [],
            "top_pain_points": [],
            "emotional_hooks": [],
            "review_sentiment": "no data returned",
            "_note": "apify returned no items",
        }

    compact = _strip_html(_compress_apify_item(items[0]))
    if not has_anthropic_key():
        features = compact.get("features") or []
        if isinstance(features, str):
            features = [features]
        reviews = compact.get("reviews") or []
        pain_points = [
            r.get("text", "")[:140]
            for r in reviews
            if isinstance(r, dict) and r.get("rating") and str(r.get("rating")).startswith(("1", "2", "3"))
        ]
        emotional_hooks = [
            r.get("text", "")[:140]
            for r in reviews
            if isinstance(r, dict) and r.get("rating") and str(r.get("rating")).startswith(("4", "5"))
        ]
        return {
            "product_title": compact.get("title") or brand_name,
            "category": _first(compact.get("categories")) or "consumer product",
            "price_tier": "mid",
            "key_features": [str(f)[:180] for f in features[:6]],
            "top_pain_points": [p for p in pain_points[:5] if p],
            "emotional_hooks": [h for h in emotional_hooks[:5] if h],
            "review_sentiment": "Amazon data scraped; configure ANTHROPIC_API_KEY for deeper review theme extraction.",
            "_note": "heuristic market extraction",
        }

    resp = await client().messages.create(
        model=MODEL_HAIKU,
        max_tokens=1200,
        messages=[
            {
                "role": "user",
                "content": f"AMAZON DATA:\n{json.dumps(compact, indent=2)}\n\n{SUMMARIZE_PROMPT}",
            }
        ],
    )
    out = "".join(b.text for b in resp.content if b.type == "text").strip()
    if out.startswith("```"):
        out = out.strip("`").split("\n", 1)[1] if "\n" in out else out.strip("`")
        if out.endswith("```"):
            out = out[:-3]
    return json.loads(out)


def _first(value: object) -> str:
    if isinstance(value, list) and value:
        return str(value[-1] if isinstance(value[-1], str) else value[0])
    if isinstance(value, str):
        return value
    return ""
