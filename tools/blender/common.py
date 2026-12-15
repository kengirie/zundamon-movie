"""Blender（bpy）で場面を組むための共通部品。暗い背景・紫のアクセントは Remotion 側と合わせる。"""
import math, os, random
import bpy

PURPLE = (0.545, 0.361, 0.965, 1)
LAV = (0.77, 0.71, 0.99, 1)
WARM = (1.0, 0.72, 0.42, 1)
BG = (0.012, 0.010, 0.030, 1)


def reset(res=(1280, 720), fps=30, samples=16):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.fps = fps
    sc.render.engine = 'CYCLES'
    sc.cycles.device = 'CPU'
    sc.cycles.samples = samples
    sc.cycles.use_denoising = True
    sc.cycles.max_bounces = 4
    sc.render.use_motion_blur = True
    sc.render.motion_blur_shutter = 0.6
    sc.render.image_settings.file_format = 'PNG'
    w = bpy.data.worlds.new('w'); w.use_nodes = True
    w.node_tree.nodes['Background'].inputs[0].default_value = BG
    sc.world = w
    return sc


def mat(color, rough=0.3, metal=0.0, emit=0.0):
    m = bpy.data.materials.new('m'); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = color
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    if emit:
        b.inputs['Emission Color'].default_value = color
        b.inputs['Emission Strength'].default_value = emit
    return m


def add(obj_fn, material, **kw):
    obj_fn(**kw)
    o = bpy.context.object
    o.data.materials.append(material)
    return o


def stars(n=400, radius=40, seed=3):
    random.seed(seed)
    m = mat((1, 1, 1, 1), emit=6)
    for _ in range(n):
        v = [random.gauss(0, 1) for _ in range(3)]
        l = math.sqrt(sum(x * x for x in v)) or 1
        r = radius * random.uniform(0.8, 1.0)
        bpy.ops.mesh.primitive_ico_sphere_add(radius=random.uniform(0.04, 0.12), subdivisions=1,
                                              location=(v[0] / l * r, abs(v[1]) / l * r + 30, abs(v[2]) / l * r * 0.9 + 4))
        bpy.context.object.data.materials.append(m)


def floor(y=0.0, color=(0.03, 0.03, 0.06, 1)):
    bpy.ops.mesh.primitive_plane_add(size=600, location=(0, 0, y))
    o = bpy.context.object; o.data.materials.append(mat(color, rough=0.18, metal=0.2)); return o


def light(kind='AREA', loc=(0, -5, 6), energy=600, size=6, color=(1, 1, 1)):
    bpy.ops.object.light_add(type=kind, location=loc)
    L = bpy.context.object; L.data.energy = energy; L.data.color = color
    if kind == 'AREA': L.data.size = size
    return L


def orbit_camera(center=(0, 0, 1), dist=9, height=3.5, start_deg=-80, end_deg=-100, f0=1, f1=100, lens=40):
    """中心のまわりをゆっくり回るカメラ。"""
    sc = bpy.context.scene
    bpy.ops.object.empty_add(location=center); pivot = bpy.context.object
    bpy.ops.object.camera_add(location=(0, -dist, height)); cam = bpy.context.object
    cam.data.lens = lens
    cam.parent = pivot
    c = cam.constraints.new('TRACK_TO'); c.target = pivot; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
    pivot.rotation_euler = (0, 0, math.radians(start_deg + 90))
    pivot.keyframe_insert('rotation_euler', frame=f0)
    pivot.rotation_euler = (0, 0, math.radians(end_deg + 90))
    pivot.keyframe_insert('rotation_euler', frame=f1)
    sc.camera = cam
    sc.frame_start, sc.frame_end = f0, f1
    return cam, pivot


def key_model(color, scale=1.0, loc=(0, 0, 0), emit=0.6):
    """鍵：輪（頭）＋軸＋歯。プリミティブだけで作るオリジナルの形。"""
    m = mat(color, rough=0.22, metal=0.85, emit=emit)
    parts = []
    bpy.ops.mesh.primitive_torus_add(major_radius=0.55, minor_radius=0.15, location=(-1.4, 0, 0), rotation=(math.pi / 2, 0, 0)); parts.append(bpy.context.object)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.12, depth=2.6, location=(0.2, 0, 0), rotation=(0, math.pi / 2, 0)); parts.append(bpy.context.object)
    for i, (x, h) in enumerate([(0.75, 0.5), (1.08, 0.35), (1.4, 0.6)]):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(x, 0, -h / 2 + 0.06)); o = bpy.context.object; o.scale = (0.16, 0.2, h); parts.append(o)
    for p in parts: p.data.materials.append(m)
    bpy.ops.object.empty_add(location=loc); root = bpy.context.object
    for p in parts: p.parent = root
    root.scale = (scale, scale, scale)
    return root


def render_frames(outdir, f0, f1, step=1):
    sc = bpy.context.scene
    for f in range(f0, f1 + 1, step):
        if os.path.exists(f"{outdir}/f{f:04d}.png"):
            continue   # 描画済みはとばす（途中から再開できる）
        sc.frame_set(f)
        sc.render.filepath = f"{outdir}/f{f:04d}.png"
        bpy.ops.render.render(write_still=True)
