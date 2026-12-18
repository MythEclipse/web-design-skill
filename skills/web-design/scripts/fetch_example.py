#!/usr/bin/env python3
"""Download one 8B example for study.

Usage: python3 fetch_example.py <slug> <out-dir>

Resolves the GitHub repo from the template page's JSON-LD codeRepository and
downloads index.html, index.gsap.html, AGENTS.md, CREDITS.md, LICENSE, plus
DESIGN.md from https://8b.com/templates/<slug>/DESIGN.md.
"""
import re
import sys
import urllib.request
from pathlib import Path

REPO_FILES = ["index.html", "index.gsap.html", "AGENTS.md", "CREDITS.md", "LICENSE"]


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "web-design-skill/2.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    slug, out = sys.argv[1], Path(sys.argv[2])
    page = get(f"https://8b.com/templates/{slug}/")
    m = re.search(r'"codeRepository"\s*:\s*"(https://github\.com/[^"]+)"', page)
    if not m:
        sys.exit(f"no codeRepository for slug '{slug}' — check slugs in references/examples.md")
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
        data = get(f"https://8b.com/templates/{slug}/DESIGN.md")
        (out / "DESIGN.md").write_text(data, encoding="utf-8")
        print(f"wrote {out / 'DESIGN.md'} ({len(data)} chars)")
    except Exception as e:
        print(f"skip DESIGN.md: {e}")
    print(f"source: {repo}")


if __name__ == "__main__":
    main()
