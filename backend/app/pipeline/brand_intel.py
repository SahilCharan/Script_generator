"""Stage 2 — Brand website scrape + extraction."""
import json
import httpx
from bs4 import BeautifulSoup

from app.clients.anthropic_client import client, has_anthropic_key, MODEL_HAIKU


EXTRACT_PROMPT = """From this brand website text, extract a JSON object:
{
  "voice_tone": "2-4 adjectives, comma-separated",
  "usps": ["3-5 unique selling points from copy"],
  "target_persona": "one paragraph persona description",
  "positioning_cues": ["signals of tier — e.g. 'free returns', 'handcrafted', 'bulk discount'"],
  "tier_guess": "luxury | premium | minimal | bold_dtc | lifestyle"
}
Return only JSON, no prose."""


async def fetch_brand_text(url: str) -> str:
    if not url:
        return ""
    try:
        async with httpx.AsyncClient(follow_redirects=True, timeout=20.0,
                                     headers={"User-Agent": "Mozilla/5.0 CreativeStudio/1.0"}) as c:
            r = await c.get(url)
            r.raise_for_status()
    except Exception as e:
        return f"[scrape failed: {e}]"

    soup = BeautifulSoup(r.text, "lxml")
    for tag in soup(["script", "style", "noscript", "svg"]):
        tag.decompose()
    text = " ".join(soup.get_text(separator=" ").split())
    return text[:12000]


async def analyze_brand(url: str | None, brand_name: str) -> dict:
    text = await fetch_brand_text(url) if url else ""
    if not text or text.startswith("[scrape failed"):
        return {
            "voice_tone": "unknown",
            "usps": [],
            "target_persona": f"Generic buyer for {brand_name}",
            "positioning_cues": [],
            "tier_guess": "mid",
            "_note": text or "no url supplied",
        }
    if not has_anthropic_key():
        sentences = [s.strip() for s in text.replace("!", ".").replace("?", ".").split(".") if len(s.strip()) > 30]
        usps = [s[:180] for s in sentences[:5]]
        return {
            "voice_tone": "clear, practical, brand-led",
            "usps": usps,
            "target_persona": f"Online buyer researching {brand_name} who needs fast proof, clear benefits, and trust signals before purchase.",
            "positioning_cues": usps[:3],
            "tier_guess": "premium",
            "_note": "heuristic brand extraction; configure ANTHROPIC_API_KEY for deeper voice analysis",
        }

    resp = await client().messages.create(
        model=MODEL_HAIKU,
        max_tokens=1000,
        messages=[
            {
                "role": "user",
                "content": f"Brand: {brand_name}\nWebsite URL: {url}\n\nSITE TEXT:\n{text}\n\n{EXTRACT_PROMPT}",
            }
        ],
    )
    out = "".join(b.text for b in resp.content if b.type == "text").strip()
    if out.startswith("```"):
        out = out.strip("`").split("\n", 1)[1] if "\n" in out else out.strip("`")
        if out.endswith("```"):
            out = out[:-3]
    return json.loads(out)
