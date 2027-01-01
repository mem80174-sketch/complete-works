#!/usr/bin/env python3
# PRIVATE DEEP RUN DEC 10 2026 - sole inventor the project. No claim text. Not legal advice.
# Labels: PUBLISHED (source figure, unrounded), DERIVED (math on published), MODELED (generic model), ASSUMED (placeholder input).
import json, math, os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'PRIVATE_DEEP_SIMS.json')
S = {}

# ---------------- B1. SYL-SEC-LEARN extended (same model as PRIVATE-MAX-DEC10 sims, unchanged) ----------------
def learn(dist, passes, gain=0.35, band=1.0):
    floor = dist * 0.5; err = 1.5 * dist; curve = []
    for _ in range(passes):
        err = floor + (err - floor) * (1 - gain)
        inside = max(0.0, min(1.0, 1 - max(0.0, err - band * 0.5) / band))
        curve.append(round(inside, 6))
    return curve
P = 100
curves = {k: learn(d, P) for k, d in (('worst', 1.6), ('mid', 0.9), ('best', 0.3))}
def conv_pass(c, tol=1e-6):
    for i in range(len(c)):
        if all(abs(v - c[-1]) < tol for v in c[i:]):
            return i + 1
    return None
asym = {k: max(0.0, min(1.0, 1 - max(0.0, d * 0.5 - 0.5))) for k, d in (('worst', 1.6), ('mid', 0.9), ('best', 0.3))}
S['SYL-SEC-LEARN-100'] = dict(label='MODELED (same generic adaptive loop as PRIVATE-MAX-DEC10; disturbance 1.6 / 0.9 / 0.3 of band ASSUMED, gain 0.35 ASSUMED)',
    passes=P, at_pass={str(n): {k: curves[k][n - 1] for k in curves} for n in (24, 30, 40, 50, 75, 100)},
    converged_at_pass={k: conv_pass(curves[k]) for k in curves},
    analytic_ceiling=asym, curves=curves,
    reading='Worst case settles at the analytic ceiling 0.7 (residual floor 0.8 of band vs 0.5 safe half-band). More passes alone cannot pass this ceiling; only a lower residual floor (an extra independent layer) can.')

# Layer sensitivity: each added independent layer cuts the residual floor by factor r (ASSUMED 0.85 / 0.7 / 0.5)
lay = {}
for name, r in (('weak_layer_r0.85', 0.85), ('mid_layer_r0.70', 0.7), ('strong_layer_r0.50', 0.5)):
    row = []
    for k in range(0, 6):
        fl = 0.8 * (r ** k)
        row.append(dict(added_layers=k, worst_floor=round(fl, 6), worst_ceiling=round(max(0.0, min(1.0, 1 - max(0.0, fl - 0.5))), 6)))
    first_full = next((x['added_layers'] for x in row if x['worst_ceiling'] >= 1.0), None)
    lay[name] = dict(rows=row, layers_to_full_band=first_full)
S['SYL-LAYER-SENSITIVITY'] = dict(label='MODELED pointer (floor cut factor per added independent layer ASSUMED); not a catch rate ( rule)', cases=lay)

# ---------------- B2. Stress tests vs real attack classes ----------------
# Published benchmarks (PUBLISHED, exact as printed by source)
PUB = {
 'mtrends2026_median_dwell_days_2025': 14, 'mtrends2026_median_dwell_days_2024': 11,
 'mtrends2026_espionage_and_dprk_it_worker_median_dwell_days': 122, 'mtrends2026_brickstorm_avg_dwell_days': 393,
 'mtrends2026_median_handoff_seconds_2025': 22,
 'mtrends2025_dwell_days_external_notified': 26, 'mtrends2025_dwell_days_adversary_notified': 5, 'mtrends2025_dwell_days_internal': 10,
 'ibm2025_global_avg_breach_cost_usd_millions': 4.44, 'ibm2025_us_avg_breach_cost_usd_millions': 10.22,
 'ibm2025_breach_lifecycle_days': 241, 'ibm2025_ai_automation_lifecycle_cut_days': 80,
 'ibm2025_malicious_insider_avg_cost_usd_millions_secondary': 4.92, 'ibm2025_supply_chain_avg_cost_usd_millions_secondary': 4.91,
 'dbir2025_third_party_share_pct': 30, 'dbir2025_credential_abuse_initial_vector_pct': 22, 'dbir2025_vuln_exploitation_initial_vector_pct': 20,
 'dbir2025_confirmed_breaches': 12195, 'dbir2025_ransomware_present_pct': 44,
 'attack_v17_enterprise_tactics': 14, 'attack_v17_enterprise_techniques': 211, 'attack_v17_enterprise_subtechniques': 468,
 'tcsec_covert_high_bps': 100, 'tcsec_covert_acceptable_bps': 1, 'tcsec_covert_audit_bps': 0.1,
}
S['_published_security'] = PUB

# Derived: covert channel leakage over published dwell windows
leak = {}
for bps_name, bps in (('acceptable_1bps', 1.0), ('audit_0.1bps', 0.1), ('high_100bps', 100.0)):
    for dw_name, days in (('median_14d', 14), ('espionage_122d', 122), ('brickstorm_393d', 393)):
        bits = bps * days * 86400
        leak[bps_name + '__' + dw_name] = dict(bits=bits, bytes=bits / 8)
S['COVERT-LEAK'] = dict(label='DERIVED (TCSEC Orange Book covert-channel rates x M-Trends 2026 dwell times)', cases=leak)

# Derived: human-in-loop response vs 22 s hand-off
hil = {}
for m in (1, 5, 15, 60):  # ASSUMED owner response minutes
    hil['owner_response_%dmin' % m] = round(m * 60 / 22, 6)
S['HANDOFF-RATIO'] = dict(label='DERIVED (ASSUMED owner response minutes / PUBLISHED 22 s median hand-off)', ratio_response_over_handoff=hil)

# Layer coverage model. Layers named from the filed and private files; weights are ASSUMED (1 applies, 0.5 partial, 0 none)
LAYERS = ['MARK', 'ONEWAY', 'DECOY', 'QUAR', 'KILL', 'RECORD', 'BAIT327', 'OBS302', 'SHADOW']
COV = {
 'C1 control-plane / identity-plane breach': dict(MARK=0.5, ONEWAY=0.5, DECOY=0.5, QUAR=0.5, KILL=0.5, RECORD=1, BAIT327=0.5, OBS302=0.5, SHADOW=0),
 'C2 split-job / swarm / low-and-slow allowed-looking first act': dict(MARK=0.5, ONEWAY=0, DECOY=0.5, QUAR=0.5, KILL=0.5, RECORD=0.5, BAIT327=0.5, OBS302=0.5, SHADOW=0.5),
 'C3 supply-chain / firmware / side-channel persistence': dict(MARK=0.5, ONEWAY=0.5, DECOY=0, QUAR=0.5, KILL=0.5, RECORD=0.5, BAIT327=0, OBS302=0, SHADOW=0.5),
 'C4 covert exfiltration / timing channels': dict(MARK=0.5, ONEWAY=1, DECOY=0.5, QUAR=0.5, KILL=0, RECORD=0.5, BAIT327=0.5, OBS302=0.5, SHADOW=0.5),
 'C5 insider / compromised admin credential': dict(MARK=0.5, ONEWAY=0.5, DECOY=1, QUAR=0.5, KILL=0, RECORD=1, BAIT327=1, OBS302=0.5, SHADOW=0.5),
}
PD = dict(low=0.3, mid=0.5, high=0.7)  # ASSUMED per-layer detect chance when fully applicable
st = {}
for cls, cov in COV.items:
    full = sum(1 for v in cov.values if v >= 1); part = sum(1 for v in cov.values if 0 < v < 1)
    res = {}
    for case, p in PD.items:
        miss = 1.0
        for v in cov.values:
            miss *= (1 - p * v)
        res[case] = dict(residual_miss=round(miss, 6), held=round(1 - miss, 6))
    st[cls] = dict(full_layers=full, partial_layers=part, eff_layers=sum(cov.values), cases=res,
                   independence_note='product form assumes independent layers; correlated layers (shared identity, shared supervisor) make the real residual larger')
# correlated case: layers sharing one trust root count once (ASSUMED shared root for C1 and C5: identity plane)
S['STRESS-CLASSES'] = dict(label='MODELED (independent-layer product; coverage weights and detect chances ASSUMED; pointer only, not a catch rate)', classes=st)

# ---------------- C. Defensive benchmarks (published bars) ----------------
DEF = {
 'NIJ_0101_07_published': 'November 2023 (NIJ page)',
 'NIJ_0101_07_max_backface_deformation_mm': 44,
 'NIJ_0123_00_levels': ['HG1', 'HG2', 'RF1', 'RF2', 'RF3'],
 'RTG4_TID_krad_min': 100, 'RTG4_SEL_immunity_LET_MeVcm2_per_mg': 103, 'RTG4_config_upset_immunity_LET_MeVcm2_per_mg': 103,
 'GaN_note': 'low sensitivity to ionizing radiation (Wikipedia, Gallium nitride)',
}
DEF['RTG4_TID_Gy_min_DERIVED'] = DEF['RTG4_TID_krad_min'] * 1000 / 100  # 1 Gy = 100 rad
S['_published_defensive'] = DEF

# ---------------- D. Media and materials bars ----------------
CU_K = 401.0
K = {'silver': 429, 'copper': 401, 'gold_list': 315, 'aluminium': 237, 'silicon': 149, 'SiC_4H': 348, 'SiC_6H': 325, 'GaN': 130,
     'AlN_single_crystal': 321, 'BAs_single_crystal': 1300, 'cBN_isotope_enriched_min': 1600, 'diamond_natural': 2200,
     'galinstan': 16.5, 'NaK_100C': 22.4, 'water_25C': 0.6065}
S['THERMAL-K-OVER-COPPER'] = dict(label='DERIVED (PUBLISHED k / copper 401 W/m/K)', ratios={m: round(v / CU_K, 6) for m, v in K.items}, k_W_per_mK=K)
RHO = {'silver': 1.59e-8, 'copper': 1.68e-8, 'annealed_copper_IACS': 1.72e-8, 'gold': 2.44e-8, 'aluminium': 2.82e-8, 'galinstan': 1 / 3.46e6}
S['RESISTIVITY-OVER-COPPER'] = dict(label='DERIVED (PUBLISHED resistivity / copper 1.68e-8 ohm m; galinstan from 3.46e6 S/m)',
    ratios={m: round(v / 1.68e-8, 6) for m, v in RHO.items}, rho_ohm_m=RHO)
S['SUPERCONDUCTOR-BARS'] = dict(label='PUBLISHED', rows=[
 dict(m='NbTi', Tc_K='about 10', Bc2_T='about 15'), dict(m='Nb3Sn', Tc_K=18.3, Bc2_T_list=30), dict(m='MgB2', Tc_K=39),
 dict(m='YBCO', Tc_K='92 (HTS table) / 95 (list table)'), dict(m='Hg-1223 ambient (as of 2021)', Tc_K='around 133'),
 dict(m='Hg-1223 ambient via pressure quench (Univ. of Houston, Mar 2026; PNAS)', Tc_K=151), dict(m='LaH10 at 150 GPa', Tc_K=250)])
S['SEMICONDUCTOR-BARS'] = dict(label='PUBLISHED', bandgap_eV={'Si': 1.12, '4H-SiC': 3.23, 'GaN': 3.4, 'beta-Ga2O3': '4.7-4.9', 'diamond': 5.47, 'AlN': 6.0, 'cBN': 6.2},
    other={'BAs electron and hole mobility': '>1000 cm2/V/s', 'beta-Ga2O3 Schottky diode breakdown': '>2400 V'})
S['MEDIA-BARS'] = dict(label='PUBLISHED', rows={
 'water_cp_J_per_kgK_25C': 4182, 'water_cp_J_per_kgK_20C': 4184, 'water_k_W_per_mK': 0.6065, 'water_latent_vap_kJ_per_kg': 2257,
 'NaK77_cp_J_per_kgK': 982, 'NaK77_melt_C': -12.6, 'NaK_k_100C': 22.4, 'galinstan_melt_C': -19, 'galinstan_k': 16.5, 'galinstan_density_g_cm3_20C': 6.44,
 'galinstan_viscosity_Pa_s_20C': 0.0024, 'paraffin_latent_kJ_per_kg': '150-250', 'paraffin_k': '0.2-0.4', 'salt_hydrate_latent_kJ_per_kg': '200-350',
 'salt_hydrate_k': '0.5-1.2', 'metallic_PCM_latent_kJ_per_kg': '100-300', 'metallic_PCM_k': '10-50', 'graphene_enhanced_PCM_k': '1.0-10.0'})
# Derived: volumetric-free comparisons of liquid coolants, k ratio to water
S['COOLANT-K-OVER-WATER'] = dict(label='DERIVED', ratios={'galinstan': round(16.5 / 0.6065, 6), 'NaK_100C': round(22.4 / 0.6065, 6)},
    cp_ratio={'NaK77_over_water25C': round(982 / 4182, 6)})

S['_rules'] = dict(over_unity_found=False, nuclear_numbers=0, weapon_numbers=0, blast_numbers=0, claim_text=False,
                   his_unbuilt_recipe_properties_invented=0)
json.dump(S, open(OUT, 'w'), indent=1)
print('written', OUT)
