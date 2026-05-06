"""Stage 1 — Visual analysis of uploaded product images using Claude vision."""
import base64
import json
from pathlib import Path

from app.clients.anthropic_client import client, has_anthropic_key, MODEL_HAIKU


VISUAL_PROMPT = """Analyze these product images. Return ONLY a JSON object with these keys:
{
  "dominant_colors": ["hex or name", ...],     // 3-5 main colors
  "form": "shape / silhouette in one sentence",
  "texture": "surface quality — matte, glossy, woven, etc.",
  "materials": ["inferred material", ...],
  "finish_tier": "value | mid | premium | luxury",
  "style_signals": ["minimal", "ornate", "rugged", ...],  // any that apply
  "mood": "one phrase",
  "shot_quality_notes": "what the current image conveys — hero/lifestyle/flat/etc."
}
No prose, no markdown, no fences. Just the JSON."""


def _encode_image(path: Path) -> dict:
    media_map = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png", ".webp": "image/webp"}
    media_type = media_map.get(path.suffix.lower(), "image/jpeg")
    data = base64.standard_b64encode(path.read_bytes()).decode()
    return {
        "type": "image",
        "source": {"type": "base64", "media_type": media_type, "data": data},
    }


async def analyze_images(image_paths: list[Path]) -> dict:
    if not image_paths:
        return {
            "dominant_colors": [],
            "form": "unknown",
            "texture": "unknown",
            "materials": [],
            "finish_tier": "mid",
            "style_signals": [],
            "mood": "neutral",
            "shot_quality_notes": "no image provided",
        }
    if not has_anthropic_key():
        return {
            "dominant_colors": [],
            "form": "uploaded product image needs AI vision analysis",
            "texture": "unknown",
            "materials": [],
            "finish_tier": "mid",
            "style_signals": ["product photo supplied"],
            "mood": "commercial product ad",
            "shot_quality_notes": "image uploaded, but ANTHROPIC_API_KEY is not configured for vision analysis",
        }

    content: list[dict] = [_encode_image(p) for p in image_paths[:4]]
    content.append({"type": "text", "text": VISUAL_PROMPT})

    resp = await client().messages.create(
        model=MODEL_HAIKU,
        max_tokens=1000,
        messages=[{"role": "user", "content": content}],
    )

    text = "".join(b.text for b in resp.content if b.type == "text").strip()
    if text.startswith("```"):
        text = text.strip("`").split("\n", 1)[1] if "\n" in text else text.strip("`")
        if text.endswith("```"):
            text = text[:-3]
    return json.loads(text)
