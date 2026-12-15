#!/usr/bin/env bash
# 無音の映像に、ナレーションと環境音を混ぜて結合する。
# 使い方: bash tools/mux.sh <章番号> <無音映像.mp4> <出力.mp4>
set -euo pipefail
ch="$1"; video="$2"; out="$3"
dir="audio/ch${ch}"
dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$video")
python3 tools/ambient.py "$dur" "$dir/ambient.wav"
ffmpeg -y -loglevel error -i "$video" -i "$dir/narration.wav" -i "$dir/ambient.wav" \
  -filter_complex "[1:a]aresample=48000,loudnorm=I=-15:TP=-2:LRA=7,apad=whole_dur=${dur}[n];[2:a]volume=0.05[a];[n][a]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.9[m]" \
  -map 0:v -map "[m]" -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -t "$dur" "$out"
echo "出力: $out"
