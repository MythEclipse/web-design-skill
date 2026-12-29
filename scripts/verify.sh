#!/usr/bin/env bash
# Verification for this repo: manifest parses, SKILL.md version matches it,
# every routing-table reference exists, examples catalog matches the studies,
# and the helper scripts parse.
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
missing=0
while read -r ref; do
  case "$ref" in
    *'<slug>.md'|*'<name>.md') continue ;;
  esac
  [ -e "$skill/$ref" ] || { bad "SKILL.md references $ref which does not exist"; missing=1; }
done < <(grep -oE '`(references|scripts|templates|assets)/[A-Za-z0-9_./-]+`' "$skill/SKILL.md" | tr -d '`' | sort -u)

# 4. Each merged member has a routing-table row pointing at references/<member>.md.
members=$(ls "$skill"/references/*.md | xargs -n1 basename | sed 's/\.md$//' | grep -vE '^(design-principles|motion-patterns|architecture|copy-and-prompting|examples)$')
n=0
for m in $members; do
  grep -q "references/$m.md" "$skill/SKILL.md" || bad "member references/$m.md is not in the SKILL.md routing table"
  n=$((n + 1))
done
note "members: $n"

# 4b. Every top-level reference doc carries YAML frontmatter whose name matches
#     its filename (SKILL.md derivation: these are the docs skill_view loads).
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
python3 - "$skill"/scripts/fetch_example.py "$skill"/scripts/a11y-audit/*.py <<'PY' || bad "python syntax"
import ast, sys
for f in sys.argv[1:]:
    ast.parse(open(f).read(), filename=f)
PY
bash -n "$skill/scripts/impeccable/impeccable" || bad "impeccable launcher syntax"
for sh in "$skill"/scripts/p5js/*.sh; do bash -n "$sh" || bad "$(basename "$sh") syntax"; done

# 7. The impeccable engine binary is present and executable.
eng="$skill/scripts/impeccable/impeccable"
[ -x "$eng" ] || bad "missing executable $eng"

# 8. patterns.md exists, is linked from SKILL.md, and its example slugs are real.
[ -f "$skill/references/patterns.md" ] || bad "missing references/patterns.md"
grep -q 'references/patterns.md' "$skill/SKILL.md" || bad "SKILL.md does not link references/patterns.md"
python3 - "$skill" <<'PY' || bad "patterns.md example slugs / links"
import os, re, sys
skill = sys.argv[1]
slugs = {f[:-3] for f in os.listdir(os.path.join(skill, 'references/examples')) if f.endswith('.md')}
text = open(os.path.join(skill, 'references/patterns.md')).read()
# every slug list in a table whose last header is "examples" must be real study slugs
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
# every markdown link target in SKILL.md and the top-level member docs must resolve
bad = 0
for root, _, files in os.walk(os.path.join(skill, 'references')):
    for f in files:
        if not f.endswith('.md'): continue
        fp = os.path.join(root, f)
        for target in re.findall(r'\]\(([^)#]+\.(?:md|py|sh|js|html))\)', open(fp, errors='replace').read()):
            if target.startswith('http'): continue
            cand = os.path.normpath(os.path.join(skill, target))
            if not os.path.exists(cand) and not os.path.exists(os.path.normpath(os.path.join(root, target))):
                print(f"broken link in {fp}: {target}", file=sys.stderr); bad += 1
if bad: sys.exit(1)
PY

# 9. No references to standalone skills that no longer exist.
if grep -rnE 'skill_view\((["'"'"'])(nextjs|gsap|react|p5js|modern-web-guidance|impeccable|popular-web-designs|claude-design|design-md|a11y-audit)\1' "$skill" --include='*.md' >/dev/null; then
  bad "stale skill_view target (merged member loaded by old name)"
fi

# 10. The vision integration lockfile stays consistent with its manifest, and
#     the Dependabot certifi bump is locked in (guard against lockfile drift
#     or a future bump rolling the pinned CA-bundle version away).
vision_lock="$skill/references/img2threejs/integrations/vision/uv.lock"
[ -f "$vision_lock" ] || bad "vision uv.lock is missing"
if command -v uv > /dev/null 2>&1; then
  uv lock --check --project "$(cd "$(dirname "$vision_lock")" && pwd)" > /dev/null || bad "vision uv.lock is inconsistent with its pyproject.toml"
fi
python3 - "$vision_lock" <<'PY' || bad "vision uv.lock certifi is not pinned to 2026.10.18"
import re, sys
text = open(sys.argv[1]).read()
certifi = []
# Match a whole `[[package]]` block and read its top-level keys, so a
# re-serialized lockfile with `version` before `name` (or extra keys between
# them) is still understood. Every certifi block is inspected (not just the
# first), so a stale block cannot hide behind a pinned one, and a block with
# no top-level `version` key is skipped rather than shadowing a later block.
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
# The pillow security bump (GHSA-p4wg-p73j-c528 and friends) must stay locked
# at a >=13.0.0 release, and the lock's own requires-dist specifier must still
# exclude every release below 13.0.0 — a future lower-bound rollback in
# pyproject.toml would otherwise re-resolve onto a vulnerable pillow while the
# pin check silently passed. The upper bound may stay open or sit above 13.0.0.
python3 "$script_dir/check_vision_pillow_pin.py" "$vision_lock" || bad "vision uv.lock pillow is not pinned to >=13.0.0"
# Run the guard's own regression tests here too: the lockfile-version test in
# forge/tests is the only other place the pin is asserted, and nothing else in
# this repo's verify path executes it. Without this the guard could regress
# (or a rollback pass) with only the version pin still checked. The runner
# fails closed when discovery finds no tests: an older unittest exits 0 for a
# zero-test discover, so a moved tests directory (or a pattern that matches
# nothing) must not turn this step into a silent pass.
python3 - "$skill/references/img2threejs/forge/tests" <<'PY' || bad "vision pillow lockfile guard tests failed or discovered none"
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

if [ "$fail" -eq 0 ]; then
  note "all checks passed"
fi
exit "$fail"
