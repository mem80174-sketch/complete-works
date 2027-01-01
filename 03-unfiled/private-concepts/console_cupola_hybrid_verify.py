#!/usr/bin/env python3
"""Joint verification: Hex Cupola shell (138.0 / 145.0 / 150.0 mm) with the Center Hot Core / Hybrid
rear-and-top exhaust cooling architecture, for the owner's game console (owner notes).
Ordinary commercial hardware only. Reuses every constant of console_amphitheater_vortex_study.py (fan curves,
20 Pa dense fins, 30% dust, heat split, limits, acoustics) and the Hex Cupola unit shape of
console_polyhedra_vertex_sweep.py (base circumradius 1, top 0.6, height 0.75, flat front face).
First-pass lumped screens, not CFD, not a prototype test.
Tags: [PUBLISHED] [MODELED] [DERIVED] [ASSUMED].
Run: python3 console_cupola_hybrid_verify.py > console_cupola_hybrid_verify_output.txt
"""
import io, math, os, sys, time, contextlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO()):
    import console_amphitheater_vortex_study as sv

T0 = time.time()
OUT = []
P = OUT.append
S3 = math.sqrt(3.0)

# ---------------------------------------------------------------- cupola geometry
TOP_RATIO, UNIT_H = 0.6, 0.75          # unit shape of the polyhedra sweep [DERIVED from sweep source]
HS = (138.0, 145.0, 150.0)
R_B = 138.0 / UNIT_H                   # base circumradius so the 138.0 mm variant is the unit shape [DERIVED]
SHELF, SLAB, WALL_T, FAN_T = sv.SHELF_H, 20.0, 5.0, 25.0   # shelf, base slab (sweep), wall (ASSUMED), fan depth
FILT_R, TRAY_W, TRAY_D = 70.0, 100.0, 110.0
RING_R = sv.RING_OD * 500.0            # 75.0 mm fin ring radius [ASSUMED prior]


def geom(H):
    a0 = R_B * S3 / 2.0
    run = (1.0 - TOP_RATIO) * a0
    A1 = 1.5 * S3 * R_B ** 2
    A2 = TOP_RATIO ** 2 * A1
    m = math.sqrt(A1 * A2)
    zc = H * (A1 + 2.0 * m + 3.0 * A2) / (4.0 * (A1 + m + A2))
    th = math.atan2(run, H)
    return dict(H=H, a0=a0, run=run, th=th, slant=math.hypot(H, run), vol=H / 3.0 * (A1 + A2 + m) / 1e6,
                zc=zc, tip=math.degrees(math.atan2(a0, zc)), ftf=2 * a0, top_ftf=2 * a0 * TOP_RATIO)


def a_out(g, z):
    return g["a0"] - g["run"] * z / g["H"]


def a_in(g, z):
    return a_out(g, z) - WALL_T / math.cos(g["th"])


G = {H: geom(H) for H in HS}

# ---------------------------------------------------------------- patches into the locked study
BAND_NON = sv.H0 - sv.BAND0           # 42.935 mm of facet that is not vent band [DERIVED, locked]
A_REF = sv.BAND0 * sv.SIDE            # locked vertical wall vent area, mm2 [DERIVED]
_wall_k = sv.wall_k


def wall_k(sh, face, dusty):
    c = sh.get("cup")
    if not c:
        return _wall_k(sh, face, dusty)
    s1, sl = BAND_NON, c["slant"]
    wmean = R_B - (1.0 - TOP_RATIO) * R_B * (s1 + sl) / (2.0 * sl)
    area = (sl - s1) * wmean
    return (sv.K_WALL_DUSTY if dusty else sv.K_WALL_CLEAN) * (A_REF / area) ** 2


from scipy.optimize import brentq, fsolve


def _flow(el, up, dn):
    if el["kind"] == "passive":
        d = up - dn
        return math.copysign(math.sqrt(abs(d) / el["k"]), d)
    f, k, r, g = el["fan"], el["k"], el["r"], el.get("gain", 0.0)
    return brentq(lambda q: up + sv.fan_dp(f, r, q, g) - k * q * abs(q) - dn, -1.0, 1.0, xtol=1e-13)


def solve(els, has_n2):
    def q_all(x):
        p = {"amb": 0.0, "n1": x[0], "n2": x[1] if has_n2 else 0.0}
        return {e["name"]: _flow(e, p[e["up"]], p[e["dn"]]) for e in els}, p

    def res(x):
        q, _ = q_all(x)
        out = []
        for node in (("n1", "n2") if has_n2 else ("n1",)):
            out.append(sum(q[e["name"]] * ((e["dn"] == node) - (e["up"] == node)) for e in els))
        return out

    x = fsolve(res, [5.0, 3.0] if has_n2 else [5.0], xtol=1e-12)
    q, p = q_all(x)
    return q, {kk: v for kk, v in p.items() if kk != "amb" and (kk == "n1" or has_n2)}


sv.solve = solve
DIA = {141: 140}
_swirl = sv.swirl_gain
sv.wall_k = wall_k
sv.swirl_gain = lambda size, r: _swirl(DIA.get(size, size), r)
sv.FANS[141] = dict(pmax=22.0 * 0.80, qmax=0.0560 * 0.85, dba=28.0, rpm=1700.0, thick=15.0)  # slim 140 x 15 [ASSUMED derate]

STK = dict(feet=6.0, bay=10.0, plate=3.0, pcb=1.6, pad=1.0, vc=4.0, clr=4.0, louver=8.0, roof=3.0)   # [ASSUMED]
COLD_PLATE = 12.0                      # liquid cold-plate in place of the 4.0 mm vapor chamber [ASSUMED]
FIN_CAP = 60.0                         # radial fin height of the prior Hybrid taller [ASSUMED]


def fin_avail(H, fan, conv):
    if conv == "locked":
        return H - sv.STACK_ABOVE - 10.0 - fan
    return H - sum(STK.values()) - fan


def mk(name, H, top, rear, conv):
    fan = sv.FANS[top]["thick"]
    fin = min(FIN_CAP, fin_avail(H, fan, conv))
    sv.SHELLS[name] = dict(front=H, rear=[H, H, H], rim=0.0, cup=dict(slant=G[H]["slant"]))
    sv.add_layout(name, label=name, kind="H", per=[(rear, 1)] * 3, top=top, front=92, fin_h=fin, shell=name)
    return fin


CFG = {"P": ("std 140x25 top, 3 x 92 rear, locked stack rule", 140, 92, "locked"),
       "S": ("slim 140x15 top, 3 x 92 rear, locked stack rule", 141, 92, "locked"),
       "R": ("std 140x25 top, 3 x 80 rear, locked stack rule", 140, 80, "locked"),
       "U": ("std 140x25 top, 3 x 92 rear, explicit bottom-up stack", 140, 92, "explicit")}
FINS = {}
for H in HS:
    for k, (_, top, rear, conv) in CFG.items():
        FINS[(k, H)] = mk("%s%d" % (k, H), H, top, rear, conv)


def nm(k, H):
    return "%s%d" % (k, H)


def hr(k, H, tgt, mode):
    return sv.headroom(nm(k, H), tgt, mode)


def cupola_spl(k, H, o, mode, top_opt, lined):
    g = G[H]
    c, s = math.cos(g["th"]), math.sin(g["th"])
    ear = (0.0, -g["a0"] - 1000.0, H + sv.EAR_UP)
    am = a_out(g, 0.5 * H)
    parts = []
    for f in o["fans"]:
        fan = sv.FANS[f["size"]]
        L = fan["dba"] + 50.0 * math.log10(max(f["r"], 1e-3)) + 10.0 * math.log10(f["n"])
        if f["face"] == "TOP":
            nv = (0.0, 0.0, 1.0) if top_opt == "flat top" else (0.0, math.sin(math.radians(45)), math.cos(math.radians(45)))
            dB, d = sv.directivity(nv, (0.0, sv.B_CORE_Y, H), ear)
            parts.append(L + sv.TONE[mode] + dB - 20.0 * math.log10(d))
            continue
        a = math.radians(sv.FACES[f["face"]])
        nv = (c * math.cos(a), c * math.sin(a), s)
        dB, d = sv.directivity(nv, (am * math.cos(a), am * math.sin(a), 0.5 * H), ear)
        lvl = L + (0.0 if f["face"] == "F" else sv.TONE[mode]) + dB - 20.0 * math.log10(d)
        if f["face"] == "F" and lined:
            lvl -= 6.0
        parts.append(lvl)
    return 10.0 * math.log10(sum(10 ** (v / 10.0) for v in parts))


def lens(d, r1, r2):
    if d >= r1 + r2:
        return 0.0
    a = r1 * r1 * math.acos((d * d + r1 * r1 - r2 * r2) / (2 * d * r1))
    b = r2 * r2 * math.acos((d * d + r2 * r2 - r1 * r1) / (2 * d * r2))
    return a + b - 0.5 * math.sqrt((-d + r1 + r2) * (d + r1 - r2) * (d - r1 + r2) * (d + r1 + r2))


# ================================================================ output
P("# Joint check: Hex Cupola shell + Center Hot Core / Hybrid rear-and-top exhaust (owner notes, 2026-12-12)")
P("Ordinary commercial hardware only. No claim text. First-pass lumped screens, not CFD or prototype data. Every figure carries a tag.")
P("Inputs read from console_amphitheater_vortex_study.py (fan curves, 20.0 Pa dense fins, 30% dust, heat split 250/30/35/20/15 W, limits SoC 95.0 C, VRM 105.0 C, PSU 90.0 C, NVMe 70.0 C, targets 50.0 C at 350 W and 55.0 C at 420 W and 500 W) and console_polyhedra_vertex_sweep.py (Hex Cupola unit shape: base circumradius 1, top 0.6, height 0.75, flat front face, 20.0 mm base slab, 140 mm filter disk, 100 x 110 mm tray).")

P("")
P("## 0. Calibration against the prior Hybrid taller")
o0 = sv.evaluate("H-tall", True, "none", 1.0)
P("Prior H-tall (S4 155.76 mm, vertical walls) rebuilt here [MODELED]: headroom at 50.0 C %.1f W (prior 993.1 W), shrouded %.1f W (prior 1065.6 W), 55.0 C %.1f W (prior 1180.6 W)."
  % (sv.headroom("H-tall", 50.0, "none"), sv.headroom("H-tall", 50.0, "shrouded"), sv.headroom("H-tall", 55.0, "none")))

P("")
P("## 1. Cupola geometry (same footprint, three heights) [DERIVED]")
P("Unit shape scaled so the 138.0 mm variant is the sweep shape: base circumradius %.3f mm, top %.3f mm (ratio 0.6), wall %.1f mm [ASSUMED]. The 145.0 and 150.0 mm variants stretch only the height." % (R_B, R_B * TOP_RATIO, WALL_T))
P("")
P("| Height | Base flat-to-flat x vertex-to-vertex | Top flat-to-flat | Wall tilt from vertical | Slant length | Volume | Shelf margin (150.0 mm) | Centroid height | Tip angle |")
P("|---|---|---|---|---|---|---|---|---|")
for H in HS:
    g = G[H]
    P("| %.1f mm | %.3f x %.3f mm | %.3f mm | %.4f deg | %.3f mm | %.4f L | %+.1f mm | %.3f mm | %.4f deg |" % (H, g["ftf"], 2 * R_B, g["top_ftf"], math.degrees(g["th"]), g["slant"], g["vol"], SHELF - H, g["zc"], g["tip"]))
P("")
P("- Quoted earlier: 7.98 L and 69.4 deg [MODELED, voxel sweep]. Exact-geometry volume at 138.0 mm is %.4f L (gap %.4f L) and uniform-solid tip angle %.4f deg (gap %+.4f deg from 69.4) [DERIVED]." % (G[138.0]["vol"], 7.98 - G[138.0]["vol"], G[138.0]["tip"], G[138.0]["tip"] - 69.4))

P("")
P("## 2. Vertical Z-stack at the core center (under the flat top)")
P("Explicit bottom-up pieces [ASSUMED]: feet %.1f, underside bay (140 mm filter 10.0 mm, tray 9.0 mm side by side) %.1f, base plate with pad channel %.1f, PCB %.1f, TIM pad %.1f, vapor chamber %.1f (liquid cold-plate option %.1f), fan-to-roof clearance %.1f, 45 deg rear louver grille %.1f, roof %.1f = %.1f mm without fan and fins [DERIVED]." % (STK["feet"], STK["bay"], STK["plate"], STK["pcb"], STK["pad"], STK["vc"], COLD_PLATE, STK["clr"], STK["louver"], STK["roof"], sum(STK.values())))
P("Locked rule from the prior study [DERIVED]: shell height minus %.2f mm non-zone, fin + fan + 10.0 mm gap must fit the zone. The explicit pieces are %.2f mm lighter than the locked rule, so the true fin height lies between the two columns." % (sv.STACK_ABOVE, sv.STACK_ABOVE + 10.0 - sum(STK.values())))
P("")
P("| Height | Top fan | Fin height, locked rule | Fin height, locked rule + 3.0 mm regained | Fin height, locked rule + 6.0 mm regained | Fin height, explicit, vapor chamber | Fin height, explicit, cold plate | Design cap |")
P("|---|---|---|---|---|---|---|---|")
for H in HS:
    for fan, lab in ((25.0, "25 mm std"), (15.0, "15 mm slim")):
        lk = fin_avail(H, fan, "locked")
        ex = fin_avail(H, fan, "explicit")
        P("| %.1f mm | %s | %.2f mm (%+.2f vs 60.0) | %.2f mm | %.2f mm | %.2f mm | %.2f mm | 60.0 mm |" % (H, lab, lk, lk - FIN_CAP, lk + 3.0, lk + 6.0, ex, ex - (COLD_PLATE - STK["vc"])))
P("- Regained 3.0 to 6.0 mm is the aerogel barrier the top face no longer carries now that the charger is a slide-out tray [DERIVED from the prior study, not applied to the thermal runs below].")
P("- Top flat inner width %.3f mm / %.3f mm / %.3f mm against the 144.0 mm frame of the 140 mm fan (same at all heights): margin %.3f mm [DERIVED]." % (G[138.0]["top_ftf"] - 2 * WALL_T, G[145.0]["top_ftf"] - 2 * WALL_T, G[150.0]["top_ftf"] - 2 * WALL_T, G[138.0]["top_ftf"] - 2 * WALL_T - 144.0))

P("")
P("### 2.1 Rear exhaust fans on the sloped rear facets (slab %.1f mm, wall %.1f mm, fin ring radius %.1f mm, air gap %.1f mm to the fan face)" % (SLAB, WALL_T, RING_R, sv.WALL_GAP))
P("")
P("| Height | Fan | Frame | Slant room left (6.0 mm top margin) | Facet width at fan top vs frame | Fan face to fin ring radial margin | Outboard bulge needed | Ring radius that would fit | Verdict |")
P("|---|---|---|---|---|---|---|---|---|")
RF = {}
for H in HS:
    g = G[H]
    c = math.cos(g["th"])
    for D in (92, 80):
        f = D + 4.0
        stop = SLAB / c + f
        room = g["slant"] - stop - 6.0
        wtop = R_B - (1 - TOP_RATIO) * R_B * stop / g["slant"]
        zft = SLAB + f * c
        rad = a_in(g, zft) - FAN_T * c - sv.B_CORE_Y - RING_R - sv.WALL_GAP
        bulge = max(0.0, -rad) / c
        RF[(H, D)] = (room, wtop - f, rad, bulge)
        v = "fits direct" if (room >= 0 and wtop >= f and rad >= 0) else ("fits with outboard bulge" if (room >= 0 and wtop >= f) else "does not fit")
        P("| %.1f mm | %d mm | %.1f mm | %+.3f mm | %.3f mm vs %.1f mm (%+.3f mm) | %+.3f mm | %.3f mm | %.3f mm | %s |" % (H, D, f, room, wtop, f, wtop - f, rad, bulge, RING_R + rad, v))
P("- Front tech zone (45.0 mm) margin at mid-height, core center y = +10.0 mm: " + "; ".join("%.1f mm: %+.3f mm" % (H, a_in(G[H], 0.5 * H) + sv.B_CORE_Y - RING_R - sv.FRONT_ZONE) for H in HS) + " [DERIVED].")

# ---------------------------------------------------------------- thermal
P("")
P("## 3. Joint thermal and airflow (20.0 Pa dense stack, mesh and intake 30% clogged, hottest-branch rule, full speed)")
P("Cupola vent area per facet from slant length and facet width [DERIVED]; wall K scaled by (locked vertical wall area / facet area)^2. Configs: P = std 25 mm top fan + 3 x 92 rear (locked stack rule, conservative); S = slim 15 mm top fan (derated curve, 0.80 x pressure, 0.85 x flow [ASSUMED]); R = 3 x 80 mm rear; U = explicit stack, fin 60.0 mm (upper bracket).")
P("")
P("| Config | Height | Fin height | Flow shrouded | Headroom 50.0 C | Headroom 50.0 C shrouded | Headroom 55.0 C | Headroom 55.0 C shrouded |")
P("|---|---|---|---|---|---|---|---|")
HRS = {}
for k in ("P", "S", "R", "U"):
    for H in HS:
        v = [hr(k, H, t, m) for t in (50.0, 55.0) for m in ("none", "shrouded")]
        HRS[(k, H)] = v
        o = sv.evaluate(nm(k, H), True, "shrouded", 1.0)
        P("| %s | %.1f mm | %.2f mm | %.3f L/s | %.1f W | %.1f W | %.1f W | %.1f W |" % (k, H, FINS[(k, H)], o["Qtot"] * 1000, v[0], v[1], v[2], v[3]))
P("")
P("### 3.1 Component temperatures with underside pads, shrouded, full speed [MODELED]")
P("")
P("| Config | Height | Power | SoC (95.0 C) | VRM (105.0 C) | PSU (90.0 C) | NVMe (70.0 C) | Hottest exhaust branch | Target | Over limit |")
P("|---|---|---|---|---|---|---|---|---|---|")
TMP = {}
for k in ("P", "S", "U"):
    for H in HS:
        for pw in (350.0, 420.0, 500.0):
            o = sv.evaluate(nm(k, H), True, "shrouded", 1.0, None, pw)
            h = o["hot"]
            tgt = 50.0 if pw == 350.0 else 55.0
            bad = [x for x in sv.LIMIT if h[x] > sv.LIMIT[x]] + (["EXHAUST"] if o["Thot"] > tgt else [])
            TMP[(k, H, pw)] = (h, o["Thot"])
            P("| %s | %.1f mm | %.0f W | %.2f C | %.2f C | %.2f C | %.2f C | %.2f C | %.1f C | %s |" % (k, H, pw, h["SOC"], h["VRM"], h["PSU"], h["NVME"], o["Thot"], tgt, ", ".join(bad) or "none"))
P("")
P("SoC at 500 W without pads (config P, shrouded) [MODELED]: " + "; ".join("%.1f mm: %.2f C" % (H, sv.evaluate(nm("P", H), True, "shrouded", 1.0, None, 500.0, False)["hot"]["SOC"]) for H in HS) + ".")

# ---------------------------------------------------------------- acoustics
P("")
P("## 4. Noise ranking at the 1 m front seat, 350 W dusty, slowest speed that holds 50.0 C and all part limits")
P("Same fan-law, directivity and 1/r rules as the locked study; cupola walls tilt up, so every facet normal is tilted by the wall angle; ear 300.0 mm above the top [ASSUMED]. Relative ranking, not a meter reading.")
P("")
P("| Config | Height | Mode | Speed | Straight front intake, flat top | Straight, 45 deg rear louvers | Lined 90 deg bend, flat top | Lined bend + 45 deg rear louvers |")
P("|---|---|---|---|---|---|---|---|")
NZ = {}
for k, mode in (("P", "none"), ("P", "shrouded"), ("S", "none"), ("S", "shrouded"), ("R", "shrouded")):
    for H in HS:
        if True:
            r = sv.min_speed(nm(k, H), mode)
            if r is None:
                P("| %s | %.1f mm | %s | misses 350 W at full speed | - | - | - | - |" % (k, H, mode))
                continue
            o = sv.evaluate(nm(k, H), True, mode, r)
            v = [cupola_spl(k, H, o, mode, t, l) for l in (False, True) for t in ("flat top", "45 deg")]
            NZ[(k, H, mode)] = (r, v)
            P("| %s | %.1f mm | %s | %.4f | %.2f dBA | %.2f dBA | %.2f dBA | %.2f dBA |" % (k, H, mode, r, v[0], v[1], v[2], v[3]))
P("- Prior Hybrid taller at 155.76 mm, shrouded: 4.38 dBA straight, 1.90 dBA lined bend [MODELED, prior study]. All cupola rows sit at or near the %.2f minimum stable speed, so the ranking is set by fan count, directivity and the lined bend." % sv.R_MIN)

# ---------------------------------------------------------------- stability and underside
P("")
P("## 5. Stability and underside fit (filter disk 140.0 mm, tray 100.0 x 110.0 mm, slab 20.0 mm)")
P("")
P("| Height | Tip angle (uniform solid) | Inradius at 20.0 mm slab | Tray rear edge y | Filter center for max gap | Filter-to-tray gap (max) | Spare vs 45.0 mm | Gap with filter under the core (y = +10.0) | Filter offset from core center | Share of fin ring over filter |")
P("|---|---|---|---|---|---|---|---|---|---|")
for H in HS:
    g = G[H]
    a20 = a_out(g, SLAB)
    yf = a20 - FILT_R
    gap = (yf - FILT_R) - (-a20 + TRAY_D)
    g10 = (sv.B_CORE_Y - FILT_R) - (-a20 + TRAY_D)
    sh = lens(yf - sv.B_CORE_Y, RING_R, FILT_R) / (math.pi * RING_R ** 2)
    P("| %.1f mm | %.4f deg | %.3f mm | %.3f mm | %.3f mm | %.3f mm | %+.3f mm | %+.3f mm | %.3f mm | %.4f |" % (H, g["tip"], a20, -a20 + TRAY_D, yf, gap, gap - 45.0, g10, yf - sv.B_CORE_Y, sh))
P("- Tray rear edge reaches y = %.3f mm; the fin ring front edge is y = %.1f mm, so the tray runs under the front %.3f mm of the ring footprint at 138.0 mm [DERIVED]." % (-a_out(G[138.0], SLAB) + TRAY_D, sv.B_CORE_Y - RING_R, -a_out(G[138.0], SLAB) + TRAY_D - (sv.B_CORE_Y - RING_R)))

# ---------------------------------------------------------------- verdict values
P("")
P("## 6. Recommendation values")
for H in HS:
    p = HRS[("P", H)]
    s = HRS[("S", H)]
    P("- %.1f mm: config P fin %.2f mm, headroom 50.0 C %.1f W / shrouded %.1f W, 55.0 C %.1f W / shrouded %.1f W; config S fin %.2f mm, headroom 50.0 C shrouded %.1f W; rear 92 mm radial margin %+.3f mm (bulge %.3f mm), rear 80 mm %+.3f mm; shelf margin %+.1f mm [MODELED/DERIVED]." % (H, FINS[("P", H)], p[0], p[1], p[2], p[3], FINS[("S", H)], s[1], RF[(H, 92)][2], RF[(H, 92)][3], RF[(H, 80)][2], SHELF - H))

P("")
P("## Leftovers to watch (near-misses with exact gaps)")
LEFT = []
for H in HS:
    for D in (92, 80):
        room, wm, rad, bulge = RF[(H, D)]
        if rad < 0:
            LEFT.append("%d mm rear fan on the %.1f mm cupola: face is %.3f mm short of the %.1f mm air gap to the fin ring; needs a %.3f mm outboard bulge or a lower ring." % (D, H, -rad, sv.WALL_GAP, bulge))
    if FINS[("P", H)] < FIN_CAP:
        LEFT.append("%.1f mm cupola, locked stack rule: fin height %.2f mm is %.2f mm under the 60.0 mm design fin." % (H, FINS[("P", H)], FIN_CAP - FINS[("P", H)]))
g0 = G[138.0]
LEFT.append("Filter must sit %.3f mm behind the core center to keep %.3f mm of gap to the tray; centered under the core the tray overlaps it by %.3f mm (138.0 mm cupola)." % (a_out(g0, SLAB) - FILT_R - sv.B_CORE_Y, 2 * a_out(g0, SLAB) - 250.0, -((sv.B_CORE_Y - FILT_R) - (-a_out(g0, SLAB) + TRAY_D))))
for k in ("P", "S", "U"):
    for H in HS:
        for pw in (350.0, 420.0, 500.0):
            h, th = TMP[(k, H, pw)]
            mg = sv.LIMIT["SOC"] - h["SOC"]
            if mg < 6.0:
                LEFT.append("SoC at %.0f W, config %s, %.1f mm: %.2f C, margin %+.2f K to the 95.0 C limit." % (pw, k, H, h["SOC"], mg))
LEFT.append("Exact-geometry volume %.4f L vs the quoted 7.98 L (gap %.4f L); tip angle %.4f deg vs 69.4 deg (gap %+.4f deg)." % (g0["vol"], 7.98 - g0["vol"], g0["tip"], g0["tip"] - 69.4))
LEFT.append("150.0 mm cupola: shelf margin %.1f mm (zero)." % (SHELF - 150.0))
for l in LEFT:
    P("- " + l)
P("")
P("## Prototype bench checks")
P("- Print the cupola in the three heights; measure real wall tilt, rear fan seating, and fin ring clearance with calipers; measure a slim 140 x 15 mm fan P-Q curve and dBA at 30-100% PWM.")
P("- Flow-box and thermocouple the SoC lid, VRM, PSU hotspot and NVMe at 350 W, 420 W, 500 W with 30% filter loading; sound meter at 1 m for straight vs lined front bend and flat vs 45 deg louver top.")
P("- Duct test for the filter moved behind the core center: measure intake pressure loss with the tray fully inserted and detached.")
P("")
P("Runtime %.2f s" % (time.time() - T0))
print("\n".join(OUT))
