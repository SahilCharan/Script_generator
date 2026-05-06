"use client";
import { useState } from "react";
import type { VideoScript } from "@/lib/types";

const LABEL_COLORS: Record<string, string> = {
  HOOK: "bg-rose-500/15 text-rose-300 border-rose-500/30",
  PROBLEM: "bg-amber-500/15 text-amber-300 border-amber-500/30",
  SOLUTION: "bg-emerald-500/15 text-emerald-300 border-emerald-500/30",
  CTA: "bg-sky-500/15 text-sky-300 border-sky-500/30",
};

export function ScriptView({ script }: { script: VideoScript }) {
  const [copied, setCopied] = useState(false);

  const plain = buildPlainText(script);

  return (
    <div className="space-y-3">
      <div className="flex justify-between items-center">
        <div className="text-sm text-ink-400">
          {script.duration}-sec {script.platform} · {script.scenes.length} scenes
        </div>
        <button
          onClick={() => {
            navigator.clipboard.writeText(plain);
            setCopied(true);
            setTimeout(() => setCopied(false), 1500);
          }}
          className="text-sm px-3 py-1.5 rounded-lg bg-ink-800 border border-ink-600 hover:border-ink-400 transition"
        >
          {copied ? "Copied ✓" : "Copy Full Script"}
        </button>
      </div>

      {script.scenes.map((s) => (
        <div key={s.scene_no} className="rounded-xl border border-ink-700 bg-ink-900 p-4 space-y-3">
          {/* Scene header */}
          <div className="flex items-center gap-2">
            <span
              className={`text-xs px-2 py-0.5 rounded border font-mono ${
                LABEL_COLORS[s.label] || "bg-ink-700 text-ink-200 border-ink-600"
              }`}
            >
              {s.label}
            </span>
            <span className="text-xs text-ink-400 font-mono">{s.timestamp}</span>
            <span className="text-xs text-ink-500">Scene {s.scene_no}</span>
          </div>

          {/* Director's note — the most important thing */}
          {s.director_note && (
            <div className="rounded-lg bg-rose-500/8 border border-rose-500/20 px-3 py-2">
              <div className="text-xs uppercase tracking-wide text-rose-400 mb-0.5">Director's note</div>
              <div className="text-sm text-rose-200 italic">{s.director_note}</div>
            </div>
          )}

          {/* Emotional beat */}
          {s.visual.emotional_beat && (
            <div className="rounded-lg bg-violet-500/8 border border-violet-500/20 px-3 py-2">
              <div className="text-xs uppercase tracking-wide text-violet-400 mb-0.5">Emotional beat</div>
              <div className="text-sm text-violet-200">{s.visual.emotional_beat}</div>
            </div>
          )}

          <div className="text-sm text-ink-200 space-y-2">
            {/* Camera & framing */}
            <Row label="Shot" v={s.visual.shot_type} />
            <Row label="Camera" v={s.visual.camera_movement} />
            <Row label="Framing" v={s.visual.framing} />
            <Row label="Lens" v={s.visual.lens} />

            {/* Lighting block */}
            <div className="rounded-lg bg-ink-800 border border-ink-700 px-3 py-2 space-y-1.5">
              <div className="text-xs uppercase tracking-wide text-ink-400 mb-1">Lighting</div>
              <Row label="Setup" v={s.visual.lighting} />
              <div className="grid grid-cols-2 gap-2">
                <Row label="Ratio" v={s.visual.lighting_ratio} />
                <Row label="Color temp" v={s.visual.color_temperature} />
              </div>
            </div>

            <Row label="Action" v={s.action} />
            {s.voiceover && <Row label="Voiceover" v={`"${s.voiceover}"`} highlight />}
            {s.on_screen_text && <Row label="On-screen text" v={s.on_screen_text} highlight />}
            <Row label="Music" v={s.music_cue} />
            {s.sfx && <Row label="SFX" v={s.sfx} />}
            {s.b_roll_notes && <Row label="B-roll" v={s.b_roll_notes} />}

            <div className="flex gap-4 text-xs text-ink-500 pt-1 border-t border-ink-800">
              <span>In: <span className="text-ink-400">{s.transition_in}</span></span>
              <span>Out: <span className="text-ink-400">{s.transition_out}</span></span>
            </div>
          </div>
        </div>
      ))}

      {/* Video generation package */}
      <div className="rounded-xl border border-accent/30 bg-accent/5 p-4 space-y-3">
        <div className="text-xs uppercase tracking-wide text-accent font-semibold">Video generation package</div>
        <div className="text-sm text-ink-200 space-y-3">
          <Row label="Master prompt" v={script.generation_brief.master_prompt} />
          {script.generation_brief.color_grade_lut && (
            <Row label="Color grade / LUT" v={script.generation_brief.color_grade_lut} />
          )}
          <Row label="Negative prompt" v={script.generation_brief.negative_prompt} />
          <div>
            <div className="text-xs text-ink-400 uppercase tracking-wide mb-1">Style locks</div>
            <ul className="space-y-0.5">
              {script.generation_brief.style_locks.map((l, i) => (
                <li key={i} className="text-ink-300 before:content-['—'] before:mr-2 before:text-ink-600">{l}</li>
              ))}
            </ul>
          </div>
          <div>
            <div className="text-xs text-ink-400 uppercase tracking-wide mb-1">Continuity</div>
            <ul className="space-y-0.5">
              {script.generation_brief.continuity_notes.map((n, i) => (
                <li key={i} className="text-ink-300 before:content-['—'] before:mr-2 before:text-ink-600">{n}</li>
              ))}
            </ul>
          </div>
          <div>
            <div className="text-xs text-ink-400 uppercase tracking-wide mb-1">Assets needed</div>
            <ul className="space-y-0.5">
              {script.generation_brief.asset_requirements.map((a, i) => (
                <li key={i} className="text-ink-300 before:content-['—'] before:mr-2 before:text-ink-600">{a}</li>
              ))}
            </ul>
          </div>
          <Row label="Render notes" v={script.generation_brief.render_notes} />
        </div>
      </div>

      {/* Caption */}
      <div className="rounded-xl border border-ink-700 bg-ink-900 p-4">
        <div className="text-xs uppercase tracking-wide text-ink-400 mb-1">Caption</div>
        <div className="text-sm text-ink-200 whitespace-pre-wrap">{script.caption}</div>
        {script.hashtags.length > 0 && (
          <div className="mt-2 text-xs text-ink-400">
            {script.hashtags.map((h) => (h.startsWith("#") ? h : "#" + h)).join(" ")}
          </div>
        )}
      </div>

      {/* Hook variations */}
      {script.hook_variations.length > 0 && (
        <div className="rounded-xl border border-ink-700 bg-ink-900 p-4">
          <div className="text-xs uppercase tracking-wide text-ink-400 mb-2">Hook variations to A/B test</div>
          <ol className="text-sm text-ink-200 space-y-1.5 list-none">
            {script.hook_variations.map((h, i) => {
              const patterns = ["Aspiration", "Pain point", "Insider truth", "Specific result", "Curiosity gap"];
              return (
                <li key={i} className="flex gap-2">
                  <span className="text-xs text-ink-500 mt-0.5 w-24 shrink-0">{patterns[i] || `Hook ${i + 1}`}</span>
                  <span className="text-ink-200">"{h}"</span>
                </li>
              );
            })}
          </ol>
        </div>
      )}
    </div>
  );
}

function Row({ label, v, highlight }: { label: string; v: string; highlight?: boolean }) {
  return (
    <div>
      <div className="text-xs text-ink-400 uppercase tracking-wide">{label}</div>
      <div className={highlight ? "text-white font-medium" : ""}>{v}</div>
    </div>
  );
}

function buildPlainText(s: VideoScript): string {
  const lines: string[] = [];
  lines.push(`${s.duration}s ${s.platform.toUpperCase()} SCRIPT`);
  lines.push("=".repeat(60));
  lines.push("");

  for (const sc of s.scenes) {
    lines.push(`[${sc.label} · ${sc.timestamp}]`);
    if (sc.director_note) lines.push(`DIRECTOR: ${sc.director_note}`);
    if (sc.visual.emotional_beat) lines.push(`BEAT: ${sc.visual.emotional_beat}`);
    lines.push(`Shot: ${sc.visual.shot_type}`);
    lines.push(`Camera: ${sc.visual.camera_movement}`);
    lines.push(`Framing: ${sc.visual.framing}`);
    lines.push(`Lens: ${sc.visual.lens}`);
    lines.push(`Lighting: ${sc.visual.lighting}`);
    lines.push(`  Ratio: ${sc.visual.lighting_ratio} · Temp: ${sc.visual.color_temperature}`);
    lines.push(`Action: ${sc.action}`);
    if (sc.voiceover) lines.push(`VO: "${sc.voiceover}"`);
    if (sc.on_screen_text) lines.push(`Text: ${sc.on_screen_text}`);
    lines.push(`Music: ${sc.music_cue}`);
    if (sc.sfx) lines.push(`SFX: ${sc.sfx}`);
    if (sc.b_roll_notes) lines.push(`B-roll: ${sc.b_roll_notes}`);
    lines.push(`Transition out: ${sc.transition_out}`);
    lines.push("");
  }

  lines.push("VIDEO GENERATION PACKAGE:");
  lines.push("-".repeat(40));
  lines.push(`Master prompt: ${s.generation_brief.master_prompt}`);
  if (s.generation_brief.color_grade_lut) lines.push(`Color grade / LUT: ${s.generation_brief.color_grade_lut}`);
  lines.push(`Negative prompt: ${s.generation_brief.negative_prompt}`);
  lines.push(`Style locks:\n${s.generation_brief.style_locks.map((l) => `  — ${l}`).join("\n")}`);
  lines.push(`Continuity:\n${s.generation_brief.continuity_notes.map((n) => `  — ${n}`).join("\n")}`);
  lines.push(`Assets needed:\n${s.generation_brief.asset_requirements.map((a) => `  — ${a}`).join("\n")}`);
  lines.push(`Render notes: ${s.generation_brief.render_notes}`);
  lines.push("");
  lines.push("CAPTION:");
  lines.push(s.caption);
  if (s.hashtags.length) lines.push(s.hashtags.map((h) => (h.startsWith("#") ? h : "#" + h)).join(" "));
  lines.push("");
  lines.push("HOOKS:");
  const patterns = ["Aspiration", "Pain point", "Insider truth", "Specific result", "Curiosity gap"];
  s.hook_variations.forEach((h, i) => lines.push(`  ${patterns[i] || `Hook ${i + 1}`}: "${h}"`));

  return lines.join("\n");
}
