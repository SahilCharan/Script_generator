# Script Generator

Turn a product (brand name + Amazon link + website + photos) into a complete creative brief: brand classification, 6 photography concepts, and full 15s / 30s video scripts with scene-by-scene direction.

## Stack
- **Backend:** FastAPI (Python 3.12), Claude Opus (master generation) + Claude Haiku (extraction), Apify (Amazon scraping)
- **Frontend:** Next.js 14 + TypeScript + Tailwind (dark)
- **Storage:** SQLite + local file uploads (swap to Postgres/S3 when scaling)

## Run locally

### Backend
```bash
cd backend
python -m venv .venv
.venv/Scripts/pip install -r requirements.txt   # or: source .venv/bin/activate && pip install ...
cp .env.example .env     # fill ANTHROPIC_API_KEY and APIFY_TOKEN
python run.py            # -> http://localhost:8001
```

### Frontend
```bash
cd frontend
npm install
npm run dev              # -> http://localhost:3000
```

Open http://localhost:3000 and submit a brand.

## Required env
- `ANTHROPIC_API_KEY` — Anthropic API key
- `APIFY_TOKEN` — Apify API token
- `APIFY_ACTOR_ID` — defaults to `junglee~Amazon-crawler` (override if you prefer another actor)

## How it works
1. **Visual analysis** — Claude vision reads product photos → colors, materials, finish tier.
2. **Brand intel** — Scrapes your brand site → voice, USPs, persona.
3. **Market context** — Apify pulls Amazon title + reviews → pain points + emotional hooks.
4. **Classifier** — Scores the above → luxury / premium / minimal / bold_dtc / lifestyle.
5. **Master generator** — Single Claude Opus call with tool-use → complete `CreativeBrief` JSON (product, brand, direction, 6 photo ideas, 15s + 30s scripts).
