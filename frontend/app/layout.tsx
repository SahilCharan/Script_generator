import "./globals.css";
import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "Script Generator",
  description: "Turn any product into a production-ready script, 6 photo concepts, and a full cinematic brief.",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" className="dark">
      <body className="min-h-screen bg-ink-950 text-ink-100 antialiased">{children}</body>
    </html>
  );
}
