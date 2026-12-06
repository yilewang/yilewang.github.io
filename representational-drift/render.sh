#!/usr/bin/env bash
# Render both scenes and join them into one video.
#   ./render.sh          full quality (1080p)
#   ./render.sh -ql      quick low-quality draft
set -euo pipefail
cd "$(dirname "$0")"
QUALITY="${1:--qh}"
MEDIA="${MEDIA_DIR:-media}"

manim "$QUALITY" --fps 30 --disable_caching --media_dir "$MEDIA" scenes.py DriftMain DriftGeometry

DIR="$(dirname "$(find "$MEDIA/videos/scenes" -name DriftMain.mp4 -newer scenes.py | head -n 1)")"
printf "file '%s'\nfile '%s'\n" "$(realpath "$DIR/DriftMain.mp4")" "$(realpath "$DIR/DriftGeometry.mp4")" > "$MEDIA/list.txt"
mkdir -p output
ffmpeg -y -v error -f concat -safe 0 -i "$MEDIA/list.txt" \
  -c:v libx264 -crf 20 -pix_fmt yuv420p -movflags +faststart output/representational_drift.mp4
echo "Wrote output/representational_drift.mp4"
