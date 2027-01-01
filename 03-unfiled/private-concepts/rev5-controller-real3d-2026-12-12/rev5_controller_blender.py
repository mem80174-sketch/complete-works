
import bpy, bmesh, math, json, os
from mathutils import Vector, Matrix
OUT = "/workspace/legal/private-concepts/rev5-controller-real3d-2026-12-12/"
SAMPLES = int(os.environ.get("R5_SAMPLES", "128"))
RW, RH = int(os.environ.get("R5_W", "1800")), int(os.environ.get("R5_H", "1100"))
WHICH = os.environ.get("R5_SCENE", "all")
SUFFIX = os.environ.get("R5_SUFFIX", "")
rad = math.radians
# ---------------- Rev 5 parameters (mm, deg) ----------------
P = dict(CANT=25.0, RAKE=19.0, TWIST=8.0, FACE_IN=20.0, FACE_BACK=14.0,
         GRIP_L=100.0, H_HEAD=24.0, HEAD_FWD=4.0, FACE_X=48.0, R_HEAD=35.0, TAIL=16.0, ROLL=4.0,
         RING_IN=17.5, RING_OUT=28.5, SEAM=1.0, RIM_H=1.1,
         BRIDGE_H=93.0, BRIDGE_D=26.0, BRIDGE_T=22.0, ARCH=3.0,
         FS_H=[62.0, 44.0, 26.0], PTR_H=75.5, PTR_TH=-45.0)
G = P
def gauss(x, m, s): return math.exp(-((x - m) / s) ** 2)
def sstep(t): t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)
# ---------------- grip cross-section (local: x outward, y forward, z = h up the axis) ----------------
def hw(h): return 13.0 + 0.9 * gauss(h, 52, 20) - 1.3 * gauss(h, 96, 8) + 0.7 * gauss(h, 10, 5)
def rb(h): return 19.0 + 1.5 * gauss(h, 52, 20) - 2.6 * gauss(h, 95, 8) + 0.8 * gauss(h, 10, 5)
def rf(h): return 17.0 - 1.5 * sum(gauss(h, c, 5) for c in G["FS_H"]) - 1.8 * gauss(h, 90, 8) + 0.6 * gauss(h, 10, 5)
def cl(h): return (-5.0 * (h / G["GRIP_L"]) ** 2, -2.5 * math.sin(math.pi * h / G["GRIP_L"]))
def sec2(h, th):
    k = 1.0
    if h < 8: k = (1 - ((8 - h) / 8) ** 2.5) ** (1 / 2.5)
    c = math.cos(th)
    return (k * hw(h) * math.sin(th), k * (rf(h) if c > 0 else rb(h)) * c)
# grip frame (right grip; left is mirrored)
a = Vector((-math.tan(rad(G["CANT"])), math.tan(rad(G["RAKE"])), 1.0)).normalized()
f0 = (Vector((0, 1, 0)) - a * a.y).normalized()
inw = a.cross(f0)
tw = rad(G["TWIST"])
fw = (f0 * math.cos(tw) + inw * math.sin(tw)).normalized()
o = fw.cross(a)
n = Vector((-math.tan(rad(G["FACE_IN"])), -math.tan(rad(G["FACE_BACK"])), 1.0)).normalized()
Yf = (Vector((0, 1, 0)) - n * n.y).normalized(); Xf = Yf.cross(n)
B = Vector((0, 0, 0))
def gw(lx, ly, h): return B + o * lx + fw * ly + a * h
def C_at(h): cx, cy = cl(h); return gw(cx, cy, h)
def grip_pt(h, th):
    cx, cy = cl(h); x, y = sec2(h, th); return gw(cx + x, cy + y, h)
def face_center(): return C_at(100.0) + a * G["H_HEAD"] + Yf * G["HEAD_FWD"]
Pf0 = face_center(); B = Vector((G["FACE_X"] - Pf0.x, -Pf0.y, 0.0))
Pf = face_center()
Qg = Matrix((o, fw, a)).transposed().to_quaternion()
Qf = Matrix((Xf, Yf, n)).transposed().to_quaternion()
def r_head(ph): return G["R_HEAD"] + G["TAIL"] * max(0.0, -math.cos(ph)) ** 2
def head_frame(u):
    q = Qg.slerp(Qf, sstep(u)); M = q.to_matrix()
    P0 = C_at(100.0); P1 = Pf - n * G["ROLL"]; L = (P1 - P0).length
    T0 = a * L; T1 = n * L
    h00 = 2 * u**3 - 3 * u**2 + 1; h10 = u**3 - 2 * u**2 + u; h01 = -2 * u**3 + 3 * u**2; h11 = u**3 - u**2
    c = P0 * h00 + T0 * h10 + P1 * h01 + T1 * h11
    return c, M.col[0], M.col[1]
def head_pt(u, th):
    c, X, Y = head_frame(u); w = sstep(u)
    gx, gy = sec2(100.0, th); r = r_head(th)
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
    mat("stick", "#111214", 0.0, 0.72)
    mat("hexbtn", "#141518", 0.0, 0.55)
    mat("gloss", "#0a0b0d", 0.0, 0.08, coat=1.0)
    mat("floor", "#d3d5d8", 0.0, 0.88)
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
    hs = [0.15, 0.6, 1.3, 2.3, 3.6, 5.2, 7.0] + [8.0 + 1.5 * i for i in range(62)] + [100.0]
    hs = sorted(set([h for h in hs if h <= 100.0]))
    for h in hs: st.append([grip_pt(h, t) for t in TH])
    for k in range(1, 25): st.append([head_pt(k / 24.0, t) for t in TH])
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
    return loft("grip_head_body", st, M["body"], start_pt=gw(cx, cy, 0.0), end_pt=F(0, 0, 0))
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
def build_forward_controls():
    cnt = {"trigger": 0, "bumper": 0, "pointer": 0, "frontstrap": 0}
    # bumper: brushed platinum shoulder band wrapping the front upper rim of the head
    pad("bumper", surf_head, 0.70, 1.0, -48.0, 48.0, 3.0, M["plat"], nu=30, nv=70, edge=0.3); cnt["bumper"] += 1
    # 4th offset upper pointer grip button (inner-front side, below-inward of trigger)
    pad("pointer_bezel", surf_grip, G["PTR_H"] - 6.1, G["PTR_H"] + 6.1, G["PTR_TH"] - 20, G["PTR_TH"] + 20, 0.35, M["seam"])
    pad("pointer_btn", surf_grip, G["PTR_H"] - 5.0, G["PTR_H"] + 5.0, G["PTR_TH"] - 16.5, G["PTR_TH"] + 16.5, 1.8, M["nickel"]); cnt["pointer"] += 1
    # 3 frontstrap finger buttons in the finger grooves
    for k, h in enumerate(G["FS_H"]):
        pad("fs_bezel_%d" % k, surf_grip, h - 7.6, h + 7.6, -46, 46, 0.35, M["seam"])
        pad("fs_btn_%d" % k, surf_grip, h - 6.4, h + 6.4, -40, 40, 1.8, M["nickel"]); cnt["frontstrap"] += 1
    # sculpted finger-hook index trigger (Catmull-Rom spine in the grip mid-plane)
    cp = [(104, -6.0), (99.5, 3.0), (94.5, 7.6), (88.5, 8.6), (82.5, 9.3), (78.0, 11.0), (75.5, 12.4)]
    def cr(p0, p1, p2, p3, t):
        return tuple(0.5 * ((2*p1[i]) + (-p0[i] + p2[i]) * t + (2*p0[i] - 5*p1[i] + 4*p2[i] - p3[i]) * t*t + (-p0[i] + 3*p1[i] - 3*p2[i] + p3[i]) * t**3) for i in range(2))
    pts = []
    for s in range(1, len(cp) - 2):
        for k in range(14):
            pts.append(cr(cp[s-1], cp[s], cp[s+1], cp[s+2], k / 14.0))
    pts.append(cp[-2])
    spine = []
    for h, off in pts:
        cx, cy = cl(h); spine.append(gw(cx, cy + rf(h) + off, h))
    st = []; N = len(spine)
    for i, pnt in enumerate(spine):
        tg = (spine[min(N-1, i+1)] - spine[max(0, i-1)]).normalized()
        lat = (o - tg * o.dot(tg)).normalized(); nrm = tg.cross(lat).normalized()
        u = i / (N - 1)
        k = 1.0 if u < 0.86 else max(0.08, math.sqrt(max(0.0, 1 - ((u - 0.86) / 0.14) ** 2)))
        hwT = (6.0 - 1.0 * u) * (0.55 + 0.45 * k); htT = (3.3 - 0.6 * u) * k
        row = []
        for t in range(48):
            q = 2 * math.pi * t / 48; c, s_ = math.cos(q), math.sin(q)
            ex = math.copysign(abs(c) ** (2 / 2.8), c); ey = math.copysign(abs(s_) ** (2 / 2.8), s_)
            row.append(pnt + lat * (hwT * ex) + nrm * (htT * ey))
        st.append(row)
    loft("trigger", st, M["plat"]); cnt["trigger"] += 1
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
def wedge(name, a_lo, a_hi, m):
    RI, RO = G["RING_IN"], G["RING_OUT"]; hg = G["SEAM"] / 2
    NR, NAw = 16, 14; T = []; Bt = []; verts = []
    for i in range(NR + 1):
        r = RI + (RO - RI) * i / NR; rt = []; rbm = []
        for k in range(NAw + 1):
            aa = a_lo + (a_hi - a_lo) * k / NAw
            if k == 0: aa += math.degrees(math.asin(hg / r))
            if k == NAw: aa -= math.degrees(math.asin(hg / r))
            x, y = r * math.cos(rad(aa)), r * math.sin(rad(aa))
            verts.append(F(x, y, dish(r))); rt.append(len(verts) - 1)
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
def build_head_controls():
    cnt = {"wedge": 0, "utility": 0, "stick": 0}
    RIM = G["RING_OUT"] + 0.4
    top = dish(G["RING_OUT"]) + G["RIM_H"]
    lathe("ring_rim", [(RIM, -1.5), (RIM, top - 0.7), (RIM + 0.4, top - 0.1), (RIM + 1.0, top), (RIM + 1.7, top - 0.05), (RIM + 2.4, top - 0.6), (RIM + 2.9, top - 1.8), (RIM + 3.0, -1.5)], M["rim"])
    lathe("ring_floor", [(G["RING_IN"] - 0.6, -1.4), (RIM + 0.1, -1.4), (RIM + 0.1, 0.9), (G["RING_IN"] - 0.6, 0.9)], M["seam"])
    cols = {0: "gold", 2: "green", 4: "blue", 6: "purple"}
    for j in range(8):
        ac = 90.0 - 45.0 * j
        m = M[cols[j]] if j in cols else M["wdark"]
        wedge("wedge_%d" % j, ac - 22.5, ac + 22.5, m); cnt["wedge"] += 1
        if j in cols:
            rc = 23.0; gx, gy = rc * math.cos(rad(ac)), rc * math.sin(rad(ac)); z0, z1 = dish(rc) - 0.3, dish(rc) + 0.55
            if j == 0: prism("icon_hex", [(gx + 3.8 * math.cos(rad(60*k)), gy + 3.8 * math.sin(rad(60*k))) for k in range(6)], z0, z1, M["pearl"], 0.2)
            if j == 2: prism("icon_diamond", [(gx + 4.3 * math.cos(rad(90*k)), gy + 4.3 * math.sin(rad(90*k))) for k in range(4)], z0, z1, M["pearl"], 0.2)
            if j == 4: prism("icon_bar", [(gx - 1.15, gy - 3.8), (gx + 1.15, gy - 3.8), (gx + 1.15, gy + 3.8), (gx - 1.15, gy + 3.8)], z0, z1, M["pearl"], 0.2)
            if j == 6: prism("icon_circle", [(gx + 3.1 * math.cos(2*math.pi*k/40), gy + 3.1 * math.sin(2*math.pi*k/40)) for k in range(40)], z0, z1, M["pearl"], 0.2)
    lathe("stick_collar", [(13.0, -1.0), (13.0, 1.2), (14.2, 1.9), (16.3, 1.6), (16.8, 0.6), (16.8, -1.0)], M["titanium"])
    lathe("stick_well", [(0.01, 0.3), (13.0, 0.3), (13.0, 1.0), (0.01, 1.0)], M["seam"])
    lathe("thumbstick", [(0.01, 0.5), (4.2, 0.5), (4.2, 5.5), (6.5, 7.0), (9.4, 8.2), (10.6, 9.4), (10.8, 10.6), (10.2, 11.5), (8.5, 11.4), (5.0, 10.4), (0.01, 10.0)], M["stick"]); cnt["stick"] += 1
    for k, dx in enumerate((-8.5, 8.5)):
        rr = 7.5 / math.sqrt(3)
        hx = [(dx + rr * math.cos(rad(60*q + 30)), -38.5 + rr * math.sin(rad(60*q + 30))) for q in range(6)]
        rr2 = rr + 0.9
        prism("util_bezel_%d" % k, [(dx + rr2 * math.cos(rad(60*q + 30)), -38.5 + rr2 * math.sin(rad(60*q + 30))) for q in range(6)], -0.6, 0.25, M["seam"], 0.15)
        prism("util_btn_%d" % k, hx, -0.5, 1.7, M["hexbtn"], 0.45); cnt["utility"] += 1
    return cnt
# ---------------- robust high-clearance center bridge ----------------
def bridge_section(x, xe, scale=1.0):
    cy = C_at(G["BRIDGE_H"]).y; cz = C_at(G["BRIDGE_H"]).z + G["ARCH"] * (1 - (x / xe) ** 2)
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
    cy = C_at(G["BRIDGE_H"]).y - G["BRIDGE_D"] / 2; cz = C_at(G["BRIDGE_H"]).z + G["ARCH"]
    pts = []
    for t in range(48):
        q = 2 * math.pi * t / 48; c, s = math.cos(q), math.sin(q)
        pts.append((17 * math.copysign(abs(c) ** 0.4, c), 6 * math.copysign(abs(s) ** 0.4, s)))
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
        mats = list(ob.data.materials); midx = [p.material_index for p in me.polygons]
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
        if ob.type != "MESH": continue
        ev = ob.evaluated_get(dg); me = ev.to_mesh()
        for v in me.vertices:
            p = ob.matrix_world @ v.co; mn = Vector(map(min, mn, p)); mx = Vector(map(max, mx, p))
        ev.to_mesh_clear()
    return cf, ch, xe, xr, mn, mx
def measure(cf, ch, xe, xr, mn, mx):
    def circ(h):
        pts = [sec2(h, 2 * math.pi * i / 720) for i in range(720)]
        return sum(math.dist(pts[i], pts[(i+1) % 720]) for i in range(720))
    body_top = max((head_pt(1.0, t).z for t in TH))
    face_top = max(F(r_head(t) - G["ROLL"], 0).z for t in TH)
    cb = C_at(G["BRIDGE_H"]); br_bot = cb.z - G["BRIDGE_T"] / 2 * 1.0 + 0.0
    grip_bottom = mn.z
    head_top = max(F((r_head(t)) * math.sin(t), (r_head(t)) * math.cos(t), 0).z for t in TH)
    top_ref = max(head_top, Pf.z + 3.1)
    gb_spacing = 2 * C_at(0.0).x; head_spacing = 2 * Pf.x
    d = {
      "frame": "x lateral (right +), y forward away from player (+), z up; floor at overall min z",
      "grip_axis_v_cant_deg_inward_at_top": G["CANT"], "grip_forward_rake_deg": G["RAKE"], "forearm_twist_deg": G["TWIST"],
      "grip_axis_length_butt_to_head_mm": G["GRIP_L"],
      "grip_mid_h52": {"depth_front_back_mm": round(rf(52) + rb(52), 2), "width_side_mm": round(2 * hw(52), 2), "circumference_mm": round(circ(52), 2)},
      "grip_palm_swell_max": {"depth_mm": round(max(rf(h) + rb(h) for h in range(20, 90)), 2), "width_mm": round(max(2 * hw(h) for h in range(20, 90)), 2)},
      "thumb_web_saddle_h96": {"depth_mm": round(rf(96) + rb(96), 2), "width_mm": round(2 * hw(96), 2), "circumference_mm": round(circ(96), 2)},
      "circumference_range_h20_to_h85_mm": [round(min(circ(h) for h in range(20, 86)), 2), round(max(circ(h) for h in range(20, 86)), 2)],
      "head": {"outline_width_mm": 2 * G["R_HEAD"], "outline_length_mm": 2 * G["R_HEAD"] + G["TAIL"], "flat_face_radius_mm": G["R_HEAD"] - G["ROLL"], "edge_roll_radius_mm": G["ROLL"], "face_inward_tilt_deg": G["FACE_IN"], "face_player_pitch_deg": G["FACE_BACK"], "flare_height_mm": G["H_HEAD"]},
      "ring": {"inner_r_mm": G["RING_IN"], "outer_r_mm": G["RING_OUT"], "seam_mm": G["SEAM"], "rim_raise_mm": G["RIM_H"], "rim_outer_r_mm": round(G["RING_OUT"] + 0.4 + 3.0, 2), "wedges_per_side": ch["wedge"]},
      "thumbstick_cap_dia_mm": 21.6, "utility_hex_across_flats_mm": 7.5, "utility_centers_face_xy_mm": [[-8.5, -38.5], [8.5, -38.5]],
      "thumbstick_center_spacing_mm": round(head_spacing, 2), "grip_butt_center_spacing_mm": round(gb_spacing, 2),
      "bridge": {"depth_front_back_mm": G["BRIDGE_D"], "height_mm": G["BRIDGE_T"], "end_flare_pct": 30, "arch_rise_mm": G["ARCH"], "span_between_grip_axes_mm": round(2 * xe, 2),
                 "morph_rail_x_mm": [round(-xr, 2), round(xr, 2)], "bottom_edge_at_ends_z_mm": round(br_bot - grip_bottom, 2), "bottom_edge_center_z_mm": round(br_bot + G["ARCH"] - grip_bottom, 2),
                 "bottom_edge_height_pct_of_grip_height_ends": round(100 * (br_bot - grip_bottom) / (top_ref - grip_bottom), 1),
                 "bottom_edge_height_pct_center": round(100 * (br_bot + G["ARCH"] - grip_bottom) / (top_ref - grip_bottom), 1)},
      "open_clearance_under_bridge_mm": {"height": round(br_bot + G["ARCH"] - grip_bottom, 2)},
      "trigger": {"spine_h_range_mm": [75.5, 103], "max_forward_projection_mm": 12.5, "width_mm": 12.0, "thickness_mm": 6.6},
      "bumper": {"arc_deg": 96, "proud_mm": 3.0},
      "frontstrap_buttons": {"h_centers_mm": G["FS_H"], "pitch_mm": 18.0, "height_mm": 12.8, "arc_deg": 80, "proud_mm": 1.8},
      "pointer_button": {"h_mm": G["PTR_H"], "theta_deg_inward": G["PTR_TH"], "height_mm": 10.0, "arc_deg": 33},
      "overall_bbox_mm": {"width_x": round(mx.x - mn.x, 1), "depth_y": round(mx.y - mn.y, 1), "height_z": round(mx.z - mn.z, 1)},
      "input_count": {"triggers": 2 * cf["trigger"], "bumpers": 2 * cf["bumper"], "ring_wedges": 2 * ch["wedge"], "grip_buttons": 2 * (cf["pointer"] + cf["frontstrap"]), "utility": 2 * ch["utility"],
                      "total_buttons": 2 * (cf["trigger"] + cf["bumper"] + ch["wedge"] + cf["pointer"] + cf["frontstrap"] + ch["utility"]), "non_clickable_sticks": 2 * ch["stick"]},
    }
    json.dump(d, open(OUT + "rev5_controller_dims.json", "w"), indent=1)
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
  "rear": ("rev5_ctrl_01_rear_thumb_hero.png", (-250, -400, 330), (0, 2, 66), 62),
  "front": ("rev5_ctrl_02_front_trigger_hero.png", (270, 420, 140), (0, 6, 58), 60),
  "side": ("rev5_ctrl_03_side_profile_ergo.png", (500, 60, 140), (22, 4, 62), 64),
}
def shot(key):
    sc = setup(); cf, ch, xe, xr, mn, mx = build_all(); d = measure(cf, ch, xe, xr, mn, mx)
    name, loc, tgt, lens = SHOTS[key]
    sweep(loc, tgt, mn.z)
    loc = tuple(float(v) for v in os.environ.get("R5_CAM_" + key.upper(), ",".join(map(str, loc))).split(","))
    tgt = (tgt[0], tgt[1], tgt[2] + mn.z)
    lights(tgt); camera((loc[0], loc[1], loc[2] + mn.z), tgt, float(os.environ.get("R5_LENS_" + key.upper(), lens)))
    sc.render.resolution_x = RW; sc.render.resolution_y = RH; sc.render.resolution_percentage = 100
    sc.render.filepath = OUT + name.replace(".png", SUFFIX + ".png"); sc.render.image_settings.file_format = "PNG"
    bpy.ops.render.render(write_still=True)
    print("DIMS", json.dumps(d))
for k in (["rear", "front", "side"] if WHICH == "all" else WHICH.split(",")): shot(k)
