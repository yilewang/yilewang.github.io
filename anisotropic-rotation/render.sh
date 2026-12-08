#!/usr/bin/env bash
# Render the animation.
#   ./render.sh          full quality (1080p)
#   ./render.sh -ql      quick low-quality draft
set -euo pipefail
cd "$(dirname "$0")"
QUALITY="${1:--qh}"
MEDIA="${MEDIA_DIR:-media}"

manim "$QUALITY" --fps 30 --disable_caching --media_dir "$MEDIA" scenes.py AnisotropicRotation

SRC="$(find "$MEDIA/videos/scenes" -name AnisotropicRotation.mp4 -newer scenes.py | head -n 1)"
mkdir -p output
ffmpeg -y -v error -i "$SRC" -c:v libx264 -crf 20 -pix_fmt yuv420p -movflags +faststart \
  output/anisotropic_rotation.mp4
echo "Wrote output/anisotropic_rotation.mp4"
