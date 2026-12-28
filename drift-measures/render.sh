#!/usr/bin/env bash
# Render all four scenes into output/.
#   ./render.sh          full quality (1080p, 30 frames per second)
#   ./render.sh -ql      quick low-quality draft
set -euo pipefail
cd "$(dirname "$0")"
QUALITY="${1:--qh}"
MEDIA="${MEDIA_DIR:-media}"
mkdir -p output
for pair in "drift_msd DriftMSD" "trial_similarity TrialSimilarity" "geometry_drift GeometryDrift" "drift_subspace DriftSubspace"; do
  set -- $pair
  manim "$QUALITY" --fps 30 --disable_caching --media_dir "$MEDIA" "$1.py" "$2"
  SRC="$(find "$MEDIA/videos/$1" -name "$2.mp4" -newer "$1.py" | head -n 1)"
  cp "$SRC" "output/$2.mp4"
  echo "Wrote output/$2.mp4"
done
