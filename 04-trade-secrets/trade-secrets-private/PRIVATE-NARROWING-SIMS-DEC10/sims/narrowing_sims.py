#!/usr/bin/env python3
# PRIVATE NARROWING SIMS DEC 10 2026 - sole inventor the project. No claim text. Not legal advice.
# Defensive protection only. Zero weapon, blast or nuclear-yield numbers. No over-unity.
# Labels: PUBLISHED (source figure as printed), DERIVED (math on published), MODELED (generic model output),
# ASSUMED (placeholder input). No property of any of the unbuilt recipes is used or invented:
# the materials appear only as SWEPT unknowns, and outputs are target windows a future lab sample must clear.
import json, math, os
import numpy as np
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'NARROWING_SIMS.json')
S = {}
def r6(x): return float('%.6g' % x) if isinstance(x, (int, float)) and x != 0 else x

# =====================================================================================
# 1A. BODY ARMOR / IMPACT STACK (defensive)
# =====================================================================================
PUB_ARMOR = {
 'NIJ_0101_07_BFD_rule': 'each BFDi <= 44.0 mm, or (44.0 <= BFDi <= 50.0 mm and BFDave + k1*s <= 44.0 mm); any BFDi > 50.0 mm fails (NIJ 0101.07 sec 6.1.3.1, ojp.gov/pdffiles1/nij/307346.pdf, cover dated October 2023)',
 'NIJ_0101_07_clay_drop_check_mm': '19.0 +/- 3.0 each, mean 19.0 (Appendix B)',
 'NIJ_0123_00_RF1_M80_grain': 147, 'NIJ_0123_00_RF1_M80_ref_velocity_m_s': 847, 'NIJ_0123_00_RF1_M80_ref_velocity_ft_s': 2780,
 'NIJ_0123_00_RF3_M2AP_grain': 165.7, 'NIJ_0123_00_RF3_M2AP_ref_velocity_m_s': 878, 'NIJ_0123_00_RF3_M2AP_ref_velocity_ft_s': 2880,
 'NIJ_0101_07_velocity_margin_m_s': 9.1,
 'density_B4C_g_cm3': 2.50, 'density_SiC_hex_g_cm3': 3.16, 'density_Al2O3_g_cm3': 3.987,
 'density_UHMWPE_class_g_cm3': 0.97,
}
GRAIN = 6.479891e-5  # kg per grain (exact definition)
CER = {'B4C': 2500.0, 'SiC': 3160.0, 'Al2O3': 3987.0}
RHO_BACK = 970.0
THREATS = {'RF1_M80': (147 * GRAIN, 847.0 + 9.1, 7.62e-3 / 2), 'RF3_M2AP': (165.7 * GRAIN, 878.0 + 9.1, 7.62e-3 / 2)}
# Florence (1969) ballistic-limit model: V50 = sqrt(eps_b*sigma_b*h2 / (0.91*m_p*f(a))),
# f(a) = m_p / ((m_p + (h1*rho1 + h2*rho2)*pi*a^2)*pi*a^2), a = a_p + 2*h1 (63 deg cone, Florence assumption)
def florence_req_eps_sigma(mp, V, ap, h1, rho1, h2, rho2):
    a = ap + 2 * h1
    A = math.pi * a * a
    fa = mp / ((mp + (h1 * rho1 + h2 * rho2) * A) * A)
    return V * V * 0.91 * mp * fa / h2  # required eps_b*sigma_b (Pa) for V50 = V
EPS_SIG_CLASSES = {'backing_eps_sigma_ASSUMED_low_1.75e7Pa (eps 0.035 x 0.5 GPa laminate)': 1.75e7,
                   'mid_3.5e7Pa (0.035 x 1.0 GPa)': 3.5e7, 'high_7.0e7Pa (0.035 x 2.0 GPa)': 7.0e7}
armor = {}
for tname, (mp, V, ap) in THREATS.items:
    tres = {}
    for cname, rho1 in CER.items:
        rows = []
        for AD in range(16, 62, 2):  # total areal density kg/m^2
            best = None
            for frac in np.arange(0.30, 0.901, 0.02):  # ceramic share of areal density
                h1 = AD * frac / rho1; h2 = AD * (1 - frac) / RHO_BACK
                req = florence_req_eps_sigma(mp, V, ap, h1, rho1, h2, RHO_BACK)
                if best is None or req < best[0]:
                    best = (req, frac, h1, h2)
            rows.append(dict(areal_density_kg_m2=AD, best_ceramic_share=round(best[1], 2), h1_mm=round(best[2] * 1e3, 4),
                             h2_mm=round(best[3] * 1e3, 4), required_eps_sigma_Pa=r6(best[0])))
        mins = {}
        for k, v in EPS_SIG_CLASSES.items:
            passing = [r for r in rows if r['required_eps_sigma_Pa'] <= v]
            mins[k] = passing[0]['areal_density_kg_m2'] if passing else None
        # diminishing return: relative drop of required eps*sigma per +2 kg/m^2
        dim = []
        for i in range(1, len(rows)):
            dim.append(dict(AD=rows[i]['areal_density_kg_m2'], pct_drop_per_2kg=round(100 * (1 - rows[i]['required_eps_sigma_Pa'] / rows[i - 1]['required_eps_sigma_Pa']), 4)))
        tres[cname] = dict(frontier=rows, min_areal_density_to_stop_at_ref_plus_9p1=mins, diminishing=dim)
    armor[tname] = tres
S['ARMOR-FLORENCE-FRONTIER'] = dict(label='MODELED (Florence 1969 analytic ballistic-limit model, PUBLISHED threat masses and reference velocities from NIJ 0123.00, PUBLISHED densities; backing eps*sigma classes ASSUMED; ceramic share optimized)', threats=list(THREATS), results=armor,
    caveat='Florence assumes a blunt deformable projectile and ideal cone; it is a sizing pointer only. Real V50 and BFD need NIJ range shots on clay.')

# Clay calibration DERIVED: NIJ 0101.06 / ASTM E3004 drop impactor 1.043 kg steel sphere, 63.5 mm diameter, 2.0 m drop, 19.0 mm indentation
m_imp, R_imp, hdrop, d_ind = 1.043, 0.0635 / 2, 2.0, 0.019
E_drop = m_imp * 9.80665 * hdrop
V_cap = math.pi * d_ind ** 2 * (3 * R_imp - d_ind) / 3
Y_clay = E_drop / V_cap
S['CLAY-CALIBRATION'] = dict(label='DERIVED (impactor 1.043 kg, 63.5 mm, 2.0 m from NIJ 0101.06 and carried into ASTM E3004 - ASTM text not opened tonight, so impactor numbers are ASSUMED unchanged; 19.0 mm PUBLISHED in NIJ 0101.07 App. B)',
    drop_energy_J=r6(E_drop), cap_volume_m3=r6(V_cap), effective_clay_flow_pressure_Pa=r6(Y_clay))

# Relative BFD model: energy left after momentum sharing with cone + engaged backing, spread over deforming radius b.
# BFD ~ 2*E_clay/(Y*pi*b^2). Absolute value is NOT predictive; result is shown relative to a baseline ASSUMED to sit at 44.0 mm.
def bfd_rel(mp, V, ap, h1, rho1, h2, rho2, spread=1.0, absorb=0.0, ks=2.0):
    a = ap + 2 * h1
    b = (a + ks * h2) * spread
    Meff = mp + rho1 * h1 * math.pi * a * a + rho2 * h2 * math.pi * b * b
    E = 0.5 * mp * V * V * mp / Meff * (1 - absorb)
    return E / (b * b)
mp, V, ap = THREATS['RF1_M80']
base = dict(cer='B4C', h1=0.008, h2=0.012)
bref = bfd_rel(mp, V, ap, base['h1'], CER['B4C'], base['h2'], RHO_BACK)
grid = {}
for s in (1.0, 1.1, 1.2, 1.3, 1.5):
    for f in (0.0, 0.1, 0.2, 0.3, 0.4):
        grid['spread_x%.1f_absorb_%d%%' % (s, int(f * 100))] = round(44.0 * bfd_rel(mp, V, ap, base['h1'], CER['B4C'], base['h2'], RHO_BACK, s, f) / bref, 4)
thick = []
for h2mm in (6, 8, 10, 12, 14, 16, 20, 24, 30):
    v = 44.0 * bfd_rel(mp, V, ap, base['h1'], CER['B4C'], h2mm / 1e3, RHO_BACK) / bref
    thick.append(dict(backing_mm=h2mm, areal_density_kg_m2=round(base['h1'] * CER['B4C'] + h2mm / 1e3 * RHO_BACK, 4), rel_BFD_mm_if_baseline_44=round(v, 4)))
# target window: (1-absorb)/spread^2 factor needed for each target BFD (pure interlayer effect, mass-neutral approx)
tw = {}
for tgt in (40.0, 35.0, 30.0, 25.0, 20.0):
    need = tgt / 44.0
    tw['BFD_%dmm' % tgt] = dict(required_factor=round(need, 6),
        absorb_needed_if_no_spread=round(1 - need, 6), spread_needed_if_no_absorb=round(1 / math.sqrt(need), 6))
S['ARMOR-RELATIVE-BFD'] = dict(label='MODELED (momentum-sharing energy proxy, deforming radius b=(a+2*h2)*spread ASSUMED; baseline 8 mm B4C + 12 mm UHMWPE-class ASSUMED to sit exactly at 44.0 mm; interlayer spread and absorb fractions are SWEPT unknowns, not properties of the gel)',
    interlayer_grid_mm=grid, backing_thickness_sweep=thick, interlayer_target_windows=tw,
    reading='Shows which knob moves the dent, not what the dent will be. Spread enters squared, absorption enters linearly.')

# =====================================================================================
# 1B. RAD-HARD: graded-Z shielding + BA vs Cu spreader
# =====================================================================================
MU = {  # NIST XCOM / Hubbell-Seltzer mass attenuation mu/rho, cm^2/g (PUBLISHED, physics.nist.gov XrayMassCoef)
 'Al': {0.1: 0.1704, 0.5: 0.08445, 1.0: 0.06146, 2.0: 0.04324},
 'Cu': {0.1: 0.4584, 0.5: 0.08362, 1.0: 0.05901, 2.0: 0.04205},
 'Sn': {0.1: 1.676, 0.5: 0.09374, 1.0: 0.05800, 2.0: 0.04112},
 'Ta': {0.1: 4.302, 0.5: 0.1352, 1.0: 0.06567, 2.0: 0.04413},
 'W':  {0.1: 4.438, 0.5: 0.1378, 1.0: 0.06618, 2.0: 0.04433},
 'PE': {0.1: 0.1719, 0.5: 0.09947, 1.0: 0.07262, 2.0: 0.05064},
}
ZEFF = {'Al': 13, 'Cu': 29, 'Sn': 50, 'Ta': 73, 'W': 74, 'PE': 5.5}  # PE effective Z ASSUMED 5.5
DENS = {'Al': 2.70, 'Cu': 8.96, 'Sn': 7.265, 'Ta': 16.69, 'W': 19.25, 'PE': 0.94}  # g/cm3 handbook values (PUBLISHED handbook, not re-opened tonight)
def mu_at(m, E):
    Es = sorted(MU[m]); 
    if E <= Es[0]: return MU[m][Es[0]]
    if E >= Es[-1]: return MU[m][Es[-1]]
    for i in range(len(Es) - 1):
        if Es[i] <= E <= Es[i + 1]:
            x0, x1 = math.log(Es[i]), math.log(Es[i + 1]); y0, y1 = math.log(MU[m][Es[i]]), math.log(MU[m][Es[i + 1]])
            return math.exp(y0 + (y1 - y0) * (math.log(E) - x0) / (x1 - x0))
def kp_range(E):  # Katz-Penfold electron range, g/cm^2 (PUBLISHED empirical, roughly material independent)
    if E <= 2.5: return 0.412 * E ** (1.265 - 0.0954 * math.log(E))
    return 0.530 * E - 0.106
def brem_yield(Z, E): return 6e-4 * Z * E / (1 + 6e-4 * Z * E)  # radiation-yield approximation (PUBLISHED approx., Attix/Evans)
TOTAL_AD = 1.5  # g/cm^2 total stack, ASSUMED (about 5.6 mm Al equivalent)
STACKS = {
 'all_Al (baseline box)': [('Al', 1.0)],
 'all_PE': [('PE', 1.0)],
 'Ta_outside_then_Al': [('Ta', 0.4), ('Al', 0.6)],
 'graded_low_first: Al/PE outer, Ta mid, Cu inner': [('Al', 0.5), ('Ta', 0.35), ('Cu', 0.15)],
 'graded_W-Cu-Al-PE (high-Z outermost)': [('W', 0.35), ('Cu', 0.15), ('Al', 0.3), ('PE', 0.2)],
 'graded_PE-Al-W-Cu (low-Z outermost)': [('PE', 0.2), ('Al', 0.3), ('W', 0.35), ('Cu', 0.15)],
}
def stack_electron_brems(stack, E):
    # electron enters outer layer; stops after kp_range(E) g/cm^2; brems yield from layer(s) where energy is lost,
    # brems photons ASSUMED at E/3 effective, attenuated by everything downstream of their birth point.
    layers = [(m, f * TOTAL_AD) for m, f in stack]
    R = kp_range(E); depth = 0.0; leak_e = 0.0; photon_out = 0.0
    if R > TOTAL_AD:
        leak_e = 1.0  # electron passes (energy-fraction proxy kept simple)
    remaining = R; pos = 0.0
    for i, (m, ad) in enumerate(layers):
        if remaining <= 0: break
        used = min(ad, remaining)
        share = used / R
        Y = brem_yield(ZEFF[m], E) * share
        birth = pos + used / 2
        T = 1.0; cum = 0.0
        for (m2, ad2) in layers:
            lo, hi = cum, cum + ad2
            seg = max(0.0, hi - max(lo, birth))
            T *= math.exp(-mu_at(m2, E / 3) * seg)
            cum = hi
        photon_out += Y * T
        remaining -= used; pos += ad
    return leak_e, photon_out
def stack_photon(stack, E):
    return math.exp(-sum(mu_at(m, E) * f * TOTAL_AD for m, f in stack))
rad = {}
for sname, st in STACKS.items:
    mass_mm = sum(f * TOTAL_AD / DENS[m] * 10 for m, f in st)
    row = dict(total_thickness_mm=round(mass_mm, 4), photon_transmission={}, electron={})
    for E in (0.1, 0.5, 1.0, 2.0):
        row['photon_transmission'][str(E) + 'MeV'] = r6(stack_photon(st, E))
    for E in (1.0, 2.0, 3.0, 4.0):
        le, ph = stack_electron_brems(st, E)
        row['electron'][str(E) + 'MeV'] = dict(electron_passes=bool(le), brems_energy_fraction_out=r6(ph))
    rad[sname] = row
S['RAD-GRADED-Z'] = dict(label='MODELED (narrow-beam attenuation, no buildup -> optimistic for photons; Katz-Penfold range PUBLISHED; brems yield approximation PUBLISHED; E/3 brems energy and stack fractions ASSUMED; total areal density 1.5 g/cm2 ASSUMED; no protons, no orbit spectrum)',
    mu_rho_cm2_g_PUBLISHED_NIST=MU, katz_penfold_range_g_cm2={str(E): r6(kp_range(E)) for E in (0.5, 1, 2, 3, 4, 5)}, stacks=rad,
    gaps='Real TID needs an orbit electron/proton spectrum (AE9/AP9) through SHIELDOSE-2 or Geant4 sector analysis. Shielding barely moves heavy-ion LET; RTG4-class LET>103 immunity must be intrinsic to the part.')
# RTG4 target: required dose reduction factor for ASSUMED unshielded mission doses with ASSUMED design margin 2
rdm = {}
for D0 in (30, 100, 300, 1000, 3000):
    rdm['mission_%dkrad_behind_thin_skin' % D0] = dict(required_attenuation_to_stay_at_50krad_with_margin2=r6(D0 / 50.0), bar_krad=100)
S['RTG4-MARGIN'] = dict(label='DERIVED (PUBLISHED RTG4 TID >100 krad; mission doses and margin 2 ASSUMED)', cases=rdm)

# BA vs Cu vs Al spreader: Lee-Song-Au (1995) closed-form spreading resistance, circular source on circular plate
def r_spread(k, a, b, t, h):
    eps = a / b; tau = t / b; Bi = h * b / k
    lam = math.pi + 1 / (math.sqrt(math.pi) * eps)
    phi = (math.tanh(lam * tau) + lam / Bi) / (1 + lam / Bi * math.tanh(lam * tau))
    psi = eps * tau / math.sqrt(math.pi) + (1 - eps) * phi / math.sqrt(math.pi)
    return psi / (k * a * math.sqrt(math.pi))
def r_total(k, a, b, t, h, Rb1, Rb2):
    # Rb1: die-attach bond (on source area), Rb2: spreader-to-sink bond (on plate area); Lee et al. psi already holds the 1D plate term (eps*tau/sqrt(pi)); sink film added once
    return Rb1 / (math.pi * a * a) + r_spread(k, a, b, t, h) + Rb2 / (math.pi * b * b) + 1 / (h * math.pi * b * b)
KSP = {'Al_237': 237.0, 'Cu_401': 401.0, 'BAs_900': 900.0, 'BAs_1300': 1300.0, 'cBN_1600': 1600.0, 'diamond_2200': 2200.0}
RHO_SP = {'Al_237': 2700, 'Cu_401': 8960, 'BAs_900': 5220, 'BAs_1300': 5220, 'cBN_1600': 3450, 'diamond_2200': 3515}  # kg/m3 (BAs 5.22 PUBLISHED Wikipedia; cBN 3.45 and diamond 3.515 handbook)
a_die = math.sqrt(1e-4 / math.pi); b_pl = 0.020; h_sink = 5000.0  # 1 cm2 die, 40 mm plate, cold-plate film coefficient ASSUMED
spr = {}
for Q in (25.0, 100.0):
    for Rb in (1e-7, 1e-6, 1e-5):
        key = 'Q%dW_Rbond%.0e' % (Q, Rb); spr[key] = {}
        for name, k in KSP.items:
            for t in (0.001, 0.002, 0.003):
                R = r_total(k, a_die, b_pl, t, h_sink, Rb, Rb)
                spr[key]['%s_t%dmm' % (name, int(t * 1e3))] = dict(R_total_K_W=r6(R), dT_junction_K=r6(Q * R),
                     spreader_mass_g=r6(RHO_SP[name] * math.pi * b_pl ** 2 * t * 1e3))
# equal-dT thickness: thinnest BAs/diamond plate matching a 3 mm Cu plate
eq = {}
for Rb in (1e-7, 1e-6, 1e-5):
    target = r_total(401, a_die, b_pl, 0.003, h_sink, Rb, Rb)
    eq['Rbond_%.0e' % Rb] = {}
    for name, k in KSP.items:
        found = None
        for t_um in range(100, 6001, 10):
            if r_total(k, a_die, b_pl, t_um * 1e-6, h_sink, Rb, Rb) <= target:
                found = t_um; break
        eq['Rbond_%.0e' % Rb][name] = dict(thinnest_mm_matching_3mm_Cu=(found / 1000 if found else None),
              mass_g=(r6(RHO_SP[name] * math.pi * b_pl ** 2 * found * 1e-6 * 1e3) if found else None))
S['RAD-BOX-THERMAL'] = dict(label='MODELED (Lee, Song, Au 1995 spreading-resistance closed form; PUBLISHED k and densities; die size, plate size, h=5000 W/m2K, bond resistances ASSUMED)',
    cases=spr, equal_dT_vs_3mm_copper=eq,
    gap='Published BAs single crystals are about 4 x 2 x 1 mm; a 40 mm plate is a manufacturing target, not a published part.')

# =====================================================================================
# 1C. PASSIVE CRAFT SIGNATURE + EM SKIN DEPTH (defensive envelope only)
# =====================================================================================
SIG = 5.670374419e-8  # Stefan-Boltzmann (CODATA exact-derived, PUBLISHED)
h_pl, c_l, kB = 6.62607015e-34, 2.99792458e8, 1.380649e-23
def band_frac(T, l1, l2, n=2000):
    ls = np.linspace(l1, l2, n)
    B = 2 * h_pl * c_l ** 2 / ls ** 5 / (np.exp(h_pl * c_l / (ls * kB * T)) - 1)
    return float(np.trapezoid(B, ls) * math.pi / (SIG * T ** 4))
ir = {}
Tb = 288.15  # background ASSUMED (15 C)
for T in (288.15, 300.0, 310.0, 320.0, 340.0, 373.15):
    for e in (0.95, 0.5, 0.2, 0.1):
        tot = e * SIG * T ** 4
        lw = tot * band_frac(T, 8e-6, 12e-6)
        bg = 0.95 * SIG * Tb ** 4 * band_frac(Tb, 8e-6, 12e-6)
        ir['T%.2fK_eps%.2f' % (T, e)] = dict(total_W_m2=r6(tot), LWIR_8_12um_W_m2=r6(lw), LWIR_contrast_vs_bg_eps095_W_m2=r6(lw - bg))
S['IR-SIGNATURE'] = dict(label='MODELED (Stefan-Boltzmann and Planck band integral, PUBLISHED constants; skin temperatures, emissivities and 288.15 K background ASSUMED; reflected sky and sun ignored, which a low-emissivity skin does NOT escape in reality)', cases=ir)
MU0 = 4e-7 * math.pi
METALS = {'Cu': (1.68e-8, 1.0), 'Al': (2.82e-8, 1.0), 'steel_ASSUMED_rho1e-7_mur100': (1.0e-7, 100.0), 'Galinstan_coat': (1 / 3.46e6, 1.0)}
em = {}
for name, (rho, mur) in METALS.items:
    em[name] = {}
    for f in (1e6, 1e8, 1e9, 1e10, 3.5e10, 9.4e10):
        d = math.sqrt(2 * rho / (2 * math.pi * f * MU0 * mur))
        sig_r = (1 / rho) / 5.8e7
        Rl = 168 - 10 * math.log10(mur * f / sig_r)
        em[name]['%gHz' % f] = dict(skin_depth_um=r6(d * 1e6), absorption_dB_per_0p1mm=r6(8.686 * 1e-4 / d), farfield_reflection_dB=r6(Rl))
S['EM-SKIN-DEPTH'] = dict(label='DERIVED (skin depth sqrt(2rho/(omega mu)); Schelkunoff absorption 8.686 t/delta and far-field reflection 168-10log10(mur f/sigma_r); PUBLISHED resistivities; steel rho and mur ASSUMED)', cases=em,
    gaps='Seams, apertures, cable penetrations and coatings set real shielding effectiveness; ship radar cross-section, sonar and MIL-STD-461/464 limits need datasheets and range tests.')

# =====================================================================================
# 2. MEDIA AND MATERIALS TARGET WINDOWS (the recipes = swept unknowns only)
# =====================================================================================
# 2a. spreader k vs bond-line resistance
a_hot = math.sqrt(1e-6 / math.pi)  # 1 mm2 hot spot ASSUMED
kgrid = [401, 500, 600, 700, 800, 900, 1000, 1100, 1300, 1600, 2000, 2200, 3000]
bond = {}
for label_src, a_s in (('die_1cm2', a_die), ('hotspot_1mm2', a_hot)):
    bond[label_src] = {}
    for Rb in (1e-7, 3e-7, 1e-6, 3e-6, 1e-5):
        rows = []
        for k in kgrid:
            Rsp = r_spread(k, a_s, b_pl, 0.002, h_sink); Rbd = Rb / (math.pi * a_s * a_s)
            rows.append(dict(k=k, R_spread_K_W=r6(Rsp), R_bond_K_W=r6(Rbd), R_sum=r6(Rsp + Rbd)))
        cross = None
        for k in range(100, 20001, 10):
            if r_spread(k, a_s, b_pl, 0.002, h_sink) <= Rb / (math.pi * a_s * a_s):
                cross = k; break
        cu = rows[0]['R_sum']; ba = [r for r in rows if r['k'] == 1300][0]['R_sum']; di = [r for r in rows if r['k'] == 2200][0]['R_sum']
        bond[label_src]['Rbond_%.0e' % Rb] = dict(rows=rows, k_where_bond_equals_spreading=cross,
            gain_Cu_to_BAs1300_pct=round(100 * (1 - ba / cu), 4), gain_Cu_to_diamond2200_pct=round(100 * (1 - di / cu), 4))
S['SPREADER-K-VS-BOND'] = dict(label='MODELED (Lee-Song-Au spreading resistance, 2 mm plate, 40 mm plate dia, h 5000 W/m2K, bond-line resistances swept 1e-7 to 1e-5 m2K/W ASSUMED class range)', cases=bond)

# 2b. pumped loop
FL = {  # rho kg/m3, mu Pa s, k W/mK, cp J/kgK
 'water_25C': (997.0, 8.9e-4, 0.6065, 4182.0),
 'Galinstan_cp_ASSUMED_296': (6440.0, 0.0024, 16.5, 296.0),
 'NaK77_mu_ASSUMED_1.3cP': (866.0, 1.3e-3, 22.4, 982.0),
}
def loop(rho, mu, k, cp, Q=1000.0, dTf=10.0, d=0.004, L=1.0, eta=0.5):
    md = Q / (cp * dTf); Vd = md / rho; A = math.pi * d * d / 4; v = Vd / A
    Re = rho * v * d / mu; Pr = mu * cp / k; Pe = Re * Pr
    f = 64 / Re if Re < 2300 else 0.316 * Re ** -0.25
    dP = f * L / d * rho * v * v / 2; Pp = dP * Vd / eta
    if Pr < 0.1:
        Nu = 7 + 0.025 * Pe ** 0.8 if Re >= 2300 else 4.364
    else:
        Nu = 0.023 * Re ** 0.8 * Pr ** 0.4 if Re >= 10000 else (4.364 if Re < 2300 else 0.012 * (Re ** 0.87 - 280) * Pr ** 0.4)
    hc = Nu * k / d; dTw = Q / (hc * math.pi * d * L)
    return dict(mdot_kg_s=r6(md), vol_flow_L_min=r6(Vd * 6e4), velocity_m_s=r6(v), Re=r6(Re), Pr=r6(Pr), Nu=r6(Nu), h_W_m2K=r6(hc),
                wall_film_dT_K=r6(dTw), pressure_drop_Pa=r6(dP), pump_power_W=r6(Pp), rho_cp_J_m3K=r6(rho * cp))
lp = {n: loop(*p) for n, p in FL.items}
tw_loop = []
for k in (0.6, 2, 5, 10, 16.5, 22.4, 30):
    for rcp in (1.5e6, 2.0e6, 3.0e6, 4.17e6, 5e6):
        rho = 2000.0; cp = rcp / rho
        res = loop(rho, 1.0e-3, k, cp)
        tw_loop.append(dict(k=k, rho_cp=rcp, wall_film_dT_K=res['wall_film_dT_K'], pump_power_W=res['pump_power_W']))
S['COOLANT-LOOP'] = dict(label='MODELED (1 kW, 10 K fluid rise, 4 mm x 1 m tube, pump eff 0.5 ASSUMED; Dittus-Boelter / Gnielinski-type / laminar 4.364 for ordinary fluids, Lyon Nu=7+0.025Pe^0.8 for liquid metals, PUBLISHED correlations; generic fluid sweep with rho 2000 and mu 1 mPa s ASSUMED)', published_fluids=lp, generic_sweep=tw_loop)
store = []
E_store = 3.6e6  # 1 kWh ASSUMED
for L in (150, 200, 250, 300, 350, 400, 450, 500):
    m = E_store / (L * 1e3 + 2000.0 * 10.0)
    kmin = 1500.0 * L * 1e3 * 0.005 ** 2 / (2 * 10.0 * 3600.0)
    kmin15 = 1500.0 * L * 1e3 * 0.005 ** 2 / (2 * 10.0 * 900.0)
    store.append(dict(latent_kJ_kg=L, mass_kg_per_kWh=r6(m), volume_L_at_1500kg_m3=r6(m / 1500 * 1e3),
                      k_min_W_mK_1h_discharge_5mm_layer=r6(kmin), k_min_15min=r6(kmin15)))
S['THERMAL-STORE'] = dict(label='MODELED (1 kWh, sensible cp 2000 J/kgK over 10 K, density 1500, 5 mm melt layer, 10 K drive ASSUMED; quasi-steady Stefan melt time rho L x^2/(2 k dT))', rows=store, bar_PUBLISHED='salt hydrate 200-350 kJ/kg, k 0.5-1.2 W/mK')

# 2c. conductors
COND = {'Ag': (1.59e-8, 10490), 'Cu': (1.68e-8, 8960), 'Al': (2.82e-8, 2700), 'Au': (2.44e-8, 19300)}
cu_prod = 1.68e-8 * 8960
cond = {n: dict(rho_e=r, density=dd, mass_for_equal_resistance_vs_Cu=round(r * dd / cu_prod, 6), loss_at_equal_size_vs_Cu=round(r / 1.68e-8, 6)) for n, (r, dd) in COND.items}
sweep = []
for pct in (1, 2, 5, 10, 20, 30):
    rho = 1.68e-8 * (1 - pct / 100)
    I, A, Lm = 100.0, 25e-6, 1.0
    sweep.append(dict(resistivity_improvement_pct=pct, rho_e=r6(rho), I2R_W_per_m_100A_25mm2=r6(I * I * rho * Lm / A),
                      Cu_I2R=r6(I * I * 1.68e-8 / A), max_density_kg_m3_to_beat_Cu_mass_at_equal_R=r6(cu_prod / rho)))
S['CONDUCTORS'] = dict(label='DERIVED (PUBLISHED resistivities; densities handbook Ag 10.49, Cu 8.96, Al 2.70, Au 19.3 g/cm3; 100 A, 25 mm2 ASSUMED)', metals=cond, target_sweep=sweep)

# 2d. superconductor cryo cliff
Th = 300.0
cry = []
for T in (4.2, 10, 20, 39, 65, 77, 92, 95, 133, 151, 200, 250, 295):
    carnot = (Th - T) / T
    row = dict(T_K=T, carnot_W_in_per_W_lifted=r6(carnot))
    for fc in (0.05, 0.15, 0.30):
        row['W_in_per_W_at_%d%%_carnot' % int(fc * 100)] = r6(carnot / fc)
    cry.append(row)
S['CRYO-CLIFF'] = dict(label='DERIVED (Carnot (Th-T)/T with Th 300 K ASSUMED; fraction-of-Carnot 5/15/30% ASSUMED, typical cryocooler class span; temperatures are operating points; real operation sits below Tc for useful current density)', rows=cry)

# 2e. semiconductors: BFOM target windows
SEMI = {  # Eg PUBLISHED; eps_r and mobility ASSUMED commonly cited values (vary by source)
 'Si': (1.12, 11.7, 1400), '4H-SiC': (3.23, 9.7, 900), 'GaN': (3.4, 9.0, 1250), 'diamond': (5.47, 5.7, 2000), 'cBN': (6.2, 7.1, 500)}
Ec_si = 0.3e6  # V/cm Si critical field ASSUMED commonly cited
def Ec_of(Eg): return Ec_si * (Eg / 1.12) ** 2  # Ec ~ Eg^2 scaling (PUBLISHED trend, Tsao et al. 2018)
sem = {}
bfom_si = 0.25 * 11.7 * 1400 * Ec_of(1.12) ** 3
for n, (Eg, er, mu) in SEMI.items:
    b = 0.25 * er * mu * Ec_of(Eg) ** 3
    # intrinsic-limit temperature where ni reaches 1e15 cm^-3, using Si-like Nc*Nv scaling (rough DERIVED)
    Tlim = None
    for T in range(300, 3001, 5):
        ni = 2.8e19 * 1.04e19
        ni = math.sqrt(ni * (T / 300) ** 3) * math.exp(-Eg * 1.602176634e-19 / (2 * kB * T))
        if ni >= 1e15: Tlim = T; break
    sem[n] = dict(Eg_eV=Eg, eps_r=er, mobility=mu, Ec_scaled_MV_cm=r6(Ec_of(Eg) / 1e6), BFOM_rel_Si=r6(b / bfom_si), intrinsic_1e15_temp_K=Tlim)
targets = {}
for tier in ('4H-SiC', 'GaN', 'diamond'):
    bt = sem[tier]['BFOM_rel_Si']
    targets['beat_' + tier] = {('Eg_%.1f' % Eg): r6(bt * bfom_si / (0.25 * 8.0 * Ec_of(Eg) ** 3)) for Eg in (3.0, 3.5, 4.0, 4.5, 5.0, 5.5, 6.0, 6.5)}
S['SEMI-BFOM'] = dict(label='MODELED (BFOM = 1/4 eps mu Ec^3, PUBLISHED form (Baliga; Tsao et al. 2018); Ec ~ Eg^2 trend anchored at Si 0.3 MV/cm ASSUMED; mobilities and eps_r ASSUMED commonly cited; intrinsic-limit temperature uses Si effective densities ASSUMED)',
    materials=sem, min_mobility_cm2_Vs_to_match_tier_at_eps_r_8=targets)

# =====================================================================================
# 3. SYLDRUN CORRELATED-FAILURE MODEL (beta-factor / common-shock, plus Gaussian copula check)
# =====================================================================================
COV = {
 'C1': [0.5, 0.5, 0.5, 0.5, 0.5, 1, 0.5, 0.5, 0], 'C2': [0.5, 0, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
 'C3': [0.5, 0.5, 0, 0.5, 0.5, 0.5, 0, 0, 0.5], 'C4': [0.5, 1, 0.5, 0.5, 0, 0.5, 0.5, 0.5, 0.5],
 'C5': [0.5, 0.5, 1, 0.5, 0, 1, 1, 0.5, 0.5]}  # same ASSUMED weights as PRIVATE-DEEP-DEC10
rhos = [0.0, 0.1, 0.2, 0.3, 0.5, 0.7, 0.9]
corr = {}
from scipy.stats import norm
rng = np.random.default_rng(41)
Z0 = rng.standard_normal(200000); Zi = rng.standard_normal((200000, 14))
for cls, w in COV.items:
    q = [1 - 0.5 * x for x in w if x > 0]
    corr[cls] = {}
    for extra in (0, 3, 5):
        qq = q + [0.5] * extra  # extra layers: full coverage, detect 0.5 ASSUMED
        row = {}
        for rho in rhos:
            beta = rho * min(qq) + (1 - rho) * float(np.prod(qq))
            # Gaussian copula with equicorrelation rho: layer misses if latent < norm.ppf(q)
            th = norm.ppf(qq)
            lat = math.sqrt(rho) * Z0[:, None] + math.sqrt(1 - rho) * Zi[:, :len(qq)]
            mc = float(np.mean(np.all(lat < th, axis=1)))
            row['rho_%.1f' % rho] = dict(beta_factor_residual=r6(beta), copula_residual=r6(mc))
        corr[cls]['extra_%d' % extra] = row
    # value of independence: residual with 5 extra layers at rho 0 vs 0.5
S['SYL-CORRELATED'] = dict(label='MODELED (common-shock beta-factor model from reliability engineering and Gaussian-copula Monte Carlo, 200000 draws, seed 41; coverage weights from PRIVATE-DEEP-DEC10 ASSUMED; detect chance 0.5 ASSUMED; extra layers full-coverage 0.5 ASSUMED; pointer only, not a catch rate)', classes=corr)

S['_published_armor'] = PUB_ARMOR
S['_open_checks'] = dict(
 NIJ_44mm='VERIFIED in primary NIJ 0101.07 PDF sec 6.1.3.1 (44.0 mm with 44.0-50.0 statistical band; >50.0 mm fails). Cover dated October 2023; Addendum 1 November 12, 2024.',
 IBM_insider='VERIFIED in primary IBM Cost of a Data Breach Report 2025 PDF: malicious insider USD 4.92 million (key findings and Figure 9); third-party vendor and supply chain compromise USD 4.91 million; one body sentence prints "malicious insider threats (USD 4.91 million)", an internal typo in the report.')
S['_rules'] = dict(over_unity_found=False, weapon_numbers=0, blast_numbers=0, nuclear_yield_numbers=0, claim_text=False,
                   his_unbuilt_recipe_properties_invented=0, threat_data_used='only published NIJ test-threat mass and reference velocity, for protective sizing')
json.dump(S, open(OUT, 'w'), indent=1)
print('written', OUT, os.path.getsize(OUT))
