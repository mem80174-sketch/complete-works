
# ===== : 14 picks (SC--1..6, SC--1..8) with the extras: sims added Sat Nov 28, 2026 =====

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

def capsule_dots_energy_t3267u(phi_pack=(0.55, 0.64, 0.86), coat_x=(0.20, 0.10, 0.05), gap_fill=(0.0, 0.3, 1.0), basket=(0.10, 0.05, 0.02), R_in_mm=9.5, r_dot_mm=(1.0, 0.5, 0.2), sites=(4, 8, 16), g_intrinsic=1.0):
    """ (SC--4 extra): '.' The capsule dots (#224 fade pill-capsule with tiny bits inside, #253 dots for bits per step, #259 no-fade capsules + dots as a fuel reserve, basket / ribbon shell that holds the dots, ).
    ENERGY PER UNIT VOLUME relative to a plain bulk fill of the same capsule (=1.000): dots of radius r with a coat of thickness x r pack at fraction phi (random loose 0.55, random close 0.64, bimodal / Apollonian 0.86, public packing orders), the coat is not active, the gaps may carry a second energy medium at relative density rho_g (gel / paste, the non-solid fills),
    and a basket / ribbon shell takes volume b. e_rel = (1 - b) [phi (1/(1+x))^3 g + (1 - phi) rho_g], g = intrinsic gain of the dot material over the bulk material (1.0 = none; any g > 1 needs real data, OPEN, not invented).
    Break-even g* = 1 / ((1 - b) [...] ) is reported. OTHER benefits that are NOT energy per volume: (a) METERING, release resolution 1/N dots (N = phi (R/r)^3); (b) CONTAINMENT, one failed dot releases 1/N of the energy; (c) POWER per volume ~ surface/volume = 3/r (x R/r over the bulk capsule); (d) DATA: counting dots gives log2(N+1) levels, distinguishable sites give log2 C(M, N/2) bits per capsule (M sites)."""
    rows = []
    for i, nm in enumerate(('worst: loose pack, thick coat, empty gaps, 10 % basket', 'mid: close pack, 10 % coat, gel gaps at 0.3, 5 % basket', 'best: bimodal 0.86, 5 % coat, same-medium gap fill, 2 % basket')):
        s3 = (1 / (1 + coat_x[i])) ** 3
        core = phi_pack[i] * s3 * g_intrinsic + (1 - phi_pack[i]) * gap_fill[i]
        e = (1 - basket[i]) * core
        N = phi_pack[i] * (R_in_mm / r_dot_mm[i]) ** 3
        M = sites[i]; bits_sites = _m67.log2(_m67.comb(M, M // 2))
        rows.append({'case': nm, 'e_rel_vs_bulk': round(e, 3), 'breakeven_gain_g_needed': round(1 / e, 2), 'dots_N': round(N), 'release_step_pct': round(100 / N, 4), 'containment_one_dot_pct_of_total': round(100 / N, 4), 'power_per_volume_x_vs_bulk': round(R_in_mm / r_dot_mm[i], 1), 'bits_count_levels': round(_m67.log2(N + 1), 1), 'bits_sites_%d' % M: round(bits_sites, 2)})
    return {**_W67(rows[0]['e_rel_vs_bulk'], rows[1]['e_rel_vs_bulk'], rows[2]['e_rel_vs_bulk'], 'energy per capsule volume of dots vs a plain bulk fill (1.000) with NO intrinsic gain (g = 1): worst/mid/best',
        'Capsules with dots do NOT pack more energy per volume by packing alone: %.2f / %.2f / %.2f of a bulk fill (loose-pack thick-coat / close-pack gel-gap / bimodal same-medium), because dots fill at most 74-86 %% of the space and each dot carries a coat. They match the bulk only if the gaps carry the same medium and the coat is thin (best %.2f). They help only if the dot material is itself denser than the bulk material (break-even gain g = %.1f / %.1f / %.2f; real data needed, OPEN). What dots DO give: metering in steps of %.3f %% (mid, %d dots), containment (one failed dot = %.3f %% of the energy), power per volume x%.0f (surface/volume), and data (count levels %.1f bits; %d distinguishable sites %.1f bits per capsule). Fuel on top carriers (#259) keeps these benefits. No energy is created.'
        % (rows[0]['e_rel_vs_bulk'], rows[1]['e_rel_vs_bulk'], rows[2]['e_rel_vs_bulk'], rows[2]['e_rel_vs_bulk'], rows[0]['breakeven_gain_g_needed'], rows[1]['breakeven_gain_g_needed'], rows[2]['breakeven_gain_g_needed'], rows[1]['release_step_pct'], rows[1]['dots_N'], rows[1]['containment_one_dot_pct_of_total'], rows[1]['power_per_volume_x_vs_bulk'], rows[1]['bits_count_levels'], sites[1], rows[1]['bits_sites_8']),
        'packing fractions public; coat, basket, gap medium ASSUMED; intrinsic gain g OPEN (needs data); no energy density or $ invented'), 'rows': rows}

def damper_types_cleaner_reuse_t3267u(v0=(0.5, 0.3, 0.1), m_g=5.0, zeta=(0.15, 0.4, 0.8), zeta_eddy=(0.1, 0.3, 0.5), kappa_piezo=(0.02, 0.10, 0.30), eta_piezo=(0.3, 0.5, 0.7), dT=(5.0, 20.0, 40.0), T_c=300.0, eta_prac=(0.2, 0.3, 0.4), e_drift=(0.25, 0.15, 0.05), e_lining=(0.8, 0.5, 0.3), v_stop_frac=0.05):
    """ (SC--5): '.' the dampener types (record): #184 NOISE DAMPENER (/, near endpoints and on long paths: filtering, shielding, damping),  NOISE DAMPENING IN REVERSE (use the noise to force things),
    #293 HUM / VIBRATION two-way transducers (harvest stray hum into power, or active damping),  mag strips (#263, eddy-current / magnetic damping), #288 ENERGY-DEGRADATION CLEANER (a follower that captures what the degrading energy gives off), and the sealed lossy lining (SC--5). For a carrier of mass m hitting the rail wall at v0 (m = 5 g ASSUMED, OPEN; energy only as a fraction):
    (1) PASSIVE LOSSY LINING: restitution e = 0.8 / 0.5 / 0.3 by material. (2) VISCOELASTIC / GEL squeeze-film (the gel-filled dimples): Kelvin-Voigt, e = exp(-pi z / sqrt(1 - z^2)) for z < 1, z = 0.15 / 0.4 / 0.8; z >= 1 = no bounce. (3) EDDY-CURRENT magnetic damper (non-contact, force ~ v, zero at rest): reduces the approach speed by an equivalent z_eddy and cannot hold the last bit alone; needs a conductive carrier shell.
    (4) PIEZO SHUNT / HARVEST (#293): converts a fraction kappa of the impact energy to electricity (kappa 2 / 10 / 30 %, conversion eta 0.3-0.7 ASSUMED), the rest is heat. (5) ACTIVE noise / vibration cancel (#184 / #293): works on steady hum, NOT on a nonlinear impact (no-fit for the bounce) and costs power. (6) REVERSE noise-force: no damping role here (noted).
    HYBRID = eddy (high speed) + viscoelastic (the last bit). Bounces to settle = bounces until the normal speed is <= %.0f %% of v0. FOULING: debris or oil on the lining drifts e up by e_drift (ASSUMED), CLEANER holds it. HEAT REUSE: the dissipated heat sent through the reuse loop returns at most the Carnot fraction (1 - Tc/(Tc + dT)) x practical (0.2-0.4) of the heat; PIEZO returns kappa x eta directly; BOTH stack and never exceed the energy released ()."""
    def e_kv(z): return 0.0 if z >= 1 else _m67.exp(-_m67.pi * z / _m67.sqrt(1 - z * z))
    def nb(e): return 1 if e <= 1e-9 else max(1, _m67.ceil(_m67.log(v_stop_frac) / _m67.log(e)))
    rows = []
    for i, nm in enumerate(('worst', 'mid', 'best')):
        m = m_g * 1e-3; KE = 0.5 * m * v0[i] ** 2; Cn = 1 - T_c / (T_c + dT[i]); eta_h = Cn * eta_prac[i]
        e_pass = e_lining[i]; e_vis = e_kv(zeta[i]); e_eddy_only = e_kv(zeta_eddy[i]); e_hyb = e_eddy_only * e_vis
        e_piezo = _m67.sqrt(max(0.0, e_lining[i] ** 2 - kappa_piezo[i]))       # piezo shunt removes kappa of the energy on top of the lining loss
        opts = {'passive lossy lining': e_pass, 'viscoelastic / gel squeeze-film': e_vis, 'eddy-current magnetic (alone)': e_eddy_only, 'piezo shunt + lining (harvest)': e_piezo, 'HYBRID eddy + viscoelastic': e_hyb}
        tab = {}
        for k_, e in opts.items:
            n = nb(e) if k_ != 'eddy-current magnetic (alone)' else None
            diss = KE * (1 - e * e)                                 # energy lost at ONE bounce
            if k_ == 'piezo shunt + lining (harvest)': el = KE * kappa_piezo[i] * eta_piezo[i]; heat = diss - KE * kappa_piezo[i]
            else: el = 0.0; heat = diss
            back = el + heat * eta_h
            tab[k_] = {'e_restitution': round(e, 3), 'bounces_to_settle': n if n is not None else 'cannot hold the last bit (force ~ v, zero at rest)', 'lost_first_bounce_uJ': round(1e6 * diss, 2), 'recoverable_uJ_first_bounce': round(1e6 * back, 3), 'recoverable_pct_of_KE': round(100 * back / KE, 3)}
        # cleaner / fouling
        n_clean = nb(e_lining[i]); n_foul = nb(min(0.97, e_lining[i] + e_drift[i]))
        both = {'heat_reuse_only_pct': round(100 * (1 - e_lining[i] ** 2) * eta_h, 3), 'piezo_only_pct': round(100 * kappa_piezo[i] * eta_piezo[i], 3), 'piezo_plus_heat_reuse_pct': round(100 * (kappa_piezo[i] * eta_piezo[i] + (1 - e_lining[i] ** 2 - kappa_piezo[i]) * eta_h), 3), 'KE_uJ': round(1e6 * KE, 1)}
        rows.append({'case': nm, 'v0_m_s': v0[i], 'KE_uJ': round(1e6 * KE, 1), 'carnot_x_practical': round(eta_h, 4), 'options': tab, 'bounces_clean_lining': n_clean, 'bounces_fouled_lining_no_cleaner': n_foul, 'both': both})
    return {**_W67(rows[0]['options']['HYBRID eddy + viscoelastic']['bounces_to_settle'], rows[1]['options']['HYBRID eddy + viscoelastic']['bounces_to_settle'], rows[2]['options']['HYBRID eddy + viscoelastic']['bounces_to_settle'], 'bounces to settle with the HYBRID eddy + viscoelastic damper (worst/mid/best)',
        'Which of the dampener types works best at the rail wall: for SETTLING, the viscoelastic / gel squeeze-film lining wins alone (mid e %.2f, %d bounce(s)), the plain lossy lining needs %d (e %.2f), the piezo shunt barely changes it, and the eddy-current damper is strong at speed but cannot hold the last bit (force ~ v), so the best is the HYBRID (eddy for speed + viscoelastic for the last bit: %d bounce(s) at mid). The active noise damper (#184 / #293) does not help an impact (steady hum only), and noise-in-reverse () has no role here. FOULING: a lining whose e drifts up by 0.15 needs %d instead of %d bounces; the CLEANER (the #288 follower, #285 wiper) holds that. REUSE: the heat-reuse loop returns only %.1f %% of the dissipated heat (Carnot x practical at mid), the piezo shunt returns %.1f %% of the impact energy directly; KEEP BOTH (they stack to %.2f %% of the impact energy at most, mid); at m = 5 g, v = 0.3 m/s the impact energy is only %.0f uJ, so the recovery is for the heat/vibration bookkeeping and wear, NOT a power source. Recovery never exceeds the energy released.'
        % (rows[1]['options']['viscoelastic / gel squeeze-film']['e_restitution'], rows[1]['options']['viscoelastic / gel squeeze-film']['bounces_to_settle'], rows[1]['options']['passive lossy lining']['bounces_to_settle'], rows[1]['options']['passive lossy lining']['e_restitution'], rows[1]['options']['HYBRID eddy + viscoelastic']['bounces_to_settle'], rows[1]['bounces_fouled_lining_no_cleaner'], rows[1]['bounces_clean_lining'], 100 * rows[1]['carnot_x_practical'], rows[1]['both']['piezo_only_pct'], rows[1]['both']['piezo_plus_heat_reuse_pct'], rows[1]['KE_uJ']),
        'impact mechanics + Carnot ceiling; mass (OPEN), z, e, kappa, eta, dT ASSUMED; bench test (restitution vs speed, wear, eddy coupling)'), 'rows': rows}

def _layout_masks_t3267u:
    """Light-lane region shapes in a W x H duct (carrier diameters). Each returns a predicate region(x, y) -> True if the point is light-lane; (x, y) in D units, origin lower-left; b = strip width (D); ang = rotation (deg) of the crossed strips."""
    def ceiling(W_, H_, b, ang): return lambda x, y: y > H_ - b
    def floor(W_, H_, b, ang): return lambda x, y: y < b
    def side1(W_, H_, b, ang): return lambda x, y: x < b
    def sides2(W_, H_, b, ang): return lambda x, y: x < b / 2 or x > W_ - b / 2
    def topbottom(W_, H_, b, ang): return lambda x, y: y > H_ - b / 2 or y < b / 2
    def ring(W_, H_, b, ang): return lambda x, y: x < b / 2 or x > W_ - b / 2 or y < b / 2 or y > H_ - b / 2
    def center(W_, H_, b, ang): return lambda x, y: abs(x - W_ / 2) < b / 2
    def cross(W_, H_, b, ang):
        a = _m67.radians(ang)
        def f(x, y):
            dx, dy = x - W_ / 2, y - H_ / 2
            u = dx * _m67.cos(a) + dy * _m67.sin(a); v = -dx * _m67.sin(a) + dy * _m67.cos(a)
            return abs(u) < b / 2 or abs(v) < b / 2
        return f
    def corners(W_, H_, b, ang): return lambda x, y: (x < b or x > W_ - b) and (y < b or y > H_ - b)
    def Lshape(W_, H_, b, ang): return lambda x, y: x < b / 2 or y < b / 2
    return {'C ceiling strip': ceiling, 'F floor strip': floor, 'S1 one side': side1, 'S2 both sides': sides2, 'TB top + bottom': topbottom, 'R ring (all four walls)': ring, 'K centre column': center, '+ cross (0 deg)': cross, 'X cross (45 deg)': cross, 'L two adjacent walls': Lshape, '4 corners only': corners}

def _carriers_in_t3267u(W_, H_, region, rail=0.0):
    """fcc-layered carrier cross-section sites (disk radius 0.5 D, rows spaced sqrt(2)/2 D, alternate rows shifted 0.5) that stay inside the duct and clear of the light region (disk centre sampled on its rim + centre)."""
    n = 0; j = 0
    while True:
        y = 0.5 + rail + j * (_m67.sqrt(2) / 2)
        if y > H_ - 0.5 - rail + 1e-9: break
        i = 0
        while True:
            x = 0.5 + rail + i + (0.5 if j % 2 else 0.0)
            if x > W_ - 0.5 - rail + 1e-9: break
            pts = [(x, y)] + [(x + 0.5 * _m67.cos(t * _m67.pi / 4), y + 0.5 * _m67.sin(t * _m67.pi / 4)) for t in range(8)]
            if not any(region(px, py) for px, py in pts): n += 1
            i += 1
        j += 1
    return n

def light_strip_layouts_t3267u(sizes=(4, 6, 10), widths=(0.5, 1.0, 1.5, 2.0), angles=(0.0, 15.0, 30.0, 45.0), D_mm=20.0, L_hop_m=3.0, k=3.0, lam_um=1.55, floor_frac=0.2, rail=0.0, grid=0.05):
    """ (SC--6): ' x or other shapes to see best fits'. Light-lane SHAPES in the carrier duct cross-section (W x H carrier diameters): ceiling C, floor F, one side S1, both sides S2, top+bottom TB, ring R, centre column K, + cross, x cross, rotated crosses 15/30 deg, L, 4 corners.
    x = carriers vs a pure cup duct (fcc layered lattice sites that avoid the lane; exact count), y = light channels vs a pure light duct (beam grid points inside the lane; area/pitch^2). Figure of merit x + y with both >= %.0f %% of their pure capacity (1.000 = alternate in time/length). Carriers settle by gravity (a floor lane gets debris and ricochet, a ceiling lane does not). Crossed lanes keep the carrier lattice horizontal (the stack does not rotate)."""
    lam = lam_um * 1e-6; D = D_mm * 1e-3; wL = _m67.sqrt(2 * lam * L_hop_m / _m67.pi); pitch_D = k * wL / D
    masks = _layout_masks_t3267u; out = []
    for S_ in sizes:
        W_ = H_ = S_; base = _carriers_in_t3267u(W_, H_, lambda x, y: False, rail)
        rows = []
        for nm, mk in masks.items:
            angs = angles if nm.startswith(('+', 'X')) else (0.0,)
            for b in widths:
                if b > S_ / 2 and nm not in ('C ceiling strip', 'F floor strip', 'S1 one side'): continue
                for ang in angs:
                    if nm.startswith('X') and ang == 0.0: continue
                    if nm.startswith('+') and ang != 0.0 and False: continue
                    reg = mk(W_, H_, b, 45.0 if nm.startswith('X') and ang == 0 else ang)
                    nx = _carriers_in_t3267u(W_, H_, reg, rail)
                    # light grid points on a pitch inside the region
                    m = int(S_ / pitch_D); cnt = 0; tot = 0
                    for ix in range(m):
                        for iy in range(m):
                            xx = (ix + 0.5) * S_ / m; yy = (iy + 0.5) * S_ / m; tot += 1
                            if reg(xx, yy): cnt += 1
                    x = nx / base; y = cnt / tot
                    rows.append({'layout': nm if not nm.startswith(('+', 'X')) else '%s rotated %g deg' % ('cross', ang), 'b_D': b, 'x_cups': round(x, 3), 'y_light': round(y, 3), 'x_plus_y': round(x + y, 3)})
        genuine = [r for r in rows if min(r['x_cups'], r['y_light']) >= floor_frac]
        best = max(genuine, key=lambda r: r['x_plus_y']) if genuine else None
        bylay = {}
        for r in genuine:
            if r['layout'] not in bylay or r['x_plus_y'] > bylay[r['layout']]['x_plus_y']: bylay[r['layout']] = r
        out.append({'duct_D': '%dx%d' % (S_, S_), 'pure_cup_sites': base, 'best': best, 'best_by_layout': bylay})
    s0, s1, s2 = (o['best']['x_plus_y'] for o in out)
    ceil6 = out[1]['best_by_layout'].get('C ceiling strip'); cross6 = [v for k_, v in out[1]['best_by_layout'].items if k_.startswith('cross')]
    return {**_W67(s0, s1, s2, 'best x + y over all lane shapes (1.000 = alternate in time/length): 4x4 / 6x6 / 10x10 duct',
        'Light-lane shapes compared on the exact carrier lattice and the beam grid (real splits only, both >= %.0f %% of pure): best x + y = %.3f (4x4), %.3f (6x6: %s b = %.1f D), %.3f (10x10: %s b = %.1f D). The ceiling strip at 6x6 gives %s; a cross (+ or x or rotated) gives at best %.3f. Single flat strips (ceiling, floor, one side, both sides) all land within a few percent of each other and of 1.000 (the lattice-counting tolerance is ~5 %%); crosses (+, x, rotated) lose the most (best %.3f at 6x6) because a lane through the middle cuts the carrier lattice in four; rings and the centre column lose a few percent. The SHAPE moves whole carrier sites in or out, so the best shape is the one whose lane edge lines up with the lattice rows. Gravity decides between top and bottom: the ceiling lane stays clear of debris and ricochet, the floor lane does not. Light lane shape is therefore a packing and cleanliness choice, not a capacity win.'
        % (100 * floor_frac, s0, s1, out[1]['best']['layout'], out[1]['best']['b_D'], s2, out[2]['best']['layout'], out[2]['best']['b_D'], ceil6['x_plus_y'] if ceil6 else None, max((c['x_plus_y'] for c in cross6), default=0.0), max((c['x_plus_y'] for c in cross6), default=0.0)),
        'lattice + beam-grid counts exact; pitch factor, widths ASSUMED; carrier rows stay horizontal; bench test'), 'ducts': out, 'pitch_over_D': round(pitch_D, 3)}

def _vent_v_t3267u(dp, d, t, mu=1.8e-5, rho=1.2, Cd=0.6):
    """mean velocity through a pinhole of diameter d and length t at pressure drop dp: series laminar (32 mu t v / d^2) + orifice (rho/2 (v/Cd)^2), solved exactly."""
    a = rho / (2 * Cd * Cd); b = 32 * mu * t / (d * d)
    return (-b + _m67.sqrt(b * b + 4 * a * dp)) / (2 * a)

def pinhole_vent_cool_speed_t3267u(D_mm=20.0, t_mm=2.0, d_mm=(0.1, 0.2, 0.5, 1.0, 2.0, 5.0), phi=(0.05, 0.10, 0.20, 0.30), dp_Pa=(10.0, 50.0, 100.0), dT_air=10.0, h_closed=5.0, dT_wall=40.0,
                                   Dt_D=6.0, B=0.5, L_vent_m=1.0, dp_limit=100.0, gamma=0.072, theta=110.0, rho=1.2, cp=1005.0):
    """ (SC--1 vented half-pipe): ''. A tunnel / half-pipe wall perforated with round pinholes of diameter d (0.1-5 mm) at open-area fraction phi (5-30 %), wall thickness t = 2 mm (ASSUMED).
    COOLING: air pushed through the holes carries q'' = rho cp phi v dT_air (dT_air = 10 K ASSUMED) per m2 of wall, v from the exact laminar + orifice series law at the pressure drop (10 / 50 / 100 Pa: a fan or the train's own air piston); compare the closed still-air wall film h dT = %g x %g W/m2. Pumping power per m2 = phi v dp.
    SPEED: a train of carriers of blockage B (ASSUMED 0.5) in a round tunnel of 6 D pushes Q = A_t B v of air; it can leak back through the gap (orifice, 0.6) and through the vents (A_v = phi pi D_t L_vent, L_vent = 1 m ASSUMED) in parallel; solve the pressure rise and report the speed at which it reaches %g Pa (ASSUMED limit), closed vs vented.
    NO-COMPROMISE test (all must hold): HOLD retention sqrt(1 - (d/D)^2) >= 0.99 (a hole of width d acts like a slot, sin a = d/D); STRENGTH (ligament efficiency of a triangular hole pattern, 1 - d/p) >= 0.70; SPLASH entry pressure 4 gamma |cos theta| / d >= 0.49 kPa (drip-proof; 10 kPa for 1 m of water would need d <= ~10 um); LIGHT leak (straight hole, diffuse light) phi min(1, (d/2t)^2) <= 1e-3 unless angled / baffled / filled; CLOG: d >= 50 um without a cleaner."""
    D = D_mm * 1e-3; t = t_mm * 1e-3; Dt = Dt_D * D; At = _m67.pi / 4 * Dt * Dt
    rows = []
    for d in d_mm:
        for ph in phi:
            dd = d * 1e-3; p = dd * _m67.sqrt(_m67.pi / (2 * _m67.sqrt(3) * ph)); eta_lig = 1 - dd / p
            hold = _m67.sqrt(max(0.0, 1 - (dd / D) ** 2)); entry = 4 * gamma * abs(_m67.cos(_m67.radians(theta))) / dd
            leak = ph * min(1.0, (dd / (2 * t)) ** 2)
            q = {}
            for dp in dp_Pa:
                v = _vent_v_t3267u(dp, dd, t, rho=rho); q[dp] = {'v_m_s': round(v, 3), 'q_W_m2': round(rho * cp * ph * v * dT_air, 1), 'pump_W_m2': round(ph * v * dp, 4), 'Re_hole': round(rho * v * dd / 1.8e-5, 1)}
            ok = hold >= 0.99 and eta_lig >= 0.70 and entry >= 490 and leak <= 1e-3 and d >= 0.05
            rows.append({'d_mm': d, 'phi': ph, 'hold': round(hold, 4), 'strength_ligament': round(eta_lig, 3), 'water_entry_Pa': round(entry), 'light_leak_diffuse': float('%.2e' % leak), 'through_flow': q, 'no_compromise': ok})
    good = [r for r in rows if r['no_compromise']]
    best = max(good, key=lambda r: r['through_flow'][50.0]['q_W_m2']) if good else None
    q_film = h_closed * dT_wall
    # air-piston speed
    Aq = lambda v: At * B * v
    def dp_for_v(v, ph, d):
        Qt = Aq(v); Ag = At * (1 - B); Av = ph * _m67.pi * Dt * L_vent_m
        lo, hi = 0.0, 1e6
        for _ in range(80):
            mid = 0.5 * (lo + hi); Qg = 0.6 * Ag * _m67.sqrt(2 * mid / rho); Qv = Av * _vent_v_t3267u(mid, d, t, rho=rho) if ph > 0 else 0.0
            if Qg + Qv < Qt: lo = mid
            else: hi = mid
        return 0.5 * (lo + hi)
    def vmax(ph, d):
        lo, hi = 0.0, 500.0
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            if dp_for_v(mid, ph, d) < dp_limit: lo = mid
            else: hi = mid
        return 0.5 * (lo + hi)
    sp = {'closed (no vents)': round(vmax(0.0, 1e-3), 2)}
    if best: sp['NO-COMPROMISE best d=%.1f mm, phi=%.0f %%' % (best['d_mm'], 100 * best['phi'])] = round(vmax(best['phi'], best['d_mm'] * 1e-3), 2)
    for d, ph in ((0.5e-3, 0.20), (1e-3, 0.20), (2e-3, 0.30)): sp['(compromised) d=%.1f mm, phi=%.0f %%' % (d * 1e3, 100 * ph)] = round(vmax(ph, d), 2)
    qb = best['through_flow'] if best else None
    return {**_W67(qb[10.0]['q_W_m2'], qb[50.0]['q_W_m2'], qb[100.0]['q_W_m2'], 'W per m2 of wall carried off by air through the best NO-COMPROMISE pinhole pattern at 10 / 50 / 100 Pa (closed still-air wall film: %.0f W/m2 at +%g K)' % (q_film, dT_wall),
        'Tiny pinholes can help cooling and speed WITHOUT compromising hold, strength, splash or light, if they are small and many: the best no-compromise pattern is d = %.1f mm at %.0f %% open area (hold %.4f, ligament strength %.2f, water entry %.0f Pa, light leak %.0e): it carries %.0f / %.0f / %.0f W/m2 of wall at 10 / 50 / 100 Pa vs the closed still-air film %.0f W/m2, i.e. x%.1f to x%.0f, but it NEEDS the pressure (a fan, or the train air piston) and costs pumping power (%.3f W/m2 at 50 Pa). SPEED: the air-piston speed limit at %g Pa rises from %.1f m/s (closed) to %.1f m/s with the no-compromise pinholes (and to %.0f m/s only with big holes that fail the splash / light / strength tests). Bigger holes (>= 1 mm) leak splash and light and weaken the plate; below 50 um they clog without a cleaner. Pinholes and the hex-honeycomb baffle are the same family (black, deep, small holes). Splash-proof against 1 m of water would need holes <= ~10 um (the fine-hole methods).'
        % (best['d_mm'], 100 * best['phi'], best['hold'], best['strength_ligament'], best['water_entry_Pa'], best['light_leak_diffuse'], qb[10.0]['q_W_m2'], qb[50.0]['q_W_m2'], qb[100.0]['q_W_m2'], q_film, qb[10.0]['q_W_m2'] / q_film, qb[100.0]['q_W_m2'] / q_film, qb[50.0]['pump_W_m2'], dp_limit, sp['closed (no vents)'], sp['NO-COMPROMISE best d=%.1f mm, phi=%.0f %%' % (best['d_mm'], 100 * best['phi'])], sp['(compromised) d=1.0 mm, phi=20 %']),
        'orifice + Poiseuille exact; perforation statics first order; thickness, blockage, limits ASSUMED; bench test'), 'rows': rows, 'best_no_compromise': best, 'closed_film_W_m2': q_film, 'air_piston_vmax_m_s': sp, 'n_no_compromise': len(good)}

def hop_shapes_configs_t3267u(R_hop=(3.0, 1.0, 0.3), theta_deg=(10.0, 15.0, 30.0, 45.0, 60.0), H_free_mm=120.0, sig_v=(0.05, 0.02, 0.005), sig_th_mrad=(20.0, 5.0, 1.0), D_mm=20.0, G_aim=(3.0, 5.0, 15.0), n_chain=5, wall_save=(0.0, 0.3, 0.62)):
    """ (SC--2 light-aimed hops): ''. Ballistic hop of range R at launch angle theta: v0 = sqrt(R g / sin 2 theta), time T = 2 v0 sin(theta)/g, apex h = R tan(theta)/4, mean along-track speed R/T. Landing spread sigma_R / R = sqrt((2 s_v)^2 + (2 cot 2theta sigma_theta)^2) (s_v fractional speed error), cross-track sigma_x = R sigma_theta.
    HEADROOM: in a closed duct the apex must fit under the ceiling: tan(theta_max) = 4 H_free / R (H_free %g mm ASSUMED): long hops must be FLAT, which makes them angle-sensitive and uses the sky the sky-fill wants. CATCHERS: flat cup (acceptance +/- 0.5 D), funnel / bowl (+/- 1.25 D), half-pipe trough (lateral walls, along-track +/- 2 D). CONFIGS: A open-loop + cup; B open-loop + funnel; C open-loop + half-pipe trough; D light-AIMED (the pilot beam measures speed and angle before release, residual errors / G) + cup; E light-aimed + half-pipe trough + wall-redirect catcher (a wall bounce rescues a fraction of misses, ASSUMED 0 / 30 / 62 %);
    F relay chain of n hops each re-aimed (P^n)."""
    D = D_mm * 1e-3; rows = []
    from math import erf
    def Pc(w_half, sig): return erf(w_half / (_m67.sqrt(2) * sig)) if sig > 0 else 1.0
    cases = []
    for i, R in enumerate(R_hop):
        th_max = _m67.degrees(_m67.atan(4 * H_free_mm * 1e-3 / R)); sv = sig_v[i]; sth = sig_th_mrad[i] * 1e-3
        shapes = []
        for th in theta_deg:
            ok = th <= th_max + 1e-9
            tr = _m67.radians(th); v0 = _m67.sqrt(R * _G0 / _m67.sin(2 * tr)); T = 2 * v0 * _m67.sin(tr) / _G0; apex = R * _m67.tan(tr) / 4
            sR = R * _m67.sqrt((2 * sv) ** 2 + (2 / _m67.tan(2 * tr) * sth) ** 2) if abs(_m67.tan(2 * tr)) > 1e-9 and th != 45.0 else R * 2 * sv
            shapes.append({'theta_deg': th, 'fits_headroom': ok, 'v0_m_s': round(v0, 2), 'T_s': round(T, 3), 'v_along_m_s': round(R / T, 2), 'apex_mm': round(1e3 * apex, 1), 'sigma_R_mm': round(1e3 * sR, 2), 'sigma_x_mm': round(1e3 * R * sth, 2)})
        fit = [s for s in shapes if s['fits_headroom']]
        # best allowed angle = lowest landing spread among those that fit
        use = min(fit, key=lambda s: s['sigma_R_mm']) if fit else shapes[0]
        sR0 = use['sigma_R_mm'] * 1e-3; sx0 = R * sth; G = G_aim[i]
        def P(sRl, sXl, wl, wx): return Pc(wl, sRl) * (Pc(wx, sXl) if wx is not None else 1.0)
        A = P(sR0, sx0, 0.5 * D, 0.5 * D); Bp = P(sR0, sx0, 1.25 * D, 1.25 * D); Cp = P(sR0, sx0, 2 * D, None)
        Dp = P(sR0 / G, sx0 / G, 0.5 * D, 0.5 * D); Ep_raw = P(sR0 / G, sx0 / G, 2 * D, None); Ep = Ep_raw + (1 - Ep_raw) * wall_save[i]
        Fp = Ep ** n_chain; Fopen = Cp ** n_chain
        cases.append({'case': ('worst', 'mid', 'best')[i], 'R_m': R, 'theta_max_deg': round(th_max, 1), 'angle_used_deg': use['theta_deg'], 'shapes': shapes, 'P_capture': {'A open + cup': round(A, 4), 'B open + funnel': round(Bp, 4), 'C open + half-pipe trough': round(Cp, 4), 'D light-aimed + cup': round(Dp, 4), 'E light-aimed + trough + wall rescue': round(Ep, 4), 'F relay chain of %d (E each)' % n_chain: round(Fp, 4), 'F relay chain of %d (C each)' % n_chain: round(Fopen, 4)}, 'G_aim': G})
    Ew, Em, Eb = (c['P_capture']['E light-aimed + trough + wall rescue'] for c in cases)
    m = cases[1]
    return {**_W67(Ew, Em, Eb, 'P(capture) of config E (light-aimed + half-pipe trough + wall rescue): worst/mid/best = 3 m hop, 20 mrad, 5 % speed error / 1 m, 5 mrad, 2 % / 0.3 m, 1 mrad, 0.5 %',
        'Hop configurations (angle chosen under the duct ceiling): headroom limits long hops to flat arcs (3 m hop: theta <= %.1f deg, 1 m: %.1f deg, 0.3 m: %.1f deg at 120 mm free height), which are MORE angle-sensitive than the 45 deg arc, so a hop and a filled sky compete for the same headroom. At the mid case (1 m, theta %.0f deg, v0 %.2f m/s, T %.2f s) open-loop capture is %.2f (flat cup) / %.2f (funnel) / %.2f (half-pipe trough); LIGHT-AIMING lifts it to %.2f (cup) and %.3f with the trough and the wall rescue; a 5-hop relay chain keeps %.3f (light-aimed) vs %.3f (open). Worst case (3 m, 20 mrad) is %.3f even with everything, so the long hop is a bad option; best case (0.3 m, 1 mrad) is %.3f. Shapes, ranked for mid: light-aimed + trough > light-aimed + cup > open + trough > open + funnel > open + cup. Ricochet / wall bounce stays a rescue, never energy. Hop impact speed equals launch speed (v0), so a damper lining is needed (see the damper sim).'
        % (cases[0]['theta_max_deg'], cases[1]['theta_max_deg'], cases[2]['theta_max_deg'], m['angle_used_deg'], [s for s in m['shapes'] if s['theta_deg'] == m['angle_used_deg']][0]['v0_m_s'], [s for s in m['shapes'] if s['theta_deg'] == m['angle_used_deg']][0]['T_s'], m['P_capture']['A open + cup'], m['P_capture']['B open + funnel'], m['P_capture']['C open + half-pipe trough'], m['P_capture']['D light-aimed + cup'], Em,
           m['P_capture']['F relay chain of %d (E each)' % n_chain], m['P_capture']['F relay chain of %d (C each)' % n_chain], Ew, Eb),
        'exact projectile kinematics + Gaussian landing spread; errors, headroom, gain G, rescue fraction ASSUMED; no drag; bench test'), 'cases': cases}

def pilot_feedback_sensors_t3267u(L=3.0, D_mm=20.0, k=3.0, R=51.2, lam_um=1.55, theta_d=(1.0, 0.5, 0.1), f_d=(500.0, 250.0, 100.0), P_pilot_mW=(0.1, 1.0, 10.0), T_link=(0.3, 0.6, 0.9), f_s=(2e3, 1e4, 5e4),
                                  tau_e=(1e-3, 1e-4, 1e-5), tau_radio=(5e-3, 1e-3, 1e-4), f_pilot=0.08, r_pin=1.5, M_lens=16, q_occ=0.3, retro=0.5, tap=0.1):
    """ (SC--3 pilot-beam feedback loop): ' ..., the tongue thing, the diodes pin measuring thing, the light lanes or dimples, pins at spots to check feedback and radio back or light'. Photon-limited angle sensing, all kept: far-end quad detector behind a reverse prism, report back by LIGHT or by RADIO; retro-reflector (pilot returns, sensed at the near end, double lever);
    middle pickoff pins; EDGE diode pins (tail sensing at r = %.1f w); dimple microlens array = Shack-Hartmann-type lenslet sensor (M lenslets); both-ends (far sensor + near steering prism + local receiver tracking); the TONGUE is a chemistry sensor (leak, out-gas, fill/gel ageing), NOT a pointing sensor. Centroid error sigma_x = w / (2 sqrt(N)) with N = P T tau_s / (h nu); angle = sigma_x / lever.
    Loop delay tau = 1/f_s + tau_e (+ tau_radio for radio) (+ transit); stable bandwidth f_bw = 1/(8 tau) (45 deg phase margin); rejection at the disturbance frequency f_d is G = max(1, f_bw / f_d); residual = sqrt((theta_d / G)^2 + sigma_theta^2); coupling exp(-(residual L / w)^2); pilot beam takes %.0f %% of the area."""
    lam = lam_um * 1e-6; wL = _beam_w_t3258u(_m67.sqrt(lam * L / _m67.pi), lam, L); hnu = _H0 * _C0 / lam
    tong = tongue_all_species_t3193u
    rows = []
    for c in range(3):
        N0 = P_pilot_mW[c] * 1e-3 * T_link[c] / f_s[c] / hnu
        opts = {}
        def add(nm, lever, N, delay, G_local=None, note=''):
            sx = wL / (2 * _m67.sqrt(N)); sth = sx / lever
            f_bw = 1.0 / (8 * delay); G = max(1.0, f_bw / f_d[c])
            if G_local: G = max(G, G_local)
            res = _m67.hypot(theta_d[c] * 1e-3 / G, sth) * 1e3
            n, eta, Tb = _many_small_Tbps_t3267u(L, D_mm, res, k, R, lam_um, 4, 4, 1.0, f_pilot)
            opts[nm] = {'sigma_theta_urad': round(sth * 1e6, 3), 'delay_us': round(delay * 1e6, 1), 'f_bw_Hz': round(f_bw, 1), 'G_at_fd': round(G, 2), 'residual_mrad': round(res, 4), 'coupling': round(eta, 3), 'Tbps': round(Tb, 3), 'note': note}
        base_delay = 1.0 / f_s[c] + tau_e[c]
        n0, e0, T0 = _many_small_Tbps_t3267u(L, D_mm, theta_d[c], k, R, lam_um, 4, 4, 1.0, 0.0)
        opts['no sensing (open loop)'] = {'residual_mrad': theta_d[c], 'coupling': round(e0, 3), 'Tbps': round(T0, 3), 'G_at_fd': 1.0, 'note': 'baseline'}
        add('far quad detector + reverse prism, report by LIGHT back-channel', L, N0, base_delay + L / _C0, note='needs a back-channel on the light lanes')
        add('same, report by RADIO', L, N0, base_delay + tau_radio[c] + L / _C0, note='radio delay dominates')
        add('retro-reflector at far end, pilot returns (sensed at near end)', 2 * L, N0 * T_link[c] * retro, base_delay + 2 * L / _C0, note='double lever, double loss; no back-channel; corner cube is passive')
        add('middle pickoff pins (L/2), report by light', L / 2, N0 * tap / _m67.sqrt(T_link[c]), base_delay + L / (2 * _C0), note='short lever, split hop')
        Npin = N0 * _m67.exp(-2 * r_pin ** 2); sxp = wL ** 2 / (4 * r_pin * wL * _m67.sqrt(Npin))
        add('EDGE diode pins (tail sensing), report by light', L, N0 * (sxp / (wL / (2 * _m67.sqrt(N0)))) ** -2, base_delay + L / _C0, note='tail sensing: %.1fx worse than centroid on photons' % (sxp / (wL / (2 * _m67.sqrt(N0)))))
        add('dimple microlens (Shack-Hartmann-type) array, report by light', L, N0, base_delay + L / _C0, note='same photon limit as a quad cell but survives partial blocking by carriers (outlier-reject)')
        add('BOTH ENDS: far sensor + near steering prism + local receiver tracking', L, N0, 0.1 * base_delay, note='local receiver tracking loop on the same board, 10x shorter delay (ASSUMED)')
        # outage
        q_one = q_occ; q_arr = q_occ ** M_lens
        rows.append({'case': ('worst', 'mid', 'best')[c], 'N_photons_per_sample': round(N0, 1), 'options': opts, 'outage_single_sensor': q_one, 'outage_array_all_blocked': q_arr})
    best = [max((v for kk, v in r['options'].items if kk != 'no sensing (open loop)'), key=lambda v: v['Tbps']) for r in rows]
    bname = [max((kk for kk in r['options'] if kk != 'no sensing (open loop)'), key=lambda kk: r['options'][kk]['Tbps']) for r in rows]
    mid = rows[1]['options']
    return {**_W67(best[0]['Tbps'], best[1]['Tbps'], best[2]['Tbps'], 'Tb/s of the best pilot-loop option (worst/mid/best); open loop is %.2f / %.2f / %.2f' % tuple(r['options']['no sensing (open loop)']['Tbps'] for r in rows),
        'Pilot-loop sensors at L = %g m: at mid the loop delay, not the sensor, decides: light back-channel f_bw %.0f Hz (G %.1f at %.0f Hz), RADIO report f_bw %.0f Hz (G %.1f: no rejection at 250 Hz, fine for slow drift only), retro-reflector %.0f Hz, both-ends %.2f Tb/s (best: %s). Photon-limited accuracy is micro-radians for all of them (centroid: %.1e urad; EDGE diode pins are worse on photons, %s; a dimple lenslet array matches a quad cell and survives partial blocking: single-sensor outage %.0f %% vs array %.1e). Mid Tb/s: open %.2f, light back-channel %.2f, radio %.2f, retro %.2f, middle pins %.2f, edge pins %.2f, lenslets %.2f, both ends %.2f. The TONGUE is not a pointing sensor: it tastes the fills and gases (leak, out-gas, gel ageing; accuracy %s at the mid channel count) and feeds the cleaner and valves. WORST case (1.5 ms loop delay, 500 Hz disturbance): every one-way loop gives no rejection and just costs the pilot beam 8 %% of the area (%.3f vs %.3f open); only a LOCAL receiver loop (10x shorter delay, ASSUMED) helps (%.2f Tb/s). Sensor TYPE barely matters (photon noise is far below the jitter at any sane pilot power); what matters is loop delay, where the loop closes, and blocking outage. Radio is for slow drift and housekeeping, light for the fast loop; the gyro (fast) plus pilot beam (slow) split from the gyro sim fits this.'
        % (L, mid['far quad detector + reverse prism, report by LIGHT back-channel']['f_bw_Hz'], mid['far quad detector + reverse prism, report by LIGHT back-channel']['G_at_fd'], f_d[1], mid['same, report by RADIO']['f_bw_Hz'], mid['same, report by RADIO']['G_at_fd'], mid['retro-reflector at far end, pilot returns (sensed at near end)']['f_bw_Hz'], best[1]['Tbps'], bname[1], mid['far quad detector + reverse prism, report by LIGHT back-channel']['sigma_theta_urad'], mid['EDGE diode pins (tail sensing), report by light']['note'], 100 * q_occ, q_occ ** M_lens,
           mid['no sensing (open loop)']['Tbps'], mid['far quad detector + reverse prism, report by LIGHT back-channel']['Tbps'], mid['same, report by RADIO']['Tbps'], mid['retro-reflector at far end, pilot returns (sensed at near end)']['Tbps'], mid['middle pickoff pins (L/2), report by light']['Tbps'], mid['EDGE diode pins (tail sensing), report by light']['Tbps'], mid['dimple microlens (Shack-Hartmann-type) array, report by light']['Tbps'], mid['BOTH ENDS: far sensor + near steering prism + local receiver tracking']['Tbps'], str(tong['mid']), rows[0]['options']['far quad detector + reverse prism, report by LIGHT back-channel']['Tbps'], rows[0]['options']['no sensing (open loop)']['Tbps'], rows[0]['options']['BOTH ENDS: far sensor + near steering prism + local receiver tracking']['Tbps']),
        'photon-limited centroid (Cramer-Rao order) + first-order delay-limited loop; power, loss, delays, disturbance ASSUMED; tongue accuracy from tongue_all_species_; bench test'), 'rows': rows, 'best_options': bname, 'tongue': {'worst': tong['worst'], 'mid': tong['mid'], 'best': tong['best']}}

def clear_body_encase_t3267u(path_mm=20.0, coat_um=100.0, lam_um=(0.85, 1.55), ann_frac=0.0, n_hops=(1, 3, 5)):
    """ (SC--4 clear bodies): 'clear gels; for water or better-but-absorbing fills, thin-coat or encase them (including from the no-light case work); hybrids and combos'. Beer-Lambert transmission through a body of path p = 20 mm (a carrier or a capsule along the beam) for fills that are better thermally / mechanically but absorb:
    ASSUMED public orders of the absorption coefficient (per cm): water 0.043 at 0.85 um and 10 at 1.55 um; silicone / clear gel 0.05 at 0.85 and 1.5 at 1.55 (C-H overtones); fluorinated liquid 0.005 / 0.05; clear acrylic or glass 0.01 / 0.2; air ~0.
    FORMS: (1) full fill across the beam; (2) THIN COAT: absorbing layer only %g um thick on a clear core; (3) ENCASED / ANNULAR: the absorbing fill sits around a clear central light channel (the no-light-case idea) so the beam never crosses it, at the price of the channel's own two interfaces (0.5 %% AR each, ASSUMED); (4) HYBRID: clear gel core + thin water jacket; (5) FLUOROCARBON swap-in. Thermal side: k and volumetric heat capacity (public) so the benefit of a fill vs air is shown too (water k 0.6, silicone gel 0.2, fluorinated 0.06, air 0.026 W/mK)."""
    fills = {'water': (0.043, 10.0, 0.6, 4.18), 'silicone / clear gel': (0.05, 1.5, 0.2, 1.7), 'fluorinated liquid': (0.005, 0.05, 0.06, 1.7), 'clear acrylic / glass': (0.01, 0.2, 1.0, 2.0), 'air': (0.0, 0.0, 0.026, 0.0012)}
    p = path_mm / 10.0; c = coat_um * 1e-4; ar = 0.995 ** 4; rows = {}
    for nm, (a85, a155, k, cv) in fills.items:
        r = {'k_W_mK': k, 'rho_cp_MJ_m3K': cv}
        for j, lam in enumerate(lam_um):
            a = (a85, a155)[j]
            r['full_%gum' % lam] = float('%.3g' % _m67.exp(-a * p)); r['coat_%gum' % lam] = float('%.4g' % _m67.exp(-a * c)); r['annular_channel_%gum' % lam] = float('%.4g' % ar)
        rows[nm] = r
    jacket = {}
    for lam, a in zip(lam_um, (0.043, 10.0)): jacket['%gum' % lam] = float('%.4g' % (_m67.exp(-a * c) * _m67.exp(-0.05 * p) * ar ** 0))
    w155 = rows['water']['full_1.55um']; wc155 = rows['water']['coat_1.55um']; wa = rows['water']['annular_channel_1.55um']
    return {**_W67(w155, wc155, wa, 'transmission through a 20 mm body of WATER at 1.55 um: full fill (worst) / 100 um thin coat (mid) / annular, beam in a clear central channel (best)',
        'Water is fine at 0.85 um (full %.3f through 20 mm) but kills 1.55 um (full %.1e); so the wavelength and the form decide: at 1.55 um a 100 um thin coat keeps %.3f, an annular fill around a clear central channel keeps %.3f (the beam never touches the water; two interfaces cost 2 %%), a clear gel core with a thin water jacket keeps %.3f, and a silicone / clear gel full fill keeps %.2f at 0.85 um but only %.1e at 1.55 um (ASSUMED orders). The fluorinated liquid is nearly clear at both (%.2f at 1.55 um) but has 1/10 of water thermal conductivity. Practical rule: use 0.85 um (or a low-absorbing swap-in) when the fill is IN the beam; use the thin coat or the annular encase when you want water in the body at 1.55 um; hybrids keep light in a clear core and cooling in the jacket. A thin coat adds only 100 um of water, so its thermal benefit is small; the heat win needs the annular jacket (the water sits where the heat is, around the clear channel).'
        % (rows['water']['full_0.85um'], w155, wc155, wa, jacket['1.55um'], rows['silicone / clear gel']['full_0.85um'], rows['silicone / clear gel']['full_1.55um'], rows['fluorinated liquid']['full_1.55um']),
        'Beer-Lambert; absorption orders ASSUMED public; coating and interface losses ASSUMED; bench test of every fill at the real wavelength'), 'rows': rows, 'jacket_hybrid': jacket}

def latch_shapes_sizes_materials_t3267u(beta=(0.5, 0.65, 0.8, 1.0), fL_D=0.2, q_fail=0.05, beta_cc=0.10, n_strips=8, strip_q=0.05, strip_need_frac=0.8):
    """ (SC--5 sausage neck): 'different latch shapes, sizes and materials; strips, big and small pieces; anything that improves space used'. Builds on sausage_neck_latch_ (smooth taper K_c, K_e + open latch K_v, friction head f L/D = %g per segment).
    SHAPES (ASSUMED public handbook orders: K_open, length in body widths): ball full-bore (0.05, 1.0), gate (0.15, 0.6), iris diaphragm (0.30, 0.4), pinch / sleeve elastomer (0.15, 0.5), bistable snap-gate (0.10, 0.4), flap / check (1.0, 0.25), duckbill (1.2, 0.35), reed (1.5, 0.2), STRIP array (venetian: n strips, each short: K_open 0.6 array, length 0.15, tolerates a failed strip), BIG + SMALL pilot-operated (a small latch moves a big one: K 0.10, length 0.9, fails closed rarely).
    SIZES: neck ratio beta = neck width / body width (beta 0.5-1.0): pressure penalty = 1 + (K_c + K_e + K_v) / beta^4 / (f L/D) with smooth taper K_c = 0.04 (1-beta^2)^0.75 / 0.75, K_e = 0.2 (1-beta^2)^2. SPACE USED = fraction of a segment taken by the latch zone (length / (1 + length)) vs the clear flow (1 - that): figure = (1 / penalty) x (1 - space).
    MATERIALS (ASSUMED qualitative): metal (low wear, leak 1e-3), PTFE (low friction, creep), elastomer (best seal 1e-4, ageing, set), ceramic (hard, brittle, leak 1e-4), and the UNMADE self-moving materials (weight kept on real ones). RELIABILITY: P(fail to seal): single q (5 %%), same-shape pair beta 10 %%, DIVERSE-shape pair beta /5, 2-of-3 vote; a strip array seals only when >= 80 %% of strips close, P(fail) from the binomial."""
    shapes = {'ball full-bore': (0.05, 1.0), 'gate': (0.15, 0.6), 'iris diaphragm': (0.30, 0.4), 'pinch / sleeve (elastomer)': (0.15, 0.5), 'bistable snap-gate': (0.10, 0.4), 'flap / check': (1.0, 0.25), 'duckbill': (1.2, 0.35), 'reed': (1.5, 0.2), 'strip array (venetian, 8 strips)': (0.6, 0.15), 'BIG + SMALL pilot-operated': (0.10, 0.9)}
    rows = {}
    for b in beta:
        Kc = 0.04 * (1 - b * b) ** 0.75 / 0.75; Ke = 0.2 * (1 - b * b) ** 2
        r = {}
        for nm, (Kv, ln) in shapes.items:
            pen = 1 + (Kc + Ke + Kv) / b ** 4 / fL_D; space = ln / (1 + ln); r[nm] = {'penalty': round(pen, 2), 'space_frac': round(space, 3), 'figure': round((1 / pen) * (1 - space), 3)}
        rows[b] = r
    from math import comb
    kfail = n_strips - int(_m67.ceil(strip_need_frac * n_strips)) + 1
    p_strips = sum(comb(n_strips, i) * strip_q ** i * (1 - strip_q) ** (n_strips - i) for i in range(kfail, n_strips + 1))
    q = q_fail; same_pair = beta_cc * q + (1 - beta_cc) * q ** 2; div_pair = beta_cc / 5 * q + (1 - beta_cc / 5) * q ** 2
    vote = 3 * div_pair ** 2 * (1 - div_pair) + div_pair ** 3 + beta_cc / 5 * q
    rel = {'single': q, 'same-shape pair': same_pair, 'diverse pair': div_pair, 'strip array (>=80 % must close)': p_strips, 'BIG+SMALL pilot (small fails -> big stays shut, ASSUMED 10x better)': q / 10}
    b65 = rows[0.65]; best65 = max(b65, key=lambda k: b65[k]['figure']); best80 = max(rows[0.8], key=lambda k: rows[0.8][k]['figure']); best_all = max(((b, k) for b in beta for k in shapes), key=lambda bk: rows[bk[0]][bk[1]]['figure'])
    base = b65['ball full-bore']['figure']
    mats = {'metal': {'leak': 1e-3, 'wear': 'low', 'note': 'best for gate / ball'}, 'PTFE': {'leak': 3e-3, 'wear': 'very low friction; creep', 'note': 'seats and sleeves'}, 'elastomer': {'leak': 1e-4, 'wear': 'ageing, set', 'note': 'pinch / duckbill / strip skins'}, 'ceramic': {'leak': 1e-4, 'wear': 'hard, brittle', 'note': 'ball / gate faces (cleaner-friendly)'}, 'the unmade self-moving materials': {'leak': None, 'wear': 'unknown', 'note': 'keep as options; no weight yet'}}
    return {**_W67(rows[0.65]['ball full-bore']['figure'], b65[best65]['figure'], rows[best_all[0]][best_all[1]]['figure'], 'figure of merit (1 / pressure penalty x (1 - space)): worst = ball valve at beta 0.65, mid = best shape at beta 0.65, best = best shape over all betas',
        'Sausage-neck latches (smooth taper, f L/D 0.2): at beta 0.65 the best SHAPE is %s (figure %.3f vs ball %.3f); at beta 0.8 it is %s (%.3f); over everything %s at beta %g (%.3f). Strips are the SPACE winner (latch zone %.0f %% of a segment vs %.0f %% for a ball) but cost flow (K 0.6) and need many to close (P(fail to seal) %.2f %% for 8 strips vs %.1f %% single); BIG + SMALL pilot-operated is the SEAL winner (P(fail) %.2f %% ASSUMED) but uses %.0f %% of the segment. Interlocks / diverse shape pair + 2-of-3 vote: %.2f %% vs same-shape pair %.2f %% vs single %.1f %%. Material choice is a leak / wear / ageing trade (elastomer and ceramic seat best); the unmade self-moving materials are kept as an option with no weight. Wider necks (beta -> 1) always win on flow; narrower necks only save material.'
        % (best65, b65[best65]['figure'], base, best80, rows[0.8][best80]['figure'], best_all[1], best_all[0], rows[best_all[0]][best_all[1]]['figure'], 100 * b65['strip array (venetian, 8 strips)']['space_frac'], 100 * b65['ball full-bore']['space_frac'], 100 * p_strips, 100 * q, 100 * q / 10, 100 * b65['BIG + SMALL pilot-operated']['space_frac'], 100 * div_pair, 100 * same_pair, 100 * q),
        'handbook K orders, lengths, q, beta factor ASSUMED; Poiseuille-free minor-loss model; bench test'), 'rows': {str(k): v for k, v in rows.items}, 'reliability_pct': {k: round(100 * v, 3) for k, v in rel.items}, 'materials': mats, 'vote_with_cc_pct': round(100 * vote, 3)}

def apply_prism_black_dimple_t3267u(eps_lo=0.05, eps_hi=0.90, T_K=310.0, h_conv=(2.0, 5.0, 15.0), R_bare=0.04, ar=0.005, mirror=0.97, n_bounce=2, rho_black=0.05, rho_light=0.8):
    """ (SC--7): 'Prism elbows, black walls and gel dimples: apply to the others' + 'list which of the FILINGS could use improvement updates'. Three features, each checked on its own physics and then applied to the rest of the picks.
    BLACK WALLS: radiative film h_rad = 4 eps sigma T^3 (T = %g K); eps %.2f -> %.2f adds %.1f W/m2K; speed-up of wall-to-air heat flow = (h_conv + h_rad,hi) / (h_conv + h_rad,lo) for h_conv 2 / 5 / 15 W/m2K (still / natural / forced). Stray-light: a diffuse bounce keeps rho = 0.8 (light) or 0.05 (black): after n = 2 bounces ghost power %.2f vs %.4f.
    PRISM ELBOWS: a right-angle total-internal-reflection prism turns the beam with ~0 mirror loss; bare faces lose 4 %% each (R = 0.04), AR faces 0.5 %%; silver mirror 0.97: transmission through one elbow (two faces): bare %.3f, AR %.3f, mirror %.2f; a clear prism elbow does not need the lane to be straight, which is the point for curved or branching paths.
    GEL DIMPLES: a dimple filled with clear gel is a microlens (the  coat/dimple/fill item): focuses / collimates, widens acceptance, and breaks up the thermal boundary layer; here only counted as a place to apply it."""
    h_rad = lambda e: 4 * e * _SIG * T_K ** 3
    d = h_rad(eps_hi) - h_rad(eps_lo)
    sp = [(hc + h_rad(eps_hi)) / (hc + h_rad(eps_lo)) for hc in h_conv]
    ghost = (rho_light ** n_bounce, rho_black ** n_bounce)
    el = {'bare faces': (1 - R_bare) ** 2, 'AR faces': (1 - ar) ** 2, 'silver mirror': mirror}
    app = {
        'SC--1 relay cans': {'black': 'yes: black can walls, but NOT inside the beam path (ghost light)', 'prism': 'yes: elbows at the coupling can turn the lane', 'dimple': 'yes: dimple lens at the can window collimates', 'where': 'coupling can window / bend'},
        'SC--2/4 clear carriers + capsules with dots': {'black': 'yes: black back wall behind the lane only', 'prism': 'partial: carriers can be shaped as prisms (bench)', 'dimple': 'yes: gel dimples on the carrier face = lens', 'where': 'carrier face'},
        'SC--3 jitter-matched beams': {'black': 'yes: kills stray light that pollutes the pilot sensor', 'prism': 'yes: prism angles focus + spread (field-for-size trade)', 'dimple': 'yes: lenslet array sensor', 'where': 'sensor housing / pilot'},
        'SC--5 damper lining': {'black': 'yes: the lining is already dark; add emissive skin so the heat-reuse loop sees it', 'prism': 'no', 'dimple': 'yes: dimples trap gel and break the boundary layer', 'where': 'lining'},
        'SC--6 ceiling light strip': {'black': 'yes: black floor and sides of the lane (stray light)', 'prism': 'yes: elbow where the strip turns', 'dimple': 'yes: dimples in the lane ceiling = lens line', 'where': 'lane edges'},
        'SC--1 vented half-pipe': {'black': 'yes: black pinhole plate = extra h_rad (x%.2f at 5 W/m2K)' % sp[1], 'prism': 'no', 'dimple': 'yes: dimples around the pinholes', 'where': 'perforated wall'},
        'SC--2 light-aimed hops': {'black': 'yes: black catcher walls absorb ricochet glints', 'prism': 'yes: reverse prism aims the hop beam', 'dimple': 'yes: dimples in the trough guide', 'where': 'catcher / trough'},
        'SC--3 pilot feedback': {'black': 'yes: black sensor tube = fewer ghost pulses', 'prism': 'yes: prism or reverse prism at one end / both / middle', 'dimple': 'yes: dimple lenslet array', 'where': 'sensor end'},
        'SC--4 clear bodies': {'black': 'partial: black only on the jacket', 'prism': 'yes: prism-shaped clear bodies', 'dimple': 'yes: clear gel dimples', 'where': 'body skin'},
        'SC--5 sausage neck': {'black': 'yes: neck skin radiates heat', 'prism': 'no', 'dimple': 'partial: dimples on the neck wall', 'where': 'neck wall'},
        'SC--8 fins': {'black': 'yes: black fins are the standard emissivity win (forced air: small)', 'prism': 'no', 'dimple': 'yes: dimpled fin = boundary-layer break', 'where': 'fin surface'}}
    return {**_W67(sp[0], sp[1], sp[2], 'speed-up of wall heat flow by black walls (eps 0.05 -> 0.90): still / natural / forced air',
        'BLACK WALLS (eps 0.05 -> 0.90, 310 K) add %.1f W/m2K of radiation: x%.2f in still air, x%.2f in natural convection, x%.2f in forced air (the radiation is a fixed add, so it matters most when the air is still). Stray light after 2 diffuse bounces drops from %.2f to %.4f of the beam. PRISM ELBOWS: one TIR elbow keeps %.3f with AR faces (%.3f bare, %.2f silver mirror), and works on curved / branching lanes. GEL DIMPLES: microlens plus boundary-layer break. Applied to 11 picks (table in the result): black walls %s, prism elbows %s, gel dimples %s (black walls never in the beam path). No over-unity: the radiation only moves heat, it does not make any.'
        % (d, sp[0], sp[1], sp[2], ghost[0], ghost[1], el['AR faces'], el['bare faces'], el['silver mirror'], *[('%d yes + %d partial + %d no' % tuple(sum(1 for v in app.values if v[k].startswith(w)) for w in ('yes', 'partial', 'no')) ) for k in ('black', 'prism', 'dimple')]),
        'Stefan-Boltzmann linearized; emissivities and bounce reflectances ASSUMED; bench test'), 'h_rad_add_W_m2K': d, 'speedups': sp, 'ghost': ghost, 'elbow_T': el, 'applications': app}

def his_fin_ways_t3267u(dT=20.0, k_Al=200.0, H_mm=40.0, t_mm=1.5, p_mm=8.0, hex_a_mm=3.0, hex_pitch_mm=6.0, h_air=(8.0, 15.0, 100.0), h_gel=50.0, h_liq=300.0, h_two=3000.0, tile_pitch_mm=40.0, tile_H_mm=30.0, gap_mm=2.0, k_gel=0.5, h_cp=2000.0):
    """ (SC--8 fins): '.' FOUND in the record (-, Sat Nov 21, 2026 7:28-): (1)  sink heat UNDERNEATH (a cold plate under the chip), or both sides (HBIDICOOL1); (2)  ''; (3)  '' (HIMMERS1); (4)  ''; also #6970 hexagon tiles with cooling fluid / gel channels BETWEEN the pieces; and -era 'little line fins near chambers made of different things' (chamber port fins, PPA-16).
    This sim rebuilds each option per m2 of base, dT = %g K, aluminium (k = %g): plate fins (H %g mm, t %g mm, pitch %g mm) vertical natural / horizontal natural / forced; elongated hex pins (across-flats %g mm, pitch %g mm, same height; direction tolerant: no orientation penalty); gel / mat (equivalent h 50); single-phase dielectric liquid (h 300) bare and WITH submerged fins; two-phase (h 3000); HEX TILES with gel channels between them (2 mm gap, k_gel 0.5, pitch 40 mm, height 30 mm); UNDERNEATH liquid cold plate (equivalent h 2000 on the underside) + top fins (BOTH sides). h_air worst/mid/best = 8 (horizontal natural) / 15 (vertical natural) / 100 (forced) W/m2K from the  record."""
    H = H_mm * 1e-3; t = t_mm * 1e-3; p = p_mm * 1e-3
    def eta(h, tt): m = _m67.sqrt(2 * h / (k_Al * tt)); return _m67.tanh(m * H) / (m * H)
    gap_pl = (p - t) * 1e3; gap_hx = (hex_pitch_mm - hex_a_mm)
    fg = lambda gap, nat: min(1.0, gap / 8.0) if nat else 1.0   # crude chimney choke for natural convection (gap < 8 mm ASSUMED)
    def plate(h, nat=None): nat = (h <= 20) if nat is None else nat; h = h * fg(gap_pl, nat); return (1 - t / p) * h + (2 * H / p) * h * eta(h, t)
    a = hex_a_mm * 1e-3; pitch = hex_pitch_mm * 1e-3; per = 6 * a / _m67.sqrt(3); Acell = _m67.sqrt(3) / 2 * pitch ** 2; Apin = 3 * _m67.sqrt(3) / 2 * (a / _m67.sqrt(3)) ** 2
    def hexp(h): h = h * fg(gap_hx, h <= 20); d_eq = per / _m67.pi; m = _m67.sqrt(h * per / (k_Al * Apin)); et = _m67.tanh(m * H) / (m * H); return (1 - Apin / Acell) * h + per * H / Acell * h * et
    def tile_gel: perim = 6 * (tile_pitch_mm * 1e-3 / _m67.sqrt(3)); Ac = _m67.sqrt(3) / 2 * (tile_pitch_mm * 1e-3) ** 2; h_side = k_gel / (gap_mm * 1e-3); return h_side * perim * tile_H_mm * 1e-3 / Ac
    out = {}
    for i, (nm, h) in enumerate((('worst: horizontal natural (h 8)', h_air[0]), ('mid: vertical natural (h 15)', h_air[1]), ('best: forced air (h 100)', h_air[2]))):
        bare = h; pf = plate(h); pf_h = plate(h_air[0]) if i == 1 else pf; hx = hexp(h)
        out[nm] = {'bare_wall': h * dT, 'plate_fins': pf * dT, 'hex_pins': hx * dT, 'hex_over_plate': hx / pf, 'fin_over_bare': pf / bare}
    liq = {'gel / mat (h 50, no fins)': h_gel * dT, 'single-phase dielectric (h 300, no fins)': h_liq * dT, 'single-phase + submerged plate fins': plate(h_liq) * dT, 'two-phase boiling (h 3000, no fins)': h_two * dT, 'hex tiles with gel channels between (the #6970)': tile_gel * dT, 'UNDERNEATH liquid cold plate (h 2000) alone': h_cp * dT, 'BOTH SIDES: cold plate under + mid-case air fins on top': (h_cp + plate(h_air[1])) * dT, 'BOTH SIDES + liquid-immersed fins on top': (h_cp + plate(h_liq)) * dT}
    mid = out['mid: vertical natural (h 15)']; ratio = liq['single-phase + submerged plate fins'] / mid['plate_fins']
    best = max(liq, key=liq.get)
    return {**_W67(out['worst: horizontal natural (h 8)']['plate_fins'], mid['plate_fins'], out['best: forced air (h 100)']['plate_fins'], 'W per m2 of base from vertical plate fins at 20 K: worst (horizontal natural) / mid (vertical natural) / best (forced air)',
        'The fin ways rebuilt (per m2 base, 20 K): bare wall %.0f / %.0f / %.0f W (worst / mid / best air); plate fins %.0f / %.0f / %.0f (x%.1f at natural vertical); elongated hex pins %.0f / %.0f / %.0f = %.2f / %.2f / %.2f of the plate fins ( record, other dimensions: 0.58 natural, 0.64 forced. The ratio depends on pin dimensions: pins give more area per footprint, but in natural convection a narrow pin gap (3 mm vs 6.5 mm) chokes the chimney flow (crude factor, ASSUMED), which is what puts the hex pins below the plate fins; forced-air pressure drop is NOT modelled, so the forced-air ratio is an upper bound. Hex pins keep direction tolerance, and in the tile form work as gel channels). Encasing instead of fins (): gel / mat %.0f, single-phase dielectric %.0f, liquid + submerged fins %.0f (x%.0f the air fins here; the record said ~24x on its own geometry: same order, same direction), hex tiles with gel channels %.0f, two-phase %.0f; underneath cold plate %.0f; both sides %.0f. Best single option here: %s (%.0f W/m2). APPLIED to the tunnel wall / carrier items (SC--1/8): the outside film decides, so fins + forced air come before slots; pinholes carry about x%.1f of the still-air film only with a fan or piston (see the pinhole sim); black fins add h_rad (see the black-wall sim). Materials: Al / Cu / graphite are real; the unmade materials stay as options. Needs a bench test; no measured parts.'
        % (out['worst: horizontal natural (h 8)']['bare_wall'], mid['bare_wall'], out['best: forced air (h 100)']['bare_wall'], out['worst: horizontal natural (h 8)']['plate_fins'], mid['plate_fins'], out['best: forced air (h 100)']['plate_fins'], mid['fin_over_bare'], out['worst: horizontal natural (h 8)']['hex_pins'], mid['hex_pins'], out['best: forced air (h 100)']['hex_pins'], out['worst: horizontal natural (h 8)']['hex_over_plate'], mid['hex_over_plate'], out['best: forced air (h 100)']['hex_over_plate'],
           liq['gel / mat (h 50, no fins)'], liq['single-phase dielectric (h 300, no fins)'], liq['single-phase + submerged plate fins'], ratio, liq['hex tiles with gel channels between (the #6970)'], liq['two-phase boiling (h 3000, no fins)'], liq['UNDERNEATH liquid cold plate (h 2000) alone'], liq['BOTH SIDES: cold plate under + mid-case air fins on top'], best, liq[best], 959.0 / 200.0),
        'fin efficiency tanh(mH)/mH (adiabatic tip); h bands public and ASSUMED; no measured parts; compare  /  records'), 'air': out, 'encase': liq, 'ratio_liq_fins_over_air_fins': ratio, 'record': {'': 'underneath / both', '': 'asked for a picture with fins', '': 'rectangular stretched vertical or hex stretched', '': 'encase in gel/mat/water instead of or with fins', '': 'apply to all'}}

def filing_updates_t3267u:
    """ (SC--7 second half): 'list which of the FILINGS could use improvement updates (what would change and why; content only, NOTHING filed; the + counsel's call)'. Built from a term grep of the extracted filed texts (PPA-16, PPA-17, FS-A/C/E/G, PPA-18) and the unfiled drafts (PPA-19, 20A, 20B) done in this run (evidence strings below are what the grep did and did not find); every item is a CONTENT candidate. Filed provisionals cannot be edited: a change is a new provisional or a supplement / the later nonprovisional (counsel's and the call); the unfiled drafts PPA-19 / 20A / 20B can simply take the text before filing."""
    U = [
        {'id': 'FU-1', 'filing': 'PPA-16 (64/205,358, filed Nov 24, 2026)', 'topic': 'relay can: filler / coating / cleaner', 'exists': 'coupling cans are in the spec; AR coatings appear only in a generic materials list; no index-matched gel bridge, no cleaner-in-can text found', 'change': 'add the can interface levers and numbers (bare can T 0.767, AR 0.5 % 0.951, AR 0.2 % + gel-matched + cleaned 0.987; relay reach 17 / 137 / 696 m at 1 m hops) as embodiments and dependent claims', 'why': 'the lever ranking (coating > filler > cleaner) is the practical content a nonprovisional would claim', 'risk': 'index-matching gel and AR coatings are public: claim only the can-in-lane combination'},
        {'id': 'FU-2', 'filing': 'PPA-16', 'topic': 'clear carriers and capsules with dots', 'exists': "'capsules, dots' appear in [0003] and 18 capsule mentions; no clear / transparent carrier text, no dot-count metering text", 'change': 'add clear carriers on a light lane (x + y at 1 m hop 1.17 mid), gel-bridged carrier faces, and the HONEST dots finding: dots do not raise energy per volume by packing (break-even intrinsic gain 3.5 / 1.8 / 1.16, OPEN) but give metering (0.023 % steps), containment and data (12 bits count level)', 'why': 'avoids over-claiming energy density; the metering / ledger use is the defensible part', 'risk': 'microencapsulation is public; the combination with the lane and ledger is the candidate'},
        {'id': 'FU-3', 'filing': 'PPA-16 (claim 7, FIG. 17 chamber port fins)', 'topic': 'the fin ways', 'exists': 'chamber port fins and linings of selected materials (claim 7); no plate-vs-hex or immersion-with-fins comparison', 'change': 'add the fin-way set: vertical plate fins, hex pins (direction tolerant), liquid-immersed fins, hex tiles with gel channels, underneath + both-sides cooling, black fin skin', 'why': 'ties - cooling record to the filed fins; the record is not in any filing', 'risk': 'fins and immersion are public: claim the placement with the carrier / chamber arrangement only'},
        {'id': 'FU-4', 'filing': 'PPA-FS-C (64/205,061) and PPA-16', 'topic': 'half-pipe hops, light-aimed release, wall rescue', 'exists': 'half-pipe lanes on a slight decline, ricochet or boost, pin to wall or ceiling, control layer timing (FS-C); hops and ricochets (PPA-16 [0026])', 'change': 'add pilot-measured release (speed and angle) with a trough catcher and wall-redirect rescue, the duct-headroom angle limit, and relay chains (mid capture 0.17 open-loop cup to ~1.0 light-aimed trough)', 'why': 'light-aimed release is the new element; the open-loop hop is already disclosed', 'risk': 'all capture numbers are ASSUMED-model; bench test first'},
        {'id': 'FU-5', 'filing': 'PPA-17 (64/206,028, claim 82 optical isolator)', 'topic': 'Faraday isolator placements and the diode-pin / pilot sensors', 'exists': "claim 82 recites an optical isolator against back-reflection into sources; 'quad / photodiode' once; no pilot-beam feedback, no retro-pilot return isolator, no case-window isolator", 'change': 'add isolators at each laser, on the retroreflected pilot return and in the case window (return after isolator -28 / -44 / -68 dB), and the pilot-loop sensor set (far quad + reverse prism, retro, middle pins, edge pins, dimple lenslet array; both-ends local loop)', 'why': 'places and loop closure are new; the isolator alone is public', 'risk': 'FSO terminals with FSM + beacon feedback are public (see prior-art screen): claim the lane-array and many-small-beams case only'},
        {'id': 'FU-6', 'filing': 'NONE (gyroscope stabilizer): candidate for PPA-19 / 20A / 20B drafts or a new provisional', 'topic': 'gyroscope / gimbal / self-righting for beam wobble', 'exists': "'gimbal' appears only in PPA-19 (drone); 'stabiliz' and 'gyro' appear in no filing: this is NEW MATTER", 'change': 'describe the hybrid stabilizer (fast gyro / inertial + slow optical pilot; passive gyro alone drifts 6.8 mrad / 60 s; self-righting = levelling reference, not a damper), mid 10.8 Tb/s vs 3.6 rigid', 'why': 'the gyroscope idea was never captured; the HYBRID is the working form', 'risk': 'gyro + beacon pointing is public; claim only the lane-array integration, if at all'},
        {'id': 'FU-7', 'filing': 'PPA-17 (damping, foams) and PPA-FS-E / FS-C (noise dampener)', 'topic': 'damper lining types, cleaner, heat reuse', 'exists': "foams that seal and damp (PPA-17), 'noise-dampening material' (FS-E), elastic buffering (FS-C); 'eddy' and 'viscoelastic' appear in no filing; piezo recapture appears in PPA-17 and PPA-18", 'change': 'add the damper-type ranking (viscoelastic best alone: 3 bounces; eddy-current + viscoelastic hybrid best overall: 2 bounces at mid), the cleaner (fouling raises bounces 5 to 7), and the honest recovery cap (heat reuse ~1.9 % + piezo ~5 %, stack 6.2 % of a 225 uJ impact: bookkeeping, not power)', 'why': 'the hybrid lining and the recovery cap are new content; the cap prevents overclaiming', 'risk': 'eddy and viscoelastic dampers are public: claim the hop-catcher lining only'},
        {'id': 'FU-8', 'filing': 'PPA-16 / PPA-17 / PPA-20A (strips, light lane)', 'topic': 'ceiling light strip and layout rotation', 'exists': "'strip' in PPA-16 is a magnetic strip; no light-lane strip layout text", 'change': 'add the lane layout set (ceiling / floor / sides / rings / + / x / rotated): single flat strips within ~3 % of each other, crosses lose most (0.64-0.89), ceiling cleaner than floor by gravity', 'why': 'documents that shape is a packing choice, not a capacity win', 'risk': 'low novelty; defensive disclosure only'},
        {'id': 'FU-9', 'filing': 'PPA-20A / 20B drafts (unfiled; vented walls, tunnel wall)', 'topic': 'vented half-pipe pinholes', 'exists': "'perforat / vented' appears once in PPA-20A; 'pinhole' appears in no filed text", 'change': 'add the no-compromise pinhole window (0.2 mm at 5 % open: hold 0.9999, ligament 0.77, splash 493 Pa, light leak 1e-4; 205 / 959 / 1787 W/m2 at 10 / 50 / 100 Pa vs still-air film 200; air-piston speed limit 7.8 to 17.6 m/s)', 'why': 'gives a bounded, testable claim region', 'risk': 'perforated heat-exchange walls are public: claim the hold-and-splash-bounded window with carriers only'},
        {'id': 'FU-10', 'filing': 'PPA-17 (latch types, claims 75-84) and PPA-20A (latches)', 'topic': 'sausage-neck latch shapes, sizes, materials, strips, big + small', 'exists': "latch / lever types incl. bistable snap-through (PPA-17), valves; 'sausage', 'neck', 'diverse', 'vote', 'pilot-operated' appear in no filing", 'change': 'add the shape x size table (best shape per neck ratio: bistable snap-gate; strips as the space winner 13 % vs ball 50 %; big + small pilot-operated as the seal winner), diverse-shape pair + 2-of-3 vote (0.35 % vs same-shape pair 0.73 % vs single 5 %)', 'why': 'diverse-shape voting is new; handbook valve shapes are public', 'risk': 'check-valve and 2oo3 voting are public; claim the neck-in-chain use'},
        {'id': 'FU-11', 'filing': 'PPA-16 (clear fill, annular / jacket 6 mentions)', 'topic': 'clear bodies and absorbing fills (water, gel)', 'exists': 'annular / jacket text exists in PPA-16; no wavelength-specific absorption rule, no clear-core-with-water-jacket', 'change': 'add the rule: fill in the beam only at 0.85 um or with low-absorbing swap-in; at 1.55 um use thin coat (0.905) or annular channel (0.980); the water jacket doubles as the cooling loop', 'why': 'shows the owner knows water kills 1.55 um (2e-9 through 20 mm)', 'risk': 'medium; coaxial / jacketed fibers are public'},
        {'id': 'FU-12', 'filing': 'PPA-17 (dimpled cold plates) and PPA-FS-G (hex tiles)', 'topic': 'prism elbows, black walls, gel dimples', 'exists': "'dimple' only as a cooling surface (PPA-17 ¶101, claim 109); 'emissiv' twice in PPA-17; prism text exists in PPA-16/17/FS-A", 'change': 'add black walls (x3.5 still / x2.1 natural / x1.4 forced), TIR prism elbows (0.990 AR vs 0.922 bare), gel dimples as microlenses in the lane', 'why': 'dimple as optics is new in the filings', 'risk': 'public optics; claim the lane / can use'},
        {'id': 'FU-13', 'filing': 'PPA-FS-G (hex tiles with channels) and PPA-19 / 20A drafts', 'topic': 'hexagon tiles with gel channels, cooling both sides', 'exists': "hexagon named as a first test shape (FS-G, 'not a lock'); no gel-channel tile cooling numbers", 'change': 'add hex tiles with gel channels (15,000 vs 1,000 W/m2 gel-only at 20 K, model), underneath + both-sides cooling', 'why': 'ties the #6970 words to a number', 'risk': 'model-only numbers; bench test'},
        {'id': 'FU-14', 'filing': 'PPA-18 (64/206,175, follower recapture)', 'topic': 'recovery cap', 'exists': "'follower' recapture is claimed; piezo (4 mentions)", 'change': 'add a one-line honest cap: recovered impact energy is ~6 % at most (bookkeeping, not power), so no claim implies net gain', 'why': 'protects against an over-unity reading', 'risk': 'none: it narrows'},
    ]
    nf = {}
    for u in U:
        key = u['filing'].split(' (')[0].split(' and ')[0]
        nf[key] = nf.get(key, 0) + 1
    new_matter = [u['id'] for u in U if 'NONE' in u['filing'] or 'no filing' in u['exists'].lower or 'appear in no filing' in u['exists'] or 'new matter' in u['exists'].lower]
    return {**_W67(len(U), len(U), len(U), 'filing-update candidates listed (content only; nothing filed)',
        '%d candidate content updates across the filed provisionals PPA-16, PPA-17, FS-C, FS-E, FS-G, PPA-18 and the unfiled drafts PPA-19 / 20A / 20B; items touching terms found in NO filed text (new matter): %s. Filed provisionals cannot be edited; a new provisional or supplement is counsel\'s and the call (noted the owner must wait for the free lawyer). Nothing was filed, sent or paid.' % (len(U), ', '.join(new_matter)),
        'grep of extracted filed text in this run; numbers are the sims of this run (ASSUMED models); counsel decides'), 'updates': U, 'by_filing': nf, 'new_matter': new_matter}

def sealed_choices_t3267u:
    """NEW optional ideas for : kept SEALED as numbered choices; the only if selection open."""
    C = [
        (1, 'Frequency-split stabilizer', 'Fast gyro / inertial loop, slow optical pilot loop, radio for housekeeping only, plus a hop-local receiver tracking loop (shortest delay): each loop works where it is fastest.', 'gyro_stabilizer_options_ + pilot_feedback_sensors_'),
        (2, 'Dot-count ledger capsule', 'Use the dots in the capsule as a light-readable fill ledger (count levels, metering 0.023 % steps, containment) instead of as an energy-density claim.', 'capsule_dots_energy_'),
        (3, 'Lane edge snapped to the carrier rows', 'Set the light-strip edge on a lattice row line and put the lane on the ceiling first (gravity keeps it clean).', 'light_strip_layouts_'),
        (4, 'Black perforated fin', 'A black pinhole-vented plate fin for the tunnel wall: radiation plus through-flow in one skin (0.2 mm at 5 % open window).', 'pinhole_vent_cool_speed_ + apply_prism_black_dimple_ + his_fin_ways_'),
        (5, 'Water-jacket light tube', 'Clear central light channel with an annular water jacket that is also the circulated cooling loop (the no-light case work made into one tube).', 'clear_body_encase_'),
        (6, 'Three-stage latch ladder', 'Strip array as a soft first stage, diverse-shape latch pair as the second, big + small pilot-operated latch as the final seal, 2-of-3 vote across them.', 'latch_shapes_sizes_materials_')]
    return {**_W67(len(C), len(C), len(C), 'new optional design choices', '%d new sealed choices CHOICE--1..%d: %s.' % (len(C), len(C), '; '.join('%d %s' % (c[0], c[1]) for c in C)), 'optional ideas; sealed by rule'), 'choices': [{'n': c[0], 'name': c[1], 'text': c[2], 'sim': c[3]} for c in C]}

def adopt_everywhere_t3267u:
    """Map every PICK of  /  (SC--1..6 and SC--1..8) to the sim that serves it, and count sims serving each."""
    M = {'PICK--1': 'relay_can_fillers_ + fill_coat_clean_survey_ + faraday_places_', 'PICK--2': 'clear_carrier_fill_coat_clean_', 'PICK--3': 'gyro_stabilizer_options_ + prism_focus_spread_',
         'PICK--4': 'capsule_dots_energy_', 'PICK--5': 'damper_types_cleaner_reuse_', 'PICK--6': 'light_strip_layouts_',
         'PICK--1': 'pinhole_vent_cool_speed_', 'PICK--2': 'hop_shapes_configs_', 'PICK--3': 'pilot_feedback_sensors_', 'PICK--4': 'clear_body_encase_',
         'PICK--5': 'latch_shapes_sizes_materials_', 'PICK--6': 'prior pick (yes) -> existing sim of SC--6', 'PICK--7': 'apply_prism_black_dimple_ + filing_updates_', 'PICK--8': 'his_fin_ways_'}
    return {**_W67(len(M), len(M), len(M), 'picks mapped to sims', '%d picks mapped; every pick has at least one sim.' % len(M), 'registry map'), 'map': M}
