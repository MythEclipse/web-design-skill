#!/usr/bin/env python3
"""Download one 8B example for study, or list all bundled study slugs.

Usage:
    python3 fetch_example.py --list
    python3 fetch_example.py <slug> <out-dir>

Resolves the GitHub repo from the template page's JSON-LD codeRepository and
downloads index.html, index.gsap.html, AGENTS.md, CREDITS.md, LICENSE, plus
DESIGN.md from https://8b.com/templates/<slug>/DESIGN.md.
"""
import argparse
import re
import sys
import urllib.request
from pathlib import Path

REPO_FILES = ["index.html", "index.gsap.html", "AGENTS.md", "CREDITS.md", "LICENSE"]
EXAMPLES_DIR = Path(__file__).resolve().parent.parent / "references" / "examples"


def list_slugs() -> list:
    if not EXAMPLES_DIR.is_dir():
        return []
    return sorted(p.stem for p in EXAMPLES_DIR.glob("*.md"))


def get(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "web-design-skill/6.7.1"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def main() -> int:
    parser = argparse.ArgumentParser(description="Fetch source files for an 8B study slug.")
    parser.add_argument("--list", action="store_true", help="List all bundled 8B study slugs and exit")
    parser.add_argument("slug", nargs="?", help="Study slug from references/examples.md")
    parser.add_argument("out_dir", nargs="?", help="Destination directory")
    args = parser.parse_args()

    slugs = list_slugs()
    if args.list:
        for s in slugs:
            print(s)
        return 0

    if not args.slug or not args.out_dir:
        parser.error("Provide <slug> and <out-dir>, or use --list.")

    # Guard against path-traversal / SSRF edges: only well-formed slugs
    # are allowed anywhere near the request URL.
    if not re.fullmatch(r"[a-z0-9](?:[a-z0-9-]*[a-z0-9])?", args.slug):
        sys.exit(f"invalid slug '{args.slug}' — expected ^[a-z0-9]([a-z0-9-]*[a-z0-9])?$")

    if slugs and args.slug not in slugs:
        sys.exit(f"unknown slug '{args.slug}' — run with --list to see {len(slugs)} bundled slugs")

    out = Path(args.out_dir)
    page = get(f"https://8b.com/templates/{args.slug}/")
    m = re.search(r'"codeRepository"\s*:\s*"(https://github\.com/[^"]+)"', page)
    if not m:
        sys.exit(f"no codeRepository for slug '{args.slug}' — check slugs in references/examples.md")
    repo = m.group(1).rstrip("/").removesuffix(".git")
    owner_repo = "/".join(repo.split("/")[-2:])
    out.mkdir(parents=True, exist_ok=True)

    for branch in ("main", "master"):
        base = f"https://raw.githubusercontent.com/{owner_repo}/{branch}"
        try:
            get(f"{base}/index.html")
        except Exception:
            continue
        for name in REPO_FILES:
            try:
                data = get(f"{base}/{name}")
            except Exception as e:
                print(f"skip {name}: {e}")
                continue
            (out / name).write_text(data, encoding="utf-8")
            print(f"wrote {out / name} ({len(data)} chars)")
        break
    else:
        sys.exit(f"could not download from {repo}")

    try:
        data = get(f"https://8b.com/templates/{args.slug}/DESIGN.md")
        (out / "DESIGN.md").write_text(data, encoding="utf-8")
        print(f"wrote {out / 'DESIGN.md'} ({len(data)} chars)")
    except Exception as e:
        print(f"skip DESIGN.md: {e}")
    print(f"source: {repo}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
