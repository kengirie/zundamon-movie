"""梶井基次郎「檸檬」の試作。文字は3Dにせず、情景だけを映像にする。
使い方: python lemon.py <場面 A-E> <出力先> [still:<秒>]
時刻表は src/data/chlemon.json（ナレーションの実測）から読む。"""
import json, math, os, random, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from common import *

root = __file__.rsplit('/', 3)[0]
TL = json.load(open(f'{root}/src/data/chlemon.json'))
st = lambda i: next(s['start'] for s in TL['sentences'] if s['id'] == i)
TOTAL = TL['total']
FPS = 12
F = lambda t: int(round(t * FPS)) + 1
SHOTS = {'A': (0.0, st('lemon-02')), 'B': (st('lemon-02'), st('lemon-03')), 'C': (st('lemon-03'), st('lemon-04')),
         'D': (st('lemon-04'), st('lemon-05')), 'E': (st('lemon-05'), TOTAL)}
if sys.argv[-1].startswith('still:'):
    still = float(sys.argv[-1].split(':')[1]); name, out = sys.argv[-3], sys.argv[-2]
else:
    still = None; name, out = sys.argv[-2], sys.argv[-1]
t0, t1 = SHOTS[name]

YEL = (1.0, 0.78, 0.04, 1)
sc = reset(res=(960, 540), fps=FPS, samples=14)
sc.frame_start, sc.frame_end = F(t0), F(t1)
sc.world.node_tree.nodes['Background'].inputs[0].default_value = (0.004, 0.003, 0.004, 1)
random.seed(11)

# ---- 床（暗い木の床。うっすら映り込む） ----
floor(0.0, color=(0.045, 0.03, 0.025, 1))

# ---- 奥の本棚（ほのかに見える背景） ----
shelf_cols = [(0.35, 0.08, 0.06, 1), (0.08, 0.14, 0.32, 1), (0.1, 0.25, 0.15, 1), (0.4, 0.28, 0.08, 1), (0.25, 0.1, 0.3, 1)]
for row in range(5):
    x = -9.0
    while x < 9.0:
        w = random.uniform(0.22, 0.4); h = random.uniform(0.9, 1.4)
        bpy.ops.mesh.primitive_cube_add(size=1, location=(x + w / 2, 9.0, 0.9 + row * 1.5 + h / 2 - 0.5))
        o = bpy.context.object; o.scale = (w, 0.6, h); o.data.materials.append(mat(random.choice(shelf_cols), rough=0.6))
        x += w + 0.03

# ---- 檸檬 ----
LP = bpy.data.objects.new('LP', None); sc.collection.objects.link(LP)
LR = bpy.data.objects.new('LR', None); sc.collection.objects.link(LR); LR.parent = LP; LR.rotation_euler = (0, math.radians(90), 0)
lm = bpy.data.materials.new('lemon'); lm.use_nodes = True
nt = lm.node_tree; b = nt.nodes['Principled BSDF']
b.inputs['Base Color'].default_value = YEL; b.inputs['Roughness'].default_value = 0.38
b.inputs['Emission Color'].default_value = YEL; b.inputs['Emission Strength'].default_value = 0.12
nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 90; nz.inputs['Detail'].default_value = 6
bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.35; bp.inputs['Distance'].default_value = 0.05
nt.links.new(nz.outputs['Fac'], bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
R = 0.38
bpy.ops.mesh.primitive_uv_sphere_add(radius=R, segments=48, ring_count=24, location=(0, 0, 0))
LEM = bpy.context.object; LEM.scale = (1, 1, 1.32); LEM.data.materials.append(lm); LEM.parent = LR
bpy.ops.object.shade_smooth()
for z in (1, -1):
    bpy.ops.mesh.primitive_cone_add(radius1=0.1, radius2=0.0, depth=0.16, vertices=24, location=(0, 0, z * R * 1.32))
    c = bpy.context.object; c.rotation_euler.x = 0 if z == 1 else math.radians(180)
    c.data.materials.append(lm); c.parent = LR; bpy.ops.object.shade_smooth()

# ---- 本の城 ----
cols = [(0.55, 0.08, 0.07, 1), (0.08, 0.16, 0.5, 1), (0.1, 0.4, 0.2, 1), (0.75, 0.45, 0.06, 1), (0.4, 0.1, 0.45, 1), (0.05, 0.4, 0.45, 1)]
cream = mat((0.8, 0.74, 0.6, 1), rough=0.8)
books = []   # (empty, 底のz, 位置)
def stack(cx, cy, n, w0, d0, shrink, tag):
    z = 0.0
    for i in range(n):
        th = random.uniform(0.22, 0.34); w = w0 * (1 - shrink * i / max(1, n - 1)); d = d0 * (1 - 0.6 * shrink * i / max(1, n - 1))
        e = bpy.data.objects.new('B', None); sc.collection.objects.link(e)
        e.location = (cx + random.uniform(-0.07, 0.07), cy + random.uniform(-0.05, 0.05), z + th / 2)
        e.rotation_euler.z = math.radians(random.uniform(-9, 9))
        bpy.ops.mesh.primitive_cube_add(size=1); c = bpy.context.object; c.scale = (w, d, th)
        c.data.materials.append(mat(random.choice(cols), rough=0.45)); c.parent = e
        bpy.ops.mesh.primitive_cube_add(size=1); p = bpy.context.object; p.scale = (w - 0.07, d + 0.03, th * 0.68)
        p.data.materials.append(cream); p.parent = e
        books.append((e, z)); z += th
    return z
H = stack(0.0, 0.0, 8, 1.7, 1.2, 0.34, 'c')
stack(-1.9, 0.5, 6, 1.5, 1.05, 0.3, 'l')
stack(1.95, -0.2, 5, 1.5, 1.05, 0.3, 'r')
stack(0.3, 1.7, 4, 1.4, 1.0, 0.2, 'b')
stack(-0.9, -1.6, 2, 1.3, 0.9, 0.0, 'f')
books.sort(key=lambda x: x[1])

# ---- 光 ----
key = light('AREA', (-1.5, -3.5, 7), 260, 3, color=(0.85, 0.92, 1.0))
warm = light('POINT', (3.5, 3.5, 2.5), 160, color=(1.0, 0.7, 0.4))
red = light('POINT', (-3.8, -3.5, 2.8), 0, color=(1.0, 0.12, 0.05))
blue = light('POINT', (3.8, -3.5, 2.8), 0, color=(0.1, 0.25, 1.0))
glow_l = light('POINT', (0, 0, 0), 0, color=(1.0, 0.85, 0.2)); glow_l.parent = LP
for _L in (key, warm, red, blue, glow_l): _L.visible_camera = False
glow_l.location = (0.4, -1.1, 0.8)
flash_l = light('POINT', (0, 0, H + 0.6), 0, color=(1.0, 0.9, 0.5))
flash = bpy.data.materials.new('flash'); flash.use_nodes = True
fb = flash.node_tree.nodes['Principled BSDF']; fb.inputs['Base Color'].default_value = (1, 0.9, 0.5, 1)
fb.inputs['Emission Color'].default_value = (1, 0.78, 0.18, 1); fb.inputs['Emission Strength'].default_value = 4
bpy.ops.mesh.primitive_uv_sphere_add(radius=1, segments=32, ring_count=16, location=(0, 0, H + 0.6))
FL = bpy.context.object; FL.visible_shadow = False; FL.data.materials.append(flash); FL.scale = (0.001,) * 3; FL.visible_glossy = False

def kl(light_obj, t, v):
    light_obj.data.energy = v; light_obj.data.keyframe_insert('energy', frame=F(t))
def ks(o, t, v):
    o.scale = (v,) * 3; o.keyframe_insert('scale', frame=F(t))
def kloc(o, t, v):
    o.location = v; o.keyframe_insert('location', frame=F(t))

# ---- 場面のタイムライン ----
T2, T3, T4, T5 = st('lemon-02'), st('lemon-03'), st('lemon-04'), st('lemon-05')
tb = T5 + 3.6      # 想像の爆発
# 檸檬：最初は床に、のち城の頂きへ
LP.location = (0, 0, R); LP.rotation_euler = (0, 0, 0)
for t in range(0, int(TOTAL) + 1, 2):
    LR.rotation_euler = (0, math.radians(90), 0)
for f in range(1, F(TOTAL), 4):
    LEM.rotation_euler.z = math.radians(f * 2.2); LEM.keyframe_insert('rotation_euler', frame=f)
kloc(LP, 0, (0, -0.15, R)); kloc(LP, T2 - 0.3, (0, -0.15, R))
ks(LP, 0, 1); ks(LP, T2 - 0.3, 1); ks(LP, T2 - 0.05, 0.001); ks(LP, T3 - 0.2, 0.001)
kloc(LP, T3 - 0.2, (0.25, -0.1, H + 2.8)); ks(LP, T3 - 0.1, 1.0)
kloc(LP, T3 + 1.5, (0, 0, H + R + 0.02)); kloc(LP, T3 + 1.75, (0, 0, H + R + 0.16)); kloc(LP, T3 + 2.0, (0, 0, H + R + 0.02))
kloc(LP, tb, (0, 0, H + R + 0.02)); ks(LP, tb, 1.0); ks(LP, tb + 0.2, 0.001)
# 本：組み上がる
for i, (e, z) in enumerate(books):
    ta = T2 + 0.15 + (T3 - T2 - 1.3) * i / max(1, len(books) - 1)
    ks(e, 0, 0.001); ks(e, ta, 0.001); ks(e, ta + 0.35, 1.0)
    # 爆発：外へ散る
    base = tuple(e.location); ang = random.uniform(0, 2 * math.pi); dist = random.uniform(4, 9)
    kloc(e, tb, base); kloc(e, tb + 3.2, (base[0] + math.cos(ang) * dist, base[1] + math.sin(ang) * dist - 2, base[2] + random.uniform(1.5, 6)))
    e.rotation_euler = (0, 0, e.rotation_euler.z); e.keyframe_insert('rotation_euler', frame=F(tb))
    e.rotation_euler = (random.uniform(-3, 3), random.uniform(-3, 3), e.rotation_euler.z + random.uniform(-4, 4)); e.keyframe_insert('rotation_euler', frame=F(tb + 3.2))
# 光
kl(red, 0, 0); kl(blue, 0, 0)
n = 0
t = T2 + 0.2
while t < T3 + 1.0:
    kl(red, t, 900 if n % 2 == 0 else 0); kl(blue, t, 0 if n % 2 == 0 else 900); t += 0.9; n += 1
kl(red, t, 0); kl(blue, t, 0)
kl(glow_l, 0, 40); kl(glow_l, T4 - 0.3, 90); kl(glow_l, T4 + 3.0, 420); kl(glow_l, tb - 0.3, 420); kl(glow_l, tb + 0.2, 0)
kl(key, T4, 260); kl(key, T4 + 3.0, 60); kl(key, tb, 60); kl(key, tb + 3, 40)
kl(warm, T4, 160); kl(warm, T4 + 3, 40)
ks(FL, 0, 0.001); ks(FL, tb - 0.05, 0.001); ks(FL, tb, 0.2); ks(FL, tb + 0.9, 3.2); ks(FL, tb + 1.6, 0.001)
fb.inputs['Emission Strength'].default_value = 3; fb.inputs['Emission Strength'].keyframe_insert('default_value', frame=F(tb))
fb.inputs['Emission Strength'].default_value = 0.3; fb.inputs['Emission Strength'].keyframe_insert('default_value', frame=F(tb + 1.5))
# 檸檬が「冴えかえる」：発光を少しずつ強める
b.inputs['Emission Strength'].default_value = 0.1; b.inputs['Emission Strength'].keyframe_insert('default_value', frame=F(T4 - 0.3))
b.inputs['Emission Strength'].default_value = 0.45; b.inputs['Emission Strength'].keyframe_insert('default_value', frame=F(T4 + 3.5))
flash_l.visible_camera = False
kl(flash_l, tb - 0.05, 0); kl(flash_l, tb + 0.3, 5000); kl(flash_l, tb + 1.8, 0)

# ---- カメラ ----
cam = Cam(FPS, lens=42)
cam.cam.data.dof.use_dof = True; cam.cam.data.dof.focus_object = cam.tgt; cam.cam.data.dof.aperture_fstop = 2.4
(cam.at(0.0, (1.1, -2.9, 0.62), (0, 0, 0.42)).at(T2 - 0.3, (0.55, -2.1, 0.55), (0, 0, 0.42))
    .at(T2, (4.4, -8.6, 2.3), (0, 0, 1.3)).at(T3 - 0.3, (2.8, -8.8, 3.1), (0, 0, 1.5))
    .at(T3, (0.9, -5.6, H + 0.9), (0, 0, H - 0.6)).at(T4 - 0.2, (0.9, -4.8, H + 0.7), (0, 0, H + 0.2))
    .at(T5 - 0.5, (0.4, -3.1, H + 0.55), (0, 0, H + 0.3))
    .at(T5 + 1.5, (0.3, -3.0, H + 0.7), (0, 0, H + 0.4)).at(tb - 0.2, (3.0, -9.5, 3.4), (0, 0, H - 0.3))
    .at(TOTAL, (5.0, -12.5, 4.6), (0, 0, H - 0.5)))
if not (t0 <= (still or t0) <= t1):
    pass
os.makedirs(out, exist_ok=True)
if still is not None:
    sc.frame_set(F(still)); sc.render.filepath = f'{out}/still_{name}_{still}.png'; bpy.ops.render.render(write_still=True)
else:
    render_frames(out, F(t0), F(t1) - (1 if name != 'E' else 0))
