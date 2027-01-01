""" sims: newly counted items (public-physics pointers only; no recipes) and CRT (#300) combos. Stdlib."""
import math, json, random
R = {}
def rec(k, res, v, note): R[k] = dict(result=res, verdict=v, note=note)
# #313 superconductor at tight spots: Cu I2R per metre vs HTS cryo (heat leak 1-2 W/m x 10-20 W/W at 77 K)
rho = 1.72e-8
def cu_w_per_m(I, A_mm2): return I**2 * rho / (A_mm2 * 1e-6)
cryo = {'low': 1 * 10, 'high': 2 * 20}
sc = {f'{I}A_1000mm2': dict(cu_W_m=round(cu_w_per_m(I, 1000), 1), sc_pays_vs_cryo_low=cu_w_per_m(I, 1000) > cryo['low'], sc_pays_vs_cryo_high=cu_w_per_m(I, 1000) > cryo['high']) for I in (500, 1000, 2000, 5000)}
rec('ROW313_SC_vs_Cu_break_even', sc, 'PASS at high current only', 'A superconductor pays only where current is high (about 1-2 kA and up per 1000 mm2 copper equivalent); elsewhere cryo cost wins. Matches "supers only at the correct spots" (/). The reserved recipe untested -> needs_measurement.')
# #312 semis role: a semi as a mover loses more than copper (resistivity >= 1e-5 ohm m vs 1.7e-8)
rec('ROW312_semi_as_mover_vs_switch', {'resistivity_ratio_min_semi_over_cu': round(1e-5 / 1.72e-8)}, 'PASS (role rule)', 'As a conductor a semi loses ~600x+ more than copper; as a switch/control it fits. Reserved semi properties needs_measurement.')
# #314 cheap better conductors: Al vs Cu same loss needs 1.6x area, ~0.5x mass, cheaper
rec('ROW314_Al_vs_Cu_same_loss', {'area_ratio': round(2.82 / 1.72, 2), 'mass_ratio': round(2.82 / 1.72 * 2.70 / 8.96, 2)}, 'PASS (public baseline to beat)', 'Public low-cost baseline: aluminium at 1.64x area, 0.49x mass. The reserved conductor must beat this to matter; needs_measurement.')
# #309 better boron: no existence proof
rec('ROW309_better_boron', {'status': 'no structure/process data'}, 'needs_sim (OPEN)', 'Cannot be simulated without a defined structure;  already noted it is not proven to exist.')
# #315 split-secret strategy: chance a full method leaks if k partners each hold one piece and each leaks with p
rec('ROW315_split_secret_full_leak', {f'k{k}_p{p}': f'{p**k:.0e}' for k in (1, 2, 3, 4) for p in (0.05, 0.2)}, 'PASS (generic model)', 'Splitting a method across k partners cuts full-leak odds to p^k (independent leaks assumed; collusion breaks this).')
# #306-#308/#310/#311 + TS-M: existing private sims stand (TS catalog §1 BA-chamber scored, DM/NM scorecards, cross pairings); not re-run here.
rec('TS_existing_private_sims', {'BA_chamber': 'worst trails strongest public; mid/best beat (private catalog §1)', 'DM_NM_scorecards': 'graded 20 Nov (private)'}, 'unchanged', 'named only; no new private sims run this pass')
# ---- CRT (#300) combos ----
# flyback/yoke energy recycled each line: E = 1/2 L I^2 at 15.734 kHz
L, I, f = 1e-3, 3.0, 15734
E = 0.5 * L * I**2
rec('CRT1_flyback_recycle', {'circulating_W': round(E * f, 1), 'saved_W_at_90pct_recovery': round(0.9 * E * f, 1)}, 'PASS (known)', 'TV flyback/yoke circuits recycle the coil energy every line instead of burning it. Same idea for the path drivers / energy door = reactive-energy recapture (public resonant converters exist).')
# getter life: capacity / gas load
cap = {'1g_cap_0.1Pa_m3': 0.1, '1g_cap_1Pa_m3': 1.0}
gl = {'leak_1e-9': 1e-9, 'leak_1e-11': 1e-11}
rec('CRT2_getter_life_years', {f'{c}_{g}': round(cv / gv / 3.15e7, 1) for c, cv in cap.items for g, gv in gl.items}, 'PASS', 'A CRT getter (barium film) keeps the vacuum for decades. Same for the sealed vacuum pockets / bubbles / stores if leak rate is low.')
# phosphor persistence as optical buffer: decay tau vs bit time
for tau, name in ((1e-3, 'P22_1ms'), (40e-6, 'fast_40us'), (100e-9, 'P47_100ns')):
    R.setdefault('CRT3_phosphor_buffer', dict(result={}, verdict='FAIL for data; PASS for slow latch/indicator', note='Phosphors glow too long for Gb/s bits (smears ~1e5-1e6 bits); usable only as a slow optical latch or indicator.'))['result'][name] = dict(max_clean_rate_bps=round(1 / (5 * tau)))
# shadow mask as pinhole placement for light store: alignment tolerance hole pitch 0.25 mm, thermal expansion steel 12e-6/K, 20 K, 500 mm
rec('CRT4_mask_placement_drift_um', {'steel_20K_500mm': round(12e-6 * 20 * 0.5 * 1e6, 1), 'invar_20K_500mm': round(1.2e-6 * 20 * 0.5 * 1e6, 1)}, 'PASS w/ invar', 'CRT makers moved to Invar masks because steel drifted ~120 um and missed dots; the pinhole light store needs the same low-expansion mask.')
# degauss reset already C4; vacuum valve rad-hard: qualitative
rec('CRT5_vacuum_valve_rad_hard', {'note': 'vacuum electron devices tolerate far higher dose/EMP than silicon (public; nanoscale vacuum-channel transistors, NASA)'}, 'PASS (pointer)', 'Fits the Sunreach / space and hardened control lanes; speed and size limits needs_sim.')
json.dump(R, open('SIMS--RESULTS.json', 'w'), indent=1)
for k, v in R.items: print(k, '|', v['verdict'], '|', json.dumps(v['result'])[:200])
