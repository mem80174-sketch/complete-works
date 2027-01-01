#!/usr/bin/env python3
# DEEP-SIMS-31-DEC10: the 31 queued Bucket B deeper single-part sims (LEFTOVER-CLASSIFICATION.csv, status QUEUED).
# . No claim text. Run Dec 10, 2026 (America/Los_Angeles).
# Labels: PUBLISHED (cited value or relation, unrounded), DERIVED (arithmetic on published relations),
# MODELED (numerical model output), ASSUMED (input chosen and swept worst / middle / best).
# Recapture ledger: every energy or power ratio is checked <= 1 (no over-unity).
import json, math, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__))
OUT = {}
LEDGER = []
def ledger(name, val):
    v = float(val); ok = v <= 1.0 + 1e-12
    LEDGER.append(dict(item=name, ratio=v, ok=ok))
    if not ok: raise SystemExit('OVER-UNITY: ' + name + ' ' + repr(v))
    return v
def r6(x): return float(f'{x:.6g}')
g = 9.80665  # PUBLISHED standard gravity (CGPM 1901)
# ---------------- shared PUBLISHED values (citations in SIMS-31-RESULTS.md) ----------------
YIELD = {'A36 steel (ASTM A36/A36M-19 min yield 36 ksi [250 MPa])': 250e6,
         '6061-T6 aluminum (typical yield 276 MPa, ASM/AA via Clinton Aluminum datasheet)': 276e6,
         'Ti-6Al-4V Grade 5 annealed (yield 880 MPa, aerospacemetals datasheet)': 880e6}
FRIC = {'mild steel on mild steel, dry (RoyMech: static 0.74, kinetic 0.57)': (0.74, 0.57),
        'Ti-6Al-4V on Ti-6Al-4V (RoyMech: 0.36, 0.30)': (0.36, 0.30),
        'Ti-6Al-4V on 6061-T6 (RoyMech: 0.41, 0.38)': (0.41, 0.38),
        'PTFE on PTFE (RoyMech: 0.04, 0.04)': (0.04, 0.04)}

# ===== #14 (382) square grid off-axis stiffness =====
def sq_closed(rho):
    t_L = rho / 2.0                      # square grid, thin walls: rho = 2 t / L (DERIVED geometry)
    E1 = t_L                             # stretch along wall families: E1/Es = t/L = rho/2 (DERIVED)
    G = 0.5 * t_L ** 3                   # rigid-joint wall bending under shear: G/Es = (t/L)^3 / 2 = rho^3/16 (DERIVED, Euler-Bernoulli fixed-guided walls)
    E45 = 1.0 / (0.5 / E1 + 0.25 / G)    # off-axis 45 deg, orthotropic compliance rotation, nu12 ~ 0 (DERIVED)
    return E1, G, E45
def frame_fe(N, t_L, theta_deg):
    # MODELED check: Euler-Bernoulli frame lattice N x N cells (L = 1, Es = 1, depth 1), affine strain imposed on boundary nodes, interior free.
    L = 1.0; A = t_L; I = t_L ** 3 / 12.0
    nodes = [(i, j) for j in range(N + 1) for i in range(N + 1)]; idx = {n: k for k, n in enumerate(nodes)}
    els = []
    for j in range(N + 1):
        for i in range(N + 1):
            if i < N: els.append((idx[(i, j)], idx[(i + 1, j)]))
            if j < N: els.append((idx[(i, j)], idx[(i, j + 1)]))
    nd = 3 * len(nodes); K = np.zeros((nd, nd))
    for a, b in els:
        xa, ya = nodes[a]; xb, yb = nodes[b]; c = (xb - xa) / L; s = (yb - ya) / L
        k = np.zeros((6, 6)); EA = A / L; EI = I
        k[0, 0] = k[3, 3] = EA; k[0, 3] = k[3, 0] = -EA
        k[1, 1] = k[4, 4] = 12 * EI / L ** 3; k[1, 4] = k[4, 1] = -12 * EI / L ** 3
        k[1, 2] = k[2, 1] = k[1, 5] = k[5, 1] = 6 * EI / L ** 2; k[4, 2] = k[2, 4] = k[4, 5] = k[5, 4] = -6 * EI / L ** 2
        k[2, 2] = k[5, 5] = 4 * EI / L; k[2, 5] = k[5, 2] = 2 * EI / L
        T = np.zeros((6, 6)); R = np.array([[c, s, 0], [-s, c, 0], [0, 0, 1]]); T[:3, :3] = R; T[3:, 3:] = R
        kg = T.T @ k @ T; dofs = [3 * a, 3 * a + 1, 3 * a + 2, 3 * b, 3 * b + 1, 3 * b + 2]
        K[np.ix_(dofs, dofs)] += kg
    th = math.radians(theta_deg); n = np.array([math.cos(th), math.sin(th)])
    eps = np.outer(n, n)  # uniaxial strain state along theta (stress then read as energy density / strain for a stiffness index)
    def energy(eps):
        u = np.zeros(nd); bnd = [k for k, (i, j) in enumerate(nodes) if i in (0, N) or j in (0, N)]
        fixed = []
        for k_ in bnd:
            x, y = nodes[k_]; u[3 * k_] = eps[0, 0] * x + eps[0, 1] * y; u[3 * k_ + 1] = eps[1, 0] * x + eps[1, 1] * y; fixed += [3 * k_, 3 * k_ + 1]
        free = [d for d in range(nd) if d not in set(fixed)]
        Kff = K[np.ix_(free, free)]; Kfc = K[np.ix_(free, fixed)]
        u[free] = np.linalg.solve(Kff, -Kfc @ u[fixed])
        return 0.5 * u @ K @ u / (N * N)
    return energy
def C_eff(N, t_L):
    e = frame_fe(N, t_L, 0)
    W11 = e(np.array([[1.0, 0], [0, 0]])); W22 = e(np.array([[0, 0], [0, 1.0]]))
    W12s = e(np.array([[0, 0.5], [0.5, 0]]))  # engineering shear 1
    Wb = e(np.array([[1.0, 0], [0, 1.0]]))
    C11 = 2 * W11; C22 = 2 * W22; C66 = 2 * W12s; C12 = (2 * Wb - C11 - C22) / 2
    S = np.linalg.inv(np.array([[C11, C12, 0], [C12, C22, 0], [0, 0, C66]]))
    th = math.radians(45); c, s = math.cos(th), math.sin(th)
    S11p = S[0, 0] * c ** 4 + (2 * S[0, 1] + S[2, 2]) * s * s * c * c + S[1, 1] * s ** 4
    return dict(C11=C11, C66=C66, E0=1 / S[0, 0], E45=1 / S11p)
rows = {}
for lab, rho in (('worst (rho 0.05)', 0.05), ('middle (rho 0.1)', 0.1), ('best (rho 0.2)', 0.2)):
    E1, G, E45 = sq_closed(rho); hexE = 1.5 * rho ** 3; triE = rho / 3.0
    fe = C_eff(12, rho / 2.0)
    rows[lab] = dict(square_E0_over_Es=r6(E1), square_G_over_Es=r6(G), square_E45_over_Es=r6(E45), square_E45_over_E0=r6(E45 / E1),
                     hex_E_over_Es_PUBLISHED_relation=r6(hexE), triangulated_E_over_Es_PUBLISHED_relation=r6(triE),
                     square_E45_over_hex=r6(E45 / hexE), FE_12x12_E0_over_Es=r6(fe['E0']), FE_12x12_E45_over_Es=r6(fe['E45']),
                     FE_over_closed_form_E45=r6(fe['E45'] / E45))
OUT['S14_382_square_grid_off_axis'] = dict(label='DERIVED closed form (Euler-Bernoulli walls) + MODELED frame FE check; hex 1.5 rho^3 and triangulated rho/3 are the PUBLISHED relations already cited in the packet (Fleck, Deshpande and Ashby 2010)', rows=rows,
    before='ASSUMED: square off-axis stiffness same order as hex comb')

# ===== #15, #118, #136 lock strength with friction, tooth shear and tab bending =====
def lock(tab_root_w, tab_h, flank_deg, mu, sy, layer_t):
    tau = sy / math.sqrt(3.0)                 # von Mises shear yield (PUBLISHED relation)
    F_shear = tau * tab_root_w                # N per m of tab length: root shear
    F_bend = sy * tab_root_w ** 2 / (6 * tab_h)  # N per m: tab cantilever root bending, load at tab tip (DERIVED)
    a = math.radians(flank_deg)
    # pull-out of a flank-locked tab against a clamping normal load per m Nn (wedge with Coulomb friction, DERIVED): F = Nn (sin a + mu cos a)/(cos a - mu sin a)
    wedge = (math.sin(a) + mu * math.cos(a)) / (math.cos(a) - mu * math.sin(a)) if math.cos(a) - mu * math.sin(a) > 0 else float('inf')
    M_layer = sy * layer_t ** 2 / 6.0         # first-yield bending moment of the layer, N m per m (DERIVED)
    return dict(root_shear_N_per_m=r6(F_shear), tab_bending_N_per_m=r6(F_bend), governing_N_per_m=r6(min(F_shear, F_bend)),
                friction_wedge_gain=('self-locking (no slip at any load)' if wedge == float('inf') else r6(wedge)), layer_first_yield_moment_Nm_per_m=r6(M_layer))
L15 = {}
geo = {'worst (root 1 mm, height 2 mm, flank 5 deg, layer 2 mm)': (1e-3, 2e-3, 5, 2e-3), 'middle (root 2 mm, height 2 mm, flank 15 deg, layer 4 mm)': (2e-3, 2e-3, 15, 4e-3), 'best (root 4 mm, height 2 mm, flank 30 deg, layer 8 mm)': (4e-3, 2e-3, 30, 8e-3)}
for (mn, sy), (fn, (mus, muk)) in zip(YIELD.items, list(FRIC.items)[:3]):
    for gn, (w, h, fl, lt) in geo.items:
        L15[f'{mn} | {fn} | {gn}'] = lock(w, h, fl, mus, sy, lt)
sets = {2: 0.7071067811865476, 3: 0.8660254037844386, 4: 0.9238795325112866}  # X8 worst/best direction share, DERIVED earlier
mid = L15[[k for k in L15 if k.startswith('A36') and 'middle' in k][0]]['governing_N_per_m']
OUT['S15_S118_S136_lock_strength'] = dict(label='DERIVED from PUBLISHED yield strengths (ASTM A36, 6061-T6, Ti-6Al-4V) and PUBLISHED friction coefficients (RoyMech); geometry ASSUMED; von Mises shear tau = sy/sqrt(3)', rows=L15,
    weakest_direction_for_sets={f'{k} sets': r6(v * mid) for k, v in sets.items}, note='weakest-direction capacity = governing per-set capacity x X8 direction share (A36, middle geometry); frame and engine load cases are still not in the words, so a margin cannot be stated')

# ===== #28 (382) Fe-Ni furnace route with faster diffusion =====
w1 = 0.0017314e-6; w1000h = 42.94431e-9   # m, MODELED values already on file (v4)
fe = {}
for lab, mult in (('worst (x3, NASA abstract low end)', 3.0), ('middle (x5.477226, geometric mean)', math.sqrt(30.0)), ('best (x10, NASA abstract high end)', 10.0)):
    s = math.sqrt(mult)
    hold_h_to_0p2mm = 1000.0 * (0.2e-3 / (w1000h * s)) ** 2
    rate_to_0p2mm = 1.0 * (w1 * s / 0.2e-3) ** 2
    fe[lab] = dict(width_at_1Cps_um=r6(w1 * s * 1e6), width_1000h_600C_nm=r6(w1000h * s * 1e9), hold_hours_at_600C_for_0p2mm=r6(hold_h_to_0p2mm), hold_years=r6(hold_h_to_0p2mm / 8766.0),
                 cooling_rate_C_per_s_for_0p2mm=r6(rate_to_0p2mm), cooling_rate_C_per_Myr=r6(rate_to_0p2mm * 31557600.0 * 1e6))
OUT['S28_382_FeNi_fast_routes'] = dict(label='DERIVED scaling of the on-file MODELED widths: width ~ sqrt(D t) and ~ R^-1/2; phosphorus speed-up 3 to 10 fold PUBLISHED (NASA abstract already cited)', rows=fe)

# ===== #30 (382) steel grain size: grain-boundary site-saturation model (Cahn 1956) =====
gs = {}
for y in (2e-6, 5e-6, 10e-6):  # allotriomorph thickness reached before plates start, ASSUMED sweep
    row = {}
    for d in (30e-6, 55e-6, 100e-6):  # PUBLISHED grain sizes of S7
        Sv = 2.0 / d   # boundary area per volume, Underwood: Sv = 2 / mean intercept (PUBLISHED relation; mean intercept taken = d, ASSUMED)
        X_allo = 1 - math.exp(-2 * Sv * y)
        row[f'{int(d*1e6)} um'] = dict(boundary_ferrite_share=r6(X_allo), austenite_left_for_plates=r6(1 - X_allo))
    gs[f'y {y*1e6:g} um'] = row
rate = {}
for R in (1.0, 10.0):
    y = 5e-6 * (1.0 / R) ** 0.5   # parabolic growth: thickness ~ sqrt(time) ~ R^-1/2 (DERIVED), 5 um at 1 C/s ASSUMED
    rate[f'{R:g} C/s'] = {f'{int(d*1e6)} um': r6(math.exp(-4 * y / d)) for d in (30e-6, 55e-6, 100e-6)}
lnG = math.log(rate['1 C/s']['100 um'] / rate['1 C/s']['30 um']); lnR = math.log(rate['10 C/s']['55 um'] / rate['1 C/s']['55 um'])
OUT['S30_382_grain_size_nucleation'] = dict(label='MODELED: Cahn (1956) grain-boundary site-saturation form X = 1 - exp(-2 Sv y) with Sv = 2/d (PUBLISHED relations); y ASSUMED', by_thickness=gs, plate_room_by_rate=rate,
    grain_vs_rate_effect=dict(log_change_30_to_100um_at_1Cps=r6(lnG), log_change_1_to_10Cps_at_55um=r6(lnR), grain_effect_larger=bool(lnG > lnR)),
    reproduces_S7_direction='yes: larger grain leaves more austenite for plates, faster cooling also helps; S7 fractions are not read, so it is not calibrated')

# (restructured) capacities by material x geometry, wedge gain by friction pair x flank angle
L15 = {}
for mn, sy in YIELD.items:
    for gn, (w, h, fl, lt) in geo.items:
        d_ = lock(w, h, fl, 0.0, sy, lt); d_.pop('friction_wedge_gain'); L15[f'{mn} | {gn}'] = d_
WEDGE = {}
for fn, (mus, muk) in FRIC.items:
    WEDGE[fn] = {f'flank {fl} deg': dict(static=lock(1e-3, 1e-3, fl, mus, 1.0, 1e-3)['friction_wedge_gain'], kinetic=lock(1e-3, 1e-3, fl, muk, 1.0, 1e-3)['friction_wedge_gain']) for fl in (5, 15, 30, 45)}
mid = L15[[k for k in L15 if k.startswith('A36') and 'middle' in k][0]]['governing_N_per_m']
OUT['S15_S118_S136_lock_strength'] = dict(label='DERIVED from PUBLISHED yield strengths (ASTM A36, 6061-T6, Ti-6Al-4V) and PUBLISHED friction coefficients (RoyMech); geometry ASSUMED; von Mises shear tau = sy/sqrt(3); wedge pull-out F = N (sin a + mu cos a)/(cos a - mu sin a)', capacity_rows=L15,
    friction_wedge_gain=WEDGE, weakest_direction_for_sets={f'{k} sets': r6(v * mid) for k, v in sets.items},
    note='governing = smaller of root shear and tab bending; weakest-direction capacity = A36 middle governing x X8 direction share; frame and engine load cases are still not in the words, so a safety margin cannot be stated')

# ===== #39 (044) thermo-optic tip switching time vs photon lifetime =====
from math import erfc
def erfcinv(y):
    lo, hi = 0.0, 10.0
    for _ in range(200):
        m = (lo + hi) / 2
        if erfc(m) > y: lo = m
        else: hi = m
    return (lo + hi) / 2
ALPHA_SIO2 = 0.0075e-4   # m2/s, Corning HPFS 7980 thermal diffusivity 0.0075 cm2/s (PUBLISHED)
DNDT_SIN = 2.45e-5        # /K, LPCVD Si3N4 at 1550 nm, (2.45 +/- 0.09)e-5 (PUBLISHED Arbabi and Goddard 2013)
N_SIN = 1.977             # Arbabi and Goddard 2013 film index 1.977 +/- 0.003 (PUBLISHED)
c0 = 299792458.0          # PUBLISHED exact
loops = {'gel loop (hold 0.8503 ns, MODELED on file)': ('tau', 0.8503e-9),
         'silicon nitride ring, intrinsic Q 422 million at 1570 nm (Puckett 2021, PUBLISHED)': ('Q', 4.22e8, 1570e-9),
         'CaF2 resonator, Q about 3e11 at 1.55 um (Savchenkov 2007, PUBLISHED)': ('Q', 3e11, 1550e-9)}
TO = {}
for lab, (d, dT_heater, M) in {'worst (heater 3 um away, 5 K step, 10 linewidths)': (3e-6, 5.0, 10), 'middle (2 um, 10 K, 5 linewidths)': (2e-6, 10.0, 5), 'best (1 um, 20 K, 3 linewidths)': (1e-6, 20.0, 3)}.items:
    dn_need = M * N_SIN / 4.22e8                 # detune M linewidths of the SiN ring (DERIVED dn/n = M/Q)
    dT_need = dn_need / DNDT_SIN
    x = erfcinv(dT_need / dT_heater)
    t_sw = d ** 2 / (4 * ALPHA_SIO2 * x ** 2)    # semi-infinite step: dT(d,t) = dT0 erfc(d / (2 sqrt(alpha t))) (PUBLISHED relation, Carslaw and Jaeger)
    t_full = d ** 2 / ALPHA_SIO2                 # time to settle near the full step (DERIVED order)
    row = dict(required_index_change=r6(dn_need), required_temperature_change_K=r6(dT_need), switch_time_s=r6(t_sw), settle_time_s=r6(t_full))
    for ln, spec in loops.items:
        tau = spec[1] if spec[0] == 'tau' else spec[1] / (2 * math.pi * c0 / spec[2])
        keep = ledger(f'S39 kept share {lab} {ln}', math.exp(-t_sw / tau))
        row[ln] = dict(photon_lifetime_s=r6(tau), share_kept_during_switch=r6(keep))
    TO[lab] = row
OUT['S39_044_thermo_optic_switch'] = dict(label='MODELED: 1-D heat diffusion from a heater through silica cladding (PUBLISHED Corning diffusivity) to a Si3N4 ring (PUBLISHED dn/dT); kept share = exp(-switch time / photon lifetime); heater distance, step and linewidth count ASSUMED', rows=TO,
    before='thermo-optic door weight 0.5 ASSUMED')

# ===== #40 (044) double-wall trapping for loop (cylindrical) geometry =====
rng = np.random.default_rng(20261210)
def trap_cyl(n_core, n_out, Nr=400000):
    r = np.sqrt(rng.random(Nr)); ph = 2 * np.pi * rng.random(Nr)
    x0, y0 = r * np.cos(ph), r * np.sin(ph)
    mu = 2 * rng.random(Nr) - 1; az = 2 * np.pi * rng.random(Nr)
    st = np.sqrt(1 - mu ** 2); dx, dy, dz = st * np.cos(az), st * np.sin(az), mu
    a = dx ** 2 + dy ** 2; b = 2 * (x0 * dx + y0 * dy); c = x0 ** 2 + y0 ** 2 - 1
    with np.errstate(invalid='ignore', divide='ignore'):
        tt = (-b + np.sqrt(b * b - 4 * a * c)) / (2 * a)
    xh, yh = x0 + tt * dx, y0 + tt * dy
    cosi = np.abs(xh * dx + yh * dy)
    sinc = n_out / n_core
    trapped = np.where(a < 1e-12, True, np.sqrt(np.clip(1 - cosi ** 2, 0, 1)) > sinc)
    return float(trapped.mean)
def malitson(lam_um):  # fused silica Sellmeier, Malitson 1965 (PUBLISHED)
    B = (0.6961663, 0.4079426, 0.8974794); C = (0.0684043, 0.1162414, 9.896161); l2 = lam_um ** 2
    return math.sqrt(1 + sum(b * l2 / (l2 - c * c) for b, c in zip(B, C)))
n_sil = malitson(1.55)
Rbs = (0.951 - 0.733) / (1 - 0.733)
DW = {}
for lab, (nc, no) in {'worst (gel core 1.35 ASSUMED in water-like gel 1.333)': (1.35, 1.333), 'middle (gel core 1.35 ASSUMED in air)': (1.35, 1.0), 'best (silica core, Malitson n at 1550 nm, in air)': (n_sil, 1.0)}.items:
    slab = math.sqrt(1 - (no / nc) ** 2); cyl = trap_cyl(nc, no)
    DW[lab] = dict(core_index=r6(nc), slab_trap_PUBLISHED_relation=r6(slab), loop_trap_MODELED=r6(ledger('S40 trap ' + lab, cyl)),
                   loop_trap_with_bandstop=r6(ledger('S40 bandstop ' + lab, cyl + (1 - cyl) * Rbs)))
OUT['S40_044_double_wall_loops'] = dict(label='MODELED Monte Carlo (400000 rays, seed 20261210) of isotropic re-emission in a cylindrical loop core with skew rays; slab sqrt(1 - 1/n^2) is the PUBLISHED escape-cone relation; band-stop reflectance DERIVED from the PUBLISHED 73.3 % / 95.1 % pair', silica_index_1550nm=r6(n_sil), bandstop_reflectance=r6(Rbs), rows=DW,
    note='bend of the loop not included; a tight bend lowers trapping (bench item)')

# ===== #59 (046) pressure rating with pins through the wall =====
SMYS = 245e6
r_pipe, t_w = 0.10, 0.006
P_barlow = 2 * SMYS * t_w / (2 * r_pipe)
P_design = 0.72 * P_barlow
spacing = {'zinc': (0.00499, 0.03156, 0.08642), 'standard magnesium': (0.02801, 0.1772, 0.4852), 'high-potential magnesium': (0.03363, 0.2127, 0.5825)}
PIN = {}
for an, sp in spacing.items:
    for lab, s_ in zip(('worst', 'middle', 'best'), sp):
        d_max_axial = s_ / 5.0
        d_max_ring = s_ / 2.0
        row = dict(pin_spacing_m=s_, largest_exempt_hole_axial_row_mm=r6(d_max_axial * 1e3), largest_exempt_hole_ring_mm=r6(d_max_ring * 1e3))
        for dh in (6.35e-3, 12.7e-3):
            lig = (s_ - dh) / s_ if s_ > dh else 0.0
            row[f'hole {dh*1e3:g} mm'] = dict(ligament_efficiency=r6(lig), hoop_rating_MPa=r6(P_design * lig / 1e6) if lig > 0 else 'hole wider than spacing: not buildable', meets_UG36_spacing=bool(s_ >= 5 * dh))
        PIN[f'{an} {lab}'] = row
Kt = 3 * 1.0 - 0.5
OUT['S59_046_pins_through_wall'] = dict(label='DERIVED: Barlow P = 2 S t / D with PUBLISHED API 5L B (ISO 3183 L245) min yield 245 MPa; design factor 0.72 ASSUMED; ligament efficiency (p - d)/p; ASME VIII-1 UG-36(c)(3) small-opening exemption (threaded or studded up to 60 mm, cluster spacing (1 + 1.5 cos theta)(d1 + d2)) used as a conservative reference rule; pipe 0.10 m radius and 6 mm wall ASSUMED as in the packet',
    plain_pipe_yield_pressure_MPa=r6(P_barlow / 1e6), plain_pipe_design_pressure_MPa_at_0p72=r6(P_design / 1e6), hole_edge_Kt=Kt, first_yield_at_hole_edge_MPa=r6(P_barlow / Kt / 1e6), rows=PIN,
    note='pipelines are rated by B31 codes; the VIII-1 rule is a reference only; real fitting and seal rating needs the fitting datasheet')

# ===== #66 (HY) twist-stack model recheck =====
def twist_share(Npx, pitch, angle_deg, layers, open_share=0.5):
    s = pitch * math.sqrt(open_share)
    yy, xx = np.mgrid[0:Npx, 0:Npx].astype(float); xx -= Npx / 2; yy -= Npx / 2
    mask = np.ones((Npx, Npx), bool); res = {}
    for k in range(layers):
        th = math.radians(angle_deg * k); c, s_ = math.cos(th), math.sin(th)
        u = c * xx + s_ * yy; v = -s_ * xx + c * yy
        mask &= ((u % pitch) < s) & ((v % pitch) < s)
        res[k + 1] = float(mask.mean)
    return res
TW = {}
for ang in (5.0, 1.1):
    for pitch in (10, 20, 35, 70):
        for Npx in (700, 1400):
            r_ = twist_share(Npx, pitch * Npx / 700, ang, 10)
            TW[f'{ang} deg | pitch {pitch} px of 700 | raster {Npx}'] = {str(k): r6(r_[k]) for k in (2, 5, 10)}
vals5 = [v['5'] for k, v in TW.items if k.startswith('5.0')]; vals10 = [v['10'] for k, v in TW.items if k.startswith('5.0')]
OUT['S66_HY_twist_recheck'] = dict(label='MODELED raster (square holes, open share 0.5 ASSUMED as before), swept over hole pitch and raster size; independent-layer limit 0.5^n is DERIVED', rows=TW,
    independent_limit={'5': 0.5 ** 5, '10': 0.5 ** 10}, spread_at_5deg={'5 layers min': min(vals5), '5 layers max': max(vals5), '10 layers min': min(vals10), '10 layers max': max(vals10)},
    on_file={'now': {'5': 0.02403, '10': 0.0009}, 'Dec 4 run': {'5': 0.027, '10': 0.003}})

# ===================== VESSEL (V) =====================
RHO_SW = 1026.0210; NU_SW = 1.1892e-06   # ITTC 7.5-02-01-03 Rev 03 (2024) Table 3, standard seawater at 15 C (PUBLISHED)
def mackenzie(T, S, Dm):  # Mackenzie (1981) nine-term sound speed (PUBLISHED)
    return 1448.96 + 4.591*T - 5.304e-2*T**2 + 2.374e-4*T**3 + 1.340*(S-35) + 1.630e-2*Dm + 1.675e-7*Dm**2 - 1.025e-2*T*(S-35) - 7.139e-13*T*Dm**3
def wagner_cp(b): return 1 + (math.pi ** 2 / 4) / math.tan(math.radians(b)) ** 2   # Wagner 1932 (PUBLISHED)
def karman_cp(b): return math.pi / math.tan(math.radians(b))                       # von Karman 1929 (PUBLISHED)
V_ENTRY = {'worst': 8.0, 'middle': 5.0, 'best': 3.0}   # m/s vertical entry speed ASSUMED
# #79 curved W crotch apex ridge
S79 = {}
for rb in (10, 20, 30, 40):
    row = dict(wagner_cp=r6(wagner_cp(rb)), karman_cp=r6(karman_cp(rb)))
    for k, v in V_ENTRY.items: row[f'wagner_peak_kPa_{k}_{v:g}mps'] = r6(0.5 * RHO_SW * v * v * wagner_cp(rb) / 1e3)
    S79[f'apex ridge deadrise {rb} deg'] = row
S79['no ridge (level apex)'] = 'Wagner form not valid (deadrise 0); see S80 flat-impact bound'
OUT['S79_V_apex_ridge_slam'] = dict(label='DERIVED: Wagner (1932) Cp = 1 + (pi^2/4) cot^2(beta) and von Karman (1929) Cp = pi cot(beta) on an apex ridge at the crotch; seawater density PUBLISHED (ITTC); entry speeds and ridge angles ASSUMED', rows=S79)
# #80 odd face counts: flat keel face; acoustic upper bound rho c V and adjacent-face Wagner
cw = {f'{T} C': r6(mackenzie(T, 35, 0)) for T in (10, 20, 25)}
S80 = {}
for n in (3, 5, 7, 9):
    adj = 180.0 / n   # deadrise of the faces next to the flat keel face of the lower half of a regular 2n-gon (DERIVED)
    row = dict(adjacent_face_deadrise_deg=r6(adj), adjacent_wagner_cp=r6(wagner_cp(adj)))
    for k, v in V_ENTRY.items:
        row[f'flat_face_acoustic_bound_MPa_{k}'] = r6(RHO_SW * mackenzie(20, 35, 0) * v / 1e6)
        row[f'adjacent_face_wagner_kPa_{k}'] = r6(0.5 * RHO_SW * v * v * wagner_cp(adj) / 1e3)
    S80[f'walnut {n} faces'] = row
OUT['S80_V_odd_face_flat_keel'] = dict(label='DERIVED: water-hammer bound p = rho c V for a flat face (PUBLISHED relation; c from Mackenzie 1981 at S 35, depth 0); Wagner on adjacent faces; entry speeds ASSUMED', sound_speed_mps=cw, rows=S80,
    note='the flat-face bound is an upper limit lasting about face width / (2 c); real flat-impact peaks are lowered by an air cushion, which needs a drop test')
# #81 keels and ridges: Ikeda normal-force damping (ITTC 7.5-02-07-04.5 eqs. 48 and 51) and friction drag (ITTC-1957)
def ittc57(Re): return 0.075 / (math.log10(Re) - 2) ** 2
S81 = {}
Bm, Lm, Troll = 10.0, 60.0, 10.0   # ship beam, length, roll period ASSUMED (section shapes from R1 scaled to beam 10 m)
omega = 2 * math.pi / Troll
for lab, (bk, phia_deg, sigma) in {'worst (keel 0.2 m, roll 15 deg, section coeff 0.7)': (0.2, 15, 0.7), 'middle (0.4 m, 10 deg, 0.8)': (0.4, 10, 0.8), 'best (0.6 m, 5 deg, 0.9)': (0.6, 5, 0.9)}.items:
    l_arm = 0.5 * math.hypot(Bm, 0.5 * Bm)   # lever from roll axis to bilge, half the diagonal of a B x B/2 box (ASSUMED geometry)
    phia = math.radians(phia_deg)
    f_ = 1 + 0.3 * math.exp(-160 * (1 - sigma))
    CD = 22.5 * bk / (math.pi * l_arm * phia * f_) + 2.4
    Lbk = 0.25 * Lm  # keel length a quarter of ship length ASSUMED
    B_eq = 2 * (4 / (3 * math.pi)) * RHO_SW * CD * bk * Lbk * f_ ** 2 * l_arm ** 3 * omega * phia   # pair, equivalent linear (DERIVED)
    disp = RHO_SW * 0.25 * Bm ** 2 * Lm   # R1 normalized area 0.25 B^2 times length
    I44 = disp * (0.4 * Bm) ** 2          # radius of gyration 0.4 B ASSUMED
    zeta = B_eq / (2 * I44 * omega)       # added inertia ignored (upper estimate of zeta)
    Re = 5.0 * Lm / NU_SW
    S_hull = Lm * 2.0 * Bm * 0.9          # wetted area ~ girth x length, girth about 1.8 B from R1 (ASSUMED)
    drag_share = (2 * 2 * bk * Lbk) / S_hull   # two keels, both faces, friction only (DERIVED)
    S81[lab] = dict(CD=r6(CD), f=r6(f_), lever_m=r6(l_arm), B_eq_Nms=r6(B_eq), added_damping_ratio=r6(zeta), friction_drag_increase_share=r6(drag_share), ITTC57_Cf_at_5mps=r6(ittc57(Re)))
OUT['S81_V_keel_damping_drag'] = dict(label='MODELED: Ikeda normal-force bilge-keel component only (CD = 22.5 bBK/(pi l phia f) + 2.4, f = 1 + 0.3 exp(-160(1 - sigma)), PUBLISHED via ITTC 7.5-02-07-04.5 Rev 02 eqs. 48 and 51); quadratic drag linearized with 8/(3 pi) (DERIVED); ship size, roll period and keel sizes ASSUMED; friction by ITTC-1957 line (PUBLISHED)', rows=S81,
    note='hull-pressure component of Ikeda (often similar size) not included, so damping is a lower bound for that part; added inertia ignored, so damping ratio is an upper estimate for that part')
# #82 plan-view tapers: Holtrop (1984) form factor
def holtrop_k1(B_L, T_L, L3_V, Cp, lcb=0.0, Cstern=0.0):
    c14 = 1 + 0.011 * Cstern; LR_L = 1 - Cp + 0.06 * Cp * lcb / (4 * Cp - 1)
    return 0.93 + 0.487118 * c14 * B_L ** 1.06806 * T_L ** 0.46106 * (1 / LR_L) ** 0.121563 * L3_V ** 0.36486 * (1 - Cp) ** -0.604247
S82 = {}
for tn, Cp in {'no taper (blunt ends) Cp 0.80': 0.80, 'mild walnut taper Cp 0.70': 0.70, 'medium taper Cp 0.62': 0.62, 'strong taper Cp 0.55': 0.55}.items:
    row = {}
    for sec, Cm in {'walnut 4 faces (Cm 0.7071 DERIVED)': 2 ** 0.5 / 2, 'V 20 deg (Cm 0.5 DERIVED)': 0.5}.items:
        B_L = 1 / 6.0; T_L = 0.25 / Cm / 6.0   # draft T/B = 0.25 / Cm from equal area 0.25 B^2 (DERIVED)
        Cb = Cp * Cm; L3_V = 1 / (Cb * B_L * T_L)
        row[sec] = dict(Cb=r6(Cb), one_plus_k1=r6(holtrop_k1(B_L, T_L, L3_V, Cp)))
    S82[tn] = row
OUT['S82_V_taper_form_factor'] = dict(label='DERIVED: Holtrop (1984) form factor 1 + k1 = 0.93 + 0.487118 c14 (B/L)^1.06806 (T/L)^0.46106 (L/LR)^0.121563 (L^3/V)^0.36486 (1 - Cp)^-0.604247 (PUBLISHED, via Engineering Bible calculator page); L/B 6, lcb 0, normal stern, Cp per taper ASSUMED', rows=S82,
    note='form factor covers viscous resistance only; wave resistance and seakeeping need hull lines and a tank or CFD run')
# #83 rate gate sweep (same model as R4 on file)
def roll_run(F, zd, zg, tau_max, gate, z0=0.05, w=1.0, cycles=120, dt=0.01, harvest_eff=0.5):
    phi = 0.0; v = 0.0; t = 0.0; amp = 0.0; Ed = 0.0; Eg = 0.0; Ein = 0.0
    N = int(cycles * 2 * math.pi / w / dt); start = int(N * 0.6)
    for i in range(N):
        def acc(phi, v, t):
            td = -2 * zd * v; tg = 0.0
            if zg > 0 and abs(v) > gate:
                tg = -2 * zg * v; tg = max(-tau_max, min(tau_max, tg))
            return F * math.cos(w * t) - 2 * z0 * v - phi + td + tg, td, tg
        a1, td, tg = acc(phi, v, t); pm = phi + v * dt / 2; vm = v + a1 * dt / 2
        a2, td, tg = acc(pm, vm, t + dt / 2); phi += vm * dt; v += a2 * dt; t += dt
        if i > start:
            amp = max(amp, abs(phi)); Ed += -td * vm * dt; Eg += -tg * vm * dt; Ein += F * math.cos(w * (t - dt / 2)) * vm * dt
    T_ = t * 0.4
    return amp, Ed * harvest_eff / T_, Eg / T_, Ein / T_
S83 = {}
for F in (0.05, 0.1, 0.2, 0.4):
    best = None; rows_ = {}
    for gate in (0.0, 0.02, 0.05, 0.1, 0.2, 0.3, 0.5):
        amp, ph, pg, pin = roll_run(F, 0.05, 0.15, 0.04, gate)
        ledger(f'S83 recaptured/input F {F} gate {gate}', ph / pin if pin > 0 else 0.0)
        rows_[f'gate {gate}'] = dict(amplitude=r6(amp), recaptured_power=r6(ph), gyro_power=r6(pg), input_power=r6(pin))
        if best is None or amp < best[1] - 1e-9: best = (gate, amp)
    S83[f'forcing {F}'] = dict(rows=rows_, best_gate=best[0], best_amplitude=r6(best[1]))
OUT['S83_V_rate_gate_sweep'] = dict(label='MODELED: same 1-DOF roll model as R4 on file (hull 0.05, damper 0.05, gyro 0.15, torque limit 0.04, harvest 0.5 ASSUMED), gate swept', rows=S83, before='gate 0.3 ASSUMED; at forcing 0.05 the gate kept the gyro off')

# #84 magnetic supports: eddy drag (low-speed upper bound) and inner tilt
SIG = {'aluminum (rho 2.65e-8 ohm m, CRC via HyperPhysics)': 1 / 2.65e-8, 'copper (rho 1.68e-8 ohm m, via HyperPhysics)': 1 / 1.68e-8}
S84 = {}
W_inner = 10000.0 * g; GM_in = 0.5; r_ring = 2.0; A_pole = 1.0; t_plate = 0.01   # inner mass 10 t, GM 0.5 m, ring radius 2 m, pole area 1 m2, plate 10 mm ASSUMED
w_roll = math.radians(10) * 2 * math.pi / 10.0   # 10 deg amplitude at 10 s roll period ASSUMED (peak rate)
for mn, sg in SIG.items:
    for lab, B in (('worst (B 0.5 T)', 0.5), ('middle (B 0.3 T)', 0.3), ('best (B 0.1 T)', 0.1)):
        c_ = sg * B * B * t_plate * A_pole            # N s/m, F = sigma v B^2 V (DERIVED from Ohm and Lorentz, low-speed upper bound)
        torque = c_ * (w_roll * r_ring) * r_ring
        s_ = torque / (W_inner * GM_in)
        S84[f'{mn} | {lab}'] = dict(drag_coeff_Ns_per_m=r6(c_), peak_torque_Nm=r6(torque), inner_tilt_deg=(r6(math.degrees(math.asin(s_))) if s_ < 1 else 'inner turns with the shell'))
OUT['S84_V_magnetic_eddy'] = dict(label='DERIVED low-speed eddy drag F = sigma v B^2 (plate volume) from Ohm law and Lorentz force (upper bound, no skin or edge effects); PUBLISHED resistivities; sizes and fields ASSUMED', rows=S84,
    note='passive magnetic suspension cannot be stable in all directions (Earnshaw); the gap-control power needs the actual magnet and sensor design (bench item)')
# #85 pressure hull at 200 m and deeper
E_st, nu = 200e9, 0.3   # nominal steel modulus and Poisson ratio ASSUMED
HULLMAT = {'A36 (250 MPa, ASTM A36/A36M-19)': 250e6, 'high-strength steel, yield 80 ksi class = 551.581 MPa (ASSUMED grade)': 80 * 6894.757e3}
S85 = {}
for depth in (200, 400, 1000):
    p = RHO_SW * g * depth
    for mn, sy in HULLMAT.items:
        for D_ in (2.0, 5.0, 10.0):
            t_y_cyl = 1.5 * p * D_ / (2 * sy)            # hoop yield with safety factor 1.5 ASSUMED
            t_b_cyl = D_ * (1.5 * p * (1 - nu ** 2) / (2 * E_st)) ** (1 / 3)   # long unstiffened cylinder Bresse-Bryan p = 2E/(1-nu^2) (t/D)^3 (PUBLISHED), SF 1.5
            t_y_sph = 1.5 * p * D_ / (4 * sy)
            row = dict(cyl_t_yield_mm=r6(t_y_cyl * 1e3), cyl_t_buckling_long_unstiffened_mm=r6(t_b_cyl * 1e3))
            for kd in (0.2, 0.5, 0.75):   # knockdown on classical sphere buckling ASSUMED sweep
                t_b_sph = (D_ / 2) * math.sqrt(1.5 * p * math.sqrt(3 * (1 - nu ** 2)) / (2 * E_st * kd))   # Zoelly p = 2E (t/R)^2 / sqrt(3(1-nu^2)) (PUBLISHED)
                row[f'sphere_t_mm_knockdown_{kd}'] = r6(max(t_y_sph, t_b_sph) * 1e3)
            S85[f'{depth} m ({r6(p)} Pa) | {mn} | D {D_:g} m'] = row
OUT['S85_V_pressure_hull'] = dict(label='DERIVED: thin-wall hoop yield, Bresse-Bryan long-cylinder buckling, Zoelly sphere buckling (PUBLISHED classical relations); seawater density PUBLISHED (ITTC 15 C); E 200 GPa, nu 0.3, safety factor 1.5 and knockdowns ASSUMED', rows=S85,
    note='unstiffened long cylinders are governed by buckling; ring frames cut the thickness a lot (frame design is a later run)')
# #86 wave array reflections
S86 = {}
for dl in (0.05, 0.1, 0.159, 0.2, 0.3):
    T1 = math.exp(-4 * math.pi * dl)      # energy passing one row (Wiegel 1960 relation used on file)
    R1 = 1 - T1
    row = {}
    for n in (1, 2, 3):
        indep = T1 ** n
        Tinc = T1
        for _ in range(n - 1): Tinc = Tinc * T1 / (1 - (1 - Tinc) * R1)   # incoherent multiple reflections between rows (DERIVED)
        # coherent: amplitude t, r with r real, phase kL swept; report min and max transmission over spacing
        tA, rA = math.sqrt(T1), math.sqrt(R1)
        Tcoh = []
        for ph in np.linspace(0, math.pi, 721):
            M = np.eye(2, dtype=complex)
            for k in range(n):
                Ms = np.array([[1 / tA, rA / tA], [rA / tA, 1 / tA]], dtype=complex)   # lossless symmetric scatterer (r real, t real) transfer matrix
                P = np.array([[np.exp(1j * ph), 0], [0, np.exp(-1j * ph)]])
                M = M @ Ms @ (P if k < n - 1 else np.eye(2))
            Tcoh.append(1 / abs(M[0, 0]) ** 2)
        row[f'{n} rows'] = dict(blocked_independent=r6(1 - indep), blocked_incoherent=r6(1 - Tinc), blocked_coherent_min=r6(1 - max(Tcoh)), blocked_coherent_max=r6(1 - min(Tcoh)))
        ledger(f'S86 transmitted dl {dl} n {n}', max(Tcoh))
    S86[f'draft/wavelength {dl}'] = row
OUT['S86_V_wave_array_reflections'] = dict(label='DERIVED: single-row energy passing exp(-2kd) (Wiegel 1960, PUBLISHED relation on file); rows combined with multiple reflections, incoherent sum and coherent transfer matrix over all spacings (lossless rows ASSUMED)', rows=S86,
    note='independent rows overstate blocking; with reflections, two rows block less unless spaced for Bragg-type reflection')
# #88 vessel store sizing with a measured chloride eutectic latent heat
LH = 248.32e3; LH_u = 7.37e3; Tm = 401.4   # Wang, Del Rincon, Li, Zhao, Vidal, J. Sol. Energy Eng. 143(4):041005 (2021): MgCl2-KCl-NaCl 45.98-38.91-15.11 wt%, melt 401.4 +/- 1.3 C, fusion 248.32 +/- 7.37 kJ/kg (PUBLISHED)
def rho_salt(T): return 1958.8438 - 0.56355 * T   # same paper, kg/m3 (PUBLISHED correlation)
def cp_salt(T): return (1.30138 - 0.0005 * T) * 1e3  # J/kg K, same paper, 450-630 C (PUBLISHED)
S88 = {}
for lab, (Thot, LHx) in {'worst (charge to 450 C, fusion 248.32 - 7.37)': (450.0, LH - LH_u), 'middle (500 C, 248.32)': (500.0, LH), 'best (537.78 C exhaust top, 248.32 + 7.37)': (537.78, LH + LH_u)}.items:
    sens = cp_salt((Tm + Thot) / 2) * (Thot - Tm)
    kJkg = (LHx + sens) / 1e3
    kg_per_kWh = 3.6e6 / (LHx + sens)
    S88[lab] = dict(stored_kJ_per_kg=r6(kJkg), kg_per_kWh=r6(kg_per_kWh), m3_per_kWh_liquid=r6(kg_per_kWh / rho_salt(Thot)), kg_for_1MWh=r6(kg_per_kWh * 1000))
OUT['S88_V_concentration_store_sizing'] = dict(label='DERIVED from a PUBLISHED measured chloride eutectic (nearest measured neighbour of the 388.5 C mix on file); latent plus liquid sensible from melt to the charge temperature', melt_C=Tm, rows=S88,
    exhaust_check=dict(low_end_gap_K=r6(401.4 - 382.22), top_margin_K=r6(537.78 - 401.4)),
    note='the exact 49.0-18.5-32.5 mol% mix (388.5 C) still has no published fusion heat; DSC on that mix closes it')

# ===================== TRUMPET (T) =====================
# Same plane-wave transmission-line model as runs_trumpet.py on file (air 20 C rho 1.2041, c 343.21; Benade-type loss; bore radius 0.0058293 m ASSUMED), vectorized over frequency.
rho_a, c_a = 1.2041, 343.21
a0 = 0.0058293
FS = np.arange(60, 1300, 0.5)
def seg_mats(L, a, f):
    w = 2 * np.pi * f; alpha = 3e-5 * np.sqrt(f) / a; k = w / c_a - 1j * alpha; Zc = rho_a * c_a / (np.pi * a * a)
    return np.cos(k * L), 1j * Zc * np.sin(k * L), 1j * np.sin(k * L) / Zc, np.cos(k * L)
def chainv(segs, f):
    A = np.ones_like(f, dtype=complex); B = np.zeros_like(A); C = np.zeros_like(A); Dd = np.ones_like(A)
    for L, a in segs:
        a2, b2, c2, d2 = seg_mats(L, a, f)
        A, B, C, Dd = A * a2 + B * c2, A * b2 + B * d2, C * a2 + Dd * c2, C * b2 + Dd * d2
    return A, B, C, Dd
def bellv(a_0, aB, Lb, n=30):
    m = math.log(aB / a_0) / Lb; return [(Lb / n, a_0 * math.exp(m * (i + 0.5) * Lb / n)) for i in range(n)]
def zradv(a, f):
    k = 2 * np.pi * f / c_a; Zc = rho_a * c_a / (np.pi * a * a); return Zc * (0.25 * (k * a) ** 2 + 1j * 0.6133 * k * a)
def systemv(lead, branches, f):
    A0, B0, C0, D0 = chainv(lead, f); Ys = []; info = []
    for b in branches:
        A, B, C, Dd = chainv(b, f); Zr = zradv(b[-1][1], f); Zb = (A * Zr + B) / (C * Zr + Dd); Ys.append(1 / Zb); info.append((C, Dd, Zr))
    Zj = 1 / sum(Ys); Zin = (A0 * Zj + B0) / (C0 * Zj + D0)
    Uj = 1 / (C0 * Zj + D0); pj = Zj * Uj; P = []
    for (C, Dd, Zr), Y in zip(info, Ys):
        Uo = pj * Y / (C * Zr + Dd); P.append(np.abs(Uo) ** 2 * Zr.real)
    return Zin, P
def peaksv(lead, branches):
    Z = np.abs(systemv(lead, branches, FS)[0])
    i = np.where((Z[1:-1] > Z[:-2]) & (Z[1:-1] > Z[2:]) & (Z[1:-1] > 0.15 * Z.max))[0] + 1
    return [float(FS[j]) for j in i]
def leaders(lead, branches, fp, H=4):
    fh = np.array([n * fp for n in range(1, H + 1)])
    P = systemv(lead, branches, fh)[1]
    return [int(np.argmax(p)) + 1 for p in P]
std_bell = bellv(a0, 0.0619, 0.50)
std_peaks = peaksv([(0.98, a0)], [std_bell])
TOTAL = 0.98 + 0.50
def score(split, L2, nar, bellR=0.045, bellL=0.30, pairs=((1, 2),), extra_long=0.0, extra_short=0.0, extra_lead=0.0):
    lead = [(split + extra_lead, a0)]
    b1 = [(0.98 - split + extra_long, a0)] + std_bell
    b2 = [(L2 + extra_short, a0 * nar)] + bellv(a0 * nar, bellR, bellL)
    pk = peaksv(lead, [b1, b2])
    if len(pk) < 3: return None
    res = {p: 0 for p in pairs}; det = []
    for fp in pk[1:6]:
        h = leaders(lead, [b1, b2], fp); det.append((round(fp, 1), h[0], h[1]))
        for p in pairs:
            if (h[0], h[1]) == p: res[p] += 1
    return dict(peaks=[round(x, 1) for x in pk[:8]], notes=len(det), counts={f'{a}:{b}': v for (a, b), v in res.items}, detail=det)
# check: reproduce the on-file standard peaks (first 4)
T_CHECK = [round(x, 1) for x in std_peaks[:6]]
# #93 split walk (all split points, short branch 0.10 to 0.78 m, narrowing 1.0 / 0.75 / 0.5)
WALK = []
for split in np.round(np.arange(0.10, 0.94, 0.04), 2):
    for L2 in np.round(np.arange(0.10, 0.80, 0.04), 2):
        for nar in (1.0, 0.75, 0.5):
            r_ = score(float(split), float(L2), nar, pairs=((1, 2), (2, 3), (3, 4)))
            if r_: WALK.append(dict(split_m=float(split), split_pct=r6(100 * float(split) / TOTAL), short_m=float(L2), narrowing=nar, **r_))
def best_by(key, rows):
    return max(rows, key=lambda r: (r['counts'][key], -r['short_m']))
bands = {'below 20.27 %': [r for r in WALK if r['split_pct'] < 20.27], '20.27 to 33.11 %': [r for r in WALK if 20.27 <= r['split_pct'] <= 33.11],
         '33.11 to 35 %': [r for r in WALK if 33.11 < r['split_pct'] <= 35.0], 'above 35 % to bell end': [r for r in WALK if r['split_pct'] > 35.0]}
S93 = {}
for bn, rr in bands.items:
    if not rr: S93[bn] = 'no rows'; continue
    b = best_by('1:2', rr)
    S93[bn] = dict(rows=len(rr), best_octave_notes=b['counts']['1:2'], at_split_m=b['split_m'], at_split_pct=b['split_pct'], short_m=b['short_m'], narrowing=b['narrowing'], detail=b['detail'])
OUT['S93_T_split_walk'] = dict(label='MODELED: plane-wave model on file, vectorized; split points walked 0.10 to 0.90 m (6.76 to 60.81 % of 1.48 m)', standard_peaks_check_Hz=T_CHECK, rows_walked=len(WALK), by_band=S93)
# #95 fifth and fourth
S95 = {}
for key, nm in (('2:3', 'fifth 3:2 (bell 1 led by harmonic 2, bell 2 by harmonic 3)'), ('3:4', 'fourth 4:3 (bell 1 by 3, bell 2 by 4)')):
    b = best_by(key, WALK)
    S95[nm] = dict(best_notes_of_5=b['counts'][key], split_m=b['split_m'], split_pct=b['split_pct'], short_m=b['short_m'], narrowing=b['narrowing'], detail=b['detail'])
OUT['S95_T_fifth_fourth'] = dict(label='MODELED, same walk as S93', rows=S95)
# #91 wider search for 5 of 5 octave notes (bell end radius and bell length also walked)
best91 = None; n91 = 0
for split in (0.20, 0.30, 0.40, 0.49):
    for L2 in np.round(np.arange(0.10, 0.80, 0.04), 2):
        for nar in (1.0, 0.75, 0.5):
            for bR in (0.03, 0.045, 0.0619):
                for bL in (0.2, 0.3, 0.5):
                    r_ = score(split, float(L2), nar, bR, bL); n91 += 1
                    if r_ and (best91 is None or r_['counts']['1:2'] > best91[0]['counts']['1:2']): best91 = (r_, dict(split_m=split, short_m=float(L2), narrowing=nar, bell2_end_radius_m=bR, bell2_length_m=bL))
OUT['S91_T_five_of_five'] = dict(label='MODELED, wider walk (split, short branch, narrowing, bell 2 end radius and length)', configs=n91, best_octave_notes_of_5=best91[0]['counts']['1:2'], best_config=best91[1], detail=best91[0]['detail'])
# #96 dual-source mouthpiece: two separate bores driven by one lip frequency
lead1 = [(0.98, a0)]; S96 = {}
pk1 = peaksv(lead1, [std_bell])
best96 = None
for L in np.round(np.arange(0.20, 1.20, 0.01), 2):
    pk2 = peaksv([(float(L), a0)], [bellv(a0, 0.045, 0.30)])
    hits = 0
    for fp in pk1[1:6]:
        if any(abs(1200 * math.log2(q / (2 * fp))) <= 15 for q in pk2): hits += 1
    if best96 is None or hits > best96[0]: best96 = (hits, float(L), [round(x, 1) for x in pk2[:8]])
OUT['S96_T_dual_source'] = dict(label='MODELED: bore 1 = standard; bore 2 = own leadpipe + 0.30 m bell (0.045 m end), length walked 0.20 to 1.19 m; a note counts when a bore-2 peak sits within 15 cents of twice the bore-1 note (tolerance ASSUMED)', bore1_peaks=[round(x, 1) for x in pk1[:8]], best_hits_of_5=best96[0], best_bore2_lead_m=best96[1], bore2_peaks=best96[2])
# #97 valve action (equal-tempered slide lengths, DERIVED: extra = Ltot (2^(s/12) - 1))
bcfg = max(WALK, key=lambda r: (r['counts']['1:2'], -r['short_m']))
S97 = {}
for vn, semis in (('open', 0), ('2nd valve (1 semitone)', 1), ('1st valve (2)', 2), ('1+2 or 3rd (3)', 3), ('2+3 (4)', 4)):
    extra = TOTAL * (2 ** (semis / 12) - 1)
    row = {}
    for mode, kw in (('valve on the shared lead (both branches)', dict(extra_lead=extra)), ('bypass: valve on the long branch only', dict(extra_long=extra)),
                     ('second valve block: each branch lengthened in proportion', dict(extra_long=extra, extra_short=extra * (bcfg['short_m'] + 0.30) / TOTAL))):
        r_ = score(bcfg['split_m'], bcfg['short_m'], bcfg['narrowing'], extra_long=kw.get('extra_long', 0.0), extra_short=kw.get('extra_short', 0.0), extra_lead=kw.get('extra_lead', 0.0))
        row[mode] = dict(octave_notes_of_5=(r_['counts']['1:2'] if r_ else 0), extra_tube_m=r6(extra))
    S97[vn] = row
OUT['S97_T_valve_action'] = dict(label='MODELED on the best S93 arrangement; slide lengths DERIVED from equal temperament on the 1.48 m tube', base_arrangement=dict(split_m=bcfg['split_m'], short_m=bcfg['short_m'], narrowing=bcfg['narrowing']), rows=S97)
OUT['S98_T_lip_model'] = dict(status='GAP', reason='a lip model needs measured lip mass, stiffness, damping and opening area per player (and an artificial-mouth bench to check two-branch locking); none are in the words or in a source read this pass, so no lip result is stated')

# ===================== CHAOS USES (C) =====================
# #99 alternating fins: offset-strip fin (interrupted, alternating) proxy vs plain channel
def mb_j(Re, al, de, ga, c1=5.269e-5):
    return 0.6522 * Re ** -0.5403 * al ** -0.1541 * de ** 0.1499 * ga ** -0.0678 * (1 + c1 * Re ** 1.340 * al ** 0.504 * de ** 0.456 * ga ** -1.055) ** 0.1
def mb_f(Re, al, de, ga):
    return 9.6243 * Re ** -0.7422 * al ** -0.1856 * de ** 0.3053 * ga ** -0.2659 * (1 + 7.669e-8 * Re ** 4.429 * al ** 0.920 * de ** 3.767 * ga ** 0.236) ** 0.1
def sl_rect(al):  # Shah and London (1978) fully developed rectangular duct, aspect al <= 1 (PUBLISHED polynomials)
    fRe = 24 * (1 - 1.3553 * al + 1.9467 * al ** 2 - 1.7012 * al ** 3 + 0.9564 * al ** 4 - 0.2537 * al ** 5)
    NuT = 7.541 * (1 - 2.610 * al + 4.970 * al ** 2 - 5.119 * al ** 3 + 2.702 * al ** 4 - 0.548 * al ** 5)
    return fRe, NuT
FLUIDS = {'water 300 K (Pr 5.83, Incropera Table A.6)': 5.83, 'air 300 K (Pr 0.707, Incropera Table A.4)': 0.707}
S99 = {}
al, de, ga = 0.25, 0.03, 0.06   # inside the M-B validity box (0.134-0.997, 0.012-0.048, 0.021-0.121), ASSUMED
fRe0, Nu0 = sl_rect(al)
for fn, Pr in FLUIDS.items:
    row = {}
    for lab, Re in (('worst Re 300', 300.0), ('middle Re 1000', 1000.0), ('best Re 3000', 3000.0)):
        j = mb_j(Re, al, de, ga); j_alt = mb_j(Re, al, de, ga, 5.259e-5); f = mb_f(Re, al, de, ga)
        j0 = Nu0 / (Re * Pr ** (1 / 3)); f0 = fRe0 / Re
        row[lab] = dict(j_ratio=r6(j / j0), j_ratio_if_5p259e_5=r6(j_alt / j0), f_ratio=r6(f / f0), area_goodness_j_over_f=r6((j / j0) / (f / f0)), same_pumping_power_heat_ratio=r6((j / j0) / (f / f0) ** (1 / 3)))
    S99[fn] = row
OUT['S99_C_alternating_fin_gain'] = dict(label='DERIVED: Manglik and Bergles (1995) offset-strip fin j and f (PUBLISHED; f bracket 7.669e-8 confirmed in a 2023 Politecnico di Torino thesis; j bracket printed as 5.269e-5 and 5.259e-5 in two sources, both run) as the published proxy of an interrupted, alternating fin field; plain channel = Shah and London (1978) fully developed rectangular duct (PUBLISHED); fin ratios ASSUMED inside the validity box', aspect=al, plain_fRe=r6(fRe0), plain_NuT=r6(Nu0), rows=S99,
    note='a fully developed plain channel is the strict baseline; the exact alternating-turn fin needs its own CFD or bench test; Re 3000 is above typical cold-plate laminar flow')
# #101 non-Newtonian digester feed
SLUDGE = {'digested 3.9 % TSS, 38 C (power law K 1.295 Pa s^n, n 0.37632)': (1.295, 0.37632, 2.6755),
          'raw 7.2 % TSS, 19 C (power law K 13.737, n 0.35681)': (13.737, 0.35681, 57.815)}
S101 = {}
rho_s = 1000.0   # ASSUMED water-like density
for sn, (K, n, ty) in SLUDGE.items:
    row = {}
    for lab, (D_, Nrpm, ks) in {'worst (D 0.5 m, 20 rpm, ks 13)': (0.5, 20.0, 13.0), 'middle (D 1 m, 40 rpm, ks 11)': (1.0, 40.0, 11.0), 'best (D 2 m, 60 rpm, ks 10)': (2.0, 60.0, 10.0)}.items:
        N = Nrpm / 60.0; gam = ks * N; mu_app = K * gam ** (n - 1); Re = rho_s * N * D_ ** 2 / mu_app
        row[lab] = dict(shear_rate_per_s=r6(gam), apparent_viscosity_Pas=r6(mu_app), impeller_Re=r6(Re), regime=('laminar (chaotic stirring needed)' if Re < 10 else 'transitional' if Re < 1e4 else 'turbulent'), herschel_bulkley_yield_Pa=ty)
    S101[sn] = row
OUT['S101_C_digester_non_newtonian'] = dict(label='DERIVED: Metzner-Otto effective shear rate ks N (relation PUBLISHED 1957; ks 10 / 11 / 13 ASSUMED); sludge rheology PUBLISHED (Fuereder et al., Water Sci. Technol. 2017 Bonus Issue 1, 276-286, doi 10.2166/wst.2018.111); impeller size and speed ASSUMED', rows=S101,
    note='shear-thinning plus a yield stress leaves still zones far from the mixer; the alternating protocol (CH2) is the tool for that regime; cavern size needs the mixer power number (bench or maker data)')
# ===================== F7 salt wick =====================
REL = '/workspace/legal/09-new-ideas/released-four-dec10'
Lw = open(REL + '/data/nist-water-sat.txt').read.splitlines; hdr = Lw[0].split('\t'); ip_ = hdr.index('Pressure (kPa)')
SATp = {float(l.split('\t')[0]): float(l.split('\t')[ip_]) for l in Lw[1:]}; KSp = sorted(SATp)
def psat(T):
    for a, b in zip(KSp, KSp[1:]):
        if a <= T <= b: return SATp[a] + (T - a) / (b - a) * (SATp[b] - SATp[a])
    return SATp[KSp[0]] if T < KSp[0] else SATp[KSp[-1]]
TCc = 647.096
CONDE = {'LiCl': [0.28, 4.30, 0.60, 0.21, 5.10, 0.49, 0.362, -4.75, -0.40, 0.03]}
def aw(w, Tc_):
    p0, p1, p2, p3, p4, p5, p6, p7, p8, p9 = CONDE['LiCl']; t = (Tc_ + 273.15) / TCc
    a = 2 - (1 + (w / p0) ** p1) ** p2; b = (1 + (w / p3) ** p4) ** p5 - 1
    return (a + b * t) * (1 - (1 + (w / p6) ** p7) ** p8 - p9 * math.exp(-((w - 0.1) ** 2) / 0.005))
def hum_ratio(pv, P=101.325): return 0.621945 * pv / (P - pv)   # ASHRAE (PUBLISHED constant 0.621945)
Le = 22.5e-6 / 0.26e-4   # air alpha 300 K (Incropera A.4) over water-air diffusivity 0.26e-4 m2/s at 298 K (Incropera A.8)
S108 = {}
for lab, (gap, Lc, u, w) in {'worst (gap 3 mm, 5 cm, 2 m/s, LiCl 0.30)': (3e-3, 0.05, 2.0, 0.30), 'middle (2 mm, 15 cm, 1 m/s, 0.35)': (2e-3, 0.15, 1.0, 0.35), 'best (1 mm, 30 cm, 0.5 m/s, 0.40)': (1e-3, 0.30, 0.5, 0.40)}.items:
    k_, cp_, rho_ = 0.0262, 1006.0, 1.177          # same air values as runs_f7.py on file
    h = 7.54 * k_ / (2 * gap); ntu = 2 * h * Lc / (rho_ * u * gap * cp_); ntu_m = ntu / Le ** (2 / 3)   # Chilton-Colburn analogy (PUBLISHED)
    eps_m = ntu_m / (1 + ntu_m)
    for Ta, RH in ((30.0, 70.0), (25.0, 50.0)):
        Win = hum_ratio(RH / 100 * psat(Ta)); Wwall = hum_ratio(aw(w, Ta) * psat(Ta))   # wick at air temperature ASSUMED
        dW = eps_m * (Win - Wwall)
        Wout = Win - dW
        S108[f'{lab} | air {Ta:g} C {RH:g} %'] = dict(NTU_heat=r6(ntu), NTU_mass=r6(ntu_m), mass_effectiveness=r6(eps_m), W_in_g_per_kg=r6(Win * 1e3), W_wick_eq_g_per_kg=r6(Wwall * 1e3),
            water_taken_g_per_kg_air=r6(dW * 1e3), outlet_RH_pct=r6(100 * (Wout * 101.325 / (0.621945 + Wout)) / psat(Ta)), water_g_per_h_per_m3h_air=r6(dW * 1e3 * rho_))
OUT['S108_F7_salt_wick_moisture'] = dict(label='MODELED: plane-channel Nu 7.54 and NTU form on file, Chilton-Colburn heat-mass analogy, equilibrium over LiCl by Conde (2004) Table 3 and NIST saturation (PUBLISHED); Le from Incropera air and water-air diffusivity; channel sizes and strengths ASSUMED', Lewis_number=r6(Le), rows=S108,
    open_part='salt carry-over from a wick into the air: no published entrainment figure for a held (non-sprayed) wick was found; bench item')
# ===================== F8 see-through relay =====================
S113 = {}
for lab, lat in (('worst (200 ms, UNECE R46 6.2.2.3.4.3 upper limit)', 0.200), ('middle (100 ms ASSUMED)', 0.100), ('best (50 ms ASSUMED)', 0.050)):
    row = {}
    for sc, rate in (('pedestrian 1.5 m/s crossing at 5 m', math.degrees(1.5 / 5.0)), ('vehicle turning 15 deg/s yaw', 15.0), ('vehicle turning 30 deg/s yaw', 30.0)):
        err = rate * lat
        row[sc] = dict(angular_rate_deg_s=r6(rate), image_offset_deg=r6(err), offset_vs_pillar_9p7982deg=r6(err / 9.7982))
    S113[lab] = row
OUT['S113_F8_camera_layer_lag'] = dict(label='DERIVED: offset = angular rate x latency; latency limit PUBLISHED (UNECE R46 para 6.2.2.3.4.3, below 200 ms at 22 +/- 5 C; quoted by Android AOSP); scene rates ASSUMED; pillar 9.7982 deg MODELED on file', rows=S113,
    note='the passive relay share T has no lag; only the top-up share (1 - T) lags, so the visible ghost is (1 - T) of the scene at this offset')
PC_RHO = 1200.0  # Makrolon 2405 density 1.20 g/cm3 ISO 1183 (PUBLISHED)
M_DRONE = 0.249  # DJI Mini 4 Pro takeoff weight below 249 g (PUBLISHED, upper value used)
S115 = {}
for lab, (r_, t_) in {'worst (sphere radius 0.15 m, 1.5 mm)': (0.15, 1.5e-3), 'middle (0.125 m, 1.0 mm)': (0.125, 1.0e-3), 'best (0.10 m, 0.5 mm)': (0.10, 0.5e-3)}.items:
    m = 4 * math.pi * r_ ** 2 * t_ * PC_RHO
    S115[lab] = dict(shell_mass_g=r6(m * 1e3), mass_add_pct_of_249g=r6(100 * m / M_DRONE))
OUT['S115_F8_drone_shell_mass'] = dict(label='DERIVED: full spherical polycarbonate shell 4 pi r^2 t rho (PUBLISHED density); radius and thickness ASSUMED; reference drone mass PUBLISHED', rows=S115, before='5 to 15 % (Nov 26 run, needs-sim)')
# ===================== XRUN-L6 channel switching: turbulence and entrance =====================
def fapp_pp(L_over_DhRe):   # Shah (1978) apparent friction, parallel plates: fRe 24, K 0.674, C 0.000029 (PUBLISHED)
    xp = L_over_DhRe
    return (3.44 / math.sqrt(xp) + (24 + 0.674 / (4 * xp) - 3.44 / math.sqrt(xp)) / (1 + 0.000029 * xp ** -2))
S123 = {}
nu_w = 0.855e-3 / 997.0   # water 300 K (Incropera A.6: mu 855e-6, rho 1/1.003e-3 ~ 997)
for r in (1.25, 2.0, 3.0, 4.0, 5.0):
    row = dict(laminar_flow_ratio=r6(r ** 3), turbulent_flow_ratio_blasius=r6(r ** (1.25 / 1.75 + 1)))
    # entrance: thin gap 0.5 mm, length 50 mm, mean speed so thin-gap Re = 200; wide gap at the same pressure drop solved by bisection
    g0 = 0.5e-3; Lch = 0.05; Dh0 = 2 * g0; V0 = 200 * nu_w / Dh0
    fa0 = fapp_pp(Lch / (Dh0 * 200)) / 200; dp = 4 * fa0 * (Lch / Dh0) * 0.5 * 997 * V0 ** 2
    g1 = r * g0; Dh1 = 2 * g1; lo, hi = 1e-6, 10.0
    for _ in range(200):
        V = (lo + hi) / 2; Re1 = V * Dh1 / nu_w
        dp1 = 4 * fapp_pp(Lch / (Dh1 * Re1)) / Re1 * (Lch / Dh1) * 0.5 * 997 * V * V
        lo, hi = (V, hi) if dp1 < dp else (lo, V)
    row['laminar_with_entrance_flow_ratio'] = r6((V * g1) / (V0 * g0)); row['wide_gap_Re'] = r6(V * Dh1 / nu_w)
    row['wide_gap_turbulent_if_Re_above_2300'] = bool(V * Dh1 / nu_w > 2300)
    S123[f'gap ratio {r}'] = row
OUT['S123_XRUN_L6_turbulence_entrance'] = dict(label='DERIVED: laminar r^3 (on file); turbulent Blasius f = 0.079 Re^-0.25 gives Q ~ r^1.714 at fixed pressure drop (PUBLISHED relation); developing flow by Shah (1978) apparent friction for parallel plates (PUBLISHED); water 300 K properties PUBLISHED (Incropera); channel sizes ASSUMED', rows=S123,
    open_part='shaper wear on soft cell walls: no wear data for the wall materials; bench item')
# ===================== write =====================
OUT['RECAPTURE_LEDGER'] = dict(rule='every energy or power ratio <= 1', checks=len(LEDGER), all_ok=all(x['ok'] for x in LEDGER), max_ratio=max(x['ratio'] for x in LEDGER))
if __name__ == '__main__':
    json.dump(OUT, open(os.path.join(H, 'SIMS_31.json'), 'w'), indent=1)
    print('written', len(OUT), 'sections; ledger', OUT['RECAPTURE_LEDGER'])
