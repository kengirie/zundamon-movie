"""第3章「誕生」の3D場面。台本のタイムライン（src/data/ch3.json）の時刻で動く。
使い方: python ch3.py <場面名 A〜H> <出力先> [still:<秒>]   例: python ch3.py B build/blender/ch3 still:20
場面ごとに別プロセスで描画する（途中で止まっても、描画済みのフレームはとばして再開する）。"""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TL = json.load(open(os.path.join(ROOT, 'src/data/ch3.json')))
S = {s['id']: s for s in TL['sentences']}
FPS = 12
TOTAL = TL['total']
st = lambda i: S[i]['start']
en = lambda i: S[i]['end']
F = lambda t: int(round(t * FPS)) + 1          # 秒 → フレーム番号
SHOTS = {  # 場面名: (開始秒, 終了秒)
    'A': (0.0, st('3-02')), 'B': (st('3-02'), st('3-05')), 'C': (st('3-05'), st('3-07')),
    'D': (st('3-07'), st('3-10')), 'E': (st('3-10'), st('3-12')), 'F': (st('3-12'), st('3-16')),
    'G': (st('3-16'), st('3-17')), 'H': (st('3-17'), TOTAL),
}
name, out = sys.argv[-2 if sys.argv[-1].startswith('still:') else -2], sys.argv[-1]
still = None
if sys.argv[-1].startswith('still:'):
    still = float(sys.argv[-1].split(':')[1]); name, out = sys.argv[-3], sys.argv[-2]
t0, t1 = SHOTS[name]

sc = reset(res=(960, 540), fps=FPS, samples=12)
sc.frame_start, sc.frame_end = F(t0), F(t1)
stars(); floor(-1.6)
light('AREA', (0, -7, 8), 500, 10)
cam = Cam(FPS)

if name == 'A':   # 2020年11月7日：巨大な「07」に、カメラがゆっくり寄る
    text3d('07', (0, 0, 1.6), size=5.5, color=PURPLE, emit=2.2, depth=0.5)
    text3d('2020 . 11', (0, -0.2, 5.4), size=0.8, color=LAV, emit=1.2, depth=0.1)
    rim_lights()
    cam.at(t0, (0, -19, 3.4), (0, 0, 3.0)).at(t1, (1.2, -14, 3.0), (0, 0, 2.9))

elif name == 'B':   # 最初のコード：コードの板 → コミット → 六角形（リレー）が立ち上がる
    panel = mat((0.07, 0.06, 0.14, 1), rough=0.3, metal=0.3)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(-3.2, 0, 2.2)); p = bpy.context.object; p.scale = (4.6, 0.2, 3.4); p.data.materials.append(panel)
    for i, w in enumerate([0.8, 0.55, 0.7, 0.35, 0.62, 0.45, 0.78, 0.3]):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(-3.2 - (1 - w) * 1.8 + (i % 3) * 0.2, -0.15, 3.5 - i * 0.36))
        b = bpy.context.object; b.scale = (3.4 * w, 0.06, 0.1); b.data.materials.append(mat(PURPLE if i % 3 == 0 else (0.35, 0.3, 0.55, 1), emit=1.8 if i % 3 == 0 else 0.4))
    bpy.ops.mesh.primitive_cube_add(size=1, location=(-1.0, -0.6, -0.55)); c = bpy.context.object; c.scale = (8.0, 0.2, 0.55)
    cm = mat(PURPLE, emit=0.2); c.data.materials.append(cm); glow(cm, F(st('3-03')) - 1, F(st('3-03')) + 8, 0.2, 3.0)
    pop(c, F(st('3-03')), F(st('3-03')) + 8)
    h, hm = hexprism((4.6, 0, -2.0), r=1.5, h=1.0, emit=0.3)
    h.location = (4.6, 0, -2.0); keyf(h, 'location', F(st('3-04')) - 1, (4.6, 0, -2.0)); keyf(h, 'location', F(st('3-04')) + 14, (4.6, 0, 0.4))
    glow(hm, F(st('3-04')), F(st('3-04')) + 16, 0.3, 3.5)
    rim_lights()
    cam.at(t0, (-1.5, -14, 3.0), (-1, 0, 1.8)).at(st('3-04'), (0.3, -14.5, 2.8), (0.3, 0, 1.4)).at(t1, (0.8, -13, 2.4), (1.0, 0, 1.2))

elif name == 'C':   # 作者：無地のシルエット。背後で六角形が静かに光る
    person((0, 0, -1.6), 1.3)
    h, hm = hexprism((0, 5, 1.6), r=2.6, h=0.5, emit=0.8, rot=0); h.rotation_euler = (math.pi / 2, 0, 0)
    glow(hm, F(t0), F(t1), 0.6, 1.8)
    rim_lights(1400)
    cam.at(t0, (-3.0, -12, 0.2), (0, 0, 0.9)).at(t1, (1.8, -9.5, 0.4), (0, 0, 1.0))

elif name == 'D':   # 11月の三つの日付：三本の光の柱。三本目は六角形に変わる
    xs = [-6.5, 0, 6.5]; days = ['07', '09', '16']
    for i, (x, d) in enumerate(zip(xs, days)):
        m = mat(PURPLE, emit=0.3, metal=0.5, rough=0.25)
        bpy.ops.mesh.primitive_cylinder_add(radius=0.8, depth=4.0, location=(x, 0, 0.4)); pil = bpy.context.object; pil.data.materials.append(m)
        tt = [st('3-03'), st('3-07') + 0.3, st('3-08')][i]
        if i == 0: tt = t0
        pop(pil, F(tt), F(tt) + 10); glow(m, F(tt), F(tt) + 14, 0.2, 2.2)
        tx = text3d(d, (x, -1.2, 3.2), size=1.3, color=LAV, emit=2.0, depth=0.1); pop(tx, F(tt) + 4, F(tt) + 14)
    h, hm = hexprism((6.5, 0, 4.9), r=0.9, h=0.5, emit=0.0, rot=0); h.rotation_euler = (math.pi / 2, 0, 0)
    pop(h, F(st('3-09')), F(st('3-09')) + 14); glow(hm, F(st('3-09')), F(st('3-09')) + 14, 0.5, 1.8)
    rim_lights()
    cam.at(t0, (-9, -12, 2.4), (-5, 0, 1.6)).at(st('3-08'), (0, -13, 2.6), (0, 0, 1.6)).at(t1, (5, -11, 2.8), (6.5, 0, 2.0))

elif name == 'E':   # NOSTR：5文字が順に立ち上がり、手前で封筒が3つのリレーを渡っていく
    letters = 'NOSTR'
    for i, ch in enumerate(letters):
        x = (i - 2) * 2.5
        tx = text3d(ch, (x, 0, 3.2), size=2.8, color=PURPLE, emit=2.4, depth=0.5)
        ta = t0 + 0.15 + i * 0.35; pop(tx, F(ta), F(ta) + 8)
    hxs = [-5.5, 0, 5.5]
    for x in hxs: hexprism((x, -2.2, -1.0), r=1.1, h=0.4, emit=1.2)
    env = envelope((hxs[0], -3.6, -0.2), 0.9)
    ta, tb = st('3-11') + 0.3, st('3-11') + 3.0
    keyf(env, 'location', F(ta), (hxs[0], -3.6, -0.2)); keyf(env, 'location', F((ta + tb) / 2), (0, -3.6, 0.9)); keyf(env, 'location', F(tb), (hxs[2], -3.6, -0.2))
    rim_lights()
    cam.at(t0, (0, -21, 3.4), (0, 0, 1.9)).at(t1, (0, -17.5, 2.8), (0, 0, 1.5))

elif name == 'F':   # READMEの三つの特徴：三つの石碑を、カメラが順に巡る
    xs = [-7, 0, 7]
    for x in xs:
        bpy.ops.mesh.primitive_cube_add(size=1, location=(x, 0.6, 0.8)); sl = bpy.context.object; sl.scale = (4.4, 0.4, 5.0)
        sl.data.materials.append(mat((0.07, 0.06, 0.15, 1), rough=0.2, metal=0.4))
    # 1: 中央のサーバー（箱）に×
    bx = mat(LAV, rough=0.3, emit=0.4)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(-7, 0, 1.1)); cb = bpy.context.object; cb.scale = (1.6, 1.6, 1.6); cb.data.materials.append(bx)
    xm = mat((1.0, 0.45, 0.38, 1), emit=3.0)
    for sgn in (-1, 1):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(-7, -0.5, 1.1)); xb = bpy.context.object; xb.scale = (3.4, 0.12, 0.22); xb.rotation_euler = (0, math.radians(45 * sgn), 0); xb.data.materials.append(xm)
        pop(xb, F(st('3-13')) + 4, F(st('3-13')) + 12)
    # 2: 封筒に封蝋
    e = envelope((0, -0.3, 1.1), 2.0); pop(e, F(st('3-14')), F(st('3-14')) + 10)
    # 3: 六角形の群れ
    for i, (dx, dz) in enumerate([(-1.4, 0.2), (1.4, 0.2), (0, 2.0)]):
        h, hm = hexprism((7 + dx, -0.2, 0.3 + dz), r=0.9, h=0.4, emit=1.6, rot=0); h.rotation_euler = (math.pi / 2, 0, 0)
        ta = st('3-15') + 0.3 + i * 0.35; pop(h, F(ta), F(ta) + 8)
    rim_lights()
    cam.at(t0, (-7, -12, 2.2), (-7, 0, 1.2)).at(st('3-14'), (0, -12, 2.2), (0, 0, 1.2)).at(st('3-15') + 0.2, (7, -12, 2.2), (7, 0, 1.2)).at(t1, (7, -14, 2.4), (7, 0, 1.2))

elif name == 'G':   # 動機（とされる）：暗い空間に、小さな光が一つ
    h, hm = hexprism((0, 0, 1.2), r=0.7, h=0.3, emit=0.6, rot=0); h.rotation_euler = (math.pi / 2, 0, 0)
    glow(hm, F(t0), F(t1), 0.3, 1.4)
    cam.at(t0, (0, -9, 1.4), (0, 0, 1.2)).at(t1, (0, -7.5, 1.4), (0, 0, 1.2))

elif name == 'H':   # Public domain：大きな六角形が灯り、光の輪が広がる
    h, hm = hexprism((0, 2, 2.2), r=2.4, h=0.7, emit=0.4, rot=0); h.rotation_euler = (math.pi / 2, 0, 0)
    glow(hm, F(st('3-18')), F(en('3-19')), 0.4, 3.2)
    for i in range(6):
        a = i * math.pi / 3
        r, rm = hexprism((math.cos(a) * 7, 4 + math.sin(a) * 1.5, 2.2 + math.sin(a) * 3.0), r=0.55, h=0.25, emit=0.1, rot=0); r.rotation_euler = (math.pi / 2, 0, 0)
        ta = st('3-19') + 1.0 + i * 0.4; pop(r, F(ta), F(ta) + 8); glow(rm, F(ta), F(ta) + 10, 0.1, 2.4)
    rim_lights(1100)
    cam.at(t0, (0, -9, 1.8), (0, 2, 2.0)).at(t1, (0, -16, 2.6), (0, 3, 2.2))

os.makedirs(out + '/' + name, exist_ok=True)
if still is not None:
    sc.frame_set(F(still)); sc.render.filepath = f"{out}/{name}_still.png"; bpy.ops.render.render(write_still=True)
else:
    render_frames(out + '/' + name, F(t0), F(t1))
