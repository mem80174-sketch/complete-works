#!/usr/bin/env python3
# Writes VISION-062-FULL-COMBINE-REPORT.md from results/vision_062_full_combine.json. Public material only.
import json, os
H = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(H, '..')
d = json.load(open(os.path.join(B, 'results', 'vision_062_full_combine.json')))
P = d['prior_figures_read_from_VISION_062_HARD_RUN_MODELED']
M1 = d['M1_diamond_stack_cap_chaos_MODELED']; M2 = d['M2_inner_eyes_optics_screens_MODELED']
M3 = d['M3_split_path_multilane_scene_log_stress_MODELED']; M4 = d['M4_power_brain_heat_reuse_MODELED']
def f(x, tag='MODELED'):
    if x is None: return 'n/a'
    if isinstance(x, float):
        s = repr(x)
        if s.endswith('.0'): s = s[:-2] + '.0'
        return f'{s} [{tag}]'
    return f'{x} [{tag}]'
def r6(x): return float(f'{x:.6g}')
L = []; A = L.append
A('# Vision (062 / #385) - full public combine and chaos-search sweep (Dec 11, 2026)')
A('')
A('. Simulation and report only: no packet, spec, claim, card, PDF or permission outside this folder was changed. Public material only. Every result is a paper model and needs a prototype. Tags: [PUBLISHED] printed by a named source, [DERIVED] arithmetic on published or textbook relations, [MODELED] output of sims/vision_062_full_combine.py, [ASSUMED] an input chosen for the sweep.')
A('')
A('Numbers inside configuration names (for example 57 facets, 3 + 3, 0.1 mm layers) and the test distances 1 m and 5 m are labels for [ASSUMED] inputs.')
A('')
A('Builds on VISION-062-HARD-RUN-DEC11. The prior winners were rebuilt inside this run before anything new was added: diamond geometry reproduces ' + str(M1['prior_reproduction_matches']) + ', inner eyes reproduce ' + str(M2['prior_reproduction_matches']) + ', 100,000-frame stress test reproduces ' + str(M3['prior_reproduction_matches']) + ' (same seeds).')
A('')
# ---------- headline ----------
w = M1['winner']; s1 = M1['fixed_variants']['S1 single capped + tip (prior G3b/G3c winner)']
fin = M4['final']
A('## Headline before vs after')
A('')
A('| Item | Before (prior hard run) | After (this run) |')
A('|---|---|---|')
A(f"| Shell layout | single brilliant 57 + 1 cone tip | {M1['winner_name']} |")
A(f"| Cone directions reachable with +/-10 [ASSUMED] deg tilt (share of sphere) | {f(s1['cone_direction_share_with_slew'])} | {f(w['cone_direction_share_with_slew'])} |")
A(f"| Cone tips | {f(s1['cone_tips'])} | {f(w['cone_tips'])} |")
A(f"| Depth error at 1 m (m) | {f(P['depth_1m'])} | {f(w['depth_sigma_m_at_1m_median'])} |")
A(f"| Depth error at 5 m (m) | {f(P['depth_5m'])} | {f(w['depth_sigma_m_at_5m_median'])} |")
A(f"| Average eyes seeing each direction | {f(P['mean_views'])} | {f(w['mean_views_per_direction'])} |")
A(f"| Shell power, average (mW) | {f(P['always_on_mW'])} always on | {f(fin['net_average_mW'])} net, with 3+3 Power Brain, tiered wake-up, reverse-prism sentinels and reuse loops ({f(fin['vs_3480_baseline_x'])}x lower) |")
best = M3['results']
pk = 'P prior 3+3 dual_pooled tau 2.0'
A(f"| Inner eyes | 3 [MODELED winner] | {M2['inner_ranking'][0][1]} |")
f6k = 'F6 full lanes + log fix, 6 inner eyes (3 normal + 3 flipped) tau 2.0'
ms = M3['matched_savings'][[k for k in M3['matched_savings'] if k.startswith('savings 3.66')][0]]
A(f"| False memory at the prior's {f(P['savings'])}x token savings | {f(ms['P prior']['false_memory_hit_rate'])} | {f(ms['F6 ']['false_memory_hit_rate'])} (6 inner eyes + lanes + log fix) |")
A(f"| Slow-creep miss at the same savings | {f(ms['P prior']['slow_creep_miss_rate'])} | {f(ms['F6 ']['slow_creep_miss_rate'])} |")
A(f"| Missed events at the same savings | {f(ms['P prior']['missed_event_rate'])} | {f(ms['F6 ']['missed_event_rate'])} |")
A(f"| Same threshold (2.0 sigma): false memory / slow-creep miss / missed / savings | {f(best[pk]['false_memory_hit_rate'])} / {f(best[pk]['slow_creep_miss_rate'])} / {f(best[pk]['missed_event_rate'])} / {f(best[pk]['net_savings_x_vs_no_memory'])}x | {f(best[f6k]['false_memory_hit_rate'])} / {f(best[f6k]['slow_creep_miss_rate'])} / {f(best[f6k]['missed_event_rate'])} / {f(best[f6k]['net_savings_x_vs_no_memory'])}x |")
A(f"| Shared scene log recalled tile-frames | {f(P['recalls'])} | {f(best[f6k]['library_recall_tile_frames'])} (precision {f(best[f6k]['recall_precision'])}, returning-background tile hit rate {f(best[f6k]['returning_background_tile_hit_rate'])}) |")
A('')
# ---------- M1 ----------
A('## 1. Diamond stacking, orientation, capping, golden ratio / Fibonacci and chaos placement')
A('')
a1 = M1['assumptions_ASSUMED']
A(f"Shell radius {f(a1['shell_radius_m'],'ASSUMED')} m, cone tip telephoto half-angle {f(a1['telephoto_half_angle_deg'],'ASSUMED')} deg plus {f(a1['slew_extra_deg'],'ASSUMED')} deg tilt, {f(a1['face_power_mW'],'PUBLISHED')} mW per face (mid of IMX636 50-70 mW [PUBLISHED]), sleeping face {f(a1['sleep_leak_mW'],'ASSUMED')} mW, wake duty {f(a1['tiered_duty_quiet'],'ASSUMED')} quiet / {f(a1['tiered_duty_busy'],'ASSUMED')} busy over a {f(a1['wake_zone_share'],'ASSUMED')} zone. Sentinels are the smallest greedy set of wide faces that still sees every test direction; they stay on, the rest sleep until woken. Spaced doubles sit {f(a1['spaced_offset_m'],'ASSUMED')} m apart. phi = {f(a1['phi'],'DERIVED')}, golden angle {f(a1['golden_angle_rad_DERIVED'],'DERIVED')} rad.")
A('')
A('| Layout | Faces | Cone tips | Sphere seen | 2+ views | Mean views | Depth 1 m (m) | Depth 5 m (m) | Cone share with tilt | Raw always-on (mW) | Sentinels | Managed quiet (mW) | Managed busy (mW) |')
A('|---|---|---|---|---|---|---|---|---|---|---|---|---|')
rows = list(M1['fixed_variants'].items()) + [('R* ring best, ' + r['sampler'], r) for r in M1['ring_best_per_sampler_full']]
for k, s in rows:
    A(f"| {k} | {f(s['faces'])} | {f(s['cone_tips'])} | {f(s['sphere_seen_share'])} | {f(s['stereo_share_2plus_views'])} | {f(s['mean_views_per_direction'])} | {f(s['depth_sigma_m_at_1m_median'])} | {f(s['depth_sigma_m_at_5m_median'])} | {f(s['cone_direction_share_with_slew'])} | {f(s['raw_always_on_mW'])} | {f(s['sentinel_faces'])} | {f(s['managed_quiet_mW'])} | {f(s['managed_busy_mW'])} |")
A('')
A('Power-aware ranking (fitness weights in the JSON [ASSUMED]):')
A('')
for r in M1['ranking'][:8]: A(f"- {r['name']}: {f(r['fitness'])}")
A('')
A(f"**Winner: {M1['winner_name']}** - a radial ring of {f(w['params']['M'] if 'params' in w else 0)} small diamonds around the inner eyes, mostly cone-out to the wall with cone-in unit(s) relaying to the inner eyes; golden-angle placement, golden 2-tier sizes, placement tuned by the logistic chaos map. Neither up-down double beat the single diamond on the power-aware score; the spaced double does give better depth at 5 m than the single.")
A('')
A(f"Capped vs uncapped winner: uncapped. Among singles the sharp-apex version scores {f([r['fitness'] for r in M1['ranking'] if r['name'].startswith('S2')][0])} vs capped {f([r['fitness'] for r in M1['ranking'] if r['name'].startswith('S1')][0])}; the winning ring is a hybrid with {f(w.get('n_out_cones'))} uncapped cone-out units and the rest capped cone-in.")
if 'params' in w:
    p = w['params']
    A(f"Its settings: {f(p['M'],'MODELED')} diamonds placed on a golden-angle (Fibonacci) sphere, {f(p['nr'],'MODELED')} ring faces each, cone-out ring tilt {f(p['t_out'],'MODELED')} deg, cone-in ring tilt {f(p['t_in'],'MODELED')} deg, cone-out share rule {p['out_rule']} [MODELED] ({f(w['n_out_cones'],'MODELED')} cone-out units and {f(p['M']-w['n_out_cones'],'MODELED')} cone-in unit(s) feeding the inner eyes), size tiers '{p['size_mode']}' [MODELED], overlap {f(p['overlap'],'MODELED')}, chaos tip jitter {f(p['jitter_deg'],'MODELED')} deg, rotation {f(p['rot'],'MODELED')} rad.")
A('')
A(f"Single-direction cone limit: the old layout reaches {f(s1['cone_direction_share_with_slew'])} of all directions with a cone tip; the winner reaches {f(w['cone_direction_share_with_slew'])} ({f(r6(w['cone_direction_share_with_slew']/s1['cone_direction_share_with_slew']),'DERIVED')}x) with {f(w['cone_tips'])} tips pointing different ways.")
cap = M1['fixed_variants']
A('')
A(f"Capped vs uncapped: single capped + tip {f(cap['S1 single capped + tip (prior G3b/G3c winner)']['cone_direction_share_with_slew'])} cone share vs uncapped {f(cap['S2 single uncapped (sharp crown apex + culet tip)']['cone_direction_share_with_slew'])}; doubles with both cones out (uncapped ends) beat tables-out (capped ends) on depth and cone reach, while capped ends give more wide faces. Spacing the two diamonds 0.05 [ASSUMED] m apart lowers depth error at 5 m from {f(cap['D1 up-down double, both cones out (uncapped ends) / centred']['depth_sigma_m_at_5m_median'])} to {f(cap['D1 up-down double, both cones out (uncapped ends) / spaced']['depth_sigma_m_at_5m_median'])} m.")
A('')
A('Chaos and golden-ratio samplers (same search budget each, 200 [ASSUMED] burn-in steps):')
A('')
for k, v in M1['sampler_summary'].items(): A(f"- {k}: {f(v['evaluations'])} evaluations, best {f(v['best_fitness'])}, median {f(v['median_fitness'])}")
A('')
A('Grid best by unit count (Fibonacci 8, 13, 21): ' + ', '.join(f"{k} {f(v)}" for k, v in M1['grid_best_fitness_by_unit_count'].items()) + f". Fibonacci control vs non-Fibonacci 12 units (fixed alternating layout): 13 units {f(cap['R1 radial alternating cone-in / cone-out, 13 units (Fibonacci), uniform'].get('depth_sigma_m_at_5m_median'))} m vs 12 units {f(cap['R2 radial alternating, 12 units (non-Fibonacci control), uniform'].get('depth_sigma_m_at_5m_median'))} m depth error at 5 m. The golden-angle (Fibonacci) spiral is what spreads the units evenly and the golden 2-tier sizing was picked by the search; this run cannot show that a Fibonacci count by itself helps, since only one non-Fibonacci control (12 units) was tested.")
A('')
# ---------- M2 ----------
A('## 2. Inner eyes, black-and-white eyes, penetrating channel, prisms and screens')
A('')
A('| Inner layout | Eyes | Triads | Screen seen | 2+ views | After worst eye fails | After a whole triad fails | Layer depth error (m) | Latency virtual (ms) | Latency physical screens (ms) | Always-on power (mW) |')
A('|---|---|---|---|---|---|---|---|---|---|---|')
for k, r in M2['inner_eyes'].items():
    A(f"| {k} | {f(r['eyes'])} | {f(r['triads'])} | {f(r['screen_seen_share'])} | {f(r['redundant_2plus_share'])} | {f(r['seen_after_worst_single_eye_failure'])} | {f(r['seen_after_worst_whole_triad_failure'])} | {f(r['layer_depth_sigma_m'])} | {f(r['latency_ms_virtual'])} | {f(r['latency_ms_physical_screens'])} | {f(r['power_mW_always_on'])} |")
A('')
A('Ranking (weights in the script [ASSUMED]): ' + '; '.join(f"{n} {f(s)}" for s, n in M2['inner_ranking']) + '.')
A('')
A(f"**Winner: {M2['inner_ranking'][0][1]}.** Flipped sight is an index remap, {f(0.0,'DERIVED')} ms. The 6-eye layout is the only one that keeps seeing if a whole triad drops out, and it gives the Vision Brain two triads on separate hardware (see section 3).")
A('')
A(f"Black-and-white eyes on the winning shell (no colour filter: {f(M2['monochrome_single_face']['photon_gain_x_ASSUMED'],'ASSUMED')}x light per face, {f(M2['monochrome_single_face']['shot_snr_gain_x_DERIVED'],'DERIVED')}x shot-noise SNR, edges {f(M2['assumptions_ASSUMED']['mono_edge_gain_x'],'ASSUMED')}x sharper):")
A('')
A('| Placement | Mono faces | Colour still seen | Mono seen | Luma SNR gain median (x) | Luma SNR gain worst direction (x) |')
A('|---|---|---|---|---|---|')
for k, r in M2['monochrome_outer'].items():
    A(f"| {k} | {f(r['mono_faces'])} | {f(r['colour_seen_share'])} | {f(r['mono_seen_share'])} | {f(r['luma_shot_snr_gain_median_x'])} | {f(r['luma_shot_snr_gain_min_x'])} |")
A('')
for k, r in M2['monochrome_inner_DERIVED'].items(): A(f"- Inner {k}: luma SNR gain {f(r['luma_snr_gain_x_DERIVED'],'DERIVED')}x, colour eyes left {f(r['colour_eyes'],'DERIVED')}")
A('')
A('Penetrating channel (optional add-on, never passive):')
A('')
pen = M2['penetrating_band_addons']
mm = pen['mmWave 62 GHz radar channel (practical everyday option)']
A(f"- mmWave 62 GHz: band 60 to 64 [PUBLISHED] GHz and {f(mm['bandwidth_GHz_PUBLISHED'],'PUBLISHED')} GHz sweep (TI IWR6843), range resolution {f(mm['range_resolution_m_DERIVED'],'DERIVED')} m, wavelength {f(mm['wavelength_m_DERIVED'],'DERIVED')} m, side resolution at 1 [ASSUMED] m through a 40 [ASSUMED] mm cone horn {f(mm['lateral_resolution_m_at_1m_with_40mm_cone_horn_DERIVED'],'DERIVED')} m. Sees through clothing, plastic, drywall, smoke, dust and fog [ASSUMED general radar behaviour], not metal. This is the practical subsurface layer.")
A(f"- X-ray: needs an active ionizing source, shielding and licensed operation; nothing is seen in ordinary room light. Dose reference: a chest X-ray is about 0.1 mSv [PUBLISHED, RadiologyInfo.org], about 10 days of natural background [PUBLISHED]. Medical or industrial bay only.")
A(f"- MRI: needs a strong static magnet plus gradient and RF coils; it cannot sit inside a 0.05 [ASSUMED] m shell. Treated as an imported data feed co-registered with the outer depth map; no number modeled.")
A('')
A(f"Prism routing on the winning shell (sentinel resolution limit {f(M2['assumptions_ASSUMED']['sentinel_res_limit_mrad'],'ASSUMED')} mrad per pixel; widest funnel that still meets it: {f(M2['reverse_prism_max_funnel'])} faces per sensor):")
A('')
A('| Routing | Faces per sentinel sensor | Sentinel sensors | Sentinel light kept | Sentinel res (mrad/px) | Cone-tip light per colour vs Bayer (x) | Quiet (mW) | Busy (mW) |')
A('|---|---|---|---|---|---|---|---|')
for k, r in M2['prism_routing'].items():
    A(f"| {k} | {f(r['funnel_faces_per_sensor'])} | {f(r['sentinel_sensors'])} | {f(r['sentinel_light_share'])} | {f(r['sentinel_res_mrad_per_px'])} | {f(r['tip_photons_per_colour_channel_vs_bayer_x'])} | {f(r['quiet_mW'])} | {f(r['busy_mW'])} |")
il = M2['illumination_steering']
A('')
A(f"Dark-mode light: one {f(il['flood_full_sphere_mW_ASSUMED'],'ASSUMED')} mW flood vs {f(il['steered_to_wake_zone_mW_MODELED'])} mW steered by reverse prism into the woken zone ({f(il['saving_x_MODELED'])}x less).")
A('')
A('**Winner: hybrid** (reverse prism funnels the sentinel tier onto few sensors; normal 3-way prism only on the woken cone tips). Using the normal prism on every face triples sensors and power.')
A('')
A('| Screen stack | Light reaching back layer | Front-layer crosstalk (px) | Slice margin (x) | Stack depth (mm) | Latency (ms) |')
A('|---|---|---|---|---|---|')
for k, r in M2['screen_thickness'].items():
    A(f"| {k} | {f(r['light_reaching_back_layer'])} | {f(r['worst_front_layer_crosstalk_px'])} | {f(r['slice_separation_margin_x'])} | {f(r['total_stack_mm'])} | {f(r['latency_ms'])} |")
A('')
A('**Winner: thin front layers** (0.1 [ASSUMED] mm). Thickness does not change latency (set by refresh and capture); thin layers pass more light and leak less sideways. A thick back layer costs nothing optically because no light passes through it. Virtual screens (software inner eye) remain the fastest path.')
A('')
# ---------- M3 ----------
A('## 3. Split path (057) + multi-lane (040) + fixed scene log, 100,000-frame adversarial test')
A('')
a3 = M3['assumptions_ASSUMED']
A(f"Same scene and noise seeds as the prior run. New lanes: {a3['lanes']['creep_tile']}; {a3['lanes']['creep_window']}; {a3['lanes']['neighbour']} [ASSUMED designs]. CUSUM k {f(a3['cusum_k'],'ASSUMED')}, h {f(a3['cusum_h'],'ASSUMED')}; lane cost {f(a3['lane_cost_per_tile'],'ASSUMED')} per tile. Scene-log fix: {a3['scene_log_fix']} [ASSUMED]. Six inner eyes: triads share only {f(a3['six_eye_noise']['global_share'],'ASSUMED')} of noise instead of 0.3 [ASSUMED]. A recall counts as served only when the recalled meaning is within 0.5 sigma of the truth; a wrong recall stays a false memory.")
A('')
A('| Config | False memory | Missed events | Slow-creep miss | Onset false memory | Token savings (x) | Recalled tile-frames | Recall precision | Returning-background tile hit rate |')
A('|---|---|---|---|---|---|---|---|---|')
for k, r in M3['results'].items():
    A(f"| {k} | {f(r['false_memory_hit_rate'])} | {f(r['missed_event_rate'])} | {f(r['slow_creep_miss_rate'])} | {f(r['onset_false_memory_rate'])} | {f(r['net_savings_x_vs_no_memory'])} | {f(r['library_recall_tile_frames'])} | {f(r['recall_precision'])} | {f(r['returning_background_tile_hit_rate'])} |")
A('')
A(f"What worked: the 6-eye version (two triads on separate hardware) is the one that cuts slow-creep misses; the new lanes with 3 inner eyes cut false memory but, at matched savings, leave slow-creep misses slightly worse than the prior. The scene-log fix makes the shared log work (0 [MODELED] recalls before, {f(best['A3 + scene-log fix only tau 2.0']['library_recall_tile_frames'])} after on its own), but on its own false memory moves from {f(best[pk]['false_memory_hit_rate'])} to {f(best['A3 + scene-log fix only tau 2.0']['false_memory_hit_rate'])} because a few recalls bring back an old meaning.")
A('')
A('Matched token savings (log interpolation across the threshold sweep; rows where a family does not reach the target are left out, the 6-eye family starts at ' + f(min(v['net_savings_x_vs_no_memory'] for k, v in best.items() if k.startswith('F6'))) + 'x):')
A('')
A('| Savings | Family | False memory | Missed events | Slow-creep miss | Onset false memory |')
A('|---|---|---|---|---|---|')
for sv, fams in M3['matched_savings'].items():
    for fam, v in fams.items():
        if all(v[k] is None for k in v): continue
        A(f"| {sv} [ASSUMED target] | {fam.strip()} | {f(v['false_memory_hit_rate'])} | {f(v['missed_event_rate'])} | {f(v['slow_creep_miss_rate'])} | {f(v['onset_false_memory_rate'])} |")
A('')
# ---------- M4 ----------
A('## 4. 3+3 Power Brain and the public heat / energy reuse loop')
A('')
a4 = M4['assumptions_ASSUMED']
A(f"Wake decisions: one observer misses {f(a4['single_observer_missed_wake'],'ASSUMED')} and false-wakes {f(a4['single_observer_false_wake'],'ASSUMED')} of the time. Rules:")
A('')
for k, v in M4['brain_wake_rules'].items(): A(f"- {k}: false wake {f(v['false_wake'],'DERIVED')}, missed wake {f(v['missed_wake'],'DERIVED')}")
A('')
A(f"Rule used: {a4['wake_rule_used']} (safety first). Brain {f(a4['brain_mW'],'ASSUMED')} mW, quiet tuner x{f(a4['quiet_tuner_factor'],'ASSUMED')} on sentinels, mix {f(a4['mix_quiet'],'ASSUMED')} quiet / {f(a4['mix_busy'],'ASSUMED')} busy.")
A('')
A('Step 6 adds cost on purpose (prism colour on the cone tips, blink cleaners and the micro-lane pump buy image quality, not savings).')
A('')
A('| Step (shell sensors plus support loads) | Average (mW) | vs 3,480 mW (x lower) |')
A('|---|---|---|')
for k, v in M4['ladder'].items(): A(f"| {k} | {f(v['net_average_mW'])} | {f(v['vs_3480_x'])} |")
A('')
q = fin['quiet']; b = fin['busy']
A('| Load | Quiet (mW) | Busy (mW) |')
A('|---|---|---|')
for k in q:
    A(f"| {k} | {f(q[k])} | {f(b[k])} |")
A('')
A(f"Thermodynamics (honest bounds): all electric power ends as heat. At the final mix average {f(fin['mix_average_mW'])} mW, a {f(fin['heat']['delta_T_K'],'ASSUMED')} K usable gradient gives a Carnot limit of {f(fin['heat']['carnot_eff'],'DERIVED')}; even catching all heat at Carnot returns only {f(fin['heat']['carnot_ceiling_all_heat_mW'],'DERIVED')} mW. A real Bi2Te3 module (ZT {f(a4['ZT'],'ASSUMED')}; commercial zone-melted ZT below 1.0 [PUBLISHED]) on {f(a4['teg_heat_share'],'ASSUMED')} of the heat through a {f(a4['harvester_eff'],'ASSUMED')} harvester (LTC3108-class, starts from 20 mV [PUBLISHED]) returns {f(fin['heat']['recovered_mW'])} mW.")
A('')
A('| Gradient case | Usable dT (K) | Carnot | TEG efficiency | Carnot limit, all heat (mW) | Recovered (mW) |')
A('|---|---|---|---|---|---|')
for k, v in M4['heat_recovery_table'].items():
    A(f"| {k} [ASSUMED] | {f(v['delta_T_K'],'ASSUMED')} | {f(v['carnot_eff'],'DERIVED')} | {f(v['teg_eff'],'DERIVED')} | {f(v['carnot_ceiling_all_heat_mW'],'DERIVED')} | {f(v['recovered_mW'])} |")
A('')
A(f"041 hybrid store: the supply can be rated {f(fin['supply_rating_mW'])} mW instead of the busy peak {f(fin['busy_mW'])} mW (cut {f(fin['peak_cut_mW'])} mW). A {f(a4['burst_s'],'ASSUMED')} s busy burst needs {f(fin['store_burst_energy_J'])} J, about {f(fin['supercap_mass_g'])} g of supercapacitor at 6.4 Wh/kg [PUBLISHED, Maxwell BCAP3000 lower printed value]. Cycling that energy costs {f(fin['store_round_trip_loss_mW'])} mW on average (round trip {f(a4['store_round_trip'],'ASSUMED')}).")
A('')
A(f"**Net shell average: {f(fin['net_average_mW'])} mW vs {f(P['always_on_mW'])} mW always on, {f(fin['vs_3480_baseline_x'])}x lower.** Almost all of the cut comes from tiered wake-up, the reverse-prism sentinel funnel and the Power Brain tuner; heat reuse adds well under 1 percent. With {M4['inner_eye_winner']} as physical cameras (500 [ASSUMED] mW each, gated) the full system averages {f(M4['final_with_inner_eyes']['net_average_mW'])} mW.")
A('')
A('Best power grid points: ' + '; '.join(f"funnel {f(r['funnel'])}, {r['rule']}, dT {f(r['dT'],'ASSUMED')} K, cooling {'on' if r['cooling_on'] else 'off'}: {f(r['net_average_mW'])} mW" for r in M4['grid_best_safe']) + '.')
A('')
# ---------- leftovers ----------
A('## 5. Leftovers to watch (exact gaps)')
A('')
ff = M3['results']
fk6 = [k for k in ff if k.startswith('F6') and k.endswith('tau 2.0')]
fk6 = fk6[0] if fk6 else [k for k in ff if k.startswith('F6')][0]
A(f"- Raw always-on power of the winning shell is {f(w['raw_always_on_mW'])} mW vs {f(P['always_on_mW'])} mW ({f(r6(w['raw_always_on_mW']/P['always_on_mW']),'DERIVED')}x); it only wins once the sentinel tier and wake-up are working. Plain tiered wake-up alone on the old single diamond is {f(s1['managed_quiet_mW'])} mW quiet vs {f(w['managed_quiet_mW'])} mW for the winner before the funnel.")
A(f"- Reverse-prism funnel of {f(M2['reverse_prism_max_funnel'])} faces per sensor keeps only {f(M2['prism_routing']['reverse prism funnel on sentinel tier']['sentinel_light_share'])} of sentinel light and sits at {f(M2['prism_routing']['reverse prism funnel on sentinel tier']['sentinel_res_mrad_per_px'])} mrad per pixel, {f(r6(M2['assumptions_ASSUMED']['sentinel_res_limit_mrad']-M2['prism_routing']['reverse prism funnel on sentinel tier']['sentinel_res_mrad_per_px']),'DERIVED')} under the {f(M2['assumptions_ASSUMED']['sentinel_res_limit_mrad'],'ASSUMED')} limit.")
i3 = M2['inner_eyes']['N3 centred (prior winner)']; i6 = M2['inner_eyes'][M2['inner_ranking'][0][1]]
A(f"- Six inner eyes see {f(i6['screen_seen_share'])} of the screens vs {f(i3['screen_seen_share'])} for three ({f(r6(i3['screen_seen_share']-i6['screen_seen_share']),'DERIVED')} less, from extra mounts in the way) and cost {f(i6['power_mW_always_on'])} vs {f(i3['power_mW_always_on'])} mW if always on.")
A(f"- Heat reuse returns {f(fin['heat']['recovered_mW'])} mW while the store round trip costs {f(fin['store_round_trip_loss_mW'])} mW; the store earns its place by cutting the supply peak, not by saving energy. Micro-lane cooling and the TEG fight over the same gradient.")
for k in [pk, fk6]:
    dg = ff[k].get('missed_slow_creep_detail') or []
    if dg:
        lv = [x['level_sigma_when_stale_max'] for x in dg]; sfr = [x['stale_frames'] for x in dg]
        lo = sorted(lv); n1 = sum(1 for x in lv if x <= 1.0)
        A(f"- Slow-creep misses left in {k}: {f(len(dg))} events; {f(n1)} of them peaked at or under 1.0 [ASSUMED] sigma while stale (lowest {f(lo[0])}, the 'matters' line is 0.5 [ASSUMED] sigma) and stayed stale only {f(min(sfr))} to {f(max(sfr))} frames, so most sit at the noise floor." + (f" The level column is the largest object level in those frames, so the {f(len(dg)-n1)} higher readings ({f(max(lv))} max) include other objects in view at the same time." if len(dg) > n1 else ""))
for k in [pk, 'A3 + scene-log fix only tau 2.0', fk6]:
    r = ff[k]; A(f"- {k}: false memory {f(r['false_memory_hit_rate'])}, slow-creep miss {f(r['slow_creep_miss_rate'])}, missed {f(r['missed_event_rate'])}, savings {f(r['net_savings_x_vs_no_memory'])}x, returning-background tile hit rate {f(r['returning_background_tile_hit_rate'])}.")
A(f"- Scene-log recalls are right {f(best[f6k]['recall_precision'])} of the time in the 6-eye run; the rest bring back an old meaning and count as false memory. Returning backgrounds are served from the log for {f(best[f6k]['returning_background_tile_hit_rate'])} of tiles, so most tiles are still recomputed after a return.")
A(f"- The 6-eye family cannot reach savings below {f(min(v['net_savings_x_vs_no_memory'] for k, v in best.items() if k.startswith('F6')))}x in this sweep (its lowest threshold tested was 2.0 [ASSUMED] sigma), so no matched comparison at 3.0 [ASSUMED]x or 2.0 [ASSUMED]x.")
A('- Penetrating X-ray and MRI channels stay optional bays; only the mmWave layer fits the shell.')
A('- Monochrome luma gains and the 1.25 [ASSUMED] edge gain are paper values; a prototype should measure demosaic loss directly.')
A('')
A('## 6. Files')
A('')
A('- sims/vision_062_full_combine.py (deterministic; run twice, identical JSON hash in LEAK-CHECK.txt)')
A('- sims/make_report.py (writes this report from the JSON)')
A('- results/vision_062_full_combine.json')
A('- LEAK-CHECK.txt, CHECKSUMS.txt (sha256sum -c CHECKSUMS.txt)')
A('')
open(os.path.join(B, 'VISION-062-FULL-COMBINE-REPORT.md'), 'w').write('\n'.join(L) + '\n')
print('report lines', len(L))
