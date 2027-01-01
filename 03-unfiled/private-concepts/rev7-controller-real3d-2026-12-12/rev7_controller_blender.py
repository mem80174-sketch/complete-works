
import bpy, bmesh, math, json, os
from mathutils import Vector, Matrix
OUT = "/workspace/legal/private-concepts/rev7-controller-real3d-2026-12-12/"
SAMPLES = int(os.environ.get("R7_SAMPLES", "150"))
RW, RH = int(os.environ.get("R7_W", "1800")), int(os.environ.get("R7_H", "1100"))
WHICH = os.environ.get("R7_SCENE", "all")
SUFFIX = os.environ.get("R7_SUFFIX", "")
rad = math.radians
# ---------------- Rev 7 parameters (mm, deg): F-16 style grip, palm flange, stair-stepped index trio, recessed bridge, 5-tier conical stick ----------------
P = dict(CANT=25.0, RAKE=19.0, TWIST=8.0, FACE_IN=float(os.environ.get("R7_FACE_IN", "25.0")), FACE_BACK=16.0,
         GRIP_L=100.0, H_HEAD=float(os.environ.get("R7_H_HEAD", "17.0")), HEAD_FWD=4.0, FACE_X=float(os.environ.get("R7_FACE_X", "43.0")), R_HEAD=34.5, TAIL=15.0, ROLL=4.0, TRIM=float(os.environ.get("R7_TRIM", "0.956")),
         RING_IN=17.5, RING_OUT=28.5, SEAM=1.0, RIM_H=1.1,
         BRIDGE_H=float(os.environ.get("R7_BRIDGE_H", "82.0")), BRIDGE_D=21.0, BRIDGE_T=19.0, ARCH=float(os.environ.get("R7_ARCH", "0.0")),
         BR_FWD=float(os.environ.get("R7_BR_FWD", "4.0")), BR_BOW=float(os.environ.get("R7_BR_BOW", "9.0")),
         FS_H=[57.0, 40.0, 23.0], H0=float(os.environ.get("R7_H0", "80.0")), SFRONT=float(os.environ.get("R7_SFRONT", "0.78")),
         FL_R=float(os.environ.get("R7_FL_R", "4.6")), FL_W=float(os.environ.get("R7_FL_W", "3.4")), FL_F=1.6)
G = P
def gauss(x, m, s): return math.exp(-((x - m) / s) ** 2)
def sstep(t): t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)
# ---------------- grip cross-section (local: x outward, y forward, z = h up the axis) ----------------
def flg(h): return gauss(h, 2.2, 4.2)
def hw(h): return G["TRIM"] * (13.0 + 0.9 * gauss(h, 52, 20) - 1.3 * gauss(h, 96, 8)) + G["FL_W"] * flg(h)
def rb(h): return G["TRIM"] * (19.0 + 1.5 * gauss(h, 52, 20) - 2.6 * gauss(h, 95, 8)) + G["FL_R"] * flg(h)
def rf(h): return G["TRIM"] * (17.4 - 2.0 * sum(gauss(h, c, 5.2) for c in G["FS_H"]) - 1.8 * gauss(h, 90, 8)) + G["FL_F"] * flg(h)
def cl(h): return (-5.0 * (h / G["GRIP_L"]) ** 2, -2.5 * math.sin(math.pi * h / G["GRIP_L"]))
def sec2(h, th):
    k = 1.0
    if h < 2.6: k = (1 - ((2.6 - h) / 2.6) ** 2.2) ** (1 / 2.2)
    c = math.cos(th)
    return (k * hw(h) * math.sin(th), k * (rf(h) if c > 0 else rb(h)) * c)
# grip frame (right grip; left is mirrored)
a = Vector((-math.tan(rad(G["CANT"])), math.tan(rad(G["RAKE"])), 1.0)).normalized()
f0 = (Vector((0, 1, 0)) - a * a.y).normalized()
inw = a.cross(f0)
tw = rad(G["TWIST"])
fw = (f0 * math.cos(tw) + inw * math.sin(tw)).normalized()
o = fw.cross(a)
def face_frame(fi, fb):
    nn_ = Vector((-math.tan(rad(fi)), -math.tan(rad(fb)), 1.0)).normalized()
    Y_ = (Vector((0, 1, 0)) - nn_ * nn_.y).normalized(); return nn_, Y_, Y_.cross(nn_)
n5, Yf5, Xf5 = face_frame(20.0, 14.0)
n, Yf, Xf = face_frame(G["FACE_IN"], G["FACE_BACK"])
B = Vector((0, 0, 0))
def gw(lx, ly, h): return B + o * lx + fw * ly + a * h
def C_at(h): cx, cy = cl(h); return gw(cx, cy, h)
def grip_pt(h, th):
    cx, cy = cl(h); x, y = sec2(h, th); return gw(cx + x, cy + y, h)
# grip base position is kept exactly as Rev 5 (Rev 5 head: 24 mm flare, face x = 48 mm, 20/14 deg face)
Pf5_0 = C_at(100.0) + a * 24.0 + Yf5 * 4.0; B = Vector((48.0 - Pf5_0.x, -Pf5_0.y, 0.0))
Pf5 = C_at(100.0) + a * 24.0 + Yf5 * 4.0
# Rev 6: head lowered along the grip axis and slid inward toward the bridge
Pf_ = C_at(100.0) + a * G["H_HEAD"] + Yf * G["HEAD_FWD"]
Pf = Vector((G["FACE_X"], Pf_.y, Pf_.z))
Qg = Matrix((o, fw, a)).transposed().to_quaternion()
Qf = Matrix((Xf, Yf, n)).transposed().to_quaternion()
def r_head(ph): return G["R_HEAD"] + G["TAIL"] * max(0.0, -math.cos(ph)) ** 2
def head_frame(u):
    q = Qg.slerp(Qf, sstep(u)); M = q.to_matrix()
    P0 = C_at(G["H0"]); P1 = Pf - n * G["ROLL"]; L = (P1 - P0).length
    T0 = a * L; T1 = n * L
    h00 = 2 * u**3 - 3 * u**2 + 1; h10 = u**3 - 2 * u**2 + u; h01 = -2 * u**3 + 3 * u**2; h11 = u**3 - u**2
    c = P0 * h00 + T0 * h10 + P1 * h01 + T1 * h11
    return c, M.col[0], M.col[1]
def head_pt(u, th):
    c, X, Y = head_frame(u)
    s0 = G["SFRONT"] * max(0.0, math.cos(th)) ** 2
    w = sstep((u - s0) / (1.0 - s0))
    gx, gy = sec2(G["H0"] + (100.0 - G["H0"]) * min(1.0, u / 0.85), th); r = r_head(th)
    x = (1 - w) * gx + w * r * math.sin(th); y = (1 - w) * gy + w * r * math.cos(th)
    return c + X * x + Y * y
def F(x, y, z=0.0): return Pf + Xf * x + Yf * y + n * z
# ---------------- Blender scene helpers ----------------
def srgb(hx):
    hx = hx.lstrip("#"); c = [int(hx[i:i+2], 16) / 255 for i in (0, 2, 4)]
    return tuple((v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4) for v in c) + (1.0,)
M = {}
def mat(name, color, metal=0.0, rough=0.5, aniso=0.0, coat=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = srgb(color) if isinstance(color, str) else color
    b.inputs["Metallic"].default_value = metal; b.inputs["Roughness"].default_value = rough
    if aniso: b.inputs["Anisotropic"].default_value = aniso
    if coat: b.inputs["Coat Weight"].default_value = coat; b.inputs["Coat Roughness"].default_value = 0.25
    M[name] = m; return m
def make_mats():
    mat("body", "#1a1b1f", 0.0, 0.48, coat=0.15)
    mat("bridge", "#3d4148", 0.7, 0.36)
    mat("titanium", (0.62, 0.60, 0.56, 1), 1.0, 0.26)
    mat("seam", "#050506", 0.0, 0.8)
    mat("plat", (0.78, 0.78, 0.80, 1), 1.0, 0.2, aniso=0.6)
    mat("nickel", (0.60, 0.56, 0.50, 1), 1.0, 0.3, aniso=0.3)
    mat("wdark", "#2a2c32", 0.0, 0.42, coat=0.2)
    mat("rim", "#202226", 0.2, 0.32)
    mat("gold", "#D9A436", 0.0, 0.33, coat=0.4)
    mat("green", "#3D9B5C", 0.0, 0.33, coat=0.4)
    mat("blue", "#2B6CE0", 0.0, 0.33, coat=0.4)
    mat("purple", "#7B3FE4", 0.0, 0.33, coat=0.4)
    mat("pearl", "#eeede8", 0.0, 0.3)
    mat("stick", "#24262b", 0.0, 0.5, coat=0.15)
    mat("skirt", "#62676f", 0.2, 0.4, coat=0.3)
    mat("hexbtn", "#141518", 0.0, 0.55)
    mat("gloss", "#0a0b0d", 0.0, 0.08, coat=1.0)
    mat("floor", "#d3d5d8", 0.0, 0.88)
    mat("bumpmat", (0.86, 0.86, 0.88, 1), 1.0, 0.3, aniso=0.4)
RIGHT = []
def mesh_obj(name, verts, faces, m, smooth=True, recalc=True, sharp=None):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in verts], [], faces); me.update()
    ob = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(ob)
    me.materials.append(m)
    if recalc:
        bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = smooth
    if sharp is not None: me.set_sharp_from_angle(angle=rad(sharp))
    RIGHT.append(ob); return ob
def bevel(ob, w, seg=3):
    b = ob.modifiers.new("bev", "BEVEL"); b.width = w; b.segments = seg; b.limit_method = "ANGLE"; b.angle_limit = rad(40); return ob
def loft(name, stations, m, start_pt=None, end_pt=None):
    nn = len(stations[0]); verts = []; faces = []
    for s in stations: verts += list(s)
    for i in range(len(stations) - 1):
        for j in range(nn):
            k = (j + 1) % nn; faces.append([i*nn + j, i*nn + k, (i+1)*nn + k, (i+1)*nn + j])
    last = (len(stations) - 1) * nn
    if start_pt is not None:
        c = len(verts); verts.append(start_pt); faces += [[c, (j+1) % nn, j] for j in range(nn)]
    else: faces.append(list(range(nn - 1, -1, -1)))
    if end_pt is not None:
        c = len(verts); verts.append(end_pt); faces += [[c, last + j, last + (j+1) % nn] for j in range(nn)]
    else: faces.append([last + j for j in range(nn)])
    return mesh_obj(name, verts, faces, m)
NA = 112
TH = [2 * math.pi * i / NA for i in range(NA)]
# ---------------- grip + seamless head body ----------------
def build_body():
    st = []
    hs = [0.05, 0.25, 0.6, 1.1, 1.7, 2.6, 3.6, 4.8, 6.2, 7.0] + [8.0 + 1.0 * i for i in range(93)]
    hs = sorted(set([h for h in hs if h <= G["H0"]] + [G["H0"]]))
    for h in hs: st.append([grip_pt(h, t) for t in TH])
    for k in range(1, 41): st.append([head_pt(k / 40.0, t) for t in TH])
    R = G["ROLL"]
    for k in range(1, 8):
        al = rad(90.0 * k / 7)
        row = []
        for t in TH:
            r = r_head(t); s = (r - R * (1 - math.cos(al))) / r
            row.append(F(s * r * math.sin(t), s * r * math.cos(t), -R + R * math.sin(al)))
        st.append(row)
    for j in range(1, 7):
        row = []
        for t in TH:
            r = r_head(t); s = (r - R) / r * (1 - j / 7.0)
            row.append(F(s * r * math.sin(t), s * r * math.cos(t), 0.0))
        st.append(row)
    cx, cy = cl(0.0)
    global BODY
    body = loft("grip_head_body", st, M["body"], start_pt=gw(cx, cy, 0.0), end_pt=F(0, 0, 0)); BODY = body
    if os.environ.get("R7_NOBORE"): return body
    # stick bore: labyrinth groove + gimbal pocket cut into the face (r = BORE_R, depth to BORE_Z)
    segc = 96; vs = []; fc = []
    for z in (BORE_Z, 6.0):
        for i in range(segc): vs.append(F(BORE_R * math.cos(2*math.pi*i/segc), BORE_R * math.sin(2*math.pi*i/segc), z))
    vs.append(F(0, 0, BORE_Z)); vs.append(F(0, 0, 6.0)); cb_, ct_ = 2 * segc, 2 * segc + 1
    for i in range(segc):
        k = (i + 1) % segc; fc.append([i, k, segc + k, segc + i]); fc.append([cb_, k, i]); fc.append([ct_, segc + i, segc + k])
    cme = bpy.data.meshes.new("bore_cutter"); cme.from_pydata([tuple(v) for v in vs], [], fc); cme.update()
    bm = bmesh.new(); bm.from_mesh(cme); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(cme); bm.free()
    cme.materials.append(M["seam"])
    cut = bpy.data.objects.new("bore_cutter", cme); bpy.context.collection.objects.link(cut); cut.hide_render = True; cut.display_type = "WIRE"
    md = body.modifiers.new("bore", "BOOLEAN"); md.operation = "DIFFERENCE"; md.object = cut; md.solver = "EXACT"; md.material_mode = "TRANSFER"
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get()
    baked = bpy.data.meshes.new_from_object(body.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg)
    body.modifiers.clear(); body.data = baked
    bpy.context.collection.objects.unlink(cut)
    BODY = body
    return body
# ---------------- contoured pads on any surface ----------------
def pad(name, surf, u0, u1, v0, v1, H, m, nu=40, nv=40, sink=0.7, edge=0.28, pexp=5.0):
    verts = []; faces = []
    for i in range(nu + 1):
        for j in range(nv + 1):
            xi = -1 + 2 * i / nu; eta = -1 + 2 * j / nv
            d = (abs(xi) ** pexp + abs(eta) ** pexp) ** (1 / pexp)
            t = min(1.0, max(0.0, (d - (1 - edge)) / edge))
            off = -sink + (H + sink) * (math.cos(t * math.pi / 2) ** 0.45)
            u = u0 + (u1 - u0) * i / nu; v = v0 + (v1 - v0) * j / nv
            Pp, Nn = surf(u, v); verts.append(Pp + Nn * off)
    W = nv + 1
    for i in range(nu):
        for j in range(nv): faces.append([i*W + j, i*W + j + 1, (i+1)*W + j + 1, (i+1)*W + j])
    ob = mesh_obj(name, verts, faces, m, recalc=False)
    me = ob.data; pc = me.polygons[(nu // 2) * nv + nv // 2]
    Pc, Nc = surf((u0 + u1) / 2, (v0 + v1) / 2)
    if pc.normal.dot(Nc) < 0:
        for p in me.polygons: p.flip()
    return ob
def surf_grip(h, thd):
    t = rad(thd); e = 0.05
    p = grip_pt(h, t)
    du = grip_pt(h + e, t) - grip_pt(h - e, t); dv = grip_pt(h, t + e * 0.02) - grip_pt(h, t - e * 0.02)
    N = du.cross(dv).normalized()
    if N.dot(p - C_at(h)) < 0: N = -N
    return p, N
def surf_head(u, thd):
    t = rad(thd); e = 0.002
    p = head_pt(u, t)
    du = head_pt(min(1, u + e), t) - head_pt(max(0, u - e), t); dv = head_pt(u, t + 0.002) - head_pt(u, t - 0.002)
    N = du.cross(dv).normalized()
    c, _, _ = head_frame(u)
    if N.dot(p - c) < 0: N = -N
    return p, N
STAGGER = {}
def to_local(p):
    q = p - B; h = q.dot(a); cx, cy = cl(h); return (q.dot(o) - cx, q.dot(fw) - cy, h)
def surf_front(h, lx=0.0):
    from mathutils.bvhtree import BVHTree
    global _BVH
    if "_BVH" not in globals() or _BVH is None:
        bpy.context.view_layer.update(); _BVH = BVHTree.FromObject(BODY, bpy.context.evaluated_depsgraph_get())
    cx, cy = cl(h); org = gw(cx + lx, cy + 60.0, h)
    hit = _BVH.ray_cast(org, -fw, 200.0)
    return 60.0 - hit[3] if hit[0] is not None else rf(h)
def block(name, hc, hh, ww, ly_in, ly_out, m, fil=1.3, pe=4.0, ns=10):
    cx, cy = cl(hc); st = []
    lys = [ly_in] + [ly_out - fil + fil * math.sin(math.pi / 2 * k / ns) for k in range(ns + 1)]
    for ly in lys:
        d = fil - math.sqrt(max(0.0, fil * fil - max(0.0, ly - (ly_out - fil)) ** 2))
        row = []
        for t in range(64):
            q = 2 * math.pi * t / 64; c, s_ = math.cos(q), math.sin(q)
            ex = math.copysign(abs(c) ** (2 / pe), c); ez = math.copysign(abs(s_) ** (2 / pe), s_)
            row.append(gw(cx + (ww - d) * ex, cy + ly, hc + (hh - d) * ez))
        st.append(row)
    return loft(name, st, m, end_pt=gw(cx, cy + ly_out, hc))
def build_forward_controls():
    global _BVH
    _BVH = None
    cnt = {"trigger": 0, "bumper": 0, "frontstrap": 0}
    # 3 scalloped frontstrap finger buttons (middle / ring / pinky) in the finger grooves
    for k, h in enumerate(G["FS_H"]):
        pad("fs_bezel_%d" % k, surf_grip, h - 7.4, h + 7.4, -46, 46, 0.35, M["seam"])
        pad("fs_btn_%d" % k, surf_grip, h - 6.2, h + 6.2, -40, 40, 1.8, M["nickel"]); cnt["frontstrap"] += 1
    # stair-stepped dual bumpers, one above the other: top bumper furthest in, second bumper mid-depth
    BUMP = [("bumper_1_top", float(os.environ.get("R7_B1_H", "96.8")), 2.9, 6.8, float(os.environ.get("R7_B1_P", "2.4"))),
            ("bumper_2_mid", float(os.environ.get("R7_B2_H", "88.2")), 2.9, 7.4, float(os.environ.get("R7_B2_P", "6.6")))]
    for nm, hc, hh, ww, proud in BUMP:
        S = max(surf_front(hc + dz, lx) for dz in (-hh, 0.0, hh) for lx in (-ww * 0.8, 0.0, ww * 0.8))
        S0 = min(surf_front(hc + dz, lx) for dz in (-hh, 0.0, hh) for lx in (-ww * 0.8, 0.0, ww * 0.8))
        front = max(surf_front(hc) + proud, S + 1.2)
        block(nm + "_bezel", hc, hh + 0.6, ww + 0.6, S0 - 4.0, S + 0.3, M["seam"], fil=0.4, ns=4)
        block(nm, hc, hh, ww, S0 - 3.0, front, M["bumpmat"], fil=1.4)
        STAGGER[nm] = {"h_center_mm": hc, "h_range_mm": [round(hc - hh, 2), round(hc + hh, 2)], "width_mm": round(2 * ww, 2),
                       "grip_front_surface_ly_mm": round(surf_front(hc), 3), "front_face_ly_from_grip_axis_mm": round(front, 3), "proud_of_grip_mm": proud}
        cnt["bumper"] += 1
    # curved pistol trigger, lowest of the index trio, at the natural index home spot
    cp = [(83.0, -6.0), (80.4, -2.2), (79.0, 3.2), (76.2, 6.8), (73.0, 8.8), (69.6, 9.3), (66.8, 8.4), (65.0, 6.8), (64.0, 5.8)]
    def cr(p0, p1, p2, p3, t):
        return tuple(0.5 * ((2*p1[i]) + (-p0[i] + p2[i]) * t + (2*p0[i] - 5*p1[i] + 4*p2[i] - p3[i]) * t*t + (-p0[i] + 3*p1[i] - 3*p2[i] + p3[i]) * t**3) for i in range(2))
    pts = []
    for s in range(1, len(cp) - 2):
        for k in range(14):
            pts.append(cr(cp[s-1], cp[s], cp[s+1], cp[s+2], k / 14.0))
    pts.append(cp[-2])
    spine = []
    for h, off in pts:
        cx, cy = cl(h); spine.append(gw(cx, cy + surf_front(h) + off, h))
    st = []; N = len(spine)
    for i, pnt in enumerate(spine):
        tg = (spine[min(N-1, i+1)] - spine[max(0, i-1)]).normalized()
        lat = (o - tg * o.dot(tg)).normalized(); nrm = tg.cross(lat).normalized()
        u = i / (N - 1)
        k = 1.0 if u < 0.86 else max(0.08, math.sqrt(max(0.0, 1 - ((u - 0.86) / 0.14) ** 2)))
        hwT = (6.0 - 0.8 * u) * (0.55 + 0.45 * k); htT = (3.2 - 0.7 * u) * k
        row = []
        for t in range(48):
            q = 2 * math.pi * t / 48; c, s_ = math.cos(q), math.sin(q)
            ex = math.copysign(abs(c) ** (2 / 2.8), c); ey = math.copysign(abs(s_) ** (2 / 2.8), s_)
            row.append(pnt + lat * (hwT * ex) + nrm * (htT * ey))
        st.append(row)
    trg = loft("trigger", st, M["plat"]); cnt["trigger"] += 1
    vl = [to_local(v) for row in st for v in row]
    best = max(vl, key=lambda q: q[1])
    vis = [q for q in vl if q[1] > surf_front(q[2]) + 0.2]
    STAGGER["trigger"] = {"front_face_ly_from_grip_axis_mm": round(best[1], 3), "front_point_h_mm": round(best[2], 2),
                          "grip_front_surface_ly_at_front_point_mm": round(surf_front(best[2]), 3), "proud_of_grip_mm": round(best[1] - surf_front(best[2]), 3),
                          "visible_blade_h_range_mm": [round(min(q[2] for q in vis), 2), round(max(q[2] for q in vis), 2)], "width_mm": 12.0, "thickness_mm": 6.4}
    return cnt
# ---------------- thumb head: 8-wedge ring, stick, utility buttons ----------------
def lathe(name, prof, m, cx=0.0, cy=0.0, seg=128, sharp=None):
    st = []
    for (r, z) in prof:
        st.append([F(cx + r * math.cos(2*math.pi*i/seg), cy + r * math.sin(2*math.pi*i/seg), z) for i in range(seg)])
    nn = seg; verts = []; faces = []
    for s in st: verts += s
    L = len(st)
    for i in range(L):
        i2 = (i + 1) % L
        for j in range(nn):
            k = (j + 1) % nn; faces.append([i*nn + j, i*nn + k, i2*nn + k, i2*nn + j])
    return mesh_obj(name, verts, faces, m, sharp=sharp)
def dish(r): return 2.0 - 0.8 * math.sin(math.pi * (r - G["RING_IN"]) / (G["RING_OUT"] - G["RING_IN"]))
# ---- Rev 6: raised + gently curved inner-side and 12 o'clock wedges (right side; left is mirrored) ----
# wedge j sits at angle 90 - 45 j: j0 = 12 o'clock gold, j6 = 9 o'clock inner purple, j7 = upper-inner dark, j5 = lower-inner dark
RAISE_C = {0: 1.4, 7: 1.8, 6: 2.2, 5: 1.8}
def raise_cont(aa):
    aa = aa % 360.0
    vals = sorted(((90 - 45 * j) % 360, RAISE_C.get(j, 0.0)) for j in range(8))
    for i in range(8):
        c0, v0 = vals[i]; c1, v1 = vals[(i + 1) % 8]
        if i == 7: c1 += 360
        if c0 <= aa <= c1: return v0 + (v1 - v0) * sstep((aa - c0) / (c1 - c0))
    return 0.0
def ramp(r): return 0.55 + 0.45 * sstep((r - G["RING_IN"]) / 7.5)
def wz(j, r, aa): return dish(r) + (raise_cont(aa) * ramp(r) if j in RAISE_C else 0.0)
def wedge(name, j, a_lo, a_hi, m):
    RI, RO = G["RING_IN"], G["RING_OUT"]; hg = G["SEAM"] / 2
    NR, NAw = 18, 16; T = []; Bt = []; verts = []
    for i in range(NR + 1):
        r = RI + (RO - RI) * i / NR; rt = []; rbm = []
        for k in range(NAw + 1):
            aa = a_lo + (a_hi - a_lo) * k / NAw
            if k == 0: aa += math.degrees(math.asin(hg / r))
            if k == NAw: aa -= math.degrees(math.asin(hg / r))
            x, y = r * math.cos(rad(aa)), r * math.sin(rad(aa))
            verts.append(F(x, y, wz(j, r, aa))); rt.append(len(verts) - 1)
            verts.append(F(x, y, -1.5)); rbm.append(len(verts) - 1)
        T.append(rt); Bt.append(rbm)
    fc = []
    for i in range(NR):
        for k in range(NAw):
            fc.append([T[i][k], T[i+1][k], T[i+1][k+1], T[i][k+1]]); fc.append([Bt[i][k+1], Bt[i+1][k+1], Bt[i+1][k], Bt[i][k]])
        fc.append([T[i][0], Bt[i][0], Bt[i+1][0], T[i+1][0]]); fc.append([T[i+1][NAw], Bt[i+1][NAw], Bt[i][NAw], T[i][NAw]])
    for k in range(NAw):
        fc.append([T[0][k+1], Bt[0][k+1], Bt[0][k], T[0][k]]); fc.append([T[NR][k], Bt[NR][k], Bt[NR][k+1], T[NR][k+1]])
    ob = mesh_obj(name, verts, fc, m, sharp=40); bevel(ob, 0.3, 2); return ob
def prism(name, pts2, z0, z1, m, bw=0.35):
    nn = len(pts2)
    verts = [F(x, y, z0) for x, y in pts2] + [F(x, y, z1) for x, y in pts2]
    faces = [list(range(nn - 1, -1, -1)), list(range(nn, 2 * nn))] + [[i, (i+1) % nn, nn + (i+1) % nn, nn + i] for i in range(nn)]
    ob = mesh_obj(name, verts, faces, m, sharp=40); bevel(ob, bw, 3); return ob
def lathe2(name, prof, m, seg=144, sharp=None):
    # prof entries (r, z, flag): flag "h" = soft-hex radius, "z" = add angle-dependent rim raise
    st = []
    for (r, z, fl) in prof:
        row = []
        for i in range(seg):
            ph = 360.0 * i / seg; rr = r; zz = z
            if fl == "h": rr = r * hexmod(ph)
            if fl == "z": zz = z + raise_cont(ph)
            row.append(F(rr * math.cos(rad(ph)), rr * math.sin(rad(ph)), zz))
        st.append(row)
    nn = seg; verts = []; faces = []
    for srow in st: verts += srow
    L = len(st)
    for i in range(L):
        i2 = (i + 1) % L
        for j in range(nn):
            k = (j + 1) % nn; faces.append([i*nn + j, i*nn + k, i2*nn + k, i2*nn + j])
    return mesh_obj(name, verts, faces, m, sharp=sharp)
# ---- Rev 6: Tiered Tree-Skirt Rigid-Z thumbstick (non-clickable) ----
ZP = -5.0          # gimbal pivot height below the face plane
SK_RI, SK_RO = 11.0, 12.2   # skirt underside / top sphere radii about the pivot
SK_EDGE = 72.0     # skirt edge angle from stick axis (deg)
GAP = 0.6          # axial crash-stop gap (skirt underside to stop ring)
SEAT_R = SK_RI - GAP
STEM_R = 5.5
TIERS = [(9.2, 7.6, 9.0), (8.1, 9.0, 10.3), (7.0, 10.3, 11.5), (5.9, 11.5, 12.6), (4.8, 12.6, 13.6)]
BORE_R = 13.1; BORE_Z = -7.5
COLLAR = [(BORE_R, BORE_Z), (BORE_R, 0.7), (BORE_R + 0.4, 1.3), (16.4, 1.3), (16.9, 0.9), (16.9, BORE_Z)]
def hexmod(ph): return 1.0 - 0.04 * (1 + math.cos(rad(6 * ph))) / 2
def sph(R, al): return (R * math.sin(rad(al)), ZP + R * math.cos(rad(al)))
def stick_profile():
    a_in = math.degrees(math.asin(STEM_R / SK_RI)); a_out = math.degrees(math.asin(STEM_R / SK_RO))
    p = [(0.01, -4.5, ""), (STEM_R, -4.5, "")]
    p += [(sph(SK_RI, a_in)[0], sph(SK_RI, a_in)[1], "")]
    for k in range(1, 19):
        al = a_in + (SK_EDGE - a_in) * k / 18; q = sph(SK_RI, al); p.append((q[0], q[1], ""))
    # rounded skirt lip (half round between the two spheres)
    rm = (SK_RI + SK_RO) / 2; rl = (SK_RO - SK_RI) / 2
    for k in range(1, 8):
        t = math.pi * k / 8; R_ = rm - rl * math.cos(t); al = SK_EDGE + math.degrees(rl * math.sin(t) / rm)
        q = sph(R_, al); p.append((q[0], q[1], ""))
    for k in range(0, 17):
        al = SK_EDGE - (SK_EDGE - a_out) * k / 16; q = sph(SK_RO, al); p.append((q[0], q[1], ""))
    zb = TIERS[0][1]
    p += [(STEM_R, zb - 0.9, ""), (STEM_R + 0.4, zb - 0.15, ""), (STEM_R + 1.2, zb, "")]
    for i, (Rt, z0, z1) in enumerate(TIERS):
        # smooth conical rib: rounded nose, gentle taper up the tier, soft tuck into the next tier
        p += [(Rt - 0.45, z0, "h"), (Rt - 0.12, z0 + 0.1, "h"), (Rt, z0 + 0.32, "h"), (Rt - 0.12, z1 - 0.38, "h")]
        if i < len(TIERS) - 1:
            p += [(Rt - 0.3, z1 - 0.12, "h"), (Rt - 0.5, z1, "h")]
    Rt = TIERS[-1][0]; zt = TIERS[-1][2]
    # soft rounded crown with a gentle micro-concave center (never pointy)
    p += [(Rt - 0.25, zt - 0.2, "h"), (Rt - 0.8, zt + 0.05, "h"), (Rt - 1.6, zt + 0.12, "h"), (2.6, zt - 0.02, ""), (1.2, zt - 0.14, ""), (0.01, zt - 0.18, "")]
    return p
def seat_profile():
    p = []
    for k in range(0, 13):
        al = 66 + 34 * k / 12; q = sph(SEAT_R, al); p.append((q[0], q[1], ""))
    q = sph(SEAT_R, 100); p += [(q[0], BORE_Z + 0.05, ""), (7.6, BORE_Z + 0.05, "")]
    q = sph(SEAT_R - 1.2, 66); p.append((q[0], q[1], ""))
    return p
def want(nm): return nm not in os.environ.get("R7_SKIP", "").split(",")
def build_head_controls():
    cnt = {"wedge": 0, "utility": 0, "stick": 0}
    RIM = G["RING_OUT"] + 0.4
    top = dish(G["RING_OUT"]) + G["RIM_H"]
    if want("rim"): lathe2("ring_rim", [(RIM, -1.5, ""), (RIM, top - 0.7, "z"), (RIM + 0.4, top - 0.1, "z"), (RIM + 1.0, top, "z"), (RIM + 1.7, top - 0.05, "z"), (RIM + 2.4, top - 0.6, "z"), (RIM + 2.9, top - 1.8, ""), (RIM + 3.0, -1.5, "")], M["rim"])
    if want("floor"): lathe2("ring_floor", [(G["RING_IN"] - 0.6, -1.4, ""), (RIM + 0.1, -1.4, ""), (RIM + 0.1, 0.9, ""), (G["RING_IN"] - 0.6, 0.9, "")], M["seam"])
    cols = {0: "gold", 2: "green", 4: "blue", 6: "purple"}
    for j in range(8):
        ac = 90.0 - 45.0 * j
        m = M[cols[j]] if j in cols else M["wdark"]
        if want("wedge"): wedge("wedge_%d" % j, j, ac - 22.5, ac + 22.5, m); cnt["wedge"] += 1
        if j in cols:
            rc = 23.0; gx, gy = rc * math.cos(rad(ac)), rc * math.sin(rad(ac)); zc = wz(j, rc, ac); z0, z1 = zc - 0.3, zc + 0.55
            if j == 0: prism("icon_hex", [(gx + 3.8 * math.cos(rad(60*k)), gy + 3.8 * math.sin(rad(60*k))) for k in range(6)], z0, z1, M["pearl"], 0.2)
            if j == 2: prism("icon_diamond", [(gx + 4.3 * math.cos(rad(90*k)), gy + 4.3 * math.sin(rad(90*k))) for k in range(4)], z0, z1, M["pearl"], 0.2)
            if j == 4: prism("icon_bar", [(gx - 1.15, gy - 3.8), (gx + 1.15, gy - 3.8), (gx + 1.15, gy + 3.8), (gx - 1.15, gy + 3.8)], z0, z1, M["pearl"], 0.2)
            if j == 6: prism("icon_circle", [(gx + 3.1 * math.cos(2*math.pi*k/40), gy + 3.1 * math.sin(2*math.pi*k/40)) for k in range(40)], z0, z1, M["pearl"], 0.2)
    if want("collar"): lathe2("stop_collar", [(r_, z_, "") for (r_, z_) in COLLAR], M["titanium"])
    if want("seat"): lathe2("crash_stop_seat", seat_profile(), M["titanium"])
    if want("stick"):
        sp = stick_profile(); nsk = 3 + 18 + 7 + 17
        lathe2("f16_christmas_tree_stick", sp[:3] + [(STEM_R, sp[3][1], "")] + [(STEM_R, sp[nsk - 1][1], "")] + sp[nsk:], M["stick"]); cnt["stick"] += 1
        sk = sp[3:nsk]
        lathe2("tree_skirt_collar", sk + [(STEM_R - 0.3, sk[-1][1], ""), (STEM_R - 0.3, sk[0][1], "")], M["skirt"])
    for k, dx in enumerate((-8.5, 8.5)):
        rr = 7.5 / math.sqrt(3)
        hx = [(dx + rr * math.cos(rad(60*q + 30)), -38.5 + rr * math.sin(rad(60*q + 30))) for q in range(6)]
        rr2 = rr + 0.9
        prism("util_bezel_%d" % k, [(dx + rr2 * math.cos(rad(60*q + 30)), -38.5 + rr2 * math.sin(rad(60*q + 30))) for q in range(6)], -0.6, 0.25, M["seam"], 0.15)
        prism("util_btn_%d" % k, hx, -0.5, 1.7, M["hexbtn"], 0.45); cnt["utility"] += 1
    return cnt
# ---------------- robust high-clearance center bridge ----------------
def bridge_section(x, xe, scale=1.0):
    cy = C_at(G["BRIDGE_H"]).y + G["BR_FWD"] + G["BR_BOW"] * (1 - (x / xe) ** 2) ** 2; cz = C_at(G["BRIDGE_H"]).z + G["ARCH"] * (1 - (x / xe) ** 2)
    fl = 1.0 + 0.30 * (abs(x) / xe) ** 5
    hy, hz = G["BRIDGE_D"] / 2 * fl * scale, G["BRIDGE_T"] / 2 * fl * scale
    row = []
    for t in range(72):
        q = 2 * math.pi * t / 72; c, s = math.cos(q), math.sin(q)
        row.append(Vector((x, cy + hy * math.copysign(abs(c) ** (2 / 3.2), c), cz + hz * math.copysign(abs(s) ** (2 / 3.2), s))))
    return row
def build_bridge():
    xe = C_at(G["BRIDGE_H"]).x
    st = [bridge_section(-xe + 2 * xe * i / 80, xe) for i in range(81)]
    b = mesh_obj("center_bridge_tmp", [], [], M["bridge"]); RIGHT.remove(b); bpy.data.objects.remove(b)
    br = loft("center_bridge", st, M["bridge"]); RIGHT.remove(br)
    xr = xe - 22.0
    rails = []
    for sx in (1, -1):
        x = sx * xr
        r = loft("morph_rail_%d" % sx, [bridge_section(x - 0.9, xe, 1.035), bridge_section(x + 0.9, xe, 1.035)], M["titanium"]); RIGHT.remove(r)
        sm = loft("morph_seam_%d" % sx, [bridge_section(x + sx * 1.6 - 0.35, xe, 1.006), bridge_section(x + sx * 1.6 + 0.35, xe, 1.006)], M["seam"]); RIGHT.remove(sm)
    # rear center module bay cover (player side)
    cy = C_at(G["BRIDGE_H"]).y + G["BR_FWD"] + G["BR_BOW"] - G["BRIDGE_D"] / 2; cz = C_at(G["BRIDGE_H"]).z + G["ARCH"]
    pts = []
    for t in range(48):
        q = 2 * math.pi * t / 48; c, s = math.cos(q), math.sin(q)
        pts.append((15 * math.copysign(abs(c) ** 0.4, c), 5.2 * math.copysign(abs(s) ** 0.4, s)))
    verts = [Vector((x, cy + 0.6, cz + z)) for x, z in pts] + [Vector((x, cy - 0.45, cz + z)) for x, z in pts]
    nn = len(pts); faces = [list(range(nn)), list(range(2*nn - 1, nn - 1, -1))] + [[i, nn + i, nn + (i+1) % nn, (i+1) % nn] for i in range(nn)]
    bay = mesh_obj("module_bay", verts, faces, M["gloss"], sharp=40); RIGHT.remove(bay); bevel(bay, 0.3, 2)
    return xe, xr
# ---------------- mirror right side to left ----------------
def mirror_right():
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get()
    for ob in list(RIGHT):
        ev = ob.evaluated_get(dg); me = ev.to_mesh(); mw = ob.matrix_world
        verts = [(mw @ v.co) for v in me.vertices]; verts = [(-p.x, p.y, p.z) for p in verts]
        faces = [list(reversed(p.vertices)) for p in me.polygons]; sm = [p.use_smooth for p in me.polygons]
        mats = [(mm.original if mm is not None else None) for mm in me.materials]; midx = [p.material_index for p in me.polygons]
        sharp = None
        ev.to_mesh_clear()
        m2 = bpy.data.meshes.new(ob.name + "_L"); m2.from_pydata(verts, [], faces); m2.update()
        for mm in mats: m2.materials.append(mm)
        for p, s_, i in zip(m2.polygons, sm, midx): p.use_smooth = s_; p.material_index = i
        if any(md.type == "BEVEL" for md in ob.modifiers) or ob.data.attributes.get("sharp_edge") is not None: m2.set_sharp_from_angle(angle=rad(40))
        o2 = bpy.data.objects.new(ob.name + "_L", m2); bpy.context.collection.objects.link(o2)
# ---------------- scene ----------------
def setup():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene; sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = SAMPLES
    sc.cycles.use_denoising = True; sc.cycles.denoiser = "OPENIMAGEDENOISE"
    sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"
    w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (0.62, 0.64, 0.67, 1); w.node_tree.nodes["Background"].inputs[1].default_value = 0.55
    make_mats(); return sc
def lights(target):
    def area(name, loc, e, size):
        bpy.ops.object.light_add(type="AREA", location=loc); L = bpy.context.object; L.data.energy = e; L.data.size = size
        L.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    area("key", (-320, -380, 480), 2.4e6, 360); area("fill", (420, -260, 200), 1.0e6, 420)
    area("rim", (120, 420, 330), 1.9e6, 300); area("top", (0, 0, 560), 1.3e6, 480); area("kick", (-380, 260, 120), 0.8e6, 260)
def camera(loc, target, lens):
    bpy.ops.object.camera_add(location=loc); c = bpy.context.object
    c.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); c.data.lens = lens; c.data.clip_end = 50000
    bpy.context.scene.camera = c
def build_all():
    global RIGHT
    RIGHT = []
    build_body(); cf = build_forward_controls(); ch = build_head_controls()
    mirror_right(); xe, xr = build_bridge()
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get()
    mn = Vector((1e9, 1e9, 1e9)); mx = -mn.copy()
    for ob in bpy.data.objects:
        if ob.type != "MESH" or ob.hide_render: continue
        ev = ob.evaluated_get(dg); me = ev.to_mesh()
        for v in me.vertices:
            p = ob.matrix_world @ v.co; mn = Vector(map(min, mn, p)); mx = Vector(map(max, mx, p))
        ev.to_mesh_clear()
    return cf, ch, xe, xr, mn, mx
def clearance_report():
    # 2D section through the stick axis in the tilt plane (r, z), face frame; rotate about the gimbal pivot (0, ZP)
    def rot(pt, th):
        x, y = pt[0], pt[1] - ZP; c, s_ = math.cos(rad(th)), math.sin(rad(th))
        return (x * c + y * s_, -x * s_ + y * c + ZP)
    def dseg(p, a_, b_):
        ax, az = a_; bx, bz = b_; px, pz = p; vx, vz = bx - ax, bz - az
        t = max(0.0, min(1.0, ((px - ax) * vx + (pz - az) * vz) / (vx * vx + vz * vz)))
        return math.hypot(px - (ax + t * vx), pz - (az + t * vz))
    def dpoly(p, poly, closed=False):
        n_ = len(poly); rng = range(n_) if closed else range(n_ - 1)
        return min(dseg(p, poly[i], poly[(i + 1) % n_]) for i in rng)
    prof = stick_profile()
    pts = [(r_, z_) for (r_, z_, fl) in prof]
    i_sk0 = 3; i_sk1 = 3 + 18 + 7 + 17
    skirt = pts[i_sk0:i_sk1]
    zb, zt = TIERS[0][1], TIERS[0][2]
    lower_tier = [(r_, z_) for (r_, z_) in pts if zb - 0.01 <= z_ <= zt + 0.01 and r_ > TIERS[1][0] + 0.1]
    stem = [(STEM_R, z_ / 4.0) for z_ in range(-18, int(4 * (zb - 0.9)) + 1)]
    top_in_max = dish(G["RING_IN"]) + max(RAISE_C.values()) * ramp(G["RING_IN"])
    rim17 = [(G["RING_IN"], -1.5), (G["RING_IN"], top_in_max)]
    collar = COLLAR[:5]
    seat = [(r_, z_) for (r_, z_, fl) in seat_profile()]
    out = {}
    for nm, grp in (("tree_skirt_collar", skirt), ("lower_step_tier1", lower_tier), ("stem", stem)):
        res = {}
        for th in (23.0, -23.0):
            q = [rot(p, th) for p in grp]
            res["tilt_%+d" % int(th)] = {"to_ring_inner_rim_r17p5_mm": round(min(dpoly(p, rim17) for p in q), 3),
                                          "to_stop_collar_and_groove_wall_mm": round(min(dpoly(p, collar) for p in q), 3),
                                          "to_crash_stop_seat_mm": round(min(dpoly(p, seat, True) for p in q), 3),
                                          "max_radius_from_axis_mm": round(max(p[0] for p in q), 3)}
        sweep_min = min(min(dpoly(rot(p, th / 2.0), rim17) for p in grp) for th in range(-46, 47))
        res["min_to_ring_inner_rim_over_full_0_to_23deg_sweep_mm"] = round(sweep_min, 3)
        out[nm] = res
    out["pass_skirt_and_lower_step_clear_r17p5_by_0p8mm_at_23deg"] = all(
        out[k]["tilt_+23"]["to_ring_inner_rim_r17p5_mm"] >= 0.8 and out[k]["tilt_-23"]["to_ring_inner_rim_r17p5_mm"] >= 0.8 and out[k]["min_to_ring_inner_rim_over_full_0_to_23deg_sweep_mm"] >= 0.8
        for k in ("tree_skirt_collar", "lower_step_tier1"))
    out["ring_inner_rim_top_z_max_mm"] = round(top_in_max, 3)
    out["axial_crash_stop_gap_neutral_mm"] = round(SK_RI - SEAT_R, 3)
    out["axial_crash_stop_gap_note"] = "skirt underside and stop seat are concentric spheres about the gimbal pivot, so the 0.6 mm gap holds at every tilt; seat overlap band 66 to 72 deg at neutral, near side keeps overlap at full tilt"
    return out
def bridge_face_penetration():
    xe = C_at(G["BRIDGE_H"]).x; worst = -1e9; wx = None
    for i in range(0, 161):
        x = -xe + 2 * xe * i / 160
        if x < 0: continue
        for p in bridge_section(x, xe):
            rel = p - Pf; hgt = rel.dot(n); ip = rel - n * hgt
            if ip.length < float(os.environ.get("R7_PEN_R", "32.5")) and hgt > worst: worst = hgt; wx = (round(x, 2), round(ip.length, 2))
    return round(worst, 3), wx
def measure(cf, ch, xe, xr, mn, mx):
    def circ(h):
        pts = [sec2(h, 2 * math.pi * i / 720) for i in range(720)]
        return sum(math.dist(pts[i], pts[(i+1) % 720]) for i in range(720))
    cb = C_at(G["BRIDGE_H"]); br_bot = cb.z - G["BRIDGE_T"] / 2
    grip_bottom = mn.z
    head_top = max(F((r_head(t)) * math.sin(t), (r_head(t)) * math.cos(t), 0).z for t in TH)
    top_ref = max(head_top, Pf.z + 3.1)
    gb_spacing = 2 * C_at(0.0).x; head_spacing = 2 * Pf.x
    core = [circ(h) for h in range(14, int(G["H0"]) + 1)]
    cl_ = clearance_report()
    d = {
      "rev": 7,
      "frame": "x lateral (right +), y forward away from player (+), z up; floor at overall min z",
      "grip_axis_v_cant_deg_inward_at_top": G["CANT"], "grip_forward_rake_deg": G["RAKE"], "forearm_twist_deg": G["TWIST"],
      "grip_axis_length_butt_to_head_mm": G["GRIP_L"], "grip_section_trim_factor_vs_rev5": G["TRIM"],
      "grip_mid_h52": {"depth_front_back_mm": round(rf(52) + rb(52), 2), "width_side_mm": round(2 * hw(52), 2), "circumference_mm": round(circ(52), 2)},
      "grip_palm_swell_max": {"depth_mm": round(max(rf(h) + rb(h) for h in range(20, 90)), 2), "width_mm": round(max(2 * hw(h) for h in range(20, 90)), 2)},
      "thumb_web_saddle_h96": {"depth_mm": round(rf(96) + rb(96), 2), "width_mm": round(2 * hw(96), 2), "circumference_mm": round(circ(96), 2)},
      "circumference_range_h20_to_h85_mm": [round(min(circ(h) for h in range(20, 86)), 2), round(max(circ(h) for h in range(20, 86)), 2)],
      "circumference_bare_core_h14_to_head_blend_h80_mm": [round(min(core), 2), round(max(core), 2)],
      "depth_gt_width_everywhere_bare_core_h3_to_h80": all(rf(h) + rb(h) > 2 * hw(h) for h in range(3, int(G["H0"]) + 1)),
      "palm_flange": {"type": "flared F-16 style butt lip, strongest on the palm/pinky (rear) side", "peak_h_mm": 2.2,
                      "depth_at_h2p2_mm": round(rf(2.2) + rb(2.2), 2), "width_at_h2p2_mm": round(2 * hw(2.2), 2), "circumference_at_h2p2_mm": round(circ(2.2), 2),
                      "rear_flare_mm": G["FL_R"], "side_flare_each_mm": G["FL_W"], "front_flare_mm": G["FL_F"], "pinky_neck_circumference_h16_mm": round(circ(16), 2)},
      "head_blend": {"starts_at_grip_h_mm": G["H0"], "front_delay_fraction": G["SFRONT"], "note": "no stalk: grip swells continuously into the angled thumb crown; the front stays slim so the head lip overhangs the index trio"},
      "head": {"outline_width_mm": 2 * G["R_HEAD"], "outline_length_mm": 2 * G["R_HEAD"] + G["TAIL"], "flat_face_radius_mm": G["R_HEAD"] - G["ROLL"], "edge_roll_radius_mm": G["ROLL"], "face_inward_tilt_deg": G["FACE_IN"], "face_player_pitch_deg": G["FACE_BACK"], "flare_height_mm": G["H_HEAD"]},
      "thumb_face_center_xyz_mm": [round(v, 2) for v in Pf],
      "ring": {"inner_r_mm": G["RING_IN"], "outer_r_mm": G["RING_OUT"], "seam_mm": G["SEAM"], "rim_raise_mm": G["RIM_H"], "rim_outer_r_mm": round(G["RING_OUT"] + 0.4 + 3.0, 2), "wedges_per_side": ch["wedge"],
               "raised_wedges_peak_raise_mm": {"12_oclock_gold": RAISE_C[0], "upper_inner_dark": RAISE_C[7], "9_oclock_inner_purple": RAISE_C[6], "lower_inner_dark": RAISE_C[5]},
               "raise_curve": "raise x (0.55 at inner edge rising smoothly to 1.0 by r = 25 mm), on top of the concave dish; outer rim follows the raise so it stays proud by 1.1 mm"},
      "thumbstick": {"type": "F-16 Christmas-tree 5-tier conical ribbed Rigid-Z with dust skirt and axial crash-stop (non-clickable)", "stem_dia_mm": 2 * STEM_R, "rev5_stem_dia_mm": 8.4,
                     "tiers_dia_and_z_mm": [[round(2 * t[0], 2), t[1], t[2]] for t in TIERS], "tier_count": len(TIERS), "rib_six_lobe_flat_to_corner_ratio": 0.96,
                     "crown": "soft rounded edge with 0.18 mm micro-concave center, top at z = %.2f mm above face, crown dia %.1f mm" % (TIERS[-1][2] + 0.12, 2 * TIERS[-1][0]),
                     "tree_skirt_outer_dia_mm": round(2 * SK_RO * math.sin(rad(SK_EDGE)) + 1.2, 2), "tree_skirt_thickness_mm": round(SK_RO - SK_RI, 2),
                     "gimbal_pivot_below_face_mm": -ZP, "stop_seat_sphere_r_mm": SEAT_R, "groove_bore_r_mm": BORE_R, "groove_depth_mm": -BORE_Z},
      "stick_tilt_clearance_at_23deg": cl_,
      "bridge_top_height_above_face_plane_within_head_mm": bridge_face_penetration()[0],
      "utility_hex_across_flats_mm": 7.5, "utility_centers_face_xy_mm": [[-8.5, -38.5], [8.5, -38.5]],
      "thumbstick_center_spacing_mm": round(head_spacing, 2), "rev5_thumbstick_center_spacing_mm": 96.0, "grip_butt_center_spacing_mm": round(gb_spacing, 2),
      "bridge": {"depth_front_back_mm": G["BRIDGE_D"], "height_mm": G["BRIDGE_T"], "end_flare_pct": 30, "arch_rise_mm": G["ARCH"], "axis_station_mm": G["BRIDGE_H"], "span_between_grip_axes_mm": round(2 * xe, 2),
                 "morph_rail_x_mm": [round(-xr, 2), round(xr, 2)], "bottom_edge_at_ends_z_mm": round(br_bot - grip_bottom, 2), "bottom_edge_center_z_mm": round(br_bot + G["ARCH"] - grip_bottom, 2),
                 "bottom_edge_height_pct_of_grip_height_ends": round(100 * (br_bot - grip_bottom) / (top_ref - grip_bottom), 1),
                 "bottom_edge_height_pct_center": round(100 * (br_bot + G["ARCH"] - grip_bottom) / (top_ref - grip_bottom), 1)},
      "open_clearance_under_bridge_mm": {"height": round(br_bot + G["ARCH"] - grip_bottom, 2)},
      "index_trio_stair_step": dict(STAGGER, steps_mm={
          "bumper1_to_bumper2_forward_step": round(STAGGER["bumper_2_mid"]["front_face_ly_from_grip_axis_mm"] - STAGGER["bumper_1_top"]["front_face_ly_from_grip_axis_mm"], 3),
          "bumper2_to_trigger_forward_step": round(STAGGER["trigger"]["front_face_ly_from_grip_axis_mm"] - STAGGER["bumper_2_mid"]["front_face_ly_from_grip_axis_mm"], 3),
          "vertical_gap_bumper1_to_bumper2": round(STAGGER["bumper_1_top"]["h_range_mm"][0] - STAGGER["bumper_2_mid"]["h_range_mm"][1], 3),
          "vertical_gap_bumper2_to_trigger_visible_top": round(STAGGER["bumper_2_mid"]["h_range_mm"][0] - STAGGER["trigger"]["visible_blade_h_range_mm"][1], 3)}),
      "frontstrap_buttons": {"labels": ["middle", "ring", "pinky"], "h_centers_mm": G["FS_H"], "pitch_mm": 17.0, "height_mm": 12.4, "arc_deg": 80, "proud_mm": 1.8, "scallop_depth_mm": round(2.0 * G["TRIM"], 3)},
      "bridge_recess": {"forward_offset_mm": G["BR_FWD"], "center_bow_forward_mm": G["BR_BOW"]},
      "overall_bbox_mm": {"width_x": round(mx.x - mn.x, 1), "depth_y": round(mx.y - mn.y, 1), "height_z": round(mx.z - mn.z, 1)},
      "input_count": {"triggers": 2 * cf["trigger"], "bumpers": 2 * cf["bumper"], "ring_wedges": 2 * ch["wedge"], "frontstrap_buttons": 2 * cf["frontstrap"], "utility": 2 * ch["utility"],
                      "total_buttons": 2 * (cf["trigger"] + cf["bumper"] + ch["wedge"] + cf["frontstrap"] + ch["utility"]), "non_clickable_sticks": 2 * ch["stick"]},
    }
    json.dump(d, open(OUT + "rev7_controller_dims.json", "w"), indent=1)
    return d
def sweep(cam, tgt, z0):
    dx, dy = tgt[0] - cam[0], tgt[1] - cam[1]; ang = math.atan2(-dx, dy)
    prof = [(-4000.0, 0.0), (420.0, 0.0)]
    Rc = 900.0
    for k in range(1, 25):
        al = math.pi / 2 * k / 24; prof.append((420.0 + Rc * math.sin(al), Rc * (1 - math.cos(al))))
    prof.append((420.0 + Rc, 4000.0))
    verts = []; faces = []
    for (y, z) in prof:
        for x in (-4000.0, 4000.0): verts.append((x, y, z))
    for i in range(len(prof) - 1): faces.append([2*i, 2*i + 1, 2*i + 3, 2*i + 2])
    me = bpy.data.meshes.new("sweep"); me.from_pydata(verts, [], faces); me.update()
    for p in me.polygons: p.use_smooth = True
    ob = bpy.data.objects.new("sweep", me); bpy.context.collection.objects.link(ob); me.materials.append(M["floor"])
    ob.location = (tgt[0], tgt[1], z0); ob.rotation_euler = (0, 0, ang)
SHOTS = {
  "rear": ("rev7_ctrl_01_rear_thumb_hero.png", (-250, -410, 270), (0, 2, 56), 52),
  "front": ("rev7_ctrl_02_front_trigger_bumper_hero.png", (270, 420, 140), (0, 6, 58), 60),
  "side": ("rev7_ctrl_03_side_profile_ergo.png", (500, 40, 215), (22, 4, 58), 52),
  "macro": ("rev7_ctrl_04_macro_f16_stick_ring.png", None, None, 72),
}
def shot(key):
    sc = setup(); cf, ch, xe, xr, mn, mx = build_all(); d = measure(cf, ch, xe, xr, mn, mx)
    if key == "measure":
        print("PEN", bridge_face_penetration()); print("DIMS", json.dumps(d)); return
    name, loc, tgt, lens = SHOTS[key]
    if key == "macro":
        tg = Pf + n * 4.0 + Yf * (-3.0)
        dv = [float(v) for v in os.environ.get("R7_MACRO_DIR", "0.45,-1.0,0.6").split(",")]
        dist = float(os.environ.get("R7_MACRO_DIST", "250"))
        cam = tg + (Xf * dv[0] + Yf * dv[1] + n * dv[2]).normalized() * dist
        sweep(tuple(cam), tuple(tg), mn.z)
        lights(tuple(tg))
        bpy.ops.object.camera_add(location=tuple(cam)); c = bpy.context.object
        zc = (cam - tg).normalized(); yc = (Yf - zc * Yf.dot(zc)).normalized(); xc = yc.cross(zc)
        c.rotation_euler = Matrix((xc, yc, zc)).transposed().to_euler(); c.data.lens = float(os.environ.get("R7_LENS_MACRO", lens)); c.data.clip_end = 50000
        bpy.context.scene.camera = c
    elif key == "side":
        tg = C_at(float(os.environ.get("R7_SIDE_H", "70.0"))) + fw * 8.0
        dv = [float(v) for v in os.environ.get("R7_SIDE_DIR", "1.0,0.25,0.0").split(",")]
        cam = tg + (o * dv[0] + fw * dv[1] + a * dv[2]).normalized() * float(os.environ.get("R7_SIDE_DIST", "420"))
        sweep(tuple(cam), tuple(tg), mn.z); lights(tuple(tg)); camera(tuple(cam), tuple(tg), float(os.environ.get("R7_LENS_SIDE", lens)))
    else:
        sweep(loc, tgt, mn.z)
        loc = tuple(float(v) for v in os.environ.get("R7_CAM_" + key.upper(), ",".join(map(str, loc))).split(","))
        tgt = (tgt[0], tgt[1], tgt[2] + mn.z)
        lights(tgt); camera((loc[0], loc[1], loc[2] + mn.z), tgt, float(os.environ.get("R7_LENS_" + key.upper(), lens)))
    sc.render.resolution_x = RW; sc.render.resolution_y = RH; sc.render.resolution_percentage = 100
    sc.render.filepath = OUT + name.replace(".png", SUFFIX + ".png"); sc.render.image_settings.file_format = "PNG"
    bpy.ops.render.render(write_still=True)
    print("DIMS", json.dumps(d))
for k in (["rear", "front", "side", "macro"] if WHICH == "all" else WHICH.split(",")): shot(k)
