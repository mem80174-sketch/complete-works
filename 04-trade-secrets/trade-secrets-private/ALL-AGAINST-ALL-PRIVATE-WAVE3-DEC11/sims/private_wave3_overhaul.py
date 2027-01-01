#!/usr/bin/env python3
# PRIVATE - TRADE SECRET - DO NOT SHARE
# ref-item Wave-3 Private and Syldrun Leftover-Closer. .
# Paper models only. Deterministic: fixed seeds 151 / 1510 / 4151, no clock reads.
# Tags: [PUBLISHED] literature value (recalled, re-verify before citing), [MODELED] simulation output,
# [DERIVED] closed form from stated inputs, [ASSUMED] input chosen for this run.
import json, math, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "results", "private_wave3_overhaul.json")

def f(x):
    return float(x)

def db10(x):
    return 10.0 * math.log10(x)

# Wave-2 anchors (copied from PRIVATE-WAVE2-REPORT.md)
W2 = {
    "T4_reversed_band_mean_dB_aerogel": -100.007,
    "T1_earth_like_band_mean_dB": -34.6843,
    "T1_monolithic_band_mean_dB": -8.39911,
    "crush_crust_inner_vault_N": 21393.1,
    "rigid_impact_N": 970210.0,
    "gravity_local_ballast_E": 10.6881,
    "gravity_voids_only_E": 63.8955,
    "gravity_shell34_order3_E": 51.757,
    "void_deficit_kg": 4.84392e6,
    "seismic_active_cov0p9_dB": -9.93021,
    "seismic_decoys21_pick": 0.0454545,
    "G3_load_mimic_STACK4_catch": 0.078,
    "G3_single_current_catch": 0.300333,
    "switchoff_2of5_owner": 0.999879,
    "switchoff_2of5_spoof": 1.43153e-06,
    "switchoff_2of5_common_cause_owner": 0.949885,
    "mag_room2m_dB": 18.2196,
    "mag_pod1m_dB": 24.1478,
    "mag_gap_dB": 5.92821,
}

R = {"meta": {
    "task": "ref-item-151 Wave-3 private and Syldrun leftover-closer",
    "inventor": "the project",
    "seeds": [151, 1510, 4151],
    "note": "paper models; every result needs hardware prototyping, bench tests and red-teaming",
    "wave2_anchors": W2,
}}

# =====================================================================
# A. Load-bearing structural gels / hybrid cores
# =====================================================================
# material: rho kg/m3, E static Pa, dynamic factor q (E_dyn = q*E), loss eta, compressive strength MPa
MAT = {
    "soil": (1800.0, 0.2e9, 1.0, 0.05, None),
    "concrete": (2400.0, 30e9, 1.0, 0.02, 30.0),
    "steel": (7850.0, 200e9, 1.0, 0.001, 250.0),
    "UHPC": (2500.0, 50e9, 1.0, 0.02, 150.0),
    "CFRP_quasi_iso": (1600.0, 70e9, 1.0, 0.01, 570.0),
    "B4C": (2520.0, 450e9, 1.0, 0.001, 2900.0),
    "carbon_nanolattice": (300.0, 3e9, 1.0, 0.02, 50.0),
    "diamond_lonsdaleite_coat": (3510.0, 1050e9, 1.0, 0.0005, 5000.0),
    "sand_fill_confined": (1600.0, 0.1e9, 1.0, 0.1, 2.0),
    "al_foam": (400.0, 1e9, 1.0, 0.05, 5.0),
    "graphene_aerogel_10kgm3": (10.0, 1e5, 1.0, 0.1, 0.01),
    "rubber_pad": (1100.0, 5e6, 1.0, 0.1, 10.0),
    "butyl_viscoelastic": (1200.0, 30e6, 1.0, 0.6, 8.0),
    "PU_elastomer_gel_core": (1150.0, 15e6, 1.0, 0.35, 12.0),
    "al_foam_gel_filled": (1000.0, 1.2e9, 1.0, 0.25, 6.0),
}

def hex_gel(phi, Es=70e9, rhos=1600.0, sig_s=570.0, gel=(1100.0, 2e6, 0.8), q=1.0):
    # hex-carbon honeycomb (CFRP-class wall) at relative density phi, filled with viscoelastic gel.
    # out-of-plane honeycomb: E ~ phi*Es (Gibson-Ashby), strength ~ phi*sig_s when the gel stabilizes walls [ASSUMED]
    rho = phi * rhos + (1 - phi) * gel[0]
    E = phi * Es + (1 - phi) * gel[1]
    eta = (phi * Es * 0.01 + (1 - phi) * gel[1] * gel[2]) / E
    return (rho, E, q, eta, phi * sig_s)

def nanolattice_gel(phi):
    # glassy-carbon nanolattice skeleton (stretch-dominated: E ~ phi*Es, Es 30 GPa, sig ~ phi*sig_s 3000 MPa) [ASSUMED]
    gel = (1100.0, 2e6, 0.8)
    rho = phi * 1500.0 + (1 - phi) * gel[0]
    E = phi * 30e9 + (1 - phi) * gel[1]
    eta = (phi * 30e9 * 0.02 + (1 - phi) * gel[1] * gel[2]) / E
    return (rho, E, 1.0, eta, phi * 3000.0)

def qzs(base, q):
    rho, E, _, eta, s = base
    return (rho, E, q, eta, s)

SIGMA_DESIGN = 1.0  # MPa static design pressure [ASSUMED]
STRAIN_MAX = 0.2    # max static strain before bottoming [ASSUMED]

def layer_props(m):
    rho, E, q, eta, s = MAT[m] if isinstance(m, str) else m
    Ed = q * E * (1 + 1j * eta)
    c = np.sqrt(Ed / rho)
    return rho, Ed, c, rho * c

def stack_T(layers, freqs):
    # layers: list of (material, thickness); soil on left, steel on right. Power transmission, (p,v) transfer matrices.
    Z0 = layer_props("soil")[3]
    Zn = layer_props("steel")[3]
    out = []
    for fr in freqs:
        w = 2 * math.pi * fr
        M = np.eye(2, dtype=complex)
        for m, d in layers:
            rho, Ed, c, Z = layer_props(m)
            k = w / c
            L = np.array([[np.cos(k * d), 1j * Z * np.sin(k * d)], [1j * np.sin(k * d) / Z, np.cos(k * d)]])
            M = M @ L
        den = M[0, 0] + M[0, 1] / Zn + Z0 * M[1, 0] + Z0 * M[1, 1] / Zn
        t = 2.0 / den
        T = abs(t) ** 2 * (Z0 / Zn).real
        out.append(10 * math.log10(max(T, 1e-300)))
    return np.array(out)

FREQS = np.logspace(math.log10(20), math.log10(5000), 160)

def reversed_stack(crust, fill, soft, stiff):
    # Wave-3 geometry [ASSUMED]: soil | soft 0.30 | crust 0.15 | soft 0.25 | fill 0.15 | stiff 0.15 | steel  (1.0 m)
    return [(soft, 0.30), (crust, 0.15), (soft, 0.25), (fill, 0.15), (stiff, 0.15)]

def earth_stack(crust, fill, soft, stiff):
    return [(crust, 0.25), (fill, 0.35), (soft, 0.25), (stiff, 0.15)]

def load_check(m):
    rho, E, q, eta, s = MAT[m] if isinstance(m, str) else m
    sf = s / SIGMA_DESIGN
    strain = SIGMA_DESIGN * 1e6 / E
    return sf, strain

def impact(layers, m_drop=10.0, v=10.0, A=0.01, stroke_qzs=0.02):
    # 10 kg at 10 m/s [ASSUMED, as Wave 2], contact area 0.01 m2 [ASSUMED]. Series springs, dynamic moduli.
    # QZS layers: soft tangent over stroke_qzs, then static stiffness. Crushable soft layers cap force at strength*A.
    E0 = 0.5 * m_drop * v * v
    inv_kd = 0.0
    inv_ks = 0.0
    caps = []
    for m, d in layers:
        rho, E, q, eta, s = MAT[m] if isinstance(m, str) else m
        inv_kd += d / (q * E * A)
        inv_ks += d / (E * A)
        caps.append(s * 1e6 * A)
    kd = 1 / inv_kd
    ks = 1 / inv_ks
    if abs(kd - ks) / ks < 1e-9:
        F = v * math.sqrt(kd * m_drop)
        x = F / kd
        bottom = False
    else:
        E1 = 0.5 * kd * stroke_qzs ** 2
        if E1 >= E0:
            F = v * math.sqrt(kd * m_drop); x = F / kd; bottom = False
        else:
            F = kd * stroke_qzs + math.sqrt(2 * (E0 - E1) * ks); x = stroke_qzs + (F - kd * stroke_qzs) / ks; bottom = True
    cap = min(caps)
    crushed = F > cap
    bottomed_crush = False
    peakF = F
    if crushed:
        # crushable layers flow at their plateau (strength*A) over 0.7 of their thickness [ASSUMED densification]
        e_crush = 0.0
        stiff_inv = 0.0
        for (m, d), cp in zip(layers, caps):
            if cp < F:
                e_crush += cp * 0.7 * d
            else:
                rho, E, q, eta, s = MAT[m] if isinstance(m, str) else m
                stiff_inv += d / (q * E * A)
        if e_crush >= E0:
            peakF = cap
        else:
            bottomed_crush = True
            k_rest = 1 / stiff_inv if stiff_inv > 0 else kd
            peakF = max(cap, math.sqrt(2 * (E0 - e_crush) * k_rest))
    return {"peak_force_N": f(peakF), "elastic_force_N": f(F), "deflection_m": f(x),
            "weakest_layer_crushes_one_use": bool(crushed), "crush_stroke_used_up_bottoms_out": bool(bottomed_crush),
            "past_qzs_stroke": bool(bottom)}

A = {"assumptions": {
    "design_static_pressure_MPa_ASSUMED": SIGMA_DESIGN, "max_static_strain_ASSUMED": STRAIN_MAX,
    "geometry_reversed_ASSUMED": "soil | soft 0.30 | crust 0.15 | soft 0.25 | fill 0.15 | stiff 0.15 | steel (1.0 m)",
    "geometry_earth_like_ASSUMED": "soil | crust 0.25 | fill 0.35 | soft 0.25 | stiff 0.15 | steel",
    "band": "20 Hz to 5 kHz, 160 log points; band mean of dB and worst dB",
    "note": "Wave-3 geometry differs from Wave-2, so the Wave-3 aerogel baseline is recomputed here and both are listed"}}

soft_options = {
    "graphene_aerogel_10kgm3_nonload": "graphene_aerogel_10kgm3",
    "hexC_honeycomb_gel_phi0.02": hex_gel(0.02),
    "hexC_honeycomb_gel_phi0.005": hex_gel(0.005),
    "nanolattice_gel_phi0.01": nanolattice_gel(0.01),
    "nanolattice_gel_phi0.002": nanolattice_gel(0.002),
    "hexC_honeycomb_gel_phi0.005_QZS_q0.02": qzs(hex_gel(0.005), 0.02),
    "hexC_honeycomb_gel_phi0.005_QZS_q0.005": qzs(hex_gel(0.005), 0.005),
    "nanolattice_gel_phi0.002_QZS_q0.005": qzs(nanolattice_gel(0.002), 0.005),
    "shear_thickening_gel_in_hexC_phi0.005_impact_q4": qzs(hex_gel(0.005), 1.0),
}
T4 = ("carbon_nanolattice", "carbon_nanolattice", None, "diamond_lonsdaleite_coat")
A["T4_reversed"] = {}
for name, soft in soft_options.items:
    layers = reversed_stack(T4[0], T4[1], soft, T4[3])
    dbs = stack_T(layers, FREQS)
    sf, strain = load_check(soft)
    rho, E, q, eta, s = MAT[soft] if isinstance(soft, str) else soft
    Z = math.sqrt(rho * q * E)
    imp = impact(layers)
    A["T4_reversed"][name] = {"band_mean_dB": f(dbs.mean), "worst_dB": f(dbs.max),
        "soft_layer_static_safety_factor": f(sf), "soft_layer_static_strain": f(strain),
        "carries_design_load": bool(sf >= 2.0 and strain <= STRAIN_MAX),
        "soft_layer_dynamic_impedance_rayl": f(Z), "impact": imp}
# shear-thickening: at impact rates the gel stiffens [ASSUMED x4 dynamic], so impact rises; at low-amplitude vibration it behaves as base gel
st = hex_gel(0.005)
st_imp = (st[0], st[1] * 1.0, 1.0, st[3], st[4])
gel_stiff = (1100.0, 8e6, 0.8)
st4 = hex_gel(0.005, gel=gel_stiff)
A["T4_reversed"]["shear_thickening_gel_in_hexC_phi0.005_impact_q4"]["impact"] = impact(reversed_stack(T4[0], T4[1], st4, T4[3]))
A["T4_reversed"]["shear_thickening_gel_in_hexC_phi0.005_impact_q4"]["note"] = "gel modulus x4 at impact rate [ASSUMED]; shear thickening raises impact force, it does not isolate"

# flanking: aerogel isolation with a parallel load frame of steel columns (area fraction f)
base_aero = stack_T(reversed_stack(T4[0], T4[1], "graphene_aerogel_10kgm3", T4[3]), FREQS)
col = stack_T([("steel", 1.0)], FREQS)
A["T4_aerogel_plus_steel_load_frame_flanking"] = {}
for fa in [0.01, 0.001, 0.0001]:
    lin = (1 - fa) * 10 ** (base_aero / 10) + fa * 10 ** (col / 10)
    d = 10 * np.log10(lin)
    A["T4_aerogel_plus_steel_load_frame_flanking"]["column_area_fraction_%g" % fa] = {"band_mean_dB": f(d.mean), "worst_dB": f(d.max)}
# load frame on QZS isolators: columns carry load, each column has a QZS mount with q 0.005 tangent
qcol = qzs(("steel" and MAT["steel"]), 1.0)
A["T4_aerogel_plus_QZS_isolated_columns"] = {}
for fa in [0.01, 0.001]:
    colq = stack_T([("steel", 0.85), (qzs(MAT["PU_elastomer_gel_core"], 0.005), 0.15)], FREQS)
    lin = (1 - fa) * 10 ** (base_aero / 10) + fa * 10 ** (colq / 10)
    d = 10 * np.log10(lin)
    A["T4_aerogel_plus_QZS_isolated_columns"]["column_area_fraction_%g" % fa] = {"band_mean_dB": f(d.mean), "worst_dB": f(d.max)}

# Tier 1-3 practical load-bearing cores, Earth-like and reversed
TIERS = {
    "T1_plentiful_today": ("concrete", "sand_fill_confined", "steel"),
    "T2_industrial": ("UHPC", "al_foam_gel_filled", "steel"),
    "T3_advanced_hybrid": ("CFRP_quasi_iso", "al_foam_gel_filled", "B4C"),
}
T_SOFT = {"rubber_pad": "rubber_pad", "butyl_viscoelastic": "butyl_viscoelastic", "PU_elastomer_gel_core": "PU_elastomer_gel_core",
          "PU_elastomer_gel_core_QZS_q0.05": qzs(MAT["PU_elastomer_gel_core"], 0.05),
          "hexC_honeycomb_gel_phi0.005_QZS_q0.02": qzs(hex_gel(0.005), 0.02)}
A["tiers_1_3"] = {}
for tn, (crust, fill, stiff) in TIERS.items:
    A["tiers_1_3"][tn] = {}
    for sn, soft in T_SOFT.items:
        for geo, fn in [("earth_like", earth_stack), ("reversed", reversed_stack)]:
            layers = fn(crust, fill, soft, stiff)
            dbs = stack_T(layers, FREQS)
            sf, strain = load_check(soft)
            A["tiers_1_3"][tn][sn + "|" + geo] = {"band_mean_dB": f(dbs.mean), "worst_dB": f(dbs.max),
                "soft_static_safety_factor": f(sf), "soft_static_strain": f(strain),
                "carries_design_load": bool(sf >= 2.0 and strain <= STRAIN_MAX), "impact": impact(layers)}
# impedance bound: a layer that holds sigma at strain eps needs E >= sigma/eps, so Z >= sqrt(rho*sigma/eps)
A["impedance_floor_DERIVED"] = {}
for rho in [10.0, 100.0, 1100.0]:
    for eps in [0.05, 0.2]:
        Zmin = math.sqrt(rho * SIGMA_DESIGN * 1e6 / eps)
        A["impedance_floor_DERIVED"]["rho%g_eps%g" % (rho, eps)] = {"Z_min_rayl": f(Zmin),
            "vs_aerogel_1000rayl_dB_less_contrast": f(20 * math.log10(Zmin / 1000.0))}
R["A_load_bearing_gels"] = A

# =====================================================================
# B. Gravity gradient and seismic blurring with 040 / 043 / 047 / 051 / 064
# =====================================================================
G = 6.674e-11
EOT = 1e-9
RHO_ROCK = 2650.0
xs = np.linspace(-150, 150, 61)
GX, GY = np.meshgrid(xs, xs)

def tzz(masses, pos, zobs=0.0, gx=GX, gy=GY):
    # pos z positive downward depth; observer at depth zobs (0 = surface)
    T = np.zeros_like(gx)
    for m, (x, y, z) in zip(masses, pos):
        dx = gx - x; dy = gy - y; dz = z - zobs
        r2 = dx * dx + dy * dy + dz * dz
        T += G * m * (2 * dz * dz - dx * dx - dy * dy) / r2 ** 2.5
    return T / EOT

V_total = W2["void_deficit_kg"] / RHO_ROCK
fr = [0.5, 0.3, 0.2]
voids = []
centers = [(0.0, 0.0, 18.5), (25.0, -10.0, 21.0), (-20.0, 15.0, 17.5)]
for frac, c in zip(fr, centers):
    V = frac * V_total
    r = (3 * V / (4 * math.pi)) ** (1 / 3)
    voids.append((-RHO_ROCK * V, c, r))

def fib_sphere(n):
    pts = []
    ga = math.pi * (3 - math.sqrt(5))
    for i in range(n):
        z = 1 - 2 * (i + 0.5) / n
        rr = math.sqrt(1 - z * z)
        th = ga * i
        pts.append((rr * math.cos(th), rr * math.sin(th), z))
    return np.array(pts)

def peak(masses, pos, zobs=0.0, gx=GX, gy=GY):
    return f(np.abs(tzz(masses, pos, zobs, gx, gy)).max)

Bg = {"assumptions": {"rock_density_ASSUMED": RHO_ROCK, "void_deficit_kg_from_Wave2": W2["void_deficit_kg"],
      "voids_ASSUMED": [{"mass_kg": f(m), "center_m": list(c), "radius_m": f(r)} for m, c, r in voids],
      "grid": "61 x 61 surface points over 300 m, peak |Tzz|", "floor_E_ASSUMED": 1.0,
      "note": "Wave-3 void layout differs from Wave-2; the voids-only and 6-point local ballast baselines are recomputed here"}}
vm = [m for m, c, r in voids]; vp = [c for m, c, r in voids]
Bg["voids_only_E"] = peak(vm, vp)
# Wave-2 style 6-point local ballast at 1 m beyond wall
def ballast_points(n, gap=1.0, mass_err=0.0, pos_err=0.0, rng=None, trim_order=-1):
    ms, ps = [], []
    for m, c, r in voids:
        if n == 6:
            u = np.array([[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]], float)
        else:
            u = fib_sphere(n)
        b = r + gap
        P = np.array(c) + b * u
        M = np.full(len(u), -m / len(u))
        if rng is not None:
            M = M * (1 + mass_err * rng.standard_normal(len(u)))
            P = P + pos_err * rng.standard_normal(P.shape)
        if trim_order >= 0:
            # 040 fluid-lane trim: in-situ gradiometers measure the error moments and lanes shift fluid between
            # points to null moments through trim_order (least-squares minimum-change adjustment)
            rel = P - np.array(c)
            rows, rhs = [], []
            rows.append(np.ones(len(M))); rhs.append(-m - M.sum)
            if trim_order >= 1:
                for k in range(3):
                    rows.append(rel[:, k]); rhs.append(-(M * rel[:, k]).sum)
            if trim_order >= 2:
                for i in range(3):
                    for j in range(i, 3):
                        q = 3 * rel[:, i] * rel[:, j] - (np.sum(rel * rel, axis=1) if i == j else 0)
                        target = 0.0
                        rows.append(q); rhs.append(target - (M * q).sum)
            Amat = np.array(rows)
            dM = Amat.T @ np.linalg.lstsq(Amat @ Amat.T, np.array(rhs), rcond=None)[0]
            M = M + dM
        ms += list(M); ps += [tuple(p) for p in P]
    return ms, ps

ms, ps = ballast_points(6)
Bg["local_6pt_ballast_E"] = peak(vm + ms, vp + ps)
Bg["fluid_lane_shell_040"] = {}
for n in [12, 34, 89, 233]:
    ms, ps = ballast_points(n)
    Bg["fluid_lane_shell_040"]["N%d_exact" % n] = peak(vm + ms, vp + ps)
rngg = np.random.default_rng(151)
for n in [34, 89, 233]:
    for me, pe in [(0.01, 0.05), (0.05, 0.2)]:
        vals, valt = [], []
        for trial in range(20):
            ms, ps = ballast_points(n, mass_err=me, pos_err=pe, rng=np.random.default_rng(1510 + 97 * trial + n))
            vals.append(peak(vm + ms, vp + ps))
            ms, ps = ballast_points(n, mass_err=me, pos_err=pe, rng=np.random.default_rng(1510 + 97 * trial + n), trim_order=2)
            valt.append(peak(vm + ms, vp + ps))
        Bg["fluid_lane_shell_040"]["N%d_masserr%g_poserr%gm" % (n, me, pe)] = {
            "untrimmed_mean_E": f(np.mean(vals)), "untrimmed_worst_E": f(np.max(vals)),
            "trimmed_order2_mean_E": f(np.mean(valt)), "trimmed_order2_worst_E": f(np.max(valt))}
# closer observer: borehole plane 10 m above the main chamber's ballast shell top
m0, c0, r0 = voids[0]
zclose = c0[2] - (r0 + 1.0) - 10.0
xc = np.linspace(-40, 40, 41); CX, CY = np.meshgrid(xc, xc)
Bg["close_observer_10m_above_shell"] = {"observer_depth_m": f(zclose), "voids_only_E": peak(vm, vp, zclose, CX, CY)}
for n in [34, 89, 233]:
    ms, ps = ballast_points(n)
    Bg["close_observer_10m_above_shell"]["N%d_exact_E" % n] = peak(vm + ms, vp + ps, zclose, CX, CY)
    ms, ps = ballast_points(n, mass_err=0.01, pos_err=0.05, rng=np.random.default_rng(4151 + n), trim_order=2)
    Bg["close_observer_10m_above_shell"]["N%d_err1pct_5cm_trimmed_E" % n] = peak(vm + ms, vp + ps, zclose, CX, CY)
ms, ps = ballast_points(6)
Bg["close_observer_10m_above_shell"]["local_6pt_E"] = peak(vm + ms, vp + ps, zclose, CX, CY)
# ballast material volumes [DERIVED]
Bg["ballast_volume_m3_DERIVED"] = {}
for nm, rho in [("steel_shot_7850", 7850.0), ("tungsten_slurry_ASSUMED_10000", 10000.0), ("magnetite_slurry_ASSUMED_3300", 3300.0), ("barite_mud_ASSUMED_2300", 2300.0)]:
    ex = rho - RHO_ROCK
    Bg["ballast_volume_m3_DERIVED"][nm] = f(W2["void_deficit_kg"] / ex) if ex > 0 else "lighter than rock: cannot serve as ballast"
# 047 counter-moving double helix: 5 t pod moving 20 m along x at 40 m depth; counter-mass moves opposite on a helix 3 m away
pod = 5000.0
path = np.linspace(-10, 10, 21)
alone, paired, paired_off = [], [], []
for x in path:
    alone.append(peak([pod, -pod], [(x, 0, 40.0), (0, 0, 40.0)]))
    paired.append(peak([pod, -pod, pod, -pod], [(x, 0, 40.0), (0, 0, 40.0), (-x, 3.0, 40.0), (0, 3.0, 40.0)]))
    # pod plus an equal counter-mass sliding opposite on the same axis at the same depth: centroid fixed
    paired_off.append(peak([pod, -pod, pod, -pod], [(x, 0, 40.0), (0, 0, 40.0), (-x, 0.0, 41.0), (0, 0.0, 41.0)]))
Bg["moving_pod_047"] = {"pod_alone_worst_E": f(max(alone)), "helix_counter_3m_offset_worst_E": f(max(paired)),
                        "coaxial_counter_1m_below_worst_E": f(max(paired_off)),
                        "note": "moving mass anomalies are already under the 1 E floor at 40 m depth; the counter-mover turns a moving dipole into a moving quadrupole"}
Bg["hexcarbon_043_gravity_role"] = "mass of hex-carbon shells is small and adds no gravity cancellation; it serves as the container and lane structure for the 040 ballast"
# 064 decoys: unballasted decoy voids remain visible; real chambers are nulled
dec = {}
for nd in [0, 8, 21, 55]:
    dec["decoys_%d" % nd] = {"pick_true_if_real_visible": f(1.0 / (nd + 1)),
                             "pick_true_if_real_nulled_below_floor": 0.0 if nd > 0 else "nothing to pick (site looks uniform)"}
Bg["decoys_064_gravity"] = dec
R["B1_gravity"] = Bg

# seismic
def resid(cov, a, p):
    e2 = (1 + a) ** 2 + 1 - 2 * (1 + a) * math.cos(p)
    return (1 - cov) + cov * e2
Bs = {"assumptions": {"single_shot_chamber_reflection_SNR_dB_ASSUMED": 20.0, "jam_to_noise_dB_ASSUMED": 10.0,
      "metamaterial_inband_attenuation_dB_ASSUMED": 20.0}}
Bs["active_cancellation_051_banks"] = {}
for cov in [0.9, 0.99, 0.999, 1.0]:
    for a, p in [(0.03, 0.03), (0.01, 0.01), (0.1, 0.1)]:
        Bs["active_cancellation_051_banks"]["cov%g_amp%g_phase%grad" % (cov, a, p)] = f(db10(resid(cov, a, p)))
# unknown source direction: banks only cover the directions they were set for
Bs["active_cancellation_051_banks"]["cov0.999_amp0.03_but_surveyor_from_unreached_azimuth_share0.2"] = f(db10(0.2 * 1.0 + 0.8 * resid(0.999, 0.03, 0.03)))
# 043 locally resonant metamaterial: band of negative effective mass f0 to f0*sqrt(1+mu)
Bs["metamaterial_043_band"] = {}
for mu in [0.5, 1.0, 2.0]:
    width = math.sqrt(1 + mu)
    frac = math.log10(width) / 1.0  # share of the 20-200 Hz decade
    red = db10(1 - frac + frac * 10 ** (-20.0 / 10))
    Bs["metamaterial_043_band"]["mass_ratio_%g" % mu] = {"band_ratio": f(width), "share_of_20_200Hz_decade": f(frac),
        "band_averaged_dB": f(red), "resonator_mass_per_shell_mass": f(mu)}
Bs["decoys_064"] = {"decoys_%d" % n: f(1.0 / (n + 1)) for n in [21, 55, 89]}
# stacking: incoherent jam/noise averages; coherent cancellation does not
Bs["stacking_DERIVED"] = {}
for N in [1, 100, 10000]:
    Bs["stacking_DERIVED"]["N%d_gain_dB" % N] = f(db10(N))
Bs["wave2_correction"] = "Wave-2 said 100-shot stacking wins back 10 dB; incoherent stacking of N shots raises power SNR by 10*log10(N) = 20 dB at N 100 (amplitude noise falls 10x). Wave-3 uses 20 dB."
budget = {}
jam = -db10(1 + 10 ** (10.0 / 10))  # jam power adds to noise
for cov, a in [(0.9, 0.03), (0.999, 0.03)]:
    for mu in [0.0, 1.0]:
        for N in [1, 100, 10000]:
            canc = db10(resid(cov, a, a))
            meta = 0.0 if mu == 0 else Bs["metamaterial_043_band"]["mass_ratio_1"]["band_averaged_dB"]
            snr = 20.0 + canc + meta + jam + db10(N)
            budget["cov%g_meta%g_stack%d" % (cov, mu, N)] = f(snr)
Bs["chamber_SNR_budget_dB"] = budget
Bs["note"] = "every active canceller and jammer is itself a detectable source; a surveyor who finds the emitters learns there is something to hide"
R["B2_seismic"] = Bs

# =====================================================================
# C. Anti-mimic: signed command log + learning observers + spec-ops holding
# =====================================================================
rng = np.random.default_rng(4151)
NCH = 7
LOAD = np.array([0.3, 0.85, 0.8, 0.5, 0.7, 0.6, 0.4])
TAU = np.array([1.0, 1.0, 2.0, 8.0, 30.0, 3.0, 1.0])
NOISE = np.sqrt(1 - LOAD ** 2)
TW = 128

def lagged(u, tau):
    a = math.exp(-1.0 / tau)
    y = np.zeros_like(u)
    for t in range(1, u.shape[-1]):
        y[..., t] = a * y[..., t - 1] + (1 - a) * u[..., t]
    return y

def make_windows(n, rng, cmd_amp, cmd_t0, extra_amp, extra_t0, nat_sd=0.4, nat_p=0.3, drift_sd=1.0):
    # shared AR(1) drift (0.95) + natural unlogged load wiggle + commanded step + attacker extra step
    phi = 0.95
    s = np.zeros((n, TW))
    s[:, 0] = drift_sd * rng.standard_normal(n)
    inn = drift_sd * math.sqrt(1 - phi * phi) * rng.standard_normal((n, TW))
    for t in range(1, TW):
        s[:, t] = phi * s[:, t - 1] + inn[:, t]
    t_idx = np.arange(TW)[None, :]
    nat_on = rng.random(n) < nat_p
    nat_t = rng.integers(20, 108, n)
    nat_a = nat_sd * rng.standard_normal(n) * nat_on
    u = s + nat_a[:, None] * (t_idx >= nat_t[:, None]) + cmd_amp[:, None] * (t_idx >= cmd_t0[:, None]) + extra_amp[:, None] * (t_idx >= extra_t0[:, None])
    Y = np.zeros((n, NCH, TW))
    for c in range(NCH):
        Y[:, c, :] = LOAD[c] * lagged(u, TAU[c]) + NOISE[c] * rng.standard_normal((n, TW))
    return Y

def expected(cmd_amp_nom, cmd_t0, gains):
    n = cmd_t0.shape[0]
    t_idx = np.arange(TW)[None, :]
    step = (t_idx >= cmd_t0[:, None]).astype(float) * cmd_amp_nom
    E = np.zeros((n, NCH, TW))
    for c in range(NCH):
        E[:, c, :] = gains[c] * lagged(step, TAU[c])
    return E

W_PROJ = LOAD / NOISE ** 2
W_PROJ = W_PROJ / np.sum(W_PROJ * LOAD)

def stat_L1(Y, Ex):
    # residual vs signed schedule, projected on load direction, max |after-before| over split points
    e = np.einsum("c,nct->nt", W_PROJ, Y - Ex)
    cs = np.cumsum(e, axis=1)
    best = np.zeros(e.shape[0])
    for k in range(16, 113, 4):
        before = cs[:, k - 1] / k
        after = (cs[:, -1] - cs[:, k - 1]) / (TW - k)
        best = np.maximum(best, np.abs(after - before))
    return best

def stat_L2(Y, Ex):
    # learning observer: AR(1) innovation GLR on the projected residual (adaptive baseline removes slow drift),
    # plus a cross-channel lag-consistency residual (fast vs slow channels must follow their learned time constants)
    e = np.einsum("c,nct->nt", W_PROJ, Y - Ex)
    inn = e[:, 1:] - 0.95 * e[:, :-1]
    cs = np.cumsum(inn, axis=1)
    m = inn.shape[1]
    best = np.zeros(e.shape[0])
    for L in [1, 2, 4, 8]:
        s = (cs[:, L:] - cs[:, :-L]) / math.sqrt(L)
        best = np.maximum(best, np.abs(s).max(axis=1))
    return best

def gains_learn(rng, n=600):
    amp = 2.0 + 0.1 * rng.standard_normal(n)
    t0 = rng.integers(32, 97, n)
    Y = make_windows(n, rng, amp, t0, np.zeros(n), np.full(n, TW))
    g = np.zeros(NCH)
    for c in range(NCH):
        x = expected(1.0, t0, np.ones(NCH))[:, c, :] * amp[:, None]
        yc = Y[:, c, :]
        xc = x - x.mean(axis=1, keepdims=True); ycc = yc - yc.mean(axis=1, keepdims=True)
        g[c] = (xc * ycc).sum / (xc * xc).sum
    return g

GAINS = gains_learn(np.random.default_rng(1510))
NTR = 3000

def scenario(rng, kind):
    n = NTR
    has_cmd = np.ones(n, bool) if kind in ("genuine", "M2_piggyback", "M3_replay_substitute", "M4_adaptive_latency", "M5_full_knowledge") else np.zeros(n, bool)
    cmd_amp = np.where(has_cmd, 2.0 + 0.1 * rng.standard_normal(n), 0.0)
    cmd_t0 = rng.integers(32, 97, n)
    extra = np.zeros(n); ex_t0 = np.full(n, TW)
    if kind == "M1_uncommanded_mimic":
        extra = np.full(n, 2.0); ex_t0 = rng.integers(32, 97, n)
    if kind == "M2_piggyback":
        extra = np.full(n, 0.5); ex_t0 = cmd_t0.copy
    if kind == "null_no_cmd":
        pass
    Y = make_windows(n, rng, cmd_amp, cmd_t0, extra, ex_t0)
    sched_t0 = np.where(has_cmd, cmd_t0, TW)
    Ex1 = expected(2.0, sched_t0, LOAD)
    Ex2 = expected(2.0, sched_t0, GAINS)
    return stat_L1(Y, Ex1), stat_L2(Y, Ex2)

# calibration on genuine (commanded) windows and no-command windows mixed 50/50
rc = np.random.default_rng(151)
g1a, g2a = scenario(rc, "genuine")
n1a, n2a = scenario(rc, "null_no_cmd")
cal1 = np.concatenate([g1a, n1a]); cal2 = np.concatenate([g2a, n2a])
thr = {}
for fa in [0.01, 0.001]:
    thr[fa] = (np.quantile(cal1, 1 - fa / 2), np.quantile(cal2, 1 - fa / 2), np.quantile(cal1, 1 - fa), np.quantile(cal2, 1 - fa))

# holding probe: keyed +/-1 chips (hold h samples) at amplitude a on the supply; genuine load answers through every channel
def probe_trials(rng, n, H, chip_hold, kind, amp=0.2):
    nch = H // chip_hold
    chips = rng.choice([-1.0, 1.0], size=(n, nch))
    c = np.repeat(chips, chip_hold, axis=1)[:, :H]
    if kind == "genuine" or kind == "M2_piggyback" or kind == "M5_full_knowledge":
        g = np.ones(n)
        resp = c
    elif kind == "M3_replay_substitute":
        g = np.zeros(n); resp = c * 0
    elif kind == "M1_uncommanded_mimic":
        g = 1 - rng.uniform(0.1, 0.5, n)  # physical mimic device with different supply sensitivity [ASSUMED]
        resp = c
    elif kind.startswith("M4_adaptive_latency"):
        lat = 2
        resp = np.concatenate([np.zeros((n, lat)), c[:, :-lat]], axis=1)  # copies the chip it saw lat samples ago
        g = np.ones(n)
    Yp = np.zeros((n, NCH, H))
    for ch in range(NCH):
        Yp[:, ch, :] = LOAD[ch] * amp * g[:, None] * lagged(resp, min(TAU[ch], 3.0)) + NOISE[ch] * rng.standard_normal((n, H))
    # matched estimate of gain using the keyed chips and the learned channel lags
    ref = np.zeros((n, NCH, H))
    for ch in range(NCH):
        ref[:, ch, :] = LOAD[ch] * amp * lagged(c, min(TAU[ch], 3.0))
    w = 1 / NOISE ** 2
    num = np.einsum("c,nct,nct->n", w, ref, Yp)
    den = np.einsum("c,nct,nct->n", w, ref, ref)
    return num / den

C = {"assumptions": {"channels": 7, "loadings": LOAD.tolist, "time_constants_samples_ASSUMED": TAU.tolist,
     "drift": "AR(1) 0.95, sd 1", "natural_unlogged_load_wiggle_ASSUMED": "30 pct of windows, sd 0.4",
     "commanded_step_ASSUMED": "2.0 +/- 0.1, time known from the signed log", "mimic_step": "2.0 along the state (Wave-2 G3)",
     "probe": "keyed +/-1 supply chips at 0.2 of a load unit, gain accepted inside a band calibrated on genuine loads",
     "sample_rate_ASSUMED_kHz": 1.0, "learned_gains": GAINS.tolist, "trials_per_case": NTR}}
kinds = ["genuine", "M1_uncommanded_mimic", "M2_piggyback", "M3_replay_substitute", "M4_adaptive_latency", "M5_full_knowledge"]
rs = np.random.default_rng(1510)
S = {k: scenario(rs, k) for k in kinds}
C["L1_L2"] = {}
for fa in [0.01, 0.001]:
    t1h, t2h, t1, t2 = thr[fa]
    for k in kinds:
        a1, a2 = S[k]
        C["L1_L2"]["fa%g|%s" % (fa, k)] = {"L1_signed_log_only": f(np.mean(a1 > t1)), "L2_learning_observers_only": f(np.mean(a2 > t2)),
                                          "L1_or_L2_split_budget": f(np.mean((a1 > t1h) | (a2 > t2h)))}
# probe band calibration
rp = np.random.default_rng(4151)
C["holding_probe"] = {}
for H in [64, 256]:
    for hold in [1, 8]:
        gen = probe_trials(rp, NTR, H, hold, "genuine")
        for fq in [0.01, 0.001]:
            lo, hi = np.quantile(gen, fq / 2), np.quantile(gen, 1 - fq / 2)
            row = {"false_reject_genuine_MODELED": f(np.mean((gen < lo) | (gen > hi)))}
            for k in kinds[1:]:
                gk = probe_trials(rp, NTR, H, hold, k)
                row[k] = f(np.mean((gk < lo) | (gk > hi)))
            row["latency_ms"] = f(H / 1.0)
            C["holding_probe"]["H%d_chiphold%d_fq%g" % (H, hold, fq)] = row
# the "attack" probes inside holding: longer hold and a bigger keyed push (safe only inside the sandbox) [ASSUMED amp 0.5]
for H, amp in [(1024, 0.2), (1024, 0.5)]:
    for hold in [1, 8]:
        gen = probe_trials(rp, NTR, H, hold, "genuine", amp)
        lo, hi = np.quantile(gen, 0.005), np.quantile(gen, 0.995)
        row = {"false_reject_genuine_MODELED": f(np.mean((gen < lo) | (gen > hi))), "latency_ms": f(H / 1.0), "amp": amp}
        for k in kinds[1:]:
            gk = probe_trials(rp, NTR, H, hold, k, amp)
            row[k] = f(np.mean((gk < lo) | (gk > hi)))
        C["holding_probe"]["ATTACK_H%d_amp%g_chiphold%d_fq0.01" % (H, amp, hold)] = row
# mixed chip holds: half the holding time with 1-sample chips (beats latency copiers), half with 8-sample chips (gain mismatch), each band at fq/2
def mixed(rng, H, amp, kind, bands=None):
    a = probe_trials(rng, NTR, H // 2, 1, kind, amp)
    b = probe_trials(rng, NTR, H // 2, 8, kind, amp)
    return a, b
for H, amp in [(256, 0.2), (1024, 0.5)]:
    ga, gb = mixed(rp, H, amp, "genuine")
    la, ha = np.quantile(ga, 0.0025), np.quantile(ga, 0.9975)
    lb, hb = np.quantile(gb, 0.0025), np.quantile(gb, 0.9975)
    row = {"false_reject_genuine_MODELED": f(np.mean((ga < la) | (ga > ha) | (gb < lb) | (gb > hb))), "latency_ms": f(H / 1.0), "amp": amp}
    for k in kinds[1:]:
        ka, kb = mixed(rp, H, amp, k)
        row[k] = f(np.mean((ka < la) | (ka > ha) | (kb < lb) | (kb > hb)))
    C["holding_probe"]["MIXED_H%d_amp%g_fq0.01" % (H, amp)] = row
# bait (canary jobs with known outputs and known power fingerprint) [ASSUMED catch per class]
BAIT = {"M1_uncommanded_mimic": 0.5, "M2_piggyback": 0.0, "M3_replay_substitute": 0.9, "M4_adaptive_latency": 0.9, "M5_full_knowledge": 0.0}
C["bait_catch_ASSUMED"] = BAIT
# piggyback extra 0.5 inside a real job: holding meters the job's energy against its signed budget
C["piggyback_energy_audit"] = {}
for H in [64, 256, 1024]:
    # mean of projected load over H samples: extra 0.5 vs noise sd of projected mean with AR drift (effective n ~ H/39)
    sd = 1.0 * math.sqrt(39.0 / H)
    z = 0.5 / sd
    thr_z = 2.5758293035489  # two-sided 0.01 [DERIVED]
    p = 0.5 * math.erfc((thr_z - z) / math.sqrt(2)) + 0.5 * math.erfc((thr_z + z) / math.sqrt(2))
    C["piggyback_energy_audit"]["H%d" % H] = {"z": f(z), "catch_at_fq0.01_DERIVED": f(p)}
# Policies
pol = {}
fa = 0.01
t1h, t2h, t1, t2 = thr[fa]
best_probe = C["holding_probe"]["H256_chiphold1_fq0.01"]
for k in kinds[1:]:
    a1, a2 = S[k]
    flag = np.mean((a1 > t1h) | (a2 > t2h))
    pr = best_probe[k]; bt = BAIT[k]
    hold_catch = 1 - (1 - pr) * (1 - bt)
    if k == "M2_piggyback":
        hold_catch = 1 - (1 - hold_catch) * (1 - C["piggyback_energy_audit"]["H256"]["catch_at_fq0.01_DERIVED"])
    pol[k] = {"P_A_signed_log_only": C["L1_L2"]["fa0.01|" + k]["L1_signed_log_only"],
              "P_B_log_plus_learning_observers": f(flag),
              "P_C_suspect_only_holding": f(flag * hold_catch),
              "P_D_every_load_to_spec_ops_holding_Design": f(1 - (1 - flag) * (1 - hold_catch)),
              "holding_alone": f(hold_catch)}
g1, g2 = S["genuine"]
gflag = float(np.mean((g1 > t1h) | (g2 > t2h)))
att = C["holding_probe"]["MIXED_H1024_amp0.5_fq0.01"]
for k in kinds[1:]:
    pr = att[k]; bt = BAIT[k]
    hc = 1 - (1 - pr) * (1 - bt)
    if k == "M2_piggyback":
        hc = 1 - (1 - hc) * (1 - C["piggyback_energy_audit"]["H1024"]["catch_at_fq0.01_DERIVED"])
    a1, a2 = S[k]
    flag = np.mean((a1 > t1h) | (a2 > t2h))
    pol[k]["P_D_ATTACK_mode_mixed_H1024_amp0.5"] = f(1 - (1 - flag) * (1 - hc))
    pol[k]["P_D_ATTACK_probe_only_no_bait"] = f(1 - (1 - flag) * (1 - pr))
    pol[k]["P_D_standard_probe_only_no_bait"] = f(1 - (1 - flag) * (1 - best_probe[k]))
pol["genuine_costs_attack_mode"] = {"false_reject_once": att["false_reject_genuine_MODELED"],
    "false_reject_after_one_independent_retest_DERIVED": f(att["false_reject_genuine_MODELED"] ** 2), "latency_ms": 1024.0}
pol["genuine_costs"] = {"false_quarantine_suspect_only": f(gflag),
                        "false_reject_every_load_holding": f(1 - (1 - best_probe["false_reject_genuine_MODELED"]) * (1 - 0.0)),
                        "holding_latency_every_load_ms": 256.0,
                        "bait_false_fail_ASSUMED": 0.0,
                        "false_reject_after_one_independent_retest_DERIVED": f(best_probe["false_reject_genuine_MODELED"] ** 2)}
C["policies_fa0.01"] = pol
R["C_anti_mimic_spec_ops_holding"] = C

# =====================================================================
# D. Switchoff: the exact 5 paths
# =====================================================================
PATHS = [
    ("P1_physical_analog_onsite_switch_breaker", 0.5, 0.001),
    ("P2_phone_2way_verification", 0.97, 0.0001),
    ("P3_phone_lockscreen_pad_unlock_kill_duress", 0.97, 0.0001),
    ("P4_email_or_fax_authenticated_out_of_band", 0.9, 0.001),
    ("P5_deadman_missed_checkin_plus_outside_human_stop", 0.99, 0.0005),
]
PHONE_OK = 0.95  # shared phone present and working [ASSUMED]; P2 and P3 conditional availability given phone 0.97
D = {"assumptions": {"paths": [{"name": n, "owner_availability_given_parts_ASSUMED": a, "attacker_spoof_ASSUMED": s} for n, a, s in PATHS],
     "phone_shared_common_cause_ASSUMED": PHONE_OK,
     "note_from_Design": "project named  or fax (noted maybe) and was not sure if the owner had more; P5 is from the Nov 22 notes (dead-man missed check-in plus outside human-side stop). Values are ASSUMED placeholders."}}
import itertools
def k_of_n(k, owner_unavail=0.0, deadman_override=False):
    av = 0.0; sp = 0.0
    for phone in [True, False]:
        pph = PHONE_OK if phone else 1 - PHONE_OK
        for bits in itertools.product([0, 1], repeat=5):
            p = 1.0
            for i, b in enumerate(bits):
                a = PATHS[i][1]
                if i in (1, 2) and not phone:
                    a = 0.0
                p *= a if b else 1 - a
            if sum(bits) >= k:
                av += pph * p
    for bits in itertools.product([0, 1], repeat=5):
        p = 1.0
        for i, b in enumerate(bits):
            s = PATHS[i][2]
            p *= s if b else 1 - s
        if sum(bits) >= k:
            sp += p
    # owner unavailable: owner paths P1-P4 fail; P5 fires on its own (dead-man) with prob 0.99
    if owner_unavail > 0:
        p5 = PATHS[4][1]
        av_u = p5 if (k <= 1 or deadman_override) else 0.0
        av = (1 - owner_unavail) * av + owner_unavail * av_u
    return av, sp
D["results"] = {}
for k in [1, 2, 3]:
    a, s = k_of_n(k)
    D["results"]["%d_of_5" % k] = {"owner_can_stop": f(a), "attacker_spoof_stop": f(s)}
    a2, _ = k_of_n(k, 0.05, False)
    a3, _ = k_of_n(k, 0.05, True)
    D["results"]["%d_of_5_owner_unavailable_0.05" % k] = {"strict_owner_can_stop": f(a2), "with_deadman_override_safe_direction": f(a3)}
a_ph = PHONE_OK * 0.97
D["results"]["phone_lockscreen_only"] = {"owner_can_stop": f(a_ph), "attacker_spoof_stop": 0.0001}
# phone-lost case: only P1, P4, P5 remain
D["results"]["2_of_5_phone_lost"] = {"owner_can_stop": f(sum(
    np.prod([PATHS[i][1] if b else 1 - PATHS[i][1] for i, b in zip([0, 3, 4], bits)]) for bits in itertools.product([0, 1], repeat=3) if sum(bits) >= 2))}
D["results"]["duress_intent"] = "duress shows the normal home screen and votes stop (proven in Lean); a coercer watching the screen sees no difference by design"
D["results"]["deadman_override_cost_ASSUMED"] = "a missed check-in from a dead network or a forgotten check-in triggers a safe stop; false safe-stop rate depends on the check-in window"
R["D_switchoff"] = D

# =====================================================================
# E. Magnetic gap and energy-only radiation layers
# =====================================================================
def S_shell(mu, t, Rr):
    return 1 + (2.0 / 3.0) * mu * t / Rr

def nest(shells):
    # shells outer to inner: list of (S, R); Sumner-style product with spacing factor [DERIVED approximation]
    S_tot = shells[0][0]
    for i in range(1, len(shells)):
        S_i, R_i = shells[i]
        R_o = shells[i - 1][1]
        S_tot = S_tot * S_i * (1 - (R_i / R_o) ** 3) + S_tot + S_i - 1
    return S_tot

E = {"assumptions": {"mu_metal_mu_r_ASSUMED": 20000, "nanocrystalline_mu_r_ASSUMED": 80000, "density_mu_metal": 8700.0,
     "density_nanocrystalline": 7300.0, "cost_usd_per_kg_ASSUMED": {"mu_metal": 60.0, "nanocrystalline": 120.0},
     "formula": "S = 1 + (2/3) mu t / R per thin spherical shell; nested shells by product with (1-(Ri/Ro)^3) spacing factor",
     "active_coil_ASSUMED_dB": {"below_1Hz": 30.0, "1_to_10Hz": 15.0, "above_50Hz": 0.0},
     "hex_carbon_magnetic_dB": 0.0}}
def shell_mass(Rr, t, rho):
    return 4 * math.pi * Rr * Rr * t * rho
configs = {
    "T1_mu1mm_R2m_single": [(20000, 0.001, 2.0, "mu")],
    "T1_mu2mm_R2m_single": [(20000, 0.002, 2.0, "mu")],
    "T2_mu1mm_R2m_plus_mu1mm_R1p7m": [(20000, 0.001, 2.0, "mu"), (20000, 0.001, 1.7, "mu")],
    "T2_mu1mm_R2m_plus_mu1mm_R1p5m": [(20000, 0.001, 2.0, "mu"), (20000, 0.001, 1.5, "mu")],
    "T3_mu1mm_R2m_plus_nano0p2mm_R1p7m_plus_nano0p2mm_R1p4m": [(20000, 0.001, 2.0, "mu"), (80000, 0.0002, 1.7, "nano"), (80000, 0.0002, 1.4, "nano")],
    "T3_three_mu1mm_2_1p6_1p2m": [(20000, 0.001, 2.0, "mu"), (20000, 0.001, 1.6, "mu"), (20000, 0.001, 1.2, "mu")],
}
E["passive"] = {}
for nm, sh in configs.items:
    Ss = [(S_shell(m, t, r), r) for m, t, r, _ in sh]
    St = nest(Ss)
    mass = sum(shell_mass(r, t, 8700.0 if k == "mu" else 7300.0) for m, t, r, k in sh)
    cost = sum(shell_mass(r, t, 8700.0 if k == "mu" else 7300.0) * (60.0 if k == "mu" else 120.0) for m, t, r, k in sh)
    dbv = 20 * math.log10(St)
    E["passive"][nm] = {"S": f(St), "dB": f(dbv), "mass_kg": f(mass), "cost_usd_ASSUMED": f(cost),
                        "vs_wave1_room_2m_18.2196dB": f(dbv - W2["mag_room2m_dB"]), "vs_wave1_pod_1m_24.1478dB": f(dbv - W2["mag_pod1m_dB"]),
                        "plus_active_below_1Hz_dB": f(dbv + 30.0), "plus_active_1_10Hz_dB": f(dbv + 15.0)}
E["note"] = "active bucking coils null slow fields only inside a limited volume and bandwidth; sensor noise and field gradients set their floor; mu-metal shielding factor falls at very low field and after mechanical shock (anneal needed)"
# radiation, energy-only small sealed units. Photon mass attenuation cm2/g at 100 keV and 1 MeV [PUBLISHED, NIST XCOM as recalled, re-verify]
MUP = {"carbon": (0.1514, 0.06361), "lead": (5.549, 0.07102), "tungsten": (4.438, 0.06618), "iron": (0.3717, 0.05995),
       "BPE_5pctB": (0.1717, 0.07250), "water": (0.1707, 0.07072)}
# fast-neutron removal mass coefficients cm2/g [PUBLISHED, recalled from removal cross-section tables, re-verify]
MUN = {"carbon": 0.0502, "lead": 0.0104, "tungsten": 0.0100, "iron": 0.0200, "BPE_5pctB": 0.1240, "water": 0.1030}
stacks = {
    "carbon_50": {"carbon": 50},
    "lead_50": {"lead": 50},
    "BPE_50": {"BPE_5pctB": 50},
    "hexC10_BPE25_lead15": {"carbon": 10, "BPE_5pctB": 25, "lead": 15},
    "hexC10_BPE25_tungsten15": {"carbon": 10, "BPE_5pctB": 25, "tungsten": 15},
    "hexC5_BPE30_lead15": {"carbon": 5, "BPE_5pctB": 30, "lead": 15},
    "hexC10_BPE35_lead5": {"carbon": 10, "BPE_5pctB": 35, "lead": 5},
    "hexC20_iron20_BPE10": {"carbon": 20, "iron": 20, "BPE_5pctB": 10},
}
E["radiation_equal_areal_mass_50gcm2"] = {}
for nm, st in stacks.items:
    l100 = sum(MUP[m][0] * x for m, x in st.items)
    l1 = sum(MUP[m][1] * x for m, x in st.items)
    ln = sum(MUN[m] * x for m, x in st.items)
    E["radiation_equal_areal_mass_50gcm2"][nm] = {"photon_T_100keV": f(math.exp(-l100)), "photon_T_1MeV": f(math.exp(-l1)),
                                                 "fast_neutron_removal_T": f(math.exp(-ln))}
# thermal capture in BPE 5 wt pct natural boron, density 1.0 g/cm3 [DERIVED]
NB10 = 1.0 * 0.05 / 10.81 * 6.02214076e23 * 0.199
Sig = NB10 * 3840e-24
E["BPE_thermal_capture_DERIVED"] = {"B10_atoms_per_cm3": f(NB10), "Sigma_a_per_cm": f(Sig), "T_1cm": f(math.exp(-Sig)), "T_5cm": f(math.exp(-5 * Sig)),
    "note": "boron captures thermalized neutrons (B-10 3840 b [PUBLISHED]) with a soft 0.478 MeV gamma; hydrogen alone would give 2.223 MeV capture gamma, so boron goes in the hydrogenous layer and high-Z sits outside it"}
E["scope"] = "energy-only small sealed units; generic source spectra; no weapon, blast or element-change figures"
R["E_magnetic_radiation"] = E

# =====================================================================
# F. Christmascene + canal-lock rooms + extra parallel channels (project Dec 11 add)
# =====================================================================
F = {"christmascene_published": {
    "source": "Max Planck Institute of Microstructure Physics news, Dec 10, 2026 (INL, Empa, TU Dresden, MPI Halle)",
    "carbon_atoms_PUBLISHED": 39, "height_nm_PUBLISHED": "approximately 1",
    "class_PUBLISHED": "single nanographene molecule; atomic structure imaged by AFM, electronic states mapped by STM",
    "unmeasured_for_our_use_ASSUMED_or_unknown": ["bulk or film modulus and strength", "thermal conductivity of a film of these molecules",
        "spin or magnetic state of this exact molecule (the team's related work is on open-shell nanographenes; not stated for this one)",
        "stability in air, heat and radiation", "synthesis yield and cost at scale"],
    "note": "the molecular layer is carried here only as a motif and as a candidate molecular tag or coating; every molecular property used below is ASSUMED"}}

SQ3 = math.sqrt(3.0)
TREE_SIMPLE = [(q, r) for r in range(4) for q in range(-r, 1)] + [(-2, 4)]
def tier_row(r, n):
    # n cells in row r centered on x = 0 for pointy hexes: x = sqrt3*(q + r/2)
    q0 = int(round(-r / 2.0 - (n - 1) / 2.0))
    return [(q0 + i, r) for i in range(n)]
TREE_TIERED = tier_row(0, 1) + tier_row(1, 2) + tier_row(2, 3) + tier_row(3, 2) + tier_row(4, 3) + tier_row(5, 4) + tier_row(6, 1)

def lattice_tilings(cells, max_hits=3):
    n = len(cells)
    hits = []
    for a in range(1, n + 1):
        if n % a:
            continue
        c = n // a
        for b in range(a):
            seen = set; okk = True
            for q, r in cells:
                k = r // c
                key = ((q - k * b) % a, r - k * c)
                if key in seen:
                    okk = False; break
                seen.add(key)
            if okk:
                hits.append((a, b, c))
                if len(hits) >= max_hits:
                    return hits
    return hits

def pair_tilings(cells, max_hits=3):
    # tree plus a 180-degree turned tree (arrowhead up / down) as one 2-tile unit
    n = 2 * len(cells)
    hits = []
    rot = [(-q, -r) for q, r in cells]
    for a in range(1, n + 1):
        if n % a:
            continue
        c = n // a
        for b in range(a):
            for tq in range(-a, a + 1):
                for tr in range(-c - 6, c + 7):
                    seen = set; okk = True
                    for q, r in cells + [(q + tq, r + tr) for q, r in rot]:
                        k = r // c
                        key = ((q - k * b) % a, r - k * c)
                        if key in seen:
                            okk = False; break
                        seen.add(key)
                    if okk:
                        hits.append((a, b, c, tq, tr))
                        if len(hits) >= max_hits:
                            return hits
    return hits

til = {}
for nm, cells in [("tree_simple_11cell", TREE_SIMPLE), ("tree_tiered_16cell", TREE_TIERED)]:
    lt = lattice_tilings(cells)
    pt = pair_tilings(cells) if not lt else []
    til[nm] = {"cells": len(cells), "translation_lattice_tilings_found": [list(h) for h in lt],
               "up_down_pair_tilings_found": [list(h) for h in pt]}
F["tileability_DERIVED"] = til

def cluster_map(n_cells_lattice, cells, mode):
    # returns function mapping axial (q, r) -> cluster id for a periodic tiling
    if mode == "single":
        return lambda Q, Rr: Q * 100003 + Rr
    if mode == "lattice":
        a, b, c = n_cells_lattice
        idx = {}
        for i, (q, r) in enumerate(cells):
            k = r // c
            idx[((q - k * b) % a, r - k * c)] = i
        def fmap(Q, Rr):
            k = np.floor_divide(Rr, c)
            qq = np.mod(Q - k * b, a); rr = Rr - k * c
            # lattice cell index: solve (Q,Rr) = cell + i*(a,0) + j*(b,c)
            j = k
            key = qq * 1000 + rr
            lut = {kq * 1000 + kr: v for (kq, kr), v in idx.items}
            cid = np.vectorize(lambda z: lut.get(int(z), -1))(key)
            # recover the translation index of the cluster
            cq = np.array([cells[int(i)][0] if i >= 0 else 0 for i in cid.ravel]).reshape(cid.shape)
            cr = np.array([cells[int(i)][1] if i >= 0 else 0 for i in cid.ravel]).reshape(cid.shape)
            jj = np.floor_divide(Rr - cr, c)
            ii = (Q - cq - jj * b) // a
            return ii * 100003 + jj
        return fmap
    if mode == "pair":
        a, b, c, tq, tr = n_cells_lattice
        allc = cells + [(-q + tq, -r + tr) for q, r in cells]
        half = len(cells)
        lut = {}
        for i, (q, r) in enumerate(allc):
            k = r // c
            lut[((q - k * b) % a) * 1000 + (r - k * c)] = i
        def fmap(Q, Rr):
            k = np.floor_divide(Rr, c)
            key = np.mod(Q - k * b, a) * 1000 + (Rr - k * c)
            cid = np.vectorize(lambda z: lut.get(int(z), -1))(key)
            cq = np.array([allc[int(i)][0] for i in cid.ravel]).reshape(cid.shape)
            cr = np.array([allc[int(i)][1] for i in cid.ravel]).reshape(cid.shape)
            jj = np.floor_divide(Rr - cr, c)
            ii = (Q - cq - jj * b) // a
            return (ii * 100003 + jj) * 2 + (cid >= half)
        return fmap

def axial_round(x, y):
    q = (SQ3 / 3 * x - y / 3.0)
    r = (2.0 / 3.0 * y)
    xx = q; zz = r; yy = -xx - zz
    rx = np.round(xx); ry = np.round(yy); rz = np.round(zz)
    dx = np.abs(rx - xx); dy = np.abs(ry - yy); dz = np.abs(rz - zz)
    m1 = (dx > dy) & (dx > dz)
    rx = np.where(m1, -ry - rz, rx)
    m2 = (~m1) & (dy > dz)
    rz = np.where((~m1) & (~m2), -rx - ry, rz)
    return rx.astype(np.int64), rz.astype(np.int64)

NPIX = 360
SPAN = 54.0
gx1 = np.linspace(-SPAN / 2, SPAN / 2, NPIX)
PX, PY = np.meshgrid(gx1, gx1)
def seam_mask(fmap, ang_deg, shift):
    t = math.radians(ang_deg)
    x = math.cos(t) * PX - math.sin(t) * PY + shift[0]
    y = math.sin(t) * PX + math.cos(t) * PY + shift[1]
    Q, Rr = axial_round(x, y)
    lab = fmap(Q, Rr)
    s = np.zeros(lab.shape, bool)
    s[:, :-1] |= lab[:, :-1] != lab[:, 1:]
    s[:-1, :] |= lab[:-1, :] != lab[1:, :]
    return s

PHI = (1 + math.sqrt(5)) / 2
seqs = {"aligned_0deg_no_shift": [0, 0, 0, 0, 0], "fibonacci_deg_0_13_21_34_55": [0, 13, 21, 34, 55],
        "golden_137p508deg_cumulative": [137.508 * i for i in range(5)]}
F["stack_turn_5_layers_MODELED"] = {}
tile_maps = {"single_hex_tiles": cluster_map(None, None, "single")}
for nm, cells in [("tree_simple_11cell", TREE_SIMPLE), ("tree_tiered_16cell", TREE_TIERED)]:
    if til[nm]["translation_lattice_tilings_found"]:
        tile_maps["christmas_tree_" + nm] = cluster_map(tuple(til[nm]["translation_lattice_tilings_found"][0]), cells, "lattice")
    elif til[nm]["up_down_pair_tilings_found"]:
        tile_maps["christmas_tree_updown_" + nm] = cluster_map(tuple(til[nm]["up_down_pair_tilings_found"][0]), cells, "pair")
for tnm, fmap in tile_maps.items:
    row = {}
    for snm, angs in seqs.items:
        masks = [seam_mask(fmap, a, (0.0, 0.0) if snm.startswith("aligned") else ((i * (PHI - 1)) % 1 * 3.0, (i * (PHI - 1) ** 2) % 1 * 3.0)) for i, a in enumerate(angs)]
        allm = np.logical_and.reduce(masks)
        row[snm] = {"seam_pixel_share_one_layer": f(masks[0].mean), "through_all_5_seam_share": f(allm.mean)}
    F["stack_turn_5_layers_MODELED"][tnm] = row
F["stack_turn_note"] = "360 x 360 raster over 54 hex widths; seam share depends on pixel size, so compare rows at equal raster only; larger tiles cut seam length per area, which lowers through-stack seam overlap but also lowers tamper-mesh trace per area"

def concave_corners(cells):
    # count re-entrant (notch) vertices on the outline of a polyhex: a hex vertex touching exactly 2 cells of the tile
    S = set(cells)
    verts = {}
    for q, r in cells:
        cx = SQ3 * (q + r / 2.0); cy = 1.5 * r
        for k in range(6):
            a = math.radians(60 * k + 30)
            v = (round(cx + math.cos(a), 4), round(cy + math.sin(a), 4))
            verts[v] = verts.get(v, 0) + 1
    perim_edges = 0
    nb = [(1, 0), (-1, 0), (0, 1), (0, -1), (1, -1), (-1, 1)]
    for q, r in cells:
        for dq, dr in nb:
            if (q + dq, r + dr) not in S:
                perim_edges += 1
    return {"cells": len(cells), "notch_vertices_touching_2_cells": int(sum(1 for v in verts.values if v == 2)),
            "outline_edges": perim_edges, "outline_edges_per_cell": f(perim_edges / len(cells))}
F["interlock_geometry_DERIVED"] = {"single_hex": concave_corners([(0, 0)]), "tree_simple_11cell": concave_corners(TREE_SIMPLE),
                                   "tree_tiered_16cell": concave_corners(TREE_TIERED)}
F["interlock_note"] = "a single hex has 0 notch vertices; tree tiles have stepped sides whose notches lock against in-plane slide and force a crack to turn at every step; fewer outline edges per cell means less seam to seal and less trace for a tamper mesh"

# arrowhead stepped baffle (macro Christmas-tree vane stack): stray light must bounce once per step
F["arrowhead_baffle_DERIVED"] = {}
for R_ in [0.05, 0.01, 0.002]:
    for steps in [1, 3, 5, 7]:
        F["arrowhead_baffle_DERIVED"]["reflectance%g_steps%d_dB" % (R_, steps)] = f(-10 * math.log10(R_ ** steps))
F["arrowhead_baffle_note"] = "reflectance 0.05 black paint, 0.01 and 0.002 dark coatings [ASSUMED]; specular glints and edge diffraction set a floor below these per-bounce figures (Wave-2 public run: shared black-paint box 77.0774 dB)"

# molecular layer as a tag: unique-pattern tamper seal; all inputs ASSUMED
F["molecular_tag_ASSUMED"] = {}
for nsites in [64, 256, 1024]:
    for p_read_err in [0.01, 0.05]:
        # a seal read as nsites binary features; forger must match all; genuine re-read must pass at <= 10 pct feature mismatch
        thr_m = int(0.10 * nsites)
        from math import comb
        def binom_tail(n, p, k):
            return sum(comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1, n + 1))
        false_fail = binom_tail(nsites, p_read_err, thr_m)
        forge_pass = sum(comb(nsites, i) * 0.5 ** nsites for i in range(0, thr_m + 1))
        F["molecular_tag_ASSUMED"]["sites%d_readerr%g" % (nsites, p_read_err)] = {"genuine_false_fail": f(false_fail), "random_forge_pass": f(forge_pass)}
F["molecular_tag_note"] = "pattern of molecules on a seal read by AFM/STM-class or optical proxy; feature count, read error and random placement are ASSUMED; no measured Christmascene tag exists"

# ---------------- canal-lock rooms ----------------
CL = {"assumptions": {"gate_fail_open_per_cycle_ASSUMED": 1e-4, "interlock_fail_per_cycle_ASSUMED": 1e-5,
      "common_cause_beta_ASSUMED": 0.02, "cycles_per_year_ASSUMED": 20000, "chamber_inspection_catch_ASSUMED": [0.6, 0.85],
      "cycle_time_s_ASSUMED": 30.0}}
pg, pi_, beta = 1e-4, 1e-5, 0.02
cyc = 20000
CL["through_path_per_cycle_DERIVED"] = {}
for stages in [1, 2, 3, 4]:
    gates = stages + 1
    if stages == 0:
        pass
    # an open end-to-end path needs every gate open at once; with the seal-before-open interlock that needs an interlock fault
    # plus (gates-1) gates failing open; common cause beta couples gate failures
    indep = pi_ * pg ** (gates - 1)
    cc = pi_ * beta * pg
    p = indep + cc
    CL["through_path_per_cycle_DERIVED"]["stages%d_gates%d" % (stages, gates)] = {
        "per_cycle": f(p), "per_year": f(1 - (1 - p) ** cyc), "one_door_no_lock_per_cycle": pg}
CL["bad_content_through_inspection_DERIVED"] = {}
for pc in [0.6, 0.85]:
    for stages in [1, 2, 3, 4]:
        CL["bad_content_through_inspection_DERIVED"]["catch%g_stages%d" % (pc, stages)] = f((1 - pc) ** stages)
CL["throughput_DERIVED"] = {"stages%d_transits_per_hour_one_way" % s: f(3600.0 / (30.0 * (s + 1))) for s in [1, 2, 3, 4]}
# data canal-lock for Syldrun / ISO3FAB: link A drops before link B connects; continuous end-to-end exposure only during interlock faults
ex = {}
for moves, fail in [(1e5, 1e-6), (1e6, 1e-6), (1e6, 1e-7)]:
    rate = 1e-6  # attacker find rate per open link-second (Wave-2)
    sweep = 60.0
    # with the lock, only a double fault (interlock + gate) leaves an end-to-end path open until the sweep
    p_open = fail * 1e-4
    exposure = 1 - math.exp(-rate * moves * p_open * sweep)
    ex["moves%g_interlockfail%g_sweep60s" % (moves, fail)] = f(exposure)
CL["data_canal_lock_vs_ISO3FAB"] = {"wave2_ISO3FAB_clean_vanish": 0.00995017, "canal_lock_end_to_end_exposure_per_year": ex,
    "note": "staged buffers never hold both links at once, so a live end-to-end path exists only under an interlock fault; content still crosses, so each chamber inspects (spec-ops holding fits inside a chamber)"}
CL["pressure_cascade_DERIVED"] = {}
for stages in [1, 2, 3]:
    for leak in [0.01, 0.001]:
        CL["pressure_cascade_DERIVED"]["stages%d_leak_per_stage%g" % (stages, leak)] = f(leak ** stages)
F["canal_lock_rooms"] = CL

# ---------------- extra parallel channels ----------------
XC = {"assumptions": {"per_channel_catch_ASSUMED": 0.6, "per_channel_false_alarm_ASSUMED": 0.01, "beta_values": [0.0, 0.05, 0.2]}}
from math import comb
def koon(n, k, p, beta):
    # common-cause share beta: with prob beta all channels act as one, else independent
    ind = sum(comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k, n + 1))
    return beta * p + (1 - beta) * ind
for beta in [0.0, 0.05, 0.2]:
    for n in [3, 5, 7, 9]:
        k = 2
        XC["2_of_%d_beta%g" % (n, beta)] = {"catch": f(koon(n, k, 0.6, beta)), "false_alarm": f(koon(n, k, 0.01, beta))}
        k2 = (n + 1) // 2
        XC["%d_of_%d_majority_beta%g" % (k2, n, beta)] = {"catch": f(koon(n, k2, 0.6, beta)), "false_alarm": f(koon(n, k2, 0.01, beta))}
# extra probe channels in spec-ops holding: gain-estimate noise falls as 1/sqrt(channels); M1 mismatch 0.1 to 0.5
XC["holding_probe_extra_channels_DERIVED"] = {}
for nch_f in [7, 14, 28]:
    # matched-filter gain sd from the Wave-3 7-channel model scaled by sqrt(7/n); band +/- 2.807 sd for fq 0.005
    base_sd = 0.0
    XC["holding_probe_extra_channels_DERIVED"]["channels%d_sd_scale" % nch_f] = f(math.sqrt(7.0 / nch_f))
# extra Switchoff paths: 2-of-n with added independent paths (avail 0.9, spoof 1e-3 each) [ASSUMED]
def sw_n(extra):
    paths = [(0.5, 0.001), (0.97 * 0.95, 0.0001), (0.97 * 0.95, 0.0001), (0.9, 0.001), (0.99, 0.0005)] + [(0.9, 0.001)] * extra
    n = len(paths)
    av = 0.0; sp = 0.0
    for bits in itertools.product([0, 1], repeat=n):
        pa = 1.0; ps = 1.0
        for (a, s), b in zip(paths, bits):
            pa *= a if b else 1 - a
            ps *= s if b else 1 - s
        if sum(bits) >= 2:
            av += pa; sp += ps
    return av, sp
XC["switchoff_2_of_n_extra_paths_independent_phone_approx"] = {}
for extra in [0, 1, 2]:
    av, sp = sw_n(extra)
    XC["switchoff_2_of_n_extra_paths_independent_phone_approx"]["n%d" % (5 + extra)] = {"owner_can_stop": f(av), "attacker_spoof_stop": f(sp)}
XC["note"] = "extra channels raise catch and owner availability, but under k-of-n the false alarm and spoof surface rise too; common cause beta caps the gain no matter how many channels are added"
F["extra_parallel_channels"] = XC

# ---------------- families x add-ons matrix ----------------
FAM = ["Syldrun_lockbox_and_data_path", "P052_generic_sealed_family", "P056_generic_sealed_family", "energy_only_small_units", "combos_and_hybrids"]
ADD = {"christmas_tree_hex_tiles": {"Syldrun_lockbox_and_data_path": "quantified (seam overlap, notches)", "P052_generic_sealed_family": "applicable_unquantified (walls, skins)",
        "P056_generic_sealed_family": "applicable_unquantified (walls, skins)", "energy_only_small_units": "applicable_unquantified (structure only; carbon is not a radiation shield)",
        "combos_and_hybrids": "applicable_unquantified"},
       "arrowhead_baffles": {k: "quantified per bounce (stray light)" if k == "Syldrun_lockbox_and_data_path" else "applicable_unquantified" for k in FAM},
       "christmascene_molecular_tag": {k: "assumed_only (no measured properties)" for k in FAM},
       "canal_lock_rooms_physical": {k: "quantified (through-path, inspection, throughput)" for k in FAM},
       "canal_lock_data_buffers": {"Syldrun_lockbox_and_data_path": "quantified (vs ISO3FAB)", "P052_generic_sealed_family": "applicable_unquantified",
        "P056_generic_sealed_family": "applicable_unquantified", "energy_only_small_units": "applicable_unquantified (control data)", "combos_and_hybrids": "applicable_unquantified"},
       "extra_parallel_channels": {k: "quantified (k-of-n with beta)" for k in FAM}}
F["matrix"] = {"families": FAM, "cells": ADD, "note": "P052 and P056 handled only as generic sealed families; their packet details were not read in this run; capability details of sealed items stay out"}
R["F_christmascene_canal_lock_extra_channels"] = F

def clean(o):
    if isinstance(o, dict):
        return {str(k): clean(v) for k, v in o.items}
    if isinstance(o, (list, tuple)):
        return [clean(v) for v in o]
    if isinstance(o, (np.floating,)):
        return float(o)
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.bool_,)):
        return bool(o)
    return o

with open(OUT, "w") as fh:
    json.dump(clean(R), fh, indent=1, sort_keys=True)
print("wrote", OUT)
