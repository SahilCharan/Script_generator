"use client";
import { useState } from "react";
import { UploadZone } from "@/components/UploadZone";
import { StageProgress } from "@/components/StageProgress";
import { BrandSummary } from "@/components/BrandSummary";
import { PhotoIdeaCard } from "@/components/PhotoIdeaCard";
import { ScriptView } from "@/components/ScriptView";
import type { GenerateResponse, Platform } from "@/lib/types";

const PLATFORMS: { id: Platform; label: string }[] = [
  { id: "reels", label: "Instagram Reels" },
  { id: "tiktok", label: "TikTok" },
  { id: "shorts", label: "YouTube Shorts" },
];

export default function Home() {
  const [brand, setBrand] = useState("");
  const [amazon, setAmazon] = useState("");
  const [website, setWebsite] = useState("");
  const [platform, setPlatform] = useState<Platform>("reels");
  const [files, setFiles] = useState<File[]>([]);
  const [duration, setDuration] = useState<15 | 30>(30);

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [result, setResult] = useState<GenerateResponse | null>(null);

  const canGo = brand.trim().length > 0 && !loading;

  const onGenerate = async () => {
    setError(null);
    setResult(null);
    setLoading(true);
    try {
      const fd = new FormData();
      fd.append("brand_name", brand);
      if (amazon) fd.append("amazon_url", amazon);
      if (website) fd.append("website_url", website);
      fd.append("platform", platform);
      for (const f of files) fd.append("images", f);
      const base = process.env.NEXT_PUBLIC_BACKEND_URL || "";
      const r = await fetch(`${base}/api/generate`, { method: "POST", body: fd });
      if (!r.ok) throw new Error(await r.text());
      setResult(await r.json());
    } catch (e: unknown) {
      setError(e instanceof Error ? e.message : "Something went wrong");
    } finally {
      setLoading(false);
    }
  };

  const script = result && (duration === 15 ? result.brief.video_script_15s : result.brief.video_script_30s);

  return (
    <main className="mx-auto max-w-5xl px-4 py-10 space-y-10">
      <header className="flex items-center justify-between">
        <div>
          <div className="text-2xl font-semibold tracking-tight">✦ Script Generator</div>
          <div className="text-sm text-ink-400">Turn any product into a cinematic brief, 6 photo concepts, and a production-ready script.</div>
        </div>
      </header>

      {/* Step 1 — Inputs */}
      <section className="rounded-2xl border border-ink-700 bg-ink-900 p-6 space-y-5">
        <div className="text-sm uppercase tracking-wide text-ink-400">Step 1 — Tell us about the product</div>

        <Field label="Brand name *">
          <input
            value={brand}
            onChange={(e) => setBrand(e.target.value)}
            placeholder="e.g. Maple & Oak"
            className="input"
          />
        </Field>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <Field label="Amazon product link">
            <input
              value={amazon}
              onChange={(e) => setAmazon(e.target.value)}
              placeholder="https://amazon.com/dp/..."
              className="input"
            />
          </Field>
          <Field label="Brand website">
            <input
              value={website}
              onChange={(e) => setWebsite(e.target.value)}
              placeholder="https://yourbrand.com"
              className="input"
            />
          </Field>
        </div>

        <Field label="Product photos">
          <UploadZone files={files} onFiles={setFiles} />
        </Field>

        <Field label="Where is this going?">
          <div className="flex flex-wrap gap-2">
            {PLATFORMS.map((p) => (
              <button
                key={p.id}
                onClick={() => setPlatform(p.id)}
                className={`px-4 py-2 rounded-xl border text-sm ${
                  platform === p.id
                    ? "bg-accent text-ink-950 border-accent"
                    : "bg-ink-800 text-ink-200 border-ink-600 hover:border-ink-400"
                }`}
              >
                {p.label}
              </button>
            ))}
          </div>
        </Field>

        <div className="pt-2">
          <button
            onClick={onGenerate}
            disabled={!canGo}
            className="w-full md:w-auto px-6 py-3 rounded-xl bg-accent text-ink-950 font-medium disabled:opacity-40 disabled:cursor-not-allowed hover:bg-accent-soft transition"
          >
            {loading ? "Working…" : "✦ Generate my script"}
          </button>
          {error && <div className="mt-3 text-sm text-rose-300">Error: {error}</div>}
        </div>
      </section>

      {/* Step 2 — Progress */}
      {loading && (
        <section className="space-y-2">
          <div className="text-sm uppercase tracking-wide text-ink-400">Step 2 — We're thinking…</div>
          <StageProgress active />
          <div className="text-xs text-ink-500">This usually takes 30–60 seconds.</div>
        </section>
      )}

      {/* Step 3 — Output */}
      {result && (
        <section className="space-y-6">
          <div className="text-sm uppercase tracking-wide text-ink-400">Step 3 — Your creative brief</div>

          <BrandSummary brief={result.brief} />

          <div>
            <div className="text-lg font-medium mb-3">📸 Photography ideas</div>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
              {result.brief.photography_ideas.map((idea, i) => (
                <PhotoIdeaCard key={i} idea={idea} index={i} />
              ))}
            </div>
          </div>

          <div>
            <div className="flex items-center justify-between mb-3">
              <div className="text-lg font-medium">🎬 Video script</div>
              <div className="flex gap-2">
                {[15, 30].map((d) => (
                  <button
                    key={d}
                    onClick={() => setDuration(d as 15 | 30)}
                    className={`px-3 py-1 rounded-lg text-sm border ${
                      duration === d
                        ? "bg-accent text-ink-950 border-accent"
                        : "bg-ink-800 text-ink-200 border-ink-600"
                    }`}
                  >
                    {d}s
                  </button>
                ))}
              </div>
            </div>
            {script && <ScriptView script={script} />}
          </div>
        </section>
      )}
    </main>
  );
}

function Field({ label, children }: { label: string; children: React.ReactNode }) {
  return (
    <div>
      <div className="text-xs uppercase tracking-wide text-ink-400 mb-1.5">{label}</div>
      {children}
    </div>
  );
}
