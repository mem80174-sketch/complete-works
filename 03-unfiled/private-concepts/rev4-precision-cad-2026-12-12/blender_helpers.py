
import bpy, bmesh, math, json, os
from mathutils import Vector, Matrix

BASE = "/workspace/legal/private-concepts/"
OUT = BASE + "renders-150mm-exact3d/"
os.makedirs(OUT, exist_ok=True)
G = json.load(open(BASE + "cad-plates-150mm/geom_150mm.json"))

def srgb(h):
    h = h.lstrip("#"); c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    return tuple((x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4) for x in c) + (1.0,)

def mat(name, color, metal=0.0, rough=0.5, aniso=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = srgb(color)
    b.inputs["Metallic"].default_value = metal
    b.inputs["Roughness"].default_value = rough
    if aniso: b.inputs["Anisotropic"].default_value = aniso
    return m

def setup_scene(samples=96):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = samples
    sc.cycles.use_denoising = True
    sc.view_settings.view_transform = "AgX" if "AgX" in [i.identifier for i in sc.view_settings.bl_rna.properties["view_transform"].enum_items] else "Filmic"
    w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (0.55, 0.57, 0.60, 1)
    w.node_tree.nodes["Background"].inputs[1].default_value = 0.6
    return sc

M = {}
def make_mats():
    M["body"] = mat("matte black body", "#1c1e23", 0.0, 0.62)
    M["console"] = mat("console charcoal", "#1f2228", 0.15, 0.55)
    M["dark"] = mat("dark", "#0d0e11", 0.0, 0.7)
    M["wedge_pri"] = mat("primary wedge", "#2a2e36", 0.0, 0.5)
    M["wedge_sec"] = mat("secondary wedge", "#1a1c21", 0.0, 0.55)
    M["lip"] = mat("lip", "#3a3e47", 0.1, 0.45)
    M["plat"] = mat("brushed platinum", "#d3d6da", 0.92, 0.24, 0.6)
    M["plat"].node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.78, 0.80, 0.83, 1)
    M["nickel"] = mat("satin nickel", "#a89f90", 0.88, 0.30, 0.3)
    M["nickel"].node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.68, 0.65, 0.60, 1)
    M["collar"] = mat("collar", "#9aa1ad", 0.8, 0.35)
    M["stick"] = mat("stick", "#2c3038", 0.0, 0.7)
    M["gold"] = mat("gold", "#D4AF37", 0.6, 0.3)
    M["green"] = mat("green", "#4E8C57", 0.2, 0.35)
    M["blue"] = mat("blue", "#1D63DC", 0.2, 0.35)
    M["purple"] = mat("purple", "#7B2CBF", 0.2, 0.35)
    M["screen"] = mat("screen glass", "#1d2a44", 0.0, 0.12)
    M["key"] = mat("key", "#23262c", 0.0, 0.6)
    M["floor"] = mat("floor", "#c9ccd1", 0.0, 0.85)
    M["vent"] = mat("vent", "#15171b", 0.2, 0.6)

def link(obj, m):
    obj.data.materials.clear(); obj.data.materials.append(m); return obj

def mesh_obj(name, verts, faces, m):
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update()
    ob = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(ob)
    link(ob, m); return ob

def box(name, cx, cy, cz, sx, sy, sz, m, rot=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(cx, cy, cz))
    o = bpy.context.object; o.name = name; o.scale = (sx, sy, sz)
    if rot: o.rotation_euler = rot
    link(o, m); return o

def cyl(name, cx, cy, cz, r, depth, m, rot=None, verts=64):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=depth, location=(cx, cy, cz))
    o = bpy.context.object; o.name = name
    if rot: o.rotation_euler = rot
    link(o, m); return o

def extrude_poly(name, pts2d, z0, z1, m):
    n = len(pts2d)
    verts = [(x, y, z0) for x, y in pts2d] + [(x, y, z1) for x, y in pts2d]
    faces = [list(range(n - 1, -1, -1)), list(range(n, 2 * n))]
    for i in range(n):
        j = (i + 1) % n
        faces.append([i, j, n + j, n + i])
    return mesh_obj(name, verts, faces, m)


def _face_rot(on_face):
    pass

def blade_curve(on_face, th, r0, r1, name):
    # curved blade: quad strip along an arc swept tangentially, in the face plane, extruded outward
    n = 8
    pts_a, pts_b = [], []
    for i in range(n + 1):
        t = i / n
        r = r0 + (r1 - r0) * t
        sweep = 0.55 * t
        a1 = th + sweep
        w = 0.16
        pts_a.append((r * math.cos(a1 - w * 0.5), r * math.sin(a1 - w * 0.5)))
        pts_b.append((r * math.cos(a1 + w * 0.5), r * math.sin(a1 + w * 0.5)))
    verts = []
    for out in (1.0, 2.2):
        for p in pts_a + pts_b:
            verts.append(on_face(p[0], p[1], out))
    m = len(pts_a)
    faces = []
    for i in range(n):
        faces.append([i, i + 1, m + i + 1, m + i])
        faces.append([2 * m + i + 1, 2 * m + i, 3 * m + i, 3 * m + i + 1])
        faces.append([i, 2 * m + i, 2 * m + i + 1, i + 1])
        faces.append([m + i + 1, 3 * m + i + 1, 3 * m + i, m + i])
    faces.append([0, m, 3 * m, 2 * m])
    faces.append([n, 2 * m + n, 3 * m + n, m + n])
    return mesh_obj(name, verts, faces, M["vent"])

def torus_on_face(on_face, R, out, name):
    seg = 96
    verts, faces = [], []
    w = 0.8
    for i in range(seg):
        t = 2 * math.pi * i / seg
        for rr in (R - w, R + w):
            verts.append(on_face(rr * math.cos(t), rr * math.sin(t), out))
            verts.append(on_face(rr * math.cos(t), rr * math.sin(t), out + 1.0))
    for i in range(seg):
        j = (i + 1) % seg
        a0 = 4 * i; b0 = 4 * j
        faces.append([a0 + 1, b0 + 1, b0 + 3, a0 + 3])
        faces.append([a0, a0 + 2, b0 + 2, b0])
        faces.append([a0 + 2, a0 + 3, b0 + 3, b0 + 2])
        faces.append([a0 + 1, a0, b0, b0 + 1])
    return mesh_obj(name, verts, faces, M["collar"])

def spoke_on_face(on_face, th, R, name):
    cu, su = math.cos(th), math.sin(th)
    hw = 0.8
    corners = []
    for sgn, rr in ((-1, -R), (1, -R), (1, R), (-1, R)):
        u = rr * cu - sgn * hw * su
        v = rr * su + sgn * hw * cu
        corners.append((u, v))
    verts = [on_face(u, v, 0.9) for u, v in corners] + [on_face(u, v, 1.9) for u, v in corners]
    faces = [[0, 1, 2, 3], [7, 6, 5, 4], [0, 4, 5, 1], [1, 5, 6, 2], [2, 6, 7, 3], [3, 7, 4, 0]]
    return mesh_obj(name, verts, faces, M["collar"])

RG = G["ring"]
PRIM = {"R": {1: 202.5, 2: 112.5, 3: 22.5, 4: 292.5}, "L": {1: 337.5, 2: 67.5, 3: 157.5, 4: 247.5}}
RIN, ROUT, GAP = 17.75, 29.75, 1.0
RIM_OUT = 31.4
LIP_H = 1.1

def radial_profile(r):
    # height of top surface above wedge base top, radial section
    face = -1.6 * math.exp(-((r - 23.0) ** 2) / 30.0)
    if r > 28.75:
        t = (r - 28.75) / (RIM_OUT - 28.75)
        face += LIP_H * (t ** 1.6)
    return face

def wedge_solid(name, cx, cy, ztop, a_lo, a_hi, m, base=4.0):
    hg = GAP / 2
    N = 10; NR = 14
    radii = [RIN + (RIM_OUT - RIN) * i / NR for i in range(NR + 1)]
    top, bot = [], []
    ring_idx = []
    for r in radii:
        row_t, row_b = [], []
        for k in range(N + 1):
            a = a_lo + (a_hi - a_lo) * k / N
            aa = a
            if k == 0: aa = a + math.degrees(math.asin(min(1, hg / r)))
            if k == N: aa = a - math.degrees(math.asin(min(1, hg / r)))
            x = cx + r * math.cos(math.radians(aa)); y = cy + r * math.sin(math.radians(aa))
            row_t.append((x, y, ztop + radial_profile(r)))
            row_b.append((x, y, ztop - base))
        top.append(row_t); bot.append(row_b)
    verts = []; faces = []
    def add(p):
        verts.append(p); return len(verts) - 1
    T = [[add(p) for p in row] for row in top]
    B = [[add(p) for p in row] for row in bot]
    for i in range(NR):
        for k in range(N):
            faces.append([T[i][k], T[i+1][k], T[i+1][k+1], T[i][k+1]])
            faces.append([B[i][k+1], B[i+1][k+1], B[i+1][k], B[i][k]])
    # side walls
    for i in range(NR):
        faces.append([T[i][0], B[i][0], B[i+1][0], T[i+1][0]])
        faces.append([T[i+1][N], B[i+1][N], B[i][N], T[i][N]])
    for k in range(N):
        faces.append([T[0][k+1], B[0][k+1], B[0][k], T[0][k]])
        faces.append([T[NR][k], B[NR][k], B[NR][k+1], T[NR][k+1]])
    return mesh_obj(name, verts, faces, m)

def glyph(kind, x, y, z, s=1.0):
    def poly_ring(pts_out, pts_in, m, name):
        n = len(pts_out)
        verts = [(px, py, z) for px, py in pts_out] + [(px, py, z) for px, py in pts_in] + [(px, py, z + 0.5) for px, py in pts_out] + [(px, py, z + 0.5) for px, py in pts_in]
        faces = []
        for i in range(n):
            j = (i + 1) % n
            faces.append([i, j, n + j, n + i])                     # bottom
            faces.append([2*n + i, 3*n + i, 3*n + j, 2*n + j])     # top
            faces.append([i, 2*n + i, 2*n + j, j])
            faces.append([n + j, 3*n + j, 3*n + i, n + i])
        return mesh_obj(name, verts, faces, m)
    if kind == 1:  # flat-top hexagon outline: vertices at 0,60,... flats at 90/270
        R = 4.3 * s; t = 1.9 * s
        o = [(x + R * math.cos(math.radians(60 * k)), y + R * math.sin(math.radians(60 * k))) for k in range(6)]
        Ri = R - t / math.cos(math.radians(30))
        i_ = [(x + Ri * math.cos(math.radians(60 * k)), y + Ri * math.sin(math.radians(60 * k))) for k in range(6)]
        return poly_ring(o, i_, M["gold"], "glyph_hex")
    if kind == 2:
        R = 4.6 * s; t = 2.0 * s
        o = [(x + R * math.cos(math.radians(90 + 90 * k)), y + R * math.sin(math.radians(90 + 90 * k))) for k in range(4)]
        Ri = R - t / math.cos(math.radians(45))
        i_ = [(x + Ri * math.cos(math.radians(90 + 90 * k)), y + Ri * math.sin(math.radians(90 + 90 * k))) for k in range(4)]
        return poly_ring(o, i_, M["green"], "glyph_diamond")
    if kind == 3:
        return box("glyph_bar", x, y, z + 0.25, 2.3 * s, 8.0 * s, 0.5, M["blue"])
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=3.3 * s, depth=0.5, location=(x, y, z + 0.25))
    return link(bpy.context.object, M["purple"])

def build_ring(cx, cy, ztop, side):
    # collar + well + stick
    cyl("collar", cx, cy, ztop + 0.6, RG["collar"] / 2, 1.2, M["collar"])
    cyl("well", cx, cy, ztop + 0.9, RG["well"] / 2, 1.0, M["dark"])
    cyl("stick_shaft", cx, cy, ztop + 4.0, 4.0, 6.0, M["stick"])
    bpy.ops.mesh.primitive_uv_sphere_add(radius=RG["cap"] / 2, location=(cx, cy, ztop + 7.5), segments=48, ring_count=24)
    cap = bpy.context.object; cap.scale = (1, 1, 0.45); link(cap, M["stick"])
    prim = {v: k for k, v in PRIM[side].items()}
    for j in range(8):
        a_lo, a_hi = 45.0 * j, 45.0 * (j + 1); ac = (a_lo + a_hi) / 2
        is_p = ac in prim
        wedge_solid("wedge_%s_%d" % (side, j), cx, cy, ztop + 3.0, a_lo, a_hi, M["wedge_pri"] if is_p else M["wedge_sec"])
        if is_p:
            k = prim[ac]
            rc = (RIN + ROUT) / 2
            gx = cx + (rc - 0.4) * math.cos(math.radians(ac)); gy = cy + (rc - 0.4) * math.sin(math.radians(ac))
            glyph(k, gx, gy, ztop + 3.0 + radial_profile(rc) + 0.02)

def hexbtn(x, y, z, af, m):
    r = af / math.sqrt(3)
    pts = [(x + r * math.cos(math.radians(60 * k + 30)), y + r * math.sin(math.radians(60 * k + 30))) for k in range(6)]
    return extrude_poly("util", pts, z, z + 1.2, m)

def shoulder_parts(z_top_edge, y_top, xs_bumper, xs_trigger, zc):
    for sx in xs_bumper:
        box("bumper", sx, y_top + 2.0, zc, 30.0, 9.0, 8.0, M["plat"])
    for sx in xs_trigger:
        box("trigger", sx, y_top + 4.0, zc - 9.0, 24.0, 12.0, 9.0, M["plat"])

def add_floor():
    bpy.ops.mesh.primitive_plane_add(size=6000, location=(0, 0, -0.05))
    link(bpy.context.object, M["floor"])

def add_lights(scale=1.0):
    def area(name, loc, energy, size, target=(0, 0, 40)):
        bpy.ops.object.light_add(type="AREA", location=loc)
        L = bpy.context.object; L.name = name; L.data.energy = energy * scale; L.data.size = size
        d = Vector(target) - Vector(loc); L.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    area("key", (-350, -450, 600), 6.0e6, 500)
    area("fill", (500, -300, 350), 2.5e6, 600)
    area("rim", (150, 500, 550), 4.0e6, 400)
    area("rim2", (-200, 420, 260), 3.0e6, 300)

def camera(loc, target, lens=60, ortho=None):
    bpy.ops.object.camera_add(location=loc)
    c = bpy.context.object
    d = Vector(target) - Vector(loc); c.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    c.data.lens = lens
    if ortho:
        c.data.type = "ORTHO"; c.data.ortho_scale = ortho
    c.data.clip_end = 20000
    bpy.context.scene.camera = c
    return c

def render(path, w, h):
    sc = bpy.context.scene
    sc.render.resolution_x = w; sc.render.resolution_y = h; sc.render.resolution_percentage = 100
    sc.render.filepath = path; sc.render.image_settings.file_format = "PNG"
    bpy.ops.render.render(write_still=True)

