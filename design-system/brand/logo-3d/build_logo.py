"""Builds the 3D lojo logo from assets/lojo-cloud-mark.svg.

  /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup -P design-system/brand/logo-3d/build_logo.py -- [draft]

Writes next to this file: lojo-logo-3d.blend, .glb, -angle.png, -front.png (transparent) and -motion.mp4.
"draft" renders small stills only. "loop <folder>" renders only the frames of the peeking loop (see build_loop.py).
"""
import bpy, math, os, re, sys
import numpy as np
from mathutils import Vector
from mathutils.geometry import delaunay_2d_cdt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
DRAFT = 'draft' in sys.argv
LOOP = sys.argv[sys.argv.index('loop') + 1] if 'loop' in sys.argv else None
OUT = lambda n: os.path.join(HERE, 'lojo-logo-3d' + n)
S = 1 / 20            # svg units to metres
CX, CY = 45.35, 36.8  # centre of the artwork


# ---- artwork ----
def outline(d, step):
    """Flatten an SVG path (M, L, C, c, S, s, Z) into evenly spaced points."""
    tok = re.findall(r'[A-Za-z]|[-+]?(?:\d*\.\d+|\d+)', d)
    i, cmd, p, ctrl, pts = 0, None, np.zeros(2), None, []
    def take(n):
        nonlocal i
        v = np.array([float(x) for x in tok[i:i + n]]).reshape(-1, 2); i += n
        return v
    while i < len(tok):
        if tok[i].isalpha():
            cmd = tok[i]; i += 1
            if cmd in 'Zz': break
            if cmd not in 'MLCcSs': raise ValueError('path command not handled: ' + cmd)
        if cmd == 'M':
            p = take(2)[0]; pts.append(p); continue
        if cmd == 'L':
            p, ctrl = take(2)[0], None; pts.append(p); continue
        rel = p if cmd.islower() else 0
        if cmd in 'Cc': a, b, e = take(6) + rel
        else:
            b, e = take(4) + rel
            a = 2 * p - ctrl if ctrl is not None else p
        for t in np.linspace(0, 1, 60)[1:]:
            pts.append((1-t)**3*p + 3*(1-t)**2*t*a + 3*(1-t)*t*t*b + t**3*e)
        p, ctrl = e, b
    q = np.array(pts + [pts[0]])
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]
    s = np.linspace(0, L[-1], int(L[-1] / step), endpoint=False)
    return np.c_[np.interp(s, L, q[:, 0]), np.interp(s, L, q[:, 1])]


def inside(poly, P):
    r = np.zeros(len(P), bool); a = poly; b = np.roll(poly, -1, 0)
    for (x1, y1), (x2, y2) in zip(a, b):
        c = (y1 > P[:, 1]) != (y2 > P[:, 1])
        if c.any(): r[c] ^= P[c, 0] < (x2 - x1) * (P[c, 1] - y1) / (y2 - y1) + x1
    return r


class Puff:
    """Balloon height over a flat outline: sqrt of a (screened) Poisson solution, round at the rim."""
    def __init__(self, poly, cell, height, screen):
        self.poly, self.cell = poly, cell
        lo, hi = poly.min(0) - 3 * cell, poly.max(0) + 3 * cell
        self.lo = lo
        xs, ys = np.arange(lo[0], hi[0], cell), np.arange(lo[1], hi[1], cell)
        X, Y = np.meshgrid(xs, ys)
        m = inside(poly, np.c_[X.ravel(), Y.ravel()]).reshape(X.shape)
        def solve(k):
            u = np.zeros(X.shape); chk = (np.indices(X.shape).sum(0) % 2).astype(bool)
            w = 2 / (1 + math.sin(math.pi / max(X.shape)))
            for _ in range(5 * max(X.shape)):
                for c in (m & chk, m & ~chk):
                    n = np.zeros_like(u)
                    n[1:-1, 1:-1] = u[:-2, 1:-1] + u[2:, 1:-1] + u[1:-1, :-2] + u[1:-1, 2:]
                    g = (n + cell**2) / (4 + (k * cell)**2)
                    u[c] += w * (g[c] - u[c])
            return u / u.max()
        self.u = (0.45 * solve(0) + 0.55 * solve(1 / screen)) if screen else solve(0)
        self.k = height / math.sqrt(self.u.max())

    def at(self, P):
        f = (P - self.lo) / self.cell; i = np.floor(f).astype(int); t = f - i
        i[:, 0] = i[:, 0].clip(0, self.u.shape[1] - 2); i[:, 1] = i[:, 1].clip(0, self.u.shape[0] - 2)
        x, y = i.T; tx, ty = t.T; u = self.u
        v = (u[y, x]*(1-tx) + u[y, x+1]*tx)*(1-ty) + (u[y+1, x]*(1-tx) + u[y+1, x+1]*tx)*ty
        return self.k * np.sqrt(np.maximum(v, 0))

    def mesh(self, name, grid, base=None, back=1.0):
        """Front and back skins over the outline; base(P) lifts everything onto another surface."""
        poly = self.poly; n = len(poly)
        tan = np.roll(poly, -1, 0) - np.roll(poly, 1, 0); tan /= np.linalg.norm(tan, axis=1)[:, None]
        nor = np.c_[-tan[:, 1], tan[:, 0]]
        if inside(poly, poly + nor * 0.05).mean() < .5: nor = -nor
        rim = grid * 2
        P, H = [poly], [np.zeros(n)]
        for d in (0.02, 0.08, 0.2, 0.4, 0.7):       # rings close to the rim, where it curves fastest
            q = poly + nor * rim * d; ok = inside(poly, q)
            near = np.min(np.linalg.norm(q[:, None] - poly[None], axis=2), axis=1) > rim * d * .9
            ok &= near
            P.append(q[ok]); H.append((self.at(poly + nor * rim) * math.sqrt(d))[ok])
        g = np.stack(np.meshgrid(np.arange(poly[:, 0].min(), poly[:, 0].max(), grid), np.arange(poly[:, 1].min(), poly[:, 1].max(), grid)), -1).reshape(-1, 2)
        g = g[inside(poly, g)]
        g = g[np.min(np.linalg.norm(g[:, None] - poly[None], axis=2), axis=1) > rim * .95]
        P.append(g); H.append(self.at(g))
        P, H = np.concatenate(P), np.concatenate(H)
        co, _, faces, orig, _, _ = delaunay_2d_cdt([Vector(p) for p in P], [(i, (i + 1) % n) for i in range(n)], [list(range(n))], 1, 1e-6)
        XY = np.array([tuple(c) for c in co]); h = np.array([H[o[0]] if o else 0 for o in orig]); rimv = np.array([bool(o) and o[0] < n for o in orig])
        z0 = base(XY) if base else np.zeros(len(XY))
        V = [((x - CX) * S, -(z + b) * S, -(y - CY) * S) for (x, y), z, b in zip(XY, h, z0)]
        F = [tuple(f) for f in faces]
        mp = {}
        for j, ((x, y), z, b) in enumerate(zip(XY, h, z0)):
            if rimv[j]: mp[j] = j
            else: mp[j] = len(V); V.append(((x - CX) * S, -(b - z * back) * S, -(y - CY) * S))
        F += [tuple(mp[v] for v in reversed(f)) for f in faces]
        me = bpy.data.meshes.new(name); me.from_pydata(V, [], F); me.validate()
        ob = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(ob)
        bpy.context.view_layer.objects.active = ob; ob.select_set(True)
        bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT')
        return ob


def finish(ob, voxel, smooth, tris, mat):
    """Even topology, soft creases, light enough for the web."""
    m = ob.modifiers.new('remesh', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = voxel
    m = ob.modifiers.new('smooth', 'SMOOTH'); m.factor = .5; m.iterations = smooth
    for m in list(ob.modifiers): apply(ob, m.name)
    n = sum(len(p.vertices) - 2 for p in ob.data.polygons)
    m = ob.modifiers.new('light', 'DECIMATE'); m.ratio = min(1, tris / n); apply(ob, m.name)
    for p in ob.data.polygons: p.use_smooth = True
    ob.data.materials.append(mat)


def apply(ob, name):
    with bpy.context.temp_override(object=ob, active_object=ob, selected_objects=[ob]):
        bpy.ops.object.modifier_apply(modifier=name)


def rgb(h):
    v = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return [c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4 for c in v] + [1]


def material(name, color, rough, coat, sss):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs
    b['Base Color'].default_value = rgb(color); b['Roughness'].default_value = rough
    b['Coat Weight'].default_value = coat; b['Coat Roughness'].default_value = .12
    b['Subsurface Weight'].default_value = sss; b['Subsurface Radius'].default_value = (.5, .2, .15); b['Subsurface Scale'].default_value = .15
    m.diffuse_color = rgb(color)
    return m


# ---- build ----
bpy.ops.wm.read_factory_settings(use_empty=True)
svg = open(os.path.join(ROOT, 'assets', 'lojo-cloud-mark.svg')).read()
cloud_d, smile_d = re.findall(r'<path[^>]* d="([^"]+)"', svg)
cloud = Puff(outline(cloud_d, .35), .3, 15.5, 7)
smile = Puff(outline(smile_d, .12), .08, 1.9, 0)
body = cloud.mesh('Cloud', .6, back=.85)
finish(body, .022, 14, 40000, material('lojo rose', '#C63C54', .34, .35, .08))
mouth = smile.mesh('Smile', .2, base=lambda P: cloud.at(P) - .15)
finish(mouth, .009, 6, 8000, material('lojo white', '#FFFFFF', .3, .3, 0))

logo = bpy.data.objects.new('lojo logo', None); bpy.context.collection.objects.link(logo)
for o in (body, mouth): o.parent = logo
print('tris', [(o.name, sum(len(p.vertices) - 2 for p in o.data.polygons)) for o in (body, mouth)], 'size', tuple(round(x, 2) for x in body.dimensions))

# web model first: only the logo
bpy.ops.object.select_all(action='DESELECT')
for o in (logo, body, mouth): o.select_set(True)
if not LOOP: bpy.ops.export_scene.gltf(filepath=OUT('.glb'), export_format='GLB', use_selection=True)

# ---- studio ----
def area(name, loc, size, power, color):
    l = bpy.data.lights.new(name, 'AREA'); l.size = size; l.energy = power; l.color = rgb(color)[:3]
    o = bpy.data.objects.new(name, l); bpy.context.collection.objects.link(o); o.location = loc
    o.rotation_euler = (-Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    l.shape = 'DISK'; return o
area('Key', (-4.5, -6, 6), 3.4, 760, '#FFFFFF')
area('Fill', (5, -8, -1), 6, 420, '#FFE9E2').visible_glossy = False   # lifts the rose without a glare spot
area('Rim', (4.5, 4, 4), 3, 520, '#FFB199')
sc = bpy.context.scene
w = bpy.data.worlds.new('Studio'); sc.world = w; w.use_nodes = True
bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (1, .95, .93, 1); bg.inputs[1].default_value = .6
cam = bpy.data.objects.new('Camera', bpy.data.cameras.new('Camera')); bpy.context.collection.objects.link(cam); sc.camera = cam
cam.data.lens = 96; cam.location = (0, -14.2, 0); cam.rotation_euler = (math.pi / 2, 0, 0)

sc.render.engine = 'CYCLES'; sc.cycles.samples = 32 if DRAFT else 192; sc.cycles.use_denoising = True
try:
    pr = bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type = 'METAL'; pr.get_devices()
    for d in pr.devices: d.use = True
    sc.cycles.device = 'GPU'
except Exception as e: print('GPU not used:', e)
sc.view_settings.view_transform = 'Standard'   # keeps the brand rose true
sc.render.film_transparent = True
sc.render.resolution_x, sc.render.resolution_y = (800, 800) if DRAFT else (2000, 2000)
sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'

# ---- the peeking loop: the same cloud, changing faces ----
if LOOP:
    js = open(os.path.join(ROOT, 'prototype', 'assets', 'lojo-mascot.js')).read()
    white = mouth.data.materials[0]
    def face(name, poly, h=1.9):
        o = Puff(poly, .08, h, 0).mesh(name, .2, base=lambda P: cloud.at(P) - .15); finish(o, .009, 6, 6000, white); o.parent = logo; return o
    def mascot(k):   # a mouth from the mascot library, in the place it has on the cloud
        x, y, d = re.search(k + r": \[([\d.]+), ([\d.]+), '([^']+)'", js).groups()
        return (np.array([77.3, 71.4]) + (outline(d, .15) + [float(x), float(y)]) * 1.1 - [5.2, 19.3]) / 1.65
    def ring(name):   # the "oh" mouth is a ring: a tube laid round its middle line, following the cloud
        x, y, a, b = re.search(r"\n    oh: \[([\d.]+), ([\d.]+), '([^']+)',\s*'([^']+)'\]", js).groups()
        o, i = outline(a, .15), outline(b, .15); rad = lambda q: np.ptp(q, axis=0).mean() / 2
        k = 1.6 * 1.1 / 1.65   # bigger than in the library, so the o still reads at 60px
        c = (np.array([77.3, 71.4]) + ((o.max(0) + o.min(0)) / 2 + [float(x), float(y)]) * 1.1 - [5.2, 19.3]) / 1.65
        R, tube, n, m = (rad(o) + rad(i)) / 2 * k, (rad(o) - rad(i)) / 2 * k, 96, 24; V = []
        for u in np.linspace(0, 2 * math.pi, n, endpoint=False):
            for v in np.linspace(0, 2 * math.pi, m, endpoint=False):
                q = c + (R + tube * math.cos(v)) * np.array([math.cos(u), math.sin(u)])
                V.append(((q[0] - CX) * S, -(cloud.at(q[None])[0] + .3 + tube * math.sin(v)) * S, -(q[1] - CY) * S))
        me = bpy.data.meshes.new(name); me.from_pydata(V, [], [(a * m + b, a * m + (b + 1) % m, (a + 1) % n * m + (b + 1) % m, (a + 1) % n * m + b) for a in range(n) for b in range(m)])
        o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o); o.parent = logo; me.materials.append(white)
        for f in me.polygons: f.use_smooth = True
        bpy.ops.object.select_all(action='DESELECT'); bpy.context.view_layer.objects.active = o; o.select_set(True)
        bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT')
        return o
    F = {'oh': ring('Oh'), 'smile': mouth, **{k: face(k.title(), mascot(k)) for k in ('grin', 'calm', 'sad', 'wow', 'laugh', 'smirk')}}   # mouths only, never eyes
    for o in F.values():   # scale from the middle of each feature
        c = sum((Vector(v.co) for v in o.data.vertices), Vector()) / len(o.data.vertices)
        for v in o.data.vertices: v.co -= c
        o.location = c
    ORDER, HOLD = ['smile', 'grin', 'oh', 'calm', 'sad', 'wow', 'laugh', 'smirk'], 30   # oh, neutral, sad, surprised, then happy again
    N = HOLD * len(ORDER)
    show = {k: [(i * HOLD - 2 if i else 0, (i + 1) * HOLD + 2)] for i, k in enumerate(ORDER)}; show['smile'].append((N - 4, N + 1))
    for k, spans in show.items():
        for f in range(1, N + 1):
            v = max(min(1, (f - a) / 4 if a else 1, (b - f) / 3 if b <= N else 1) for a, b in spans)
            v = max(0, v); v = v * (1 + .35 * math.sin(math.pi * v)) if v < 1 else 1
            F[k].scale = [max(v, .001)] * 3; F[k].keyframe_insert('scale', frame=f)
            F[k].hide_render = v <= 0; F[k].keyframe_insert('hide_render', frame=f)
    hops = [i * HOLD for i in range(1, len(ORDER))]   # a little squash and stretch as the face changes
    for f in range(1, N + 1):
        t = 2 * math.pi * (f - 1) / N; hop = sum(math.exp(-((f - h) / 4) ** 2) for h in hops)
        logo.rotation_euler = (math.radians(6 + 3 * math.cos(t)), math.radians(6 * math.sin(2 * t)), math.radians(-12 + 18 * math.sin(t)))
        logo.location.z = .12 * hop; logo.scale = (.94 - .04 * hop, .94, .94 + .05 * hop)
        for c in ('rotation_euler', 'location', 'scale'): logo.keyframe_insert(c, frame=f)
    sc.frame_start, sc.frame_end, sc.render.fps = 1, N, 24; sc.frame_step = 15 if DRAFT else 1
    sc.render.resolution_x = sc.render.resolution_y = 256; sc.cycles.samples = 48; sc.render.filepath = os.path.join(LOOP, 'f')
    bpy.ops.render.render(animation=True); sys.exit(0)

def still(name, rot):
    logo.rotation_euler = [math.radians(a) for a in rot]; sc.render.filepath = OUT(name); bpy.ops.render.render(write_still=True)
still('-front.png', (0, 0, 0))
still('-angle.png', (8, 0, -30))

# ---- a gentle looping sway ----
N = 96; sc.frame_start, sc.frame_end, sc.render.fps = 1, N, 24
for f in range(1, N + 2, 4):
    t = 2 * math.pi * (f - 1) / N
    logo.rotation_euler = (math.radians(6 + 4 * math.cos(t)), 0, math.radians(32 * math.sin(t))); logo.location.z = .06 * math.sin(2 * t)
    logo.keyframe_insert('rotation_euler', frame=f); logo.keyframe_insert('location', frame=f)
sc.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=OUT('.blend'), compress=True)

if not DRAFT:
    # video has no transparency: a soft peach backdrop only the camera sees
    bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 12, 0), rotation=(math.pi / 2, 0, 0)); bd = bpy.context.object; bd.name = 'Backdrop'
    m = bpy.data.materials.new('Backdrop'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    e = nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = rgb('#FFF2EF'); o = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(e.outputs[0], o.inputs[0]); bd.data.materials.append(m)
    for k in ('diffuse', 'glossy', 'transmission', 'shadow', 'volume_scatter'): setattr(bd, 'visible_' + k, False)
    sc.render.film_transparent = False; sc.cycles.samples = 48; sc.render.resolution_x = sc.render.resolution_y = 1080
    sc.render.image_settings.media_type = 'VIDEO'; sc.render.image_settings.file_format = 'FFMPEG'
    sc.render.ffmpeg.format = 'MPEG4'; sc.render.ffmpeg.codec = 'H264'; sc.render.ffmpeg.constant_rate_factor = 'HIGH'
    sc.render.filepath = OUT('-motion.mp4'); bpy.ops.render.render(animation=True)
