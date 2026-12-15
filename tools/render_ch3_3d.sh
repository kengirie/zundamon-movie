#!/usr/bin/env bash
# 第3章の3D場面 A〜H を順に描画する。途中で止まっても、再実行すれば続きから描く。
# 使い方: bash tools/render_ch3_3d.sh <bpyを入れた python>
set -euo pipefail
PY="${1:?bpy を入れた python のパスを渡す}"
cd "$(dirname "$0")/.."
for s in A B C D E F G H; do
  echo "== 場面 $s =="; "$PY" tools/blender/ch3.py "$s" build/blender/ch3 > "build/blender/ch3_$s.log" 2>&1
  echo "場面 $s 完了: $(ls build/blender/ch3/$s | wc -l) フレーム"
done
