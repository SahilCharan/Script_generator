export type Classification = "luxury" | "premium" | "minimal" | "bold_dtc" | "lifestyle";
export type Platform = "reels" | "tiktok" | "shorts";
export type SceneLabel = "HOOK" | "PROBLEM" | "SOLUTION" | "CTA";

export interface PhotographyIdea {
  title: string;
  setup: string;
  lighting: string;
  lighting_ratio: string;
  key_light_spec: string;
  rim_spec: string;
  color_temperature: string;
  lens_focal: string;
  angle: string;
  props: string[];
  color_grade: string;
  mood_reference: string;
  why_it_works: string;
}

export interface SceneVisual {
  shot_type: string;
  camera_movement: string;
  framing: string;
  lens: string;
  lighting: string;
  color_temperature: string;
  lighting_ratio: string;
  emotional_beat: string;
}

export interface VideoScene {
  scene_no: number;
  timestamp: string;
  label: SceneLabel;
  visual: SceneVisual;
  action: string;
  voiceover?: string | null;
  on_screen_text?: string | null;
  music_cue: string;
  sfx?: string | null;
  b_roll_notes?: string | null;
  transition_in: string;
  transition_out: string;
  director_note: string;
}

export interface VideoGenerationBrief {
  master_prompt: string;
  negative_prompt: string;
  aspect_ratio: "9:16";
  style_locks: string[];
  continuity_notes: string[];
  asset_requirements: string[];
  render_notes: string;
  color_grade_lut: string;
}

export interface VideoScript {
  duration: 15 | 30;
  platform: Platform;
  scenes: VideoScene[];
  generation_brief: VideoGenerationBrief;
  caption: string;
  hashtags: string[];
  hook_variations: string[];
}

export interface CreativeBrief {
  product: {
    name: string;
    category: string;
    one_liner: string;
    materials: string[];
    key_features: string[];
    price_tier: "value" | "mid" | "premium" | "luxury";
  };
  brand: {
    name: string;
    website?: string | null;
    voice_tone: string;
    usps: string[];
    target_persona: string;
    classification: Classification;
    classification_reasoning: string;
  };
  market_context: {
    niche: string;
    top_pain_points: string[];
    emotional_hooks: string[];
    review_sentiment: string;
  };
  creative_direction: {
    mood: string;
    color_palette: string[];
    visual_language: string;
    music_genre: string;
    pacing: "slow" | "medium" | "fast" | "punchy";
    reference_films: string[];
    director_style: string;
    dp_style: string;
    color_grade_style: string;
    edit_rhythm: string;
  };
  photography_ideas: PhotographyIdea[];
  video_script_15s: VideoScript;
  video_script_30s: VideoScript;
}

export interface GenerateResponse {
  job_id: string;
  brief: CreativeBrief;
  intermediates: Record<string, unknown>;
}
