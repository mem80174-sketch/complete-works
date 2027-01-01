
import sys
sys.path.insert(0, "/workspace/legal/private-concepts/rev4-precision-cad-2026-12-12")
exec(open("/workspace/legal/private-concepts/rev4-precision-cad-2026-12-12/blender_helpers.py").read())
import ctrl_geom as CG
CO = json.load(open("/workspace/legal/private-concepts/rev4-precision-cad-2026-12-12/rev4_coords.json"))["console"]
OUT4 = "/workspace/legal/private-concepts/rev4-precision-cad-2026-12-12/"
SAMPLES = int(os.environ.get("R4_SAMPLES", "96")); SCALE = float(os.environ.get("R4_SCALE", "1.0"))
S3 = math.sqrt(3.0)

def basis_matrix(o, ex, ey, ez):
    ex = Vector(ex); ey = Vector(ey); ez = Vector(ez)
    if ex.cross(ey).dot(ez) < 0: ex = -ex
    m = Matrix(((ex.x, ey.x, ez.x, o[0]), (ex.y, ey.y, ez.y, o[1]), (ex.z, ey.z, ez.z, o[2]), (0, 0, 0, 1)))
    return m

def new_mats():
    make_mats()
    M["console2"] = mat("console crown", "#3a404a", 0.25, 0.38)
    M["console"].node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = srgb("#15171b")
    M["panel"] = mat("grip panel", "#3a3e46", 0.0, 0.55)
    M["clip"] = mat("grip clip", "#15171b", 0.0, 0.5)
    M["bridge"] = mat("bridge", "#5d636b", 0.85, 0.35)
    M["top"] = mat("top plate", "#17191d", 0.3, 0.5)
    M["plat"].node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.46, 0.48, 0.51, 1)
    M["plat"].node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.34
    M["nickel"].node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.4
    M["nickel"].node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.50, 0.44, 0.35, 1)

def smooth(ob):
    for p in ob.data.polygons: p.use_smooth = True
    return ob

def bev(ob, w=1.0, seg=3):
    b = ob.modifiers.new("bev", "BEVEL"); b.width = w; b.segments = seg; b.limit_method = "ANGLE"; return ob

def loft(name, sections, m, cap_start=True, cap_end=True, closed=True):
    n = len(sections[0]); verts = []; faces = []
    for sec in sections: verts += [tuple(p) for p in sec]
    rng = n if closed else n - 1
    for i in range(len(sections) - 1):
        for j in range(rng):
            k = (j + 1) % n
            faces.append([i * n + j, i * n + k, (i + 1) * n + k, (i + 1) * n + j])
    if cap_start: faces.append(list(range(n - 1, -1, -1)))
    if cap_end: faces.append([(len(sections) - 1) * n + j for j in range(n)])
    return mesh_obj(name, verts, faces, m)

def multi_mesh(name, verts, faces, mats, midx):
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update()
    for m_ in mats: me.materials.append(m_)
    for p, i in zip(me.polygons, midx): p.material_index = i
    ob = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(ob); return ob

# ---------------- console Rev 4 ----------------
def a_of(z):
    if z <= CO["waist_z"]: return CO["a0"] + (CO["a_waist"] - CO["a0"]) * z / CO["waist_z"]
    return CO["a_waist"] + (CO["a_top"] - CO["a_waist"]) * (z - CO["waist_z"]) / (CO["height"] - CO["waist_z"])
def hex3(a, z):
    R = a / math.cos(math.radians(30))
    return [(R * math.cos(math.radians(60 * k)), R * math.sin(math.radians(60 * k)), z) for k in range(6)]

def build_console4():
    rings = [hex3(CO["a0"], 0.0), hex3(CO["a_waist"], CO["waist_z"]), hex3(CO["a_top"], CO["height"])]
    verts = rings[0] + rings[1] + rings[2]
    faces, midx = [], []
    faces.append(list(range(5, -1, -1))); midx.append(3)
    for lv in (0, 1):
        for i in range(6):
            j = (i + 1) % 6
            faces.append([lv * 6 + i, lv * 6 + j, (lv + 1) * 6 + j, (lv + 1) * 6 + i]); midx.append(lv)
    faces.append(list(range(12, 18))); midx.append(3)
    # materials: 0 flare, 1 crown, 3 top/bottom
    sh = multi_mesh("console_shell", verts, faces, [M["console"], M["console2"], M["console"], M["top"]], midx)
    bv = sh.modifiers.new("bev", "BEVEL"); bv.width = 1.6; bv.segments = 3
    # top fan 140 mm at y = +15
    fy = CO["top_fan_y"]; zt = CO["height"]
    cyl("top_recess", 0, fy, zt + 0.3, 70.0, 0.6, M["dark"])
    def on_top(u, v, out): return (u, fy + v, zt + 0.6 + out)
    for k in range(9):
        blade_curve(on_top, 2 * math.pi * k / 9, 70 * 0.24, 70 * 0.92, "tblade_%d" % k)
    cyl("top_hub", 0, fy, zt + 2.2, 70 * 0.24, 2.0, M["collar"])
    for rr in (0.42, 0.62, 0.82, 1.0): torus_on_face(on_top, 70 * rr, 0.9, "tgrille_%d" % int(rr * 100))
    for k in range(4): spoke_on_face(on_top, math.pi * k / 4, 70, "tspoke_%d" % k)
    # rear vertical pods
    sk, pw, pd, ph, pz0 = CO["rear_pod_plane"], 96.0, 16.446, 96.0, 12.0
    for ang in (90.0, 30.0, 150.0):
        a = math.radians(ang); nx, ny = math.cos(a), math.sin(a)
        cx, cy = nx * (sk - pd / 2), ny * (sk - pd / 2)
        box("pod_%d" % ang, cx, cy, pz0 + ph / 2, pw, pd, ph, M["console"], rot=(0, 0, a - math.pi / 2))
        rotz = a - math.pi / 2
        fx, fy2 = nx * (sk + 0.4), ny * (sk + 0.4); zc = pz0 + ph / 2; Rout = 43.0
        def on_face(u, v, out, nx=nx, ny=ny, fx=fx, fy2=fy2, zc=zc): return (fx + nx * out - ny * u, fy2 + ny * out + nx * u, zc + v)
        cyl("fanrecess_%d" % ang, *on_face(0, 0, 0.3), Rout + 2.0, 0.6, M["dark"], rot=(math.pi / 2, 0, rotz), verts=96)
        for k in range(7): blade_curve(on_face, 2 * math.pi * k / 7, Rout * 0.24, Rout * 0.92, "blade_%d_%d" % (ang, k))
        cyl("fanhub_%d" % ang, *on_face(0, 0, 1.6), Rout * 0.24, 2.0, M["collar"], rot=(math.pi / 2, 0, rotz), verts=64)
        for rr in (0.42, 0.62, 0.82, 1.0): torus_on_face(on_face, Rout * rr, 0.9, "grille_%d_%d" % (ang, int(rr * 100)))
        for k in range(4): spoke_on_face(on_face, math.pi * k / 4, Rout, "spoke_%d_%d" % (ang, k))
    # chin intake on the 8 deg flare facet (front = -y)
    c0, c1 = CO["chin_z"]; zc = (c0 + c1) / 2; sl = (c1 - c0) / math.cos(math.radians(8.0))
    ya = -(a_of(zc) + 0.5)
    box("chin_recess", 0, ya, zc, 140.0, 1.4, sl, M["dark"], rot=(math.radians(8.0), 0, 0))
    for i in range(9):
        zz = c0 + 3.0 + i * (c1 - c0 - 6.0) / 8.0
        box("chin_slat%d" % i, 0, -(a_of(zz) + 1.6), zz, 134.0, 1.2, 1.5, M["collar"], rot=(math.radians(8.0), 0, 0))
    # cartridge slot on the 35.29 deg crown facet
    zs = 122.0; cr = -math.radians(CO["crown_deg"])
    box("cart_frame", 0, -(a_of(zs) - 0.2), zs, 66.0, 1.0, 12.0, M["collar"], rot=(cr, 0, 0))
    box("cartridge", 0, -(a_of(zs) + 0.3), zs, 62.0, 1.2, 9.8, M["dark"], rot=(cr, 0, 0))
    for sx in (44.0, -44.0, 52.0):
        box("io_%g" % sx, sx, -(a_of(zs) + 0.2), zs, 8.0, 1.0, 5.0 if sx != 52.0 else 8.0, M["collar"], rot=(cr, 0, 0))
    return sh

# ---------------- controller Rev 4 ----------------
TH = CG.THETA
def pod_parent(s):
    o, ex, ey, n = CG.pod_frame(s)
    emp = bpy.data.objects.new("pod_%d" % s, None); bpy.context.collection.objects.link(emp)
    emp.matrix_world = basis_matrix(o, ex, ey, n)
    return emp, (o, ex, ey, n)

def sbox(name, origin, ex, ey, ez, dims, m, bevel=0.5, seg=3):
    hx, hy, hz = dims[0] / 2, dims[1] / 2, dims[2] / 2
    v = [(sx * hx, sy * hy, sz * hz) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
    f = [[0, 1, 3, 2], [4, 6, 7, 5], [0, 4, 5, 1], [2, 3, 7, 6], [0, 2, 6, 4], [1, 5, 7, 3]]
    ob = mesh_obj(name, v, f, m)
    import bmesh
    bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(ob.data); bm.free()
    ob.matrix_world = basis_matrix(origin, ex, ey, ez)
    bv = ob.modifiers.new("bev", "BEVEL"); bv.width = bevel; bv.segments = seg
    for p in ob.data.polygons: p.use_smooth = True
    return ob

def build_pod(s):
    emp, (o, ex, ey, n) = pod_parent(s)
    before = set(bpy.data.objects.keys())
    # housing cylinder + web toward the grip, local coords
    h = cyl("housing", 0, 0, -10.0, 34.5, 24.0, M["body"], verts=96); bev(h, 3.0, 4)
    web = box("web", 0, -24.0, -9.0, 58.0, 40.0, 22.0, M["body"]); bev(web, 6.0, 4)
    build_ring(0.0, 0.0, 0.5, "R" if s > 0 else "L")
    for dx in (-8.0, 8.0): hexbtn(dx, -40.0, 1.5, 7.0, M["lip"])
    for k in set(bpy.data.objects.keys()) - before:
        ob = bpy.data.objects[k]
        if ob.parent is None: ob.parent = emp
    return emp

def rim_hold(): pass

def build_grip(s, with_panels=True):
    ws = [CG.W_TOP - 4 + i * (CG.W_BOT - CG.W_TOP + 4) / 40.0 for i in range(41)]
    d, vf, uo = CG.grip_frame(s)
    NA = 56
    secs = []
    for w in ws:
        wc = min(max(w, CG.W_TOP), CG.W_BOT)
        a, b = CG.axes_at(wc, "M")
        k = 1.0
        if w > CG.W_BOT - 10: k = 1.0 - 0.18 * ((w - (CG.W_BOT - 10)) / 10.0) ** 2
        c = CG.axis_pt(s, w)
        sec = []
        for i in range(NA):
            t = 2 * math.pi * i / NA
            p = tuple(c[q] + k * (a * math.sin(t) * uo[q] + b * math.cos(t) * vf[q]) for q in range(3))
            sec.append(p)
        secs.append(sec)
    g = loft("grip_clip_%d" % s, secs, M["clip"]); smooth(g)
    if with_panels:
        for side, c_lo, c_hi in (("outer", 62.0, 118.0), ("inner", -118.0, -62.0)):
            ss = []
            for i in range(30):
                w = 22 + i * (100 - 22) / 29.0
                a, b = CG.axes_at(w, "M")
                row = []
                for j in range(9):
                    cdeg = c_lo + (c_hi - c_lo) * j / 8.0
                    p, nrm = CG.surf_pt(s, w, cdeg, "M", lift=0.4)
                    row.append(p)
                ss.append(row)
            loft("panel_%s_%d" % (side, s), ss, M["panel"], cap_start=False, cap_end=False, closed=False)
    # nickel buttons
    d_, vf_, uo_ = CG.grip_frame(s)
    items = [(CG.W_UP, TH - 18.0)] + [(w, -45.0) for w in CG.W_LOWER]
    for k_, (w, cdeg) in enumerate(items):
        p, nrm = CG.surf_pt(s, w, cdeg, "M", lift=0.0)
        nrm = Vector(nrm); dv = Vector(d_); tv = nrm.cross(dv).normalized()
        sz = (14.0, 15.0, 4.0)
        sbox("bezel_%d_%d" % (s, k_), Vector(p) + nrm * 0.3, tv, dv, nrm, (17.0, 18.0, 1.2), M["dark"], 0.3, 2)
        sbox("fbtn_%d_%d" % (s, k_), Vector(p) + nrm * 1.6, tv, dv, nrm, (13.5, 14.5, 3.4), M["nickel"], 0.7, 4)
    # pointer cluster: trigger + bumper, rotated outward by TH
    t, r, dd = CG.cluster_frame(s)
    tc = Vector(CG.trig_center(s)); bc = Vector(CG.bump_center(s))
    sbox("trigger_%d" % s, tc, t, r, dd, (22.0, 8.0, 21.0), M["plat"], 2.2, 5)
    sbox("bumper_%d" % s, bc, t, r, dd, (34.0, 8.0, 7.0), M["plat"], 1.6, 5)
    sbox("trig_mount_%d" % s, tc - Vector(r) * 9.0 + Vector(dd) * -4.0, t, r, dd, (20.0, 8.0, 22.0), M["body"], 2.0, 3)

def build_bridge():
    secs = []
    for i in range(41):
        x = -26.0 + 52.0 * i / 40.0
        zc = -9.0 + 11.0 * (1.0 - ((x / 26.0) ** 2)) if abs(x) <= 26.0 else -9.0; yc = -27.0
        secs.append([(x, yc - 7.0, zc - 3.5), (x, yc + 7.0, zc - 3.5), (x, yc + 7.0, zc + 3.5), (x, yc - 7.0, zc + 3.5)])
    b = loft("arch_bridge", secs, M["bridge"]); bev(b, 1.5, 3); smooth(b)

def build_controller4():
    for s in (1, -1):
        build_pod(s); build_grip(s)
    build_bridge()

def lights_ctrl():
    def area(name, loc, energy, size, target):
        bpy.ops.object.light_add(type="AREA", location=loc)
        L = bpy.context.object; L.name = name; L.data.energy = energy; L.data.size = size
        L.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    area("key", (-300, -420, 420), 2.6e6, 380, (0, 0, -30))
    area("fill", (420, -300, 160), 1.2e6, 420, (0, 0, -30))
    area("rim", (100, 380, 300), 1.8e6, 300, (0, 0, -30))
    area("top", (0, -60, 520), 1.4e6, 420, (0, 0, -30))

def floor_at(z):
    bpy.ops.mesh.primitive_plane_add(size=60000, location=(0, 0, z)); link(bpy.context.object, M["floor"])

def scene_console4():
    setup_scene(SAMPLES); new_mats(); floor_at(-0.05); build_console4(); add_lights(1.0)
    camera(tuple(float(v) for v in os.environ.get("R4_CAM", "-720,-480,330").split(",")), (0, 5, 62), lens=float(os.environ.get("R4_LENS", "48")))
    render(OUT4 + "rev4_3d_console_flared_hex.png", int(1600 * SCALE), int(1200 * SCALE))

def scene_ctrl_front4():
    setup_scene(SAMPLES); new_mats(); floor_at(-150.0); build_controller4(); lights_ctrl()
    camera(tuple(float(v) for v in os.environ.get("R4_CAM", "200,-300,430").split(",")), (0, -10, -30), lens=float(os.environ.get("R4_LENS", "58")))
    render(OUT4 + os.environ.get("R4_OUTNAME", "rev4_3d_controller_inverted_v_front.png"), int(1600 * SCALE), int(1200 * SCALE))

def scene_ctrl_side4():
    setup_scene(SAMPLES); new_mats(); floor_at(-150.0); build_controller4(); lights_ctrl()
    camera(tuple(float(v) for v in os.environ.get("R4_CAM", "-160,330,80").split(",")), (35, -8, -45), lens=float(os.environ.get("R4_LENS", "62")))
    render(OUT4 + os.environ.get("R4_OUTNAME", "rev4_3d_controller_frontstrap_side.png"), int(1600 * SCALE), int(1200 * SCALE))

which = os.environ.get("R4_SCENE", "all")
if which in ("all", "console"): scene_console4()
if which in ("all", "front"): scene_ctrl_front4()
if which in ("all", "side"): scene_ctrl_side4()
