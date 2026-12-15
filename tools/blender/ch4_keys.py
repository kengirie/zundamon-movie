"""第4章 4-04〜4-07：公開鍵と秘密鍵の2本の鍵（試作ショット）。
使い方: python tools/blender/ch4_keys.py <出力先> <開始> <終了> [刻み]"""
import math, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from common import *

import os
out, f0, f1 = sys.argv[-3], int(sys.argv[-2]), int(sys.argv[-1])
step = 1
FPS = 12            # 描画は12fps。書き出し時に30fpsへ補間する
TOTAL = int(os.environ.get('TOTAL', 96))   # 既定は8秒（12fps）
sc = reset(res=(960, 540), fps=FPS, samples=12)
stars()
floor(-1.6)
pub = key_model(LAV, loc=(-2.6, 0, 0.2), emit=1.2)      # 公開鍵（明るい）
sec = key_model(PURPLE, loc=(2.6, 0, 0.2), emit=0.5)    # 秘密鍵（深い紫）
# 秘密鍵は半透明の箱（金庫）で囲う
bpy.ops.mesh.primitive_cube_add(size=1, location=(2.6, 0, 0.2)); box = bpy.context.object; box.scale = (4.6, 1.8, 2.2)
bm = mat((0.55, 0.36, 0.96, 1), rough=0.05, emit=0.05); b = bm.node_tree.nodes['Principled BSDF']
b.inputs['Transmission Weight'].default_value = 0.9; b.inputs['Alpha'].default_value = 0.35; box.data.materials.append(bm)
for o, ph in ((pub, 0.0), (sec, 1.7)):
    for f in range(1, TOTAL + 1, 4):
        t = f / FPS
        o.location.z = 0.2 + 0.18 * math.sin(t * 1.2 + ph); o.rotation_euler.z = math.radians(8) * math.sin(t * 0.7 + ph)
        o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_euler', frame=f)
light('AREA', (0, -6, 7), 700, 8)
light('POINT', (-2.6, -2.5, 2), 500, color=(0.8, 0.7, 1.0))
light('POINT', (2.6, -2.5, 2), 300, color=(0.6, 0.4, 1.0))
orbit_camera(center=(0, 0, 0.3), dist=11, height=3.2, start_deg=-72, end_deg=-108, f0=1, f1=TOTAL)
os.makedirs(out, exist_ok=True)
render_frames(out, f0, f1, step)
