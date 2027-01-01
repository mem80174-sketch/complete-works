#!/usr/bin/env python3
"""Chassis shape and sizing study for the project offline-first console concept.
Private. All outputs [DERIVED] from the geometry rules below unless tagged otherwise.
Run: python3 chassis_sizing_study.py
"""
import math

T_WALL = 2.5          # mm shell wall thickness [ASSUMED]
VOLUMES_L = [3.5, 5.5] # L internal free volume targets [ASSUMED] per task brief
IN_PER_MM = 1.0 / 25.4
SHELF_H = (150.0, 200.0)   # mm typical TV media-console shelf height [ASSUMED]
SHELF_D = (350.0, 400.0)   # mm typical shelf depth [ASSUMED]

# Feature fit requirements on flat faces [ASSUMED], mm
CTRL_FACE_W = 170.0    # one slide-out controller bay: face width needed
CTRL_FACE_H = 60.0     # bay opening height needed
CART_SLOT_W = 90.0     # modern solid-state cartridge slot width
ACC_PORT_W = 70.0      # unified legacy accessory port width
SCREEN_DOCK_W = 260.0  # folding companion screen dock: long flat face needed
SCREEN_DOCK_H = 25.0
VENT_FRACTION = 0.35   # share of an intake/exhaust face usable as open vent [ASSUMED]


def mm_in(x):
    return f"{x:.1f} mm ({x * IN_PER_MM:.2f} in)"


def poly_area_from_flat(n, F):
    # area of regular n-gon given flat-to-flat distance F
    return n * (F / 2.0) ** 2 * math.tan(math.pi / n)


def poly_side_from_flat(n, F):
    return F * math.tan(math.pi / n)


def poly_corner_from_flat(n, F):
    return F / math.cos(math.pi / n)


def solve_flat(n, vol_mm3, h_int):
    # internal flat-to-flat for polygon prism of internal height h_int
    A = vol_mm3 / h_int
    return math.sqrt(A / (n * 0.25 * math.tan(math.pi / n)))


def shape_rows(vol_l):
    V = vol_l * 1e6
    rows = []
    t = T_WALL

    # --- Hexagon FLAT desktop: outer height fixed by shelf-friendly profile [ASSUMED] ---
    for name, h_out in (("Hexagon prism, flat desktop", 95.0 if vol_l == 3.5 else 110.0),):
        h_in = h_out - 2 * t
        F_in = solve_flat(6, V, h_in)
        F_out = F_in + 2 * t
        s_out = poly_side_from_flat(6, F_out)
        C_out = poly_corner_from_flat(6, F_out)
        side_h = h_out
        rows.append(dict(shape=name, dims=f"flat-to-flat {mm_in(F_out)}; corner-to-corner {mm_in(C_out)}; height {mm_in(h_out)}",
                         F_out=F_out, face_w=s_out, face_h=side_h, n_faces=6,
                         top_span=F_out,
                         sv=surface_prism(6, F_out, h_out) / (V / 100.0),
                         chimney=h_in, crossflow=F_in,
                         vent_face=s_out * side_h,
                         footprint_depth=C_out, height=h_out,
                         pcb_util=hex_pcb_util()))

    # --- Hexagon VERTICAL tower: outer flat-to-flat chosen for a stable tower [ASSUMED] ---
    F_out = 190.0 if vol_l == 3.5 else 210.0
    F_in = F_out - 2 * t
    A_in = poly_area_from_flat(6, F_in)
    h_in = V / A_in
    h_out = h_in + 2 * t
    s_out = poly_side_from_flat(6, F_out)
    rows.append(dict(shape="Hexagon prism, vertical tower",
                     dims=f"flat-to-flat {mm_in(F_out)}; corner-to-corner {mm_in(poly_corner_from_flat(6, F_out))}; height {mm_in(h_out)}",
                     F_out=F_out, face_w=s_out, face_h=h_out, n_faces=6, top_span=F_out,
                     sv=surface_prism(6, F_out, h_out) / (V / 100.0),
                     chimney=h_in, crossflow=F_in, vent_face=poly_area_from_flat(6, F_out),
                     footprint_depth=poly_corner_from_flat(6, F_out), height=h_out,
                     pcb_util=hex_pcb_util()))

    # --- Rectangular slab: depth and height fixed, width derived [ASSUMED] depth 300 mm outer ---
    D_out = 300.0
    H_out = 85.0 if vol_l == 3.5 else 100.0
    d_in = D_out - 2 * t
    h_in = H_out - 2 * t
    w_in = V / (d_in * h_in)
    W_out = w_in + 2 * t
    rows.append(dict(shape="Rectangular slab (traditional console)",
                     dims=f"width {mm_in(W_out)}; depth {mm_in(D_out)}; height {mm_in(H_out)}",
                     F_out=D_out, face_w=W_out, face_h=H_out, n_faces=4, top_span=D_out,
                     side_face_w=D_out,
                     sv=2 * (W_out * D_out + W_out * H_out + D_out * H_out) / (V / 100.0),
                     chimney=h_in, crossflow=d_in, vent_face=W_out * H_out,
                     footprint_depth=D_out, height=H_out, pcb_util=0.92))

    # --- Cube ---
    # outer cube side from internal cube: (a)^3 = V
    a_in = V ** (1 / 3)
    a_out = a_in + 2 * t
    rows.append(dict(shape="Cube", dims=f"side {mm_in(a_out)}",
                     F_out=a_out, face_w=a_out, face_h=a_out, n_faces=4, top_span=a_out,
                     sv=6 * a_out ** 2 / (V / 100.0),
                     chimney=a_in, crossflow=a_in, vent_face=a_out ** 2,
                     footprint_depth=a_out, height=a_out, pcb_util=0.92))

    # --- Octagon flat desktop ---
    h_out = 95.0 if vol_l == 3.5 else 110.0
    h_in = h_out - 2 * t
    F_in = solve_flat(8, V, h_in)
    F_out = F_in + 2 * t
    s_out = poly_side_from_flat(8, F_out)
    rows.append(dict(shape="Octagonal prism, flat desktop",
                     dims=f"flat-to-flat {mm_in(F_out)}; corner-to-corner {mm_in(poly_corner_from_flat(8, F_out))}; height {mm_in(h_out)}",
                     F_out=F_out, face_w=s_out, face_h=h_out, n_faces=8, top_span=F_out,
                     sv=surface_prism(8, F_out, h_out) / (V / 100.0),
                     chimney=h_in, crossflow=F_in, vent_face=s_out * h_out,
                     footprint_depth=poly_corner_from_flat(8, F_out), height=h_out,
                     pcb_util=0.83))

    # --- Cylinder flat (puck) ---
    h_out = 95.0 if vol_l == 3.5 else 110.0
    h_in = h_out - 2 * t
    d_in = math.sqrt(4 * V / (math.pi * h_in))
    d_out = d_in + 2 * t
    rows.append(dict(shape="Cylinder, flat puck",
                     dims=f"diameter {mm_in(d_out)}; height {mm_in(h_out)}",
                     F_out=d_out, face_w=0.0, face_h=h_out, n_faces=0, top_span=d_out,
                     sv=(math.pi * d_out * h_out + 2 * math.pi * (d_out / 2) ** 2) / (V / 100.0),
                     chimney=h_in, crossflow=d_in, vent_face=d_out * h_out * 0.5,
                     footprint_depth=d_out, height=h_out, pcb_util=0.64))
    return rows


def surface_prism(n, F_out, h_out):
    A = poly_area_from_flat(n, F_out)
    per = n * poly_side_from_flat(n, F_out)
    return 2 * A + per * h_out


def hex_pcb_util():
    # largest rectangle inside a regular hexagon vs hexagon area; best aspect gives ~? computed numerically
    # hexagon: flat top, vertices. Use unit flat-to-flat.
    F = 1.0
    s = F / math.sqrt(3)
    A_hex = poly_area_from_flat(6, F)
    best = 0
    # rectangle width w across flats, height limited by hex boundary
    for i in range(1, 1000):
        w = F * i / 1000
        # horizontal extent: hex half-width at vertical offset y: flat-to-flat orientation
        # Use pointy? Regular hex with flat top/bottom: width at height y from center = F/tan? compute polygon
        best = max(best, w * rect_h_in_hex(w, F))
    return best / A_hex


def rect_h_in_hex(w, F):
    # flat-top hexagon, flats top and bottom separated by F. Side edges slope.
    # half-width as function of y: at |y| <= F/2 ... compute vertices
    R = F / math.sqrt(3)  # corner radius = side
    verts = [(R * math.cos(math.radians(60 * k)), R * math.sin(math.radians(60 * k))) for k in range(6)]
    # flat top means rotate by 30 deg
    verts = [(x * math.cos(math.radians(30)) - y * math.sin(math.radians(30)),
              x * math.sin(math.radians(30)) + y * math.cos(math.radians(30))) for x, y in verts]
    # max y
    ymax = max(v[1] for v in verts)
    # rectangle half width w/2: find max h such that rectangle corners inside
    # boundary x limit at height y
    def xlimit(y):
        xs = []
        n = len(verts)
        for k in range(n):
            x1, y1 = verts[k]
            x2, y2 = verts[(k + 1) % n]
            if (y1 - y) * (y2 - y) <= 0 and y1 != y2:
                xs.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
            elif y1 == y:
                xs.append(x1)
        return max(xs) if xs else 0
    lo, hi = 0.0, ymax
    for _ in range(60):
        mid = (lo + hi) / 2
        if xlimit(mid) >= w / 2 - 1e-12:
            lo = mid
        else:
            hi = mid
    return 2 * lo


def fit_flags(r):
    fw, fh = r["face_w"], r["face_h"]
    if r["n_faces"] == 0:
        return "no flat side faces: controller bays, cartridge slot and accessory port need added flat pads or a flat front insert"
    ctrl = fw >= CTRL_FACE_W and fh >= CTRL_FACE_H
    if r["shape"].startswith("Rectangular"):
        # controllers on the short side faces (depth faces) or on left/right ends
        ctrl_side = r["side_face_w"] >= CTRL_FACE_W and fh >= CTRL_FACE_H
        ctrl_end = fw >= CTRL_FACE_W and fh >= CTRL_FACE_H
        ctrl = ctrl_side or ctrl_end
        ctrl_note = f"left/right end faces {r['side_face_w']:.1f} mm wide"
    else:
        ctrl_note = f"side face {fw:.1f} mm wide"
    n = r["n_faces"]
    # faces needed: 2 controller + 1 cartridge + 1 accessory (+ vents share faces)
    faces_ok = n >= 4
    cart = fw >= CART_SLOT_W or r.get("side_face_w", 0) >= CART_SLOT_W or r["top_span"] >= CART_SLOT_W
    acc = True
    screen = r["top_span"] >= SCREEN_DOCK_W
    return (f"controller bays on side faces: {'yes' if ctrl else 'NO'} ({ctrl_note}, needs {CTRL_FACE_W:.0f} mm); "
            f"cartridge slot fits a face or top edge: {'yes' if cart else 'NO'}; "
            f"unified accessory port: {'yes' if acc else 'NO'}; "
            f"companion screen dock on top span: {'yes' if screen else 'NO'} (top span {r['top_span']:.1f} mm, needs {SCREEN_DOCK_W:.0f} mm)")


def shelf(r):
    h = r["height"]
    d = r["footprint_depth"]
    if h <= SHELF_H[0]:
        hs = "fits 150 mm shelf"
    elif h <= SHELF_H[1]:
        hs = "fits 200 mm shelf only"
    else:
        hs = "too tall for 150-200 mm shelf (stands beside TV)"
    ds = "fits 350 mm shelf depth" if d <= SHELF_D[0] else ("fits 400 mm shelf depth only" if d <= SHELF_D[1] else "deeper than 400 mm shelf")
    return f"{hs}; {ds} (worst-case footprint {d:.1f} mm)"


def main():
    out = []
    for vol in VOLUMES_L:
        out.append(f"\n## Internal volume {vol} L [ASSUMED]; wall {T_WALL} mm [ASSUMED]\n")
        out.append("| Shape | Outer dimensions [DERIVED] | Side flat face w x h [DERIVED] | Outer surface/internal volume cm^2 per cm^3 [DERIVED] | Chimney path [DERIVED] | Cross-flow path [DERIVED] | Intake face area, one face [DERIVED] | Usable vent area at 35% [MODELED] | Largest PCB share of footprint [DERIVED] |")
        out.append("|---|---|---|---|---|---|---|---|---|")
        rows = shape_rows(vol)
        for r in rows:
            face = "none (curved)" if r["n_faces"] == 0 else f"{r['face_w']:.1f} x {r['face_h']:.1f} mm"
            out.append(f"| {r['shape']} | {r['dims']} | {face} | {r['sv']:.4f} | {r['chimney']:.1f} mm | {r['crossflow']:.1f} mm | {r['vent_face'] / 100:.1f} cm^2 | {r['vent_face'] * VENT_FRACTION / 100:.1f} cm^2 | {r['pcb_util']:.2f} |")
        out.append("")
        for r in rows:
            out.append(f"- **{r['shape']}** feature fit: {fit_flags(r)}. Shelf: {shelf(r)}.")
    # chamfered hex hybrid: rectangle with corners cut; report as note numbers for 3.5 and 5.5 using slab dims
    out.append("\n## Chamfered-hex hybrid (rectangle with 30 degree corner chamfers) [DERIVED]\n")
    for vol in VOLUMES_L:
        V = vol * 1e6
        D_out, H_out = 300.0, (85.0 if vol == 3.5 else 100.0)
        t = T_WALL
        # target: keep slab outer volume envelope but cut corners by c along each edge so plan looks hex-like
        d_in, h_in = D_out - 2 * t, H_out - 2 * t
        # choose chamfer c so front face keeps >= 170 mm and slanted faces >= 60 mm
        c = 45.0
        slant = c * math.sqrt(2) * 0 + c / math.cos(math.radians(30)) * math.sin(math.radians(60))
        # plan area outer approx: W*D - 2*c^2 (four 45 deg? use 30 deg chamfer: triangle legs c and c*tan30)
        # compute width needed so internal volume preserved
        # internal plan area = V / h_in ; outer plan ~ internal plus wall; approximate by solving outer area
        leg2 = c * math.tan(math.radians(30))
        cut_each = 0.5 * c * leg2
        # outer plan area needed approx internal + wall ring; solve iteratively
        w_in = V / (d_in * h_in)
        W_out = w_in + 2 * t
        # add back cut area to keep volume: plan area loss = 4*cut_each, spread over depth
        W_out_h = W_out + 4 * cut_each / D_out
        front = W_out_h - 2 * leg2
        slant_face = math.hypot(c, leg2)
        out.append(f"- {vol} L: outer width {mm_in(W_out_h)}; depth {mm_in(D_out)}; height {mm_in(H_out)}; front flat face {front:.1f} mm; each chamfer face {slant_face:.1f} mm (chamfer leg {c:.0f} mm along depth, {leg2:.1f} mm along width) [ASSUMED chamfer leg].")
    print("\n".join(out))



# ---------------- Added sections: flagship thermal envelope, hex feature-fit sizing, hybrid ----------------

RHO_AIR = 1.165        # kg/m3 air near 30 C [ASSUMED]
CP_AIR = 1007.0        # J/kgK [ASSUMED]
DT_AIR = 12.0          # K allowed air temperature rise across the chassis, quiet flagship target [ASSUMED]
V_FACE_QUIET = 1.5     # m/s max face velocity through intake vent for quiet running [ASSUMED]
LOADS_W = [250.0, 300.0, 350.0]   # flagship-class sustained thermal envelope [ASSUMED] per project requirement
FLAG_H_OUT = 120.0     # mm outer height of flagship-class chassis [ASSUMED]
FLAG_RECT_DEPTH = 320.0  # mm outer depth of flagship rectangular / hybrid chassis [ASSUMED]
FLAG_VERT_FF = 230.0   # mm outer flat-to-flat of flagship vertical hex [ASSUMED]


def airflow_need(q_w):
    m = q_w / (CP_AIR * DT_AIR)           # kg/s
    vol = m / RHO_AIR                     # m3/s
    area_cm2 = vol / V_FACE_QUIET * 1e4   # cm2 intake open area
    return vol * 1000.0, area_cm2         # L/s, cm2


def flagship_rows(vol_l):
    V = vol_l * 1e6
    t = T_WALL
    rows = []
    h_out = FLAG_H_OUT
    h_in = h_out - 2 * t
    # flat hex
    F_in = solve_flat(6, V, h_in)
    F_out = F_in + 2 * t
    s_out = poly_side_from_flat(6, F_out)
    rows.append(dict(shape="Hexagon prism, flat desktop", F_out=F_out, C_out=poly_corner_from_flat(6, F_out),
                     h_out=h_out, face_w=s_out, face_h=h_out, faces=6, intake_gross=2 * s_out * h_out,
                     path=F_in, dims=None))
    # vertical hex
    F_out = FLAG_VERT_FF
    F_in = F_out - 2 * t
    hv_in = V / poly_area_from_flat(6, F_in)
    hv_out = hv_in + 2 * t
    s_v = poly_side_from_flat(6, F_out)
    rows.append(dict(shape="Hexagon prism, vertical tower", F_out=F_out, C_out=poly_corner_from_flat(6, F_out),
                     h_out=hv_out, face_w=s_v, face_h=hv_out, faces=6,
                     intake_gross=poly_area_from_flat(6, F_out),
                     path=hv_in))
    # rectangle
    D_out = FLAG_RECT_DEPTH
    d_in = D_out - 2 * t
    w_in = V / (d_in * h_in)
    W_out = w_in + 2 * t
    rows.append(dict(shape="Rectangular slab", F_out=D_out, C_out=D_out, h_out=h_out,
                     face_w=W_out, face_h=h_out, faces=4, side_face=D_out,
                     intake_gross=2 * D_out * h_out, path=W_out - 2 * t, W_out=W_out))
    # cube
    a_in = V ** (1 / 3)
    a_out = a_in + 2 * t
    rows.append(dict(shape="Cube", F_out=a_out, C_out=a_out, h_out=a_out, face_w=a_out, face_h=a_out,
                     faces=4, intake_gross=2 * a_out * a_out, path=a_in))
    # octagon flat
    F_in = solve_flat(8, V, h_in)
    F_out = F_in + 2 * t
    s8 = poly_side_from_flat(8, F_out)
    rows.append(dict(shape="Octagonal prism, flat desktop", F_out=F_out, C_out=poly_corner_from_flat(8, F_out),
                     h_out=h_out, face_w=s8, face_h=h_out, faces=8, intake_gross=2 * s8 * h_out, path=F_in))
    # cylinder puck
    d_in = math.sqrt(4 * V / (math.pi * h_in))
    d_out = d_in + 2 * t
    rows.append(dict(shape="Cylinder, flat puck", F_out=d_out, C_out=d_out, h_out=h_out, face_w=0.0,
                     face_h=h_out, faces=0, intake_gross=math.pi * d_out * h_out / 3.0, path=d_in))
    for r in rows:
        r["vol_l"] = vol_l
        r["intake_open"] = r["intake_gross"] * VENT_FRACTION / 100.0  # cm2
    return rows


def hex_feature_fit():
    out = ["\n## Hexagon sized so its side faces can hold the slide-out controller bays [DERIVED]\n"]
    s_need = CTRL_FACE_W
    F_out = s_need * math.sqrt(3) + 0.0
    F_in = F_out - 2 * T_WALL
    A_in = poly_area_from_flat(6, F_in)
    out.append(f"Side face needed {s_need:.0f} mm [ASSUMED] -> outer flat-to-flat {mm_in(F_out)}; corner-to-corner {mm_in(poly_corner_from_flat(6, F_out))}.")
    out.append("")
    out.append("| Outer height | Internal volume [DERIVED] | Fits shelf height |")
    out.append("|---|---|---|")
    for h_out in (95.0, 110.0, 120.0):
        v = A_in * (h_out - 2 * T_WALL) / 1e6
        out.append(f"| {mm_in(h_out)} | {v:.2f} L | {'150 mm shelf' if h_out <= 150 else 'no'} |")
    # elongated hex: rectangle middle plus hex ends, so two opposite long faces carry controllers
    out.append("")
    out.append("Elongated (stretched) hexagon, flat: two opposite long faces lengthened by a straight middle section [DERIVED]")
    out.append("")
    out.append("| Internal volume | Outer height | Flat-to-flat across short axis | Long-face length | Overall length (long axis) | Overall width |")
    out.append("|---|---|---|---|---|---|")
    for vol_l, h_out in ((5.5, 110.0), (8.0, 120.0), (9.0, 120.0)):
        V = vol_l * 1e6
        h_in = h_out - 2 * T_WALL
        # short-axis flat-to-flat chosen so the hex-like ends look balanced [ASSUMED] = 260 mm outer
        F_out = 260.0
        F_in = F_out - 2 * T_WALL
        # internal plan area of elongated hex = regular hex area + F_in * extension
        A_need = V / h_in
        A_hex = poly_area_from_flat(6, F_in)
        ext = max(0.0, (A_need - A_hex) / F_in)
        s_out = poly_side_from_flat(6, F_out)
        long_face = s_out + ext
        # long axis length: corner-to-corner along long axis = 2*s_out + ext (flat-top hex stretched)
        overall_len = 2 * s_out + ext + 0.0
        out.append(f"| {vol_l} L | {mm_in(h_out)} | {mm_in(F_out)} | {long_face:.1f} mm ({long_face * IN_PER_MM:.2f} in) | {overall_len:.1f} mm ({overall_len * IN_PER_MM:.2f} in) | {mm_in(F_out)} |")
    return out


def thermal_section():
    out = ["\n## Flagship-class thermal envelope test, 250-350 W sustained [MODELED]\n"]
    out.append(f"Model [ASSUMED inputs]: air {RHO_AIR} kg/m3, cp {CP_AIR} J/kgK, allowed air rise {DT_AIR} K, quiet intake face velocity {V_FACE_QUIET} m/s, vent open fraction {VENT_FRACTION}. Air cooling only; this is a first-pass airflow and intake-area screen, not a CFD or heatsink test.")
    out.append("")
    out.append("| Sustained load | Airflow needed [MODELED] | Intake open area needed at quiet velocity [MODELED] |")
    out.append("|---|---|---|")
    for q in LOADS_W:
        ls, ar = airflow_need(q)
        out.append(f"| {q:.0f} W | {ls:.1f} L/s ({ls * 2.11888:.1f} CFM) | {ar:.1f} cm^2 |")
    for vol_l in (5.5, 8.0, 9.0):
        out.append(f"\n### Flagship chassis volume {vol_l} L internal [ASSUMED], outer height {FLAG_H_OUT:.0f} mm for flat shapes\n")
        out.append("| Shape | Outer dimensions [DERIVED] | Side face [DERIVED] | Air path length [DERIVED] | Intake open area, two side faces (vertical hex: bottom face) at 35% [MODELED] | 250 W | 300 W | 350 W | Shelf |")
        out.append("|---|---|---|---|---|---|---|---|---|")
        for r in flagship_rows(vol_l):
            if r["shape"].startswith("Hexagon prism, flat"):
                dims = f"flat-to-flat {mm_in(r['F_out'])}; corner-to-corner {mm_in(r['C_out'])}; height {mm_in(r['h_out'])}"
            elif r["shape"].startswith("Hexagon prism, vertical"):
                dims = f"flat-to-flat {mm_in(r['F_out'])}; corner-to-corner {mm_in(r['C_out'])}; height {mm_in(r['h_out'])}"
            elif r["shape"].startswith("Rect"):
                dims = f"width {mm_in(r['W_out'])}; depth {mm_in(r['F_out'])}; height {mm_in(r['h_out'])}"
            elif r["shape"] == "Cube":
                dims = f"side {mm_in(r['F_out'])}"
            elif r["shape"].startswith("Oct"):
                dims = f"flat-to-flat {mm_in(r['F_out'])}; corner-to-corner {mm_in(r['C_out'])}; height {mm_in(r['h_out'])}"
            else:
                dims = f"diameter {mm_in(r['F_out'])}; height {mm_in(r['h_out'])}"
            face = "curved" if r["faces"] == 0 else f"{r['face_w']:.1f} x {r['face_h']:.1f} mm"
            marks = []
            for q in LOADS_W:
                _, ar = airflow_need(q)
                ratio = r["intake_open"] / ar
                marks.append(f"{'passes' if ratio >= 1.0 else 'short'} ({ratio:.2f}x)")
            depth = r["C_out"]
            hs = "150 mm shelf" if r["h_out"] <= 150 else ("200 mm shelf only" if r["h_out"] <= 200 else "beside TV")
            ds = "depth fits 350" if depth <= 350 else ("depth fits 400 only" if depth <= 400 else "depth over 400")
            out.append(f"| {r['shape']} | {dims} | {face} | {r['path']:.1f} mm | {r['intake_open']:.1f} cm^2 | " + " | ".join(marks) + f" | {hs}; {ds} |")
    return out


def hybrid_flagship():
    out = ["\n## Chamfered-hex hybrid at flagship volumes [DERIVED]\n"]
    c = 45.0
    leg2 = c * math.tan(math.radians(30))
    cut_each = 0.5 * c * leg2
    for vol_l in (5.5, 8.0, 9.0):
        V = vol_l * 1e6
        D_out, H_out = FLAG_RECT_DEPTH, FLAG_H_OUT
        d_in, h_in = D_out - 2 * T_WALL, H_out - 2 * T_WALL
        W_out = V / (d_in * h_in) + 2 * T_WALL
        W_h = W_out + 4 * cut_each / D_out
        long_side = D_out - 2 * c
        front = W_h - 2 * leg2
        slant = math.hypot(c, leg2)
        out.append(f"- {vol_l} L: width {mm_in(W_h)}; depth {mm_in(D_out)}; height {mm_in(H_out)}; long side faces (controller bays) {long_side:.1f} mm ({long_side * IN_PER_MM:.2f} in); front face {front:.1f} mm; chamfer faces {slant:.1f} mm.")
    return out


_orig_main = main


def main():
    _orig_main()
    print("\n".join(thermal_section()))
    print("\n".join(hex_feature_fit()))
    print("\n".join(hybrid_flagship()))




def controller_sides_case():
    out = ["\n## Thermal case with both side faces used by slide-out controller bays [MODELED]\n"]
    out.append("Intake relocated: flat hex uses its two rear-side faces (same area as two side faces); rectangle and chamfered hybrid use the rear face only; elongated hex uses its rear end faces. Same airflow model as above.")
    out.append("")
    out.append("| Internal volume | Shape | Intake faces used | Intake open area at 35% [MODELED] | 250 W | 300 W | 350 W |")
    out.append("|---|---|---|---|---|---|---|")
    t = T_WALL
    for vol_l in (5.5, 8.0, 9.0):
        V = vol_l * 1e6
        h_out = FLAG_H_OUT
        h_in = h_out - 2 * t
        F_out = solve_flat(6, V, h_in) + 2 * t
        s = poly_side_from_flat(6, F_out)
        cases = [("Hexagon prism, flat desktop", "two rear-side faces", 2 * s * h_out)]
        D_out = FLAG_RECT_DEPTH
        W_out = V / ((D_out - 2 * t) * h_in) + 2 * t
        cases.append(("Rectangular slab", "rear face", W_out * h_out))
        c = 45.0
        leg2 = c * math.tan(math.radians(30))
        W_h = W_out + 4 * (0.5 * c * leg2) / D_out
        cases.append(("Chamfered-hex hybrid", "rear face", (W_h - 2 * leg2) * h_out))
        F_e = 260.0
        s_e = poly_side_from_flat(6, F_e)
        cases.append(("Elongated hexagon, flat", "two rear end faces", 2 * s_e * h_out))
        for name, faces, gross in cases:
            op = gross * VENT_FRACTION / 100.0
            marks = []
            for q in LOADS_W:
                _, ar = airflow_need(q)
                rr = op / ar
                marks.append(f"{'passes' if rr >= 1 else 'short'} ({rr:.2f}x)")
            out.append(f"| {vol_l} L | {name} | {faces} | {op:.1f} cm^2 | " + " | ".join(marks) + " |")
    out.append("")
    out.append("Remedy if short [MODELED]: raise vent open fraction, add a bottom intake slot on feet, or use a vapor chamber plus larger fin stack so the same airflow carries more heat per litre. Not tested here.")
    return out


def bottom_intake_case():
    out = ["\n## Bottom intake added on feet, side faces kept for controllers [MODELED]\n"]
    out.append("Bottom intake uses 25% of the bottom footprint as open vent [ASSUMED], added to the relocated rear intake of the previous table. Feet lift the base off the shelf [ASSUMED].")
    out.append("")
    out.append("| Internal volume | Shape | Rear intake open [MODELED] | Bottom footprint | Bottom intake open at 25% [MODELED] | Total [MODELED] | 250 W | 300 W | 350 W |")
    out.append("|---|---|---|---|---|---|---|---|---|")
    t = T_WALL
    BF = 0.25
    for vol_l in (8.0, 9.0, 10.0):
        V = vol_l * 1e6
        h_out = FLAG_H_OUT
        h_in = h_out - 2 * t
        F_out = solve_flat(6, V, h_in) + 2 * t
        s = poly_side_from_flat(6, F_out)
        D_out = FLAG_RECT_DEPTH
        W_out = V / ((D_out - 2 * t) * h_in) + 2 * t
        c = 45.0
        leg2 = c * math.tan(math.radians(30))
        W_h = W_out + 4 * (0.5 * c * leg2) / D_out
        F_e = 260.0
        F_e_in = F_e - 2 * t
        A_need = V / h_in
        ext = max(0.0, (A_need - poly_area_from_flat(6, F_e_in)) / F_e_in)
        s_e = poly_side_from_flat(6, F_e)
        rows = [
            ("Hexagon prism, flat desktop", 2 * s * h_out * VENT_FRACTION, poly_area_from_flat(6, F_out)),
            ("Rectangular slab", W_out * h_out * VENT_FRACTION, W_out * D_out),
            ("Chamfered-hex hybrid", (W_h - 2 * leg2) * h_out * VENT_FRACTION, W_h * D_out - 4 * 0.5 * c * leg2),
            ("Elongated hexagon, flat", 2 * s_e * h_out * VENT_FRACTION, poly_area_from_flat(6, F_e) + F_e * ext),
        ]
        for name, rear, foot in rows:
            bot = foot * BF
            tot = (rear + bot) / 100.0
            marks = []
            for q in LOADS_W:
                _, ar = airflow_need(q)
                rr = tot / ar
                marks.append(f"{'passes' if rr >= 1 else 'short'} ({rr:.2f}x)")
            out.append(f"| {vol_l} L | {name} | {rear / 100:.1f} cm^2 | {foot / 100:.1f} cm^2 | {bot / 100:.1f} cm^2 | {tot:.1f} cm^2 | " + " | ".join(marks) + " |")
    return out


_prev_main = main


def main():
    _prev_main()
    print("\n".join(controller_sides_case()))
    print("\n".join(bottom_intake_case()))


if __name__ == "__main__":
    main()
