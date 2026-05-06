"use client";

const stages = [
  { key: "visual", label: "Looking at your photos", emoji: "👀" },
  { key: "brand", label: "Reading your brand site", emoji: "🌐" },
  { key: "market", label: "Checking Amazon reviews", emoji: "🛒" },
  { key: "write", label: "Writing your script", emoji: "✍️" },
];

export function StageProgress({ active }: { active: boolean }) {
  return (
    <div className="rounded-2xl border border-ink-700 bg-ink-900 p-6">
      <div className="text-sm text-ink-400 mb-4">Working on it…</div>
      <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
        {stages.map((s) => (
          <div
            key={s.key}
            className={`rounded-xl p-4 border ${
              active ? "border-accent/40 bg-ink-800" : "border-ink-700 bg-ink-900"
            }`}
          >
            <div className="text-2xl mb-1">{s.emoji}</div>
            <div className="text-sm font-medium">{s.label}</div>
            {active && (
              <div className="mt-2 h-1 rounded-full bg-ink-700 overflow-hidden">
                <div className="h-full w-1/2 bg-accent animate-pulse" />
              </div>
            )}
          </div>
        ))}
      </div>
    </div>
  );
}
