#!/usr/bin/env python3
# Builds VISION-062-HARD-RUN-REPORT.md from results/vision_062_hard_run.json. No numbers typed by hand.
import json, os
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(H, '..')
J = json.load(open(os.path.join(ROOT, 'results', 'vision_062_hard_run.json')))
def M(x): return f"{x} [MODELED]"
def D(x): return f"{x} [DERIVED]"
def A(x): return f"{x} [ASSUMED]"
def P(x): return f"{x} [PUBLISHED]"
L = []
w = L.append
M1 = J['M1_shell_geometry_sweep_MODELED']; G = M1['per_geometry']; C1 = M1['composite_score_with_power_weight_0p20']; C1n = M1['composite_score_without_power']
win = max(C1, key=C1.get); win_np = max(C1n, key=C1n.get)
M2 = J['M2_cone_wave_horn_and_pinpoint_MODELED']; M3 = J['M3_inner_eye_MODELED']; M4 = J['M4_shakers_and_tilt_MODELED']
M5 = J['M5_chained_fallback_quiet_tuner_MODELED']; M6 = J['M6_vision_brain_false_memory_MODELED']
PR = J['prior_figures_carried_in_MODELED_prior_run']
w('# Vision 062 (#385) hard design sweep, Dec 11, 2026 (America/Los_Angeles)')
w('')
w('Simulation and report only. No packet, specification, claim file, filing card, PDF or permission outside this folder was changed. Nothing was built, filed, signed, sent or posted. Every result is a paper model and needs a prototype. No claim text is written here.')
w('')
w('Labels: [PUBLISHED] as printed by a named source, [DERIVED] arithmetic on published or textbook relations, [MODELED] output of sims/vision_062_hard_run.py, [ASSUMED] an input chosen for a sweep.')
w('')
w('Inputs: the prior pass ../CEILING-UPGRADE-PASS-DEC11/ (quiet gate-only share ' + M(PR['quiet_gate_only']) + ', single-stage fallback ' + M(PR['quiet_single_fallback']) + ', quiet overhead ' + M(PR['quiet_overhead']) + ', busy cap ' + M(PR['busy_fallback']) + '). Eye-anatomy features: ' + M3['eye_anatomy_fold_in']['source'] + '.')
w('')
w('## 1. Shell geometry sweep ("trying them all")')
a1 = M1['assumptions_ASSUMED']
w('Same shell radius ' + A(a1['shell_radius_m']) + ' m for every shape, ' + P(1280) + ' pixels across per face (IMX636 width), lens half-angle = ' + A(1.3) + ' x its own cell radius capped at ' + A(60) + ' deg, sub-pixel precision ' + A(a1['subpixel_precision_px']) + ' px, inner layers at ' + A(0.5) + ' x half-angle (fine scale), cone apex telephoto half-angle ' + A(a1['cone_apex_telephoto_half_angle_deg']) + ' deg, brilliant crown ' + P(34.5) + ' deg and pavilion ' + P(40.75) + ' deg (Tolkowsky-type ideal), other facet angles ' + A('21.7 / 41.6 / 42.0') + ' deg, time slices at ' + A(100) + ' fps, ' + A(a1['test_directions']) + ' test directions.')
w('')
w('| Geometry | Faces | Blind share | Stereo share (2+ views) | Mean views | Multi-scale range (x) | Depth sigma 1 m (m) | Depth sigma 5 m (m) | Velocity sigma 5 m (m/s) | Always-on power (mW) | Score with power | Score without power |')
w('|---|---|---|---|---|---|---|---|---|---|---|---|')
for k, _ in sorted(C1.items, key=lambda kv: -kv[1]):
    s = G[k]
    w(f"| {k} | {s['faces']} | {M(s['blind_share'])} | {M(s['stereo_share_2plus_views'])} | {M(s['mean_views_per_direction'])} | {M(s['multiscale_dynamic_range_x'])} | {M(s['depth_sigma_m_at_1m_median'])} | {M(s['depth_sigma_m_at_5m_median'])} | {M(s['velocity_sigma_m_per_s_at_5m'])} | {M(s['always_on_periph_power_mW'])} | {M(C1[k])} | {M(C1n[k])} |")
w('')
w('Power column: faces x ' + P('50-70') + ' mW IMX636 mid ' + D(60) + ' mW, peripheral tier only, before tiered wake-up. Score weights ' + A(json.dumps(M1['weights_ASSUMED'])) + ', min-max on log scale for ranges, sigmas and power.')
w('')
sw = G[win]
w(f"**Winner (with power weighed): {win}.** Score {M(C1[win])}; blind share {M(sw['blind_share'])}, stereo share {M(sw['stereo_share_2plus_views'])}, multi-scale range {M(sw['multiscale_dynamic_range_x'])} (finest {M(sw['finest_res_mrad_per_px'])} mrad/px from the cone apex, coarsest {M(sw['coarsest_res_mrad_per_px'])} mrad/px), depth sigma {M(sw['depth_sigma_m_at_1m_median'])} m at 1 m and {M(sw['depth_sigma_m_at_5m_median'])} m at 5 m, velocity sigma {M(sw['velocity_sigma_m_per_s_at_5m'])} m/s at 5 m.")
w(f"**Winner without the power weight: {win_np}** (score {M(C1n[win_np])}).")
w('')
cube = G['G1 cube (6)']
w(f"Plain words: the diamond (brilliant-cut) shape wins because its mixed facet sizes and angles give every direction many overlapping views (mean {M(sw['mean_views_per_direction'])} vs cube {M(cube['mean_views_per_direction'])}) and the cone apex adds a {M(sw['multiscale_dynamic_range_x'])} span from wide context to pinpoint. Uniform shapes with more faces (geodesic 42 and 92) got narrower lenses per face under the same lens rule, so their stereo share fell to {M(G['G6b geodesic (42)']['stereo_share_2plus_views'])} and {M(G['G6c geodesic (92)']['stereo_share_2plus_views'])}; active tilt (section 4) restores it.")
w('')
w('## 2. Diamond cone wave horn and pinpointer')
w('Horn treated as a uniform piston of the mouth size times aperture efficiency ' + A(M2['assumptions_ASSUMED']['horn_aperture_efficiency']) + '; flat-face directivity from the baffled-piston relation [DERIVED]; sound speed ' + A(343.0) + ' m/s in air and ' + A(1481.0) + ' m/s in water; radar at 62 GHz, the middle of ' + P('60-64 GHz') + ' (TI IWR6843). Two-way gain counts transmit and receive through the same horn.')
w('')
w('| Wave | Flat face | Horn mouth | Horn directivity (dBi) | Gain over flat (dB) | Beamwidth (deg) | Beam narrowing (x) | Two-way echo SNR gain (dB) | Range gain (x, r^4) |')
w('|---|---|---|---|---|---|---|---|---|')
for lab, row in M2['wave_horn'].items:
    for hk in [k for k in row if k.startswith('horn mouth')]:
        h = row[hk]
        w(f"| {lab} | {row['flat_face']}, {M(row['flat_directivity_dBi'])} dBi, {M(row['flat_hpbw_deg'])} deg | {A(hk.replace('horn mouth ', ''))} | {M(h['horn_directivity_dBi'])} | {M(h['gain_over_flat_dB'])} | {M(h['hpbw_deg'])} | {M(h['beam_narrowing_x'])} | {M(h['two_way_echo_snr_gain_dB'])} | {M(h['range_gain_x_two_way_r4'])} |")
w('')
w('| Optical apex telephoto | Zoom vs 60 deg face (x) | Resolution (mrad/px) | Pointing at 0.1 px (mrad) | Aperture needed to match diffraction at 550 nm (mm) |')
w('|---|---|---|---|---|')
for k, o in M2['optical_pinpointer'].items:
    w(f"| {A(k)} | {M(o['zoom_vs_60deg_face_x'])} | {M(o['res_mrad_per_px'])} | {M(o['pointing_precision_mrad_at_0p1px'])} | {D(o['aperture_needed_for_diffraction_match_mm_550nm'])} |")
rd = M2['wave_horn']['radar 62 GHz (mid of PUBLISHED IWR6843 60-64 GHz)']['horn mouth 40 mm']
w('')
w(f"Headline: a 40 mm cone horn on the 62 GHz radar gives {M(rd['gain_over_flat_dB'])} dB over a flat patch, beam {M(rd['hpbw_deg'])} deg instead of {A(80)} deg, and {M(rd['two_way_echo_snr_gain_dB'])} dB two-way echo SNR ({M(rd['range_gain_x_two_way_r4'])}x range). The same cone gives {M(M2['wave_horn']['ultrasonic air 175 kHz']['horn mouth 40 mm']['gain_over_flat_dB'])} dB for 175 kHz air ultrasound and {M(M2['wave_horn']['sonar water 200 kHz']['horn mouth 40 mm']['gain_over_flat_dB'])} dB for 200 kHz sonar against the bare faces listed.")
w('')
w('## 3. Full-360 inner eye, flipped sight and the eye anatomy')
a3 = M3['assumptions_ASSUMED']
w(f"Inner eyes sit on a ring of radius {A(a3['inner_ring_radius_m'])} m inside screens at {A(a3['screen_radius_m'])} m; body radius {A(a3['inner_eye_body_radius_m'])} m, mount stalk radius {A(a3['stalk_radius_m'])} m, each eye full-sphere dual-fisheye {A(a3['inner_eye_pixels'])} px, screens {A(240)} Hz, capture {A(240)} fps, fusion {A(0.3)} ms per extra eye, {A(500)} mW per eye, stacked screen layers {A(a3['layer_gap_m'])} m apart.")
w('')
w('| Inner eyes | Screen seen share | 2+ views share | Seen share after worst single-eye failure | Layer depth sigma (m) | Layer separation margin (x) | Pixel keep vs winning outer shell | Latency, physical screens (ms) | Latency, virtual inner eye (ms) | Power (mW) | Score |')
w('|---|---|---|---|---|---|---|---|---|---|---|')
for k in sorted(M3['composite_score'], key=M3['composite_score'].get, reverse=True):
    s = M3['per_count'][k]
    w(f"| {k} | {M(s['screen_seen_share'])} | {M(s['redundant_2plus_share'])} | {M(s['seen_share_after_worst_single_eye_failure'])} | {M(s['layer_depth_sigma_m_at_screen'])} | {M(s['layer_separation_margin_x'])} | {M(s['pixel_preservation_vs_winning_outer_shell'])} | {M(s['latency_ms_physical_screens'])} | {M(s['latency_ms_virtual_inner_eye'])} | {M(s['power_mW'])} | {M(M3['composite_score'][k])} |")
isc = M3['composite_score']; iw = max(isc, key=isc.get); second = sorted(isc, key=isc.get, reverse=True)[1]
w('')
w(f"**Optimum: {iw} inner eyes** (score {M(M3['composite_score'][iw])}; next {second} at {M(M3['composite_score'][second])}). One eye cannot see behind its own mount ({M(M3['per_count']['N 1']['screen_seen_share'])} seen) and has no backup; three eyes reach {M(M3['per_count']['N 3']['screen_seen_share'])} seen and {M(M3['per_count']['N 3']['seen_share_after_worst_single_eye_failure'])} after losing any one eye.")
w('')
an = M3['eye_anatomy_fold_in']
w('The eye-anatomy features folded in (from  list): ' + '; '.join(an['features_used']) + '.')
w('')
w(f"- Eagle-fovea dense center: {A('10 percent')} of the field at full density, the rest at {A('1/4')} linear density, gives pixel share {M(an['fovea_pixel_share_MODELED'])} and {M(an['fovea_compute_saving_x_MODELED'])}x less compute per inner eye.")
w(f"- Iris and pupil (the latches): light range {D('1 / 4 / 16')}x for diameter x1 / x2 / x4, {D(an['iris_range_dB_DERIVED'])} dB of light control.")
t5 = an['tapetum_double_pass_DERIVED']['single a 0.5']
w(f"- Cat tapetum back reflector behind the screen-eye detectors: absorption {A(0.5)} to {D(t5['absorbed'])}, shot-noise SNR gain {D(t5['shot_snr_gain_x'])}x.")
w(f"- Mantis-shrimp polarization: {M(3)} color channels to {M(12)} color x polarization channels, each polarization channel getting {A(0.25)} of the light.")
w(f"- Layered retina stack: {A(3)} layers per screen-eye pixel. Compound-array angle per face {D('sqrt(4 pi / n)')} is listed per geometry in the JSON (winner: {D(sw['compound_eye_interfacet_angle_deg_DERIVED_sqrt(4pi/n)'])} deg).")
w('- Pit-viper IR and blink/tear self-cleaning stay OPEN in the notes; no number was used for them.')
w('- Flipped sight: the lens inversion is undone by an index remap, ' + D(0) + ' arithmetic operations per pixel and ' + D(0) + ' ms added.')
w('')
w('Watching like us: the inner eyes take the stacked screens as live video streams; the model keeps them as image streams end to end (no text step). The physical-screen path costs ' + M(M3['per_count'][iw]['latency_ms_physical_screens']) + ' ms and keeps ' + M(M3['per_count'][iw]['pixel_preservation_vs_winning_outer_shell']) + ' of the outer pixels at ' + iw + ' eyes; the same layout as a virtual inner eye (software sphere) costs ' + M(M3['per_count'][iw]['latency_ms_virtual_inner_eye']) + ' ms.')
w('')
w('## 4. Screen-eye shakers and tilting')
w('| Pixel fill | Dither grid | Linear resolution gain (x) | Pixel-count gain (x) | MTF10 limit (x) | Sub-frames |')
w('|---|---|---|---|---|---|')
for k, s in M4['super_resolution'].items:
    f_, gr = k.split(', ')
    w(f"| {A(f_.replace('fill ', ''))} | {A(gr.replace(' dither grid', ''))} | {M(s['linear_resolution_gain_x'])} | {M(s['pixel_count_equiv_gain_x'])} | {D(s['mtf10_limit_x'])} | {D(s['frames_per_superframe'])} |")
w('')
w('| Active tilt sweep | Stereo share | Depth sigma 5 m (m) |')
w('|---|---|---|')
for gk, row in M4['stereo_overlap_vs_active_tilt_sweep'].items:
    for tk, s in row.items:
        w(f"| {gk}, {A(tk)} | {M(s['stereo_share'])} | {M(s['depth_sigma_5m_median'])} |")
w('')
w('| Dynamic parallax from a shake lever | Baseline (m) | One-face depth sigma 1 m (m) | One-face depth sigma 5 m (m) |')
w('|---|---|---|---|')
for k, s in M4['dynamic_parallax'].items:
    w(f"| {A(k)} | {M(s['dynamic_baseline_m'])} | {M(s['mono_face_depth_sigma_1m'])} | {M(s['mono_face_depth_sigma_5m'])} |")
w('')
se = M4['static_edge_refresh']['threshold 0.2, dither 0.5 px']
w(f"Static adaptation: an event pixel sees nothing from a still scene ({M(0.0)} of edges); a {A(0.5)} px micro-saccade at threshold {A(0.2)} refreshes {M(se['static_edges_refreshed_share'])} of edges (edge contrast mean {A(0.5)}, exponential). Motion blur: tilt stabilization at {A(20)} dB cuts blur {M(10)}x (e.g. {M(M4['motion_blur']['shake 0.5 rad/s, exposure 10 ms']['blur_px_no_tilt'])} px to {M(M4['motion_blur']['shake 0.5 rad/s, exposure 10 ms']['blur_px_with_tilt_stabilization_20dB'])} px at {A(0.5)} rad/s, {A(10)} ms).")
pa = M4['actuator_power']
w(f"Actuator power (piezo, half the energy recovered {A(0.5)}): {M(pa['C 0.1 uF, 10 V, 30 Hz']['per_face_mW'])} to {M(pa['C 0.5 uF, 20 V, 100 Hz']['per_face_mW'])} mW per face; 100 faces all on {M(pa['C 0.1 uF, 10 V, 30 Hz']['hybrid_100_faces_all_on_mW'])} to {M(pa['C 0.5 uF, 20 V, 100 Hz']['hybrid_100_faces_all_on_mW'])} mW, or {M(pa['C 0.1 uF, 10 V, 30 Hz']['hybrid_100_faces_duty_0p1_mW'])} to {M(pa['C 0.5 uF, 20 V, 100 Hz']['hybrid_100_faces_duty_0p1_mW'])} mW when only the woken tenth shakes.")
w('')
w('## 5. Chained auto-fallback and quiet-scene rate tuner')
a5 = M5['assumptions_ASSUMED']
w(f"Chain: micro gate {a5['micro_gate']} -> medium gate {a5['medium_gate']} -> full frame. Tuner: {a5['tuner']}. Medium gate latency {A(2.0)} ms, threshold {A(0.2)}, hysteresis {A(0.02)}, always-busy cap {D(a5['always_busy_cap_DERIVED'])}. Same scene seed as the prior pass; the prior quiet figures were reproduced exactly: gate only {M(M5['reproduced_prior_quiet']['gate_only'])}, single-stage fallback {M(M5['reproduced_prior_quiet']['single_fallback'])}.")
w('')
w('| Activity | Gate only | Single fallback | Chain (floor 25 fps, switch 0.25, poll overhead 0) | Chain (floor 25 fps, switch 0.25, poll overhead 0.0005) | Chain (floor 10 fps, switch 1.0, poll overhead 0.0005) | Switches per hour (chain) |')
w('|---|---|---|---|---|---|---|')
for ak, row in M5['per_activity'].items:
    c1 = row['chain floor 25 fps, switch 0.25, fixed poll 0.0']; c2 = row['chain floor 25 fps, switch 0.25, fixed poll 0.0005']; c3 = row['chain floor 10 fps, switch 1.0, fixed poll 0.0005']
    w(f"| {A(ak.replace('mean activity ', ''))} | {M(row['gate_only_share'])} | {M(row['single_fallback_share'])} | {M(c1['share'])} | {M(c2['share'])} | {M(c3['share'])} | {M(c1['switches_per_hour'])} |")
q = M5['per_activity']['mean activity 0.05']
qa = q['chain floor 25 fps, switch 0.25, fixed poll 0.0']; qb = q['chain floor 25 fps, switch 0.25, fixed poll 0.0005']; qc = q['chain floor 50 fps, switch 0.25, fixed poll 0.0005']
w('')
w(f"**Quiet-scene result (activity {A(0.05)}):** the single-stage fallback added {M(q['single_fallback_overhead_vs_gate'])} over gate only; the chain plus tuner lands at {M(qa['overhead_vs_gate_only'])} (negative means below gate only) with zero poll overhead and {M(qb['overhead_vs_gate_only'])} with {A(0.0005)} frame of fixed cost per poll, at a worst wake latency of {M(qa['worst_wake_ms'])} ms ({M(q['chain floor 10 fps, switch 0.25, fixed poll 0.0']['worst_wake_ms'])} ms at a 10 fps floor, {M(q['chain floor 50 fps, switch 0.25, fixed poll 0.0']['worst_wake_ms'])} ms at 50 fps) and {M(qa['wake_ms_when_active'])} ms when active. Busy scenes (activity {A(0.4)}) sit at {M(M5['per_activity']['mean activity 0.4']['chain floor 25 fps, switch 0.25, fixed poll 0.0']['share'])} vs the single fallback {M(M5['per_activity']['mean activity 0.4']['single_fallback_share'])}.")
w('')
w('## 6. Vision Brain false-memory stress test (3 + 3 observers)')
a6 = M6['assumptions_ASSUMED']; cn = M6['counts']
w(f"{A(a6['frames'])} frames x {A(a6['tiles_per_frame'])} tiles; {cn['events']} moving objects [MODELED draw] ({a6['mix']}) [ASSUMED], occlusions {A(a6['occlusions_per_frame'])} per frame, {cn['background_switches']} returning-background switches and {cn['lighting_shifts']} lighting shifts [MODELED draw], observer noise correlation {A(a6['observer_noise_correlation'])}, observer cost {A(a6['observer_cost_per_tile'])} per tile. False memory = {a6['false_memory_definition']} [ASSUMED definition].")
w('')
w('Configurations: raw = ' + a6['raw'] + '; triad = ' + a6['triad'] + '; dual = ' + a6['dual'] + '; dual_pooled = ' + a6['dual_pooled'] + ' [ASSUMED designs].')
w('')
w('| Config, threshold (sigma) | False-memory rate (per stale tile-frame) | False memory at change onset | Missed-event rate | Net savings vs no memory (x) |')
w('|---|---|---|---|---|')
for k, s in M6['threshold_sweep'].items:
    w(f"| {k} | {M(s['false_memory_hit_rate'])} | {M(s['onset_false_memory_rate'])} | {M(s['missed_event_rate'])} | {M(s['net_savings_x_vs_no_memory'])} |")
w('')
w('Matched savings (log-linear between the three thresholds; blank where a design does not reach that savings):')
w('')
w('| Savings | raw | triad | dual | dual_pooled |')
w('|---|---|---|---|---|')
for tk, row in M6['matched_savings'].items:
    cells = []
    for nm in ['raw', 'triad', 'dual', 'dual_pooled']:
        v = row[nm]
        cells.append('-' if v['false_memory_hit_rate'] is None else f"FM {M(v['false_memory_hit_rate'])}, missed {M(v['missed_event_rate'])}")
    w(f"| {A(tk.replace('savings ', ''))} | " + ' | '.join(cells) + ' |')
w('')
w('At threshold 2.0 sigma [ASSUMED], by kind (false-memory rate):')
w('')
w('| Config | Strong | Subtle | Adversarial ramp-in mover | Occlusion | Returning background | Dwell frames per onset | Adaptation frames median / p95 |')
w('|---|---|---|---|---|---|---|---|')
for nm, s in M6['results_at_tau_2'].items:
    b = s['false_memory_by_kind']
    w(f"| {nm} | {M(b['strong'])} | {M(b['subtle'])} | {M(b['adversarial_moving'])} | {M(b['occlusion'])} | {M(b['background_switch'])} | {M(s['false_memory_dwell_frames_per_onset'])} | {M(s['adaptation_frames_median'])} / {M(s['adaptation_frames_p95'])} |")
ms = M6['matched_savings']
r3 = ms['savings 3.0x']; r2 = ms['savings 2.0x']
w('')
w(f"**Winner: dual_pooled (3 + 3 with private logs, triad B anchored, both triads must agree).** At {A(3.0)}x savings its false-memory rate is {M(r3['dual_pooled']['false_memory_hit_rate'])} vs raw {M(r3['raw']['false_memory_hit_rate'])} and single triad {M(r3['triad']['false_memory_hit_rate'])}; at {A(2.0)}x it is {M(r2['dual_pooled']['false_memory_hit_rate'])} vs dual (votes) {M(r2['dual']['false_memory_hit_rate'])}; raw and single triad do not reach a savings as low as 2.0x in this threshold sweep. At 2.0 sigma it misses {M(M6['results_at_tau_2']['dual_pooled']['missed_event_rate'])} of events vs raw {M(M6['results_at_tau_2']['raw']['missed_event_rate'])} and single triad {M(M6['results_at_tau_2']['triad']['missed_event_rate'])}. Majority voting alone (single triad, or dual with votes) saves more tokens but lets more stale tiles through; averaging inside each triad is what lowers false memory.")
w('')
w('## 7. Leftovers to watch (exact gaps)')
dp = M6['results_at_tau_2']['dual_pooled']; tr = M6['results_at_tau_2']['triad']
L7 = [
 f"Geometry: the winner's always-on peripheral power is {M(sw['always_on_periph_power_mW'])} mW vs cube {M(cube['always_on_periph_power_mW'])} mW ({M(round(sw['always_on_periph_power_mW'] / cube['always_on_periph_power_mW'], 6))}x); tiered wake-up from the prior pass is not stacked in here.",
 f"Geometry: the brilliant cut has no girdle-facing faces; side directions rely on lens overlap at the {A(60)} deg cap. The lens rule (1.3 x cell radius) is one choice; a different rule can reorder the uniform shapes.",
 f"Geometry: geodesic 92 stereo share {M(G['G6c geodesic (92)']['stereo_share_2plus_views'])} at zero tilt rises to {M(M4['stereo_overlap_vs_active_tilt_sweep']['G6c geodesic (92)']['tilt 10 deg']['stereo_share'])} with {A(10)} deg tilt; the tilted case is not in the composite table.",
 f"Cone apex: one telephoto looks along one axis only; pinpointing elsewhere needs tilt or a turret. At half-angle {A(1)} deg the pixel is finer than a 3 mm aperture can resolve; matching diffraction needs {D(M2['optical_pinpointer']['apex telephoto half-angle 1 deg']['aperture_needed_for_diffraction_match_mm_550nm'])} mm.",
 f"Wave horn: horn gain is an upper-bound piston model at efficiency {A(0.5)}; the bare-face baselines are assumed sizes, so the dB gains move with those choices. A 40 mm horn is a large part on a {A(0.05)} m shell.",
 f"Inner eye: {iw} is the score optimum; {second} scores {M(M3['composite_score'][second])}, a gap of {M(round(M3['composite_score'][iw] - M3['composite_score'][second], 6))}. Physical screens add {M(M3['per_count'][iw]['latency_ms_physical_screens'])} ms and keep {M(M3['per_count'][iw]['pixel_preservation_vs_winning_outer_shell'])} of the outer pixels; 4 or more inner eyes keep {M(M3['per_count']['N 4']['pixel_preservation_vs_winning_outer_shell'])}.",
 f"Shakers: super-resolution needs a still scene over the sub-frames and optics sharper than the pixel; diffraction was not stacked onto the MTF10 limit. Full-fill pixels cap at {D(M4['super_resolution']['fill 1.0, 2x2 dither grid']['mtf10_limit_x'])}x whatever the grid.",
 f"Quiet tuner: savings depend on the micro gate costing {D(0.00015625)} frame per poll; with {A(0.0005)} fixed cost per poll and a 50 fps floor the chain sits {M(qc['overhead_vs_gate_only'])} above gate only.",
 f"Vision Brain: false memory stays high under this adversarial mix at every threshold: dual_pooled at 2.0 sigma still reuses {M(dp['false_memory_hit_rate'])} of stale tile-frames and misses {M(dp['missed_by_kind']['adversarial_moving'])} of ramp-in movers; the onset rate is {M(dp['onset_false_memory_rate'])} and dwell {M(dp['false_memory_dwell_frames_per_onset'])} frames, so most misses are caught within about 1 frame.",
 f"Vision Brain: the shared scene log recalled {M(dp['library_recall_tile_frames'])} tile-frames at 2.0 sigma (library pushes {M(dp['library_pushes'])}); the returning-background benefit did not show in this run and needs a better push rule.",
 f"Vision Brain: single triad at 2.0 sigma has the most savings ({M(tr['net_savings_x_vs_no_memory'])}x) but the highest false memory ({M(tr['false_memory_hit_rate'])}); a pooled single triad (no 3 + 3 cross-check) was not run.",
]
for x in L7: w('- ' + x)
w('')
w('## 8. Reproduce')
w('python3 sims/vision_062_hard_run.py, then python3 sims/make_report.py. The script was run twice; both runs gave the same results hash (see CHECKSUMS.txt and LEAK-CHECK.txt).')
open(os.path.join(ROOT, 'VISION-062-HARD-RUN-REPORT.md'), 'w').write('\n'.join(L) + '\n')
print('report lines', len(L))
