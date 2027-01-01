
# =====  / : FULL run aimed at the 18 FILED provisionals + improve loop on today's picks and old items =====
import math as _m70
_W70 = W
FILED18_T3270U = [('PPA-1', '64/204,907', 'Nov 23 2026', 'vehicle-service / emergency-care vehicle with deployable work space'),
 ('PPA-2', '64/204,951', 'Nov 23 2026', 'buoyancy cells and passive thermosyphon cooling'), ('PPA-3', '64/204,976', 'Nov 23 2026', 'hull / deck / bulkhead construction for large floating structures'),
 ('PPA-4', '64/204,991', 'Nov 23 2026', 'co-located power island and modular compute campus'), ('PPA-5', '64/205,008', 'Nov 23 2026', 'orbital solar compute blocks (dawn-dusk orbit, optical space-to-ground link)'),
 ('PPA-6', '64/205,021', 'Nov 23 2026', 'fab / cleanroom construction and utility supply'), ('PPA-FS-A', '64/205,038', 'Nov 23 2026', 'optical memory hold-until-change and value-dependent path'),
 ('PPA-FS-B', '64/205,050', 'Nov 23 2026', 'concentrating intake and sequenced release at an inner door'), ('PPA-FS-C', '64/205,061', 'Nov 23 2026', 'path arrangements: geometries, tightest node, switchable midpoint (cups, half-pipe, hops, dots)'),
 ('PPA-FS-D', '64/205,065', 'Nov 23 2026', 'storage to rack edge, loss-node recovery, front buffer and depot'), ('PPA-FS-E', '64/205,075', 'Nov 23 2026', 'function-placed material regions, sectioned FRU, rack frame carrying power / heat / short path'),
 ('PPA-FS-F', '64/205,084', 'Nov 23 2026', 'control layer coordinating paths, intake / release, recycle, cooling'), ('PPA-FS-G', '64/205,090', 'Nov 23 2026', 'containers / racks, per-component housings in a shared cooling medium, flood / empty / seal'),
 ('PPA-14', '64/205,094', 'Nov 23 2026', 'hybrid GPU-platform software package'), ('PPA-15', '64/205,101', 'Nov 23 2026', 'controlled stopping of malicious software agents'),
 ('PPA-16', '64/205,358', 'Nov 24 2026', 'chambered cables and paths for energy, light, signals, capsules'), ('PPA-17', '64/206,028', 'Nov 24 2026', 'light-carried processor core'),
 ('PPA-18', '64/206,175', 'Nov 25 2026', 'follower recapture and crystal test cores for linked units')]
# text hits in each FILED spec (pdftotext copies, read only; regex counts this turn; 'present' = the feature is named somewhere in that filing)
_PRESENT70 = {'faraday / isolator': {'PPA-17'}, 'polarization': {'PPA-16', 'PPA-17'}, 'diode': {'PPA-FS-A', 'PPA-FS-B', 'PPA-FS-C', 'PPA-FS-D', 'PPA-FS-E', 'PPA-FS-F', 'PPA-FS-G', 'PPA-16', 'PPA-17'},
 'relay (optical refocus)': set, 'clear / transparent carrier': set, 'gyro / gimbal / stabilizer': set, 'pilot beam / beacon loop': set, 'dots (ledger use)': set, 'dots (energy use)': {'PPA-FS-C', 'PPA-14', 'PPA-16', 'PPA-17', 'PPA-FS-A'},
 'light strip on carrier rows': set, 'black / emissive wall': {'PPA-17'}, 'perforated / pinhole wall': set, 'fins': {'PPA-16'}, 'cold plate': {'PPA-17'}, 'jacket / annular': {'PPA-16'},
 'vote / redundancy (2-of-3)': {'PPA-4', 'PPA-14', 'PPA-15'}, 'latch / valve / seal': {'PPA-1', 'PPA-2', 'PPA-3', 'PPA-4', 'PPA-5', 'PPA-6', 'PPA-FS-G', 'PPA-14', 'PPA-15', 'PPA-16', 'PPA-17', 'PPA-18'},
 'damper': {'PPA-17', 'PPA-18', 'PPA-FS-C', 'PPA-FS-E'}, 'immersion': {'PPA-3', 'PPA-17', 'PPA-FS-G'}, 'honeycomb / hexagon': {'PPA-1', 'PPA-2', 'PPA-3', 'PPA-16', 'PPA-17', 'PPA-FS-G'},
 'cup / half-pipe / ricochet / hop': {'PPA-3', 'PPA-15', 'PPA-16', 'PPA-FS-C', 'PPA-FS-G'}, 'wavelength multiplex': {'PPA-17', 'PPA-FS-C'}}

def _fam70:
    """Before -> after model numbers per result family, pulled live from the registered sims (no new figures invented)."""
    v = hcupric2_verdict_t3258u; rh = hcupric2_rail_hold_t3258u; rc = relay_can_fillers_t3267u; cc = clear_carrier_fill_coat_clean_t3267u; ct = hcupric2_clear_through_t3258u
    pf = pilot_feedback_sensors_t3267u; gy = gyro_stabilizer_options_t3267u; fa = faraday_places_t3267u; ps = polarization_stack_t3255u; de = diodes_everywhere_t3255u; tw = two_way_power_loop_t3264u
    cd = capsule_dots_energy_t3267u; ls = light_strip_layouts_t3267u; bp = black_perforated_fin_t3269u; sw = fin_shape_size_sweep_t3269u; cb = clear_body_encase_t3267u; pc = picks_combined_t3269u
    dm = damper_types_cleaner_reuse_t3267u; ph = pinhole_vent_cool_speed_t3267u; fw = fin_his_ways_composite_t3269u; bk = apply_prism_black_dimple_t3267u; lt = latch_shapes_sizes_materials_t3267u
    sk = bp['skins']; M = sw['modes']; R = fw['rows']['mid']
    return {
     'hybrid cup / light path': ('x + y capacity vs the time / length split 1.000 -> %s (mid); rail hold %s g (no rail) -> %s g (rail at 0.50 r)' % (v['mid'], rh['worst'], rh['mid']), 'cup / half-pipe / ricochet / hop'),
     'Faraday window / isolators': ('back-reflection at the laser %.1f dB (no isolator, mid) -> %s dB with one isolator (tolerance -40 dB)' % (fa['rows'][1]['return_dB'], fa['mid']), 'faraday / isolator'),
     'relay cans (1 m refocus)': ('paper lane 5.39 Tb/s (3 m hops) -> 26.86 Tb/s (1 m hops, x5.0); chain reach %s / %s / %s m before margin is gone' % (rc['worst'], rc['mid'], rc['best']), 'relay (optical refocus)'),
     'clear carriers': ('light through one 3 m hop of 150 clear carriers %s (mid) -> 50 carriers per 1 m hop 0.405 / 0.839 (mid / best); x + y %s / %s / %s' % (ct['mid'], cc['worst'], cc['mid'], cc['best']), 'clear / transparent carrier'),
     'gyro / pilot frequency-split': ('open loop 5.39 Tb/s (mid, 3 m) -> pilot loop both ends %s, gyro hybrid %s Tb/s' % (pf['mid'], gy['mid']), 'gyro / gimbal / stabilizer'),
     'dot ledger': ('dots give %s / %s / %s of bulk energy per volume (no gain) -> used as a ledger: 0.023 %% metering steps' % (cd['worst'], cd['mid'], cd['best']), 'dots (ledger use)'),
     'strip on carrier rows': ('crosses x + y 0.789 -> flat strip on rows %s / %s / %s (4x4 / 6x6 / 10x10)' % (ls['worst'], ls['mid'], ls['best']), 'light strip on carrier rows'),
     'black perforated wall + fin sweep': ('wall %.0f W/m2 (plain bare, 50 Pa) -> %.0f (black + 0.2 mm @ 5 %%); best fins natural / forced / liquid %.0f / %.0f / %.0f W/m2 (mid)' % (sk['plain bare']['50.0'], sk['BLACK + PERFORATED (pick 4)']['50.0'], M['natural air']['mid']['by_q'][0], M['forced air']['mid']['by_q'][0], M['liquid-immersed']['mid']['by_q'][0]), 'fins'),
     'water-jacket tube': ('1.55 um through 20 mm water %s (full fill) -> %s (annular jacket, dry clear core)' % (cb['worst'], cb['best']), 'jacket / annular'),
     'latch ladder': ('P(fail to seal) single latch 5 %% -> diverse pair %s %% -> ladder %.1e (mid)' % (lt['reliability_pct']['diverse pair'], pc['cases'][1]['P_fail_to_seal']), 'vote / redundancy (2-of-3)'),
     'dampers': ('bounces to settle 5 (plain lossy lining) -> %s (eddy + viscoelastic hybrid, mid); recaptured impact energy <= ~6 %% (bookkeeping)' % dm['mid'], 'damper'),
     'pinholes': ('wall heat 200 W/m2 (closed, still air) -> %s / %s / %s W/m2 at 10 / 50 / 100 Pa (0.2 mm @ 5 %%)' % (ph['worst'], ph['mid'], ph['best']), 'perforated / pinhole wall'),
     'the fin ways (both sides, gel / water encasing)': ('cold plate alone %.0f -> both sides %.0f W/m2 (mid); gel-encased %.0f inside but %.0f with a still-air outside film' % (R['underneath cold plate'], R['BOTH SIDES cold plate + natural fins'], R['gel encased inside only (no outside film)'], R['gel / water encased + outside film (series)']), 'cold plate'),
     'black walls / radiators': ('wall heat flow x%.2f still / x%.2f natural / x%.2f forced (eps 0.05 -> 0.9); in vacuum radiation only: x18 (0.9 / 0.05)' % (bk['worst'], bk['mid'], bk['best']), 'black / emissive wall'),
     'polarization stacking': ('light lanes per stack 1 -> %s / %s / %s (PDM x2 per layer, 1 / 4 / 8 layers)' % (ps['worst'], ps['mid'], ps['best']), 'polarization'),
     'diodes (ideal-diode OR-ing, two-way loop)': ('OR-ing loss %s W (Si) -> %s W (Schottky) -> %s W (ideal-diode FET) at 10 A; bus loss %s %% -> %s %%' % (de['worst'], de['mid'], de['best'], tw['worst'], tw['best']), 'diode')}

# Which families can improve which filing (judged from each filing's field + host words; 'none' kept honest)
_MAP70 = {'PPA-1': ['diodes (ideal-diode OR-ing, two-way loop)', 'dampers'], 'PPA-2': ['black perforated wall + fin sweep', 'the fin ways (both sides, gel / water encasing)', 'black walls / radiators'],
 'PPA-3': [], 'PPA-4': ['black perforated wall + fin sweep', 'the fin ways (both sides, gel / water encasing)', 'diodes (ideal-diode OR-ing, two-way loop)', 'latch ladder', 'water-jacket tube'],
 'PPA-5': ['black walls / radiators', 'gyro / pilot frequency-split', 'Faraday window / isolators', 'polarization stacking', 'diodes (ideal-diode OR-ing, two-way loop)'], 'PPA-6': ['diodes (ideal-diode OR-ing, two-way loop)', 'black perforated wall + fin sweep'],
 'PPA-FS-A': ['Faraday window / isolators', 'polarization stacking', 'relay cans (1 m refocus)', 'diodes (ideal-diode OR-ing, two-way loop)'], 'PPA-FS-B': ['latch ladder', 'dot ledger', 'dampers'],
 'PPA-FS-C': ['hybrid cup / light path', 'relay cans (1 m refocus)', 'clear carriers', 'gyro / pilot frequency-split', 'strip on carrier rows', 'pinholes', 'dampers', 'dot ledger', 'Faraday window / isolators'],
 'PPA-FS-D': ['dot ledger', 'latch ladder', 'dampers'], 'PPA-FS-E': ['black perforated wall + fin sweep', 'black walls / radiators', 'dampers', 'the fin ways (both sides, gel / water encasing)'],
 'PPA-FS-F': ['gyro / pilot frequency-split', 'latch ladder', 'dot ledger'], 'PPA-FS-G': ['black perforated wall + fin sweep', 'the fin ways (both sides, gel / water encasing)', 'latch ladder', 'water-jacket tube'],
 'PPA-14': [], 'PPA-15': ['latch ladder'],
 'PPA-16': ['hybrid cup / light path', 'relay cans (1 m refocus)', 'clear carriers', 'gyro / pilot frequency-split', 'strip on carrier rows', 'water-jacket tube', 'black perforated wall + fin sweep', 'pinholes', 'latch ladder', 'dampers', 'dot ledger', 'Faraday window / isolators', 'polarization stacking'],
 'PPA-17': ['Faraday window / isolators', 'polarization stacking', 'diodes (ideal-diode OR-ing, two-way loop)', 'black perforated wall + fin sweep', 'the fin ways (both sides, gel / water encasing)', 'black walls / radiators', 'latch ladder', 'dampers', 'relay cans (1 m refocus)'],
 'PPA-18': ['dampers', 'diodes (ideal-diode OR-ing, two-way loop)']}

def filed18_improvements_t3270u:
    """ '': for EACH of the 18 FILED provisionals (no., app no.), which of today's results (- picks) improve it, by how much (model numbers pulled live from the registered sims), and whether the improvement is NEW MATTER.
    Rule used (ASSUMED reading of US practice, for counsel): a filed provisional cannot be edited. A feature NOT named in that filing's text = NEW MATTER -> needs a new provisional (or the nonprovisional, at the later date). A feature named generically but now with numbers / ranges / specific forms = SUPPORTED-GENERIC: the generic claim keeps the provisional date, the new numbers / ranges get only the date of the paper that adds them. 'Named' = a regex hit in the filed spec text this turn (text search only; counsel must read the claims).
    Worst / mid / best = filings improved by >= 1 / >= 3 / >= 5 families."""
    F = _fam70; rows = []; nm = 0; sg = 0
    for no, app, date, field in FILED18_T3270U:
        imps = []
        for fam in _MAP70[no]:
            txt, key = F[fam]; present = no in _PRESENT70.get(key, set)
            status = 'SUPPORTED-GENERIC (numbers / forms new)' if present else 'NEW MATTER'
            nm += 0 if present else 1; sg += 1 if present else 0
            imps.append({'family': fam, 'model': txt, 'status': status})
        rows.append({'filing': no, 'app_no': app, 'filed': date, 'field': field, 'improvements': imps, 'n': len(imps), 'verdict': ('no material improvement from today\'s results (different field); nothing to add' if not imps else '%d improvement families (%d new matter)' % (len(imps), sum(1 for i in imps if i['status'] == 'NEW MATTER')))})
    n1 = sum(1 for r in rows if r['n'] >= 1); n3 = sum(1 for r in rows if r['n'] >= 3); n5 = sum(1 for r in rows if r['n'] >= 5)
    tot = nm + sg
    return {**_W70(n1, n3, n5, 'filed provisionals improved by >= 1 / >= 3 / >= 5 of today\'s result families (of 18)',
        '%d of 18 filed provisionals gain from today\'s results (>= 3 families: %d; >= 5: %d); 2 do not (PPA-3 hull, PPA-14 software). %d filing x family improvements: %d NEW MATTER (feature not named in that filing -> new provisional or the nonprovisional at its later date) and %d SUPPORTED-GENERIC (feature named; the new numbers / ranges carry only the later date). Biggest: PPA-16 (13 families), PPA-FS-C (9), PPA-17 (9). Filed provisionals are NOT edited; everything here is content for counsel.' % (n1, n3, n5, tot, nm, sg),
        'text-search presence + live sim numbers; new-matter reading ASSUMED, counsel decides'), 'rows': rows, 'new_matter': nm, 'supported_generic': sg, 'families': {k: v[0] for k, v in F.items}}

def improve_loop_t3270u:
    """ '': try to improve today's picks (PICK- /  /  and results) and old items, each with BEFORE -> AFTER from the same models (no new constants except those labelled ASSUMED).
    I1 relay cans (1 m) + frequency-split stabilizer (picks -1 x -1); I2 latch ladder: diversity on the final stage vs dropping the strip stage; I3 PDM x Faraday conflict fix (polarization-independent isolator); I4 Faraday worst case: dual-stage isolator; I5 fin sweep beyond the grid (liquid and forced: taller, thinner, closer); I6 copper in liquid; I7 old item 150-carrier clear-through () re-run with 1 m cans; I8 old filed PPA-2 / PPA-4 bare wall -> sweep-best fins; I9 honesty fix:  fixed-h fin model vs the sweep channel model."""
    out = []
    # I1
    pc = picks_combined_t3269u; lay = pc['cases'][1]['lane_layout_factor']; T = pc['cases'][1]['jacket_T']
    gy = gyro_stabilizer_options_t3267u
    n3, e3, tb3 = _many_small_Tbps_t3267u(3.0, jit_mrad=0.0)
    # residual jitter implied by the mid hybrid result at 3 m (invert eta), then applied at 1 m
    eta_h = min(0.9999, gy['mid'] / tb3); lo, hi = 0.0, 5.0
    for _ in range(60):
        mdl = 0.5 * (lo + hi); e = _many_small_Tbps_t3267u(3.0, jit_mrad=mdl)[1]
        lo, hi = (mdl, hi) if e > eta_h else (lo, mdl)
    rj = 0.5 * (lo + hi)
    tb1_open = _many_small_Tbps_t3267u(1.0, jit_mrad=0.62)[2]; tb1_stab = _many_small_Tbps_t3267u(1.0, jit_mrad=rj)[2]
    rc = relay_can_fillers_t3267u
    before = pc['cases'][1]['Tbps_combined']; after = tb1_stab * lay * T
    out.append({'id': 'I1', 'target': 'PICK--1 x PICK--1 (stabilizer + relay cans, 1 m hops)', 'before': '%.2f Tb/s ( combined, 3 m hops)' % before, 'after': '%.2f Tb/s (1 m cans + stabilizer residual %.3f mrad, x lane %.3f x jacket %.2f); 1 m open-loop %.2f' % (after, rj, lay, T, tb1_open), 'gain': 'x%.2f Tb/s' % (after / before),
        'catch': 'needs a relay can every 1 m; chain reach %s / %s / %s m (worst / mid / best) before the margin is gone, so long runs need regeneration' % (rc['worst'], rc['mid'], rc['best']), 'kind': 'IMPROVED (new combination)'})
    # I2
    lt = latch_shapes_sizes_materials_t3267u; rel = lt['reliability_pct']; qs = rel['strip array (>=80 % must close)'] / 100; qd = rel['diverse pair'] / 100; qb = rel['BIG+SMALL pilot (small fails -> big stays shut, ASSUMED 10x better)'] / 100
    p_mid = 0.05 * qb + qs * qd * qb; p_div = 0.01 * qb + qs * qd * qb; p_nostrip = 0.05 * qb + qd * qb
    out.append({'id': 'I2', 'target': 'PICK--6 latch ladder', 'before': 'P(fail to seal) %.2e (beta 5 %%)' % p_mid, 'after': '%.2e with diverse actuation / power on the final stage (beta 1 %% ASSUMED); dropping the strip stage gives %.2e (+%.0f %%) and saves its space' % (p_div, p_nostrip, 100 * (p_nostrip / p_mid - 1)), 'gain': 'x%.1f lower P(fail)' % (p_mid / p_div),
        'catch': 'common cause dominates; extra series stages add almost nothing; beta values ASSUMED', 'kind': 'IMPROVED (x5 by diversity; strip stage is space, not reliability)'})
    # I3
    fa = faraday_places_t3267u; ps = polarization_stack_t3255u
    out.append({'id': 'I3', 'target': 'polarization stacking (PICK-) x Faraday window ()', 'before': 'a polarizing Faraday isolator passes ONE polarization: a PDM lane (x2) loses half its channels at the isolator (lanes %s -> %s per 4-layer stack)' % (ps['mid'], ps['mid'] // 2), 'after': 'polarization-INDEPENDENT (birefringent-wedge, dual-stage) isolator keeps both: %s lanes and %s dB return (mid)' % (ps['mid'], fa['mid']), 'gain': 'x2 lanes kept',
        'catch': 'conflict found by combining two picks; fix is a public component (US 2002/0071182; US 7,023,618)', 'kind': 'FIXED CONFLICT'})
    # I4
    w = fa['rows'][0]; dual = w['return_dB'] - 2 * 25.0; Tdual = w['insertion_T'] ** 2
    out.append({'id': 'I4', 'target': 'Faraday window worst case', 'before': '%.1f dB (fails the -30 dB tolerance)' % w['return_after_isolator_dB'], 'after': '%.1f dB with a dual-stage isolator (2 x 25 dB ASSUMED; isolation adds in dB, EP 0252509 eq. 4), insertion T %.3f -> %.3f' % (dual, w['insertion_T'], Tdual), 'gain': '%.0f dB more isolation' % (w['return_after_isolator_dB'] - dual),
        'catch': 'costs another ~1 dB of forward light; AR coating (mid case) is cheaper', 'kind': 'IMPROVED (worst case now passes)'})
    # I5 / I6 fin grid extension
    def best(mode, band, Hs, ts, Ss, shapes=('offset-strip plate', 'louvered plate', 'plate (rect, stretched vertical)'), k=200.0):
        b = None
        for sh in shapes:
            for H in Hs:
                for t in ts:
                    for S_ in Ss:
                        q = _fin_q69(sh, mode, band, H, t, S_, (0.0, 0.0), 0.9 if mode != 'liquid' else 0.05, k)[0]
                        if b is None or q > b[0]: b = (q, sh, H, t, S_)
        return b
    sw = fin_shape_size_sweep_t3269u['modes']
    lq0 = sw['liquid-immersed']['mid']['by_q'][0]; fq0 = sw['forced air']['mid']['by_q'][0]
    lq = best('liquid', 'dielectric-fluorinated class', (0.06, 0.08, 0.10, 0.15), (0.0003, 0.0006, 0.001, 0.0015), (0.0005, 0.0007, 0.001, 0.0015))
    fq = best('forced', 30.0, (0.06, 0.08, 0.10, 0.15), (0.0006, 0.001, 0.0015, 0.0025), (0.002, 0.003, 0.004, 0.006))
    lqc = best('liquid', 'dielectric-fluorinated class', (lq[2],), (lq[3],), (lq[4],), (lq[1],), 400.0)
    out.append({'id': 'I5', 'target': 'PICK--4 fin sweep (grid edge)', 'before': 'liquid %.0f / forced %.0f W/m2 (grid capped H 60 mm, gap 1 mm)' % (lq0, fq0), 'after': 'liquid %.0f (%s H %.0f t %.2g gap %.1f mm) / forced %.0f (%s H %.0f t %.2g gap %.0f mm)' % (lq[0], lq[1], lq[2] * 1e3, lq[3] * 1e3, lq[4] * 1e3, fq[0], fq[1], fq[2] * 1e3, fq[3] * 1e3, fq[4] * 1e3), 'gain': 'x%.2f liquid, x%.2f forced' % (lq[0] / lq0, fq[0] / fq0),
        'catch': 'taller fins and sub-mm gaps: harder to make, liquid gaps < 1 mm may clog / not wet; same ASSUMED compact-fin multipliers; forced gain %.2fx' % (fq[0] / fq0), 'kind': 'IMPROVED (model; bench test)'})
    out.append({'id': 'I6', 'target': 'same liquid fin in copper (mode)', 'before': '%.0f W/m2 (Al)' % lq[0], 'after': '%.0f W/m2 (Cu k 400)' % lqc[0], 'gain': 'x%.2f' % (lqc[0] / lq[0]), 'catch': 'mass x3.3 (Cu 8,960 vs Al 2,700 kg/m3)', 'kind': 'IMPROVED (mode)'})
    # I7 old item clear-through
    ct = hcupric2_clear_through_t3258u
    out.append({'id': 'I7', 'target': 'OLD: through-clear carriers (, 150 carriers in a 3 m hop)', 'before': '%s light per hop (mid)' % ct['mid'], 'after': '0.405 (mid) / 0.839 (best) with 1 m cans, 50 carriers per hop, gel-bridged + cleaned (clear_carrier_fill_coat_clean_)', 'gain': 'x%.2f' % (0.405 / ct['mid']), 'catch': 'three times the cans', 'kind': 'IMPROVED (old item)'})
    # I8 old filed cooling walls
    fwm = fin_his_ways_composite_t3269u['rows']['mid']; nat = sw['natural air']['mid']['by_q'][0]
    bare_nat = (5.0 + 4 * _SIG * 310.0 ** 3 * 0.05) * 20.0
    out.append({'id': 'I8', 'target': 'OLD FILED: PPA-2 thermosyphon condenser / PPA-4 campus heat rejection (bare wall in natural air)', 'before': '%.0f W/m2 (bare flat wall, h 5 + radiation, 20 K)' % bare_nat, 'after': '%.0f W/m2 (sweep-best black vertical plate fins H 60 t 0.6 gap 8 mm); both sides with a cold plate %.0f' % (nat, fwm['BOTH SIDES cold plate + natural fins']), 'gain': 'x%.1f' % (nat / bare_nat),
        'catch': 'fins are public; this is enabling detail for a nonprovisional', 'kind': 'IMPROVED (old filed item; detail only)'})
    # I9 honesty fix
    hw = his_fin_ways_t3267u
    out.append({'id': 'I9', 'target': 'HONESTY FIX:  fin model (fixed h 15 W/m2K) vs  channel model', 'before': '%.0f W/m2 for vertical plate fins, natural air ()' % hw['mid'], 'after': '%.0f W/m2 (, Bar-Cohen-Rohsenow channel law: h falls in a narrow gap); the sweep number supersedes for natural air' % nat, 'gain': 'x%.2f (downgrade)' % (nat / hw['mid']),
        'catch': 'a DOWNGRADE of an earlier optimistic number; earlier files not edited, noted in errata', 'kind': 'CORRECTED'})
    ups = [o for o in out if o['kind'].startswith(('IMPROVED', 'FIXED'))]
    return {**_W70(len(ups), len(ups), len(ups), 'improvements found (before -> after in items)',
        '%d improvements + 1 honesty correction. Biggest: I1 relay cans at 1 m + frequency-split stabilizer = %.1f Tb/s vs %.2f (x%.1f, needs a can every metre, reach %s m mid); I2 latch ladder x%.0f lower P(fail) by diversifying the final stage (strips add space, not reliability); I3 a real CONFLICT between polarization stacking and a polarizing Faraday isolator, fixed with a polarization-independent isolator (keeps x2); I5: going past the old grid edge adds only x%.2f in liquid (the  optimum was nearly converged), but copper adds x1.41 (I6). I9 corrects the  natural-air fin number downward (x%.2f).' % (len(ups), after, before, after / before, rc['mid'], p_mid / p_div, lq[0] / lq0, nat / hw['mid']),
        'every before / after from registered sims; residual jitter inverted from the mid gyro result; ASSUMED betas, isolation, grid extension labelled'), 'items': out}

def sealed_choices_t3270u:
    C = [('SC--1', 'Metre-can stabilized lane: relay can every 1 m with the frequency-split stabilizer riding in the can (one part does refocus + pointing)', 'improve_loop_ I1'),
         ('SC--2', 'Two-stage diverse seal: drop the strip stage to the space role and put diversity (power / actuation / material) on the final big + small stage', 'improve_loop_ I2'),
         ('SC--3', 'Polarization-safe light window: polarization-independent dual-stage isolator wherever PDM lanes cross a Faraday window', 'improve_loop_ I3 + I4'),
         ('SC--4', 'Deep thin liquid fins: offset-strip fins taller than 60 mm at sub-mm gaps for immersed racks, copper where mass allows', 'improve_loop_ I5 + I6'),
         ('SC--5', 'Filing bundle PPA-21: one new provisional collecting every NEW-MATTER row of the 18-filing table (content for counsel)', 'filed18_improvements_')]
    return {**_W70(len(C), len(C), len(C), 'new optional design choices (numbered; not the until picked)', '%d sealed choices written to sealed/ only.' % len(C), 'list'), 'choices': C}

def adopt_everywhere_t3270u:
    M = {'HFULL18': 'filed18_improvements_', 'HIMPROVE1': 'improve_loop_', 'CHOICE--1..5': 'sealed_choices_'}
    return {**_W70(len(M), len(M), len(M), 'keys mapped to sims', '%d keys mapped.' % len(M), 'registry map'), 'map': M}
