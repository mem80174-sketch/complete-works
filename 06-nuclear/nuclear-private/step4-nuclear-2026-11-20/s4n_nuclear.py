#!/usr/bin/env python3
"""NUCLEAR, PRIVATE AND SEPARATE (project  'and the nuclear ... using step4s everything loops'; inventions-master #43 'nuclear reactors (fusion/fission) as heat or power, kept separate'  / ; N1 / N2 / N3 options; idea class nuclear #0441 = a link to a GovNuclear post, no idea text).
SCOPE (hard limits): public, first-order, conceptual: heat transfer, power conversion, cooling, materials and shielding mass / efficiency trades for a GENERIC heat source. NO reactor core, fuel, enrichment, device or weapons-relevant detail. No fusion plasma / fuel physics. Site-level and balance-of-plant only.
Anything that touches export-controlled or government-sensitive ground is FLAGGED for the lawyer, not modelled (see EXPORT-FLAGS in the report). Nuclear numbers NEVER go into the non-nuclear results or catalogs. This folder is mode 700 / files 600.
Models (worst / middle / best on every one; exhaustive search of the enablers x design knobs, plateau loop, tests):
 N1  site steam extraction -> absorption cooling (net MWe-equivalent)                N2  ice / pykrete / chilled-water store for a flat-running site (MWh-e saved, per volume)
 N3  fibre sensing with hold-until-change (non-safety, advisory)                      N4  heat-to-power cycle choice vs hot-side temperature, with the materials / channels / radiator film (net efficiency, kg per kWe of heat-exchange + radiator)
 N5  shielding mass trade (generic gamma + fast / thermal neutron attenuation, handbook values)   N6  plasma-facing-class wall heat-flux margin with the spreaders / channels (public ITER-class numbers only)
The enablers (from step 4, applied here as knobs): materials / coated tree-vein channels (), staged canal-and-lock levels (), heat to power / heat as light (), pulsing + conduit pumps (), prism / optical sensing links (), Syldrun control, pykrete (PPA-2), the radiative film (#9), the pastes / spreaders (#13, #30, #35).
All numbers are assumptions (A) until measured. No perpetual motion: every recovered joule comes from heat that was already being rejected and sits below Carnot (asserted in the tests)."""
import os, sys, json, math, itertools
W = os.path.dirname(os.path.abspath(__file__)); CS = ("worst", "mid", "best"); I = {c: i for i, c in enumerate(CS)}
S4 = "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20"
def sv_cooling(cs):
    """non-nuclear step-4 numbers pulled IN (one-way): pump saving of coated channels + pulsing on a cooling loop"""
    d = json.load(open(S4 + "/ck/stack_opt.json"))["cooling"][cs]; return d
PUMP_SAVE = dict(worst=0.05, mid=0.30, best=0.55)       # share of loop pumping power saved by coated channels + pulsing + conduit (A, consistent with step 4 coated-channel / pulsed-flow results)
LEVEL = [0]
def G(pts):
    p = sorted(pts)
    for _ in range(LEVEL[0]): p = sorted(set(p + [(a + b) / 2 for a, b in zip(p, p[1:])]))
    return tuple(p)
def subsets(names):
    for m in range(1 << len(names)): yield tuple(n for j, n in enumerate(names) if m >> j & 1)
# ======================================================= N1
CHILL = {"single-effect": (353.15, 373.15, 0.72), "double-effect": (393.15, 423.15, 1.25), "triple-effect (public concept)": (443.15, 473.15, 1.65)}
N1_EN = {"materials + coated tree / vein channels": (0.80, 0.65, 0.50), "staged canal-and-lock levels": (1.01, 1.03, 1.05), "heat to power on the reject heat": (0.02, 0.04, 0.06), "pulsing + conduit pumps": None, "Syldrun / sensing control": (1.005, 1.01, 1.02)}
def n1(cs, MWt, f, Te, ch, Tc, en):
    i = I[cs]; eta2 = (0.45, 0.55, 0.65)[i]; cop_el = (4.0, 5.0, 6.0)[i] * (1 - 0.025 * (Tc - 35)); dT = (12.0, 8.0, 5.0)[i]
    if "materials + coated tree / vein channels" in en: dT *= N1_EN["materials + coated tree / vein channels"][i]
    Tx = Te + 273.15; Teff = Tx - dT; T0 = Tc + 273.15 + 5.0
    lo, hi, cmax = CHILL[ch]
    cop = 0.0 if Teff < lo else cmax * min(1.0, 0.55 + 0.45 * (Teff - lo) / (hi - lo)) * (1 - 0.015 * max(0.0, Tc - 30))
    if "staged canal-and-lock levels" in en: cop *= N1_EN["staged canal-and-lock levels"][i]
    if "Syldrun / sensing control" in en: cop *= N1_EN["Syldrun / sensing control"][i]
    Q = f * MWt; cool = Q * cop; W_lost = Q * eta2 * (1 - T0 / Tx)
    pump_el = 0.02 * cool * (1 - (PUMP_SAVE[cs] if "pulsing + conduit pumps" in en else 0.0)); pump_base = 0.02 * cool
    reject = Q + cool; W_rec = reject * N1_EN["heat to power on the reject heat"][i] * (1 - T0 / (T0 + 30)) * 3 if "heat to power on the reject heat" in en else 0.0   # below Carnot of a 30 K lift (x3 -> still < carnot, asserted)
    W_carnot_cap = reject * (1 - T0 / (T0 + 30.0))
    net = cool / cop_el - W_lost - pump_el + W_rec
    return dict(net_MWe_equiv=net, cooling_MWth=cool, cop_abs=cop, W_lost_MWe=W_lost, W_rec_MWe=W_rec, W_rec_cap_MWe=W_carnot_cap, pump_MWe=pump_el, pump_base=pump_base, Q_ext=Q)
def run_n1:
    out = {}; en_names = list(N1_EN)
    for cs in CS:
        rows = []
        for MWt, f, Te, ch, Tc in itertools.product((10, 20, 30), (0.1, 0.2), G((80, 90, 100, 120, 150, 180, 200)), CHILL, G((25, 30, 35, 40))):
            for en in subsets(en_names):
                r = n1(cs, MWt, f, Te, ch, Tc, en); rows.append((r["net_MWe_equiv"], (MWt, f, Te, ch, Tc), en, r))
        base_cfg = (10, 0.1, 90, "single-effect", 35); base = n1(cs, *base_cfg,)
        # the N1 baseline from the earlier race was MWt=10, T_extract=90, single, T_cond=35. Plain-public best = best with NO enablers at any scale; scale-limited best at 20 MWt (tested edge)
        pub = max((x for x in rows if not x[2]), key=lambda x: x[0]); allb = max(rows, key=lambda x: x[0])
        pub20 = max((x for x in rows if not x[2] and x[1][0] <= 20), key=lambda x: x[0]); all20 = max((x for x in rows if x[1][0] <= 20), key=lambda x: x[0])
        ens_only = {}
        for n in en_names:
            ens_only[n] = max((x for x in rows if x[2] == (n,)), key=lambda x: x[0])[0]
        out[cs] = dict(baseline=dict(cfg=base_cfg, **base), public_best_no_enablers=dict(cfg=pub[1], **pub[3]), best_with_enablers=dict(cfg=allb[1], enablers=list(allb[2]), **allb[3]), public_best_20MWt=dict(cfg=pub20[1], **pub20[3]), best_with_enablers_20MWt=dict(cfg=all20[1], enablers=list(all20[2]), **all20[3]),
                       gain_enablers_over_public_pct=100 * (allb[0] / pub[0] - 1) if pub[0] > 0 else None, gain_over_baseline_x=(allb[0] / base["net_MWe_equiv"] if base["net_MWe_equiv"] > 0 else None), per_enabler_alone_net=ens_only, n_evaluated=len(rows))
    return out
# ======================================================= N2
STORE = {"ice (latent 333 kJ/kg)": (0.92, 333e3, 1.00, 0.80), "pykrete (the: ice + cellulose, slower melt, structural)": (1.00, 333e3 * 0.86, 0.60, 0.80), "chilled water (sensible only)": (1.0, 0.0, 1.00, 1.00), "paraffin-class PCM (public)": (0.85, 200e3, 0.7, 0.92)}
N2_EN = {"the materials / vacuum covers (low heat gain, warm evaporator)": None, "staged levels": None, "Syldrun charging control": None, "pulsing + conduit pumps": None}
def n2(cs, store, hours, dTs, en):
    i = I[cs]; Ppk = 10.0; rho, lat, gain_f, copf = STORE[store]
    cop_day = (3.5, 4.5, 5.5)[i]; cop_night = cop_day * (1.15, 1.25, 1.35)[i]
    gain = (0.03, 0.02, 0.01)[i] * gain_f                      # fractional heat gain per day of stored energy
    if "the materials / vacuum covers (low heat gain, warm evaporator)" in en: gain *= (0.8, 0.6, 0.4)[i]; copf2 = copf * (1.0 + (0.01, 0.03, 0.05)[i]) 
    else: copf2 = copf
    copf2 = min(copf2, 1.0) if lat > 0 else copf2
    if "staged levels" in en: copf2 *= (1.0, 1.01, 1.02)[i]
    if "Syldrun charging control" in en: cop_night *= (1.0, 1.01, 1.02)[i]
    E_th = Ppk * hours                                            # MWh thermal
    kwh_m3 = (rho * lat / 3.6e6 * 1000 + 1.16 * dTs) * 1.0 if lat > 0 else 1.16 * dTs   # kWh_th per m3: latent + sensible
    vol = E_th * 1000 / kwh_m3
    E_el = E_th * (1 / cop_day - (1 + gain) / (cop_night * copf2)) - (0.01 * E_th / cop_night if "pulsing + conduit pumps" not in en else 0.002 * E_th / cop_night)
    return dict(MWh_e_saved_per_day=E_el, volume_m3=vol, stored_MWh_th=E_th, saved_per_1000m3=E_el / vol * 1000)
def run_n2:
    out = {}; en_names = list(N2_EN)
    for cs in CS:
        rows = []
        for store, hours, dTs in itertools.product(STORE, G((4, 6, 8, 12)), G((4, 8, 12, 15))):
            for en in subsets(en_names):
                r = n2(cs, store, hours, dTs, en); rows.append((r["saved_per_1000m3"], (store, hours, dTs), en, r))
        base = n2(cs, "ice (latent 333 kJ/kg)", 6, 8,); pubb = max((x for x in rows if not x[2] and "the" not in x[1][0]), key=lambda x: x[0]); allb = max(rows, key=lambda x: x[0])
        ba_abs = max(rows, key=lambda x: x[3]["MWh_e_saved_per_day"])
        out[cs] = dict(baseline=base, public_best=dict(cfg=pubb[1], **pubb[3]), best_with_his=dict(cfg=allb[1], enablers=list(allb[2]), **allb[3]), best_absolute_saving=dict(cfg=ba_abs[1], enablers=list(ba_abs[2]), **ba_abs[3]), gain_pct_over_public=100 * (allb[0] / pubb[0] - 1) if pubb[0] > 0 else None, gain_pct_over_baseline=100 * (allb[0] / base["saved_per_1000m3"] - 1) if base["saved_per_1000m3"] > 0 else None, n_evaluated=len(rows))
    return out
# ======================================================= N3
def n3(cs, N, hold, hz, drop, en):
    i = I[cs]; V = (2.0, 4.0, 6.0)[i]                                  # $M per year of avoided trouble if everything were seen (A)
    n0 = 2500.0 * (hz / (hz + 10.0)) ** 0.3; q = 1 - math.exp(-N / n0) ; q *= (1 - drop / 100.0 * (0.5))
    cpt = (60.0, 40.0, 25.0)[i] * (0.9 if "prism / optical link" in en else 1.0)                       # $ per point per year
    dat = N * hz * (hold / 100.0) * 8760 * 3600 * 100 / 1e9 * 1e-6 * (0.3 if "pulsed / change-only" in en else 1.0) * 50                       # $M/yr data + energy (A)
    return dict(net_M_per_year=V * q - N * cpt / 1e6 - dat, benefit=V * q, cost=N * cpt / 1e6 + dat)
def run_n3:
    out = {}; en_names = ["prism / optical link", "pulsed / change-only"]
    for cs in CS:
        rows = []
        for N, hold, hz, drop in itertools.product(G((1000, 3000, 10000, 30000)), G((1, 5, 10)), G((5, 20, 100)), (0, 3)):
            for en in subsets(en_names):
                r = n3(cs, N, hold, hz, drop, en); rows.append((r["net_M_per_year"], (N, hold, hz, drop), en, r))
        base = n3(cs, 10000, 5, 100, 2,); pub = max((x for x in rows if not x[2]), key=lambda x: x[0]); allb = max(rows, key=lambda x: x[0])
        out[cs] = dict(baseline=base, public_best=dict(cfg=pub[1], **pub[3]), best_with_his=dict(cfg=allb[1], enablers=list(allb[2]), **allb[3]), gain_pct=100 * (allb[0] / pub[0] - 1) if pub[0] > 0 else None, n_evaluated=len(rows))
    return out
# ======================================================= N4
CYC = {"steam Rankine": (450.0, 873.0, 0.60), "organic Rankine (low grade)": (350.0, 520.0, 0.50), "supercritical CO2 Brayton (recuperated)": (600.0, 1100.0, 0.70), "helium / gas Brayton": (850.0, 1400.0, 0.62), "Stirling": (400.0, 1000.0, 0.55)}
N4_EN = {"the materials raise the hot-wall limit": (0.0, 30.0, 60.0), "coated channels cut heat-exchanger mass": (0.95, 0.80, 0.65), "the radiative film on the rejection radiator": None, "heat-to-power bottoming on the reject heat": (0.0, 0.03, 0.06), "staged levels (canal-and-lock) in the heat exchange": (1.0, 1.01, 1.02)}
def n4(cs, cyc, Th, Tr, en):
    i = I[cs]; lo, hi, e2 = CYC[cyc]; Thot_lim = hi + (N4_EN["the materials raise the hot-wall limit"][i] if "the materials raise the hot-wall limit" in en else 0.0)
    if Th > Thot_lim or Th < lo: return None
    car = 1 - Tr / Th
    if car <= 0.03: return None
    e2 = e2 * (0.9, 1.0, 1.05)[i] * (N4_EN["staged levels (canal-and-lock) in the heat exchange"][i] if "staged levels (canal-and-lock) in the heat exchange" in en else 1.0); e2 = min(e2, 0.80)
    eta = e2 * car; reject_frac = 1 - eta
    bot = N4_EN["heat-to-power bottoming on the reject heat"][i] if "heat-to-power bottoming on the reject heat" in en else 0.0
    eta_bot = bot * reject_frac * (1 - 300.0 / Tr) if Tr > 300 else 0.0
    eta_tot = eta + eta_bot * 1.0
    # radiator (space variant, generic): area per kWe = reject / (eps sigma Tr^4 (1 - (Ts/Tr)^4)), double-sided, fin efficiency 0.85
    eps = (0.80, 0.88, 0.93)[i] * (1.0 if "the radiative film on the rejection radiator" not in en else 1.0) if False else ((0.80, 0.88, 0.93)[i] if "the radiative film on the rejection radiator" not in en else (0.86, 0.92, 0.96)[i])
    Ts = 250.0; flux = 2 * 0.85 * eps * 5.670374e-8 * Tr ** 4 * (1 - (Ts / Tr) ** 4); rej = (1 - eta_tot) / eta_tot
    area = rej * 1000.0 / flux; rad_kg = area * 5.0                               # kg per kWe (areal mass 5 kg/m2 for radiator panel, A)
    hx_kg = (4.0 * (1 - eta_tot) / eta_tot ** 0.5) * (N4_EN["coated channels cut heat-exchanger mass"][i] if "coated channels cut heat-exchanger mass" in en else 1.0)   # kg per kWe of heat-exchange hardware (A)
    return dict(eta=eta_tot, eta_carnot=car, below_carnot=eta_tot <= car + 1e-12, radiator_m2_per_kWe=area, radiator_kg_per_kWe=rad_kg, hx_kg_per_kWe=hx_kg, specific_kg_per_kWe=rad_kg + hx_kg, Thot_limit_K=Thot_lim)
def run_n4:
    out = {}; en_names = list(N4_EN)
    for cs in CS:
        rows = []
        for cyc, Th, Tr in itertools.product(CYC, G((400, 500, 600, 700, 800, 900, 1000, 1100, 1200, 1300) + tuple(h + d for _, h, _ in CYC.values for d in (0.0, 30.0, 60.0))), G((320, 350, 400, 450, 500))):
            for en in subsets(en_names):
                r = n4(cs, cyc, Th, Tr, en)
                if r: rows.append((r["eta"], (cyc, Th, Tr), en, r))
        pub = max((x for x in rows if not x[2]), key=lambda x: x[0]); allb = max(rows, key=lambda x: x[0]); pubm = min((x for x in rows if not x[2] and x[3]["eta"] > 0.15), key=lambda x: x[3]["specific_kg_per_kWe"]); allm = min((x for x in rows if x[3]["eta"] > 0.15), key=lambda x: x[3]["specific_kg_per_kWe"])
        out[cs] = dict(public_best_eta=dict(cfg=pub[1], **pub[3]), his_best_eta=dict(cfg=allb[1], enablers=list(allb[2]), **allb[3]), public_lightest=dict(cfg=pubm[1], **pubm[3]), his_lightest=dict(cfg=allm[1], enablers=list(allm[2]), **allm[3]),
                       eta_gain_pts=100 * (allb[0] - pub[0]), mass_gain_pct=100 * (1 - allm[3]["specific_kg_per_kWe"] / pubm[3]["specific_kg_per_kWe"]), n_evaluated=len(rows),
                       flag="space-radiator variant of this is generic thermal engineering, but any space nuclear power system is under export / DOE control: NOT modelled further, flagged for counsel")
    return out
# ======================================================= N5 shielding (handbook values, first order)
MUG = {"lead": (11.35, 0.071), "tungsten": (19.3, 0.068), "steel": (7.87, 0.060), "concrete (ordinary)": (2.3, 0.064), "water / ice": (0.92, 0.071), "borated polyethylene": (1.0, 0.086), "the pykrete (ice + cellulose)": (1.0, 0.075), "the organic matrix + BN flakes (N1)": (1.4, 0.075), "boron carbide (public)": (2.5, 0.065), "the BAs piece": (5.22, 0.075)}
SIGR = {"lead": 0.118, "tungsten": 0.14, "steel": 0.17, "concrete (ordinary)": 0.089, "water / ice": 0.103, "borated polyethylene": 0.115, "the pykrete (ice + cellulose)": 0.105, "the organic matrix + BN flakes (N1)": 0.10, "boron carbide (public)": 0.07, "the BAs piece": 0.12}  # fast-neutron removal cross-section per cm
SIGTH = {"lead": 0.0004, "tungsten": 0.05, "steel": 0.02, "concrete (ordinary)": 0.012, "water / ice": 0.022, "borated polyethylene": 0.9, "the pykrete (ice + cellulose)": 0.022, "the organic matrix + BN flakes (N1)": 0.45, "boron carbide (public)": 5.0, "the BAs piece": 28.0}  # thermal neutron absorption per cm (handbook-order; BAs from natural boron)
FLAG = {"the BAs piece": "arsenic activates under neutrons (As-76, ~26 h gamma) and B-10 burns up: not a clean shield, flagged; no credit beyond thin absorber"}
def n5(cs, layers, DFg, DFn):
    i = I[cs]; sc = (0.85, 1.0, 1.1)[i]                                                      # buildup / streaming uncertainty on required thickness (A)
    # layers: list of (material, areal fraction of total thickness) => solve a common thickness t so all three attenuations reach DF: sum over layers of (mu rho) t_i etc
    def req(t):
        g = sum(MUG[m][1] * MUG[m][0] * f * t for m, f in layers); n = sum(SIGR[m] * f * t for m, f in layers); th = sum(SIGTH[m] * f * t for m, f in layers)
        return g, n, th
    lo, hi = 0.1, 400.0
    for _ in range(60):
        t = (lo + hi) / 2; g, n, th = req(t)
        ok = g >= math.log(DFg) * sc and n >= math.log(DFn) * sc and th >= math.log(DFn) * sc * 0.5       # thermal absorption need only half the attenuation (A)
        if ok: hi = t
        else: lo = t
    t = hi; mass = sum(MUG[m][0] * f * t * 10.0 for m, f in layers)                         # kg/m2 (g/cm3 * cm * 10)
    return dict(thickness_cm=t, areal_kg_m2=mass)
def run_n5:
    out = {}; mats = list(MUG); pub = [m for m in mats if not m.startswith("the")]
    for cs in CS:
        combos = []
        for a, b in itertools.combinations_with_replacement(mats, 2):
            for fa in ((1.0,) if a == b else (0.2, 0.35, 0.5, 0.65, 0.8)):
                lay = [(a, fa)] + ([(b, 1 - fa)] if a != b else [])
                for DFg, DFn in ((1e2, 1e2), (1e3, 1e3), (1e4, 1e3)):
                    r = n5(cs, lay, DFg, DFn); combos.append((r["areal_kg_m2"], DFg, DFn, lay, r))
        res = {}
        for DFg, DFn in ((1e2, 1e2), (1e3, 1e3), (1e4, 1e3)):
            sub = [x for x in combos if x[1] == DFg and x[2] == DFn]; bp = min((x for x in sub if all(m in pub for m, _ in x[3])), key=lambda x: x[0]); bh = min(sub, key=lambda x: x[0])
            usesBAs = any(m == "the BAs piece" for m, _ in bh[3]); bpt = min((x for x in sub if all(m in pub for m, _ in x[3])), key=lambda x: x[4]["thickness_cm"]); bht = min((x for x in sub if not any(m == "the BAs piece" for m, _ in x[3])), key=lambda x: x[4]["thickness_cm"])
            res[f"gamma DF {DFg:g} + neutron DF {DFn:g}"] = dict(public_best=dict(layers=bp[3], **bp[4]), best_with_his=dict(layers=bh[3], **bh[4]), his_saves_pct=100 * (1 - bh[0] / bp[0]), thinnest_public=dict(layers=bpt[3], **bpt[4]), thinnest_with_his_no_BAs=dict(layers=bht[3], **bht[4]), flag_BAs=FLAG["the BAs piece"] if usesBAs else None)
        # the-only materials that are hydrogenous (pykrete) as the light-weight neutron layer; honest best-the excluding BAs
        sub2 = [x for x in combos if x[1] == 1e3 and not any(m == "the BAs piece" for m, _ in x[3])]; bh2 = min(sub2, key=lambda x: x[0])
        out[cs] = dict(results=res, best_his_without_BAs_DF1e3=dict(layers=bh2[3], **bh2[4]), n_evaluated=len(combos))
    return out
# ======================================================= N6 plasma-facing-class wall heat flux margin (public ITER-class monoblock numbers)
def n6(cs, t_w, t_sp, k_sp, h, kfac):
    i = I[cs]; dT = (540.0, 600.0, 660.0)[i] ; kW = 150.0 * (0.6, 0.7, 0.8)[i] * kfac        # tungsten k after irradiation (A); dT allowed across the armour + spreader to the coolant-side wall limit
    Rth = t_w / kW + (t_sp / k_sp if t_sp > 0 else 0.0) + 1.0 / h
    return dict(q_MW_m2=min(dT / Rth / 1e6, (25.0, 30.0, 35.0)[i]))   # capped by critical heat flux of the coolant side (public ~25-35 MW/m2 for swirl-tube / hypervapotron)
SPREAD = {"none (public monoblock)": (0.0, 1.0), "copper interlayer (public)": (1e-3, 390.0 * 0.85), "the Cu-diamond spreader (#13/#35)": (1e-3, 700.0), "the spreader, 2 mm": (2e-3, 700.0)}
CH6 = {"plain tube (public swirl tape)": (1.0, "public"), "the coated tree / vein channels": ((1.05, 1.2, 1.4), "the"), "the coated tree + helix": ((1.1, 1.3, 1.6), "the")}
def run_n6:
    out = {}
    for cs in CS:
        i = I[cs]; rows = []
        for (sp, (tsp, ksp)), (ch, (hf, who)), tw, h0, kfac in itertools.product(SPREAD.items, CH6.items, G((3e-3, 5e-3, 8e-3)), G((5e4, 1e5, 2e5)), (1.0, 0.8, 0.6)):
            hh = h0 * (hf[i] if isinstance(hf, tuple) else hf); r = n6(cs, tw, tsp, ksp, hh, kfac); rows.append((r["q_MW_m2"], sp, ch, who, tw, h0, kfac, r))
        base = max((x for x in rows if x[1].startswith("none") and x[2].startswith("plain") and x[4] == 5e-3 and x[5] == 1e5 and x[6] == 1.0), key=lambda x: x[0]); pub = max((x for x in rows if "the" not in x[1] and "the" not in x[2] and x[6] == 1.0), key=lambda x: x[0]); allb = max((x for x in rows if x[6] == 1.0), key=lambda x: x[0])
        irr = max((x for x in rows if x[6] == 0.6), key=lambda x: x[0]); irr_pub = max((x for x in rows if x[6] == 0.6 and "the" not in x[1] and "the" not in x[2]), key=lambda x: x[0])
        out[cs] = dict(baseline_MW_m2=base[0], public_best=dict(spreader=pub[1], channel=pub[2], armour_mm=pub[4] * 1e3, h=pub[5], q=pub[0]), his_best=dict(spreader=allb[1], channel=allb[2], armour_mm=allb[4] * 1e3, h=allb[5], q=allb[0]), gain_pct_over_public=100 * (allb[0] / pub[0] - 1),
                       irradiated_k60pct=dict(public=irr_pub[0], the=irr[0]), flag="BAs is NOT used here: boron-10 burns up and swells under neutrons and arsenic activates; Cu-diamond is also neutron-sensitive (copper transmutation, diamond amorphisation): all flagged as open tests, no credit", n_evaluated=len(rows))
    return out
def main(level=0):
    LEVEL[0] = level
    res = dict(N1=run_n1, N2=run_n2, N3=run_n3, N4=run_n4, N5=run_n5, N6=run_n6)
    json.dump(res, open(W + "/ck/nuclear_round%d.json" % (level + 1), "w"), indent=1, default=str); os.chmod(W + "/ck/nuclear_round%d.json" % (level + 1), 0o600); return res
if __name__ == "__main__":
    r = main
    for cs in CS:
        a = r["N1"][cs]; print("N1", cs, "base %.3f pub %.3f the %.3f gain %.1f%% enablers %s cfg %s | 20MWt pub %.3f the %.3f" % (a["baseline"]["net_MWe_equiv"], a["public_best_no_enablers"]["net_MWe_equiv"], a["best_with_enablers"]["net_MWe_equiv"], a["gain_enablers_over_public_pct"] or 0, [e[:8] for e in a["best_with_enablers"]["enablers"]], a["best_with_enablers"]["cfg"], a["public_best_20MWt"]["net_MWe_equiv"], a["best_with_enablers_20MWt"]["net_MWe_equiv"]))
        b = r["N2"][cs]; print("N2", cs, b["baseline"]["saved_per_1000m3"], b["public_best"]["saved_per_1000m3"], b["best_with_his"]["saved_per_1000m3"], b["best_with_his"]["cfg"], b["gain_pct_over_public"])
        c = r["N3"][cs]; print("N3", cs, c["baseline"]["net_M_per_year"], c["public_best"]["net_M_per_year"], c["best_with_his"]["net_M_per_year"], c["best_with_his"]["cfg"])
        d = r["N4"][cs]; print("N4", cs, d["public_best_eta"]["eta"], d["his_best_eta"]["eta"], d["public_lightest"]["specific_kg_per_kWe"], d["his_lightest"]["specific_kg_per_kWe"], d["his_best_eta"]["cfg"])
        e = r["N5"][cs]["results"]["gamma DF 1000 + neutron DF 1000"]; print("N5", cs, e["public_best"]["areal_kg_m2"], e["best_with_his"]["areal_kg_m2"], e["best_with_his"]["layers"], r["N5"][cs]["best_his_without_BAs_DF1e3"]["areal_kg_m2"])
        f = r["N6"][cs]; print("N6", cs, f["baseline_MW_m2"], f["public_best"]["q"], f["his_best"]["q"], f["irradiated_k60pct"])
