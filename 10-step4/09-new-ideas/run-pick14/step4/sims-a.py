
# ======================= : PICK-14 run. //: selected all 6 SC--1..6 and all 8 SC--1..8 with extras (fillers/coatings/cleaners anywhere, gyroscope/self-righting stabilizer,
# prism/angles focus+spread, capsules with dots, the dampener types + cleaners + heat-reuse, + / x / other light-lane layouts, pinholes, hop options, pilot-loop sensors incl. tongue/diode pins/dimples/radio-or-light, clear gels + thin-coat/encase,
# latch shapes/sizes/materials/strips, prism elbows + black walls + gel dimples on the others, the fin ways). All numbers worst/mid/best; ASSUMED inputs labelled; bench tests. No over-unity. =======================
import math as _m67
_W67 = W   # simlib's W(worst, mid, best, unit, verdict, note)
_C0 = 2.99792458e8; _H0 = 6.62607e-34; _KB = 1.380649e-23; _SIG = 5.670374e-8; _G0 = 9.81

def _many_small_Tbps_t3267u(L, D_mm=20.0, jit_mrad=0.5, k=3.0, R=51.2, lam_um=1.55, Wd=4, Hd=4, X=1.0, f_pilot=0.0):
    """Many-small-beams light lane in a Wd x Hd carrier-diameter duct (same law as hcupric2_light_side_). X = waist scale over the diffraction-optimal waist (1 = many smalls, 2/4 = fewer larger)."""
    lam = lam_um * 1e-6; D = D_mm * 1e-3
    w0 = X * _m67.sqrt(lam * L / _m67.pi); wL = _beam_w_t3258u(w0, lam, L); pitch = k * wL
    n = _light_grid_t3258u(Wd * D, Hd * D, pitch); eta = _m67.exp(-((jit_mrad * 1e-3 * L) / wL) ** 2)
    return n, eta, n * (1 - f_pilot) * R * eta / 1000.0

def relay_can_fillers_t3267u(L_long=3.0, L_short=1.0, run_m=30.0, margin_dB=(20.0, 30.0, 40.0), r_surf=(0.04, 0.005, 0.002), r_matched=(0.04, 0.001, 0.0001), a_can=(0.02, 0.01, 0.005),
                             f_dirt=(0.02, 0.005, 0.001), kappa=2.0, surfaces=4, matched_surfaces=(0, 0, 2), D_mm=20.0, jit_mrad=0.5):
    """ (SC--1, relay cans every hop): ''. Each coupling can = a re-collimating lens pair, %d air-glass surfaces + body absorption a_can.
    FILLER = index-matched gel/optical-contact between the lens elements and the window (kills the matched surfaces' Fresnel loss, residual r_matched; a sealed gel can also keeps dust out of the inner faces); COATING = AR on the remaining surfaces (r 4 % bare / 0.5 % / 0.2 %);
    CLEANER = a wiper / follower that holds the fouled-area fraction f_dirt down on the OUTER faces (scatter loss = kappa f per outer face, kappa ~ 2 for large particles; the #285 latch-eyelid wiper, #288 cleaner).
    Chain: paper capacity at hop L (many small beams, same law as hcupric2_light_side_) vs reach within the link margin (ASSUMED 20 / 30 / 40 dB): reach = hop x floor(margin / dB loss per can). Light only loses; no regeneration here."""
    rows = []
    cases = ('worst: bare cans + dirty, 20 dB', 'mid: AR 0.5 % + dirt 0.5 %, 30 dB', 'best: AR 0.2 % + gel-matched inner faces + cleaned, 40 dB')
    for i in range(3):
        n_out = 2; n_in = surfaces - n_out
        T_in = ((1 - r_matched[i]) ** n_in) if matched_surfaces[i] else ((1 - r_surf[i]) ** n_in)
        T_out = (1 - r_surf[i]) ** n_out * (1 - kappa * f_dirt[i]) ** n_out
        T_can = T_in * T_out * (1 - a_can[i])
        dB = -10 * _m67.log10(T_can); nmax = int(margin_dB[i] / dB)
        row = {'case': cases[i], 'T_can': round(T_can, 4), 'loss_dB_per_can': round(dB, 3), 'margin_dB': margin_dB[i], 'reach_m_hop_%gm' % L_short: round(nmax * L_short, 1), 'reach_m_hop_%gm' % L_long: round(nmax * L_long, 1)}
        for L in (L_long, L_short):
            n, eta, T = _many_small_Tbps_t3267u(L, D_mm, jit_mrad)
            ncan = int(run_m / L)
            row['hop_%gm' % L] = {'channels': n, 'coupling': round(eta, 3), 'Tbps_paper': round(T, 2), 'cans_in_run': ncan, 'end_to_end_T': round(T_can ** ncan, 4), 'within_margin': ncan * dB <= margin_dB[i]}
        row['Tbps_delivered_%gm_run_hop_%gm' % (run_m, L_short)] = row['hop_%gm' % L_short]['Tbps_paper'] if row['hop_%gm' % L_short]['within_margin'] else 0.0
        row['Tbps_delivered_%gm_run_hop_%gm' % (run_m, L_long)] = row['hop_%gm' % L_long]['Tbps_paper'] if row['hop_%gm' % L_long]['within_margin'] else 0.0
        # break-even per-can transmission so 1 m cans deliver the same end power as 3 m cans: T1^(L_long/L_short) = T3
        row['breakeven_T_can_short_given_long'] = round(T_can ** (L_short / L_long), 4)
        rows.append(row)
    ratio_paper = rows[1]['hop_%gm' % L_short]['Tbps_paper'] / rows[1]['hop_%gm' % L_long]['Tbps_paper']
    return {**_W67(rows[0]['reach_m_hop_%gm' % L_short], rows[1]['reach_m_hop_%gm' % L_short], rows[2]['reach_m_hop_%gm' % L_short], 'metres of 1 m-hop relay chain before the link margin is gone (worst/mid/best = bare+dirty 20 dB / AR 0.5 % + dirt 0.5 %% 30 dB / AR 0.2 %% + gel-matched + cleaned 40 dB)',
        'Relay cans every %g m instead of %g m raise the PAPER lane (mid %.2f -> %.2f Tb/s, x%.1f) but every can loses light: a bare can passes %.3f (%.2f dB), so the chain dies after %.0f m; AR coating alone (0.5 %%) gives %.3f; the filler (index-matched gel on the inner faces) + AR 0.2 %% + a cleaner on the outer faces gives %.4f (%.3f dB) and %.0f m of 1 m hops at 40 dB. Of the three helpers, the COATING is worth the most, the FILLER removes the inner-face loss and keeps dust out, the CLEANER only matters when fouling is high (f_dirt 2 %% costs %.1f %% per can vs %.2f %% at 0.1 %%). Break-even: to deliver the same end power as 3 m cans, 1 m cans must pass at least T3^(1/3) (mid %.4f).'
        % (L_short, L_long, rows[1]['hop_%gm' % L_long]['Tbps_paper'], rows[1]['hop_%gm' % L_short]['Tbps_paper'], ratio_paper, rows[0]['T_can'], rows[0]['loss_dB_per_can'], rows[0]['reach_m_hop_%gm' % L_short], rows[1]['T_can'], rows[2]['T_can'], rows[2]['loss_dB_per_can'], rows[2]['reach_m_hop_%gm' % L_short], 100 * (1 - (1 - kappa * f_dirt[0]) ** 2), 100 * (1 - (1 - kappa * f_dirt[2]) ** 2), rows[1]['breakeven_T_can_short_given_long']),
        'Fresnel + Gaussian optics exact; r, absorption, dirt fraction, margin ASSUMED; no $/W invented; bench test'), 'rows': rows}

def clear_carrier_fill_coat_clean_t3267u(n_ball=1.5, r_surf=(0.04, 0.005, 0.002), r_gel_bridge=0.0005, f_dirt=(0.01, 0.002, 0.0005), kappa=2.0, D_mm=20.0, L_hops=(3.0, 1.0), T_can=(0.841, 0.975, 0.985)):
    """ (SC--2 'pairs well with num 1'): clear AR-coated carriers + relay cans. Per-carrier-surface loss r_eff = r_coat + kappa f_dirt (CLEANER holds f down; the #285 wiper / #288 cleaner). FILLER = a thin index-matched gel film that bridges the touching surfaces between neighbouring carriers
    (removes one of every two air-glass interfaces: residual r_gel_bridge per bridged interface); a moving carrier smears or wears the film (bench: gel life in cycles). Then survival over n carriers = (1-r_eff)^(2 n) (one file of carriers), joint with the can loss every hop, and the capacity figure x + y
    through hcupric2_clear_through_ (1.000 = just alternating light-only and cup carriers). Carriers per hop = L / D (one file). Three options: (worst) uncoated + 1 % fouling, (mid) AR 0.5 % + 0.2 % fouling cleaned, (best) AR 0.2 % + gel bridge + cleaned 0.05 %."""
    out = []
    for i, nm in enumerate(('worst: uncoated 4 % + fouling 1 %', 'mid: AR 0.5 % + dirt 0.2 % (cleaned)', 'best: AR 0.2 % + gel-bridged contacts + dirt 0.05 % (cleaned)')):
        r_eff = r_surf[i] + kappa * f_dirt[i]
        r_pair = (r_gel_bridge + r_surf[i] / 2 + kappa * f_dirt[i] / 2) if i == 2 else None   # bridged: per carrier one free surface (coated) + one bridged interface
        row = {'case': nm, 'r_eff_per_surface': round(r_eff, 5)}
        for L in L_hops:
            n = int(L / (D_mm * 1e-3))
            Ts = (1 - r_eff) ** (2 * n) if r_pair is None else ((1 - (r_surf[i] + kappa * f_dirt[i])) * (1 - r_gel_bridge)) ** n
            Tj = Ts * T_can[i]
            r_eq = r_eff if r_pair is None else 1 - Ts ** (1.0 / (2 * n))      # equivalent per-surface loss giving the same hop transmission
            th = hcupric2_clear_through_t3258u(loss_per_surface=(r_eq, r_eq, r_eq), carriers_in_hop=n, L_hop_m=L, D_mm=D_mm)
            xy = th['x_plus_y_through'][0]
            nhalf = int(_m67.log(0.5) / _m67.log(1 - r_eff) / 2) if r_pair is None else int(_m67.log(0.5) / _m67.log((1 - (r_surf[i] + kappa * f_dirt[i])) * (1 - r_gel_bridge)))
            row['hop_%gm' % L] = {'carriers': n, 'T_carriers': round(Ts, 4), 'T_with_can': round(Tj, 4), 'x_plus_y': round(xy, 3), 'carriers_for_half_power': nhalf}
        out.append(row)
    return {**_W67(out[0]['hop_1m']['x_plus_y'], out[1]['hop_1m']['x_plus_y'], out[2]['hop_1m']['x_plus_y'], 'x + y of the through-clear mode at a 1 m hop (1.000 = alternate light-only and cup carriers): worst / mid / best coating-filler-cleaner stack',
        'Clear carriers + cans: with 1 m cans a file holds %d carriers per hop (vs %d at 3 m), so the through-light survives %.3f (mid: AR 0.5 %% + cleaned) and %.3f (best: AR 0.2 %% + gel-bridged contacts + cleaned) of the light per hop instead of %.3f / %.3f at 3 m. Uncoated or fouled carriers kill it (worst %.1e per hop). So the can and the coating pair well: short hops cut the carriers per hop, the coating cuts the loss per carrier; the gel bridge is the best single filler (it halves the interfaces) but it must survive motion (bench). Cleaning matters once fouling passes about 0.2 %% per surface (kappa f = 0.4 %%, as large as the AR loss itself). x + y: %s (mid, 1 m) vs %s (mid, 3 m).'
        % (out[1]['hop_1m']['carriers'], out[1]['hop_3m']['carriers'], out[1]['hop_1m']['T_carriers'], out[2]['hop_1m']['T_carriers'], out[1]['hop_3m']['T_carriers'], out[2]['hop_3m']['T_carriers'], out[0]['hop_1m']['T_carriers'], out[1]['hop_1m']['x_plus_y'], out[1]['hop_3m']['x_plus_y']),
        'Fresnel + one-file chain exact; coatings, fouling, bridge ASSUMED; bench test'), 'rows': out}

def fill_coat_clean_survey_t3267u(clog=(0.3, 0.1, 0.02), foul_loss=(0.25, 0.10, 0.03), q_seat=(0.15, 0.05, 0.01), seat_fix=(0.7, 0.5, 0.3), R_tim=(0.3, 0.15, 0.05), R_base=1.0):
    """ (SC--1 extra): ''. Each earlier item (picked  /  and the older ones) is checked for a FILLER, a COATING and a CLEANER lever, with a number where a kept sim gives one
    (clog/fouling/seat ASSUMED worst/mid/best), else 'bench'. HELPS = at least one of the three has a stated, bounded benefit. Nothing here adds energy; cleaners recover at most what they collect."""
    T = [  # (thing, filler, coating, cleaner, quantity)
        ('relay coupling cans (SC--1)', 'index-matched gel between lens and window', 'AR on outer faces', 'wiper / eyelid on outer faces', 'bare 0.767 -> 0.987 per can (relay_can_fillers_)'),
        ('clear AR carriers (SC--2)', 'thin gel bridge at carrier contacts', 'AR 0.2-0.5 %', 'wiper at docks', 'half-power carriers per hop x several (clear_carrier_fill_coat_clean_)'),
        ('Faraday optical-diode window (SC--6)', 'index-matched gel on isolator faces', 'AR on both faces', 'window wiper / filter', 'insertion loss 0.7 dB bare -> ~0.1 dB with AR (faraday_places_)'),
        ('rail / half-pipe wall (SC--4, -1)', 'none (solid)', 'low-friction or hard coat', 'debris wiper in slots / pinholes', 'vent area kept: slotted wall loses %.0f / %.0f / %.0f %% of its vent flow to clogging without a cleaner' % tuple(100 * c for c in clog)),
        ('damper lining (SC--5)', 'gel / foam fill (squeeze film)', 'wear-resistant skin keeps e stable', 'cleaner keeps e from drifting with fouling', 'bounces to settle 5 -> 7 if e drifts +0.15 uncleaned (damper_types_cleaner_reuse_)'),
        ('valved sausage neck (SC--2, -5)', 'seat sealant gel / elastomer seat', 'hard / PTFE coat on seat', 'flush / particle trap before the seat', 'fail-to-seal q %.0f / %.0f / %.0f %% -> %.0f / %.0f / %.0f %% with seat cleaning (q x %.1f / %.1f / %.1f ASSUMED)' % (*(100 * q for q in q_seat), *(100 * q * f for q, f in zip(q_seat, seat_fix)), *seat_fix)),
        ('fins / outside film (SC--8)', 'gap-filler between base and fins (TIM)', 'black emissive coat adds radiation (+h_rad)', 'fin cleaning (fouling lowers h)', 'TIM R %.2f / %.2f / %.2f K/W vs base %.1f; fouling costs %.0f / %.0f / %.0f %% of h until cleaned' % (*R_tim, R_base, *(100 * f for f in foul_loss))),
        ('hex getter wall (SC--1)', 'getter paste / PCM in comb cells', 'the getter coat itself; AR not needed', 'bake-out reactivation', 'bench'),
        ('PCM hex cores (SC--6)', 'PCM + graphite flake in the cells (hybrid)', 'encapsulation skin vs leakage', 'none', 'k x1.33 dilute bound (nonsolid_fills_)'),
        ('perforated / breathable flex edges (SC--7)', 'hydrophobic membrane in the holes', 'oleophobic coat (keeps oils out)', 'clog cleaning / back-blow', 'water entry 4.9 kPa at 20 um; clog loss as the rail row'),
        ('hard-skin hex tiles (SC--8)', 'liquid / paste / gel in the cells (non-solid)', 'CVD graphite / BAs skin', 'none', 'k by job in nonsolid_fills_'),
        ('hive bus ideal diodes (SC--3)', 'conformal potting', 'conformal coat vs moisture', 'none', 'bench'),
        ('prism elbows (SC--7)', 'index-matched gel on the prism faces', 'AR on the 2 air faces', 'wiper', 'elbow 0.78 uncoated -> 0.988 AR (light_coat_dimple_fill_)'),
        ('gel microlens dimples (SC--7)', 'the clear gel IS the filler', 'AR / hydrophobic skin', 'wiper keeps lenslets clear', 'f = 2.6-13 mm (light_coat_dimple_fill_)'),
        ('pilot-loop detectors (SC--3)', 'gel between detector and window', 'AR + band-pass coat (less ambient)', 'window wiper', 'SNR: each lost percent of light costs half a percent of angle accuracy (photon-limited)'),
        ('capsule shells / dots (SC--4 extra)', 'dots are the filler; gel in the gaps', 'fade skin on dots / shell', 'degradation cleaner follower #288', 'see capsule_dots_energy_'),
        ('warp-hold / inline cleaner (, )', 'film (the earlier result)', 'film', 'IS the cleaner', 'earlier sims warp_hold_cleaner_, inline_cleaner_ kept')]
    helps = sum(1 for t in T if not all(x in ('none', 'bench') for x in (t[1], t[2], t[3])) and t[4] != '')
    n = len(T)
    return {**_W67(helps, helps, helps, 'earlier items where at least one filler / coating / cleaner lever has a stated effect (of %d checked)' % n,
        'Fillers, coatings and cleaners help at %d of %d checked places. Biggest effects: AR coatings on every air-glass surface (cans, prisms, windows, carriers, detectors); index-matched gel fillers where two surfaces meet; a cleaner where fouling or clogging is a risk (outer optical faces, slots and pinholes, valve seats, fins, damper linings, light-lane windows). No-fit or bench-only: the getter wall (the coat IS the getter), the hive bus diodes (potting only). Cleaners never add energy: a follower recovers at most what it collects (the #288, ).' % (helps, n),
        'qualitative list with the kept sims behind each number; ASSUMED clog / foul / seat fractions'), 'table': [{'thing': t[0], 'filler': t[1], 'coating': t[2], 'cleaner': t[3], 'effect': t[4]} for t in T], 'n_checked': n}

def faraday_places_t3267u(r_surf=(0.04, 0.005, 0.0), n_surf=(30, 30, 30), iso_dB=(25.0, 35.0, 50.0), tol_dB=(-30.0, -40.0, -50.0), loss_dB=(1.0, 0.7, 0.3), r_bare=0.04):
    """ ''. Where an optical isolator (Faraday rotator between polarizers: a one-way light diode; the diodes-everywhere rule ) helps beyond the case window:
    (1) LASER back-reflection: every air-glass surface in the path (cans, AR carriers, windows, prisms) sends a little light back to the laser; the returned fraction is the sum over surfaces (r each, incoherent) x the path round trip; lasers become unstable above a tolerance (public orders -30 / -40 / -50 dB depending on laser type, ASSUMED);
    the isolator knocks the return down by its isolation (25 / 35 / 50 dB, public orders). (2) RETRO-REFLECTOR pilot loop: a far-end retro return must not reach the data lasers. (3) The light-tight window (already picked). (4) Hop relay cans: isolator at the laser end only, not per can. Insertion loss 0.3-1 dB (public orders) counts."""
    rows = []
    for i in range(3):
        rs = r_surf[i] if r_surf[i] > 0 else 0.0005
        Ts = 1 - rs; ret = rs * (1 - Ts ** (2 * n_surf[i])) / (1 - Ts * Ts)    # incoherent back-reflection sum: sum_i r Ts^(2 i) over n surfaces (an upper bound; returns that miss the laser aperture are lower)
        ret_dB = 10 * _m67.log10(ret); after_dB = ret_dB - iso_dB[i]
        rows.append({'case': ('worst', 'mid', 'best')[i], 'surfaces': n_surf[i], 'r_per_surface': rs, 'return_fraction': round(ret, 4), 'return_dB': round(ret_dB, 1), 'laser_tolerance_dB': tol_dB[i], 'unstable_without_isolator': ret_dB > tol_dB[i], 'return_after_isolator_dB': round(after_dB, 1), 'stable_with_isolator': after_dB <= tol_dB[i], 'insertion_loss_dB': loss_dB[i], 'insertion_T': round(10 ** (-loss_dB[i] / 10), 3)})
    return {**_W67(rows[0]['return_after_isolator_dB'], rows[1]['return_after_isolator_dB'], rows[2]['return_after_isolator_dB'], 'dB of back-reflection reaching the laser with an isolator (worst/mid/best; compare to the laser tolerance -30 / -40 / -50 dB)',
        'Faraday isolators help in more places than the case window: a long light lane with 30 surfaces returns at most %.1f dB (worst, bare 4 %% surfaces) / %.1f dB (mid, AR 0.5 %%) of the light to the laser (an upper bound), which is %s the laser tolerance (-30 / -40 dB); with a 25-35 dB isolator at the laser it is %.1f / %.1f dB (%s / %s). Even the best case (AR 0.05 %% on every surface) returns %.1f dB, still above its -50 dB tolerance, so the isolator is needed in every case. So: put ONE isolator at each laser (not one per can), keep it on the retro-reflector pilot return, and keep it in the case window; cost = 0.3-1 dB insertion. It also fits the diodes-everywhere rule. Public art (isolators are standard).'
        % (rows[0]['return_dB'], rows[1]['return_dB'], 'above' if rows[0]['unstable_without_isolator'] else 'below', rows[0]['return_after_isolator_dB'], rows[1]['return_after_isolator_dB'], 'stable' if rows[0]['stable_with_isolator'] else 'unstable', 'stable' if rows[1]['stable_with_isolator'] else 'unstable', rows[2]['return_dB']),
        'incoherent first-order sum; surface count, tolerance, isolation ASSUMED (public orders); bench test'), 'rows': rows}

def gyro_stabilizer_options_t3267u(L=3.0, D_mm=20.0, k=3.0, R=51.2, I_can=4e-5, f_bands=(1.0, 20.0, 250.0), A_mrad=((2.0, 1.0, 0.5), (0.5, 0.3, 0.2), (0.1, 0.05, 0.03)),
                                   H_gyro=(0.002, 0.0176, 0.05), tau_fric=(1e-5, 2e-6, 5e-7), f_iso=(8.0, 5.0, 3.0), f_fsm=(50.0, 200.0, 1000.0), N_gyro=(3.5e-4, 1.7e-4, 2e-5), f_pilot=(2.0, 10.0, 50.0), t_ref=1.0, t_ops=(300.0, 60.0, 10.0), b_gyro=(5e-5, 1e-5, 2e-6), stroke_mrad=(0.3, 1.0, 3.0), pend_len=(0.25, 0.5, 1.0)):
    """ (SC--3, jitter-matched beams): ''. The name the owner was looking for = GYROSCOPE (spinning flywheel with angular momentum H = I w that resists tilt), used as a GYRO-STABILIZED / INERTIALLY STABILIZED PLATFORM (gimbal) or a
    control-moment gyro; also kept: SELF-RIGHTING (pendulum / keel / ball-in-bowl, gravity as the reference), passive spring ISOLATION, ACTIVE rate-gyro + fast steering mirror (FSM, MEMS gyro), SOLID-STATE beam deflector (electro/acousto-optic, no moving parts,  preference, stroke-limited), and the HYBRID (fast gyro + slow optical pilot loop = complementary filter).
    Disturbance: angular wobble of the can mount in 3 bands (1 Hz thermal/tilt drift, 20 Hz structure, 250 Hz carrier-pass), amplitudes ASSUMED. Rigid mount = the disturbance. Spring isolator: transmissibility sqrt((1+(2 z r)^2)/((1-r^2)^2+(2 z r)^2)), r = f/f0, z = 0.1 (resonance amplifies near f0).
    Passive gyro platform (no sensor): the gimbal friction torque tau drifts it at tau/H (rad/s), so the drift over the operating time t_ops (ASSUMED 300 / 60 / 10 s with no reference, capped at 100 mrad = beam lost) = tau t_ops / H, and at frequency f it rejects down to min(A, tau/(I (2 pi f)^2)). Active gyro + FSM: residual A/(1 + f_bw/f) plus gyro angle noise N sqrt(t_ref) plus gyro BIAS drift b t_ops (MEMS bias ASSUMED); only the pilot loop removes the bias. Solid-state deflector: same loop but saturates at its stroke. Self-righting: gravity low-pass (f_p = sqrt(g/ell)/2 pi), a RESONANT amplifier near 0.5-1 Hz, so it is a levelling reference, not a wobble damper.
    Coupling = exp(-(sigma L / w)^2) with sigma the rss residual; Tb/s from the many-small-beam lane law."""
    res = []
    def Tr(f, f0, z=0.1):
        r = f / f0; return _m67.sqrt((1 + (2 * z * r) ** 2) / ((1 - r * r) ** 2 + (2 * z * r) ** 2))
    cases = []
    for c in range(3):
        A = A_mrad[c]; opts = {}
        opts['rigid mount (no stabilizer)'] = [a for a in A]
        opts['spring isolation (passive)'] = [a * Tr(f, f_iso[c]) for a, f in zip(A, f_bands)]
        drift = min(100.0, 1e3 * tau_fric[c] * t_ops[c] / H_gyro[c]); bias = 1e3 * b_gyro[c] * t_ops[c]
        opts['passive gyro platform (flywheel, no sensor)'] = [drift] + [min(a, 1e3 * tau_fric[c] / (I_can * (2 * _m67.pi * f) ** 2)) for a, f in zip(A[1:], f_bands[1:])]
        opts['self-righting (pendulum / keel)'] = [a * Tr(f, _m67.sqrt(_G0 / pend_len[c]) / (2 * _m67.pi), 0.2) for a, f in zip(A, f_bands)]
        sn = 1e3 * N_gyro[c] * _m67.sqrt(t_ref)
        opts['active rate-gyro + fast steering mirror'] = [_m67.hypot(_m67.hypot(a / (1 + f_fsm[c] / f), sn), bias if j == 0 else 0.0) for j, (a, f) in enumerate(zip(A, f_bands))]
        opts['solid-state deflector (stroke-limited, no moving parts)'] = [max(a - stroke_mrad[c], _m67.hypot(_m67.hypot(a / (1 + 10 * f_fsm[c] / f), sn), bias if j == 0 else 0.0)) for j, (a, f) in enumerate(zip(A, f_bands))]
        sn2 = _m67.hypot(1e3 * N_gyro[c] * _m67.sqrt(1.0 / f_pilot[c]), 1e3 * b_gyro[c] / f_pilot[c])
        opts['HYBRID: fast gyro loop + slow optical pilot loop'] = [_m67.hypot(a / ((1 + f_fsm[c] / f) * (1 + f_pilot[c] / f)), sn2) if j == 0 else _m67.hypot(a / (1 + f_fsm[c] / f), sn2) for j, (a, f) in enumerate(zip(A, f_bands))]
        tab = {}
        for nm, r_ in opts.items:
            sig = _m67.sqrt(sum(x * x for x in r_)); n, eta, T = _many_small_Tbps_t3267u(L, D_mm, sig, k, R)
            tab[nm] = {'rss_residual_mrad': round(sig, 4), 'coupling': round(eta, 3), 'Tbps': round(T, 3), 'bands_mrad': [round(x, 4) for x in r_]}
        best = max(tab, key=lambda z: tab[z]['Tbps'])
        # gyro sizing: H needed so friction drift stays under 0.1 mrad per t_ref, flywheel energy (containment)
        Hneed = 1e3 * tau_fric[c] * t_ops[c] / 0.1; Iw = 0.5 * 0.05 * 0.015 ** 2; w_ = H_gyro[c] / Iw; E_fw = 0.5 * Iw * w_ ** 2
        cases.append({'case': ('worst', 'mid', 'best')[c], 'options': tab, 'best_option': best, 'H_needed_for_0.1mrad_drift_over_t_ops_Nms': round(Hneed, 4), 'flywheel_I_kgm2_0.05kg_15mm': Iw, 'flywheel_rpm_at_H': round(w_ * 60 / (2 * _m67.pi)), 'flywheel_energy_J': round(E_fw, 1)})
    tw, tm, tb = (cs['options'][cs['best_option']]['Tbps'] for cs in cases)
    mid = cases[1]['options']
    return {**_W67(tw, tm, tb, 'Tb/s of the best stabilizer option in the many-small-beam lane (worst/mid/best = wobble 2.3/0.62/0.11 mrad rss unstabilized; L %g m)' % L,
        'The thing the owner was thinking of is the GYROSCOPE (spinning mass that resists tilt) used as a gyro-stabilized platform. Honest result: a passive gyro platform helps only at FAST wobble (it rejects 20-250 Hz) but drifts at friction torque / H (%.1f mrad after %.0f s at mid), so it needs a slow reference; rigid mount %.2f Tb/s, spring isolation %.2f, passive gyro %.2f, self-righting %.2f (a resonant levelling reference, NOT a wobble damper), active gyro + fast steering mirror %.2f, solid-state deflector %.2f, and the HYBRID (fast gyro loop + slow optical pilot loop) %.2f Tb/s at mid (best option mid: %s). The gyro (or MEMS gyro) is the FAST half and the pilot beam the SLOW half of a complementary filter; neither alone is best. A flywheel stores energy (about %.0f J at mid sizing): containment matters; the solid-state deflector avoids moving parts but is stroke-limited. No energy is made: the wobble is only removed.'
        % (cases[1]['options']['passive gyro platform (flywheel, no sensor)']['bands_mrad'][0], t_ops[1], mid['rigid mount (no stabilizer)']['Tbps'], mid['spring isolation (passive)']['Tbps'], mid['passive gyro platform (flywheel, no sensor)']['Tbps'], mid['self-righting (pendulum / keel)']['Tbps'], mid['active rate-gyro + fast steering mirror']['Tbps'], mid['solid-state deflector (stroke-limited, no moving parts)']['Tbps'], mid['HYBRID: fast gyro loop + slow optical pilot loop']['Tbps'], cases[1]['best_option'], cases[1]['flywheel_energy_J']),
        'rigid-body + transmissibility + first-order loop rejection; wobble, H, friction, gyro noise, bandwidths ASSUMED; bench test'), 'cases': cases}

def _capture_frac_t3267u(w, a, d, n=120):
    """fraction of a 2-D Gaussian (1/e^2 intensity radius w) captured by a circular aperture of radius a whose centre is offset d (numeric midpoint integration)."""
    if a <= 0: return 0.0
    h = 2 * a / n; s = 0.0
    for i in range(n):
        x = -a + (i + 0.5) * h
        for j in range(n):
            y = -a + (j + 0.5) * h
            if x * x + y * y <= a * a: s += _m67.exp(-2 * ((x + d) ** 2 + y * y) / (w * w))
    return s * h * h * 2 / (_m67.pi * w * w)

def prism_focus_spread_t3267u(L=3.0, D_mm=20.0, k=3.0, R=51.2, lam_um=1.55, jit_mrad=(0.1, 0.25, 0.5, 1.0, 2.0), Xs=None, a_over_pitch=0.5):
    """ (SC--3 extra): ''. Three prism/angle jobs, all kept: (1) ADAPTIVE BEAM SIZE (a zoom/anamorphic prism pair or a beam expander makes the waist X times the diffraction-optimal one: X = 1 many smalls, 2/4 fewer larger):
    scan X continuously for each jitter, channels fall ~ 1/X^2 but coupling rises; (2) RISLEY PAIR (two rotating wedge prisms) to STEER the beam: deflection up to 2 (n-1) alpha (public); (3) RECEIVER 'reverse prism' / beam compressor: a detector with an aperture a captures the Gaussian at offset delta with fraction C(delta); concentrating the light onto a small detector is paid for in field of view (etendue: aperture area x acceptance solid angle is conserved), so FOCUS and SPREAD at the SAME point cannot both be improved,
    but SPREAD at the transmitter (a bigger, more jitter-tolerant beam) and FOCUS at the receiver (capture and refocus the spread, ) is the standard split. The lane aperture is limited to half the beam pitch (a = pitch/2 x a_over_pitch*2) so neighbours do not overlap."""
    lam = lam_um * 1e-6; D = D_mm * 1e-3
    if Xs is None: Xs = [1.0 + 0.25 * i for i in range(0, 25)]
    rows = []
    for j in jit_mrad:
        best = None; fixed = {}
        for X in Xs:
            n, eta, T = _many_small_Tbps_t3267u(L, D_mm, j, k, R, lam_um, 4, 4, X)
            if best is None or T > best[2]: best = (X, n, T, eta)
            if X in (1.0, 2.0, 4.0): fixed[X] = T
        rows.append({'jitter_mrad': j, 'best_X': best[0], 'best_Tbps': round(best[2], 3), 'channels': best[1], 'coupling': round(best[3], 3), 'fixed_X1': round(fixed[1.0], 3), 'fixed_X2': round(fixed[2.0], 3), 'fixed_X4': round(fixed[4.0], 3), 'gain_vs_best_fixed': round(best[2] / max(fixed.values), 3) if max(fixed.values) > 0 else None})
    wL = _beam_w_t3258u(_m67.sqrt(lam * L / _m67.pi), lam, L); pitch = k * wL; a_ap = a_over_pitch * pitch
    cap = []
    for dm in (0.0, 0.25, 0.5, 1.0):
        d = dm * wL
        mm = _m67.exp(-(d / wL) ** 2)               # mode-matched (fibre-type) coupling
        ca = _capture_frac_t3267u(wL, a_ap, d)       # large-area detector capture
        cap.append({'offset_over_w': dm, 'mode_matched_coupling': round(mm, 3), 'aperture_capture': round(ca, 3)})
    risley_deg = lambda alpha_deg, n=1.5: 2 * (n - 1) * alpha_deg
    et = {'compress_x': {M: {'aperture_x': M, 'field_of_view_x': round(1 / M, 3)} for M in (1, 2, 4, 8)}}
    return {**_W67(rows[0]['gain_vs_best_fixed'], rows[2]['gain_vs_best_fixed'], rows[4]['gain_vs_best_fixed'], 'Tb/s gain of an ADAPTIVE beam size (continuous X) over the best fixed X in {1,2,4}: worst-slot = jitter 0.1 mrad, mid-slot = 0.5 mrad, best-slot = 2 mrad',
        'Adaptive beam size (prism zoom): best X and Tb/s by jitter at L = %g m: %s. The adaptive size beats the best fixed choice by %.2f / %.2f / %.2f (0.1 / 0.5 / 2 mrad): it is a modest gain and appears mainly between the fixed steps; the big win is picking X from the jitter (many smalls at low jitter, larger at high). Receiver: a large-area detector aperture (a = %.1f of the beam pitch) captures %.2f of the beam at an offset of 0.5 w where a mode-matched (fibre-type) coupling keeps only %.2f, but the aperture cannot be wider than half the pitch or neighbours overlap, so it widens the jitter tolerance only a little. Etendue: compressing the light x4 shrinks the acceptance field x4; focus and spread at the same point cannot both improve. A Risley pair of two 4 deg wedges (n 1.5) steers up to %.1f deg (public). Prism and angles are a size/field TRADE, not a free gain.'
        % (L, [(r_['jitter_mrad'], r_['best_X'], r_['best_Tbps']) for r_ in rows], rows[0]['gain_vs_best_fixed'], rows[2]['gain_vs_best_fixed'], rows[4]['gain_vs_best_fixed'], a_over_pitch, cap[2]['aperture_capture'], cap[2]['mode_matched_coupling'], risley_deg(4.0)),
        'Gaussian optics + numeric aperture integral exact; jitter, pitch factor ASSUMED; etendue conserved; bench test'), 'adaptive_rows': rows, 'receiver_capture': cap, 'etendue': et, 'lane_aperture_over_pitch': a_over_pitch}
