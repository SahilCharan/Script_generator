"""Orchestrates all pipeline stages into a single CreativeBrief."""
import asyncio
from pathlib import Path

from app.pipeline.visual_analysis import analyze_images
from app.pipeline.brand_intel import analyze_brand
from app.pipeline.market_context import analyze_market
from app.pipeline.classifier import classify
from app.pipeline.master_generator import generate_brief
from app.schemas.creative_brief import CreativeBrief, GenerateRequest


async def run_pipeline(
    req: GenerateRequest,
    image_paths: list[Path],
) -> tuple[CreativeBrief, dict]:
    visual_task = analyze_images(image_paths)
    brand_task = analyze_brand(req.website_url, req.brand_name)
    market_task = analyze_market(req.amazon_url, req.brand_name)

    visual, brand, market = await asyncio.gather(visual_task, brand_task, market_task)

    classifier_hints = classify(visual, brand, market, req.style_hint)

    brief = await generate_brief(
        brand_name=req.brand_name,
        website_url=req.website_url,
        amazon_url=req.amazon_url,
        visual_analysis=visual,
        brand_intel=brand,
        market_context=market,
        classifier_hints=classifier_hints,
        platform=req.platform,
    )

    intermediates = {
        "visual_analysis": visual,
        "brand_intel": brand,
        "market_context": market,
        "classifier_hints": classifier_hints,
    }
    return brief, intermediates
