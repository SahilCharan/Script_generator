"""FastAPI entrypoint."""
import os
from pathlib import Path
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

load_dotenv(dotenv_path=Path(__file__).resolve().parents[1] / ".env", override=True)

from app.routes.generate import router as generate_router  # noqa: E402

app = FastAPI(title="Script Generator", version="1.0.0")

# CORS_ORIGIN can be "*" or a comma-separated list of allowed origins.
# Next.js proxies all /api requests server-side so the browser never talks
# directly to this service — wildcard is safe here.
_raw = os.environ.get("CORS_ORIGIN", "*")
_origins: list[str] | str = [o.strip() for o in _raw.split(",")] if "," in _raw else _raw

app.add_middleware(
    CORSMiddleware,
    allow_origins=[_origins] if isinstance(_origins, str) else _origins,
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(generate_router)


@app.get("/health")
async def health():
    return {"ok": True}
