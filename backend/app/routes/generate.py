"""POST /api/generate — the one endpoint."""
import os
import uuid
from pathlib import Path
from typing import Optional

from fastapi import APIRouter, File, Form, HTTPException, UploadFile

from app.pipeline.orchestrator import run_pipeline
from app.schemas.creative_brief import GenerateRequest

router = APIRouter()

UPLOAD_DIR = Path(os.environ.get("UPLOAD_DIR", "./uploads"))
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


@router.post("/api/generate")
async def generate(
    brand_name: str = Form(...),
    amazon_url: Optional[str] = Form(None),
    website_url: Optional[str] = Form(None),
    style_hint: Optional[str] = Form(None),
    platform: str = Form("reels"),
    images: list[UploadFile] = File(default=[]),
):
    if platform not in ("reels", "tiktok", "shorts"):
        raise HTTPException(400, "platform must be reels|tiktok|shorts")
    if style_hint and style_hint not in ("luxury", "premium", "minimal", "bold_dtc", "lifestyle"):
        raise HTTPException(400, "invalid style_hint")

    job_id = uuid.uuid4().hex[:12]
    job_dir = UPLOAD_DIR / job_id
    job_dir.mkdir(parents=True, exist_ok=True)

    image_paths: list[Path] = []
    for up in images:
        if not up.filename:
            continue
        safe = Path(up.filename).name
        dest = job_dir / safe
        dest.write_bytes(await up.read())
        image_paths.append(dest)

    req = GenerateRequest(
        brand_name=brand_name,
        amazon_url=amazon_url or None,
        website_url=website_url or None,
        style_hint=style_hint,  # type: ignore[arg-type]
        platform=platform,  # type: ignore[arg-type]
    )

    try:
        brief, intermediates = await run_pipeline(req, image_paths)
    except Exception as e:
        raise HTTPException(500, f"Pipeline failed: {e}") from e

    return {
        "job_id": job_id,
        "brief": brief.model_dump(),
        "intermediates": intermediates,
    }
