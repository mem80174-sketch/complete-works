#!/usr/bin/env python3
# 063 Wave-3 new materials run (public-safe paper model, Dec 11, 2026 PT).
# . Every number is a paper model that needs bench verification.
# Tags: PUBLISHED (outside source), DERIVED (closed-form physics), MODELED (this sim), ASSUMED (input picked here).
import json, math, cmath, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'results', 'sim_063_new_materials.json')

def g(x):
    return float('%.6g' % x)

def V(x, tag, note=None):
    d = {'value': g(x), 'tag': tag}
    if note:
        d['note'] = note
    return d

def dB(x):
    return -10.0 * math.log10(x)

h = 6.62607015e-34; c0 = 2.99792458e8; kB = 1.380649e-23  # PUBLISHED SI exact constants
LAM = 1550e-9; PSIG = 1e-3  # ASSUMED, same as Wave 1/2
NSIG = PSIG * LAM / (h * c0)
ISO = 181.99; THR = 158.923  # MODELED / DERIVED (Wave 1)
G_OPEN = 0.14 ** 2; G_SMF = 0.14 ** 2 * (10.4e-6 / 1e-3) ** 2  # Wave 2 receiver factors
R_PAINT = 0.05; R_CNT = 1 - 0.99965; R_METAL = 0.5
OUTJ = {'run': '063 Wave-3 new materials, build chain Tier 1 to Tier 3', 'status': 'paper model only; nothing built or bench-tested'}

def total_dB(stray, iso=ISO):
    return dB(10 ** (-iso / 10.0) + stray)

def stray_w2(Rb, nb, Ag, tis, G):
    return 8 * tis * 0.5 * G * Rb ** nb * Ag

# ---------------- A. Wave-2 baseline reproduction ----------------
coats = [('bare_metal', R_METAL), ('black_paint', R_PAINT), ('cnt_black_hex_carbon', R_CNT)]
encls = [('shared_enclosure', 1.0), ('split_enclosures_1e-2_aperture', 1e-2), ('split_enclosures_1e-3_aperture', 1e-3)]
rxs = [('open_detector_NA0p14', G_OPEN), ('single_mode_fiber', G_SMF)]
w2 = {}
for cn, Rb in coats:
    for nb in range(5):
        for en, Ag in encls:
            for tis in [1e-3, 1e-4]:
                for rn, G in rxs:
                    w2['%s_b%d_%s_tis%g_%s' % (cn, nb, en, tis, rn)] = total_dB(stray_w2(Rb, nb, Ag, tis, G))
typ = w2['black_paint_b2_shared_enclosure_tis0.0001_open_detector_NA0p14']
pass_w2 = sum(1 for v in w2.values() if v >= THR)
best_w2 = max(w2.values())
STRAY_BASE = stray_w2(R_PAINT, 2, 1.0, 1e-4, G_OPEN)
OUTJ['A_wave2_reproduction'] = dict(shared_black_paint_b2_dB=V(typ, 'MODELED'), best_dB=V(best_w2, 'MODELED'),
    configs=V(len(w2), 'MODELED'), configs_past_one_photon_line=V(pass_w2, 'MODELED'),
    matches_wave2=bool(abs(typ - 77.0774) < 5e-4 and pass_w2 == 31 and abs(best_w2 - 181.99) < 5e-3),
    signal_photons_per_s_1mW_1550nm=V(NSIG, 'DERIVED'))

# ---------------- B. thin-film transfer matrix ----------------
def tmm(ns, ds, lam, th0, pol, n0=1.0, nsub=1.5):
    s0 = n0 * math.sin(th0)
    def ct(n):
        # optical-thin-film sign convention: complex index n - ik, field decays when Im(n cos) < 0
        nc = cmath.sqrt(n * n - s0 * s0)
        if nc.imag > 0:
            nc = -nc
        return nc / n
    def eta(n):
        return n * ct(n) if pol == 's' else n / ct(n)
    a, b, cc, d = 1 + 0j, 0j, 0j, 1 + 0j
    for n, t in zip(ns, ds):
        dl = 2 * math.pi * n * t * ct(n) / lam; e = eta(n)
        m11 = cmath.cos(dl); m12 = 1j * cmath.sin(dl) / e; m21 = 1j * e * cmath.sin(dl); m22 = m11
        a, b, cc, d = a * m11 + b * m21, a * m12 + b * m22, cc * m11 + d * m21, cc * m12 + d * m22
    e0 = eta(n0 + 0j); es = eta(nsub + 0j)
    B = a + b * es; C = cc + d * es
    r = (e0 * B - C) / (e0 * B + C); t = 2 * e0 / (e0 * B + C)
    Rr = abs(r) ** 2
    T = (es.real / e0.real) * abs(t) ** 2
    return Rr, T

def tmm_u(ns, ds, lam, th0, n0=1.0, nsub=1.5):
    rs, ts = tmm(ns, ds, lam, th0, 's', n0, nsub); rp, tp = tmm(ns, ds, lam, th0, 'p', n0, nsub)
    return 0.5 * (rs + rp), 0.5 * (ts + tp), rs, rp, ts, tp

NH, NL, NSUB = 2.35, 1.45, 1.5  # ASSUMED typical TiO2 / SiO2 / glass near 1550 nm
def bragg(N, lam0, nH=NH, nL=NL):
    ns, ds = [], []
    for _ in range(N):
        ns += [nH, nL]; ds += [lam0 / (4 * nH), lam0 / (4 * nL)]
    return ns, ds

# B1 photonic-crystal (Bragg) stopband: peak, bandwidth, oblique shift and leakage
B1 = {'stopband_fraction_formula': V((4 / math.pi) * math.asin((NH - NL) / (NH + NL)), 'DERIVED', 'delta lambda / lambda0 = (4/pi) asin((nH-nL)/(nH+nL))')}
for N in [4, 8, 12, 16]:
    ns, ds = bragg(N, LAM)
    row = {}
    for ang in [0, 20, 40, 60]:
        Ru, Tu, rs, rp, ts, tp = tmm_u(ns, ds, LAM, math.radians(ang), 1.0, NSUB)
        row['deg%d' % ang] = dict(R_unpolarized=V(Ru, 'MODELED'), leak_s_dB=V(dB(max(ts, 1e-300)), 'MODELED'), leak_p_dB=V(dB(max(tp, 1e-300)), 'MODELED'))
    B1['pairs_%d' % N] = row
def band_edges(N, ang, pol):
    ns, ds = bragg(N, LAM)
    lo = hi = None; inb = False; best = None
    for i in range(1100, 2101):
        lam = i * 1e-9
        Rr, T = tmm(ns, ds, lam, math.radians(ang), pol, 1.0, NSUB)
        if Rr >= 0.99 and not inb:
            inb = True; s = i
        if Rr < 0.99 and inb:
            inb = False
            if s <= 1550 <= i - 1 or best is None or abs((s + i - 1) / 2 - 1550) < abs((best[0] + best[1]) / 2 - 1550):
                best = (s, i - 1)
    if inb:
        best = (s, 2100)
    return best
edges = {}
for ang in [0, 20, 40, 60]:
    for pol in ['s', 'p']:
        e = band_edges(12, ang, pol)
        edges['deg%d_%s' % (ang, pol)] = dict(R99_low_nm=V(e[0], 'MODELED'), R99_high_nm=V(e[1], 'MODELED'), R99_width_nm=V(e[1] - e[0], 'MODELED'), center_nm=V((e[0] + e[1]) / 2, 'MODELED'))
B1['pairs_12_R99_band_1nm_grid'] = edges
B1['note'] = 'A Bragg stack is reciprocal: in its own band it blocks both directions equally, so it adds no one-way suppression; it rejects out-of-band stray light and serves as a trap wall.'
OUTJ['B1_photonic_crystal_stopband'] = B1

# B2 defect-mode resonant absorber: front Bragg N1 + absorbing half-wave defect + back Bragg 16 pairs
def defect_stack(N1, k):
    ns, ds = bragg(N1, LAM)
    ns += [complex(1.45, -k)]; ds += [LAM / (2 * 1.45)]
    bn, bd = bragg(16, LAM, NL, NH)
    return ns + bn, ds + bd
best = None
for N1 in range(1, 7):
    for j in range(61):
        k = 10 ** (-5 + j * 0.05)
        ns, ds = defect_stack(N1, k)
        Rr, T = tmm(ns, ds, LAM, 0.0, 's', 1.0, NSUB)
        A = 1 - Rr - T
        if best is None or A > best[0]:
            best = (A, N1, k)
A0, N1b, kb = best
ns, ds = defect_stack(N1b, kb)
half = None; lam_lo = lam_hi = None
for i in range(-20000, 20001):
    lam = LAM + i * 1e-12
    Rr, T = tmm(ns, ds, lam, 0.0, 's', 1.0, NSUB)
    A = 1 - Rr - T
    if A >= 0.5 * A0:
        if lam_lo is None:
            lam_lo = lam
        lam_hi = lam
ang_rows = {}
for ang in [2, 5, 10, 20]:
    Ru, Tu, rs, rp, ts, tp = tmm_u(ns, ds, LAM, math.radians(ang), 1.0, NSUB)
    ang_rows['deg%d' % ang] = V(1 - Ru - Tu, 'MODELED')
OUTJ['B2_defect_mode_absorber'] = dict(front_pairs=V(N1b, 'MODELED'), defect_k=V(kb, 'MODELED'),
    peak_absorption_normal=V(A0, 'MODELED'), residual_return=V(1 - A0, 'MODELED'),
    fwhm_nm=V((lam_hi - lam_lo) * 1e9 if lam_lo is not None else 0, 'MODELED', '1 pm grid over +/- 20 nm'),
    absorption_vs_angle_unpolarized=ang_rows)

# B3 graded-index (moth-eye style) entrance on glass n 1.5
def graded(hh, prof, nl=60, ns_=1.5):
    ns, ds = [], []
    for i in range(nl):
        x = (i + 0.5) / nl
        f = x if prof == 'linear' else 10 * x ** 3 - 15 * x ** 4 + 6 * x ** 5
        ns.append(1.0 + (ns_ - 1.0) * f); ds.append(hh / nl)
    return ns, ds
B3 = {'bare_glass_normal_R': V(((1.5 - 1) / (1.5 + 1)) ** 2, 'DERIVED'),
      'MgF2_quarter_wave_normal_R': V(((1.5 - 1.38 ** 2) / (1.5 + 1.38 ** 2)) ** 2, 'DERIVED', 'n 1.38 ASSUMED')}
for prof in ['linear', 'quintic']:
    for mult in [0.25, 0.5, 1.0, 1.5, 2.0]:
        ns, ds = graded(mult * LAM, prof)
        row = {}
        for ang in [0, 30, 60]:
            Ru, Tu, rs, rp, ts, tp = tmm_u(ns, ds, LAM, math.radians(ang), 1.0, 1.5)
            row['deg%d' % ang] = V(Ru, 'MODELED')
        B3['%s_h%gL' % (prof, mult)] = row
R_AR = B3['quintic_h1L']['deg0']['value']
R_AR_MGF2 = B3['MgF2_quarter_wave_normal_R']['value']
OUTJ['B3_graded_index_entrance'] = B3

# ghost term from 8 part surfaces (not in the Wave-2 model): 28 surface pairs, 1e-3 ASSUMED alignment share
def ghost(Rs):
    return 28 * Rs ** 2 * 1e-3 * G_OPEN
OUTJ['B4_ghost_term'] = dict(uncoated_ghost_only_dB=V(dB(ghost(0.04)), 'MODELED'), mgf2_ghost_only_dB=V(dB(ghost(R_AR_MGF2)), 'MODELED'),
    graded_quintic_1L_ghost_only_dB=V(dB(ghost(R_AR)), 'MODELED'),
    shared_box_with_uncoated_ghosts_dB=V(total_dB(STRAY_BASE + ghost(0.04)), 'MODELED'),
    note='alignment share 1e-3 and 28 pairs are ASSUMED; Wave 2 left ghosts out')

# ---------------- C. fluorescence / Stokes down-conversion trap ----------------
def escape_cone(n):
    return (1 - math.sqrt(1 - 1 / n ** 2)) / 2
C = {'escape_one_face_n1p5': V(escape_cone(1.5), 'DERIVED', '(1 - sqrt(1 - 1/n^2))/2')}
for name, lin, lout, qy in [('visible_532_to_610nm', 532e-9, 610e-9, 0.95), ('nir_1550_to_2000nm', 1550e-9, 2000e-9, 0.3)]:
    ns, ds = bragg(12, lout)
    acc = 0.0; wsum = 0.0
    for i in range(90):
        th = math.radians(i + 0.5)
        Ru, Tu, rs, rp, ts, tp = tmm_u(ns, ds, lout, th, 1.0, 1.5)
        w = math.cos(th) * math.sin(th); acc += w * Ru; wsum += w
    Rtop = acc / wsum
    rx_reject = 1e-6  # ASSUMED OD6 receiver bandpass at the shifted band
    dye_pass = 1e-3   # ASSUMED OD3 single pass dye layer
    conv = (1 - R_AR) * (1 - dye_pass) * qy * escape_cone(1.5) * (1 - Rtop)
    ret_inband = R_AR + (1 - R_AR) * dye_pass ** 2 * R_CNT
    ret_seen = ret_inband + conv * rx_reject
    heat = 1 - R_AR - conv
    C[name] = dict(quantum_yield=V(qy, 'ASSUMED'), stokes_heat_share_per_emitted=V(1 - lin / lout, 'DERIVED'),
        top_bragg_mean_R_at_shifted_band=V(Rtop, 'MODELED'), converted_escape_share=V(conv, 'MODELED'),
        converted_escape_without_top_mirror=V((1 - R_AR) * (1 - dye_pass) * qy * escape_cone(1.5), 'MODELED'),
        inband_wall_return=V(ret_inband, 'MODELED'), return_seen_by_receiver=V(ret_seen, 'MODELED'),
        heat_share_of_absorbed=V(heat, 'MODELED'))
R_FLUOR = C['nir_1550_to_2000nm']['return_seen_by_receiver']['value']
C['note'] = 'the in-band gain comes from the graded entrance, not from the dye; the dye moves light to a band the receiver rejects; almost all power still ends as heat'
OUTJ['C_fluorescence_trap'] = C

# ---------------- D. wedge (reverse-prism) traps and Christmascene-shape tiers ----------------
def fresnel_u(th, n=1.5):
    ci = math.cos(th); st = math.sin(th) / n; ctt = math.sqrt(1 - st * st)
    rs = ((ci - n * ctt) / (ci + n * ctt)) ** 2; rp = ((n * ci - ctt) / (n * ci + ctt)) ** 2
    return 0.5 * (rs + rp)
def wedge_specular(alpha_deg, phi_deg=0.0):
    Rt = 1.0; nb = 0; m = 0
    while True:
        psi = (2 * m + 1) * alpha_deg / 2 + phi_deg
        if psi >= 180 or m > 400:
            break
        if psi > 0:
            Rt *= fresnel_u(math.radians(abs(90 - psi))); nb += 1
        m += 1
    return Rt, nb
def wedge_diffuse(alpha_deg, rho):
    s = math.sin(math.radians(alpha_deg) / 2)
    return rho * s / (1 - rho * (1 - s))
D = {}
for a in [120, 90, 60, 30, 20, 10]:
    Rs, nb = wedge_specular(a)
    avg = sum(wedge_specular(a, p)[0] for p in range(-10, 11)) / 21
    D['apex_%d' % a] = dict(specular_black_glass_bounces=V(nb, 'DERIVED'), specular_black_glass_return=V(Rs, 'MODELED'),
        specular_return_avg_entry_pm10deg=V(avg, 'MODELED'),
        diffuse_black_paint_return=V(wedge_diffuse(a, R_PAINT), 'DERIVED'), diffuse_cnt_return=V(wedge_diffuse(a, R_CNT), 'DERIVED'))
def tree(alphas, rho, f=0.9, spec=False):
    out = 0.0; carry = 1.0
    for i, a in enumerate(alphas):
        Rk = wedge_specular(a)[0] if spec else wedge_diffuse(a, rho)
        carry *= Rk
        if i < len(alphas) - 1:
            out += carry * (1 - f); carry *= f
        else:
            out += carry
    return out
TIERS = [120, 60, 60, 30]  # ASSUMED stepped tiers, wide base to tip, hexagon-derived angles
D['christmascene_tree_4_tiers'] = dict(tiers_apex_deg=TIERS, redirect_share=V(0.9, 'ASSUMED'),
    black_paint_return=V(tree(TIERS, R_PAINT), 'MODELED'), cnt_return=V(tree(TIERS, R_CNT), 'MODELED'),
    black_glass_return=V(tree(TIERS, 0, spec=True), 'MODELED'),
    flat_cnt_return=V(R_CNT, 'PUBLISHED', 'maker figure 99.965 percent'))
R_TREE_CNT = D['christmascene_tree_4_tiers']['cnt_return']['value']
R_TREE_PAINT = D['christmascene_tree_4_tiers']['black_paint_return']['value']
# molecular-scale layer, cross-section and footprint ASSUMED (no published optical cross-section found)
sig = 1e-20; foot = 1e-18
a_mol = 1 - math.exp(-sig / foot)
D['christmascene_molecular_layer'] = dict(published='39 carbon atoms; about 1.3 nm base to tip (INL) or about one nanometer tall (MPI of Microstructure Physics); open-shell nanographene; made on a metal surface under ultra-high vacuum; imaged by AFM and STM; INL states it is not a technological device',
    cross_section_m2=V(sig, 'ASSUMED'), footprint_m2=V(foot, 'ASSUMED'), absorption_per_layer=V(a_mol, 'MODELED'),
    graphene_per_layer=V(0.023, 'PUBLISHED', 'Nair et al. 2008, pi alpha'),
    layers_for_cnt_level=V(math.log(1 / R_CNT) / (sig / foot), 'MODELED'),
    graphene_layers_for_cnt_level=V(math.log(1 / R_CNT) / -math.log(1 - 0.023), 'MODELED'))
OUTJ['D_wedge_and_tree_traps'] = D

# ---------------- E. twisted vanes and seams ----------------
def arcs(offset, m=6, w=6.0):
    res = []
    for i in range(m):
        s = (offset + i * 360.0 / m) % 360.0; e = s + w
        if e <= 360:
            res.append((s, e))
        else:
            res.append((s, 360.0)); res.append((0.0, e - 360))
    return sorted(res)
def inter(A, B):
    out = []
    for a0, a1 in A:
        for b0, b1 in B:
            lo, hi = max(a0, b0), min(a1, b1)
            if hi > lo:
                out.append((lo, hi))
    return out
GA = 360.0 * (1 - 1 / ((1 + 5 ** 0.5) / 2))
E = {'golden_angle_deg': V(GA, 'DERIVED')}
for wd in [6.0, 20.0]:
    for sch, step in [('aligned', 0.0), ('step_30deg', 30.0), ('golden_angle', GA), ('fibonacci_13_21', 360.0 * 13 / 21)]:
        row = {}
        for N in range(1, 7):
            S = arcs(0.0, 6, wd)
            for k in range(1, N):
                S = inter(S, arcs(k * step, 6, wd))
            row['vanes_%d' % N] = V(sum(b - a for a, b in S) / 360.0, 'MODELED')
        E['slot%gdeg_%s' % (wd, sch)] = row
def seam(s, K, twisted, rho):
    cgap = 0.1 * rho ** 2  # ASSUMED 0.1 gap view share, two wall hits per layer change
    return s if not twisted else s * cgap ** (K - 1)
E['seam_bypass'] = {}
for s in [1e-4, 1e-3]:
    for rn, rho in [('black_paint', R_PAINT), ('cnt', R_CNT)]:
        E['seam_bypass']['s%g_%s' % (s, rn)] = dict(aligned_3_layers=V(seam(s, 3, False, rho), 'MODELED'), twisted_3_layers=V(seam(s, 3, True, rho), 'MODELED'))
E['note'] = 'seam share s per wall layer ASSUMED; the bypass adds to the enclosure aperture share'
OUTJ['E_twisted_vanes_and_seams'] = E

# heat spreading from 1 mW absorbed in a 1 mm spot, 0.1 mm sheet, 10 mm sink radius
E2 = {}
for mat, k, tg in [('stainless_steel', 16.0, 'ASSUMED'), ('aluminum', 237.0, 'PUBLISHED'), ('copper', 401.0, 'PUBLISHED'), ('pyrolytic_graphite_sheet_in_plane', 1500.0, 'ASSUMED')]:
    dT = PSIG / (2 * math.pi * k * 1e-4) * math.log(10 / 0.5)
    E2[mat] = dict(k_W_mK=V(k, tg), spot_rise_K=V(dT, 'DERIVED'))
OUTJ['E2_heat_spreading'] = E2

# ---------------- F. Kirchhoff thermal floor ----------------
def nocc(nu, T):
    return 1.0 / math.expm1(h * nu / (kB * T))
def floor_rows(lam, dlam, label):
    nu = c0 / lam; dnu = c0 * dlam / lam ** 2
    Ns = PSIG * lam / (h * c0)
    rows = {}
    for T in [300.0, 250.0, 77.0]:
        smf = 2 * nocc(nu, T) * dnu
        modes = 2 * (math.pi * (0.5e-3) ** 2 * math.pi * 0.14 ** 2) / lam ** 2
        opn = modes * nocc(nu, T) * dnu
        rows['T%dK' % T] = dict(smf_photons_per_s=V(smf, 'DERIVED'), open_photons_per_s=V(opn, 'DERIVED'),
            smf_floor_dB=V(10 * math.log10(Ns / smf), 'DERIVED'), open_floor_dB=V(10 * math.log10(Ns / opn), 'DERIVED'))
    return rows
F = {'1550nm_0p8nm': floor_rows(1550e-9, 0.8e-9, ''), '2000nm_10nm': floor_rows(2000e-9, 10e-9, ''), '10um_1um': floor_rows(10e-6, 1e-6, '')}
def broad(T):
    tot = 0.0
    for i in range(800):
        lam = (900 + i + 0.5) * 1e-9
        modes = 2 * (math.pi * (0.5e-3) ** 2 * math.pi * 0.14 ** 2) / lam ** 2
        tot += modes * nocc(c0 / lam, T) * c0 * 1e-9 / lam ** 2
    return tot
F['open_detector_900_to_1700nm_no_filter'] = {'T%dK' % T: dict(photons_per_s=V(broad(T), 'DERIVED'), floor_dB=V(10 * math.log10(NSIG / broad(T)), 'DERIVED')) for T in [300, 77]}
F['note'] = 'emissivity 1 (Kirchhoff: a perfect absorber emits as a blackbody); one-photon line 158.923 dB'
OUTJ['F_thermal_floor'] = F
def therm(T, rx):
    rows = floor_rows(1550e-9, 0.8e-9, '')['T%dK' % T]
    return rows['smf_photons_per_s' if rx == 'smf' else 'open_photons_per_s']['value'] / NSIG

# ---------------- G. canal-lock chambers ----------------
GATES = [('pockels_30dB', 30.0, 10e-9), ('mems_40dB', 40.0, 1e-6), ('mechanical_blade_60dB', 60.0, 1e-3)]  # ASSUMED extinction and switch time
G = {}
for gn, Eg, tsw in GATES:
    for sg in [1e-6, 1e-8]:
        Lg = 10 ** (-Eg / 10) + sg
        for K in [1, 2, 3]:
            st = STRAY_BASE * Lg ** K
            G['%s_edge%g_K%d' % (gn, sg, K)] = dict(closed_gate_leak=V(Lg, 'MODELED'),
                shared_box_parts_only_dB=V(total_dB(st), 'MODELED'),
                shared_box_parts_plus_closed_gate_dB=V(total_dB(st, ISO + K * dB(Lg)), 'MODELED'),
                gain_over_77p0774_dB=V(total_dB(st) - typ, 'MODELED'))
tau = (4 * 0.1 ** 3 / (6 * 0.1 ** 2)) / (c0 * (1 - R_PAINT))
G['chamber_drain'] = dict(tau_s=V(tau, 'DERIVED', '0.1 m cube ASSUMED, black paint walls'),
    drain_dB_1ns=V(10 * math.log10(math.e) * 1e-9 / tau, 'DERIVED'), drain_dB_1us=V(10 * math.log10(math.e) * 1e-6 / tau, 'DERIVED'))
duty = {}
for gn, Eg, tsw in GATES:
    for Tc in [10e-6, 1e-3, 0.1]:
        d = (Tc / 2 - 2 * tsw) / Tc
        duty['%s_cycle%gs' % (gn, Tc)] = V(max(d, 0.0), 'MODELED')
G['output_gate_duty'] = duty
G['note'] = 'two gates are never open at once, so every reverse path crosses K closed gates; light cannot be parked in a chamber (it drains in under a nanosecond), so forward data needs a store-and-forward relay or delay line inside each chamber'
OUTJ['G_canal_lock'] = G

# ---------------- H. parallel narrow channels (diffuse radiosity tube) ----------------
def Fdd(r, s):
    if s <= 0:
        return 1.0
    Rr = r / s; X = 1 + (1 + Rr * Rr) / (Rr * Rr)
    return 0.5 * (X - math.sqrt(X * X - 4))
def tube_T(r, L, rho, nb=120):
    dz = L / nb; Ad = math.pi * r * r; Ab = 2 * math.pi * r * dz
    Fd = np.zeros(nb); Fe = np.zeros(nb)
    for i in range(nb):
        z0, z1 = i * dz, (i + 1) * dz
        Fd[i] = Fdd(r, z0) - Fdd(r, z1)  # entrance disk to band i
        Fe[i] = (Ad / Ab) * (Fdd(r, L - z1) - Fdd(r, L - z0))  # band i to exit disk
    Fbb = np.zeros((nb, nb))
    pre = Ad / Ab
    for i in range(nb):
        for j in range(nb):
            if i == j:
                Fbb[i, j] = 1 - 2 * pre * (1 - Fdd(r, dz))
            else:
                gp = (abs(i - j) - 1) * dz
                Fbb[i, j] = pre * (Fdd(r, gp) - 2 * Fdd(r, gp + dz) + Fdd(r, gp + 2 * dz))
    Fe = np.maximum(Fe, 0)
    # incident flux on band i from unit entrance flux: Fd; radiosity J (power leaving band) = rho*(Fd + Fbb^T J)
    M = np.eye(nb) - rho * Fbb.T
    J = np.linalg.solve(M, rho * Fd)
    return Fdd(r, L) + float(J @ Fe), Fdd(r, L)
D0 = 10e-3; L0 = 35.71e-3; TW = 0.2e-3
H = {}
ref = {}
for rn, rho in [('black_paint', R_PAINT), ('cnt', R_CNT)]:
    ref[rn] = tube_T(D0 / 2, L0, rho)[0]
for n in [1, 2, 4, 8]:
    p = D0 / n; dch = p - TW if n > 1 else D0
    rr = dch / math.sqrt(math.pi) if n > 1 else D0 / 2
    fill = (n * n * dch * dch / (D0 * D0)) if n > 1 else 1.0
    row = {'channels': V(n * n, 'ASSUMED'), 'fill_share': V(fill, 'DERIVED'), 'single_wide_beam_fill_loss_dB': V(dB(fill), 'DERIVED')}
    for rn, rho in [('black_paint', R_PAINT), ('cnt', R_CNT)]:
        T1, los = tube_T(rr, L0, rho)
        Ttot = T1 * (fill if n > 1 else 1.0)
        ratio = Ttot / ref[rn]
        row[rn] = dict(channel_T=V(T1, 'MODELED'), line_of_sight=V(los, 'DERIVED'), total_vs_single=V(ratio, 'MODELED'),
            stray_gain_dB=V(dB(ratio), 'MODELED'))
    row['shared_box_black_paint_dB'] = V(total_dB(STRAY_BASE * row['black_paint']['total_vs_single']['value']), 'MODELED')
    row['monitor_snr_gain_one_channel_injection'] = V(math.sqrt(n * n), 'DERIVED', 'shot-noise limit, background split over channels')
    H['grid_%dx%d' % (n, n)] = row
H['note'] = 'diffuse walls only; specular glints and wall edges facing the beam are not modeled; parallel channels help most when each carries its own beam'
OUTJ['H_parallel_channels'] = H
def chan_ratio(nn, rn):
    if nn == 1:
        return 1.0
    return H['grid_%dx%d' % ((int(round(nn ** 0.5)),) * 2)][rn]['total_vs_single']['value']

# ---------------- I. build chain tiers ----------------
def tier(Rb, rn, nb, Ag, tis, Rsurf, lockL, K, nch, T, rx, seam_s, twisted, rho_seam):
    G_ = G_OPEN if rx == 'open' else G_SMF
    Ag_eff = Ag + seam(seam_s, 3, twisted, rho_seam) if Ag < 1 else Ag
    st = stray_w2(Rb, nb, Ag_eff, tis, G_) * (lockL ** K) * chan_ratio(nch, rn)
    st += ghost(Rsurf) * (G_ / G_OPEN) * (lockL ** K)
    st += therm(T, 'smf' if rx == 'smf' else 'open')
    return total_dB(st), st
LK1 = 10 ** (-6.0) + 1e-6; LK2 = 10 ** (-4.0) + 1e-8; LK3 = 10 ** (-6.0) + 1e-8
TIERS_DEF = {
 'T1_cots': dict(desc='black paint walls, 2 bounces, MgF2 coated parts, 1 mechanical-blade lock chamber, 2x2 parallel channels, aligned seams, 300 K walls, open detector',
     Rb=R_PAINT, rn='black_paint', nb=2, Rsurf=R_AR_MGF2, lockL=LK1, K=1, nch=4, T=300, rx='open', seam_s=1e-4, twisted=False),
 'T2_intermediate': dict(desc='CNT-black walls, 3 bounces, graded-index parts, 2 MEMS lock chambers, 4x4 channels, golden-angle twisted seams, 300 K walls, open detector',
     Rb=R_CNT, rn='cnt', nb=3, Rsurf=R_AR, lockL=LK2, K=2, nch=16, T=300, rx='open', seam_s=1e-4, twisted=True),
 'T2b_intermediate_single_mode_fiber': dict(desc='same as T2 but single-mode fiber receiver',
     Rb=R_CNT, rn='cnt', nb=3, Rsurf=R_AR, lockL=LK2, K=2, nch=16, T=300, rx='smf', seam_s=1e-4, twisted=True),
 'T3_advanced': dict(desc='Christmascene-shape stepped CNT tree tiles as wall units, 4 bounces, graded-index parts, 3 mechanical lock chambers, 8x8 channels, twisted seams, 77 K walls, single-mode fiber',
     Rb=R_TREE_CNT, rn='cnt', nb=4, Rsurf=R_AR, lockL=LK3, K=3, nch=64, T=77, rx='smf', seam_s=1e-4, twisted=True),
}
I = {}
for tn, t in TIERS_DEF.items():
    row = {'description': t['desc']}
    for en, Ag in [('shared_box', 1.0), ('split_box_1e-3', 1e-3)]:
        val, st = tier(t['Rb'], t['rn'], t['nb'], Ag, 1e-4, t['Rsurf'], t['lockL'], t['K'], t['nch'], t['T'], t['rx'], t['seam_s'], t['twisted'], t['rn'] == 'cnt' and R_CNT or R_PAINT)
        row[en] = dict(total_dB_parts_sum=V(val, 'MODELED'), gain_over_77p0774_dB=V(val - typ, 'MODELED'), gap_to_181p99_dB=V(ISO - val, 'MODELED'),
            stray_only_dB=V(dB(st), 'MODELED'), past_one_photon_line=bool(val >= THR))
    I[tn] = row
# single levers alone on the Wave-2 shared box (77.0774)
lev = {}
lev['graded_entrance_ghost_fix_vs_uncoated'] = V(total_dB(STRAY_BASE + ghost(R_AR)) - total_dB(STRAY_BASE + ghost(0.04)), 'MODELED')
lev['fluorescent_wall_nir'] = V(total_dB(stray_w2(R_FLUOR, 2, 1, 1e-4, G_OPEN)) - typ, 'MODELED')
lev['christmascene_tree_black_paint_wall'] = V(total_dB(stray_w2(R_TREE_PAINT, 2, 1, 1e-4, G_OPEN)) - typ, 'MODELED')
lev['christmascene_tree_cnt_wall'] = V(total_dB(stray_w2(R_TREE_CNT, 2, 1, 1e-4, G_OPEN)) - typ, 'MODELED')
lev['defect_mode_absorber_wall'] = V(total_dB(stray_w2(1 - A0, 2, 1, 1e-4, G_OPEN)) - typ, 'MODELED')
lev['wedge_10deg_black_glass_wall'] = V(total_dB(stray_w2(D['apex_10']['specular_black_glass_return']['value'], 2, 1, 1e-4, G_OPEN)) - typ, 'MODELED')
lev['canal_lock_1_mech_chamber'] = V(G['mechanical_blade_60dB_edge1e-06_K1']['gain_over_77p0774_dB']['value'], 'MODELED')
lev['canal_lock_2_mech_chambers'] = V(G['mechanical_blade_60dB_edge1e-06_K2']['gain_over_77p0774_dB']['value'], 'MODELED')
lev['parallel_8x8_black_paint'] = V(H['grid_8x8']['shared_box_black_paint_dB']['value'] - typ, 'MODELED')
OUTJ['I_build_chain'] = I
OUTJ['I_single_levers_gain_dB_over_shared_77p0774'] = lev

# ---------------- J. new grid pass count vs 31 of 180 ----------------
cnt = 0; tot = 0
for cn, Rb in coats + [('christmascene_tree_cnt', R_TREE_CNT)]:
    for nb in range(5):
        for en, Ag in encls:
            for tis in [1e-3, 1e-4]:
                for rn, Gr in rxs:
                    for K in [0, 1, 2]:
                        for nch in [1, 16]:
                            rr = 'cnt' if Rb < 0.01 else 'black_paint'
                            st = stray_w2(Rb, nb, Ag, tis, Gr) * LK1 ** K * chan_ratio(nch, rr)
                            tot += 1; cnt += (total_dB(st) >= THR)
OUTJ['J_grid'] = dict(configs=V(tot, 'MODELED'), past_one_photon_line=V(cnt, 'MODELED'), share=V(cnt / tot, 'MODELED'), wave2_share=V(31 / 180, 'MODELED'))

with open(OUT, 'w') as f:
    json.dump(OUTJ, f, indent=1, sort_keys=True)
print('written', OUT)
