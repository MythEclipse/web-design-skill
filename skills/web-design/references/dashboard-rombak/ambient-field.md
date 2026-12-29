
# Ambient field — background generatif (bukan template)

Working code pattern untuk background ambient generative yang BUKAN template.

## AmbientField.tsx (full-bleed canvas haze)

```tsx
"use client";
import { useEffect, useRef } from "react";

type Signal = "neutral" | "signal" | "amber" | "vermilion";
const SIGNAL_RGB: Record<Signal, [number, number, number]> = {
  neutral: [0.52, 0.49, 0.46],
  signal: [0.78, 0.85, 0.62],
  amber: [0.95, 0.78, 0.42],
  vermilion: [0.86, 0.32, 0.28],
};

export function AmbientField({ load = 0.3, signal = "signal" }: { load?: number; signal?: Signal }) {
  const canvasRef = useRef<HTMLCanvasElement | null>(null);
  const loadRef = useRef(load);
  const signalRef = useRef<[number, number, number]>(SIGNAL_RGB[signal]);
  const rafRef = useRef<number>(0);

  useEffect(() => { loadRef.current = load; }, [load]);
  useEffect(() => { signalRef.current = SIGNAL_RGB[signal]; }, [signal]);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext("2d");
    if (!ctx) return;
    let w = 0, h = 0;
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    const resize = () => {
      w = canvas.clientWidth; h = canvas.clientHeight;
      canvas.width = w * dpr; canvas.height = h * dpr;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    };
    resize();
    const ro = new ResizeObserver(resize);
    ro.observe(canvas);

    const N = 90;
    const pts = Array.from({ length: N }, () => ({
      x: Math.random(), y: Math.random(),
      z: Math.random() * 0.8 + 0.2,
      vx: (Math.random() - 0.5) * 0.0004,
      vy: (Math.random() - 0.5) * 0.0004,
      r: Math.random() * 1.5 + 0.5,
    }));

    const draw = () => {
      const [cr, cg, cb] = signalRef.current;
      const speed = 0.4 + loadRef.current * 1.6;
      ctx.fillStyle = "rgba(244, 240, 234, 0.06)";
      ctx.fillRect(0, 0, w, h);
      for (const p of pts) {
        p.x += p.vx * speed; p.y += p.vy * speed;
        if (p.x < 0) p.x += 1; if (p.x > 1) p.x -= 1;
        if (p.y < 0) p.y += 1; if (p.y > 1) p.y -= 1;
        const px = p.x * w, py = p.y * h;
        const rad = p.r * p.z * (1 + loadRef.current);
        const alpha = 0.05 + p.z * 0.12;
        ctx.beginPath(); ctx.arc(px, py, rad, 0, Math.PI * 2);
        ctx.fillStyle = `rgba(${Math.round(cr*255)}, ${Math.round(cg*255)}, ${Math.round(cb*255)}, ${alpha})`;
        ctx.fill();
      }
      const grad = ctx.createRadialGradient(w/2, h/2, 0, w/2, h/2, Math.max(w,h)*0.6);
      grad.addColorStop(0, `rgba(${Math.round(cr*255)}, ${Math.round(cg*255)}, ${Math.round(cb*255)}, 0.03)`);
      grad.addColorStop(1, "rgba(0,0,0,0)");
      ctx.fillStyle = grad; ctx.fillRect(0, 0, w, h);
      rafRef.current = requestAnimationFrame(draw);
    };
    rafRef.current = requestAnimationFrame(draw);
    return () => { cancelAnimationFrame(rafRef.current); ro.disconnect(); };
  }, []);

  return (
    <canvas ref={canvasRef} aria-hidden
      className="pointer-events-none absolute inset-0 -z-10 h-full w-full" />
  );
}
```

## View layout (floating overlay, bukan container)

```tsx
<div className="relative h-[calc(100svh-3rem)] w-full overflow-hidden bg-[var(--color-canvas)]">
  <AmbientField load={load} signal={signal} />

  {/* metric cluster — top right, floating, no box */}
  <div className="absolute right-6 top-6 flex flex-col items-end gap-1 font-mono text-right">
    <span className="text-[10px] uppercase tracking-[0.3em] text-[var(--color-ink-soft)]">watched</span>
    <span className="display text-5xl font-medium tabular-nums leading-none text-[var(--color-ink)]">
      {total.toLocaleString()}
    </span>
    {/* clean / warn / flag counts */}
  </div>

  {/* headline — bottom left, massive */}
  <div className="absolute bottom-20 left-6 max-w-[60vw]">
    <h1 className="display text-[clamp(3rem,9vw,7rem)] font-medium leading-[0.95] tracking-tight text-[var(--color-ink)]">
    </h1>
  </div>

  {/* event ribbon — center drift */}
  <div className="absolute left-1/2 top-1/2 w-[min(90vw,900px)] -translate-x-1/2 -translate-y-1/2">
    {/* seed events mapped from activity.daily */}
  </div>

  {/* command whisper — very bottom */}
  <div className="absolute inset-x-0 bottom-0"><DashCommandLine /></div>
</div>
```

## Layout root (scope routing biar gak regress)

```tsx
// (dashboard)/layout.tsx
const pathname = usePathname();
const isConsole = pathname === "/dashboard" || pathname === "/dashboard/";
// isConsole → <AmbientShell>{children}</AmbientShell>  (no TopBar/LeftRail)
// else → <ClassicShell>...  (Spine + StatusBar + padded main)
```

AmbientShell: `<div className="h-[calc(100svh-3rem)] w-full overflow-hidden">{children}</div>`
— tidak ada shell chrome sama sekali.
