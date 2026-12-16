#!/usr/bin/env bash
# 3D場面の連番画像を、30fps の mp4 にする（12fps で描いたものを補間）。
# 使い方: bash tools/encode_shot.sh <場面名> [作品名=ch3]   連番は build/blender/<作品名>/<場面名>/ にある
set -euo pipefail
s="$1"; w="${2:-ch3}"; cd "$(dirname "$0")/.."
first=$(ls build/blender/$w/$s | head -1 | sed 's/f0*\([0-9]*\)\.png/\1/')
mkdir -p output/shots
ffmpeg -y -loglevel error -framerate 12 -start_number "$first" -i build/blender/$w/$s/f%04d.png \
  -vf "framerate=fps=30,format=yuv420p,scale=1920:1080:flags=lanczos" -c:v libx264 -preset veryfast -crf 18 output/shots/${w}_$s.mp4
echo "output/shots/${w}_$s.mp4"
