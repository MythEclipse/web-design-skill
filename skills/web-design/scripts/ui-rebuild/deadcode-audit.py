#!/usr/bin/env python3
"""Declared-vs-consumed audit for a frontend project.

Answers the four questions that explain why a UI looks the way it does:
  1. CSS classes declared in the global stylesheet vs referenced in components
  2. vendored UI components vs actually imported
  3. package.json dependencies vs imported
  4. declared event/procedure types vs consumed

Usage:  python3 deadcode-audit.py /path/to/frontend [src-relative-subdir]

Assumes a React + Vite + Tailwind layout. Every section is guarded so partial
layouts still produce output instead of a traceback.
"""
import glob
import json
import os
import re
import sys
from collections import Counter

root = sys.argv[1] if len(sys.argv) > 1 else "."
src = os.path.join(root, sys.argv[2] if len(sys.argv) > 2 else "src")
os.chdir(root)

if not os.path.isdir(src):
    sys.exit(f"no such source dir: {src}")

code = [f for f in glob.glob(f"{src}/**/*", recursive=True) if f.endswith((".ts", ".tsx"))]
blobs = {f: open(f, encoding="utf-8", errors="ignore").read() for f in code}
alltext = "\n".join(blobs.values())
app = "\n".join(b for f, b in blobs.items() if "/components/ui/" not in f)
css_files = glob.glob(f"{src}/**/*.css", recursive=True)


# ── 1. CSS classes ────────────────────────────────────────────────────────
if css_files:
    css = "\n".join(open(f, encoding="utf-8", errors="ignore").read() for f in css_files)
    declared = set(re.findall(r"\.([a-zA-Z][\w-]*)\s*\{", css))
    tsx = "\n".join(b for f, b in blobs.items() if f.endswith(".tsx"))
    referenced = {c for c in declared if re.search(r"(?<![\w-])" + re.escape(c) + r"(?![\w-])", tsx)}
    dead = sorted(declared - referenced)
    print(f"\n[1] CSS classes: {len(declared)} declared, {len(referenced)} used, {len(dead)} dead")
    for c in dead:
        print(f"      - {c}")

    dupes = {k: v for k, v in Counter(re.findall(r"@keyframes\s+([\w-]+)", css)).items() if v > 1}
    if dupes:
        print(f"    DUPLICATE @keyframes (last one silently wins): {dupes}")


# ── 2. vendored components ─────────────────────────────────────────────────
ui = sorted(os.path.basename(p)[:-4] for p in glob.glob(f"{src}/components/ui/*.tsx"))
if ui:
    dead = [p for p in ui if not re.search(r"[\"']@/components/ui/" + re.escape(p) + r"[\"']", app)]
    print(f"\n[2] ui primitives: {len(ui)} present, {len(ui) - len(dead)} used, {len(dead)} never imported")
    for d in dead:
        print(f"      - {d}")


# ── 3. dependencies ────────────────────────────────────────────────────────
pkg_path = os.path.join(root, "package.json")
if os.path.exists(pkg_path):
    pkg = json.load(open(pkg_path))
    deps = {**pkg.get("dependencies", {}), **pkg.get("devDependencies", {})}
    css_text = "\n".join(open(f, encoding="utf-8", errors="ignore").read() for f in css_files)
    haystack = alltext + css_text
    unused = [n for n in sorted(deps)
              if not re.search(r"[\"']" + re.escape(n) + r"(?:[/\"'])", haystack)]
    print(f"\n[3] dependencies: {len(deps)} declared, {len(unused)} with no import found")
    print("    VERIFY each before proposing removal:")
    for u in unused:
        note = ""
        if u in ("clsx", "tailwind-merge"):
            note = "  <- often replaced by a drop-in alias; check what is imported instead"
        elif u in ("tailwindcss", "tw-animate-css", "postcss", "autoprefixer"):
            note = "  <- may be imported by CSS, not JS"
        elif u in ("typescript", "oxlint", "@biomejs/biome", "prettier", "eslint"):
            note = "  <- CLI tool, not imported; unused only if no script invokes it"
        print(f"      - {u}{note}")


# ── 4. declared vs consumed event types ────────────────────────────────────
print("\n[4] event types")
for f in glob.glob(f"{src}/**/types.ts", recursive=True):
    declared = set(re.findall(r'^\s*\|\s*"([\w-]+)"',
                              open(f, encoding="utf-8", errors="ignore").read(), re.M))
    if not declared:
        continue
    consumed = set()
    for b in blobs.values():
        consumed |= set(re.findall(r'use\w*Event\(\s*["\']([\w-]+)["\']', b))
        consumed |= set(re.findall(r'case\s+["\']([\w-]+)["\']', b))
    never = sorted(declared - consumed)
    print(f"    {f}: {len(declared)} declared, {len(declared) - len(never)} consumed")
    for n in never:
        print(f"      - {n}")

# ── 5. backend procedures never called ─────────────────────────────────────
print("\n[5] backend procedures never called from the frontend")
for cand in ("services/backend/src/orpc/router.ts", "src/orpc/router.ts"):
    if not os.path.exists(cand):
        continue
    router = open(cand, encoding="utf-8", errors="ignore").read()
    leaves = set(re.findall(r"\n  (\w+):\s*(?:os|summaryHandler|\w+Handler)", router))
    for name in sorted(leaves):
        if not re.search(r"\." + re.escape(name) + r"\(", alltext):
            print(f"      - {cand}: {name}")
    break
