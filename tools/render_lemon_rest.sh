#!/usr/bin/env bash
# 「檸檬」の場面（既定は D・E。SHOTS="B C D E" で変更）を描いて mp4 にする（描画済みのフレームはとばすので、止まっても再開できる）。
# 使い方: bash tools/render_lemon_rest.sh <bpyのpython>
cd "$(dirname "$0")/.."
for s in ${SHOTS:-D E}; do
  "$1" tools/blender/lemon.py $s build/blender/lemon/$s > /dev/null 2>&1
  echo "場面 $s 完了: $(ls build/blender/lemon/$s | wc -l) フレーム" >> build/blender/lemon_all.log
  bash tools/encode_shot.sh $s lemon
done
