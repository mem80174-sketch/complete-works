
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

# ---------------- CONSOLE ----------------
def hexpts(R, z, rot=0.0):
    return [(R * math.cos(math.radians(60 * k + rot)), R * math.sin(math.radians(60 * k + rot)), z) for k in range(6)]

def build_console():
    H, RB, TR = G["H"], G["R_B"], G["TOP_RATIO"]
    # hexagon with flat faces toward front (-y) and rear (+y): vertices at 0,60.. => flat at 90? vertex at 0 deg is +x; flat between 0 and 60 is at 30 deg. Use rot 0 -> vertices at 0,60.., flats centered at 30,90,... Flat at 90 is +y. Good.
    bot = hexpts(RB, 0.0); top = hexpts(RB * TR, H)
    verts = bot + top
    faces = [list(range(5, -1, -1)), list(range(6, 12))]
    for i in range(6):
        j = (i + 1) % 6
        faces.append([i, j, 6 + j, 6 + i])
    shell = mesh_obj("console_shell", verts, faces, M["console"])
    # bevel edges slightly
    bv = shell.modifiers.new("bev", "BEVEL"); bv.width = 1.5; bv.segments = 3
    # top louver: circular recess ring
    cyl("top_louver", 0, G["top_fan_y"], H + 0.3, 70.0, 0.6, M["dark"])
    for r_ in range(1, 9):
        bpy.ops.mesh.primitive_torus_add(major_radius=r_ * 7.5, minor_radius=1.1, location=(0, G["top_fan_y"], H + 0.7), major_segments=64, minor_segments=8)
        link(bpy.context.object, M["collar"])
    # simpler: dark disc with concentric lighter rings
    # three rear vertical box pods
    sk = 168.0
    for ang in (90.0, 30.0, 150.0):
        a = math.radians(ang)
        nx, ny = math.cos(a), math.sin(a)
        # pod: box whose outer face is at radius sk from center, vertical
        pw, ph, pd = (104.0 if ang == 90.0 else 52.0), 100.0, 60.0
        cx, cy = nx * (sk - pd / 2), ny * (sk - pd / 2)
        pod = box("pod_%d" % ang, cx, cy, 18.0 + ph / 2, pw, pd, ph, M["console"], rot=(0, 0, a - math.pi / 2))
        # vertical skirt down to the base so the full pod rectangle stands proud of the sloped wall
        skirt = box("podskirt_%d" % ang, cx, cy, 9.0, pw, pd, 18.0, M["console"], rot=(0, 0, a - math.pi / 2))
        # clean fan: dark circular recess, hub, 7 curved blades, concentric protective grille rings
        rotz = a - math.pi / 2
        fx, fy = nx * (sk + 0.4), ny * (sk + 0.4)
        Rout = 46.0 if ang == 90.0 else 22.0
        def on_face(u, v, out):
            return (fx + nx * out - ny * u, fy + ny * out + nx * u, 58.0 + v)
        cyl("fanrecess_%d" % ang, *on_face(0, 0, 0.3), Rout + 2.0, 0.6, M["dark"], rot=(math.pi / 2, 0, rotz), verts=96)
        for k in range(7):
            th = 2 * math.pi * k / 7
            blade_curve(on_face, th, Rout * 0.24, Rout * 0.92, "blade_%d_%d" % (ang, k))
        cyl("fanhub_%d" % ang, *on_face(0, 0, 1.6), Rout * 0.24, 2.0, M["collar"], rot=(math.pi / 2, 0, rotz), verts=64)
        for rr in (0.42, 0.62, 0.82, 1.0):
            torus_on_face(on_face, Rout * rr, 0.9, "grille_%d_%d" % (ang, int(rr * 100)))
        for k in range(4):
            th = math.pi * k / 4
            spoke_on_face(on_face, th, Rout, "spoke_%d_%d" % (ang, k))
    # front face features: front flat is at -y. distance from center to front flat at height z
    def a_at(z): return G["a0"] - G["run"] * z / H
    tilt = math.atan(G["run"] / H)  # wall tilt from vertical
    # chin strip 140 wide, z 20..64
    zc = 42.0; yc = -a_at(zc)
    ch = box("chin", 0, yc - 1.0, zc, 140.0, 3.0, 44.0, M["dark"], rot=(-tilt, 0, 0))
    for i in range(9):
        zz = 23.0 + i * 4.6
        box("chin_slat%d" % i, 0, -a_at(zz) - 2.6, zz, 134.0, 1.2, 1.4, M["collar"], rot=(-tilt, 0, 0))
    # cartridge slot upper front z 118..126, flush
    zs = 122.0
    box("cartridge", 0, -a_at(zs) - 0.6, zs, 60.0, 1.6, 8.0, M["dark"], rot=(-tilt, 0, 0))
    # power button + usb-c
    box("power", 46.0, -a_at(zs) - 0.6, zs, 10.0, 1.4, 10.0, M["collar"], rot=(-tilt, 0, 0))
    # feet
    for (fx, fy) in ((0, 130), (0, -130), (120, 0), (-120, 0), (90, 90), (-90, 90)):
        pass
    return shell

# ---------------- CONTROLLER ----------------
HALF = [(0, 38), (-70, 38), (-91, 20), (-88, -50), (-62, -75), (-25, -55), (0, -55)]
HALF = [(x * 0.915, y * 0.955) for x, y in HALF]
def tank_outline():
    return HALF[1:-1] + [(-p[0], p[1]) for p in reversed(HALF[1:-1])]
def half_outline(side):  # side=+1 left half? use plate convention
    return [(p[0] * side, p[1]) for p in HALF]

def build_body(outline, thick_mid=26.0):
    # rounded-ish slab: extrude outline with bevel
    ob = extrude_poly("ctrl_body", outline, 0.0, thick_mid, M["body"])
    bv = ob.modifiers.new("bev", "BEVEL"); bv.width = 5.0; bv.segments = 6; bv.limit_method = "ANGLE"
    return ob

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

FINGERS = [("index", 18.0), ("middle", 18.0), ("ring", 17.0), ("pinky", 15.0)]
def finger_buttons(zback_fn, rear=True):
    # placed on back face; back face is -z side of body. Build buttons protruding toward -z.
    for s in (-1, 1):
        p0 = Vector((s * 68.5, 19.0)); p1 = Vector((s * 65.0, -56.0))
        u = (p1 - p0).normalized(); n = Vector((-u.y, u.x))
        for i, (nm, w) in enumerate(FINGERS):
            c = p0 + u * (5.5 + 16.2 * i)
            hw, hd = w / 2, 5.6
            pts = [c + n * hw + u * hd * 0.6, c + n * hw * 0.55 + u * hd, c - n * hw * 0.55 + u * hd, c - n * hw + u * hd * 0.6,
                   c - n * hw - u * hd * 0.6, c - n * hw * 0.55 - u * hd, c + n * hw * 0.55 - u * hd, c + n * hw - u * hd * 0.6]
            extrude_poly("finger_%d_%d" % (s, i), [(p.x, p.y) for p in pts], -3.0, 0.6, M["nickel"])

def build_controller(split=False):
    outline = tank_outline()
    build_body(outline)
    ztop = 26.0
    build_ring(-RG["sx"], 0, ztop, "L")
    build_ring(RG["sx"], 0, ztop, "R")
    for s in (-1, 1):
        for d in (-1, 1):
            hexbtn(s * RG["sx"] + d * RG["ut"][1], RG["ut"][2], ztop, RG["ut"][0], M["collar"])
    # shoulders/triggers at top edge (+y), platinum
    ymax = max(p[1] for p in outline)
    for s in (-1, 1):
        box("bumper", s * 52.0, ymax - 1.0, ztop - 2.0, 30.0, 10.0, 7.0, M["plat"])
        box("trigger", s * 56.0, ymax - 3.0, 8.0, 22.0, 12.0, 12.0, M["plat"])
    finger_buttons(None)
    for s_ in (-1, 1):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=1.0, location=(s_ * 44.0, -20.0, 3.0))
        g = bpy.context.object; g.name = "grip_sculpt"
        g.scale = (15.0, 38.0, 9.0)
        g.rotation_euler = (0, 0, math.radians(-4.0 * s_))
        link(g, M["body"])

# ---------------- SCREEN / KEYBOARD ----------------
def bake_upright(objs, y_shift, z_shift):
    # map local (x, y, z) -> (x, -z, y): controller front (+z) faces -Y, outline up (+y) becomes +z
    for o in objs:
        me = o.data
        for v in me.vertices:
            x, y, z = v.co
            v.co = (x + o.location.x, -(z + o.location.z) + y_shift, (y + o.location.y) + z_shift)
        o.location = (0, 0, 0)
        o.rotation_euler = (0, 0, 0)
        me.update()

def build_screen(docked=True):
    SW, SH, ST = G["screen"]
    lean = math.radians(-15.0)
    scr = box("screen", 0, 0, SH / 2, SW, ST, SH, M["console"])
    disp = box("display", 0, -ST / 2 - 0.2, SH / 2, SW - 18, 0.6, SH - 18, M["screen"])
    objs = [scr, disp]
    if docked:
        for side, dx in ((1, -SW / 2), (-1, SW / 2)):
            pts = [(p[0] * side + dx, p[1]) for p in HALF]
            ob = extrude_poly("morph", pts, -13.0, 13.0, M["body"])
            bv = ob.modifiers.new("bev", "BEVEL"); bv.width = 3.0; bv.segments = 4
            before = set(bpy.data.objects)
            build_ring(-side * RG["sx"] + dx, 10.0, 13.0, "L" if side == 1 else "R")
            for d_ in (-1, 1):
                hexbtn(-side * RG["sx"] + dx + d_ * RG["ut"][1], 10.0 + RG["ut"][2], 13.0, RG["ut"][0], M["collar"])
            new = [o for o in bpy.data.objects if o not in before]
            grp = [ob] + new
            bake_upright(grp, 0.0, 95.0)
            objs += grp
    # 180 mm kickstand on the REAR (+y), hinged near the top back, angled down and back to the table
    piv_y, piv_z = ST / 2 + 1.0, SH - 22.0
    ang = math.radians(32.0)
    Lc = (piv_z) / math.cos(ang)
    ks = box("kickstand", 0, piv_y + (Lc / 2) * math.sin(ang), piv_z - (Lc / 2) * math.cos(ang), 120.0, 5.0, Lc, M["console"])
    ks.rotation_euler = (-ang, 0, 0)
    objs.append(ks)
    hinge = box("hinge", 0, piv_y + 1.0, piv_z, 130.0, 6.0, 6.0, M["collar"])
    objs.append(hinge)
    # 74 mm front stop foot at the bottom front edge, lying on the table
    foot = box("stopfoot", 0, -ST / 2 - 37.0, 2.0, 110.0, 74.0, 4.0, M["console"])
    objs.append(foot)
    piv = bpy.data.objects.new("screen_pivot", None); bpy.context.collection.objects.link(piv)
    for o in objs:
        o.parent = piv
    piv.rotation_euler = (lean, 0, 0)
    return piv

def build_keyboard(cx, cy):
    # two split halves, wedge profile rear 12 to front 5 over 110 depth, each half ~150 wide
    for s in (-1, 1):
        hx = cx + s * 78.0
        hw, hd = 150.0, 110.0
        verts = [(hx - hw/2, cy - hd/2, 0), (hx + hw/2, cy - hd/2, 0), (hx + hw/2, cy + hd/2, 0), (hx - hw/2, cy + hd/2, 0),
                 (hx - hw/2, cy - hd/2, 5.0), (hx + hw/2, cy - hd/2, 5.0), (hx + hw/2, cy + hd/2, 12.0), (hx - hw/2, cy + hd/2, 12.0)]
        faces = [[0,3,2,1],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]]
        mesh_obj("kb_half", verts, faces, M["body"])
        cols, rows = 7, 5
        kw, kh = 17.0, 16.0
        for r in range(rows):
            yy = cy - hd/2 + 16 + r * 19.0
            zt = 5.0 + (yy - (cy - hd/2)) / hd * 7.0
            for c in range(cols):
                xx = hx - hw/2 + 14 + c * 20.0
                box("key", xx, yy, zt + 1.5, kw, kh, 3.0, M["key"])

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

def scene_console():
    setup_scene(); make_mats(); add_floor()
    build_console(); add_lights(1.0)
    # rear 3/4 view from behind-right, elevated
    camera((0, 760, 330), (0, 40, 70), lens=55)
    render(OUT + "exact3d_1_console_hero_rear3q.png", 1600, 1200)

def scene_ctrl_front():
    setup_scene(); make_mats(); add_floor()
    build_controller(); add_lights(0.25)
    camera((150, -330, 190), (0, -8, 16), lens=70)
    render(OUT + "exact3d_2_controller_front.png", 1600, 1200)

def scene_ctrl_rear():
    setup_scene(); make_mats(); add_floor()
    build_controller()
    # flip controller so back faces up
    piv = bpy.data.objects.new("flip", None); bpy.context.collection.objects.link(piv)
    for o in list(bpy.data.objects):
        if o.type == "MESH" and o.name != "Plane":
            o.parent = piv
    piv.rotation_euler = (math.pi, 0, 0); piv.location.z = 26.0
    bpy.context.view_layer.update()
    add_lights(0.25)
    camera((50, -250, 300), (0, 0, 12), lens=70)
    render(OUT + "exact3d_2b_controller_rear_grips.png", 1600, 1200)

def scene_handheld():
    setup_scene(); make_mats(); add_floor()
    build_screen(True); build_keyboard(0, -230); add_lights(1.2)
    camera((300, -640, 330), (0, -60, 80), lens=50)
    render(OUT + "exact3d_3_handheld_kickstand_keyboard.png", 1600, 1200)

def scene_family():
    setup_scene(); make_mats(); add_floor()
    c = build_console(); 
    for o in bpy.data.objects:
        if o.type == "MESH" and o.name != "Plane":
            o.location.x -= 330; o.location.y += 120
    build_controller()
    for o in bpy.data.objects:
        if o.type == "MESH" and o.name != "Plane" and o.location.x > -200:
            o.location.x -= 40; o.location.y -= 190
    build_screen(True)
    for o in bpy.data.objects:
        if o.type == "EMPTY" and o.name.startswith("screen_pivot"):
            o.location.x += 290; o.location.y += 150
    build_keyboard(300, -170)
    add_lights(1.6)
    camera((260, -1300, 720), (0, -20, 70), lens=50)
    render(OUT + "exact3d_4_ecosystem_family.png", 1920, 1080)

import sys
which = sys.argv[sys.argv.index("--") + 1] if "--" in sys.argv else "all"
for nm, fn in (("1", scene_console), ("2", scene_ctrl_front), ("2b", scene_ctrl_rear), ("3", scene_handheld), ("4", scene_family)):
    if which in ("all", nm):
        fn()
print("DONE")
