"""Stage 4 — Classify brand tier from signals from stages 1-3."""


def classify(visual: dict, brand: dict, market: dict, hint: str | None) -> dict:
    if hint:
        return {"classification": hint, "reasoning": f"User-specified style hint: {hint}"}

    scores = {"luxury": 0, "premium": 0, "minimal": 0, "bold_dtc": 0, "lifestyle": 0}

    tier = (visual.get("finish_tier") or "mid").lower()
    if tier == "luxury":
        scores["luxury"] += 3
    elif tier == "premium":
        scores["premium"] += 2

    for sig in visual.get("style_signals") or []:
        s = sig.lower()
        if "minimal" in s or "clean" in s:
            scores["minimal"] += 2
        if "bold" in s or "neon" in s or "loud" in s:
            scores["bold_dtc"] += 2
        if "rustic" in s or "warm" in s or "natural" in s:
            scores["lifestyle"] += 2
        if "ornate" in s or "gilded" in s:
            scores["luxury"] += 2

    brand_guess = (brand.get("tier_guess") or "").lower()
    if brand_guess in scores:
        scores[brand_guess] += 2

    price = (market.get("price_tier") or "mid").lower()
    if price == "luxury":
        scores["luxury"] += 2
    elif price == "premium":
        scores["premium"] += 1
    elif price == "value":
        scores["bold_dtc"] += 1

    classification = max(scores, key=scores.get)
    if scores[classification] == 0:
        classification = "lifestyle"

    reasoning = (
        f"Visual tier={tier}; brand tier_guess={brand_guess or 'n/a'}; "
        f"price_tier={price}; signals={visual.get('style_signals') or []}. "
        f"Scores: {scores}."
    )
    return {"classification": classification, "reasoning": reasoning, "scores": scores}
