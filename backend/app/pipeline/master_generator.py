"""Master generator — single Opus call that produces the full CreativeBrief.

Uses tool-use to force the output into the CreativeBrief schema.
"""
import json
import re
from typing import Any

from app.clients.anthropic_client import client, has_anthropic_key, MODEL_OPUS
from app.pipeline.fallback_generator import build_fallback_brief
from app.prompts.system_master import MASTER_SYSTEM_PROMPT
from app.schemas.creative_brief import CreativeBrief


def _brief_tool_schema() -> dict[str, Any]:
    # Pydantic v2 → JSON Schema, stripped of $defs for Anthropic's tool-use input_schema.
    raw = CreativeBrief.model_json_schema()
    return _inline_refs(raw)


def _sanitize(obj: Any) -> Any:
    """Strip HTML tags and entities from every string in the output tree."""
    if isinstance(obj, str):
        cleaned = re.sub(r"<[^>]+>", " ", obj)
        cleaned = re.sub(r"&[a-zA-Z#0-9]+;", " ", cleaned)
        return " ".join(cleaned.split())
    if isinstance(obj, dict):
        return {k: _sanitize(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_sanitize(v) for v in obj]
    return obj


def _inline_refs(schema: dict[str, Any]) -> dict[str, Any]:
    defs = schema.pop("$defs", {}) or schema.pop("definitions", {})

    def resolve(node: Any) -> Any:
        if isinstance(node, dict):
            if "$ref" in node:
                ref_name = node["$ref"].split("/")[-1]
                return resolve(defs[ref_name])
            return {k: resolve(v) for k, v in node.items()}
        if isinstance(node, list):
            return [resolve(v) for v in node]
        return node

    return resolve(schema)


async def generate_brief(
    brand_name: str,
    website_url: str | None,
    amazon_url: str | None,
    visual_analysis: dict,
    brand_intel: dict,
    market_context: dict,
    classifier_hints: dict,
    platform: str,
) -> CreativeBrief:
    if not has_anthropic_key():
        return build_fallback_brief(
            brand_name=brand_name,
            website_url=website_url,
            visual_analysis=visual_analysis,
            brand_intel=brand_intel,
            market_context=market_context,
            classifier_hints=classifier_hints,
            platform=platform,
        )

    tool = {
        "name": "emit_creative_brief",
        "description": "Return the finalized CreativeBrief for this product.",
        "input_schema": _brief_tool_schema(),
    }

    user_payload = json.dumps(
        {
            "REQUEST": {
                "brand_name": brand_name,
                "amazon_url": amazon_url,
                "website_url": website_url,
            },
            "VISUAL_ANALYSIS": visual_analysis,
            "BRAND_INTEL": brand_intel,
            "MARKET_CONTEXT": market_context,
            "CLASSIFIER_HINTS": classifier_hints,
            "PLATFORM": platform,
        },
        indent=2,
    )

    resp = await client().messages.create(
        model=MODEL_OPUS,
        max_tokens=16000,
        system=[
            {
                "type": "text",
                "text": MASTER_SYSTEM_PROMPT,
                "cache_control": {"type": "ephemeral"},
            }
        ],
        tools=[tool],
        tool_choice={"type": "tool", "name": "emit_creative_brief"},
        messages=[{"role": "user", "content": user_payload}],
    )

    for block in resp.content:
        if block.type == "tool_use" and block.name == "emit_creative_brief":
            clean_input = _sanitize(block.input)
            return CreativeBrief.model_validate(clean_input)

    raise RuntimeError("Model did not return emit_creative_brief tool call")
