"use client";
import type { CreativeBrief } from "@/lib/types";

const CLASS_LABEL: Record<string, string> = {
  luxury: "Luxury",
  premium: "Premium",
  minimal: "Minimal",
  bold_dtc: "Bold DTC",
  lifestyle: "Lifestyle",
};

export function BrandSummary({ brief }: { brief: CreativeBrief }) {
  const { product, brand, creative_direction } = brief;
  const cd = creative_direction;

  return (
    <div className="rounded-2xl border border-ink-700 bg-ink-900 p-6 space-y-5">
      {/* Tier badges */}
      <div className="flex flex-wrap items-center gap-2">
        <span className="text-xs px-2 py-0.5 rounded-full bg-accent/15 text-accent border border-accent/30 font-medium">
          {CLASS_LABEL[brand.classification] || brand.classification}
        </span>
        <span className="text-xs px-2 py-0.5 rounded-full bg-ink-800 text-ink-300 border border-ink-600">
          {product.price_tier} tier
        </span>
        <span className="text-xs px-2 py-0.5 rounded-full bg-ink-800 text-ink-300 border border-ink-600">
          {cd.pacing} pacing
        </span>
      </div>

      {/* Product headline */}
      <div>
        <div className="text-xl font-semibold">{product.name}</div>
        <div className="text-sm text-ink-300 mt-0.5">{product.one_liner}</div>
      </div>

      {/* Brand + buyer */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4 text-sm">
        <Field label="Brand voice" v={brand.voice_tone} />
        <Field label="Target buyer" v={brand.target_persona} />
        <Field label="Tier reasoning" v={brand.classification_reasoning} />
        <Field label="Creative mood" v={cd.mood} />
      </div>

      {/* Cinematic direction — the new section */}
      <div className="rounded-xl border border-ink-700 bg-ink-800/50 p-4 space-y-3">
        <div className="text-xs uppercase tracking-wide text-ink-400 font-semibold">Cinematic direction</div>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-3 text-sm">
          <Field label="Director style" v={cd.director_style} />
          <Field label="DP / lighting style" v={cd.dp_style} />
          <Field label="Color grade" v={cd.color_grade_style} />
          <Field label="Edit rhythm" v={cd.edit_rhythm} />
          <Field label="Music genre" v={cd.music_genre} />
          <Field label="Visual language" v={cd.visual_language} />
        </div>
      </div>

      {/* Reference films */}
      {cd.reference_films.length > 0 && (
        <div>
          <div className="text-xs uppercase tracking-wide text-ink-400 mb-2">Reference films & campaigns</div>
          <ul className="space-y-1">
            {cd.reference_films.map((ref, i) => (
              <li key={i} className="text-sm text-ink-300 flex gap-2">
                <span className="text-ink-600">—</span>
                <span>{ref}</span>
              </li>
            ))}
          </ul>
        </div>
      )}

      {/* Color palette */}
      {cd.color_palette.length > 0 && (
        <div>
          <div className="text-xs uppercase tracking-wide text-ink-400 mb-2">Color palette</div>
          <div className="flex flex-wrap gap-2">
            {cd.color_palette.map((c, i) => {
              const looksHex = /^#?[0-9a-f]{6}$/i.test(c);
              const hex = looksHex ? (c.startsWith("#") ? c : "#" + c) : null;
              return (
                <div
                  key={i}
                  className="flex items-center gap-2 px-2 py-1 rounded-lg bg-ink-800 border border-ink-600 text-xs"
                >
                  {hex && <span className="w-4 h-4 rounded" style={{ background: hex }} />}
                  <span className="text-ink-200">{c}</span>
                </div>
              );
            })}
          </div>
        </div>
      )}

      {/* USPs */}
      {brand.usps.length > 0 && (
        <div>
          <div className="text-xs uppercase tracking-wide text-ink-400 mb-2">Unique selling points</div>
          <ul className="space-y-1">
            {brand.usps.map((usp, i) => (
              <li key={i} className="text-sm text-ink-200 flex gap-2">
                <span className="text-accent">·</span>
                <span>{usp}</span>
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}

function Field({ label, v }: { label: string; v: string }) {
  return (
    <div>
      <div className="text-xs uppercase tracking-wide text-ink-400 mb-0.5">{label}</div>
      <div className="text-ink-200">{v}</div>
    </div>
  );
}
