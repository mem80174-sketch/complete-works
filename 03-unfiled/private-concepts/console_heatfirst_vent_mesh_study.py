#!/usr/bin/env python3
"""Heat-first follow-up: exhaust wall count (3/4/5/6), vent band height, ceiling slope
(8 vs 12 deg), and filter media inside tool-free pop-out magnetic vent cartridges.
the project - dock-free hexagon console. Private. C-tier ordinary physics only.
Builds on private-concepts/console_airflow_louver_study.py (same geometry, air constants,
loss coefficients, Profile B low-center rising-outward ceiling).
First-pass loss-coefficient screen, not CFD, not a prototype test.
Tags: [PUBLISHED] literature value, [MODELED] model output, [DERIVED] from geometry/other values,
[ASSUMED] chosen input.
Run: python3 console_heatfirst_vent_mesh_study.py
"""
import math

# ---------------- Base chassis (unchanged from prior study) ----------------
T_WALL = 2.5
RHO_AIR = 1.165
CP_AIR = 1007.0
MU_AIR = 1.86e-5        # Pa s air near 30 C [ASSUMED, typical value]
VENT_FRACTION = 0.35    # open share of a screened intake face [ASSUMED, prior study]
CTRL_FACE_W = 170.0
FLAG_H_OUT = 120.0
SHELF_H = 150.0
IN_PER_MM = 1.0 / 25.4

F_OUT = CTRL_FACE_W * math.sqrt(3.0)
F_IN = F_OUT - 2 * T_WALL
S_OUT = F_OUT * math.tan(math.pi / 6)
S_IN = F_IN * math.tan(math.pi / 6)
APO_IN = F_IN / 2.0


def hex_area(F):
    return 6 * (F / 2.0) ** 2 * math.tan(math.pi / 6)


FOOT_OUT = hex_area(F_OUT)

INSUL_T = 3.0
LINER_T = 1.5
EDGE_GAP_TOP = 5.0
PLENUM_EDGE = 35.0
COMP_GAP_MIN = 10.0
BAND_TOP_MARGIN = 5.0
BAND_BOTTOM = 40.0
BOTTOM_OPEN_SHARE = 0.25

K90 = 1.10
K_EXH_SCREEN = 0.50
K_LOUVER_BASE = 0.30
K_LOUVER_DEFL = 0.40
K_INTAKE = 1.50         # intake incl. snap-out magnetic filter [ASSUMED, prior study]
K_CORE_SHARE = 1.00
BLADE_T = 1.2
PITCH = 8.0
LOUVER_DEG = 45.0
DT = 18.0

WALL_LABEL = {
    3: "3 walls (back + 2 rear-angled)",
    4: "4 walls (back + 2 rear-angled + 1 side)",
    5: "5 walls (all except front face)",
    6: "6 walls (all 6 perimeter sides)",
}
WALLS = [3, 4, 5, 6]


def qdyn(v):
    return 0.5 * RHO_AIR * v * v


def flow_m3s(q_w, dT=DT):
    return q_w / (CP_AIR * dT) / RHO_AIR


def flow_w(Q, dT=DT):
    return Q * RHO_AIR * CP_AIR * dT


# Core lump referenced to the prior intake definition (bottom + 3 front faces), fixed
A_FACE_PRIOR = S_OUT * FLAG_H_OUT / 100.0
A_INT_PRIOR = BOTTOM_OPEN_SHARE * FOOT_OUT / 100.0 + 3 * A_FACE_PRIOR * VENT_FRACTION
CORE_REF_DP = K_CORE_SHARE * qdyn(flow_m3s(350.0) / (A_INT_PRIOR / 1e4))
Q_REF = flow_m3s(350.0)


def chassis(extra_h):
    """Profile B geometry for a chassis whose outer height is 120.0 + extra_h mm."""
    h_out = FLAG_H_OUT + extra_h
    h_in = h_out - 2 * T_WALL
    top = h_in - INSUL_T - LINER_T - EDGE_GAP_TOP
    band = (top - BAND_TOP_MARGIN) - BAND_BOTTOM
    return dict(h_out=h_out, top=top, band=band)


def ceiling(theta_deg, extra_h):
    c = chassis(extra_h)
    rise = APO_IN * math.tan(math.radians(theta_deg))
    comp_top = c["top"] - PLENUM_EDGE - extra_h   # components unchanged; extra height goes to plenum
    lin_c = c["top"] - rise
    lin_w = c["top"]
    turn = 90.0 - theta_deg
    k_t = K90 * (turn / 90.0) ** 2
    gap_c = lin_c - comp_top
    gap_w = lin_w - comp_top
    return dict(rise=rise, gap_c=gap_c, gap_w=gap_w, k_t=k_t, turn=turn, band=c["band"], h_out=c["h_out"])


def sigma_louver(beta_deg):
    return math.cos(math.radians(beta_deg)) - BLADE_T / PITCH


def k_louver(beta_deg):
    return K_LOUVER_BASE + K_LOUVER_DEFL * (beta_deg / 90.0)


# ---------------- Filter media ----------------
# Fine monofilament nylon mesh, plain square weave [ASSUMED geometry within brief range]
NY_OPEN = [0.60, 0.65, 0.70]
NY_OPEN_NOM = 0.65
NY_WIRE = 0.10          # mm wire diameter [ASSUMED; opening ~0.3-0.5 mm at 60-70% open]
# Woven screen correlation, K_s on approach (gross) velocity:
# K_s = ((1 - a)^2 / a^2) * (10.76 / Re_b^0.8213 + 0.4537), Re_b = rho U0 b / mu
# [PUBLISHED form, Wu et al. / CES 2019 screen correlation as summarized; +/-30% stated accuracy]


def k_screen(a_open, v_gross, wire_mm):
    re_b = RHO_AIR * v_gross * (wire_mm / 1000.0) / MU_AIR
    if re_b <= 0:
        return 0.0, re_b
    f = 10.76 / re_b ** 0.8213 + 0.4537
    return ((1.0 - a_open) ** 2 / a_open ** 2) * f, re_b


# Open-cell reticulated filter foam, 6 mm thick, resistance at 1.5 m/s [PUBLISHED technical
# bulletin table, airclean.co.uk "Resistance to Airflow" 06/2018]: 10 PPI  - (n/a at 6 mm),
# 20 PPI 6 mm 7 Pa, 30 PPI 6 mm 12 Pa, 45 PPI 6 mm 18 Pa.
FOAM_T_MM = 6.0
FOAM_REF_V = 1.5
FOAM = {"20 PPI": 7.0, "30 PPI": 12.0, "45 PPI": 18.0}
FOAM_NOM = "30 PPI"


def foam_dp(v_gross, ppi):
    # Forchheimer form dP = a v + b v^2; split ASSUMED 50/50 linear/quadratic at the 1.5 m/s
    # reference point, scaled from the published 6 mm value.
    pref = FOAM[ppi]
    x = v_gross / FOAM_REF_V
    return pref * (0.5 * x + 0.5 * x * x)


MEDIA = ["A", "B60", "B65", "B70", "C20", "C30", "C45"]
MEDIA_LABEL = {
    "A": "A: open 45 deg louver, no exhaust mesh",
    "B60": "B: louver + nylon mesh 60% open",
    "B65": "B: louver + nylon mesh 65% open",
    "B70": "B: louver + nylon mesh 70% open",
    "C20": "C: louver + foam 20 PPI, 6 mm",
    "C30": "C: louver + foam 30 PPI, 6 mm",
    "C45": "C: louver + foam 45 PPI, 6 mm",
}


def intake_area(n_walls, band_mm):
    """Bottom intake (25% of footprint) + faces not used for exhaust, lower band below the
    exhaust band (BAND_BOTTOM tall) at 35% open [ASSUMED split: upper band exhaust, lower band intake]."""
    a_bottom = BOTTOM_OPEN_SHARE * FOOT_OUT / 100.0
    n_in_faces = 6 - n_walls
    a_face_low = S_OUT * BAND_BOTTOM / 100.0 * VENT_FRACTION
    return a_bottom + n_in_faces * a_face_low, a_bottom, n_in_faces * a_face_low


def model(Q, n_walls, theta, extra_h, band_scale, media, cart_frame_share=0.0):
    ce = ceiling(theta, extra_h)
    band = ce["band"] * band_scale
    a_gross = n_walls * S_OUT * band / 100.0 * (1.0 - cart_frame_share)   # cm2 cartridge window
    sig = sigma_louver(LOUVER_DEG)
    a_free = a_gross * sig
    v_exit = Q / (a_free / 1e4)
    dp_exh = (1.0 + k_louver(LOUVER_DEG)) * qdyn(v_exit)
    v_gross = Q / (a_gross / 1e4)
    dp_media = 0.0
    re_b = None
    if media.startswith("B"):
        a_open = int(media[1:]) / 100.0
        ks, re_b = k_screen(a_open, v_gross, NY_WIRE)
        dp_media = ks * qdyn(v_gross)
    elif media.startswith("C"):
        dp_media = foam_dp(v_gross, f"{media[1:]} PPI")
    a_int, a_bot, a_sides = intake_area(n_walls, band)
    v_in = Q / (a_int / 1e4)
    dp_int = K_INTAKE * qdyn(v_in)
    d_mid = max((ce["gap_c"] + ce["gap_w"]) / 2.0, 3.0)
    perim_mid = 6.0 * (S_IN / 2.0) / 1000.0
    v_pl = Q / (perim_mid * d_mid / 1000.0)
    dp_turn = ce["k_t"] * qdyn(v_pl)
    dp_core = CORE_REF_DP * (Q / Q_REF) ** 2
    total = dp_int + dp_core + dp_turn + dp_exh + dp_media
    return dict(band=band, a_gross=a_gross, a_free=a_free, v_exit=v_exit, v_gross=v_gross,
                exh=dp_exh, media=dp_media, intake=dp_int, core=dp_core, turn=dp_turn,
                total=total, a_int=a_int, a_bot=a_bot, a_sides=a_sides, re_b=re_b, ce=ce)


def headroom_w(budget, n_walls, theta, extra_h, band_scale, media, cart_frame_share=0.0):
    """Watts (18 K rise) at which system pressure equals the fixed budget. All terms ~ Q^2
    except screen Re dependence and foam linear term, so solve by bisection."""
    lo, hi = 1e-5, 1.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if model(mid, n_walls, theta, extra_h, band_scale, media, cart_frame_share)["total"] < budget:
            lo = mid
        else:
            hi = mid
    return flow_w(0.5 * (lo + hi))


def jet_dl(a2, v2, a1, v1):
    return 10.0 * math.log10((a2 / a1) * (v2 / v1) ** 8)


P = print


def main():
    P("# Heat-first vent, wall-count, band-height and filter-media study (dock-free hexagon)")
    P("Private. C-tier ordinary physics only. Loss-coefficient screen, not CFD, not a prototype test.")
    P("")
    c0 = chassis(0.0)
    P("## 0. Base and conventions")
    P(f"Regular hexagon: outer flat-to-flat {F_OUT:.1f} mm, face width {S_OUT:.1f} mm, outer height {FLAG_H_OUT:.1f} mm [DERIVED, prior study]. Highest liner underside {c0['top']:.1f} mm above inner floor; baseline exhaust band {BAND_BOTTOM:.0f} to {c0['top'] - BAND_TOP_MARGIN:.1f} mm = {c0['band']:.1f} mm tall [DERIVED, prior study].")
    P(f"Convention change vs section 8: section 8 took the gross exhaust window of each wall as the full face {A_FACE_PRIOR:.1f} cm^2 (face width x full {FLAG_H_OUT:.0f} mm outer height). This follow-up takes the gross window as face width x exhaust band height = {S_OUT:.1f} mm x {c0['band']:.1f} mm = {S_OUT * c0['band'] / 100:.2f} cm^2 per wall [DERIVED], so band-height changes can be modeled. Absolute Pa values here are therefore higher than section 8 and are only compared within this section.")
    P(f"Intake: bottom intake {BOTTOM_OPEN_SHARE} of footprint [ASSUMED, prior]. Faces NOT used as exhaust keep their lower band (0 to {BAND_BOTTOM:.0f} mm above inner floor) as screened intake at {VENT_FRACTION} open [ASSUMED split]; faces used as exhaust use their upper band as exhaust and their lower band as solid wall or ports.")
    P(f"Core lump scales with flow squared from the prior fixed value {CORE_REF_DP:.4f} Pa at 350 W / 18 K [MODELED]. Louvers: 45 deg downward, overlap 1.1, open ratio {sigma_louver(LOUVER_DEG):.4f}, K extra {k_louver(LOUVER_DEG):.4f} [DERIVED/MODELED, prior pick].")
    P(f"Airflow at 18 K rise [MODELED]: 350 W = {flow_m3s(350.0) * 1000:.3f} L/s; 400 W = {flow_m3s(400.0) * 1000:.3f} L/s.")
    P("")
    P("Intake area by exhaust wall count [DERIVED]:")
    P("")
    P("| Exhaust walls | Non-exhaust faces used as lower-band intake | Bottom intake [DERIVED] | Side/front lower-band intake [DERIVED] | Total intake free area [DERIVED] |")
    P("|---|---|---|---|---|")
    for n in WALLS:
        a, b, s = intake_area(n, c0["band"])
        P(f"| {WALL_LABEL[n]} | {6 - n} | {b:.2f} cm^2 | {s:.2f} cm^2 | {a:.2f} cm^2 |")
    P("")

    # Budget: prior pick = 3 walls, 45 deg louver, no exhaust mesh, 8 deg, baseline band
    BUD = model(flow_m3s(350.0), 3, 8.0, 0.0, 1.0, "A")
    budget = BUD["total"]
    P(f"Fixed fan pressure / noise budget [MODELED]: system pressure of the section 8 pick re-based on the band convention: 3 walls, 45 deg louver, no exhaust mesh, Profile B 8 deg, baseline band, 350 W / 18 K = {budget:.4f} Pa (intake {BUD['intake']:.4f}, core {BUD['core']:.4f}, turn {BUD['turn']:.4f}, exhaust {BUD['exh']:.4f}). Headroom = load at 18 K rise where a configuration reaches this same system pressure.")
    P("")

    # ---------------- 1 ----------------
    P("## 1. Wall-count sweep, heat-first (45 deg louver cartridge, no exhaust mesh, Profile B 8 deg, baseline band)")
    P("")
    P("| Exhaust walls | Band height [DERIVED] | Free exhaust area [MODELED] | 350 W / 18 K exit speed [MODELED] | 350 W / 18 K system pressure [MODELED] | vs 3 walls [MODELED] | 400 W / 18 K exit speed [MODELED] | 400 W / 18 K system pressure [MODELED] | Headroom at budget, 18 K [MODELED] | Exit jet level vs 3 walls, 350 W [MODELED] |")
    P("|---|---|---|---|---|---|---|---|---|---|")
    for n in WALLS:
        s3 = model(flow_m3s(350.0), n, 8.0, 0.0, 1.0, "A")
        s4 = model(flow_m3s(400.0), n, 8.0, 0.0, 1.0, "A")
        hw = headroom_w(budget, n, 8.0, 0.0, 1.0, "A")
        dl = jet_dl(s3["a_free"], s3["v_exit"], BUD["a_free"], BUD["v_exit"])
        P(f"| {WALL_LABEL[n]} | {s3['band']:.2f} mm | {s3['a_free']:.2f} cm^2 | {s3['v_exit']:.4f} m/s | {s3['total']:.4f} Pa | {s3['total'] - budget:+.4f} Pa ({(s3['total'] / budget - 1) * 100:+.2f}%) | {s4['v_exit']:.4f} m/s | {s4['total']:.4f} Pa | {hw:.1f} W ({hw - 350.0:+.1f} W vs 350 W) | {dl:+.2f} dB |")
    P("")
    P("Pressure split at 350 W / 18 K [MODELED]:")
    P("")
    P("| Exhaust walls | Intake [MODELED] | Core [MODELED] | Ceiling turn [MODELED] | Exhaust incl. louver [MODELED] | Total [MODELED] |")
    P("|---|---|---|---|---|---|")
    for n in WALLS:
        s = model(flow_m3s(350.0), n, 8.0, 0.0, 1.0, "A")
        P(f"| {n} | {s['intake']:.4f} Pa | {s['core']:.4f} Pa | {s['turn']:.4f} Pa | {s['exh']:.4f} Pa | {s['total']:.4f} Pa |")
    P("")

    # ---------------- 2 ----------------
    P("## 2. Vent band height / sizing sweep and ceiling slope (45 deg louver, no exhaust mesh)")
    c12 = ceiling(12.0, 125.76 - 120.0)
    c8 = ceiling(8.0, 0.0)
    P(f"12 deg needs outer height 125.76 mm [DERIVED, prior study]; its wall-side liner rises by {125.76 - 120.0:.2f} mm, so its baseline band = {c12['band']:.2f} mm vs {c8['band']:.2f} mm at 8 deg / 120.0 mm [DERIVED]. Center gap: 8 deg {c8['gap_c']:.2f} mm; 12 deg {c12['gap_c']:.2f} mm [DERIVED]. K_turn: 8 deg {c8['k_t']:.4f}; 12 deg {c12['k_t']:.4f} [MODELED].")
    P(f"Shelf check: 125.76 mm vs shelf {SHELF_H:.0f} mm [ASSUMED shelf].")
    P("Taller bands extend DOWNWARD into the 40 mm lower zone (ports/structure), so on faces that also serve as intake the lower intake band shrinks by the same amount; faces used as exhaust lose no intake.")
    P("")
    cases = [("8 deg / 120.0 mm", 8.0, 0.0), ("12 deg / 125.76 mm", 12.0, 125.76 - 120.0)]
    scales = [1.0, 1.25, 1.50]
    for cname, th, eh in cases:
        P(f"### {cname}, 350 W / 18 K")
        P("| Exhaust walls | Band | Band height [DERIVED] | Free exhaust area [MODELED] | Exit speed [MODELED] | System pressure [MODELED] | vs 3 walls baseline band [MODELED] | 400 W / 18 K system pressure [MODELED] | Headroom at budget, 18 K [MODELED] | Lower-zone room left below band [DERIVED] |")
        P("|---|---|---|---|---|---|---|---|---|---|")
        ref3 = model(flow_m3s(350.0), 3, th, eh, 1.0, "A")["total"]
        for n in WALLS:
            for sc in scales:
                s = model(flow_m3s(350.0), n, th, eh, sc, "A")
                s4 = model(flow_m3s(400.0), n, th, eh, sc, "A")
                hw = headroom_w(budget, n, th, eh, sc, "A")
                left = BAND_BOTTOM - (s["band"] - ceiling(th, eh)["band"])
                lab = "baseline" if sc == 1.0 else f"+{(sc - 1) * 100:.0f}%"
                P(f"| {n} | {lab} | {s['band']:.3f} mm | {s['a_free']:.2f} cm^2 | {s['v_exit']:.4f} m/s | {s['total']:.4f} Pa | {s['total'] - ref3:+.4f} Pa ({(s['total'] / ref3 - 1) * 100:+.2f}%) | {s4['total']:.4f} Pa | {hw:.1f} W | {left:.3f} mm |")
        P("")

    # ---------------- 3 ----------------
    P("## 3. Filter media inside tool-free pop-out magnetic vent cartridges")
    P(f"Nylon mesh [ASSUMED]: plain weave, wire {NY_WIRE} mm [ASSUMED, set so openings land near 0.3-0.5 mm], open area 60/65/70%; screen loss K_s = ((1-a)^2/a^2) x (10.76/Re_b^0.8213 + 0.4537) on gross approach velocity [PUBLISHED correlation form].")
    for a_open in NY_OPEN:
        pitch = NY_WIRE / (1.0 - math.sqrt(a_open))
        P(f"- Nylon {a_open * 100:.0f}% open: pitch {pitch:.4f} mm, opening {pitch - NY_WIRE:.4f} mm [DERIVED].")
    P(f"Foam [PUBLISHED bulletin, 6 mm at 1.5 m/s]: 20 PPI {FOAM['20 PPI']} Pa, 30 PPI {FOAM['30 PPI']} Pa, 45 PPI {FOAM['45 PPI']} Pa. Scaled to cartridge face velocity with a Forchheimer split 50/50 linear/quadratic at 1.5 m/s [ASSUMED split]. Foam open-cell porosity is high, but its flow resistance is set by pore size, so the brief's 20-35% figure is read here as effective flow openness, not porosity.")
    P("Cartridge frame: modeled first with no extra frame blockage (same window as section 8 louvers); a frame-loss sensitivity follows.")
    P("")
    P("### Media loss alone at the cartridge, 350 W / 18 K, 8 deg, baseline band [MODELED]")
    P("")
    P("| Media | " + " | ".join(f"{n} walls: face velocity / media loss / K_s or Re_b" for n in (3, 5, 6)) + " |")
    P("|---|---|---|---|")
    for m in MEDIA:
        cells = []
        for n in (3, 5, 6):
            s = model(flow_m3s(350.0), n, 8.0, 0.0, 1.0, m)
            extra = ""
            if m.startswith("B"):
                a_open = int(m[1:]) / 100.0
                ks, re_b = k_screen(a_open, s["v_gross"], NY_WIRE)
                extra = f" / K_s {ks:.4f}, Re_b {re_b:.2f}"
            cells.append(f"{s['v_gross']:.4f} m/s / {s['media']:.4f} Pa{extra}")
        P(f"| {MEDIA_LABEL[m]} | " + " | ".join(cells) + " |")
    P("")
    for cname, th, eh in cases:
        for q in (350.0, 400.0):
            P(f"### System pressure, {q:.0f} W / 18 K, {cname}, baseline band [MODELED]")
            P("| Media | " + " | ".join(f"{n} walls" for n in WALLS) + " |")
            P("|---|---|---|---|---|")
            for m in MEDIA:
                cells = [MEDIA_LABEL[m]]
                for n in WALLS:
                    s = model(flow_m3s(q), n, th, eh, 1.0, m)
                    cells.append(f"{s['total']:.4f} Pa")
                P("| " + " | ".join(cells) + " |")
            P("")
    P("### Headroom at the fixed budget (18 K rise), baseline band [MODELED]")
    P("")
    for cname, th, eh in cases:
        P(f"{cname}:")
        P("")
        P("| Media | " + " | ".join(f"{n} walls" for n in WALLS) + " |")
        P("|---|---|---|---|---|")
        for m in MEDIA:
            cells = [MEDIA_LABEL[m]]
            for n in WALLS:
                cells.append(f"{headroom_w(budget, n, th, eh, 1.0, m):.1f} W")
            P("| " + " | ".join(cells) + " |")
        P("")
    P("### Headroom at the fixed budget (18 K rise), taller bands, 8 deg / 120.0 mm [MODELED]")
    P("")
    for sc in (1.25, 1.50):
        P(f"Band +{(sc - 1) * 100:.0f}%:")
        P("")
        P("| Media | " + " | ".join(f"{n} walls" for n in WALLS) + " |")
        P("|---|---|---|---|---|")
        for m in ("A", "B65", "C30"):
            cells = [MEDIA_LABEL[m]]
            for n in WALLS:
                cells.append(f"{headroom_w(budget, n, 8.0, 0.0, sc, m):.1f} W")
            P("| " + " | ".join(cells) + " |")
        P("")
    P("### Does 5 or 6 walls with fine nylon mesh beat 3 walls without mesh? (baseline band) [MODELED]")
    P("")
    P("| Ceiling | Mesh | Reference: 3 walls, A, system 350 W [MODELED] | 5 walls + mesh, 350 W [MODELED] | 6 walls + mesh, 350 W [MODELED] | 5 walls + mesh beats 3 walls A | 6 walls + mesh beats 3 walls A | Headroom 3 walls A [MODELED] | Headroom 5 walls + mesh [MODELED] | Headroom 6 walls + mesh [MODELED] |")
    P("|---|---|---|---|---|---|---|---|---|---|")
    for cname, th, eh in cases:
        ref = model(flow_m3s(350.0), 3, th, eh, 1.0, "A")["total"]
        hr = headroom_w(budget, 3, th, eh, 1.0, "A")
        for m in ("B60", "B65", "B70"):
            s5 = model(flow_m3s(350.0), 5, th, eh, 1.0, m)["total"]
            s6 = model(flow_m3s(350.0), 6, th, eh, 1.0, m)["total"]
            h5 = headroom_w(budget, 5, th, eh, 1.0, m)
            h6 = headroom_w(budget, 6, th, eh, 1.0, m)
            P(f"| {cname} | {m[1:]}% open | {ref:.4f} Pa | {s5:.4f} Pa ({(s5 / ref - 1) * 100:+.2f}%) | {s6:.4f} Pa ({(s6 / ref - 1) * 100:+.2f}%) | {'yes' if s5 < ref else 'no'} | {'yes' if s6 < ref else 'no'} | {hr:.1f} W | {h5:.1f} W | {h6:.1f} W |")
    P("")
    P("### Foam / fabric choking vs open louver on the same wall count, 350 W / 18 K, 8 deg, baseline band [MODELED]")
    P("")
    P("| Exhaust walls | A system [MODELED] | B65 system (change) | C20 system (change) | C30 system (change) | C45 system (change) |")
    P("|---|---|---|---|---|---|")
    for n in WALLS:
        sa = model(flow_m3s(350.0), n, 8.0, 0.0, 1.0, "A")["total"]
        cells = [f"{sa:.4f} Pa"]
        for m in ("B65", "C20", "C30", "C45"):
            s = model(flow_m3s(350.0), n, 8.0, 0.0, 1.0, m)["total"]
            cells.append(f"{s:.4f} Pa ({(s / sa - 1) * 100:+.2f}%)")
        P(f"| {n} | " + " | ".join(cells) + " |")
    P("")
    P("### Cartridge frame sensitivity: frame rails take 10% of the cartridge window [ASSUMED], 350 W / 18 K, 8 deg, baseline band [MODELED]")
    P("")
    P("| Media | " + " | ".join(f"{n} walls, no frame loss / 10% frame loss" for n in WALLS) + " |")
    P("|---|---|---|---|---|")
    for m in ("A", "B65", "C30"):
        cells = [MEDIA_LABEL[m]]
        for n in WALLS:
            s0 = model(flow_m3s(350.0), n, 8.0, 0.0, 1.0, m)["total"]
            s1 = model(flow_m3s(350.0), n, 8.0, 0.0, 1.0, m, 0.10)["total"]
            cells.append(f"{s0:.4f} / {s1:.4f} Pa")
        P("| " + " | ".join(cells) + " |")
    P("")

    # ---------------- 4 ----------------
    P("## 4. Combined candidates for heat-first + pop-out easy clean (18 K rise) [MODELED]")
    P("")
    P("| Candidate | Free exhaust area | 350 W exit speed | 350 W system | 400 W system | Headroom at budget |")
    P("|---|---|---|---|---|---|")
    cands = [
        ("3 walls, A, 8 deg, baseline band", 3, 8.0, 0.0, 1.0, "A"),
        ("5 walls, A, 8 deg, baseline band", 5, 8.0, 0.0, 1.0, "A"),
        ("5 walls, B65, 8 deg, baseline band", 5, 8.0, 0.0, 1.0, "B65"),
        ("5 walls, B65, 8 deg, +25% band", 5, 8.0, 0.0, 1.25, "B65"),
        ("5 walls, B65, 8 deg, +50% band", 5, 8.0, 0.0, 1.50, "B65"),
        ("5 walls, A, 8 deg, +25% band", 5, 8.0, 0.0, 1.25, "A"),
        ("5 walls, A, 8 deg, +50% band", 5, 8.0, 0.0, 1.50, "A"),
        ("5 walls, B65, 12 deg, baseline band", 5, 12.0, 5.76, 1.0, "B65"),
        ("5 walls, B65, 12 deg, +25% band", 5, 12.0, 5.76, 1.25, "B65"),
        ("5 walls, A, 12 deg, baseline band", 5, 12.0, 5.76, 1.0, "A"),
        ("6 walls, A, 8 deg, baseline band", 6, 8.0, 0.0, 1.0, "A"),
        ("6 walls, B65, 8 deg, baseline band", 6, 8.0, 0.0, 1.0, "B65"),
        ("6 walls, B65, 8 deg, +50% band", 6, 8.0, 0.0, 1.50, "B65"),
        ("6 walls, B65, 12 deg, +25% band", 6, 12.0, 5.76, 1.25, "B65"),
        ("4 walls, B65, 8 deg, baseline band", 4, 8.0, 0.0, 1.0, "B65"),
        ("5 walls, C30, 8 deg, baseline band", 5, 8.0, 0.0, 1.0, "C30"),
        ("6 walls, C30, 8 deg, +50% band", 6, 8.0, 0.0, 1.50, "C30"),
    ]
    for lab, n, th, eh, sc, m in cands:
        s = model(flow_m3s(350.0), n, th, eh, sc, m)
        s4 = model(flow_m3s(400.0), n, th, eh, sc, m)
        hw = headroom_w(budget, n, th, eh, sc, m)
        P(f"| {lab} | {s['a_free']:.2f} cm^2 | {s['v_exit']:.4f} m/s | {s['total']:.4f} Pa | {s4['total']:.4f} Pa | {hw:.1f} W |")
    P("")
    P("Leftovers to watch: pop-out cartridge retention (magnets + click detents) must seal so air does not bypass the louver; bypass would leak dust paths. Side faces in the 4/5/6 wall layouts also carry the shallow recessed controller rails' former positions; dock-free shell leaves them free, but ports (USB-C play-and-charge, unified accessory ports) may sit on side or rear-angled faces and cut band area. Wind-blown dust and dust loading of mesh over months are not modeled. Foam scaling split is assumed. Needs CFD or a thermal and dust prototype before any performance figure is stated publicly.")


if __name__ == "__main__":
    main()
