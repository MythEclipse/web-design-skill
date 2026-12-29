#!/usr/bin/env bash
# Verification for this repo: manifest parses, SKILL.md version matches it,
# every routing-table reference exists, examples catalog matches the studies,
# helper scripts parse, and vision lockfile guards pass.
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
grep -q "^version: $ver\$" "$skill/SKILL.md" || bad "SKILL.md version != metadata.json $ver"

# 2. SKILL.md frontmatter: name matches the folder, description <= 60 chars.
name=$(awk -F': ' '/^name:/{print $2; exit}' "$skill/SKILL.md")
[ "$name" = "web-design" ] || bad "SKILL.md name '$name' != folder web-design"
desc=$(awk -F': ' '/^description:/{sub(/^description: /,""); print; exit}' "$skill/SKILL.md")
[ "${#desc}" -le 60 ] || bad "description is ${#desc} chars (>60): $desc"

# 3. Every references/... path named in SKILL.md exists.
while read -r ref; do
  case "$ref" in
    *'<slug>.md'|*'<name>.md') continue ;;
  esac
  [ -e "$skill/$ref" ] || bad "SKILL.md references $ref which does not exist"
done < <(grep -oE '`(references|scripts|templates|assets)/[A-Za-z0-9_./-]+`' "$skill/SKILL.md" | tr -d '`' | sort -u)

# 4. Each merged member has a routing-table row pointing at references/<member>.md.
members=$(ls "$skill"/references/*.md | xargs -n1 basename | sed 's/\.md$//' | grep -vE '^(design-principles|motion-patterns|architecture|copy-and-prompting|examples)$')
n=0
for m in $members; do
  grep -q "references/$m.md" "$skill/SKILL.md" || bad "member references/$m.md is not in the SKILL.md routing table"
  n=$((n + 1))
done
note "members: $n"
meta_members=$(jq -r .members "$skill/metadata.json")
[ "$n" -eq "$meta_members" ] || bad "metadata.json members ($meta_members) != actual ($n)"

# 4b. Every top-level reference doc carries YAML frontmatter whose name matches its filename.
python3 - "$skill" <<'PY' || bad "reference frontmatter name mismatch or missing"
import glob, os, sys
skill = sys.argv[1]
bad = 0
for p in sorted(glob.glob(os.path.join(skill, 'references', '*.md'))):
    text = open(p, errors='replace').read()
    base = os.path.basename(p)[:-3]
    if not text.startswith('---'):
        print(f"missing frontmatter: {p}", file=sys.stderr); bad += 1; continue
    fm = text.split('---', 2)[1]
    name = ''
    desc = ''
    for line in fm.splitlines():
        if line.startswith('name:'):
            name = line.split(':', 1)[1].strip().strip('"\''); break
    for line in fm.splitlines():
        if line.startswith('description:'):
            desc = line.split(':', 1)[1].strip().strip('"\''); break
    if name != base:
        print(f"frontmatter name {name!r} != filename {base!r}: {p}", file=sys.stderr); bad += 1
    if not desc or len(desc) > 60:
        print(f"frontmatter description is {len(desc)} chars (want 1..60): {p}", file=sys.stderr); bad += 1
sys.exit(1 if bad else 0)
PY

# 5. Every study in references/examples/ is listed in examples.md.
studies=$(ls "$skill"/references/examples/*.md | wc -l)
for f in "$skill"/references/examples/*.md; do
  s=$(basename "$f" .md)
  grep -q "\`$s\`" "$skill/references/examples.md" || bad "study $s missing from examples.md catalog"
done
[ "$studies" -ge 100 ] || bad "expected >=100 studies, found $studies"
note "studies: $studies"

# 6. Scripts parse.
python3 - "$skill"/scripts/fetch_example.py "$skill"/scripts/accessibility/*.py "$skill"/scripts/browser-qa/with_server.py "$skill"/scripts/ui-rebuild/deadcode-audit.py <<'PY' || bad "python syntax"
import ast, sys
for f in sys.argv[1:]:
    ast.parse(open(f).read(), filename=f)
PY
bash -n "$skill/scripts/ui-polish-engine/impeccable" || bad "ui-polish-engine launcher syntax"
for sh in "$skill"/scripts/p5js-generative-art/*.sh; do bash -n "$sh" || bad "$(basename "$sh") syntax"; done
if [ -f "$skill/scripts/accessibility/audit-a11y.sh" ]; then
  bash -n "$skill/scripts/accessibility/audit-a11y.sh" || bad "audit-a11y.sh syntax"
fi

# 7. The UI polish engine binary is present and executable.
eng="$skill/scripts/ui-polish-engine/impeccable"
[ -x "$eng" ] || bad "missing executable $eng"

# 8. patterns.md exists, is linked from SKILL.md, and its example slugs are real.
[ -f "$skill/references/patterns.md" ] || bad "missing references/patterns.md"
grep -q 'references/patterns.md' "$skill/SKILL.md" || bad "SKILL.md does not link references/patterns.md"
python3 - "$skill" <<'PY' || bad "patterns.md example slugs"
import os, re, sys
skill = sys.argv[1]
slugs = {f[:-3] for f in os.listdir(os.path.join(skill, 'references/examples')) if f.endswith('.md')}
text = open(os.path.join(skill, 'references/patterns.md')).read()
tables, cur = [], []
for line in text.splitlines():
    if line.startswith('|'):
        cur.append(line)
    elif cur:
        tables.append(cur); cur = []
if cur: tables.append(cur)
for tbl in tables:
    header = [c.strip() for c in tbl[0].strip('|').split('|')]
    if not header or header[-1] != 'examples':
        continue
    for row in tbl[2:]:
        cols = [c.strip() for c in row.strip('|').split('|')]
        last = cols[-1]
        if not re.match(r'^[a-z][a-z0-9-]+(?:, [a-z][a-z0-9-]+)*$', last):
            print(f"patterns.md: bad examples cell: {last}", file=sys.stderr); sys.exit(1)
        for tok in last.split(', '):
            if tok not in slugs:
                print(f"patterns.md: unknown slug `{tok}`", file=sys.stderr)
                sys.exit(1)
PY

# 9. No third-party silo and no stale references to retired/branded member names.
[ ! -e "$skill/references/third-party" ] || bad "references/third-party/ must not exist"
if grep -rnE 'skill_view\((["'"'"'])(nextjs|gsap|react|p5js|modern-web-guidance|impeccable|popular-web-designs|claude-design|design-md|a11y-audit|bang-motion|img2threejs|pretext|ui-sdk)\1' "$skill" --include='*.md' >/dev/null; then
  bad "stale skill_view target (merged member loaded by old name)"
fi

# 10. The vision integration lockfile stays consistent with its manifest, and
#     the Dependabot certifi & pillow security pins stay locked in.
vision_lock="$skill/references/image-to-3d-procedural/integrations/vision/uv.lock"
[ -f "$vision_lock" ] || bad "vision uv.lock is missing"
if command -v uv > /dev/null 2>&1; then
  uv lock --check --project "$(cd "$(dirname "$vision_lock")" && pwd)" > /dev/null || bad "vision uv.lock is inconsistent with its pyproject.toml"
fi
python3 - "$vision_lock" <<'PY' || bad "vision uv.lock certifi is not pinned to 2026.10.18"
import re, sys
text = open(sys.argv[1]).read()
certifi = []
for block in re.finditer(r'(?ms)^\[\[package\]\][ \t]*\n(.*?)(?=^\[|\Z)', text):
    body = block.group(1)
    name = re.search(r'(?m)^name = "([^"]+)"', body)
    if name is None or name.group(1) != "certifi":
        continue
    version = re.search(r'(?m)^version = "([^"]+)"', body)
    if version is not None:
        certifi.append(version.group(1))
if not certifi or any(v != "2026.10.18" for v in certifi):
    print(f"certifi locked at {certifi or None!r}, expected 2026.10.18", file=sys.stderr)
    sys.exit(1)
PY
python3 "$script_dir/check_vision_pillow_pin.py" "$vision_lock" || bad "vision uv.lock pillow is not pinned to >=13.0.0"
python3 - "$skill/references/image-to-3d-procedural/forge/tests" <<'PY' || bad "vision pillow lockfile guard tests failed or discovered none"
import sys, unittest

loader = unittest.TestLoader()
suite = loader.discover(sys.argv[1], pattern="test_vision_lockfile_pin*.py")
if suite.countTestCases() == 0:
    print(f"no vision pillow guard tests discovered under {sys.argv[1]}", file=sys.stderr)
    sys.exit(1)
result = unittest.TextTestRunner(verbosity=1).run(suite)
if not result.wasSuccessful():
    print(
        "vision pillow guard tests failed: "
        f"{len(result.failures)} failure(s), {len(result.errors)} error(s)",
        file=sys.stderr,
    )
    sys.exit(1)
sys.exit(0)
PY

# 11. SVG assets stay well-formed and keep their internal references intact.
#     Image optimizers (ImgBot) rewrite these files without a human looking;
#     the failure modes are truncated XML and dangling url(#id) / href="#id"
#     references.  A file that parses but points at a missing id renders
#     blank, so both are checked.
python3 - "$skill" <<'PY' || bad "SVG assets are malformed or contain dangling references"
import os, re, sys
import xml.etree.ElementTree as ET

root = sys.argv[1]
problems = []
checked = 0
for dirpath, _dirs, names in os.walk(root):
    for name in sorted(names):
        if not name.endswith(".svg"):
            continue
        path = os.path.join(dirpath, name)
        try:
            tree = ET.parse(path)
        except ET.ParseError as exc:
            problems.append(f"{path}: not well-formed XML: {exc}")
            continue
        checked += 1
        ids = {el.get("id") for el in tree.iter() if el.get("id")}
        refs = set()
        for el in tree.iter():
            for attr, value in el.attrib.items():
                local = attr.split("}")[-1]
                if local == "href" and value.startswith("#"):
                    refs.add(value[1:])
                if "url(#" in value:
                    refs.update(re.findall(r"url\(#([^)]+)\)", value))
            if el.text and "url(#" in el.text:
                refs.update(re.findall(r"url\(#([^)]+)\)", el.text))
        dangling = sorted(refs - ids)
        if dangling:
            problems.append(f"{path}: missing id(s) {', '.join(dangling[:5])}")

if checked == 0:
    problems.append(f"no SVG files found under {root}")
if problems:
    for p in problems[:20]:
        print(p, file=sys.stderr)
    if len(problems) > 20:
        print(f"... and {len(problems) - 20} more", file=sys.stderr)
    sys.exit(1)
print(f"svg assets: {checked}")
PY

if [ "$fail" -eq 0 ]; then
  note "all checks passed"
fi
exit "$fail"
