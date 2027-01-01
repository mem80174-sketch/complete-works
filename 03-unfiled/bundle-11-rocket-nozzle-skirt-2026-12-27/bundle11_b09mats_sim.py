#!/usr/bin/env python3
"""MYSTERIUM-BUNDLE-11 Standalone Part IV - first-order mass / thermal / radiation model.

Cross-applies the Bundle 09 (U.S. Provisional 64/235,176) materials family and
non-solid substances to the Bundle 11 civilian rocket architecture.

ALL OUTPUTS ARE FIRST-ORDER MODELED ESTIMATES. Nothing here is coupon tested, arc-jet tested,
hot-fire tested, or flight tested. Radiation outputs are analytic attenuation proxies, not
Monte Carlo (e.g., HZETRN / GEANT4) transport results.
"""
import json, math, os

os.umask(0o077)
OUT_DIR = "/workspace/legal/bundle-11-rocket-nozzle-skirt-2026-12-27/part4-b09mats"
SIGMA = 5.670374419e-8  # W/m2/K4

# ---------------------------------------------------------------- material data (assumed)
# Densities, kg/m3. Silica/SiC flexible insulation blankets are low density; rigid CMC skins are dense.
RHO = {
    "woven_sio2_sic_blanket": 160.0,      # flexible woven high-silica / SiC insulation blanket
    "woven_sio2_sic_cmc_skin": 2200.0,    # dense woven SiO2/SiC CMC outer skin
    "slag_basalt_lace_ceramic": 2700.0,   # Tier C braided slag-basalt + La/Ce alumina/SiC panel
    "aluminosilicate_rigid_tile": 350.0,  # baseline rigid tile (LI-900/TUFI class order)
    "phenolic_ablator": 530.0,            # baseline mid-density ablative TPS
    "aluminum_baseline": 2700.0,
    "polyethylene": 950.0,
    "h_rich_moderator": 1000.0,           # Layer 1 hydrogen-rich refractory/composite moderator
    "lace_sic_al2o3": 3000.0,             # Layer 2 La/Ce-doped SiC/Al2O3
    "tungsten_boride": 15000.0,           # Layer 3 W/WB4
    "ion_peened_skin": 3000.0,           # Layer 4 ion-peened ceramic closure
}
# Bundle 09 disclosed limits
T_TIER_M_MAX_C = 1550.0     # woven SiO2/SiC hot face oxidizing-air envelope upper bound
T_BASALT_SOFT_C = 800.0     # slag-basalt backing kept below this
EMISSIVITY = 0.85

def t_eq_c(q_w_m2, eps=EMISSIVITY):
    """Radiative-equilibrium hot-wall temperature (C), neglecting conduction."""
    return (q_w_m2 / (eps * SIGMA)) ** 0.25 - 273.15

def q_for_t(t_c, eps=EMISSIVITY):
    return eps * SIGMA * (t_c + 273.15) ** 2 * (t_c + 273.15) ** 2

# ---------------------------------------------------------------- 1. thermal: woven skirt / blankets
# Assumed design peak heat fluxes (W/cm2) - representative engineering envelopes, not measured.
THERMAL_CASES = [
    # name, peak flux W/cm2, baseline areal mass kg/m2, baseline label
    ("Lampshade reentry skirt (306), Earth belly reentry", 30.0, 12.0, "rigid tile stack 12 kg/m2"),
    ("Lampshade reentry skirt (306), Mars entry", 12.0, 12.0, "rigid tile stack 12 kg/m2"),
    ("13.0 m flared lampshade aero-decelerator (902), Mars entry", 20.0, 9.0, "rigid tile / ablator aeroshell 9 kg/m2"),
    ("Drop-pod TPS blanket (900 windward), Mars entry", 25.0, 11.0, "mid-density ablator 11 kg/m2"),
    ("Engine-bay thermal curtain near hull nozzle exit", 45.0, 14.0, "metallic + rigid ceramic curtain 14 kg/m2"),
]
# Woven layup: dense CMC outer skin + flexible woven blanket. Thickness chosen per flux class.
def woven_layup(q_wcm2):
    if q_wcm2 <= 15.0:
        skin_mm, blanket_mm = 0.6, 12.0
    elif q_wcm2 <= 30.0:
        skin_mm, blanket_mm = 0.8, 20.0
    else:
        skin_mm, blanket_mm = 1.0, 30.0
    areal = skin_mm / 1000 * RHO["woven_sio2_sic_cmc_skin"] + blanket_mm / 1000 * RHO["woven_sio2_sic_blanket"]
    return skin_mm, blanket_mm, areal

thermal = []
q_limit_tier_m = q_for_t(T_TIER_M_MAX_C) / 1e4  # W/cm2
for name, q, base_areal, base_label in THERMAL_CASES:
    teq = t_eq_c(q * 1e4)
    skin, blanket, areal = woven_layup(q)
    thermal.append({
        "case": name,
        "assumed_peak_flux_W_cm2": q,
        "radiative_equilibrium_surface_T_C": round(teq, 1),
        "tier_m_envelope_limit_C": T_TIER_M_MAX_C,
        "temperature_margin_to_1550C_K": round(T_TIER_M_MAX_C - teq, 1),
        "flux_margin_factor_to_1550C_limit": round(q_limit_tier_m / q, 2),
        "woven_cmc_skin_mm": skin,
        "woven_blanket_mm": blanket,
        "woven_layup_areal_mass_kg_m2": round(areal, 2),
        "baseline": base_label,
        "baseline_areal_mass_kg_m2": base_areal,
        "areal_mass_change_pct": round((areal - base_areal) / base_areal * 100, 1),
        "needs_transpiration_or_film_assist": teq > T_TIER_M_MAX_C,
    })

# ---------------------------------------------------------------- 2. transpiration / film assist
# Blowing reduces wall heat flux. First-order Couette-flow film model: q/q0 = b/(exp(b)-1),
# b = blowing parameter. Applied only to local hot spots (nozzle lip, skirt lip, curtain edges).
def blowing_ratio(b):
    return b / (math.exp(b) - 1.0)

transpiration = []
for b in (0.5, 1.0, 1.5, 2.0):
    r = blowing_ratio(b)
    for q0 in (45.0, 60.0):
        q1 = q0 * r
        t0, t1 = t_eq_c(q0 * 1e4), t_eq_c(q1 * 1e4)
        transpiration.append({
            "blowing_parameter_b": b,
            "heat_flux_ratio_q_over_q0": round(r, 3),
            "uncooled_flux_W_cm2": q0,
            "cooled_flux_W_cm2": round(q1, 2),
            "uncooled_T_C": round(t0, 1),
            "cooled_T_C": round(t1, 1),
            "temperature_drop_K": round(t0 - t1, 1),
            "cooled_margin_to_1550C_K": round(T_TIER_M_MAX_C - t1, 1),
        })

# Purge / transpiration gas mass for a local lip band (order-of-magnitude).
# Assume lip band area 6 m2, coolant mass flux proportional to blowing; use 0.05-0.15 kg/m2/s for b 0.5-1.5.
purge = []
for label, mflux, dur in (("Tier C inert N2/CO2 purge", 0.04, 240.0),
                          ("Tier M He/N2 transpiration", 0.08, 300.0),
                          ("Tier P H2/CH4 film + transpiration", 0.06, 300.0)):
    purge.append({"option": label, "assumed_mass_flux_kg_m2_s": mflux, "lip_band_area_m2": 6.0,
                  "duration_s": dur, "gas_mass_kg": round(mflux * 6.0 * dur, 1)})

# ---------------------------------------------------------------- 3. PCM thermal buffers
# Soak-back heat behind the insulation after the entry pulse is absorbed as latent heat.
PCM = {
    "Tier C paraffin-class PCM (low melt, cabin side)": {"L_kJ_kg": 200.0, "rho": 800.0},
    "Tier M salt-hydrate / inorganic PCM": {"L_kJ_kg": 280.0, "rho": 1500.0},
    "Tier P metallic (Al-Si class) PCM": {"L_kJ_kg": 500.0, "rho": 2500.0},
}
CP_STRUCT = 900.0  # J/kg/K aluminum-lithium / composite structure
pcm_rows = []
for soak_mj_m2 in (1.0, 2.0, 4.0):
    for name, d in PCM.items():
        m = soak_mj_m2 * 1000.0 / d["L_kJ_kg"]           # kg/m2 to absorb soak by latent heat
        # sensible equivalent: structure mass whose 40 K rise stores same energy
        m_sens = soak_mj_m2 * 1e6 / (CP_STRUCT * 40.0)
        pcm_rows.append({
            "soak_back_MJ_m2": soak_mj_m2,
            "pcm": name,
            "pcm_areal_mass_kg_m2": round(m, 2),
            "pcm_thickness_mm": round(m / d["rho"] * 1000, 1),
            "sensible_structure_mass_for_40K_rise_kg_m2": round(m_sens, 2),
            "mass_saving_vs_sensible_pct": round((m_sens - m) / m_sens * 100, 1),
        })

# ---------------------------------------------------------------- 4. slag-basalt + La/Ce liners and pads
# Landing pad: compare cast-in-place concrete-like pad vs precast Tier C panels.
pad_rows = []
for thick_mm, label in ((50.0, "50 mm pad course"), (100.0, "100 mm pad course"), (150.0, "150 mm pad course")):
    a_cer = thick_mm / 1000 * RHO["slag_basalt_lace_ceramic"]
    a_conc = thick_mm / 1000 * 2300.0
    pad_rows.append({"course": label, "tier_c_panel_areal_kg_m2": round(a_cer, 1),
                     "concrete_like_areal_kg_m2": round(a_conc, 1),
                     "note": "pads are built in place from local material where possible; shipped mass matters only for precast starter pads"})
# Radiative shield liner behind skirt / nozzle: 3 mm Tier M panel vs 3 mm stainless.
liner = {
    "3mm_tier_m_panel_kg_m2": round(0.003 * 2600.0, 2),
    "3mm_stainless_kg_m2": round(0.003 * 7900.0, 2),
}
liner["mass_saving_pct"] = round((liner["3mm_stainless_kg_m2"] - liner["3mm_tier_m_panel_kg_m2"]) / liner["3mm_stainless_kg_m2"] * 100, 1)

# ---------------------------------------------------------------- 5. crew-pod radiation wall
# Analytic proxies. SPE: exponential-like attenuation dominated by areal density and hydrogen content.
# GCR: weak attenuation; high-Z layers add fragmentation secondaries, so graded wall credit is limited.
MU_SPE = {  # effective SPE dose attenuation coefficient, cm2/g (proxy)
    "aluminum": 0.055,
    "polyethylene": 0.080,
    "graded_b09_tier_p": 0.072,   # H-rich front + B-10 + La/Ce + W/WB4 + ion-peened skin
}
# GCR dose-equivalent reduction per g/cm2 (proxy), saturating: red = Rmax*(1-exp(-k*x))
GCR = {
    "aluminum": {"rmax": 0.22, "k": 0.030},
    "polyethylene": {"rmax": 0.38, "k": 0.035},
    "graded_b09_tier_p": {"rmax": 0.34, "k": 0.034},  # slightly below PE: high-Z fragmentation penalty
}
PINHOLE_PLAIN = 0.1114
PINHOLE_ION_PEENED = 0.0085

def wall_areal(layers):
    """layers: list of (material, thickness_mm) -> g/cm2 and kg/m2"""
    kg_m2 = sum(t / 1000 * RHO[m] for m, t in layers)
    return kg_m2 / 10.0, kg_m2

WALLS = {
    "Tier C crew wall: H-rich moderator + slag-basalt/La-Ce panel + ion-peened skin": [
        ("h_rich_moderator", 40.0), ("slag_basalt_lace_ceramic", 8.0), ("ion_peened_skin", 2.0)],
    "Tier M crew wall: H-rich + B-10, La/Ce SiC/Al2O3, thin W/WB4, ion-peened skin": [
        ("h_rich_moderator", 50.0), ("lace_sic_al2o3", 6.0), ("tungsten_boride", 1.5), ("ion_peened_skin", 2.0)],
    "Tier P crew storm-shelter wall: full graded-Z stack": [
        ("h_rich_moderator", 80.0), ("lace_sic_al2o3", 8.0), ("tungsten_boride", 3.0), ("ion_peened_skin", 3.0)],
}
BASELINES = {
    "aluminum pressure shell 4 mm": [("aluminum_baseline", 4.0)],
    "aluminum 4 mm + polyethylene 30 mm": [("aluminum_baseline", 4.0), ("polyethylene", 30.0)],
}

def spe_transmission(material, x):
    return math.exp(-MU_SPE[material] * x)

def gcr_reduction(material, x):
    g = GCR[material]
    return g["rmax"] * (1 - math.exp(-g["k"] * x))

rad = []
for name, layers in list(BASELINES.items()) + list(WALLS.items()):
    x, kg = wall_areal(layers)
    if name.startswith("aluminum pressure"):
        mat = "aluminum"
    elif "polyethylene" in name:
        mat = "polyethylene"
    elif name.startswith("Tier C"):
        mat = "polyethylene"   # H-rich dominated, no high-Z
    else:
        mat = "graded_b09_tier_p"
    spe_t = spe_transmission(mat, x)
    # pinhole streaming adds leakage for non-ion-peened walls
    leak = PINHOLE_ION_PEENED if "ion-peened" in name else PINHOLE_PLAIN
    spe_t_leak = spe_t + (1 - spe_t) * 0 + leak * (1 - spe_t)
    gcr_red = gcr_reduction(mat, x) * (1 - leak)
    rad.append({
        "wall": name,
        "areal_density_g_cm2": round(x, 2),
        "areal_mass_kg_m2": round(kg, 1),
        "proxy_material_class": mat,
        "spe_dose_transmission_pct": round(spe_t_leak * 100, 2),
        "spe_dose_reduction_pct": round((1 - spe_t_leak) * 100, 2),
        "gcr_dose_equivalent_reduction_pct": round(gcr_red * 100, 2),
        "pinhole_streaming_fraction_assumed": leak,
    })

al = rad[0]
for r in rad:
    r["spe_dose_vs_bare_aluminum_shell_ratio"] = round(r["spe_dose_transmission_pct"] / al["spe_dose_transmission_pct"], 3)

# ---------------------------------------------------------------- output
result = {
    "label": "FIRST-ORDER MODELED OUTPUTS - not coupon, arc-jet, hot-fire, or flight tested; radiation values are analytic proxies, not transport-code results",
    "tier_m_flux_limit_at_1550C_W_cm2": round(q_limit_tier_m, 2),
    "thermal_woven_silica_sic": thermal,
    "transpiration_film_assist": transpiration,
    "purge_transpiration_gas_mass": purge,
    "pcm_thermal_buffers": pcm_rows,
    "landing_pad_courses": pad_rows,
    "radiative_liner_comparison": liner,
    "crew_pod_radiation_walls": rad,
}
os.makedirs(OUT_DIR, exist_ok=True)
jp = os.path.join(OUT_DIR, "BENCHMARK-BUNDLE11-PART4-B09MATS.json")
with open(jp, "w") as f:
    json.dump(result, f, indent=2)
os.chmod(jp, 0o600)

lines = ["BUNDLE 11 PART IV - BUNDLE 09 MATERIALS FIRST-ORDER MODEL", result["label"], "",
         f"Tier M 1,550 C radiative-equilibrium flux limit: {result['tier_m_flux_limit_at_1550C_W_cm2']} W/cm2 (emissivity {EMISSIVITY})", "",
         "THERMAL / AREAL MASS"]
for t in thermal:
    lines.append(f"- {t['case']}: q={t['assumed_peak_flux_W_cm2']} W/cm2, T_eq={t['radiative_equilibrium_surface_T_C']} C, margin to 1550 C={t['temperature_margin_to_1550C_K']} K, flux margin x{t['flux_margin_factor_to_1550C_limit']}, woven layup {t['woven_layup_areal_mass_kg_m2']} kg/m2 vs {t['baseline']} -> {t['areal_mass_change_pct']}% ; assist needed: {t['needs_transpiration_or_film_assist']}")
lines += ["", "TRANSPIRATION / FILM ASSIST"]
for t in transpiration:
    lines.append(f"- b={t['blowing_parameter_b']}: q/q0={t['heat_flux_ratio_q_over_q0']}, {t['uncooled_flux_W_cm2']} -> {t['cooled_flux_W_cm2']} W/cm2, T {t['uncooled_T_C']} -> {t['cooled_T_C']} C (drop {t['temperature_drop_K']} K), margin {t['cooled_margin_to_1550C_K']} K")
lines += ["", "PURGE / TRANSPIRATION GAS MASS"]
for p_ in purge:
    lines.append(f"- {p_['option']}: {p_['gas_mass_kg']} kg")
lines += ["", "PCM BUFFERS"]
for p_ in pcm_rows:
    lines.append(f"- soak {p_['soak_back_MJ_m2']} MJ/m2, {p_['pcm']}: {p_['pcm_areal_mass_kg_m2']} kg/m2 ({p_['pcm_thickness_mm']} mm), sensible equivalent {p_['sensible_structure_mass_for_40K_rise_kg_m2']} kg/m2, saving {p_['mass_saving_vs_sensible_pct']}%")
lines += ["", "PADS / LINERS"]
for p_ in pad_rows:
    lines.append(f"- {p_['course']}: Tier C {p_['tier_c_panel_areal_kg_m2']} kg/m2 vs concrete-like {p_['concrete_like_areal_kg_m2']} kg/m2")
lines.append(f"- liner: {liner}")
lines += ["", "CREW-POD RADIATION WALLS (analytic proxies)"]
for r in rad:
    lines.append(f"- {r['wall']}: {r['areal_density_g_cm2']} g/cm2 ({r['areal_mass_kg_m2']} kg/m2), SPE reduction {r['spe_dose_reduction_pct']}%, GCR reduction {r['gcr_dose_equivalent_reduction_pct']}%, SPE dose vs bare Al shell x{r['spe_dose_vs_bare_aluminum_shell_ratio']}")
tp = os.path.join(OUT_DIR, "BENCHMARK-BUNDLE11-PART4-B09MATS.txt")
open(tp, "w").write("\n".join(lines) + "\n")
os.chmod(tp, 0o600)
print("\n".join(lines))
