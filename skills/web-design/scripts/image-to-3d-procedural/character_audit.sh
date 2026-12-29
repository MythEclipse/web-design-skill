#!/usr/bin/env bash
# Run every bundled geometry gate against a mesh snapshot and write a baseline you can diff later.
#
# The point of a baseline is that "before and after" becomes a number instead of an impression. Run
# this once before touching a model, run it again after, and diff the JSON: 49 -> 0 vertices inside
# the skull is an argument; "it looks better" is not.
#
# Usage (recommended — pass a meshes.json exported from the showcase):
#   scripts/img2threejs/character_audit.sh <meshes.json> <output-dir> [--allow a,b]...
#
# Usage (live export — requires IMG2THREEJS_SHOWCASE_ROOT with runtime/scripts/export_mesh_geometry.mjs):
#   IMG2THREEJS_SHOWCASE_ROOT=/path/to/showcase \
#     scripts/img2threejs/character_audit.sh --url <page-url> <output-dir> [--allow a,b]...
#
# The mesh exporter is NOT bundled with this skill (the showcase owns it). Use export_mesh_geometry.mjs
# (world space, for geometry gates); rig parity uses export_mesh_buffers.mjs (raw buffers) instead --
# see references/image-to-3d-procedural/docs/GLB_ANIMATED_CHARACTER_PROMPT.md.
# Arguments after <output-dir> are forwarded to the penetration gate, where --allow belongs:
# parts that SHOULD share space (an ear root embedded in a skull, a rim wrapping the shell it binds,
# a hand gripping a staff) are contact, not defects, and a gate without an exemption list flags them
# forever until someone switches it off.
set -uo pipefail

SKILL_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
ROOT="$SKILL_ROOT/references/image-to-3d-procedural"

URL=""
MESH_INPUT=""
if [ "${1:-}" = "--url" ]; then
  URL="${2:-}"
  OUT="${3:-baseline}"
  shift 3 2>/dev/null || shift $#
else
  MESH_INPUT="${1:-}"
  OUT="${2:-baseline}"
  shift 2 2>/dev/null || shift $#
fi
PENETRATION_ARGS=("$@")

if [ -z "$MESH_INPUT" ] && [ -z "$URL" ]; then
  echo "usage: $0 <meshes.json> <output-dir> [--allow a,b]..." >&2
  echo "   or: $0 --url <page-url> <output-dir> [--allow a,b]... (needs IMG2THREEJS_SHOWCASE_ROOT)" >&2
  exit 2
fi

mkdir -p "$OUT"
MESHES="$OUT/meshes.json"

if [ -n "$URL" ]; then
  SHOWCASE="${IMG2THREEJS_SHOWCASE_ROOT:-}"
  EXPORTER="$SHOWCASE/runtime/scripts/export_mesh_geometry.mjs"
  if [ -z "$SHOWCASE" ] || [ ! -f "$EXPORTER" ]; then
    echo "character_audit.sh: mesh exporter not found ($EXPORTER)." >&2
    echo "Set IMG2THREEJS_SHOWCASE_ROOT to a showcase checkout, or export meshes.json yourself and pass it as the first argument." >&2
    exit 2
  fi
  echo "== exporting meshes =="
  node "$EXPORTER" --url "$URL" --out "$MESHES" || exit 2
else
  if [ ! -f "$MESH_INPUT" ]; then
    echo "character_audit.sh: mesh snapshot not found: $MESH_INPUT" >&2
    exit 2
  fi
  cp "$MESH_INPUT" "$MESHES"
fi

# Every gate's exit code is captured rather than allowed to abort the run. A failing gate is the
# expected outcome on a model with defects, and stopping at the first one would hide the rest --
# which is the opposite of what an audit is for.
declare -A STATUS

run_gate() {
  local name="$1"; shift
  echo
  echo "== $name =="
  "$@" --json > "$OUT/$name.json" 2> "$OUT/$name.err"
  STATUS[$name]=$?
  # Human-readable copy alongside the JSON, since the JSON is for diffing and this is for reading.
  "$@" > "$OUT/$name.txt" 2>/dev/null
  head -20 "$OUT/$name.txt" 2>/dev/null || cat "$OUT/$name.err"
}

run_gate self-intersection python3 "$ROOT/forge/stage4_review/self_intersection.py" "$MESHES"
run_gate penetration       python3 "$ROOT/forge/stage4_review/pairwise_penetration.py" "$MESHES" "${PENETRATION_ARGS[@]+"${PENETRATION_ARGS[@]}"}"
run_gate uv                python3 "$ROOT/forge/stage3_build/uv_unwrap.py" "$MESHES"

echo
echo "== summary =="
FAILED=0
for name in "${!STATUS[@]}"; do
  code="${STATUS[$name]}"
  case "$code" in
    0) verdict="clean" ;;
    1) verdict="GATE FAILURE"; FAILED=1 ;;
    *) verdict="ERROR (could not run)"; FAILED=1 ;;
  esac
  printf '  %-20s %s\n' "$name" "$verdict"
done
echo
echo "baseline written to $OUT/ -- diff these JSON files after your next change"
echo "read sampledVertexCount and skippedMeshes before trusting any clean verdict:"
echo "a zero because the defect is gone and a zero because the check never ran look identical."
exit $FAILED
