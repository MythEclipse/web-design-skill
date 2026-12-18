# Tactical HUD & GSAP Reactive Stages Pattern

Pola rombak dashboard berbasis **Tactical HUD** yang mengombinasikan layout spasial dengan lifecycle animasi GSAP (`@gsap/react` / `useGSAP`).

## 1. Ergonomi Spasial (Non-Holy Trinity)
- **Top HUD Telemetry Bar:** Status koneksi real-time, active node badge, versi build tanpa memakan vertical viewport.
- **Staggered Metric Cluster:** Mengelompokkan stream telemetry (messages, flagged, 24h unique users, audio buffers) menggunakan visual tile ber-stagger.
- **Side Integrity Gauge:** Menggunakan SVG Radial Gauge untuk rasio kebersihan pesan / health score.
- **Hover Micro-interactions:** Nav rail dock dengan GSAP entry stagger dan tactical HUD tooltip `› Label`.

## 2. GSAP Lifecycle & Cleanup
- Gunakan `useGSAP` dengan `{ scope: containerRef, dependencies: [...] }` untuk mencegah memory leak saat WebSocket/SWR memicu state update.
- Respect `prefers-reduced-motion` secara eksplisit sebelum menjalankan tweens.
- Gunakan `clearProps: "transform,filter"` di akhir animasi agar DOM tidak terkunci CSS transform inline.
