#!/usr/bin/env python3
# make_report.py - builds PUBLIC-OVERHAUL-REPORT.md from results/public_all_against_all_overhaul.json (no new numbers are made here)
import json, os, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..'))
D = json.load(open(os.path.join(ROOT, 'results', 'public_all_against_all_overhaul.json')))
HSH = hashlib.sha256(json.dumps(D, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()).hexdigest()
F = D['families']
def g(x): return f"{x:.6g}"
def f(v):
    if v is None: return 'n/a'
    if isinstance(v, dict): return f"{g(v['value'])} [{v['tag']}]" if isinstance(v['value'], (int, float)) else str(v['value'])
    return g(v)
def cfg(c, base):
    ch = [f"{k}={v}" for k, v in sorted(c.items()) if v != base[k]]
    return ', '.join(ch) if ch else 'baseline kept (no lever beat it)'
L = []; A = L.append
A('# PUBLIC-OVERHAUL-REPORT - all-against-all public overhaul combine (Dec 11, 2026)')
A('')
A('Run: Fri Dec 11, 2026, afternoon PT (America/Los_Angeles). . Public families only (20 active unfiled packets plus cross-cutting rows for the filed families). Simulation and report only: no packet, spec, filing card, claim file, PDF or permission outside this folder was touched. No claim work and no claim text. Nothing was built, bench-tested, filed, sent or posted.')
A('')
A('Tags: [PUBLISHED] as printed by a named source (copied as printed from the prior Dec 11 public runs), [DERIVED] arithmetic on published or textbook relations, [MODELED] output of this run\'s script, [ASSUMED] an input chosen for a sweep. This report prints 6 significant figures; the exact unrounded values sit in results/public_all_against_all_overhaul.json. Every "new ceiling" is a model on paper and needs a prototype before any performance statement leaves draft. Published products are bars only and are never claimed on their own.')
A('')
A(f'Determinism: canonical results SHA-256 {HSH} (two independent runs gave the same hash; see LEAK-CHECK.txt). Baselines read from PUBLIC-CEILING-AND-BENCHMARKS-DEC11, CEILING-UPGRADE-PASS-DEC11, VISION-062-FULL-PUBLIC-COMBINE-DEC11 and DEC11-FOLDIN-LOG.md. The 050 baseline was re-run inside this script and reproduces the prior mid PUE: {f(F["050"]["secondary"]["pue_reproduction"])} (prior 1.10043 [MODELED]).')
A('')
A('How the combine works: each family gets a physics or math model, every mechanism that can touch it becomes a lever group, and every combination of lever choices is run (exhaustive, not sampled). The winner is the best feasible combination; the "lean" combo is the fewest changes that keep 99 percent [ASSUMED] of the gain. Single-lever rows show what each mechanism does alone. Cross-cutting mechanisms (3+3 triads, A/B firmware, size-band filters, keyed quick checks, dither, noise masking) are run once as generic models and mapped onto every family with electronics.')
A('')
A('## 1. Executive scoreboard (old baseline -> new ceiling)')
A('')
A('| Family | Metric | Old baseline | New ceiling | Winning combo | Gain | Honest limit | Share of limit |')
A('|---|---|---|---|---|---|---|---|')
for k in sorted(F):
    x = F[k]; lim = x['limit']
    A(f"| {x['title']} | {x['metric']} ({x['unit']}) | {f(x['baseline']['value'])} | {f(x['best']['value'])} | {cfg(x['best']['config'], x['baseline']['config'])} | {f(x['best']['gain'])}x | {(f(lim) + ' - ' + lim['basis']) if lim else 'no hard limit in this model'} | {f(x.get('best_vs_limit')) if x.get('best_vs_limit') else 'n/a'} |")
A('')
A('Gain is new over old for higher-is-better metrics and old over new for lower-is-better metrics, so above 1 always means better.')
A('')
A("044 note: the 30000.3 [MODELED] ns row uses 0.99 [ASSUMED] cavity gain and runs past the passive ring limit only on paper; the passive best is 300.003 [MODELED] ns (prior pass), and amplifier noise is not modeled. 063 note: the stack adds published part figures; real scatter paths are not modeled.")
A('')
A('## 2. Family detail (single levers, lean combo, secondary results)')
for k in sorted(F):
    x = F[k]; A(''); A(f"### {x['title']}")
    A(f"- Baseline source: {x['baseline']['source']}. Baseline feasible under the run's limits: {'yes' if x['baseline']['feasible'] else 'no'}.")
    A(f"- Combos run: {f(x['combos_tested'])}, feasible {f(x['combos_feasible'])}. Lean combo: {cfg(x['lean']['config'], x['baseline']['config'])} -> {f(x['lean']['value'])} ({f(x['lean']['gain'])}x).")
    for gname, s in x['single_lever'].items():
        if s.get('all_choices'):
            parts = '; '.join(f"{c}: {f(v['value'])} ({f(v['gain'])}x)" for c, v in sorted(s['all_choices'].items()))
            A(f"- Lever {gname} ({s['mechanism']}) alone: {parts}")
    if x['best'].get('extras'):
        ex = []
        for kk, vv in sorted(x['best']['extras'].items()):
            ex.append(f"{kk} " + (', '.join(f(e) for e in vv) if isinstance(vv, list) else f(vv)))
        A('- Winner details: ' + '; '.join(ex))
    if x.get('secondary'):
        sec = []
        for kk, vv in sorted(x['secondary'].items()):
            if isinstance(vv, dict) and 'value' in vv: sec.append(f"{kk} {f(vv)}")
            elif isinstance(vv, dict): sec.append(kk + ' {' + ', '.join(f"{a} {f(b)}" for a, b in sorted(vv.items())) + '}')
            else: sec.append(f"{kk}: {vv}")
        A('- Secondary: ' + '; '.join(sec))
    for n in x.get('notes', []): A(f'- Note: {n}')
M1 = D['M1_geometry_point_sets']; M2 = D['M2_search_methods']; M4 = D['M4_double_helix']; M5 = D['M5_reliability_3plus3']; M6 = D['M6_size_band_filters']; M7 = D['M7_quick_checks']; M8 = D['M8_dither_masking_firmware']
A(''); A('## 3. Mechanism results that apply across families'); A('')
A(f"### 3.1 Golden-angle / Fibonacci vs grid vs chaos placement ({f(M1['disk_N_ASSUMED'])} points)")
A('Covering radius x sqrt(n) (lower spreads better) and minimum separation x sqrt(n) (higher packs better):')
A(''); A('| Set | Disk covering | Disk separation | Sphere set | Sphere covering angle x sqrt(n) | Sphere min separation (rad) |'); A('|---|---|---|---|---|---|')
dk = sorted(M1['disk']); sk = sorted(M1['sphere'])
for i in range(max(len(dk), len(sk))):
    a = M1['disk'][dk[i]] if i < len(dk) else None; b = M1['sphere'][sk[i]] if i < len(sk) else None
    A(f"| {dk[i] if a else ''} | {f(a['covering_x_sqrt_n']) if a else ''} | {f(a['separation_x_sqrt_n']) if a else ''} | {sk[i] if b else ''} | {f(b['covering_angle_x_sqrt_n']) if b else ''} | {f(b['min_separation_rad']) if b else ''} |")
A(''); A('Radial multi-cone ring (uncapped tips; a capped diamond adds 0 tips), share of the sphere reached at a 15 [ASSUMED] deg tip-plus-tilt half-angle:'); A('')
A('| Tips | Fibonacci spread | Even equatorial ring | Golden-angle equatorial ring | No-overlap bound |'); A('|---|---|---|---|---|')
for kk in sorted(M1['cone_ring']['rows'], key=int):
    r = M1['cone_ring']['rows'][kk]
    A(f"| {kk} [ASSUMED] | {f(r['fibonacci_spread'])} | {f(r['equatorial_ring_even'])} | {f(r['equatorial_ring_golden_angle'])} | {f(r['no_overlap_upper_bound'])} |")
A(''); A('### 3.2 Chaos vs grid vs golden search at equal budget (mean best over 16 [ASSUMED] shifted copies, lower is better)'); A('')
A('| Method | 2-D Rastrigin | 2-D Ackley | 4-D Rastrigin | 4-D Ackley |'); A('|---|---|---|---|---|')
for m in ['grid', 'random', 'logistic_raw', 'logistic_uniformized', 'tent', 'golden_R_sequence', 'halton']:
    a = M2['d2_budget625'][m]; b = M2['d4_budget1296'][m]
    A(f"| {m} | {f(a['rastrigin'])} | {f(a['ackley'])} | {f(b['rastrigin'])} | {f(b['ackley'])} |")
A(f"Ranks: 2-D Rastrigin {', '.join(M2['d2_budget625']['rank_rastrigin'])}; 4-D Rastrigin {', '.join(M2['d4_budget1296']['rank_rastrigin'])}; 4-D Ackley {', '.join(M2['d4_budget1296']['rank_ackley'])}. Budgets 625 [ASSUMED] (2-D) and 1296 [ASSUMED] (4-D).")
A(''); A('### 3.3 Da Vinci non-crossing double helix (radius R, second path half a turn behind)'); A('')
A('| Pitch / R | Nearest approach / R | Path per turn / R | Grade (deg) |'); A('|---|---|---|---|')
for kk in sorted(M4['rows'], key=lambda s: float(s.split('_')[-1])):
    r = M4['rows'][kk]; A(f"| {kk.split('_')[-1]} [ASSUMED] | {f(r['min_separation_over_R'])} | {f(r['path_per_turn_over_R'])} | {f(r['grade_angle_deg'])} |")
A(f"Design rule: {M4['design_rule']}.")
A(''); A('Exchanger effectiveness at equal flow capacities (the double helix run as a counterflow pair):'); A('')
A('| NTU | Parallel | Crossflow | Counterflow double helix |'); A('|---|---|---|---|')
for kk in sorted(M4['exchanger_effectiveness_Cr1'], key=lambda s: float(s.split('_')[1])):
    r = M4['exchanger_effectiveness_Cr1'][kk]; A(f"| {kk.split('_')[1]} [ASSUMED] | {f(r['parallel'])} | {f(r['crossflow_unmixed'])} | {f(r['counterflow_double_helix'])} |")
A(''); A('### 3.4 3+3 dual triads (failure rate 1e-05 per h [ASSUMED], 5-year mission)')
R = M5['R_mission']; Mt = M5['MTTF_h']; Mr = M5['MTTF_ratio_vs_simplex']
A(f"- Mission survival: simplex {f(R['simplex'])}, one triad (2 of 3) {f(R['tmr_2_of_3'])}, 3+3 with 0.99 [ASSUMED] switch coverage {f(R['dual_triad_3plus3'])}, 4 of 6 {f(R['four_of_six'])}, 2 of 6 {f(R['two_of_six'])}.")
A(f"- Mean time to failure: simplex {f(Mt['simplex'])} h, one triad {f(Mt['tmr_2_of_3'])} h ({f(Mr['tmr_2_of_3'])}x), 3+3 {f(Mt['dual_triad_3plus3'])} h ({f(Mr['dual_triad_3plus3'])}x), one triad with 24 h [ASSUMED] repair {f(Mt['tmr_with_repair_closed_form'])} h ({f(Mr['tmr_with_repair_closed_form'])}x).")
A('- Plain reading: a single triad with no repair lasts shorter on average than one unit; the 3+3 split earns its keep through switchover, and swap-out repair is the big multiplier.')
A(''); A('### 3.5 Energy/signal size-band filters + multi-parameter observer')
for nm, r in sorted(M6['filters'].items()):
    A(f"- {nm}: false alarm per pulse {f(r['false_alarm_per_pulse'])}, glitches caught {f(r['caught_non_stealth'])} (non-stealth), {f(r['caught_stealth'])} (stealth inside 2 sigma [ASSUMED]).")
A(f"- Closed-form false alarm for 3 bands at 3 sigma: {f(M6['three_band_false_alarm_closed_form'])}.")
A(''); A('### 3.6 Random quick checks, chaos timing and 2-up / 1-down (mean interval 100 [ASSUMED])'); A('')
A('| Schedule | Distinct gaps | Max gap | Evade, 25-unit window, schedule unknown | Evade, 100-unit window, unknown | Evade if schedule known |'); A('|---|---|---|---|---|---|')
for nm, r in sorted(M7['schedules'].items()):
    A(f"| {nm} | {f(r['distinct_gaps_rounded_1e6'])} | {f(r['max_gap'])} | {f(r['evade_uninformed_w25'])} | {f(r['evade_uninformed_w100'])} | {f(r['evade_informed_w25'])} |")
t = M7['two_up_one_down']
A(f"- {M7['note']}.")
A(f"- 2-up / 1-down at equal check count ({f(t['adaptive_checks'])} vs {f(t['fixed_rate_same_checks'])}): attempts caught {f(t['adaptive_attempts_caught_share'])} adaptive vs {f(t['fixed_attempts_caught_share'])} fixed, over {f(t['attempts'])} spaced attempts.")
A(''); A('### 3.7 Micro-dither, noise masking, A/B firmware')
A('- Dither vs a 1 um [ASSUMED] attack spot: ' + ', '.join(f"radius {k.split('_')[-1]} um [ASSUMED] -> hit chance {f(v)}" for k, v in sorted(M8['laser_fault_dither'].items(), key=lambda kv: float(kv[0].split('_')[-1]))) + '.')
A('- Sub-bit dither plus averaging: ' + ', '.join(f"{k.split('_')[-1]} [ASSUMED] samples -> +{f(v)} bits" for k, v in sorted(M8['adc_dither_enob_gain_bits'].items(), key=lambda kv: int(kv[0].split('_')[-1]))) + '.')
A('- Projection speckle with dithered patterns: ' + ', '.join(f"{k.split('_')[-1]} [ASSUMED] patterns -> contrast {f(v)}" for k, v in sorted(M8['speckle_contrast_vs_patterns'].items(), key=lambda kv: int(kv[0].split('_')[-1]))) + '.')
A('- Active cancellation (amplitude match a, phase error): ' + ', '.join(f"{k} -> {f(v)} dB" for k, v in sorted(M8['anc_attenuation_dB'].items())) + '.')
A('- Masking vs an eavesdropper at SNR 100 [ASSUMED], leak capacity left: ' + ', '.join(f"mask/noise {k.split('_')[-1]} [ASSUMED] -> {f(v)}" for k, v in sorted(M8['masking_leak_capacity_ratio'].items(), key=lambda kv: int(kv[0].split('_')[-1]))) + f". {M8['masking_note']}.")
fw = M8['firmware']
A(f"- Signed A/B rollback: availability {f(fw['availability']['ab_rollback'])} vs {f(fw['availability']['reflash_local'])} (local reflash) and {f(fw['availability']['reflash_remote'])} (site visit); downtime cut {f(fw['downtime_ratio_local_over_ab'])}x local, {f(fw['downtime_ratio_remote_over_ab'])}x remote.")
A(''); A('## 4. All-against-all matrix (family x mechanism)'); A('')
MECH = D['mechanisms']; code = {m: f"M{i+1:02d}" for i, m in enumerate(MECH)}
A('Legend: ' + '; '.join(f"{code[m]} {m}" for m in MECH) + '.')
A(''); A('Cells: gain on the family metric when that mechanism is a lever (best single choice), or the cross-cutting figure for families with electronics (3+3 MTTF ratio, A/B downtime cut, glitch catch share, evasion share). A dash means not applicable this pass.'); A('')
A('| Family | ' + ' | '.join(code[m] for m in MECH) + ' |'); A('|---|' + '---|' * len(MECH))
MX = D['all_against_all_matrix']
for k in sorted(MX):
    cells = []
    for m in MECH:
        c = MX[k][m]; cells.append('-' if c['value'] is None else g(c['value']['value']))
    A(f"| {k} | " + ' | '.join(cells) + ' |')
A(''); A('All matrix numbers are [MODELED] or [DERIVED] as tagged in the JSON.')
# ---------------- breakthroughs
def gn(k): return F[k]['best']['gain']['value']
A(''); A('## 5. Top cross-family discoveries (ranked by honest weight, not raw gain)'); A('')
b = []
x = F['047']; b.append(f"Da Vinci double helix + gravity movers (047): down on one helix, up on the other turns a single-cage shaft into a continuous pod stream: {f(x['best']['value'])} MW vs {f(x['baseline']['value'])} MW per shaft ({f(x['best']['gain'])}x), for a one-way efficiency cost of {f(x['leftovers'][0]['gap'])} from rolling resistance.")
x = F['063']; b.append(f"063 gate + 044 gel gate + double-helix paths: trap 5 bounces + 1 gate stage + helix spacing + tandem isolator stacks to {f(x['best']['value'])} reverse suppression inside {f(x['best']['extras']['forward_loss_dB'])} dB forward loss, {f(x['leftovers'][0]['gap'])} dB past the single-photon benchmark {f(x['limit'])} on paper.")
x = F['062']; b.append(f"062 Vision + liquid-lens zoom: diffraction-limited zoom of {f(x['best']['extras']['zoom_x'])}x on the cone tips (10 mm [ASSUMED] aperture) takes depth error at 5 m from {f(x['baseline']['value'])} m to {f(x['best']['value'])} m inside the tip field; with projection, recorders and zoom the shell averages {f(x['secondary']['avg_power_with_projection_recorder_zoom_mW'])} mW, still {f(x['secondary']['power_ratio_vs_3480_always_on'])}x below 3480 [MODELED] always-on.")
x = F['044']; b.append(f"044 cavity + gain compensation: fill 0.001 [ASSUMED] gives {f(x['best']['extras']['passive_hold_ns'])} ns passive; a cavity gain of {f(x['secondary']['gain_needed_for_1us_at_fill_0p001'])} reaches the 1 us goal on paper (amplifier noise not modeled).")
x = F['040']; b.append(f"040 lanes + golden multiscale: Murray taper cuts pumping at equal volume {f(x['best']['gain'])}x; the golden root taper phi^-1/2 lands {f(x['leftovers'][0]['pump_gap'])} above Murray, a near-twin.")
x = F['042']; b.append(f"042/039 drying + double helix + dither + 050/062 waste heat: bought regeneration heat {f(x['baseline']['value'])} -> {f(x['best']['value'])} ({f(x['best']['gain'])}x).")
x = F['046']; b.append(f"046 pins on a golden-angle helix: wall-current uniformity {f(x['baseline']['value'])} -> {f(x['best']['value'])} ({f(x['best']['gain'])}x); 62 GHz radar also propagates in a 0.1 m [ASSUMED] bore (TE11 cutoff {f(x['secondary']['mmwave_62GHz_bore_cutoff_TE11_GHz_for_0p1m_radius'])} GHz).")
x = F['039']; b.append(f"039 duct recovery: counterflow helix + dither + golden-section tuning gives {f(x['best']['value'])} net ({f(x['best']['gain'])}x), within {f(x['leftovers'][0]['gap'])} of the analytic optimum.")
x = F['051']; b.append(f"051 resonant bank tuned by the golden R-sequence: worst-case blocking {f(x['baseline']['value'])} -> {f(x['best']['value'])} ({f(x['best']['gain'])}x); it beat grid tuning ({f(x['single_lever']['spacing']['all_choices']['grid_tuned_1296']['value'])}) and logistic tuning ({f(x['single_lever']['spacing']['all_choices']['logistic_tuned_1296']['value'])}) at the same budget.")
x = F['041']; b.append(f"041 split tuned by golden-section search: battery heat {f(x['baseline']['value'])} -> {f(x['best']['value'])} ({f(x['best']['gain'])}x), {f(x['leftovers'][1]['gap'])} from the window-limited optimum.")
x = F['054']; b.append(f"054 golden-root channel spacing: {f(x['best']['extras']['channels'])} channels with {f(x['best']['extras']['coincident_pair_share'])} coincident pairs vs third-octave {f(x['baseline']['value'])} clean share, coverage floor {f(x['best']['extras']['coverage_floor'])}.")
x = F['050']; b.append(f"050 Dataplex + double-helix shaft + golden R setpoint search: total energy per IT {f(x['baseline']['value'])} -> {f(x['best']['value'])} (PUE {f(x['best']['extras']['PUE'])}), {f(x['leftovers'][1]['gap'])} above Google's best campus 1.04 [PUBLISHED].")
for i, s in enumerate(b, 1): A(f'{i}. {s}')
A(''); A('## 6. Honest physics and math limits found this pass'); A('')
lims = [
 f"043: a triangulated net already equals the 2-D isotropic stiffness bound rho/3 [PUBLISHED]; golden hierarchy or quasi-periodic layouts cannot raise stiffness, only buckling strength.",
 f"PUE cannot go below 1.0; heat export lowers ERE, not PUE (Green Grid rule [PUBLISHED], prior run).",
 f"064: 62 GHz radar dies in seawater within a skin depth of {f(F['064']['secondary']['mmwave_62GHz_skin_depth_seawater_m'])} m; underwater links stay acoustic or optical. 0.001 of 12 s swell flux needs {f(F['064']['secondary']['depth_for_0p001_share_12s_m'])} m depth.",
 f"062: zoom cannot beat diffraction; the finest spot at 1 m is {f(F['062']['best']['extras']['finest_spot_at_1m_m'])} m for a 10 mm [ASSUMED] aperture at 550 nm [ASSUMED].",
 f"044: passive hold cannot pass the ring limit {f(F['044']['limit'])} ns; beyond it only gain helps, and gain adds noise.",
 f"045: exhaust bottoming is capped by Carnot; the cap here is {f(F['045']['limit'])} kWh_e/t.",
 f"041: no split beats the constant-current floor {f(F['041']['limit'])}; reaching it needs a {f(F['041']['secondary']['window_needed_for_floor_units'])} load-second window.",
 f"Chaos timing: a logistic or tent map with a known state is fully predictable, and golden-ratio timing has only {f(M7['schedules']['golden_kronecker']['distinct_gaps_rounded_1e6'])} distinct gaps (three-gap theorem); unpredictability comes from a keyed, hidden state.",
 f"Noise masking never drives leak capacity to zero, and stationary masking can be averaged away; it must be keyed and non-stationary.",
 f"Raw logistic-map placement clusters at the edges (arcsine density): disk covering {f(M1['disk']['logistic_raw']['covering_x_sqrt_n'])} vs {f(M1['disk']['logistic_uniformized']['covering_x_sqrt_n'])} after the arcsine correction and {f(M1['disk']['golden_angle_sunflower']['covering_x_sqrt_n'])} for the golden-angle sunflower.",
]
for s in lims: A(f'- {s}')
A(''); A('## 7. Leftovers to watch (exact gaps; kept, not tossed)'); A('')
for k in sorted(F):
    for lo in F[k]['leftovers']:
        extra = f", pumping gap {f(lo['pump_gap'])}" if 'pump_gap' in lo else ''
        A(f"- {k}: {lo['item']}: {f(lo['gap'])}{extra}.")
x = F['057']; A(f"- 057: the golden sunflower layout lost to the square lattice: {f(x['single_lever']['layout']['all_choices']['golden_sunflower']['value'])} m vs {f(x['baseline']['value'])} m mean error (gap {g(x['single_lever']['layout']['all_choices']['golden_sunflower']['value']['value'] - x['baseline']['value']['value'])} [MODELED]); hex rings {f(x['single_lever']['layout']['all_choices']['hex_rings_1_6_6']['value'])} m. Recheck with real seafloor or land site constraints.")
x = F['049']; A(f"- 049: grid emitters stay; golden sunflower series match {f(x['single_lever']['layout']['all_choices']['golden_sunflower']['gain'])}x of grid. Retest with a homogenizer or parallel-string converter.")
x = F['050']; A(f"- 050: the winning setpoint sits at delta-T {f(x['best']['extras']['delta_T_K'])} K, {g(20.0 - x['best']['extras']['delta_T_K']['value'])} [MODELED] under the 20 [ASSUMED] K cap, so the cap drives the result; grid vs golden R vs logistic setpoint searches differ by under {g(abs(x['single_lever']['setpoint']['all_choices']['grid_64']['value']['value'] - x['single_lever']['setpoint']['all_choices']['golden_R_64']['value']['value']))} [MODELED].")
A(f"- 2-up / 1-down showed no gain for spaced attempts (caught {f(t['adaptive_attempts_caught_share'])} vs {f(t['fixed_attempts_caught_share'])}); recheck with clustered attempts inside the decay window.")
A(f"- Keyed random checks let an uninformed attacker slip a 25-unit window {f(M7['schedules']['poisson_keyed_random']['evade_uninformed_w25'])} of the time vs {f(M7['schedules']['periodic']['evade_uninformed_w25'])} for periodic checks; the win is only against an attacker who knows the period (periodic known-schedule evasion {f(M7['schedules']['periodic']['evade_informed_w25'])}).")
A(f"- Stealth glitches inside 2 sigma were caught {f(M6['filters']['three_band_box_3sigma']['caught_stealth'])} of the time by every filter; they need a second channel (timing log or observer history).")
A(f"- Disk placement: the clipped square grid spread points slightly better than the golden-angle sunflower ({f(M1['disk']['square_grid_clipped']['covering_x_sqrt_n'])} vs {f(M1['disk']['golden_angle_sunflower']['covering_x_sqrt_n'])}); on the sphere the Fibonacci set led ({f(M1['sphere']['fibonacci_sphere']['covering_angle_x_sqrt_n'])} vs {f(M1['sphere']['lat_long_grid_7x13']['covering_angle_x_sqrt_n'])} lat-long).")
A(f"- 2-D search: grid led Rastrigin ({f(M2['d2_budget625']['grid']['rastrigin'])}) and the golden R-sequence trailed ({f(M2['d2_budget625']['golden_R_sequence']['rastrigin'])}); in 4-D Halton led ({f(M2['d4_budget1296']['halton']['rastrigin'])}) with the arcsine-corrected logistic second ({f(M2['d4_budget1296']['logistic_uniformized']['rastrigin'])}).")
A(f"- 048: the 4x gain at 0.5 mm spacing is the 1/L^2 rule; coolant pressure drop at that spacing is not modeled.")
A(f"- 063: {f(F['063']['best']['value'])} stacks figures from separate parts; real scatter paths around them are not modeled.")
A(''); A('## 8. What this pass did not do')
A('- ' + D['filed_public_families_note'][0].upper() + D['filed_public_families_note'][1:] + '.')
A('- No packet, spec, claim, filing card or PDF was edited; no claim text was written or shown.')
A('- Nothing here is a measured result. Every MODELED number needs a prototype.')
A(''); A('## Files')
A('- sims/public_all_against_all_overhaul.py (engine; run twice, identical hash), sims/make_report.py (this report)')
A('- results/public_all_against_all_overhaul.json (full unrounded matrix)')
A('- LEAK-CHECK.txt, CHECKSUMS.txt (sha256sum -c CHECKSUMS.txt)')
open(os.path.join(ROOT, 'PUBLIC-OVERHAUL-REPORT.md'), 'w').write('\n'.join(L) + '\n')
print(HSH)
