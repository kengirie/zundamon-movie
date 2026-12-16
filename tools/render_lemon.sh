#!/usr/bin/env bash
# 「檸檬」試作の場面 A〜E を順に描く。使い方: bash tools/render_lemon.sh <bpyのpython>
set -euo pipefail; cd "$(dirname "$0")/.."
for s in A B C D E; do
  echo "== 場面 $s =="; "$1" tools/blender/lemon.py $s build/blender/lemon/$s 2>&1 | grep -c Saved | sed "s/^/描画 /"
  echo "場面 $s 完了: $(ls build/blender/lemon/$s | wc -l) フレーム"
done
