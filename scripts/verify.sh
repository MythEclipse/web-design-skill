#!/usr/bin/env bash
# Verification for this repo: manifest parses, SKILL.md version matches it,
# every routing-table reference exists, examples catalog matches the studies,
# and the helper scripts parse.
set -euo pipefail
cd "$(dirname "$0")/.."

skill=skills/web-design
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
eng="$skill/scripts/impeccable/bin/linux-x64/impeccable"
[ -x "$eng" ] || bad "missing executable $eng"

if [ "$fail" -eq 0 ]; then
  note "all checks passed"
fi
exit "$fail"
