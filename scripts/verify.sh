#!/usr/bin/env bash
# Verification for web-design-skill (v6.7.1):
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
# Literal backtick, built without command substitution: the catalog wraps
# slugs/filenames in backticks, e.g. `affina`, and we match them fixed-string.
bt='`'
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

# 3. Every local path (references/..., scripts/..., templates/...) in SKILL.md,
#    all references/**/*.md (excluding examples/), and templates/design-tokens-spec/*.md exists.
python3 - "$skill" <<'PY' || bad "broken local path reference or stale filename"
import glob, os, re, sys
skill = sys.argv[1]
broken = []
stale = []
stale_pats = [
    r'motion-patterns\.md', r'design-principles\.md', r'copy-and-prompting\.md',
    r'light-dark-theming\.md', r'(?<!seo-and-)architecture\.md',
    r'scripts/accessibility/', r'scripts/browser-qa/', r'scripts/ui-rebuild/',
    r'\btells?\s*#\d+', r'2\.4\.11\s+[Ff]ocus\s+[Aa]ppearance',
]
docs = [os.path.join(skill, "SKILL.md")]
docs += [p for p in sorted(glob.glob(os.path.join(skill, "references", "**", "*.md"), recursive=True)) if f"{os.sep}examples{os.sep}" not in p]
docs += sorted(glob.glob(os.path.join(skill, "templates", "design-tokens-spec", "*.md")))
for p in docs:
    text = open(p, encoding="utf-8", errors="replace").read()
    for pat in stale_pats:
        if re.search(pat, text):
            stale.append(f"{p} matches stale ref /{pat}/")
    for m in re.finditer(r'(?:references|scripts|templates)/[A-Za-z0-9_./-]+', text):
        rel = m.group(0).rstrip('.,):;"\'`')
        if any(x in rel for x in ['<', '>', '*', '...']):
            continue
        if not os.path.exists(os.path.join(skill, rel)):
            # Links written from inside references/ must also resolve relative to
            # the referencing file; root existence alone masked broken links.
            refs_prefix = skill + os.sep + "references" + os.sep
            if p.startswith(refs_prefix) and not os.path.exists(os.path.join(os.path.dirname(p), rel)):
                broken.append(f"{p} -> {rel} (broken relative to referencing file)")
            elif not p.startswith(refs_prefix):
                broken.append(f"{p} -> {rel}")
if stale:
    for s in stale:
        print(f"stale ref: {s}", file=sys.stderr)
if broken:
    for b in broken:
        print(f"broken path: {b}", file=sys.stderr)
if stale or broken:
    sys.exit(1)
PY

# 4. Module routing parity and top-level reference frontmatter.
n=0
shopt -s nullglob
for f in "$skill"/references/*.md; do
  m=$(basename "$f" .md)
  grep -q "references/$m.md" "$skill/SKILL.md" || bad "module references/$m.md is not in SKILL.md"
  n=$((n + 1))
done
shopt -u nullglob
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
  grep -qF -- "$bt$s$bt" "$skill/references/examples.md" || bad "study $s missing from examples.md"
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
  grep -qF -- "$bt$s$bt" "$skill/references/reference-design-systems.md" || bad "design system $s missing from reference-design-systems.md"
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
if grep -rn 'skill_view(' "$skill" --include='*.md' >/dev/null; then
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

# 9. Functional script self-tests (in an isolated temp dir).
tmpdir=$(mktemp -d)
trap 'rm -rf "$tmpdir"' EXIT

python3 - "$skill/scripts" "$tmpdir" "$meta_studies" <<'PY' || bad "functional script self-tests failed"
import json, os, subprocess, sys
scripts, tmp = sys.argv[1], sys.argv[2]
expected_studies = int(sys.argv[3])

def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)

# contrast_checker: hex, oklch, hsl
for fg, bg in [("#16150f", "#f7f6f3"), ("oklch(0.2 0.02 250)", "oklch(0.97 0.005 250)"), ("hsl(0 0% 10%)", "hsl(0 0% 98%)")]:
    r = run([sys.executable, f"{scripts}/contrast_checker.py", fg, bg, "--json"])
    if r.returncode != 0:
        sys.exit(f"contrast_checker failed for {fg} on {bg}: {r.stderr} {r.stdout}")
    data = json.loads(r.stdout)
    if not data["results"][0]["pass"]:
        sys.exit(f"contrast_checker AA fail for {fg} on {bg}: {data}")

# contrast_checker: --batch with @theme + .dark custom properties
css_path = os.path.join(tmp, "theme.css")
open(css_path, "w").write("""
@theme { --color-canvas: oklch(0.97 0.005 250); --color-ink: oklch(0.2 0.02 250); }
.dark { --color-canvas: oklch(0.11 0.015 250); --color-ink: oklch(0.93 0.01 245); }
.card { color: var(--color-ink); background-color: var(--color-canvas); }
""")
r = run([sys.executable, f"{scripts}/contrast_checker.py", "--batch", css_path, "--json"])
if r.returncode != 0:
    sys.exit(f"contrast_checker --batch failed: {r.stderr} {r.stdout}")
bdata = json.loads(r.stdout)
selectors = [p["selector"] for p in bdata["pairs"]]
if selectors != [".card (light)", ".card (dark)"]:
    sys.exit(f"contrast_checker --batch expected light+dark pair, got {selectors}")

# deadcode-audit: detects dead class, spares dynamic prefix
proj = os.path.join(tmp, "proj")
os.makedirs(os.path.join(proj, "src"), exist_ok=True)
open(os.path.join(proj, "src", "app.css"), "w").write(".used {}\n.status-warn {}\n.unused-box {}\n")
open(os.path.join(proj, "src", "App.tsx"), "w").write('export function A({tone}){return <div className={`used status-${tone}`} />}\n')
r = run([sys.executable, f"{scripts}/deadcode-audit.py", os.path.relpath(proj), "--json"])
if r.returncode != 0:
    sys.exit(f"deadcode-audit failed: {r.stderr} {r.stdout}")
ddata = json.loads(r.stdout)
if ddata["css"]["dead"] != ["unused-box"] or "status-warn" not in ddata["css"]["possibly_dynamic"]:
    sys.exit(f"deadcode-audit unexpected css result: {ddata['css']}")

# a11y_scanner: detects missing alt and div onclick
html_path = os.path.join(tmp, "bad.html")
open(html_path, "w").write('<!doctype html><html><body><img src="x.png"><div onclick="go()">Go</div></body></html>')
r = run([sys.executable, f"{scripts}/a11y_scanner.py", html_path, "--format", "json"])
if r.returncode == 0:
    sys.exit("a11y_scanner should have flagged violations")

# fetch_example --list returns 106 slugs
r = run([sys.executable, f"{scripts}/fetch_example.py", "--list"])
slugs = [l.strip() for l in r.stdout.splitlines() if l.strip()]
if r.returncode != 0 or len(slugs) != expected_studies:
    sys.exit(f"fetch_example --list expected {expected_studies} slugs, got {len(slugs)} (rc={r.returncode})")

# with_server --help
r = run([sys.executable, f"{scripts}/with_server.py", "--help"])
if r.returncode != 0:
    sys.exit(f"with_server --help failed: {r.stderr}")

# contrast_checker: alpha compositing regression (rgba 0.5 black on white ~3.95:1, NOT 21:1)
r = run([sys.executable, f"{scripts}/contrast_checker.py", "rgba(0, 0, 0, 0.5)", "#ffffff", "--json"])
adata = json.loads(r.stdout)
if r.returncode != 1 or not (3.8 <= adata["ratio"] <= 4.1):
    sys.exit(f"contrast_checker rgba alpha regression: rc={r.returncode} ratio={adata['ratio']}")

# contrast_checker: oklch alpha compositing regression
r = run([sys.executable, f"{scripts}/contrast_checker.py", "oklch(0.18 0.01 82 / 0.5)", "oklch(0.96 0.008 82)", "--json"])
odata = json.loads(r.stdout)
if odata["ratio"] >= 5.0:
    sys.exit(f"contrast_checker oklch alpha regression: ratio={odata['ratio']}")

# contrast_checker: --batch strips comments & routes @media prefers-color-scheme: dark properly
mc_css = os.path.join(tmp, "media.css")
open(mc_css, "w").write("""
/* .dark { --color-canvas: #000000; } */
:root { --color-canvas: #ffffff; --color-ink: #111111; }
@media (prefers-color-scheme: dark) {
  :root { --color-canvas: #111111; --color-ink: #eeeeee; }
}
.btn { color: var(--color-ink); background: var(--color-canvas); }
""")
r = run([sys.executable, f"{scripts}/contrast_checker.py", "--batch", mc_css, "--json"])
mdata = json.loads(r.stdout)
pairs = {p["selector"]: (p["foreground"], p["background"]) for p in mdata["pairs"]}
if pairs.get(".btn (light)") != ("#111111", "#ffffff") or pairs.get(".btn (dark)") != ("#eeeeee", "#111111"):
    sys.exit(f"contrast_checker comment/@media regression: {pairs}")

# a11y_scanner: JSX arrow-function '>' and htmlFor regression (zero false positives)
tsx_path = os.path.join(tmp, "Clean.tsx")
open(tsx_path, "w").write('<main><nav><a href="#m">skip to content</a></nav><img onClick={() => go()} alt="Hero" src="/a.png" /><label htmlFor="q">Q</label><input id="q" onChange={(e) => set(e)} /></main>\n')
r = run([sys.executable, f"{scripts}/a11y_scanner.py", tsx_path, "--format", "json"])
tdata = json.loads(r.stdout)
bad_rules = {f["rule_id"] for f in tdata["findings"]} & {"img-alt-missing", "form-input-no-label", "form-orphan-label"}
if bad_rules:
    sys.exit(f"a11y_scanner JSX false positives: {bad_rules}")

# deadcode-audit: multi-selector CSS rule detects unused class
proj2 = os.path.join(tmp, "proj2")
os.makedirs(os.path.join(proj2, "src"), exist_ok=True)
open(os.path.join(proj2, "src", "multi.css"), "w").write(".card, .unused-panel { color: red; }\n")
open(os.path.join(proj2, "src", "App.tsx"), "w").write('export function A(){return <div className="card" />}\n')
r = run([sys.executable, f"{scripts}/deadcode-audit.py", os.path.relpath(proj2), "--json"])
d2 = json.loads(r.stdout)
if d2["css"]["dead"] != ["unused-panel"]:
    sys.exit(f"deadcode-audit multi-selector regression: {d2['css']}")

# contrast_checker: minified CSS without trailing semicolon
min_css = os.path.join(tmp, "min.css")
open(min_css, "w").write(".min{color:#111;background:#fff}")
r = run([sys.executable, f"{scripts}/contrast_checker.py", "--batch", min_css, "--json"])
mindata = json.loads(r.stdout)
if len(mindata["pairs"]) != 1 or mindata["pairs"][0]["selector"] != ".min":
    sys.exit(f"contrast_checker minified CSS regression: {mindata}")

# contrast_checker: warns when background has alpha < 1.0
r = run([sys.executable, f"{scripts}/contrast_checker.py", "#000000", "rgba(255,255,255,0.5)", "--json"])
bgdata = json.loads(r.stdout)
if not bgdata.get("warning"):
    sys.exit(f"contrast_checker translucent bg warning missing: {bgdata}")

# a11y_scanner: decorative alt="" should not exit 1 (critical/serious)
dec_path = os.path.join(tmp, "Decor.html")
open(dec_path, "w").write('<!doctype html><html><body><main><nav><a href="#m">skip to content</a></nav><img src="/pic.png" alt="" /></main></body></html>')
r = run([sys.executable, f"{scripts}/a11y_scanner.py", dec_path, "--format", "json"])
if r.returncode == 1:
    sys.exit(f"a11y_scanner decorative alt='' should not exit 1: {r.stdout}")

print("self-tests: ok")
PY

if [ "$fail" -eq 0 ]; then
  note "all checks passed"
fi
exit "$fail"
