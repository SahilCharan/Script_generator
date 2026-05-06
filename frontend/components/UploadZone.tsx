"use client";
import { useRef, useState } from "react";

export function UploadZone({
  onFiles,
  files,
}: {
  onFiles: (files: File[]) => void;
  files: File[];
}) {
  const inputRef = useRef<HTMLInputElement>(null);
  const [drag, setDrag] = useState(false);

  return (
    <div
      onDragOver={(e) => {
        e.preventDefault();
        setDrag(true);
      }}
      onDragLeave={() => setDrag(false)}
      onDrop={(e) => {
        e.preventDefault();
        setDrag(false);
        const dropped = Array.from(e.dataTransfer.files).filter((f) =>
          f.type.startsWith("image/"),
        );
        if (dropped.length) onFiles([...files, ...dropped]);
      }}
      onClick={() => inputRef.current?.click()}
      className={`cursor-pointer rounded-2xl border-2 border-dashed p-8 text-center transition ${
        drag ? "border-accent bg-ink-800" : "border-ink-600 bg-ink-900 hover:border-ink-500"
      }`}
    >
      <input
        ref={inputRef}
        type="file"
        accept="image/*"
        multiple
        hidden
        onChange={(e) => {
          const picked = Array.from(e.target.files || []);
          if (picked.length) onFiles([...files, ...picked]);
        }}
      />
      <div className="text-4xl mb-2">📷</div>
      <div className="text-ink-100 font-medium mb-1">Drop your product photos here</div>
      <div className="text-sm text-ink-400">or click to pick — JPG, PNG, WEBP</div>
      {files.length > 0 && (
        <div className="mt-4 flex flex-wrap justify-center gap-2">
          {files.map((f, i) => (
            <div
              key={i}
              className="px-3 py-1 rounded-full bg-ink-800 border border-ink-600 text-xs text-ink-200"
            >
              {f.name}
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
