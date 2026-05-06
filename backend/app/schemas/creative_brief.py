"""
CreativeBrief — the single output contract.
Mirrors every element of the Script Generator dashboard.
"""
from __future__ import annotations
from typing import Literal, Optional
from pydantic import BaseModel, Field


Classification = Literal["luxury", "premium", "minimal", "bold_dtc", "lifestyle"]
Platform = Literal["reels", "tiktok", "shorts"]
SceneLabel = Literal["HOOK", "PROBLEM", "SOLUTION", "CTA"]


class ProductSummary(BaseModel):
    name: str
    category: str
    one_liner: str = Field(description="Single sentence pitch — what it is, for whom")
    materials: list[str] = Field(default_factory=list)
    key_features: list[str] = Field(default_factory=list, description="3-6 differentiating features")
    price_tier: Literal["value", "mid", "premium", "luxury"]


class BrandProfile(BaseModel):
    name: str
    website: Optional[str] = None
    voice_tone: str = Field(description="2-4 adjectives describing the brand voice")
    usps: list[str] = Field(default_factory=list, description="3-5 unique selling points")
    target_persona: str = Field(description="One-paragraph persona sketch")
    classification: Classification
    classification_reasoning: str = Field(description="Why this tier — cite signals from visuals, site, pricing")


class MarketContext(BaseModel):
    niche: str
    top_pain_points: list[str] = Field(default_factory=list, description="From Amazon reviews")
    emotional_hooks: list[str] = Field(default_factory=list, description="What buyers actually react to")
    review_sentiment: str = Field(description="Short summary of recurring themes in reviews")


class CreativeDirection(BaseModel):
    mood: str
    color_palette: list[str] = Field(description="Hex codes or named colors")
    visual_language: str = Field(description="How shots should feel overall")
    music_genre: str
    pacing: Literal["slow", "medium", "fast", "punchy"]
    reference_films: list[str] = Field(default_factory=list, description="Real specific ad/film references — name directors")
    director_style: str = Field(
        description="Directing style reference, e.g. 'Fincher clinical precision meets Apple product minimalism'"
    )
    dp_style: str = Field(
        description="DP/lighting style reference, e.g. 'Roger Deakins motivated natural light, controlled deep shadows'"
    )
    color_grade_style: str = Field(
        description="Color grade reference, e.g. 'Teal-Orange S-curve lift — lifted blacks, cyan shadows, warm skin'"
    )
    edit_rhythm: str = Field(
        description="Cut style and rhythm, e.g. 'tight rhythmic cuts on beat, 1.5s hold on product reveals, match cuts between scenes'"
    )


class PhotographyIdea(BaseModel):
    title: str = Field(description="Concept name, e.g. 'Hero Macro', 'Problem-Solution Pair'")
    setup: str = Field(description="Full scene setup — what is in the frame and where")
    lighting: str = Field(description="Complete 3-point lighting description: key source, fill approach, rim/separation")
    lighting_ratio: str = Field(
        description="Key-to-fill ratio: '1:2 soft approachable' / '1:4 premium dramatic' / '1:8 luxury deep shadow'"
    )
    key_light_spec: str = Field(
        description="Key light: source, modifier, position, quality. e.g. 'Aputure 600D with 90cm Octa at 45° camera-left, soft wrap'"
    )
    rim_spec: str = Field(
        description="Rim/back light for edge separation, or 'none'. e.g. 'Strip box behind product camera-right, -1 stop'"
    )
    color_temperature: str = Field(
        description="Scene color temp: '5600K daylight balanced' / '3200K tungsten warm' / '4200K hybrid'"
    )
    lens_focal: str = Field(description="e.g. '85mm f/1.4 — compressed, flattering' or '100mm macro f/8 — clinical detail'")
    angle: str = Field(description="e.g. 'top-down 90°', 'eye-level', 'low angle 15°'")
    props: list[str] = Field(default_factory=list)
    color_grade: str = Field(description="Grade style for this specific shot")
    mood_reference: str = Field(
        description="Real-world visual reference: e.g. 'Apple iPhone 14 hero campaign' or 'Deakins window light — No Country for Old Men'"
    )
    why_it_works: str = Field(description="Why this specific shot sells this product to this buyer")


class SceneVisual(BaseModel):
    shot_type: str = Field(
        description="Industry shorthand with description: 'ECU (extreme close-up) — product texture fills 90% of frame'"
    )
    camera_movement: str = Field(
        description="Precise enough to replicate: 'slow dolly in 18 inches over 5 seconds' / 'static locked-off' / 'rack focus near-to-far'"
    )
    framing: str = Field(description="Compositional description: rule of thirds, centered, OTS, etc.")
    lens: str = Field(
        description="Focal length + aperture + character: '85mm f/1.4 — compressed background, flattering isolation'"
    )
    lighting: str = Field(description="Full setup as DP brief to the gaffer: source, modifier, position, color temp")
    color_temperature: str = Field(
        description="Specific kelvin: '5600K daylight' / '3200K tungsten' / '4200K hybrid'"
    )
    lighting_ratio: str = Field(
        description="Drama level: '1:4 key-to-fill — premium dramatic' / '1:8 — luxury deep shadow' / '1:2 — lifestyle soft'"
    )
    emotional_beat: str = Field(
        description="What the viewer FEELS in this moment — not what they see: 'desire triggered by inaccessibility' / 'quiet recognition of their own frustration'"
    )


class VideoScene(BaseModel):
    scene_no: int
    timestamp: str = Field(description="e.g. '0-3s'")
    label: SceneLabel
    visual: SceneVisual
    action: str = Field(description="What literally happens on screen — present tense, specific, no passive voice")
    voiceover: Optional[str] = Field(default=None, description="VO line, if any — write in brand voice")
    on_screen_text: Optional[str] = None
    music_cue: str = Field(description="Genre, energy level, and timing: 'sparse piano rises under reveal, beat drops at 7s'")
    sfx: Optional[str] = None
    b_roll_notes: Optional[str] = None
    transition_in: str = Field(default="cut")
    transition_out: str = Field(default="cut")
    director_note: str = Field(
        description="The single thing that MUST land in this moment — the director's one job: 'texture must feel expensive enough to justify the price'"
    )


class VideoGenerationBrief(BaseModel):
    master_prompt: str = Field(
        description="Complete video generation prompt: product description, world, lighting in DP language, camera behavior, color grade, duration, aspect ratio, final frame"
    )
    negative_prompt: str = Field(description="Specific artifacts, styles, and mistakes the generator must avoid")
    aspect_ratio: Literal["9:16"] = "9:16"
    style_locks: list[str] = Field(default_factory=list, description="Visual rules to preserve across every scene")
    continuity_notes: list[str] = Field(default_factory=list, description="Product, hand, prop, and scene continuity rules")
    asset_requirements: list[str] = Field(default_factory=list, description="Inputs or reference assets needed before generation")
    render_notes: str = Field(description="Model/runtime guidance: motion strength, realism, pacing, cut rhythm, holds")
    color_grade_lut: str = Field(
        description="Specific grade style: 'Teal-Orange S-Curve Lift — lifted blacks, cyan shadows, orange-warm skin' or 'Cold Matte Luxury — raised blacks, desaturated, fine grain'"
    )


class VideoScript(BaseModel):
    duration: Literal[15, 30]
    platform: Platform
    scenes: list[VideoScene]
    generation_brief: VideoGenerationBrief
    caption: str = Field(description="Social post caption — platform-native voice, not a TV commercial")
    hashtags: list[str] = Field(default_factory=list)
    hook_variations: list[str] = Field(
        default_factory=list,
        description="Exactly 5 alternate opening hooks, each using a distinct pattern: aspiration, pain point, insider truth, specific result, curiosity gap"
    )


class CreativeBrief(BaseModel):
    product: ProductSummary
    brand: BrandProfile
    market_context: MarketContext
    creative_direction: CreativeDirection
    photography_ideas: list[PhotographyIdea] = Field(description="Exactly 6 concepts in order: hero, lifestyle, macro, problem-solution, infographic, editorial")
    video_script_15s: VideoScript
    video_script_30s: VideoScript


class GenerateRequest(BaseModel):
    brand_name: str
    amazon_url: Optional[str] = None
    website_url: Optional[str] = None
    style_hint: Optional[Classification] = None
    platform: Platform = "reels"
