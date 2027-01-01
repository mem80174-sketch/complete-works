#!/usr/bin/env python3
# REAL-RESULTS-VS-PACKETS-DEC10: follow-up optimization sims on the items that hit physics limits or surprises
# in DEEP-SIMS-31-DEC10 and LEFTOVERS-DEEP-SIMS-DEC10. . No claim text.
# Run Dec 10-11, 2026 (America/Los_Angeles). Public packets only; nothing sealed or private is read or used.
# Labels: PUBLISHED (cited value or relation, unrounded), DERIVED (arithmetic on published relations),
# MODELED (numerical model output), ASSUMED (input chosen and swept).
# Recapture ledger: every energy or power share is checked <= 1 (no over-unity).
import json, math, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__))
OUT = {}
LEDGER = []
def ledger(name, val):
    v = float(val); within = v <= 1.0 + 1e-9
    LEDGER.append(dict(item=name, ratio=v, within_limit=within))
    if not within: raise SystemExit('OVER-UNITY: ' + name + ' ' + repr(v))
    return v
def r6(x): return float(f'{x:.6g}')
g = 9.80665            # PUBLISHED standard gravity
RHO_SW = 1026.0210     # PUBLISHED ITTC 7.5-02-01-03 Rev 03, seawater 15 C (same as DEEP-SIMS-31)

# =============== FU1 wave barriers: spacing windows, 2 and 3 rows, broadband ===============
# Single row passes T1 = exp(-2kd) of the energy (Wiegel 1960 relation on file), k = 2 pi / lambda (deep water).
# Row modeled as a lossless symmetric point scatterer (delta form, ASSUMED): transfer matrix [[1+ib, ib],[-ib, 1-ib]],
# |t|^2 = 1/(1+b^2). This reproduces the DEEP-SIMS-31 two-row extremes (Airy form) and fixes a reflection phase of 90 deg,
# so the s/lambda positions of windows below are for that phase (a real barrier shifts them; the window WIDTHS hold).
def rows_T(T1, s_over_lam, n):
    b = math.sqrt(1.0 / T1 - 1.0)
    Ms = np.array([[1 + 1j * b, 1j * b], [-1j * b, 1 - 1j * b]])
    ph = 2 * math.pi * s_over_lam
    P = np.array([[np.exp(1j * ph), 0], [0, np.exp(-1j * ph)]])
    M = np.eye(2, dtype=complex)
    for k in range(n):
        M = M @ Ms
        if k < n - 1: M = M @ P
    return 1.0 / abs(M[0, 0]) ** 2
FU1 = {}
sgrid = np.round(np.arange(0.0, 1.0001, 0.0005), 6)
for dl in (0.1, 0.159, 0.2):
    T1 = math.exp(-4 * math.pi * dl)
    row = dict(single_row_blocked=r6(1 - T1))
    for n in (2, 3):
        Ts = np.array([rows_T(T1, s, n) for s in sgrid])
        for T in Ts: ledger(f'FU1 transmitted dl {dl} n {n}', T)
        B = 1 - Ts
        bmax, bmin = B.max, B.min
        best_s = sgrid[np.argmax(B)]; dead_s = sgrid[np.argmin(B)]
        # windows inside one period (0 to 0.5) where blocking is within 1 % (absolute) of its max, and dead zones below 0.5
        inP = sgrid <= 0.5
        good = sgrid[inP & (B >= bmax - 0.01)]
        dead = sgrid[inP & (B <= 0.5)]
        indep = 1 - T1 ** n
        good95 = sgrid[inP & (B >= 0.95)]
        row[f'{n} rows'] = dict(blocked_max=r6(bmax), at_s_over_lambda=float(best_s), blocked_min=r6(bmin), dead_at_s_over_lambda=float(dead_s),
            window_within_0p01_of_max=[float(good.min), float(good.max)] if len(good) else None,
            window_width_within_0p01=r6((good.max - good.min) if len(good) else 0),
            share_of_spacings_blocking_ge_0p95=r6(len(good95) / inP.sum),
            dead_zone_blocked_le_0p5=[float(dead.min), float(dead.max)] if len(dead) else None,
            share_of_spacings_blocking_le_0p5=r6(len(dead) / inP.sum),
            blocked_if_rows_independent_old_claim=r6(indep),
            blocked_mean_over_all_spacings=r6(B[inP].mean))
    FU1[f'draft/wavelength {dl}'] = row
# broadband: Pierson-Moskowitz spectrum (PUBLISHED form, 1964) S(w) ~ w^-5 exp(-5/4 (wp/w)^4); deep-water lambda = 2 pi g / w^2 (PUBLISHED)
def pm_weights(Tp, w):
    wp = 2 * math.pi / Tp
    S = w ** -5 * np.exp(-1.25 * (wp / w) ** 4)
    return S / S.sum
BB = {}
D_FIX = 10.0
for Tp in (6.0, 8.0, 10.0, 12.0):
    wp = 2 * math.pi / Tp; lam_p = 2 * math.pi * g / wp ** 2
    w = np.linspace(0.5 * wp, 3.0 * wp, 600); W = pm_weights(Tp, w); lam = 2 * math.pi * g / w ** 2
    d = D_FIX   # fixed barrier draft in metres (ASSUMED), so the sea state, not the scale, changes
    res = {}
    for n in (1, 2, 3):
        best = None; worst = None
        for s_rel in np.arange(0.05, 1.5001, 0.01):
            s = s_rel * lam_p
            Ts = np.array([rows_T(math.exp(-4 * math.pi * d / L), s / L, n) if n > 1 else math.exp(-4 * math.pi * d / L) for L in lam])
            blk = float(1 - (W * Ts).sum)
            ledger(f'FU1 broadband Tp {Tp} n {n}', 1 - blk)
            if best is None or blk > best[1]: best = (s_rel, blk)
            if worst is None or blk < worst[1]: worst = (s_rel, blk)
            if n == 1: break
        res[f'{n} rows'] = dict(best_blocked=r6(best[1]), best_spacing_over_peak_lambda=r6(best[0]), best_spacing_m=r6(best[0] * lam_p), worst_spacing_m=r6(worst[0] * lam_p),
                                worst_blocked=r6(worst[1]), worst_spacing_over_peak_lambda=r6(worst[0]))
    BB[f'Tp {Tp:g} s (peak lambda {r6(lam_p)} m, draft {r6(d)} m)'] = res
OUT['FU1_wave_barriers'] = dict(label='DERIVED single-row energy exp(-2kd) (Wiegel 1960, PUBLISHED relation on file); MODELED lossless delta-form row (reflection phase 90 deg ASSUMED) composed by transfer matrix; spacing swept s/lambda 0 to 1 in 0.0005 steps; broadband over a PUBLISHED Pierson-Moskowitz spectrum shape with a fixed 10 m draft ASSUMED (spectrum band 0.5 to 3 x peak frequency)',
    monochromatic=FU1, broadband_PM=BB,
    note='blocked energy here is reflected, not absorbed (lossless rows); window positions repeat every 0.5 in s/lambda; real reflection phase sets where the window sits and needs a tank test or a BEM run on the actual barrier shape')

# =============== FU2 clear drone shell by craft size and coverage ===============
PC_RHO = 1200.0   # Makrolon 2405, 1.20 g/cm3 ISO 1183 (PUBLISHED, on file)
classes = {'249 g mini (DJI Mini 4 Pro class, below 249 g PUBLISHED)': 0.249, '2 kg': 2.0, '10 kg': 10.0, '25 kg': 25.0}
R0 = 0.125   # m, middle envelope radius of the 249 g case (on file)
cover = {'full sphere': 1.0, 'upper canopy cap to 30 deg below equator (share 0.75)': 0.75, 'upper hemisphere canopy (0.5)': 0.5,
         'top cap 60 deg half-angle (share 0.25)': 0.25, 'side skirt band +/-15 deg (share 0.258819)': math.sin(math.radians(15)),
         'relay window patches only (share 0.1)': 0.1}
FU2 = {}
for cn, M in classes.items:
    R = R0 * (M / 0.249) ** (1 / 3)   # envelope radius scales with mass^(1/3) (ASSUMED geometric similarity)
    rows = {}
    for t_mm in (0.5, 1.0, 1.5, 2.0):
        full = 4 * math.pi * R ** 2 * t_mm * 1e-3 * PC_RHO
        rr = {}
        for kn, sh in cover.items:
            pct = 100 * full * sh / M
            rr[kn] = r6(pct)
        # largest coverage share that keeps the add at or under 10 % and 15 %
        rr['max_share_for_10pct'] = r6(min(1.0, 0.10 * M / full))
        rr['max_share_for_15pct'] = r6(min(1.0, 0.15 * M / full))
        rows[f'wall {t_mm} mm (full shell {r6(full*1e3)} g)'] = rr
    FU2[f'{cn}: envelope radius {r6(R)} m'] = rows
OUT['FU2_drone_shell'] = dict(label='DERIVED: shell mass = coverage share x 4 pi R^2 t rho with PUBLISHED polycarbonate density; envelope radius scaled as mass^(1/3) from the on-file 0.125 m (ASSUMED); wall thickness and coverage ASSUMED; mass add in % of takeoff mass',
    rows=FU2, note='spherical cap share = (1 - cos a)/2 for a cap of half-angle a; equatorial band +/- b share = sin b; does not include the mass saved where the clear shell replaces an existing opaque body shell')

# =============== FU3 magnetic supports: eddy-drag fix ===============
W_inner = 10000.0 * g; GM_in = 0.5; r_ring = 2.0; A_pole = 1.0; t_plate = 0.01; a_pole = 1.0   # same ASSUMED sizes as DEEP-SIMS-31 #84
w_roll = math.radians(10) * 2 * math.pi / 10.0
MAT = {
 'aluminum solid (2.65e-8 ohm m PUBLISHED, on file)': (2.65e-8, 1.0),
 'aluminum slotted, 50 mm strips': (2.65e-8, (0.05 / a_pole) ** 2),
 'aluminum slotted, 20 mm strips': (2.65e-8, (0.02 / a_pole) ** 2),
 'aluminum laminated, 5 mm laminations': (2.65e-8, (0.005 / a_pole) ** 2),
 'stainless 304 solid (7.2e-7 ohm m, typical datasheet value, recheck)': (7.2e-7, 1.0),
 'CFRP backing (in-plane 1e4 S/m ASSUMED; range 5e3 to 5e4)': (1e-4, 1.0),
 'MnZn ferrite flux return (about 1 ohm m ASSUMED typical)': (1.0, 1.0),
 'GFRP backing (insulator, effectively 0 eddy current)': (None, 0.0),
}
FU3 = {}
for mn, (rho_e, fac) in MAT.items:
    rr = {}
    for lab, B in (('B 0.5 T', 0.5), ('B 0.3 T', 0.3), ('B 0.1 T', 0.1)):
        sig = 0.0 if rho_e is None else 1.0 / rho_e
        c_ = sig * B * B * t_plate * A_pole * fac
        torque = c_ * (w_roll * r_ring) * r_ring
        s_ = torque / (W_inner * GM_in)
        rr[lab] = dict(drag_coeff_Ns_per_m=r6(c_), inner_tilt_deg=(r6(math.degrees(math.asin(s_))) if s_ < 1 else 'inner turns with the shell'))
    FU3[mn] = rr
OUT['FU3_magnetic_supports'] = dict(label='DERIVED low-speed eddy drag F = sigma v B^2 x plate volume (upper bound, as DEEP-SIMS-31 #84); slotting or laminating MODELED by the lamination scaling (w/a)^2 with a = 1 m pole span (from eddy loss P = sigma w^2 (dB/dt)^2 / 12, PUBLISHED lamination relation; scaling to the plate ASSUMED); resistivities: Al PUBLISHED on file; 304, CFRP and ferrite typical values ASSUMED',
    rows=FU3, note='with no conductor in the field there is no eddy drag but also no passive electrodynamic lift; Earnshaw still requires active gap control (bench item stays open)')

# =============== FU4 200 m pressure hull: ring-stiffened vs unstiffened, SF >= 2.0 ===============
E_st, nu, RHO_ST = 200e9, 0.3, 7850.0   # nominal steel modulus, Poisson ratio and density ASSUMED
SF = 2.0
p200 = RHO_SW * g * 200
MATS = {'A36 (250 MPa, ASTM A36/A36M-19 PUBLISHED)': 250e6, '80 ksi class (551.581 MPa, ASSUMED grade)': 80 * 6894.757e3}
def wt_pcr(t, D, L):   # Windenburg-Trilling interframe shell buckling (PUBLISHED, DTMB 1934 form)
    den = (1 - nu ** 2) ** 0.75 * (L / D - 0.45 * math.sqrt(t / D))
    return 2.42 * E_st * (t / D) ** 2.5 / den if den > 0 else float('inf')
FU4 = {}
for mn, sy in MATS.items:
    for D in (2.0, 5.0, 10.0):
        R = D / 2
        t_unst = D * (SF * p200 * (1 - nu ** 2) / (2 * E_st)) ** (1 / 3)   # Bresse-Bryan long cylinder at SF 2
        t_unst = max(t_unst, SF * p200 * R / sy)
        m_unst = RHO_ST * math.pi * D * t_unst
        best = None
        for L in (0.25, 0.4, 0.5, 0.75, 1.0, 1.5, 2.0):
            for t_mm in np.arange(2.0, 120.01, 0.5):
                t = t_mm * 1e-3
                if t < SF * p200 * R / sy: continue                 # hoop yield, shell carries all hoop load (conservative)
                if wt_pcr(t, D, L) < SF * p200: continue              # interframe buckling
                # ring frame: flat bar height h, thickness h/8 (ASSUMED); Levy ring buckling p = 3 E I / (R^3 L) (PUBLISHED); frame yield p L R / A_f
                for h_mm in np.arange(10, 801, 5):
                    h = h_mm * 1e-3; bf = h / 8; I = bf * h ** 3 / 12; Af = bf * h
                    if 3 * E_st * I / ((R + h / 2) ** 3 * L) < SF * p200: continue
                    if p200 * L * R / Af > sy / SF: continue
                    m = RHO_ST * (math.pi * D * t + Af * 2 * math.pi * (R + h / 2) / L)
                    if best is None or m < best['mass_kg_per_m']:
                        best = dict(ring_spacing_m=L, shell_t_mm=r6(t_mm), frame_h_mm=r6(h_mm), frame_t_mm=r6(h_mm / 8), mass_kg_per_m=r6(m))
                    break
                break
        sph_t = max(SF * p200 * D / (4 * sy), R * math.sqrt(SF * p200 * math.sqrt(3 * (1 - nu ** 2)) / (2 * E_st * 0.5)))
        FU4[f'{mn} | D {D:g} m'] = dict(unstiffened_t_mm=r6(t_unst * 1e3), unstiffened_mass_kg_per_m=r6(m_unst), ring_stiffened_best=best,
            mass_ratio_stiffened_over_unstiffened=r6(best['mass_kg_per_m'] / m_unst) if best else None,
            sphere_t_mm_knockdown_0p5=r6(sph_t * 1e3))
OUT['FU4_hull_200m'] = dict(label='DERIVED: gauge pressure rho g h with PUBLISHED ITTC seawater density; Bresse-Bryan long cylinder, Windenburg-Trilling interframe buckling, Levy ring buckling and hoop yield (PUBLISHED classical relations); safety factor 2.0 on every mode; E, nu, steel density, flat-bar frame proportion h/8 and sphere knockdown 0.5 ASSUMED',
    pressure_Pa=p200, rows=FU4, note='frame tripping, frame-shell interaction and out-of-roundness are not modeled; a class rule (for example ABS or DNV submersible rules) sets the final scantlings')

# =============== FU5 lock tab bending ===============
YIELD = {'A36 (250 MPa PUBLISHED, on file)': (250e6, 7850.0), '6061-T6 (276 MPa PUBLISHED, on file)': (276e6, 2700.0),
         '4140 annealed (417.1 MPa, typical datasheet value, recheck)': (417.1e6, 7850.0), '4140 quenched and tempered (655 MPa ASSUMED grade)': (655e6, 7850.0),
         'Ti-6Al-4V Grade 5 annealed (880 MPa PUBLISHED, on file)': (880e6, 4430.0)}
def tab_cap(sy, b_tip, h, taper):   # first-yield capacity per metre, tip load, linear taper from b_tip to b_root = taper x b_tip
    xs = np.linspace(1e-9, h, 2001); b = b_tip + (taper - 1) * b_tip * xs / h
    worst = np.max(6 * xs / b ** 2)     # sigma = 6 F x / b(x)^2 per metre (PUBLISHED beam relation)
    return sy / worst
FU5 = {}
for mn, (sy, rho_m) in YIELD.items:
    rr = {}
    for b_mm in (1.0, 2.0, 4.0, 6.0):
        for h_mm in (1.0, 2.0, 4.0):
            for taper in (1.0, 1.5, 2.0):
                cap = tab_cap(sy, b_mm * 1e-3, h_mm * 1e-3, taper)
                rr[f'tip {b_mm:g} mm, height {h_mm:g} mm, root/tip {taper:g}'] = dict(first_yield_N_per_m=r6(cap), plastic_collapse_N_per_m=r6(cap * 1.5))
    FU5[mn] = rr
check = tab_cap(250e6, 1e-3, 2e-3, 1.0)
OUT['FU5_lock_tab'] = dict(label='DERIVED: cantilever tab, sigma = 6 F x / b(x)^2 (PUBLISHED beam relation), first yield and rectangular plastic collapse (factor 1.5, PUBLISHED); taper models a root fillet or gusset (ASSUMED shape); yields as labeled; densities nominal ASSUMED',
    reproduces_DEEP_SIMS_31_A36_worst_N_per_m=r6(check), rows=FU5,
    note='fatigue needs the notch factor of the real root radius; a margin still needs the frame and engine load cases')

# =============== FU6 channel switching in turbulent flow ===============
nu_w = 0.855e-3 / 997.0   # water 300 K (Incropera, PUBLISHED, as DEEP-SIMS-31)
def fD(Re):   # Churchill 1977 all-regime friction (PUBLISHED form), laminar term adapted to parallel plates (96/Re, ASSUMED adaptation), smooth wall
    A = (2.457 * math.log(1 / ((7 / Re) ** 0.9))) ** 16; Bc = (37530 / Re) ** 16
    return 8 * ((12 / Re) ** 12 + 1 / (A + Bc) ** 1.5) ** (1 / 12)
def flow_ratio(r, Re0):
    g0 = 0.5e-3; Dh0 = 2 * g0; L = 0.05; V0 = Re0 * nu_w / Dh0
    dp = fD(Re0) * (L / Dh0) * 0.5 * 997 * V0 ** 2
    Dh1 = 2 * r * g0; lo, hi = 1e-7, 50.0
    for _ in range(200):
        V = (lo + hi) / 2; Re1 = V * Dh1 / nu_w
        dp1 = fD(Re1) * (L / Dh1) * 0.5 * 997 * V * V
        lo, hi = (V, hi) if dp1 < dp else (lo, V)
    return (V * r * g0) / (V0 * g0), V * Dh1 / nu_w
FU6 = {}
for Re0 in (20, 50, 200, 1000):
    rr = {}
    for r in (1.25, 2.0, 3.0, 4.0, 5.0, 8.0, 10.0):
        q, Re1 = flow_ratio(r, Re0)
        rr[f'gap ratio {r:g}'] = dict(flow_ratio=r6(q), wide_Re=r6(Re1), laminar_cube=r6(r ** 3), share_of_cube=r6(q / r ** 3), wetted_area_ratio_thin_over_wide=r6(r))
    FU6[f'thin-gap Re {Re0}'] = rr
# staging: N parallel channels, k wide -> total flow / all-thin flow = 1 + k/N (q - 1): staging gives steps, not a larger end ratio
stg = {}
q5, _ = flow_ratio(5.0, 200)
for N in (4, 8, 16):
    stg[f'N {N}'] = [r6(1 + k / N * (q5 - 1)) for k in range(0, N + 1, max(1, N // 4))]
OUT['FU6_channel_switching'] = dict(label='MODELED: fixed pressure drop, fully developed smooth parallel-plate flow with the PUBLISHED Churchill (1977) all-regime friction form (laminar term set to 96/Re for plates, ASSUMED adaptation); thin gap 0.5 mm, length 50 mm ASSUMED; water 300 K PUBLISHED',
    rows=FU6, parallel_staging_gap_ratio_5_Re200=stg,
    note='entrance effects not in this sweep (DEEP-SIMS-31 #123 has them); staging in parallel or series gives finer steps but the end ratio stays the single-channel ratio')

# =============== FU7 044 light loop + heat-switched door, net ===============
rng = np.random.default_rng(20261211)
def trap_cyl(n_core, n_out, Nr=400000):   # same Monte Carlo as DEEP-SIMS-31 #40
    r = np.sqrt(rng.random(Nr)); ph = 2 * np.pi * rng.random(Nr)
    x0, y0 = r * np.cos(ph), r * np.sin(ph)
    mu = 2 * rng.random(Nr) - 1; az = 2 * np.pi * rng.random(Nr)
    st = np.sqrt(1 - mu ** 2); dx, dy = st * np.cos(az), st * np.sin(az)
    a = dx ** 2 + dy ** 2; b = 2 * (x0 * dx + y0 * dy); c = x0 ** 2 + y0 ** 2 - 1
    with np.errstate(invalid='ignore', divide='ignore'):
        tt = (-b + np.sqrt(b * b - 4 * a * c)) / (2 * a)
    xh, yh = x0 + tt * dx, y0 + tt * dy
    cosi = np.abs(xh * dx + yh * dy)
    trapped = np.where(a < 1e-12, True, np.sqrt(np.clip(1 - cosi ** 2, 0, 1)) > n_out / n_core)
    return float(trapped.mean)
Rbs = (0.951 - 0.733) / (1 - 0.733)   # DERIVED from the PUBLISHED 73.3 % / 95.1 % pair (on file)
def malitson(lam_um):
    B = (0.6961663, 0.4079426, 0.8974794); C = (0.0684043, 0.1162414, 9.896161); l2 = lam_um ** 2
    return math.sqrt(1 + sum(bb * l2 / (l2 - cc * cc) for bb, cc in zip(B, C)))
n_sil = malitson(1.55)
n_caf2 = 1.4261   # CaF2 near 1.55 um, about 1.426 (ASSUMED typical; Malitson 1963 dispersion not re-read)
CORES = {'silicon nitride core 1.977 (PUBLISHED, Arbabi 2013) in silica': (1.977, n_sil), 'silicon nitride core 1.977 in air': (1.977, 1.0),
         'CaF2 core in air': (n_caf2, 1.0), 'silica core in air (on file best case)': (n_sil, 1.0), 'gel 1.35 in air (on file middle case)': (1.35, 1.0)}
TRAP = {}
for k, (nc, no) in CORES.items:
    t0 = ledger('FU7 trap ' + k, trap_cyl(nc, no)); TRAP[k] = dict(no_bandstop=r6(t0), with_bandstop=r6(ledger('FU7 bs ' + k, t0 + (1 - t0) * Rbs)))
DOOR = {'Si3N4 thermo-optic (DEEP-SIMS-31 #39)': (0.258692, 0.607696, 0.897369), 'CaF2 thermo-optic (#39)': (0.998075, 0.999291, 0.999846), 'gel thermo-optic (#39)': (1.24243e-243, 3.3152e-90, 3.51747e-20)}
# electro-optic door for gel: kept = exp(-t_sw / tau), tau 0.8503 ns (on file), switch 100 / 50 / 10 ps ASSUMED
EO = tuple(math.exp(-t / 0.8503e-9) for t in (100e-12, 50e-12, 10e-12))
DOOR['gel electro-optic, switch 100 / 50 / 10 ps ASSUMED'] = EO
NET = {
 'Si3N4 ring in silica + thermo-optic door': (TRAP['silicon nitride core 1.977 (PUBLISHED, Arbabi 2013) in silica (with_bandstop)'.replace(' (with_bandstop)', '')]['with_bandstop'], DOOR['Si3N4 thermo-optic (DEEP-SIMS-31 #39)']),
 'CaF2 resonator in air + thermo-optic door': (TRAP['CaF2 core in air']['with_bandstop'], DOOR['CaF2 thermo-optic (#39)']),
 'gel loop in air + thermo-optic door': (TRAP['gel 1.35 in air (on file middle case)']['with_bandstop'], DOOR['gel thermo-optic (#39)']),
 'gel loop in air + electro-optic door': (TRAP['gel 1.35 in air (on file middle case)']['with_bandstop'], EO),
}
NETR = {}
for k, (tr, dr) in NET.items:
    vals = [ledger('FU7 net ' + k, tr * d) for d in dr]
    NETR[k] = dict(loop_trap_with_bandstop=tr, door_kept_worst_mid_best=[r6(x) for x in dr], net_worst_mid_best=[r6(x) for x in vals])
OUT['FU7_044_loop_plus_door'] = dict(label='MODELED: loop trapping by the DEEP-SIMS-31 Monte Carlo (400000 rays, seed 20261211) with single-bounce band-stop R DERIVED from the PUBLISHED 73.3 / 95.1 % pair; door retention from DEEP-SIMS-31 #39 (MODELED); net = trapping x door retention (independent stages ASSUMED)',
    trapping=TRAP, net=NETR, note='trapping is for re-emitted light reaching a wall, the door share is for held light during a switch; the product is a per-event net share, not a hold time; bends not modeled')

OUT['RECAPTURE_LEDGER'] = dict(rule='every energy or power share <= 1', checks=len(LEDGER), all_within_limit=all(x['within_limit'] for x in LEDGER), max_ratio=max(x['ratio'] for x in LEDGER))
if __name__ == '__main__':
    json.dump(OUT, open(os.path.join(H, 'FOLLOWUP_OPT_SIMS.json'), 'w'), indent=1)
    print('written', len(OUT), 'sections; ledger', OUT['RECAPTURE_LEDGER'])
