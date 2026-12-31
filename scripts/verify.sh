#!/usr/bin/env bash
# Verification for web-design-skill (v6.0.0):
# 1. metadata.json valid JSON and SKILL.md version matches it
# 2. SKILL.md frontmatter valid (name, description, license)
# 3. Every local path cited in SKILL.md and references/*.md exists
# 4. 12-module routing parity + YAML frontmatter check
# 5. 106 8B studies catalog + patterns.md slug integrity
# 6. 54 reference design systems catalog integrity
# 7. All 6 scripts exist, are executable, parse cleanly; zero __pycache__/.pyc
# 8. Portability & anti-bloat guards (no skill_view, no third-party/assets, no binaries, <=5 MB)
set -euo pipefail

skill=skills/web-design
script_dir="$(cd "$(dirname "$0")" && pwd)"
cd "$script_dir/.."
fail=0
bad() { printf 'FAIL: %s\n' "$*" >&2; fail=1; }
note() { printf '%s\n' "$*"; }

# 1. Manifest parses and pins the SKILL.md version.
jq -e . "$skill/metadata.json" > /dev/null || bad "metadata.json is not valid JSON"
ver=$(jq -r .version "$skill/metadata.json")
grep -qE "^[[:space:]]*version:[[:space:]]*\"?${ver}\"?$" "$skill/SKILL.md" || bad "SKILL.md version != metadata.json $ver"

# 2. SKILL.md frontmatter validation (agentskills.io).
python3 - "$skill/SKILL.md" <<'PY' || bad "SKILL.md frontmatter invalid"
import re, sys
text = open(sys.argv[1], encoding="utf-8").read()
if not text.startswith("---\n"):
    sys.exit("missing YAML frontmatter")
fm = text.split("---", 2)[1]
name = re.search(r'(?m)^name:\s*(.+)$', fm)
desc = re.search(r'(?m)^description:\s*(.+)$', fm)
lic  = re.search(r'(?m)^license:\s*(.+)$', fm)
if not name or name.group(1).strip().strip('"\'') != "web-design":
    sys.exit("name must be web-design")
if not desc:
    sys.exit("missing description")
d = desc.group(1).strip().strip('"\'')
if not (60 <= len(d) <= 1024):
    sys.exit(f"description length {len(d)} not in 60..1024")
if not lic:
    sys.exit("missing license")
PY

# 3. Every local path (references/..., scripts/..., templates/...) in SKILL.md and top-level references/*.md exists.
python3 - "$skill" <<'PY' || bad "broken local path reference"
import glob, os, re, sys
skill = sys.argv[1]
broken = []
docs = [os.path.join(skill, "SKILL.md")] + sorted(glob.glob(os.path.join(skill, "references", "*.md")))
for p in docs:
    text = open(p, encoding="utf-8", errors="replace").read()
    for m in re.finditer(r'(?:references|scripts|templates)/[A-Za-z0-9_./-]+', text):
        rel = m.group(0).rstrip('.,):;"\'`')
        if any(x in rel for x in ['<', '>', '*', '...']):
            continue
        if not os.path.exists(os.path.join(skill, rel)):
            broken.append(f"{p} -> {rel}")
if broken:
    for b in broken:
        print(f"broken path: {b}", file=sys.stderr)
    sys.exit(1)
PY

# 4. Module routing parity and top-level reference frontmatter.
modules=$(ls "$skill"/references/*.md | xargs -n1 basename | sed 's/\.md$//')
n=0
for m in $modules; do
  grep -q "references/$m.md" "$skill/SKILL.md" || bad "module references/$m.md is not in SKILL.md"
  n=$((n + 1))
done
note "modules: $n"
meta_modules=$(jq -r .modules "$skill/metadata.json")
[ "$n" -eq "$meta_modules" ] || bad "metadata.json modules ($meta_modules) != actual ($n)"

python3 - "$skill" <<'PY' || bad "reference frontmatter mismatch or invalid"
import glob, os, sys
skill = sys.argv[1]
bad = 0
for p in sorted(glob.glob(os.path.join(skill, "references", "*.md"))):
    text = open(p, encoding="utf-8", errors="replace").read()
    base = os.path.basename(p)[:-3]
    if not text.startswith("---"):
        print(f"missing frontmatter: {p}", file=sys.stderr); bad += 1; continue
    fm = text.split("---", 2)[1]
    name = ""
    desc = ""
    for line in fm.splitlines():
        if line.startswith("name:"):
            name = line.split(":", 1)[1].strip().strip('"\'')
        elif line.startswith("description:"):
            desc = line.split(":", 1)[1].strip().strip('"\'')
    if name != base:
        print(f"frontmatter name {name!r} != filename {base!r}: {p}", file=sys.stderr); bad += 1
    if not (10 <= len(desc) <= 160):
        print(f"frontmatter description length {len(desc)} not in 10..160: {p}", file=sys.stderr); bad += 1
sys.exit(1 if bad else 0)
PY

# 5. Every study in references/examples/ is listed in examples.md; patterns.md slugs are real.
studies=$(ls "$skill"/references/examples/*.md | wc -l)
for f in "$skill"/references/examples/*.md; do
  s=$(basename "$f" .md)
  grep -q "\`$s\`" "$skill/references/examples.md" || bad "study $s missing from examples.md"
done
meta_studies=$(jq -r .studies "$skill/metadata.json")
[ "$studies" -eq "$meta_studies" ] || bad "metadata.json studies ($meta_studies) != actual ($studies)"
note "studies: $studies"

python3 - "$skill" <<'PY' || bad "patterns.md example slugs"
import os, re, sys
skill = sys.argv[1]
slugs = {f[:-3] for f in os.listdir(os.path.join(skill, "references/examples")) if f.endswith(".md")}
text = open(os.path.join(skill, "references/patterns.md"), encoding="utf-8").read()
tables, cur = [], []
for line in text.splitlines():
    if line.startswith("|"):
        cur.append(line)
    elif cur:
        tables.append(cur); cur = []
if cur: tables.append(cur)
for tbl in tables:
    header = [c.strip() for c in tbl[0].strip("|").split("|")]
    if not header or header[-1] != "examples":
        continue
    for row in tbl[2:]:
        cols = [c.strip() for c in row.strip("|").split("|")]
        last = cols[-1]
        if not re.match(r"^[a-z][a-z0-9-]+(?:, [a-z][a-z0-9-]+)*$", last):
            print(f"patterns.md: bad examples cell: {last}", file=sys.stderr); sys.exit(1)
        for tok in last.split(", "):
            if tok not in slugs:
                print(f"patterns.md: unknown slug `{tok}`", file=sys.stderr)
                sys.exit(1)
PY

# 6. Every reference design system in templates/reference-design-systems/ is listed in reference-design-systems.md.
ref_systems=$(ls "$skill"/templates/reference-design-systems/*.md | wc -l)
for f in "$skill"/templates/reference-design-systems/*.md; do
  s=$(basename "$f")
  grep -q "\`$s\`" "$skill/references/reference-design-systems.md" || bad "design system $s missing from reference-design-systems.md"
done
meta_refs=$(jq -r .reference_systems "$skill/metadata.json")
[ "$ref_systems" -eq "$meta_refs" ] || bad "metadata.json reference_systems ($meta_refs) != actual ($ref_systems)"
note "reference_systems: $ref_systems"

# 7. Scripts exist, are executable, parse cleanly; no __pycache__ or .pyc under skill.
script_count=$(find "$skill/scripts" -maxdepth 1 -type f | wc -l)
meta_scripts=$(jq -r .scripts "$skill/metadata.json")
[ "$script_count" -eq "$meta_scripts" ] || bad "metadata.json scripts ($meta_scripts) != actual ($script_count)"
note "scripts: $script_count"

for f in "$skill"/scripts/*; do
  [ -f "$f" ] || bad "unexpected directory or non-file in scripts/: $f"
  [ -x "$f" ] || bad "script is not executable: $f"
  case "$f" in
    *.py) python3 -c "import ast, sys; ast.parse(open(sys.argv[1], encoding='utf-8').read(), filename=sys.argv[1])" "$f" || bad "python syntax: $f" ;;
    *.sh) bash -n "$f" || bad "bash syntax: $f" ;;
  esac
done

if find "$skill" \( -name '__pycache__' -o -name '*.pyc' \) | grep -q .; then
  bad "found __pycache__ or .pyc inside $skill"
fi

# 8. Portability & anti-bloat guards.
if grep -rn 'skill_view(' "$skill/SKILL.md" "$skill"/references/*.md >/dev/null; then
  bad "found Hermes-specific skill_view() call in SKILL.md or references/*.md"
fi
[ ! -e "$skill/references/third-party" ] || bad "references/third-party/ must not exist"
[ ! -e "$skill/assets" ] || bad "assets/ must not exist"

python3 - "$skill" <<'PY' || bad "binary or oversized file guard failed"
import os, sys
skill = sys.argv[1]
MAGICS = (b"\x7fELF", b"\xfe\xed\xfa\xce", b"\xfe\xed\xfa\xcf", b"\xce\xfa\xed\xfe", b"\xcf\xfa\xed\xfe", b"MZ")
bad = 0
for dirpath, _dirs, names in os.walk(skill):
    for n in names:
        p = os.path.join(dirpath, n)
        sz = os.path.getsize(p)
        if sz > 512 * 1024:
            print(f"oversized file (>512KB): {p} ({sz} bytes)", file=sys.stderr); bad += 1
        with open(p, "rb") as fh:
            head = fh.read(4)
        if any(head.startswith(m) for m in MAGICS):
            print(f"compiled binary forbidden: {p}", file=sys.stderr); bad += 1
sys.exit(1 if bad else 0)
PY

size_kb=$(du -sk "$skill" | awk '{print $1}')
note "skill size: ${size_kb} KB"
[ "$size_kb" -le 5120 ] || bad "skill size ${size_kb} KB exceeds 5120 KB (5 MB) limit"

if [ "$fail" -eq 0 ]; then
  note "all checks passed"
fi
exit "$fail"
