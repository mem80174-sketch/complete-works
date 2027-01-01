#!/usr/bin/env python3
"""Airflow, ceiling-slope, exhaust-wall and anti-dust louver sizing check.
the project - dock-free hexagon console. Private. C-tier ordinary physics only.
Builds on private-concepts/chassis_sizing_study.py geometry and air constants.
First-pass engineering screen (loss-coefficient model), not CFD, not a prototype test.
Tags: [PUBLISHED] literature value, [MODELED] model output, [DERIVED] from geometry/other values,
[ASSUMED] chosen input.
Run: python3 console_airflow_louver_study.py
"""
import math

# ---------------- Base chassis (from chassis_sizing_study.py) ----------------
T_WALL = 2.5            # mm shell wall [ASSUMED, prior study]
RHO_AIR = 1.165         # kg/m3 air near 30 C [ASSUMED, prior study]
CP_AIR = 1007.0         # J/kgK [ASSUMED, prior study]
VENT_FRACTION = 0.35    # open share of a screened vented face [ASSUMED, prior study]
LOADS_W = [250.0, 300.0, 350.0]   # sustained thermal envelope [ASSUMED, project requirement]
DTS = [18.0, 22.0]      # K air rise cases for this run [ASSUMED, task brief]
CTRL_FACE_W = 170.0     # mm side face [ASSUMED, prior study]
FLAG_H_OUT = 120.0      # mm outer height [ASSUMED, prior study]
SHELF_H = 150.0         # mm shelf height [ASSUMED, prior study]
IN_PER_MM = 1.0 / 25.4

F_OUT = CTRL_FACE_W * math.sqrt(3.0)          # outer flat-to-flat [DERIVED]
F_IN = F_OUT - 2 * T_WALL                     # [DERIVED]
H_IN = FLAG_H_OUT - 2 * T_WALL                # internal height [DERIVED]
S_OUT = F_OUT * math.tan(math.pi / 6)         # outer face width [DERIVED]
S_IN = F_IN * math.tan(math.pi / 6)           # inner face width [DERIVED]
APO_IN = F_IN / 2.0                           # center to inner face midpoint [DERIVED]


def hex_area(F):
    return 6 * (F / 2.0) ** 2 * math.tan(math.pi / 6)


FOOT_OUT = hex_area(F_OUT)    # mm2 outer footprint [DERIVED]
PLAN_IN = hex_area(F_IN)      # mm2 internal plan [DERIVED]
VOL_IN_L = PLAN_IN * H_IN / 1e6

# ---------------- Plenum and component inputs ----------------
INSUL_T = 3.0           # mm insulation under top wireless charging deck [ASSUMED]
LINER_T = 1.5           # mm sloped ceiling liner thickness [ASSUMED]
EDGE_GAP_TOP = 5.0      # mm kept between liner and wall top edge, structure [ASSUMED]
PLENUM_EDGE = 35.0      # mm upper exhaust plenum depth at the perimeter walls, 0 deg [ASSUMED]
COMP_GAP_MIN = 10.0     # mm min gap, ceiling liner to top of tallest component [ASSUMED]
BAND_TOP_MARGIN = 5.0   # mm from liner underside down to top of exhaust band [ASSUMED]
BAND_BOTTOM = 40.0      # mm exhaust band bottom above inner floor (ports/structure below) [ASSUMED]
BOTTOM_OPEN_SHARE = 0.25  # bottom intake open share of footprint [ASSUMED, prior study]

# Loss coefficients, referenced to velocity at the stated area
K90 = 1.10              # sharp 90 deg turn, ceiling impingement to radial flow [ASSUMED]
K_EXH_SCREEN = 0.50     # screened exhaust, extra beyond exit velocity pressure [ASSUMED]
K_LOUVER_BASE = 0.30    # louver blade friction term [ASSUMED]
K_LOUVER_DEFL = 0.40    # louver downward deflection term, x (beta/90) [ASSUMED]
K_INTAKE = 1.50         # intake incl. snap-out magnetic filter, ref. intake open-area velocity [ASSUMED]
K_CORE_SHARE = 1.00     # heatsink fin stack + fan entry lump, in intake velocity pressures at 350 W / 18 K [ASSUMED]
BLADE_T = 1.2           # mm louver blade thickness [ASSUMED]
PITCH = 8.0             # mm louver vertical pitch [ASSUMED]
OVERLAPS = [1.0, 1.1]   # overlap / pitch [ASSUMED]; 1.0 = zero vertical line-of-sight limit

SLOPES = [0.0, 4.0, 8.0, 12.0, 16.0, 20.0]
LOUVERS = [30.0, 45.0, 60.0]
WALLS = [1, 2, 3]
WALL_LABEL = {1: "1 rear wall", 2: "2 rear-angled walls", 3: "3 rear walls (rear + 2 rear-angled)"}

# Ceiling choice used for sections (b)-(d); set after section (a)
SLOPE_PICK = 8.0
PROFILE_PICK = "B"


def qdyn(v):
    return 0.5 * RHO_AIR * v * v


def flow_m3s(q_w, dT):
    return q_w / (CP_AIR * dT) / RHO_AIR


def mm_in(x):
    return f"{x:.1f} mm ({x * IN_PER_MM:.2f} in)"


def top_limit():
    """Highest liner underside above inner floor [DERIVED]."""
    return H_IN - INSUL_T - LINER_T - EDGE_GAP_TOP


def geom(theta_deg, profile, plenum_edge=PLENUM_EDGE):
    """Heights above inner floor.
    Profile A: apex at center, held at top limit; wall-side liner lower by rise; exhaust band shrinks.
    Profile B: wall-side liner at top limit; center liner lower by rise; center gap shrinks."""
    rise = APO_IN * math.tan(math.radians(theta_deg))
    top = top_limit()
    comp_top = top - plenum_edge
    if profile == "A":
        lin_c, lin_w = top, top - rise
    else:
        lin_c, lin_w = top - rise, top
    band0 = (top - BAND_TOP_MARGIN) - BAND_BOTTOM
    band = (lin_w - BAND_TOP_MARGIN) - BAND_BOTTOM
    return dict(rise=rise, lin_c=lin_c, lin_w=lin_w, comp_top=comp_top,
                gap_c=lin_c - comp_top, gap_w=lin_w - comp_top,
                band0=band0, band=band, band_frac=max(band, 0.0) / band0)


def ceiling_turn(theta_deg, profile):
    turn = 90.0 + theta_deg if profile == "A" else 90.0 - theta_deg
    return turn, K90 * (turn / 90.0) ** 2


def plenum_mid_velocity(Q, theta_deg, profile):
    g = geom(theta_deg, profile)
    d_mid = max((g["gap_c"] + g["gap_w"]) / 2.0, 3.0)
    perim_mid = 6.0 * (S_IN / 2.0) / 1000.0     # hex perimeter at half radius [DERIVED]
    return Q / (perim_mid * d_mid / 1000.0), d_mid


A_FACE = S_OUT * FLAG_H_OUT / 100.0          # cm2 gross one hex face [DERIVED]
A_INT = BOTTOM_OPEN_SHARE * FOOT_OUT / 100.0 + 3 * A_FACE * VENT_FRACTION
CORE_REF_DP = K_CORE_SHARE * qdyn(flow_m3s(350.0, 18.0) / (A_INT / 1e4))


def system_dp(Q, theta_deg, profile, n_walls, sigma, k_extra):
    g = geom(theta_deg, profile)
    v_in = Q / (A_INT / 1e4)
    dp_int = K_INTAKE * qdyn(v_in)
    v_pl, d_mid = plenum_mid_velocity(Q, theta_deg, profile)
    _, k_t = ceiling_turn(theta_deg, profile)
    dp_turn = k_t * qdyn(v_pl)
    a_gross = n_walls * A_FACE * g["band_frac"]
    a_free = a_gross * sigma
    v_exit = Q / (a_free / 1e4)
    dp_exh = (1.0 + k_extra) * qdyn(v_exit)
    return dict(intake=dp_int, core=CORE_REF_DP, turn=dp_turn, exhaust=dp_exh,
                total=dp_int + CORE_REF_DP + dp_turn + dp_exh, v_exit=v_exit, v_pl=v_pl,
                a_free=a_free, band_frac=g["band_frac"])


def sigma_louver(beta_deg):
    return math.cos(math.radians(beta_deg)) - BLADE_T / PITCH


def k_louver(beta_deg):
    return K_LOUVER_BASE + K_LOUVER_DEFL * (beta_deg / 90.0)


def jet_dl(a2, v2, a1, v1):
    # Lighthill jet sound power ~ A v^8 [PUBLISHED scaling law]
    return 10.0 * math.log10((a2 / a1) * (v2 / v1) ** 8)


P = print


def main():
    P("# Console airflow and anti-dust louver sizing check (dock-free hexagon)")
    P("Private. C-tier ordinary physics only. Loss-coefficient screen, not CFD, not a prototype test.")
    P("")
    P("## 0. Base chassis and airflow [DERIVED from chassis_sizing_study.py]")
    P(f"Regular hexagon sized to 170 mm side faces: outer flat-to-flat {mm_in(F_OUT)}; corner-to-corner {mm_in(F_OUT / math.cos(math.pi / 6))}; outer height {mm_in(FLAG_H_OUT)}; internal height {H_IN:.1f} mm; internal volume {VOL_IN_L:.2f} L.")
    P(f"Internal apothem (center to wall midpoint) {APO_IN:.2f} mm; internal plan area {PLAN_IN / 100:.1f} cm^2; outer footprint {FOOT_OUT / 100:.1f} cm^2.")
    P(f"One hex face gross {A_FACE:.1f} cm^2; screened at {VENT_FRACTION} open fraction {A_FACE * VENT_FRACTION:.1f} cm^2 [MODELED].")
    g0 = geom(0.0, "B")
    P(f"Highest liner underside {g0['lin_w']:.1f} mm above inner floor [DERIVED]; top of tallest component {g0['comp_top']:.1f} mm [DERIVED from ASSUMED {PLENUM_EDGE:.0f} mm perimeter plenum]; exhaust band at 0 deg {g0['band0']:.1f} mm tall [DERIVED].")
    P(f"Intake free area for intake loss: bottom {BOTTOM_OPEN_SHARE} of footprint + 3 front faces at {VENT_FRACTION} = {A_INT:.1f} cm^2 [DERIVED/ASSUMED] (dock-free: side faces free).")
    P("")
    P("| Load | dT | Airflow [MODELED] |")
    P("|---|---|---|")
    for q in LOADS_W:
        for dT in DTS:
            Q = flow_m3s(q, dT)
            P(f"| {q:.0f} W | {dT:.0f} K | {Q * 1000:.2f} L/s ({Q * 2118.88:.1f} CFM) |")
    P("")

    # ---------------- (a) ----------------
    P("## (a) Center-outward internal ceiling incline sweep")
    P("Two readings of the ceiling shape are modeled, because the notes use both wordings:")
    P("- Profile A, apex at center (inverted bowl / tent): ceiling highest at the center, sloping DOWN outward toward the exhaust walls (task wording 'from center apex outward'). Apex held at the top limit under the insulated charging deck.")
    P("- Profile B, low at center, rising outward (concept note 12:19 PT: 'upward-and-outward gradient ... no center peak'). Rising heat follows the ceiling outward and upward to the perimeter exhaust.")
    P(f"Rise = internal apothem x tan(slope) [DERIVED]. Perimeter plenum {PLENUM_EDGE:.0f} mm at 0 deg [ASSUMED]; min liner-to-component gap {COMP_GAP_MIN:.0f} mm [ASSUMED].")
    P("")
    Q = flow_m3s(350.0, 18.0)
    for prof, name in (("A", "Profile A: apex at center, slopes down outward"), ("B", "Profile B: low at center, rises outward")):
        P(f"### {name}")
        P("| Slope | Rise, center vs wall [DERIVED] | Gap liner-to-component at center [DERIVED] | Exhaust band height [DERIVED] | Turning angle [DERIVED] | K_turn [MODELED] | K_turn change vs 0 deg [MODELED] | Turn loss 350 W / 18 K [MODELED] | Turn loss change [MODELED] | System total, 3 open rear walls [MODELED] | Top-center stagnation index [MODELED] | Fit check |")
        P("|---|---|---|---|---|---|---|---|---|---|---|---|")
        b_turn = b_k = None
        for th in SLOPES:
            g = geom(th, prof)
            turn, k = ceiling_turn(th, prof)
            v_pl, d_mid = plenum_mid_velocity(Q, th, prof)
            dpt = k * qdyn(v_pl)
            if b_turn is None:
                b_turn, b_k = dpt, k
            stag = math.sin(math.radians(th)) if prof == "A" else -math.sin(math.radians(th))
            if prof == "A":
                fit = "flat" if th == 0 else (f"band keeps {g['band_frac'] * 100:.1f}% of height" if g["band"] > 0 else "exhaust band closed")
            else:
                if g["gap_c"] >= COMP_GAP_MIN:
                    fit = f"fits, center gap {g['gap_c']:.2f} mm"
                else:
                    need = COMP_GAP_MIN - g["gap_c"]
                    fit = f"short by {need:.2f} mm: needs perimeter plenum {PLENUM_EDGE + need:.2f} mm or lower components"
            st = system_dp(Q, th, prof, 3, VENT_FRACTION, K_EXH_SCREEN)["total"]
            P(f"| {th:.0f} deg | {g['rise']:.2f} mm | {g['gap_c']:.2f} mm | {g['band']:.2f} mm | {turn:.0f} deg | {k:.4f} | {(k / b_k - 1) * 100:+.2f}% | {dpt:.4f} Pa | {dpt - b_turn:+.4f} Pa | {st:.3f} Pa | {stag:+.4f} | {fit} |")
        P("")
    max_fit = math.degrees(math.atan((PLENUM_EDGE - COMP_GAP_MIN) / APO_IN))
    P(f"Profile B steepest slope that keeps the {COMP_GAP_MIN:.0f} mm center gap with a {PLENUM_EDGE:.0f} mm perimeter plenum: {max_fit:.2f} deg [DERIVED].")
    for th in (12.0, 16.0, 20.0):
        need_pl = APO_IN * math.tan(math.radians(th)) + COMP_GAP_MIN
        extra = max(0.0, need_pl - PLENUM_EDGE)
        P(f"- Profile B {th:.0f} deg needs perimeter plenum {need_pl:.2f} mm, i.e. {extra:.2f} mm more than {PLENUM_EDGE:.0f} mm; if taken from chassis height, outer height {FLAG_H_OUT + extra:.2f} mm vs shelf {SHELF_H:.0f} mm [DERIVED].")
    P("Stagnation index: +sin(slope) = adverse (buoyant air collects under a top-center apex and must move downward along the ceiling to leave); -sin(slope) = favorable (buoyant air slides up the ceiling toward the walls); 0 = flat. [MODELED, sign and trend only]")
    P("")
    s0 = system_dp(Q, 0.0, "B", 1, VENT_FRACTION, K_EXH_SCREEN)
    P(f"Breakdown at 0 deg, 350 W / 18 K, 1 open screened rear wall: intake {s0['intake']:.3f} Pa, core lump {s0['core']:.3f} Pa, ceiling turn {s0['turn']:.4f} Pa, exhaust {s0['exhaust']:.3f} Pa, total {s0['total']:.3f} Pa [MODELED]. Mid-plenum radial velocity {s0['v_pl']:.3f} m/s. The ceiling turn is a small share of system pressure; exhaust area dominates.")
    P("")

    SP, PP = SLOPE_PICK, PROFILE_PICK
    # ---------------- (b) ----------------
    P(f"## (b) Exhaust wall count sweep (open screened walls, 35% open, Profile {PP} ceiling {SP:.0f} deg)")
    P("Exit velocity = airflow / total free exhaust area [MODELED].")
    P("")
    P("| Exhaust walls | Total free exhaust area [MODELED] | " + " | ".join(f"{q:.0f} W / {d:.0f} K exit v [MODELED]" for q in LOADS_W for d in DTS) + " |")
    P("|---|---|" + "---|" * (len(LOADS_W) * len(DTS)))
    for n in WALLS:
        cells = []
        af = None
        for q in LOADS_W:
            for d in DTS:
                s = system_dp(flow_m3s(q, d), SP, PP, n, VENT_FRACTION, K_EXH_SCREEN)
                af = s["a_free"]
                cells.append(f"{s['v_exit']:.3f} m/s")
        P(f"| {WALL_LABEL[n]} | {af:.1f} cm^2 | " + " | ".join(cells) + " |")
    P("")
    P("Pressure and acoustic change vs 1 rear wall, 350 W / 18 K. Exit jet level change uses jet sound power ~ A x v^8 [PUBLISHED scaling law, Lighthill]; this is the exit-jet part only, not total console noise (fan and fin noise dominate at low exit speeds).")
    P("")
    P("| Exhaust walls | Exhaust loss [MODELED] | System total [MODELED] | System change vs 1 wall [MODELED] | Exit jet level change vs 1 wall [MODELED] |")
    P("|---|---|---|---|---|")
    base = system_dp(Q, SP, PP, 1, VENT_FRACTION, K_EXH_SCREEN)
    for n in WALLS:
        s = system_dp(Q, SP, PP, n, VENT_FRACTION, K_EXH_SCREEN)
        dl = jet_dl(s["a_free"], s["v_exit"], base["a_free"], base["v_exit"])
        P(f"| {WALL_LABEL[n]} | {s['exhaust']:.3f} Pa | {s['total']:.3f} Pa | {s['total'] - base['total']:+.3f} Pa ({(s['total'] / base['total'] - 1) * 100:+.2f}%) | {dl:+.2f} dB |")
    P("")

    # ---------------- (c) ----------------
    P("## (c) Downward-angled anti-dust louver sweep")
    P(f"Blade thickness {BLADE_T} mm, vertical pitch {PITCH} mm [ASSUMED]. Overlap ratio = blade vertical rise / pitch; >= 1.0 means zero vertical line-of-sight, so gravity-settling dust lands on a blade and slides outward-down.")
    P("Blade chord L = overlap x pitch / sin(beta); louver frame depth = overlap x pitch / tan(beta) [DERIVED].")
    P("Louver open-area ratio sigma = cos(beta) - blade thickness / pitch [DERIVED]. The louver bank is taken as the exhaust opening itself.")
    P("")
    P("| Blade angle from horizontal | Overlap | Blade chord [DERIVED] | Frame depth [DERIVED] | Vertical line-of-sight | Open-area ratio sigma [DERIVED] | Louver K extra [MODELED] |")
    P("|---|---|---|---|---|---|---|")
    for ov in OVERLAPS:
        for be in LOUVERS:
            b = math.radians(be)
            L = ov * PITCH / math.sin(b)
            dep = ov * PITCH / math.tan(b)
            P(f"| {be:.0f} deg | {ov:.1f} | {L:.2f} mm | {dep:.2f} mm | none (blocked) | {sigma_louver(be):.4f} | {k_louver(be):.4f} |")
    P("")
    P(f"Free exhaust area [MODELED], Profile {PP} {SP:.0f} deg:")
    P("")
    P("| Exhaust walls | Open screened 35% | " + " | ".join(f"Louver {be:.0f} deg" for be in LOUVERS) + " |")
    P("|---|---|---|---|---|")
    for n in WALLS:
        a_s = system_dp(Q, SP, PP, n, VENT_FRACTION, K_EXH_SCREEN)["a_free"]
        P(f"| {WALL_LABEL[n]} | {a_s:.1f} cm^2 | " + " | ".join(f"{system_dp(Q, SP, PP, n, sigma_louver(be), k_louver(be))['a_free']:.1f} cm^2" for be in LOUVERS) + " |")
    P("")
    for d in DTS:
        for q in LOADS_W:
            Qx = flow_m3s(q, d)
            P(f"### Exit velocity and system pressure, {q:.0f} W / {d:.0f} K, Profile {PP} ceiling {SP:.0f} deg")
            P("| Exhaust | " + " | ".join(WALL_LABEL[n] for n in WALLS) + " |")
            P("|---|---|---|---|")
            rows = [("Exit velocity, open screened [MODELED]", VENT_FRACTION, K_EXH_SCREEN, "v")]
            rows += [(f"Exit velocity, louver {be:.0f} deg [MODELED]", sigma_louver(be), k_louver(be), "v") for be in LOUVERS]
            rows += [("System total, open screened [MODELED]", VENT_FRACTION, K_EXH_SCREEN, "p")]
            rows += [(f"System total, louver {be:.0f} deg [MODELED]", sigma_louver(be), k_louver(be), "p") for be in LOUVERS]
            for lab, sg, kk, kind in rows:
                cells = [lab]
                for n in WALLS:
                    s = system_dp(Qx, SP, PP, n, sg, kk)
                    cells.append(f"{s['v_exit']:.3f} m/s" if kind == "v" else f"{s['total']:.3f} Pa")
                P("| " + " | ".join(cells) + " |")
            P("")

    P(f"### Do louvered rear walls beat 1 open rear wall? (350 W / 18 K, Profile {PP} ceiling {SP:.0f} deg)")
    ref = system_dp(Q, SP, PP, 1, VENT_FRACTION, K_EXH_SCREEN)
    P(f"Reference: 1 open screened rear wall (35% open), system {ref['total']:.3f} Pa, exit {ref['v_exit']:.3f} m/s, vertical line-of-sight open (dust can settle in) [MODELED].")
    P("")
    P("| Exhaust | Dust-rain blocking | System total [MODELED] | vs reference [MODELED] | Exit velocity [MODELED] | Exit jet level vs reference [MODELED] | Lower pressure AND full dust blocking |")
    P("|---|---|---|---|---|---|---|")
    for be in LOUVERS:
        for n in WALLS:
            s = system_dp(Q, SP, PP, n, sigma_louver(be), k_louver(be))
            dl = jet_dl(s["a_free"], s["v_exit"], ref["a_free"], ref["v_exit"])
            both = "yes" if s["total"] < ref["total"] else "no"
            P(f"| {WALL_LABEL[n]}, louver {be:.0f} deg | full (zero vertical line-of-sight) | {s['total']:.3f} Pa | {s['total'] - ref['total']:+.3f} Pa ({(s['total'] / ref['total'] - 1) * 100:+.2f}%) | {s['v_exit']:.3f} m/s | {dl:+.2f} dB | {both} |")
    P("")
    P("Louver effect vs open screened exhaust on the SAME wall count (350 W / 18 K) [MODELED]. Note: 30 and 45 deg louvers have a higher open ratio than the 35% screen, so they lower pressure vs the screened baseline; the true louver cost shows against a fully open window:")
    P("")
    P("| Exhaust walls | Open screened 35% | " + " | ".join(f"Louver {be:.0f} deg (change)" for be in LOUVERS) + " |")
    P("|---|---|---|---|---|")
    for n in WALLS:
        so = system_dp(Q, SP, PP, n, VENT_FRACTION, K_EXH_SCREEN)
        cells = [f"{so['total']:.3f} Pa"]
        for be in LOUVERS:
            sl = system_dp(Q, SP, PP, n, sigma_louver(be), k_louver(be))
            cells.append(f"{sl['total']:.3f} Pa ({sl['total'] - so['total']:+.3f} Pa)")
        P(f"| {WALL_LABEL[n]} | " + " | ".join(cells) + " |")
    P("")
    FREE_OPEN = 0.90
    P(f"Louver pressure-drop penalty vs a fully open window ({FREE_OPEN} open, frame and supports) on the same wall count, 350 W / 18 K [MODELED]:")
    P("")
    P("| Exhaust walls | Fully open window | " + " | ".join(f"Louver {be:.0f} deg (penalty)" for be in LOUVERS) + " |")
    P("|---|---|---|---|---|")
    for n in WALLS:
        so = system_dp(Q, SP, PP, n, FREE_OPEN, K_EXH_SCREEN)
        cells = [f"{so['total']:.3f} Pa"]
        for be in LOUVERS:
            sl = system_dp(Q, SP, PP, n, sigma_louver(be), k_louver(be))
            cells.append(f"{sl['total']:.3f} Pa ({sl['total'] - so['total']:+.3f} Pa)")
        P(f"| {WALL_LABEL[n]} | " + " | ".join(cells) + " |")
    P("")

    # ---------------- (d) ----------------
    P("## (d) Conservative passive heat-dissipation bonus")
    SIGMA_SB = 5.670374419e-8   # W/m2K4 [PUBLISHED]
    EPS_BRUSHED = 0.07          # brushed aluminum emissivity [ASSUMED within PUBLISHED typical 0.04-0.09]
    H_NAT = 6.0                 # W/m2K natural convection, small surfaces [ASSUMED]
    T_AMB = 25.0                # C [ASSUMED]
    DT_COLLAR = 10.0            # K collar above ambient, conservative [ASSUMED]
    FIN_MULT = 3.0              # finned collar area / plain collar area [ASSUMED]
    N_LEGS = 6                  # raised legs [ASSUMED]
    LEG_D = 36.0                # mm leg outer diameter incl. collar [ASSUMED]
    COLLAR_H = 12.0             # mm finned collar height [ASSUMED]
    Ts = T_AMB + DT_COLLAR + 273.15
    Ta = T_AMB + 273.15
    h_rad = EPS_BRUSHED * SIGMA_SB * (Ts ** 2 + Ta ** 2) * (Ts + Ta)
    A_collar = N_LEGS * math.pi * LEG_D * COLLAR_H * FIN_MULT / 1e6
    q_collar = (H_NAT + h_rad) * A_collar * DT_COLLAR
    P(f"Finned brushed-aluminum leg collars: {N_LEGS} legs, diameter {LEG_D:.0f} mm, collar height {COLLAR_H:.0f} mm, fin area multiplier {FIN_MULT} [ASSUMED] -> fin area {A_collar * 1e4:.2f} cm^2 [DERIVED].")
    P(f"h_nat {H_NAT} W/m2K [ASSUMED]; h_rad {h_rad:.3f} W/m2K [DERIVED] at emissivity {EPS_BRUSHED}; collar rise {DT_COLLAR:.0f} K [ASSUMED].")
    P(f"Collar passive bonus = {q_collar:.3f} W [MODELED]. Natural convection to under-chassis air only; any heat passed into intake air is not counted as extra removal. If the collars are tied to the heat spreader and sit in moving intake air, forced convection would raise this, but part of that heat re-enters the chassis.")
    P("")
    RIBLET_SF = 0.04
    SKIN_SHARE = 0.30
    s_b = system_dp(Q, SP, PP, 3, sigma_louver(45.0), k_louver(45.0))
    dp_saved = RIBLET_SF * SKIN_SHARE * s_b["turn"]
    flow_gain = 0.5 * dp_saved / s_b["total"]
    P(f"Micro-riblets on the sloped ceiling: skin-friction reduction {RIBLET_SF * 100:.0f}% [ASSUMED, conservative vs PUBLISHED lab peaks of about 6-8%]; skin-friction share of ceiling/plenum loss {SKIN_SHARE} [ASSUMED].")
    P(f"Ceiling/plenum loss at 350 W / 18 K, Profile {PP} {SP:.0f} deg, 3 walls, 45 deg louver: {s_b['turn']:.4f} Pa; saved {dp_saved:.5f} Pa; system {s_b['total']:.3f} Pa [MODELED].")
    P(f"Flow gain at the same fan pressure about {flow_gain * 100:.4f}% -> heat-carrying bonus about {flow_gain * 350.0:.4f} W at 350 W [MODELED]. Riblets mainly help turbulence and tonal noise, not watts.")
    P(f"Combined conservative passive bonus about {q_collar + flow_gain * 350.0:.3f} W [MODELED], against the 250-350 W envelope ({(q_collar + flow_gain * 350.0) / 350.0 * 100:.2f}% of 350 W).")


if __name__ == "__main__":
    main()
