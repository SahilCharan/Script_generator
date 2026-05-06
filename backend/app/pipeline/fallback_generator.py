"""Deterministic CreativeBrief fallback for local testing and missing AI keys."""
from app.schemas.creative_brief import (
    BrandProfile,
    CreativeBrief,
    CreativeDirection,
    MarketContext,
    PhotographyIdea,
    ProductSummary,
    SceneVisual,
    VideoGenerationBrief,
    VideoScene,
    VideoScript,
)


def build_fallback_brief(
    *,
    brand_name: str,
    website_url: str | None,
    visual_analysis: dict,
    brand_intel: dict,
    market_context: dict,
    classifier_hints: dict,
    platform: str,
) -> CreativeBrief:
    product_name = _clean(market_context.get("product_title")) or brand_name
    category = _clean(market_context.get("category")) or "consumer product"
    classification = classifier_hints.get("classification") or "lifestyle"
    features = _list_or_default(
        market_context.get("key_features"),
        ["clear product benefit", "daily-use design", "easy value demonstration"],
    )
    pain_points = _list_or_default(
        market_context.get("top_pain_points"),
        ["buyers need to understand the value quickly"],
    )
    hooks = _list_or_default(
        market_context.get("emotional_hooks"),
        ["simple upgrade", "better everyday experience", "confidence before purchase"],
    )
    materials = _list_or_default(visual_analysis.get("materials"), [])
    palette = _list_or_default(visual_analysis.get("dominant_colors"), ["charcoal", "soft white", "warm neutral"])
    voice = _clean(brand_intel.get("voice_tone")) or "clear, confident, premium"

    product = ProductSummary(
        name=product_name,
        category=category,
        one_liner=f"{product_name} is built for buyers who refuse to settle for {pain_points[0].lower()}.",
        materials=materials,
        key_features=features[:6],
        price_tier=_price_tier(market_context.get("price_tier")),
    )
    brand = BrandProfile(
        name=brand_name,
        website=website_url,
        voice_tone=voice,
        usps=_list_or_default(brand_intel.get("usps"), features)[:5],
        target_persona=_clean(brand_intel.get("target_persona"))
        or f"A deliberate online buyer comparing {category} options, looking for visible proof before committing. They have been burned by a previous purchase and will not be again.",
        classification=classification,
        classification_reasoning=classifier_hints.get("reasoning")
        or "Fallback classification based on available product, brand, and market signals.",
    )
    market = MarketContext(
        niche=category,
        top_pain_points=pain_points[:5],
        emotional_hooks=hooks[:5],
        review_sentiment=_clean(market_context.get("review_sentiment"))
        or "Lead with the product's clearest visible benefit. Remove purchase hesitation with proof, not promises.",
    )

    tier_direction = _tier_direction(classification, product_name, palette, platform)
    direction = CreativeDirection(**tier_direction)

    photo_ideas = _photo_ideas(product_name, category, features, palette, classification)
    script_15 = _video_script(
        duration=15,
        platform=platform,
        product_name=product_name,
        category=category,
        feature=features[0],
        pain=pain_points[0],
        hook=hooks[0],
        voice=voice,
        direction=direction,
        classification=classification,
    )
    script_30 = _video_script(
        duration=30,
        platform=platform,
        product_name=product_name,
        category=category,
        feature=features[0],
        pain=pain_points[0],
        hook=hooks[0],
        voice=voice,
        direction=direction,
        classification=classification,
    )

    return CreativeBrief(
        product=product,
        brand=brand,
        market_context=market,
        creative_direction=direction,
        photography_ideas=photo_ideas,
        video_script_15s=script_15,
        video_script_30s=script_30,
    )


def _tier_direction(classification: str, product_name: str, palette: list[str], platform: str) -> dict:
    base = {
        "color_palette": palette[:5],
        "pacing": "punchy" if platform in ("tiktok", "shorts") else "fast",
    }

    if classification == "luxury":
        return {
            **base,
            "mood": "restrained desire — quiet surfaces, deep shadow, the product as the only light source",
            "visual_language": f"Imperceptibly slow push-ins, locked-off macro reveals, negative space as intent. {product_name} is the frame's single subject.",
            "music_genre": "minimal cinematic ambient with sparse piano and controlled silence",
            "pacing": "slow",
            "reference_films": [
                "Chanel No.5 'The One That I Want' — Johan Renck",
                "Apple Watch Hermès campaign — film grain restraint",
                "Bottega Veneta SS22 — negative space editorial",
            ],
            "director_style": "Stanley Kubrick geometric control meets Wong Kar-wai light as emotion",
            "dp_style": "Motivated natural window light, 1:8 key-to-fill, deep earned shadows, no stray fill",
            "color_grade_style": "Cold Matte Luxury — raised blacks, desaturated mids, cool 5000K highlights, fine grain overlay",
            "edit_rhythm": "slow deliberate cuts, 2s+ holds on product reveals, silence between cuts earns its place",
        }
    if classification == "premium":
        return {
            **base,
            "mood": "cold clinical precision — every frame deliberate, every highlight controlled",
            "visual_language": f"Calculated dolly moves, rack focuses on proof details, specular highlights as design. {product_name} in a controlled world.",
            "music_genre": "polished electronic pulse with controlled build and clean drop",
            "pacing": "fast",
            "reference_films": [
                "Apple iPhone 12 'Fumble' — TBWA\\Media Arts Lab",
                "Bang & Olufsen Beosound campaign",
                "Sony A7 'See What You've Been Missing'",
            ],
            "director_style": "David Fincher clinical precision — every frame earns its place, no decorative camera movement",
            "dp_style": "Controlled 3-point lighting, 1:4 key-to-fill, hard specular product highlights, precise lens flares as design elements",
            "color_grade_style": "Teal-Orange S-Curve Lift — lifted blacks, cyan shadows, warm skin, sharp mid-range contrast",
            "edit_rhythm": "rhythmic cuts on beat, 1.5s hold on product reveal, rack focus from context to product detail",
        }
    if classification == "minimal":
        return {
            **base,
            "mood": "deliberate stillness — the product is the only thing moving",
            "visual_language": f"Single large diffused source, near-flat fill, extreme negative space. {product_name} breathes in the frame.",
            "music_genre": "clean ambient pop with measured silence",
            "pacing": "medium",
            "reference_films": [
                "Muji 'Silence' campaign — atmospheric restraint",
                "Aesop product photography — Richard Glover",
                "Leica 'The Hunt' — minimalist precision",
            ],
            "director_style": "Sofia Coppola negative space as protagonist — atmosphere over action",
            "dp_style": "4x6 Chimera or north-facing window, 1:2 near-flat fill, product breathes in frame",
            "color_grade_style": "Neutral Matte Minimal — near-white point, clean neutral tones, blue-grey shadows, no vignette",
            "edit_rhythm": "slow measured cuts with intentional breathing room, one claim per scene",
        }
    if classification == "bold_dtc":
        return {
            **base,
            "mood": "kinetic energy — the product is confident and the edit proves it",
            "visual_language": f"Fast cuts on beat, punchy specular product, direct problem-solution visuals. {product_name} is the answer before the question is finished.",
            "music_genre": "punchy social beat with hard beat drops and snare-timed cuts",
            "pacing": "punchy",
            "reference_films": [
                "Dollar Shave Club launch video — Mike Judge direction",
                "Liquid Death 'Murder Your Thirst' series",
                "Ridge Wallet TikTok organic — direct and confident",
            ],
            "director_style": "Edgar Wright rhythmic precision cutting — sound design and image locked together",
            "dp_style": "High-key practical-motivated, 1:1.5 key-to-fill, punchy specular on product, fill everything",
            "color_grade_style": "Clean Vibrant DTC — lifted whites, warm punchy mids, high contrast product, zero desaturation",
            "edit_rhythm": "smash cuts on snare hits, whip pans between scenes, speed ramp on product reveal, hard hold on CTA",
        }
    # lifestyle default
    return {
        **base,
        "mood": "warm observational truth — the product in a life being lived",
        "visual_language": f"Motivated natural light, gimbal follow, real moments not poses. {product_name} belongs here.",
        "music_genre": "warm modern acoustic-electronic with natural room tone",
        "pacing": "fast",
        "reference_films": [
            "Airbnb 'Made Possible by Hosts' — pure lifestyle authenticity",
            "YETI 'Built for the Wild' — product in natural context",
            "Patagonia 'Worn Wear' — authentic texture and real use",
        ],
        "director_style": "Emmanuel Lubezki observational truth — natural light, long takes, camera discovers the moment",
        "dp_style": "Motivated natural light — window or golden hour, 1:2 ratio, everything feels found not built",
        "color_grade_style": "Warm Organic Lifestyle — amber mids, lifted shadows, natural skin temperature, gentle highlight rolloff",
        "edit_rhythm": "naturalistic cuts following action, 1s product inserts, smooth gimbal transitions",
    }


def _video_script(
    *,
    duration: int,
    platform: str,
    product_name: str,
    category: str,
    feature: str,
    pain: str,
    hook: str,
    voice: str,
    direction: "CreativeDirection",
    classification: str,
) -> VideoScript:
    lighting_ratio, color_temp, grade_lut = _lighting_params(classification)

    if duration == 15:
        scene_specs = [
            (
                1, "0-3s", "HOOK",
                "ECU (extreme close-up) — product detail fills 90% of frame",
                "slow dolly in 12 inches over 3 seconds",
                f"{product_name} centered, background melts to bokeh",
                "85mm f/1.4 — compressed background, flattering isolation",
                f"4x6 softbox 45° camera-left as key, thin rim strip behind product camera-right",
                f"The opening tactile detail that proves {hook.lower()} — hold for 2 full seconds before the cut.",
                "desire triggered by seeing what premium actually looks like",
                f"Open on the product detail that makes {hook.lower()} undeniable. Hold it.",
                f"This is what {category} should feel like.",
                "The upgrade is visible.",
            ),
            (
                2, "3-7s", "PROBLEM",
                "MCU (medium close-up) — hands in frame, product context visible",
                "three quick cuts: tight → tighter → insert",
                "hands navigate the old/default friction point",
                "35mm f/2.8 — slight wide distortion adds restless energy",
                "practical window light, 1:3 ratio, slightly underexposed for tension",
                "The viewer must recognize their own frustration — do not lecture them, mirror them.",
                "quiet recognition — they have been here before",
                f"Show the friction of {pain.lower()}. Three cuts. No words needed.",
                f"Most {category} buyers settle for this.",
                "The hidden problem.",
            ),
            (
                3, "7-12s", "SOLUTION",
                "MS (medium shot) — product hero, three-quarter angle",
                "controlled orbit 90° over 4 seconds, ending on hero front",
                f"{product_name} centered in clean negative space, product fills 60% of frame",
                "85mm f/2 — premium compression",
                f"3-point controlled: key 45° left, fill 1:{lighting_ratio[-1]} right, rim behind for edge separation",
                f"The product solves the moment. The orbit reveals {feature.lower()} as the answer.",
                "relief — the problem is resolved and it looks inevitable",
                f"Reveal {product_name} in full. The orbit says: look at this from every angle.",
                f"{product_name}. Built for {feature.lower()}.",
                feature,
            ),
            (
                4, "12-15s", "CTA",
                "WS packshot — product isolated on clean brand-safe background",
                "static locked-off",
                f"{product_name} centered, brand name visible, 2.5s hold for read time",
                "70mm f/5.6 — clean, no distortion",
                "even commercial lighting, both sides filled, no harsh shadow",
                "Hold this frame long enough for the viewer to read and remember the product.",
                "action — they are ready and the frame gives them permission",
                "Lock off on the final product frame. Hold for the full 2.5 seconds.",
                "See it before your next order.",
                "Upgrade the next order.",
            ),
        ]
    else:
        scene_specs = [
            (
                1, "0-3s", "HOOK",
                "ECU (extreme close-up) — product texture fills 90% of frame",
                "slow dolly in 12 inches over 3 seconds",
                f"{product_name} texture detail in crisp foreground light",
                "100mm macro f/5.6 — clinical precision, no distortion",
                "strip highlight raking across product texture, dark background",
                "The texture must feel expensive enough to justify the price before a single word is spoken.",
                "desire triggered by seeing quality at a scale the eye rarely finds",
                f"Open on the tactile detail tied to {hook.lower()}. Let it breathe for 2 seconds.",
                f"This is what {category} should feel like.",
                "The upgrade is visible.",
            ),
            (
                2, "3-8s", "PROBLEM",
                "MCU (medium close-up) — hands in friction moment",
                "three fast cuts with whip pan transitions",
                f"old/default setup versus the clean {product_name} moment — contrast is immediate",
                "35mm f/2.8 — wide distortion adds unresolved tension",
                "practical, slightly cold, 1:3 ratio — the problem looks unpleasant",
                "The viewer must recognize their own frustration. Do not explain it — show it fast.",
                "quiet but sharp recognition — they have settled for this before",
                f"Three rapid cuts. {pain.lower()} made obvious without overexplaining.",
                f"Most buyers only notice the problem after the first use.",
                "The hidden problem.",
            ),
            (
                3, "8-15s", "SOLUTION",
                "CU (close-up) — product in-use, hands in natural motion",
                "smooth handheld follow at natural pace",
                f"{product_name} used naturally — hands, context, product in real motion",
                "50mm f/2 — natural perspective, clean and unforced",
                f"warm motivated window light, 1:2 ratio, natural and approachable",
                f"{feature.lower()} must look effortless. The action should feel inevitable.",
                "relief — the solution arrives and feels obvious in retrospect",
                f"Show {feature.lower()} in one clean, believable action. No cuts during the money moment.",
                f"{product_name} changes the moment with {feature.lower()}.",
                feature,
            ),
            (
                4, "15-23s", "SOLUTION",
                "ECU → MS (rack focus from detail to full product)",
                "slow dolly back as rack focus opens from detail to full product",
                "product texture detail in foreground melts to full hero shot",
                "85mm f/1.4 — rack focus reveals the whole from the part",
                f"3-point premium: soft key 45° left, 1:{lighting_ratio[-1]} fill right, sharp rim behind",
                "Stack the second proof. Material detail then full product — both earn the price.",
                "building confidence — the evidence is accumulating",
                "Rack focus from the proof detail to the full product. Two pieces of evidence in one shot.",
                "The difference is in the details you can see.",
                "Proof in the details.",
            ),
            (
                5, "23-30s", "CTA",
                "WS packshot — product centered on brand-safe background",
                "static locked-off",
                f"{product_name} centered, full brand identity visible, 5s hold",
                "70mm f/5.6 — clean, professional, no distortion",
                "even commercial fill, both sides, product reads cleanly from any screen size",
                "Hold this frame long enough for the viewer to see the product, read the name, and make a decision.",
                "action — they have earned the right to decide and the frame gives them space",
                "Lock off. Hold for the full 5 seconds. Do not rush the CTA.",
                "If you are comparing options, start here.",
                "Check it before your next buy.",
            ),
        ]

    scenes = [
        VideoScene(
            scene_no=no,
            timestamp=timestamp,
            label=label,  # type: ignore[arg-type]
            visual=SceneVisual(
                shot_type=shot_type,
                camera_movement=movement,
                framing=framing,
                lens=lens,
                lighting=lighting,
                color_temperature=color_temp,
                lighting_ratio=lighting_ratio,
                emotional_beat=emotional_beat,
            ),
            action=action,
            voiceover=vo,
            on_screen_text=ost,
            music_cue=_music_cue(classification, label, timestamp),
            sfx=_sfx(label),
            b_roll_notes=f"Every insert tied to {product_name}. No generic stock footage. No hands that are not in the primary shoot.",
            transition_in="cut",
            transition_out="match cut" if label != "CTA" else "hold on frame",
            director_note=director_note,
        )
        for no, timestamp, label, shot_type, movement, framing, lens, lighting, director_note, emotional_beat, action, vo, ost in scene_specs
    ]

    return VideoScript(
        duration=duration,  # type: ignore[arg-type]
        platform=platform,  # type: ignore[arg-type]
        scenes=scenes,
        generation_brief=_generation_brief(duration, product_name, category, feature, direction, scenes, grade_lut),
        caption=_caption(product_name, category, classification, platform),
        hashtags=[category.replace(" ", ""), "productfinds", "brandstory", "adcreative"],
        hook_variations=[
            f"This is what {category} should feel like.",
            f"Stop settling for {pain.lower()}.",
            f"Most buyers miss this detail before they order.",
            f"One change. No more {pain.lower().split()[0] if pain else 'guessing'}.",
            f"There's one thing that separates the {category} worth buying.",
        ],
    )


def _generation_brief(
    duration: int,
    product_name: str,
    category: str,
    feature: str,
    direction: "CreativeDirection",
    scenes: list["VideoScene"],
    grade_lut: str,
) -> VideoGenerationBrief:
    scene_text = " | ".join(
        f"Scene {s.scene_no} {s.timestamp}: {s.visual.shot_type}, {s.visual.camera_movement}, {s.action}"
        for s in scenes
    )
    palette_str = ", ".join(direction.color_palette[:3])

    return VideoGenerationBrief(
        master_prompt=(
            f"Generate a {duration}-second vertical 9:16 commercial-quality product ad for {product_name}, a {category}. "
            f"Visual mood: {direction.mood}. Color palette: {palette_str}. "
            f"Lighting style: {direction.dp_style}. "
            f"Camera: {direction.edit_rhythm}. "
            f"Product must maintain consistent logo placement, material finish, color, shape, and scale in every frame. "
            f"Core proof point: {feature}. "
            f"Scene sequence: {scene_text}. "
            f"Color grade: {direction.color_grade_style}. "
            f"End on a clean, static packshot — product centered, readable at phone screen size. "
            f"Aspect ratio 9:16. Duration {duration} seconds."
        ),
        negative_prompt=(
            "warped product geometry, wrong logo, misspelled label text, extra fingers, deformed hands, "
            "duplicate products unless composited intentionally, temporal flicker, low resolution artifacts, "
            "over-saturated CGI look, impossible reflections, physics violations, unreadable caption text, "
            "generic stock footage environments, cluttered background noise, medical claims, guaranteed-result language"
        ),
        style_locks=[
            f"Vertical 9:16 composition — product centered or rule-of-thirds in every scene",
            f"Color grade consistent throughout: {direction.color_grade_style}",
            "Photorealistic product rendering — no stylized or illustrated look",
            "Consistent product color, material, logo placement, and proportions across all scenes",
            f"Camera energy matches: {direction.edit_rhythm}",
        ],
        continuity_notes=[
            f"Use the same {product_name} variant in every shot — no color or material changes",
            "Maintain consistent hand skin tone and scale relative to product",
            "Do not change packaging, label text, logo, or color between scenes",
            "Product orientation may change but brand-facing side must remain identifiable",
        ],
        asset_requirements=[
            f"Primary {product_name} product photo or clean packshot (all angles)",
            "Brand logo in high-resolution vector or transparent PNG",
            "Color palette reference from brand guidelines or product photography",
            "Website or Amazon listing copy for verifiable claims",
        ],
        render_notes=(
            f"Motion strength: 0.6-0.7 (medium — realistic not hyperkinetic). "
            f"Photorealistic product rendering throughout. "
            f"Cut rhythm: {direction.edit_rhythm}. "
            f"Hold final CTA frame for {'2.5' if duration == 15 else '5'} seconds. "
            f"No speed ramps unless specified in individual scenes."
        ),
        color_grade_lut=grade_lut,
    )


def _photo_ideas(
    product_name: str,
    category: str,
    features: list[str],
    palette: list[str],
    classification: str,
) -> list[PhotographyIdea]:
    lighting_ratio, color_temp, _ = _lighting_params(classification)
    warm_grade = f"warm grade — {palette[0]} mid tones, lifted shadows"
    cool_grade = "clean neutral whites — no cast, product reads true"

    return [
        PhotographyIdea(
            title="Hero Clean Background",
            setup=f"{product_name} isolated on seamless warm-white or brand-safe background. Product silhouette preserved with deliberate shadow placement.",
            lighting=f"4x6 Chimera softbox 45° camera-left as key, 1/2-stop silver reflector camera-right as fill, no rim — product shape reads from background",
            lighting_ratio="1:3 key-to-fill — clean without being flat",
            key_light_spec="Aputure 600D with Chimera 4x6 Extra-Small bank at 45° camera-left, diffusion panel added, soft wrap key",
            rim_spec="none — product edge reads from background contrast",
            color_temperature="5600K daylight balanced",
            lens_focal="70mm f/5.6 — no distortion, product proportions accurate",
            angle="front three-quarter, camera at product's optical center height",
            props=[],
            color_grade=cool_grade,
            mood_reference="Apple iPhone hero campaign — perfect white isolation with deliberate shadow ground",
            why_it_works="Gives the listing a compliant, high-trust hero frame. Buyer sees the product, not the environment.",
        ),
        PhotographyIdea(
            title="Lifestyle In-Use",
            setup=f"{product_name} in the buyer's natural environment during the primary use case. Real hands, real surfaces, natural context.",
            lighting=f"Motivated window light from camera-left, 1/2 CTO on fill to match warm interior, 1:2 ratio — natural and approachable",
            lighting_ratio="1:2 — soft, lifestyle approachable",
            key_light_spec="Natural north-facing window or 150cm octabox mimicking window — soft, directional, motivated",
            rim_spec="none — natural environment provides separation",
            color_temperature="4200K hybrid — window daylight with warm interior fill",
            lens_focal="35mm f/2.8 — slight wide puts viewer in the scene",
            angle="eye-level, camera in observer position",
            props=["primary context surface", "one supporting lifestyle prop — nothing competing with the product"],
            color_grade=warm_grade,
            mood_reference="YETI 'Built for the Wild' — product in natural use context, not a studio",
            why_it_works="Shows scale, context, and the moment of use. Buyer sees themselves, not just the product.",
        ),
        PhotographyIdea(
            title="Macro Proof Detail",
            setup=f"Extreme close-up of the specific material detail or construction feature that supports {features[0].lower()}. This is the proof shot.",
            lighting="Strip highlight raking across the surface texture from camera-right, black flag camera-left for deep shadow — forces texture to read",
            lighting_ratio="1:16 — extreme, raking, reveals every surface detail",
            key_light_spec="Aputure 300D with 60cm strip softbox raking at 15° from camera-right — directional strip that catches texture",
            rim_spec="Black 4x4 flag camera-left to kill fill — forces shadow into texture",
            color_temperature="5600K daylight — crisp, clinical, no warmth distorting material color",
            lens_focal="100mm macro f/8 — clinical detail, no distortion, full depth across the surface",
            angle="low macro angle, 10-15° above surface",
            props=[],
            color_grade="high-contrast premium detail — sharp mids, held highlights, deep shadow",
            mood_reference="Nick Knight studio beauty macro — precise specular highlights revealing material truth",
            why_it_works=f"Turns '{features[0]}' from a bullet point into visible, tactile proof. Earns the price point in one frame.",
        ),
        PhotographyIdea(
            title="Problem-Solution Pair",
            setup=f"Diptych composition: left frame shows the common friction point, right frame shows {product_name} resolving it. Same lighting, same angle, same scale.",
            lighting="Balanced soft light on both sides — 4x4 softbox each, matched at 1:1 to keep the comparison honest",
            lighting_ratio="1:1 matched both sides — the comparison is the point, not the drama",
            key_light_spec="Two matched 4x4 softboxes at equal power — one per frame half, symmetrical",
            rim_spec="none — symmetrical and honest comparison",
            color_temperature="5600K daylight balanced both sides — no cheating the comparison",
            lens_focal="50mm f/4 — natural perspective, honest comparison",
            angle="top-down 90°, clean editorial",
            props=["minimal dividing line or white space between the two states", "before-state prop representing the problem"],
            color_grade="clear editorial contrast — slight desaturation on problem side, clean on solution side",
            mood_reference="Dyson product comparison — clinical symmetry, honest visual proof",
            why_it_works="Makes the product benefit instantly understandable without a single word of copy.",
        ),
        PhotographyIdea(
            title="Amazon Infographic Slot",
            setup=f"{product_name} centered on clean background with three concise feature callouts placed at strategic points around the product. Scannable at thumbnail size.",
            lighting="Even commercial lighting — equal soft fill from both sides, no directional drama, product reads flat and clear",
            lighting_ratio="1:1 flat commercial — no drama, just clarity",
            key_light_spec="Two 4x4 softboxes at equal power camera-left and camera-right, both diffused — even commercial fill",
            rim_spec="none",
            color_temperature="5600K daylight balanced — true color, no cast",
            lens_focal="70mm f/8 — maximum depth of field, product sharp edge to edge",
            angle="straight-on, camera at product center height",
            props=["minimal icon callout zones", "brand-safe background — white or #F5F5F5"],
            color_grade="brand-safe high readability — true white, no cast, maximum contrast on callout text",
            mood_reference="Apple product spec page — clean, readable, product as hero",
            why_it_works="Converts three features into scannable buying reasons. Wins at thumbnail and detail page sizes.",
        ),
        PhotographyIdea(
            title="Editorial Social Frame",
            setup=f"{product_name} in a polished editorial composition with intentional negative space for text overlay. Designed for ads and feed-native content.",
            lighting=f"Cinematic soft key from camera-left, subtle rim light from behind product for edge separation, 1:{lighting_ratio[-1]} fill — premium and directional",
            lighting_ratio=lighting_ratio,
            key_light_spec="Aputure 600D with 150cm octabox at 35° camera-left — soft, directional, premium wrap",
            rim_spec="Aputure 300D bare bulb behind product camera-right, -2 stops — thin separation, product lifts from background",
            color_temperature=color_temp,
            lens_focal="85mm f/2 — compression flatters, background smooth enough for text",
            angle="slight low angle — 10° below optical center, gives product presence",
            props=["premium surface material", "one texture element that reinforces the brand tier"],
            color_grade="cinematic but natural — holds detail in shadows, clean in highlights, no crush",
            mood_reference="Sonos product editorial — negative space as creative intent, product as visual anchor",
            why_it_works="Stops the scroll. The negative space gives the media buyer a text zone without clipping the product.",
        ),
    ]


def _lighting_params(classification: str) -> tuple[str, str, str]:
    """Returns (lighting_ratio, color_temperature, color_grade_lut) by tier."""
    if classification == "luxury":
        return "1:8 — luxury, deep earned shadows", "5000K slightly cool", "Cold Matte Luxury — raised blacks, desaturated mids, cool 5000K highlights, fine grain overlay"
    if classification == "premium":
        return "1:4 — premium dramatic", "5600K daylight balanced", "Teal-Orange S-Curve Lift — lifted blacks, cyan shadows, warm skin, sharp mid-range"
    if classification == "minimal":
        return "1:2 — soft, near-flat", "5600K daylight balanced", "Neutral Matte Minimal — near-white point, clean neutral tones, blue-grey shadows, no vignette"
    if classification == "bold_dtc":
        return "1:1.5 — high-key punchy", "5600K daylight balanced", "Clean Vibrant DTC — lifted whites, warm punchy mids, high contrast product, zero desaturation"
    return "1:2 — lifestyle approachable", "4200K hybrid warm", "Warm Organic Lifestyle — amber mids, lifted shadows, natural skin temp, gentle highlight rolloff"


def _music_cue(classification: str, label: str, timestamp: str) -> str:
    if classification == "luxury":
        if label == "HOOK":
            return "sparse piano note held — silence dominates"
        if label == "PROBLEM":
            return "low sub-bass drone, building tension"
        if label == "SOLUTION":
            return "strings enter, restrained but present"
        return "single piano note resolves — silence returns"
    if classification == "bold_dtc":
        if label == "HOOK":
            return "track drops immediately — full energy from frame 1"
        if label == "PROBLEM":
            return "beat continues, syncopated rhythm builds"
        if label == "SOLUTION":
            return "full drop, snare on every cut"
        return "hard stop on final frame — product lands in silence"
    if label == "HOOK":
        return "tight modern beat, soft rise starts"
    if label == "PROBLEM":
        return "energy builds, slight tension note"
    if label == "SOLUTION":
        return "clean hit on product reveal, beat peaks"
    return "music pulls back, clean final frame"


def _sfx(label: str) -> str:
    if label == "HOOK":
        return "subtle product material sound — tactile, grounding"
    if label == "PROBLEM":
        return "friction sounds — the old way is audible"
    if label == "SOLUTION":
        return "clean satisfying product interaction sound"
    return "none — let the product breathe"


def _caption(product_name: str, category: str, classification: str, platform: str) -> str:
    if classification == "luxury":
        return f"{product_name}. Nothing unnecessary."
    if classification == "bold_dtc":
        return f"The {category} that actually delivers. No compromises. Link in bio."
    if platform in ("tiktok", "shorts"):
        return f"Switched to {product_name} and haven't looked back. Here's why ↓"
    return f"{product_name} turns a common {category} frustration into a moment you actually look forward to."


def _visual_language(classification: str, product_name: str) -> str:
    if classification == "luxury":
        return f"Restrained editorial lighting, slow camera moves, negative space, and tactile macro detail around {product_name}."
    if classification == "minimal":
        return f"Clean geometry, soft neutral surfaces, precise product placement, and uncluttered benefit visuals for {product_name}."
    if classification == "bold_dtc":
        return f"Fast cuts, sharp text beats, bright contrast, and direct problem-solution visuals for {product_name}."
    return f"Natural lifestyle scenes, believable hands, warm light, and clear product proof for {product_name}."


def _clean(value: object) -> str:
    return value.strip() if isinstance(value, str) else ""


def _list_or_default(value: object, default: list[str]) -> list[str]:
    if isinstance(value, list):
        cleaned = [str(v).strip() for v in value if str(v).strip()]
        if cleaned:
            return cleaned
    return default


def _price_tier(value: object) -> str:
    tier = _clean(value).lower()
    return tier if tier in {"value", "mid", "premium", "luxury"} else "mid"
