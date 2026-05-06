"use client";
import { useState } from "react";
import type { PhotographyIdea } from "@/lib/types";

export function PhotoIdeaCard({ idea, index }: { idea: PhotographyIdea; index: number }) {
  const [open, setOpen] = useState(false);
  return (
    <div className="rounded-xl border border-ink-700 bg-ink-900 p-4 hover:border-ink-500 transition">
      <div
        className="flex items-start justify-between gap-3 cursor-pointer"
        onClick={() => setOpen(!open)}
      >
        <div className="flex-1 min-w-0">
          <div className="text-xs text-ink-500 mb-0.5 font-mono">{String(index + 1).padStart(2, "0")}</div>
          <div className="font-medium text-ink-100">{idea.title}</div>
          <div className="text-sm text-ink-300 mt-1 line-clamp-2">{idea.setup}</div>
        </div>
        <button className="text-ink-400 hover:text-ink-100 text-xl leading-none shrink-0 mt-1">
          {open ? "−" : "+"}
        </button>
      </div>

      {open && (
        <div className="mt-4 space-y-3 text-sm text-ink-200 border-t border-ink-700 pt-4">
          {/* Mood reference — the creative anchor */}
          {idea.mood_reference && (
            <div className="rounded-lg bg-violet-500/8 border border-violet-500/20 px-3 py-2">
              <div className="text-xs uppercase tracking-wide text-violet-400 mb-0.5">Visual reference</div>
              <div className="text-sm text-violet-200 italic">{idea.mood_reference}</div>
            </div>
          )}

          {/* Lighting block */}
          <div className="rounded-lg bg-ink-800 border border-ink-700 px-3 py-2.5 space-y-2">
            <div className="text-xs uppercase tracking-wide text-ink-400 font-semibold">Lighting setup</div>
            <Row label="Full setup" v={idea.lighting} />
            <div className="grid grid-cols-2 gap-2">
              <Row label="Ratio" v={idea.lighting_ratio} />
              <Row label="Color temp" v={idea.color_temperature} />
            </div>
            <Row label="Key light" v={idea.key_light_spec} />
            <Row label="Rim / back" v={idea.rim_spec} />
          </div>

          {/* Camera */}
          <div className="grid grid-cols-2 gap-2">
            <Row label="Lens" v={idea.lens_focal} />
            <Row label="Angle" v={idea.angle} />
          </div>

          <Row label="Color grade" v={idea.color_grade} />

          {idea.props.length > 0 && (
            <Row label="Props" v={idea.props.join(", ")} />
          )}

          <div className="rounded-lg bg-emerald-500/8 border border-emerald-500/20 px-3 py-2">
            <div className="text-xs uppercase tracking-wide text-emerald-400 mb-0.5">Why it works</div>
            <div className="text-sm text-emerald-200">{idea.why_it_works}</div>
          </div>
        </div>
      )}
    </div>
  );
}

function Row({ label, v }: { label: string; v: string }) {
  return (
    <div>
      <div className="text-xs text-ink-400 uppercase tracking-wide">{label}</div>
      <div className="text-ink-200">{v}</div>
    </div>
  );
}
