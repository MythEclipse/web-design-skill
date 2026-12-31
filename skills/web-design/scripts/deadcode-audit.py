#!/usr/bin/env python3
"""Declared-vs-consumed audit for a frontend project.

Checks:
  1. CSS classes declared in stylesheets vs referenced in source (separating
     classes matching dynamic template-literal prefixes so they aren't falsely
     reported as dead) + duplicate @keyframes
  2. Vendored UI primitives (components/ui/*.tsx) vs actually imported
  3. package.json dependencies vs imported
  4. Declared union event types vs consumed

Usage:
  python3 deadcode-audit.py [project_root] [src_subdir] [--json]
"""
import argparse
import glob
import json
import os
import re
import sys
from collections import Counter

EXCLUDE_DIRS = {"node_modules", "dist", ".next", "build", ".git", "coverage"}
SOURCE_EXTS = (".ts", ".tsx", ".js", ".jsx", ".vue", ".svelte", ".html")


def _walk_files(base_dir: str, exts: tuple) -> list:
    out = []
    for dirpath, dirnames, filenames in os.walk(base_dir):
        dirnames[:] = [d for d in dirnames if d not in EXCLUDE_DIRS]
        for name in filenames:
            if name.endswith(exts):
                out.append(os.path.join(dirpath, name))
    return sorted(out)


def _find_dynamic_prefixes(text: str) -> set:
    prefixes = set()
    # Template literals like `status-${tone}` or `badge-${variant}`
    for m in re.finditer(r"([a-zA-Z][\w-]*-)\$\{", text):
        prefixes.add(m.group(1))
    # String concatenation like 'status-' + tone
    for m in re.finditer(r"[\"']([a-zA-Z][\w-]*)[\"']\s*\+", text):
        prefixes.add(m.group(1))
    return prefixes


def _strip_code_comments(text: str) -> str:
    """Remove block and line comments so comment-only mentions don't count as references.

    Line comments are matched only after whitespace or code punctuation, so
    `https://` URLs are not split open.
    """
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.DOTALL)
    return re.sub(r"(?<=[\s{(,;])//[^\n]*", "", text)


def main() -> int:
    parser = argparse.ArgumentParser(description="Declared-vs-consumed frontend audit.")
    parser.add_argument("root", nargs="?", default=".", help="Project root directory (default: .)")
    parser.add_argument("subdir", nargs="?", default="src", help="Source subdirectory (default: src)")
    parser.add_argument("--json", action="store_true", dest="json_output", help="Emit JSON output")
    args = parser.parse_args()

    root = os.path.abspath(args.root)
    src = os.path.abspath(os.path.join(root, args.subdir))
    if not os.path.isdir(src):
        sys.exit(f"no such source dir: {src}")

    code = _walk_files(src, SOURCE_EXTS)
    blobs = {f: open(f, encoding="utf-8", errors="ignore").read() for f in code}
    alltext = "\n".join(blobs.values())
    comment_free = _strip_code_comments(alltext)
    app = "\n".join(b for f, b in blobs.items() if f"{os.sep}components{os.sep}ui{os.sep}" not in f)
    css_files = _walk_files(src, (".css",))

    report = {
        "root": root,
        "src": src,
        "css": None,
        "ui_primitives": None,
        "dependencies": None,
        "event_types": [],
    }

    # 1. CSS classes & duplicate @keyframes
    if css_files:
        css = "\n".join(open(f, encoding="utf-8", errors="ignore").read() for f in css_files)
        css_no_comments = re.sub(r"/\*.*?\*/", "", css, flags=re.DOTALL)
        declared = set()
        for header in re.findall(r"([^{};]+)\{", css_no_comments):
            if header.strip().startswith("@"):
                continue
            declared |= set(re.findall(r"\.([a-zA-Z][\w-]*)", header))
        referenced = {c for c in declared if re.search(r"(?<![\w-])" + re.escape(c) + r"(?![\w-])", comment_free)}
        prefixes = _find_dynamic_prefixes(alltext)
        unmatched = sorted(declared - referenced)
        possibly_dynamic = [c for c in unmatched if any(c.startswith(p) for p in prefixes)]
        dead = [c for c in unmatched if c not in possibly_dynamic]
        dupes = {k: v for k, v in Counter(re.findall(r"@keyframes\s+([\w-]+)", css_no_comments)).items() if v > 1}
        report["css"] = {
            "declared": len(declared),
            "used": len(referenced),
            "possibly_dynamic": possibly_dynamic,
            "dead": dead,
            "duplicate_keyframes": dupes,
        }

    # 2. Vendored UI primitives (.tsx/.jsx/.ts/.vue/.svelte)
    ui_dir = os.path.join(src, "components", "ui")
    ui = sorted(
        {
            os.path.splitext(os.path.basename(p))[0]
            for ext in ("*.tsx", "*.jsx", "*.ts", "*.vue", "*.svelte")
            for p in glob.glob(os.path.join(ui_dir, ext))
        }
    )
    if ui:
        dead_ui = [p for p in ui if not re.search(r"[\"']@/components/ui/" + re.escape(p) + r"(?:\.[a-z]+)?[\"']", app)]
        report["ui_primitives"] = {"present": len(ui), "used": len(ui) - len(dead_ui), "dead": dead_ui}

    # 3. Dependencies
    pkg_path = os.path.join(root, "package.json")
    if os.path.exists(pkg_path):
        try:
            with open(pkg_path, encoding="utf-8") as fh:
                pkg = json.load(fh)
        except (ValueError, OSError) as exc:
            # Malformed or unreadable package.json must not abort the whole audit.
            report["dependencies"] = {"declared": 0, "unused": [], "error": f"{pkg_path}: {exc}"}
            pkg = None
        if pkg is not None:
            deps = {**pkg.get("dependencies", {}), **pkg.get("devDependencies", {})}
            css_text = "\n".join(open(f, encoding="utf-8", errors="ignore").read() for f in css_files)
            haystack = comment_free + css_text
            unused = [n for n in sorted(deps) if not re.search(r"[\"]" + re.escape(n) + r"(?:[\"/'])", haystack)]
            report["dependencies"] = {"declared": len(deps), "unused": unused}

    # 4. Declared vs consumed event types
    for f in _walk_files(src, ("types.ts",)):
        text = open(f, encoding="utf-8", errors="ignore").read()
        declared_ev = set(re.findall(r'^\s*\|\s*"([\w-]+)"', text, re.M))
        if not declared_ev:
            continue
        consumed = set()
        for b in blobs.values():
            consumed |= set(re.findall(r'use\w*Event\(\s*["\']([\w-]+)["\']', b))
            consumed |= set(re.findall(r'case\s+["\']([\w-]+)["\']', b))
        never = sorted(declared_ev - consumed)
        report["event_types"].append({
            "file": os.path.relpath(f, root),
            "declared": len(declared_ev),
            "consumed": len(declared_ev) - len(never),
            "never_consumed": never,
        })

    if args.json_output:
        print(json.dumps(report, indent=2))
        return 0

    if report["css"]:
        c = report["css"]
        print(f"\n[1] CSS classes: {c['declared']} declared, {c['used']} used, "
              f"{len(c['possibly_dynamic'])} possibly dynamic, {len(c['dead'])} dead")
        for cls in c["possibly_dynamic"]:
            print(f"      ~ {cls} (matches dynamic prefix — verify before removing)")
        for cls in c["dead"]:
            print(f"      - {cls}")
        if c["duplicate_keyframes"]:
            print(f"    DUPLICATE @keyframes (last one silently wins): {c['duplicate_keyframes']}")

    if report["ui_primitives"]:
        u = report["ui_primitives"]
        print(f"\n[2] ui primitives: {u['present']} present, {u['used']} used, {len(u['dead'])} never imported")
        for d in u["dead"]:
            print(f"      - {d}")

    if report["dependencies"]:
        d = report["dependencies"]
        print(f"\n[3] dependencies: {d['declared']} declared, {len(d['unused'])} with no import found")
        print("    VERIFY each before proposing removal:")
        for u in d["unused"]:
            note = ""
            if u in ("clsx", "tailwind-merge"):
                note = "  <- often replaced by a drop-in alias; check what is imported instead"
            elif u in ("tailwindcss", "tw-animate-css", "postcss", "autoprefixer"):
                note = "  <- may be imported by CSS, not JS"
            elif u in ("typescript", "oxlint", "@biomejs/biome", "prettier", "eslint"):
                note = "  <- CLI tool, not imported; unused only if no script invokes it"
            print(f"      - {u}{note}")

    if report["event_types"]:
        print("\n[4] event types")
        for ev in report["event_types"]:
            print(f"    {ev['file']}: {ev['declared']} declared, {ev['consumed']} consumed")
            for n in ev["never_consumed"]:
                print(f"      - {n}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
