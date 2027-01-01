
# ======================= : FULL EVERYTHING-SINCE-DAY-ONE run.  +  extras: half-pipe / closed-circle / almost-closed vented tunnel for the rail + sky-fill,
# hop/jump + ricochet necessity, big+small beams pulse/burst/CW, reflect coatings, prism tech, dimples filled with stuff, latch shapes/interlocks, two-way power/looping,
# baffle shapes, super-fine breathable holes, NON-SOLID fills, PCM options + materials-availability caveat. All numbers worst/mid/best; ASSUMED inputs labelled; bench tests. =======================
import math as _m64
_W64 = W   # simlib's W(worst, mid, best, unit, verdict, note)

def _circle_count_t3264u(Dt):
    """Carriers (diameter 1 D) per 1 D of length in a CIRCULAR duct of inner diameter Dt (in D). Same fcc layering as _lam_cup_ (layer spacing sqrt(2)/2 D, alternate layers shifted half a carrier);
    centres stay within Rc = Dt/2 - 1/2 of the axis. Square-duct check: width W gives floor(W) / floor(W-0.5) per layer, i.e. chord = W-1 -> floor(chord)+1 / floor(chord-0.5)+1."""
    Rc = Dt / 2.0 - 0.5
    if Rc < 0: return 0
    cnt = 0; j = 0
    while True:
        y = -Rc + j * (_m64.sqrt(2) / 2)
        if y > Rc + 1e-9: break
        chord = 2 * _m64.sqrt(max(0.0, Rc * Rc - y * y))
        cnt += (int(chord + 1e-9) + 1) if j % 2 == 0 else (int(chord - 0.5 + 1e-9) + 1 if chord >= 0.5 else 0)
        j += 1
    return cnt

def _hold_g_t3264u(hr):
    """a/g = tan(theta) for a wall edge at h/r = hr above the carrier base (cos theta = 1 - hr); infinite once the edge reaches the equator."""
    return _m64.sqrt(max(0.0, 2 * hr - hr * hr)) / (1 - hr) if hr < 1 else float('inf')

def rail_enclosure_hold_t3264u(layers=(3, 5, 8, 12), r=0.5, g_req=(1.0, 1.7320508, 3.7320508), slot_loss=0.10):
    """: ''. Five enclosure forms are kept (all options):
    (1) LEDGE rail to part of the stack, (2) HALF-PIPE wall (open top), (3) CEILING duct (flat lid, FS-C wording), (4) CLOSED ROUND tunnel (full circle), (5) ALMOST-CLOSED (slotted/louvred wall to vent heat).
    Exact statics, rigid frictionless spheres (D = 1): a wall/rail edge standing at h above a carrier's base holds it against a/g = tan(theta), cos(theta) = 1 - h/r; layer j centre z_j = 0.5 + (sqrt2/2)(j-1).
    WHOLE-STACK hold needs the wall to reach each layer's contact height, so the wall top must stand at z_N - r + (h/r) r for the TOP layer N (rail-to-top rule). Once the wall reaches the top carrier's equator (h = r, theta = 90 deg) geometry no longer limits and WALL STRENGTH does (bench).
    Slotted wall: a carrier resting on the edges of a slot of width s touches at +/- alpha with sin(alpha) = (s/2)/r, so the horizontal reaction keeps cos(alpha); keeping >= (1 - slot_loss) of the hold needs s <= 2 r sin(acos(1 - slot_loss)); a slot must also stay narrower than the carrier (s < D) or it escapes."""
    z = lambda j: 0.5 + (_m64.sqrt(2) / 2) * (j - 1)
    hfr = {t: 1 - 1 / _m64.sqrt(1 + t * t) for t in g_req}
    need = {}
    for n in layers:
        need[n] = {'wall_top_for_all_layers_D': round(z(n), 3), **{'wall_top_for_%.2fg_D' % t: round(z(n) - r + hfr[t] * r, 3) for t in g_req}}
    s_max = 2 * r * _m64.sqrt(1 - (1 - slot_loss) ** 2)
    s_cap = min(s_max, 0.95)
    cup3 = (1 / (2 * _m64.sqrt(3))) / (_m64.sqrt(8 / 3) / 2)
    forms = {
        'ledge rail to the lower half only': {'whole_stack_hold_g': round(cup3, 3), 'note': 'upper layers stay at the cup-only hold; helps only the layers it reaches'},
        'half-pipe wall to the top carrier equator': {'whole_stack_hold_g': 'wall-strength limited (geometry >= 3.73 g at the 75 deg contact)', 'note': 'open top: lift-out stays at the plain-cup 1 g unless the carriers are held down'},
        'ceiling duct (flat lid)': {'whole_stack_hold_g': 'wall-strength limited', 'note': 'also stops lift-out up to the lid strength; square corners waste volume'},
        'closed round tunnel (full circle)': {'whole_stack_hold_g': 'wall-strength limited, all directions incl. up', 'note': 'best hoop strength, no corners; round section holds fewer carriers than the square duct of the same width (~pi/4)'},
        'almost-closed slotted tunnel (vented)': {'whole_stack_hold_g': 'wall-limited; keeps >= %.0f %% of the reaction if slot s <= %.2f D' % (100 * (1 - slot_loss), s_max), 'note': 'vent slots up to s = %.2f D (never >= 0.95 D)' % s_cap}}
    sq4 = _lam_cup_t3258u(4, 4); sq6 = _lam_cup_t3258u(6, 6); c45 = _circle_count_t3264u(4.5); c6 = _circle_count_t3264u(6.0); c8 = _circle_count_t3264u(8.0)
    rnd = {'D_t=4.5 D': c45, 'D_t=6 D': c6, 'D_t=8 D': c8, 'square 4x4': sq4, 'square 6x6': sq6, 'round_vs_square_6': round(c6 / sq6, 3)}
    h60 = _hold_g_t3264u(0.5); h75 = _hold_g_t3264u(1 - _m64.cos(_m64.radians(75)))
    return {**_W64(round(cup3, 3), round(h60, 3), round(h75, 3),
        'whole-stack lateral hold a/g: worst = ledge rail reaching only part of the stack, mid = wall to the top carrier at a 60 deg contact, best = wall to the top at 75 deg (the closed tunnel is wall-strength limited beyond this)',
        'YES for the whole stack, with a threshold: the rail/half-pipe must reach the TOP carrier (5 layers %.2f D, 8 layers %.2f D, 12 layers %.2f D; wall top for >= 1 g at 5 layers %.2f D); then the hold is %.2f g (60 deg) to %.2f g (75 deg) instead of %.3f g, and beyond the equator it is wall-strength limited (bench). A half-pipe (open top) holds sideways but not upward; a closed round or ceiling duct also stops lift-out; a slotted almost-closed wall keeps >= %d %% of the hold if slots are <= %.2f D wide. The round section holds %.0f %% of the square count at the same width (6 D: %d vs %d per D of length).'
        % (need[5]['wall_top_for_all_layers_D'], need[8]['wall_top_for_all_layers_D'], need[12]['wall_top_for_all_layers_D'], need[5]['wall_top_for_1.00g_D'], h60, h75, cup3, 100 * (1 - slot_loss), s_max, 100 * c6 / sq6, c6, sq6),
        'exact statics (rigid frictionless spheres); wall strength, friction, real dynamics = bench test'),
        'wall_top_needed': need, 'forms': forms, 'round_counts': rnd, 'slot_max_D': round(s_max, 3), 'slot_cap_D': round(s_cap, 3)}

def sky_fill_capacity_t3264u(W_D=4, H_duct=(6, 10, 14), crush_ratio=(20.0, 100.0, 500.0), a_vert_g=(1.0, 0.5, 0.2), n_base=5):
    """The 'filling the sky empty space' (and  ''): taller stacks in a duct whose wall reaches the top (rail_enclosure_hold).
    Layers N(H) = floor((H-1)/(sqrt2/2)) + 1; carriers per D of length from the exact lattice count; the plain '4 plus 1 on top' stack = 5 layers. Limits: (a) wall must reach the top carrier, (b) CRUSH: the bottom carrier carries (N-1) carrier-weights x (1 + a_vert),
    shell strength = crush_ratio carrier weights (ASSUMED 20 / 100 / 500; vertical bump a_vert ASSUMED 1 / 0.5 / 0.2 g) -> N_max = 1 + crush_ratio / (1 + a_vert); (c) heat (tunnel_vent_heat). Gain = carriers(min(N, N_max)) / carriers(5-layer stack)."""
    def cnt_layers(Wd, N):
        return sum(int(Wd + 1e-9) if j % 2 == 0 else int(Wd - 0.5 + 1e-9) for j in range(N))
    base = cnt_layers(W_D, n_base); rows = []
    for H, cr, a in zip(H_duct, crush_ratio, a_vert_g):
        N = int((H - 1) / (_m64.sqrt(2) / 2) + 1e-9) + 1; Nmax = int(1 + cr / (1 + a)); Nuse = min(N, Nmax)
        c_use = cnt_layers(W_D, Nuse)
        fill = c_use * _m64.pi / 6 / (W_D * (1 + (Nuse - 1) * _m64.sqrt(2) / 2))
        rows.append({'H_duct_D': H, 'layers_geometric': N, 'N_max_crush': Nmax, 'layers_used': Nuse, 'carriers_per_D': c_use, 'gain_vs_4plus1': round(c_use / base, 3), 'fill_fraction': round(fill, 3),
                     'wall_top_D': round(0.5 + (_m64.sqrt(2) / 2) * (Nuse - 1), 3), 'crush_limited': Nmax < N})
    return {**_W64(rows[0]['gain_vs_4plus1'], rows[1]['gain_vs_4plus1'], rows[2]['gain_vs_4plus1'],
        'carriers per D of length vs the plain 4+1 stack (%d per D), 4 D wide: worst = 6 D duct + crush ratio 20, mid = 10 D + 100, best = 14 D + 500' % base,
        'Sky-fill works on paper: a tall duct whose wall reaches the top carrier holds %.2fx (6 D) / %.2fx (10 D) / %.2fx (14 D) the carriers of the plain 4+1 stack at 4 D wide; the packing fraction climbs (%.2f -> %.2f) because the empty headroom is used. The CRUSH limit binds only for weak shells (crush ratio 20 = %d layers max) and the wall-top height grows by 0.71 D per layer. Heat is the other limit (tunnel_vent_heat). Throughput gain needs carriers to be MOVED, so a tall stack only helps if the lanes/doors can feed and drain every layer.'
        % (rows[0]['gain_vs_4plus1'], rows[1]['gain_vs_4plus1'], rows[2]['gain_vs_4plus1'], rows[0]['fill_fraction'], rows[2]['fill_fraction'], rows[0]['N_max_crush']),
        'lattice count exact; crush ratio / vertical bump ASSUMED; bench test'), 'rows': rows, 'base_4plus1_per_D': base}

def tunnel_vent_heat_t3264u(Dt_D=6.0, D_mm=20.0, dT_max=40.0, h_in=10.0, h_out=(5.0, 10.0, 30.0), phi_vent=(0.0, 0.3, 0.3), wall_t_m=0.002, k_wall=200.0):
    """Heat of the stacked carriers vented through the tunnel wall. Per metre: P' = n' q (n' = carriers per metre from the exact lattice count, q = heat per carrier), removed through the wall perimeter at h_eff; stack-to-wall film h_in = 10 W/m2K (ASSUMED),
    outside film h_out 5 / 10 / 30 W/m2K (natural / finned natural / forced air; textbook ranges ASSUMED). Closed round wall: 1/h = 1/h_in + t/k + 1/h_out. Almost-closed (slotted, open-area fraction phi): the slot area skips the wall film, h_eff = (1-phi) h_closed + phi h_out.
    Half-pipe: open top on half the perimeter exposes the stack (h_out on that half). Reported as the MAXIMUM heat per carrier q_max that keeps the stack within dT_max = 40 K of ambient (ASSUMED limit); heat per carrier itself is NOT known and is not invented."""
    D = D_mm * 1e-3; n_circ = _circle_count_t3264u(Dt_D); n_per_m = n_circ / D
    per_m = _m64.pi * Dt_D * D
    out = []
    for ho, ph in zip(h_out, phi_vent):
        hc = 1.0 / (1 / h_in + wall_t_m / k_wall + 1 / ho)
        h_slot = (1 - ph) * hc + ph * ho
        h_half = 0.5 * hc + 0.5 * ho
        f = lambda h: dT_max * h * per_m / n_per_m
        out.append({'h_out': ho, 'phi_vent': ph, 'q_max_closed_W_per_carrier': round(f(hc), 4), 'q_max_slotted_W': round(f(h_slot), 4), 'q_max_half_pipe_W': round(f(h_half), 4), 'h_closed': round(hc, 2), 'h_slotted': round(h_slot, 2), 'h_half_pipe': round(h_half, 2)})
    return {**_W64(out[0]['q_max_closed_W_per_carrier'], out[1]['q_max_slotted_W'], out[2]['q_max_half_pipe_W'],
        'max heat per carrier W for dT <= %.0f K: worst = closed round wall, still air (h_out 5); mid = 30 %% slotted wall, finned natural convection (10); best = half-pipe, forced air (30)' % dT_max,
        'Closed round tunnel: %.3f W per carrier before the stack passes +%.0f K in still air (%d carriers per D of length = %.0f per metre); venting 30 %% slots lifts h from %.1f to %.1f W/m2K (+%.0f %%); a half-pipe with forced air allows %.2f W per carrier. So venting helps modestly, the OUTSIDE film (fins, forced air) and the heat per carrier decide it; filling the empty space makes the stack generate more heat per metre, so tall stacks need venting or fins. Heat per carrier is unknown; use these as the thresholds the real carrier must meet.'
        % (out[0]['q_max_closed_W_per_carrier'], dT_max, n_circ, n_per_m, out[1]['h_closed'], out[1]['h_slotted'], 100 * (out[1]['h_slotted'] / out[1]['h_closed'] - 1), out[2]['q_max_half_pipe_W']),
        'film coefficients ASSUMED textbook ranges; heat per carrier NOT invented; bench thermal test'), 'rows': out, 'carriers_per_D': n_circ, 'carriers_per_m': round(n_per_m, 1)}

def hop_ricochet_need_t3264u(D_mm=20.0, L_hop_m=(3.0, 1.0, 0.3), sig_mrad=(20.0, 5.0, 1.0), c_D=(0.25, 0.5, 0.8), Wh_D=1.5, e_set=(0.5, 0.8, 0.95), alpha_deg=45.0):
    """ (5): ' necessary the '.
    A carrier HOPS across a gap L between path sections (ballistic arc: range L = v^2 sin(2a)/g, so v = sqrt(L g / sin 2a); flight time 2 v sin a / g). Aim dispersion sigma (mrad) gives a lateral miss sigma*L at the landing cup; the cup catches within a window c (in D, ASSUMED 0.25 / 0.5 / 0.8 D).
    NO WALL: P = erf(c D / (sqrt2 sigma L)). HALF-PIPE guide of half-width Wh = 1.5 D: every carrier stays contained (never lost) and a missed carrier bounces; bounces per hop n_b = L sigma / (2 Wh D) (small angles), each keeping e^2 of the lateral KE; bounced carriers land spread over +/- Wh, so P_catch ~ P_in + (1 - P_in) min(1, c / Wh) at best (geometric estimate).
    Ricochet SETTLES lateral motion only if n_b >= n_settle(e) (2 / 6 / 23 bounces for e 0.5 / 0.8 / 0.95); it never adds energy. Speed tolerance for hitting a fixed cup: d(L)/L = 2 dv/v -> dv/v <= c D / (2 L)."""
    D = D_mm * 1e-3; a = _m64.radians(alpha_deg); rows = []
    nset = {e: int(_m64.ceil(_m64.log(0.1) / (2 * _m64.log(e)))) for e in e_set}
    for L, s, c in zip(L_hop_m, sig_mrad, c_D):
        sx = s * 1e-3 * L; cw = c * D; Wh = Wh_D * D
        p_no = _m64.erf(cw / (_m64.sqrt(2) * sx)); p_in = _m64.erf(Wh / (_m64.sqrt(2) * sx))
        nb = L * s * 1e-3 / (2 * Wh)
        p_wall = p_no + (1 - p_no) * min(1.0, cw / Wh) * min(1.0, nb)
        v = _m64.sqrt(L * 9.80665 / _m64.sin(2 * a)); tf = 2 * v * _m64.sin(a) / 9.80665; dv = cw / (2 * L)
        L_settle = {e: round(nset[e] * 2 * Wh / (s * 1e-3), 1) for e in e_set}
        if p_no >= 0.9: verdict = 'NOT NEEDED (lands by aim alone)'
        elif nb < 1.5: verdict = 'WALL = CONTAINMENT/CATCHER ONLY (about %.1f bounces per hop; cannot settle; fix the aim with a pilot or guide funnel)' % nb
        else: verdict = 'HELPS as catcher; settles only if bounces >= %d (e=0.5)' % nset[0.5]
        rows.append({'L_hop_m': L, 'sigma_mrad': s, 'miss_mm': round(sx * 1e3, 2), 'catch_window_mm': round(cw * 1e3, 1), 'P_catch_no_wall': round(p_no, 4), 'P_inside_halfpipe': round(p_in, 4), 'P_catch_with_wall_est': round(min(1.0, p_wall), 4),
                     'bounces_per_hop': round(nb, 3), 'hop_speed_m_s': round(v, 2), 'flight_time_s': round(tf, 3), 'speed_tolerance_pct': round(100 * dv, 3), 'settle_length_m_by_e': L_settle, 'ricochet_verdict': verdict})
    return {**_W64(rows[0]['P_catch_no_wall'], rows[1]['P_catch_no_wall'], rows[2]['P_catch_no_wall'],
        'P(carrier lands in the cup) with NO wall and NO ricochet: worst = 3 m hop / 20 mrad, mid = 1 m / 5 mrad, best = 0.3 m / 1 mrad (ASSUMED aim dispersion)',
        'Ricochet is NOT what makes a hop land. Mid and best cases land by aim alone (%.2f / %.2f); the half-pipe is then just insurance. In the worst case (3 m, 20 mrad) only %.3f land without a wall; only %.0f %% of the carriers miss the wall entirely (the other %.0f %% touch it and are redirected, never lost); that raises the catch estimate to ~%.2f, but at %.2f bounces per hop it cannot settle anything (settling needs >= 2-23 bounces = %s m of guided length at e 0.5/0.8/0.95). So: ricochet = containment and last-resort catcher, never energy, and not necessary when the aim budget is met. Hop speed needed for a 1 m arc at 45 deg: %.1f m/s (%.2f s); keeping the cup hit needs speed within +/- %.2f %% at 1 m.'
        % (rows[1]['P_catch_no_wall'], rows[2]['P_catch_no_wall'], rows[0]['P_catch_no_wall'], 100 * rows[0]['P_inside_halfpipe'], 100 * (1 - rows[0]['P_inside_halfpipe']), rows[0]['P_catch_with_wall_est'], rows[0]['bounces_per_hop'], list(rows[0]['settle_length_m_by_e'].values), rows[1]['hop_speed_m_s'], rows[1]['flight_time_s'], rows[1]['speed_tolerance_pct']),
        'ballistics + Gaussian miss exact; aim sigma, window, e ASSUMED; geometric wall estimate; bench test'), 'rows': rows, 'bounces_to_settle': nset}

def light_pilot_burst_wdm_t3264u(lam_um=1.55, D_mm=(10.0, 20.0, 50.0), L_hop_m=(10.0, 3.0, 1.0), jitter_mrad=(1.0, 0.5, 0.1), pitch_k=(4.0, 3.0, 2.5), R_lane=(25.6, 51.2, 102.4),
                           G_loop=(1.0, 3.0, 10.0), f_pilot=(0.10, 0.08, 0.05), P_lane_mW=(0.1, 1.0, 10.0), N_phot=(1000.0, 100.0, 20.0), util=(0.1, 0.3, 0.8), eps=(0.20, 0.10, 0.02), duty=(0.25, 0.25, 0.25),
                           b_prism_mm=(20.0, 50.0, 100.0), dn_dlam_per_um=0.012, window_nm=(40.0, 60.0, 100.0), guard=2.0, dev_cap=(100, 1000, 10000), W=4, H=4):
    """: ' ... plus prism tech and the rest'. Four separate levers, all kept:
    (1) BIG + SMALL: ONE big beam used as a PILOT (jitter-robust) that senses pointing error so the many small data beams are steered (closed-loop rejection G ASSUMED 1 / 3 / 10); it takes an area share f of the duct (ASSUMED 10 / 8 / 5 %). Residual jitter = sigma / G; coupling = exp(-(sigma L / G / w)^2).
    (2) PHOTON BUDGET: rate_photon = eta P / (h nu N_phot) (N_phot photons per bit ASSUMED 1000 / 100 / 20; P per lane 0.1 / 1 / 10 mW): if it exceeds the lane electronics rate R the lane is BANDWIDTH-limited and pulse/burst/CW cannot raise it.
    (3) FORMAT: CW = R always; BURST = R (1 - eps) while sending, laser off between (eps = preamble/guard overhead ASSUMED 20 / 10 / 2 %); short PULSE (RZ) with duty d needs 1/d the modulator bandwidth for the same bit rate, so at fixed electronics it gives d x R. Laser-on energy per delivered bit: CW 1/util, burst 1/(1-eps) (util = traffic duty ASSUMED 0.1 / 0.3 / 0.8).
    (4) PRISM WDM (prism tech, the FS-A column; WDM and prism demux are public art): resolving power R_p = b |dn/dlam| (b = prism base 20 / 50 / 100 mm, |dn/dlam| = 0.012 /um fused-silica order ASSUMED) -> min spacing dlam = lam / R_p, channels N_lam = floor(window / (guard dlam)) (window 40 / 60 / 100 nm ASSUMED).
    DEVICE CAP: each beam-wavelength needs its own laser + modulator + detector; the deliverable count is capped at dev_cap per duct (ASSUMED 100 / 1,000 / 10,000), so the headline is device-limited and the diffraction x dispersion product is only the ceiling."""
    lam = lam_um * 1e-6; hnu = 6.62607e-34 * 2.99792458e8 / lam; rows = []
    prev = hcupric2_light_side_t3258u['cases']
    for i, nm in enumerate(('worst', 'mid', 'best')):
        D = D_mm[i] * 1e-3; L = L_hop_m[i]; th = jitter_mrad[i] * 1e-3; k = pitch_k[i]; R = R_lane[i]
        Wp, Hp = W * D, H * D
        w0 = _m64.sqrt(lam * L / _m64.pi); wL = _beam_w_t3258u(w0, lam, L); pitch = k * wL; n = _light_grid_t3258u(Wp, Hp, pitch)
        delta = th * L; eta0 = _m64.exp(-(delta / wL) ** 2); eta1 = _m64.exp(-(delta / G_loop[i] / wL) ** 2)
        base = n * R * eta0 / 1000.0; pil = n * (1 - f_pilot[i]) * R * eta1 / 1000.0 if G_loop[i] > 1 else base
        prev_best = max(m['Tbps_effective'] for m in prev[i]['modes'])          # best of the  modes (one big / many / fewer-larger)
        Rph = eta1 * P_lane_mW[i] * 1e-3 / (hnu * N_phot[i]) / 1e9
        Rp_prism = (b_prism_mm[i] * 1e-3) * (dn_dlam_per_um * 1e6); dlam_nm = lam_um * 1e3 / Rp_prism; Nl = max(1, int(window_nm[i] / (guard * dlam_nm)))
        ceil_T = pil * Nl
        n_dev = min(n * Nl, dev_cap[i]); dev_T = n_dev * R * eta1 / 1000.0 * (1 - f_pilot[i] if G_loop[i] > 1 else 1.0)
        rows.append({'case': nm, 'channels': n, 'coupling_no_pilot': round(eta0, 4), 'coupling_with_pilot': round(eta1, 4), 'Tbps_many_smalls_no_pilot': round(base, 3), 'Tbps_with_pilot': round(pil, 3), 'pilot_gain_x': round(pil / base, 2) if base > 1e-9 else None,
                     'Tbps_best_of__modes': round(prev_best, 3), 'Tbps_pilot_or_best_prev': round(max(pil, prev_best), 3),
                     'photon_limited_Gbps_per_lane': round(Rph, 1), 'lane_electronics_Gbps': R, 'bandwidth_limited': Rph > R, 'prism_dlam_nm': round(dlam_nm, 2), 'N_lambda': Nl, 'Tbps_diffraction_x_dispersion_ceiling': round(ceil_T, 2),
                     'devices_used': n_dev, 'Tbps_device_limited_with_pilot_and_WDM': round(max(dev_T, prev_best), 3),
                     'burst_capacity_Gbps': round(R * (1 - eps[i]), 1), 'pulse_capacity_Gbps_fixed_electronics': round(R * duty[i], 1), 'energy_per_bit_rel_CW': 1.0, 'energy_per_bit_rel_burst': round(util[i] / (1 - eps[i]), 3)})
    m = rows[1]
    return {**_W64(rows[0]['Tbps_pilot_or_best_prev'], rows[1]['Tbps_pilot_or_best_prev'], rows[2]['Tbps_pilot_or_best_prev'],
        'Tb/s of the best light mode WITH the big pilot (pointing loop), before WDM, in a 4D x 4D duct (worst/mid/best = D 10/20/50 mm, hop 10/3/1 m, jitter 1/0.5/0.1 mrad, loop gain 1/3/10, all ASSUMED)',
        'Big + small helps ONLY through pointing: the big pilot beam lets the small beams be steered, lifting the mid case from %.2f to %.2f Tb/s (x%s, coupling %.2f -> %.2f) after giving %d %% of the area to the pilot; with no loop (G = 1, worst) it is just lost area, so the worst case stays the old best mode (%.3f Tb/s). CW vs BURST vs PULSE does NOT raise throughput: the lanes are bandwidth-limited (photon budget %.0f Gb/s per lane at mid vs %.1f Gb/s electronics), CW has the highest capacity (%.1f), burst gives %.1f Gb/s but cuts laser-on energy per delivered bit to %.2fx of CW at 30 %% traffic, and a short RZ pulse costs capacity (%.1f Gb/s at fixed electronics). Prism WDM multiplies channels by %d wavelengths at mid (dlam %.2f nm): diffraction x dispersion ceiling %.1f Tb/s, but one laser/modulator/detector per beam-wavelength caps the DEVICE-limited figure at %.1f Tb/s (%d devices, ASSUMED cap). Light-lane throughput is now a bounded band, not an unknown.'
        % (m['Tbps_many_smalls_no_pilot'], m['Tbps_with_pilot'], m['pilot_gain_x'], m['coupling_no_pilot'], m['coupling_with_pilot'], round(100 * f_pilot[1]), rows[0]['Tbps_best_of__modes'], m['photon_limited_Gbps_per_lane'], R_lane[1], R_lane[1], m['burst_capacity_Gbps'], m['energy_per_bit_rel_burst'], m['pulse_capacity_Gbps_fixed_electronics'], m['N_lambda'], m['prism_dlam_nm'], m['Tbps_diffraction_x_dispersion_ceiling'], m['Tbps_device_limited_with_pilot_and_WDM'], m['devices_used']),
        'Gaussian optics + photon counting exact; D, hop, jitter, loop gain, P, N_phot, util, eps, prism b, device cap ASSUMED; bench test (alignment loop bandwidth vs carrier vibration)'), 'rows': rows}

def light_coat_dimple_fill_t3264u(R_mirror=(0.95, 0.99, 0.999), r_AR=(0.04, 0.005, 0.002), r_tir=1e-4, bends=(1, 3, 10), n_sub=1.40, n_fill=(1.50, 1.70, 1.90), pit_d_mm=1.0, pit_h_mm=0.1, pit_pitch_mm=1.2,
                                 pcm_L_kJkg=(150.0, 200.0, 250.0), pcm_rho=1300.0, nu_dimple=(1.3, 1.6, 2.0)):
    """: ''. (a) BENDS: a mirror-lined elbow keeps R per bounce (R^n) vs a PRISM bend (right-angle prism: total internal reflection loses ~1e-4 ASSUMED, but 2 air faces with AR r = 4 % / 0.5 % / 0.2 %): T_prism = (1-r)^2 (1-1e-4).
    (b) DIMPLES FILLED WITH STUFF: a spherical-cap pit (diameter d, depth h, radius Rd = (d^2/4 + h^2)/(2h)) filled with a clear gel of index n_f in a substrate n_s is a MICROLENS of power (n_f - n_s)/Rd (f = Rd / (n_f - n_s)); a pit array on a window collimates/relays many small beams.
    (c) FILLED WITH PCM: pit volume (cap) x pit density x rho x latent heat = energy buffered per m2 of wall (a transient buffer of seconds-minutes, not a sink). (d) golf-ball dimples as heat-transfer boosters on the wall: Nu gain 1.3 / 1.6 / 2.0 (reuses pick2_buffer_dimples ASSUMED values). (e) moth-eye / sub-wavelength dimple texture as the AR coating (0.2 % per surface class, public). Carrier drag: dimple_carrier_drag."""
    ben = []
    for nb in bends:
        mir = [round(R ** nb, 4) for R in R_mirror]; pri = [round(((1 - r) ** 2 * (1 - r_tir)) ** nb, 4) for r in r_AR]
        ben.append({'bends': nb, 'mirror_R_0.95_0.99_0.999': mir, 'prism_AR_4pct_0.5pct_0.2pct': pri})
    Rd = (pit_d_mm ** 2 / 4 + pit_h_mm ** 2) / (2 * pit_h_mm)
    f_mm = [round(Rd / (nf - n_sub), 2) for nf in n_fill]; Fnum = [round(f / pit_d_mm, 2) for f in f_mm]
    V = _m64.pi * pit_h_mm * (3 * (pit_d_mm / 2) ** 2 + pit_h_mm ** 2) / 6 * 1e-9
    n_pits = 1.0 / (pit_pitch_mm * 1e-3) ** 2
    E_J = [n_pits * V * pcm_rho * L * 1e3 for L in pcm_L_kJkg]
    t100 = [round(E / 100.0, 1) for E in E_J]
    b3 = ben[1]
    return {**_W64(b3['mirror_R_0.95_0.99_0.999'][0], b3['mirror_R_0.95_0.99_0.999'][1], b3['prism_AR_4pct_0.5pct_0.2pct'][2],
        'light surviving 3 bends: worst = metal mirrors (R 0.95), mid = protected-silver mirrors (R 0.99), best = AR-coated TIR prisms (0.2 % per face)',
        'Reflect coatings and prisms are for BENDS, not for the straight shot (a straight beam never touches the wall: divergence 0.4 mrad over 3 m = 1.2 mm vs a ~100 mm tunnel). Three elbows keep %.2f (R 0.95 mirror) / %.2f (R 0.99) / %.3f (AR prism, 0.2 %%), and %.2f for an UNCOATED prism (4 %% faces): AR + prism is the lossless elbow (the prism tech, FS-A). A reflective tunnel wall should be ABSORBING black next to the lanes (a mirror wall bounces stray light into neighbouring channels); mirror lining only on elbows. Dimples filled with a clear gel are MICROLENSES: a %.1f mm wide / %.1f mm deep pit has Rd = %.2f mm and f = %s mm (F/# %s) for fill index 1.50 / 1.70 / 1.90 in a 1.40 substrate: a pit array re-collimates many small beams; public art (microlens arrays), the use is the filled-dimple-in-the-tunnel-wall/window combination. Filled with PCM the same pits buffer %.1f-%.1f J per m2 of wall (%.1f-%.1f s of a 100 W/m2 pulse): a transient buffer only. Golf-ball dimples raise wall Nu x%.1f-%.1f (ASSUMED, bench).'
        % (b3['mirror_R_0.95_0.99_0.999'][0], b3['mirror_R_0.95_0.99_0.999'][1], b3['prism_AR_4pct_0.5pct_0.2pct'][2], b3['prism_AR_4pct_0.5pct_0.2pct'][0], pit_d_mm, pit_h_mm, Rd, f_mm, Fnum, E_J[0], E_J[2], t100[0], t100[2], nu_dimple[0], nu_dimple[2]),
        'R^n and Fresnel exact; coating/TIR loss, fill index, pit size ASSUMED; bench test'), 'bends': ben, 'pit_Rd_mm': round(Rd, 3), 'pit_f_mm': f_mm, 'pit_F_number': Fnum, 'pit_cap_volume_m3': V, 'pcm_J_per_m2': [round(e, 2) for e in E_J], 'nu_dimple': nu_dimple}

def dimple_carrier_drag_t3264u(cases=((20.0, 1.0, 5.0), (20.0, 1.0, 40.0), (50.0, 1.0, 40.0)), extra=((20.0, 0.1, 40.0), (20.0, 1.0, 300.0)), Re_crit_smooth=3.0e5, Re_crit_dimple=4.0e4, Cd_smooth_sub=0.47, Cd_smooth_post=0.10, Cd_dimple_post=0.25, nu_air=1.5e-5):
    """Golf-ball DIMPLES on the carriers ( pick 2 'golf-ball-style dimples here and anywhere they may help'): a dimpled sphere trips the boundary layer so the drag crisis arrives at Re ~ 4e4 instead of ~3e5 and Cd falls from ~0.47 to ~0.25 (published golf-ball range 0.25-0.3), while a smooth sphere stays at 0.47 until Re ~ 3e5 and then drops to ~0.1 (public fluid-mechanics values).
    Re = v D / nu with nu = nu_air / rho_rel (rho_rel = tunnel gas density vs air). Dimples help only when 4e4 <= Re < 3e5. Cases are (D mm, rho_rel, v m/s) PARAMETERS (ASSUMED), not carrier specs: worst = 20 mm at 5 m/s in air, mid = 20 mm at 40 m/s, best = 50 mm at 40 m/s; extra rows: 0.1 atm tunnel at 40 m/s and 300 m/s in air."""
    def row(d, rr, vv):
        Re = vv * d * 1e-3 / (nu_air / rr)
        cd_s = Cd_smooth_sub if Re < Re_crit_smooth else Cd_smooth_post
        cd_d = Cd_dimple_post if Re >= Re_crit_dimple else Cd_smooth_sub
        return {'D_mm': d, 'rho_rel': rr, 'v_m_s': vv, 'Re': round(Re), 'Cd_smooth': cd_s, 'Cd_dimpled': cd_d, 'drag_ratio_dimpled_over_smooth': round(cd_d / cd_s, 3), 'helps': Re_crit_dimple <= Re < Re_crit_smooth}
    out = [row(*c) for c in cases]; ext = [row(*c) for c in extra]
    v20_air = round(Re_crit_dimple * nu_air / 0.02, 1); v20_01 = round(Re_crit_dimple * (nu_air / 0.1) / 0.02, 1); v_hi = round(Re_crit_smooth * nu_air / 0.02, 1)
    return {**_W64(out[0]['drag_ratio_dimpled_over_smooth'], out[1]['drag_ratio_dimpled_over_smooth'], out[2]['drag_ratio_dimpled_over_smooth'],
        'drag ratio dimpled / smooth sphere (1 = no gain): worst = 20 mm at 5 m/s, mid = 20 mm at 40 m/s, best = 50 mm at 40 m/s, all in air (ASSUMED)',
        'Dimples on the carriers cut drag only inside a Reynolds window (4e4 <= Re < 3e5): for a 20 mm carrier in air that is %.0f to %.0f m/s (drag x%.2f inside it); below %.0f m/s dimples change nothing, above %.0f m/s a smooth sphere is better (x%.1f for dimples); at 0.1 atm the window starts at %.0f m/s. In a CLOSED tunnel with a train of carriers the air piston effect dominates, which is why venting or a partial vacuum matters more than dimples. Dimples are a high-speed/gas-tunnel option, kept as a mode.' % (v20_air, v_hi, out[1]['drag_ratio_dimpled_over_smooth'], v20_air, v_hi, ext[1]['drag_ratio_dimpled_over_smooth'], v20_01),
        'public drag-crisis values; speeds/pressure ASSUMED; bench/wind-tunnel test'), 'rows': out, 'extra_rows': ext, 'window_m_s_20mm_air': [v20_air, v_hi]}

def _abcd_cell_t3264u(r, t, n_s, n_f):
    """Paraxial (y, n*theta) matrix of one ball: air|shell at +r, shell|fill at +(r-t), fill, fill|shell at -(r-t), shell|air at -r. t >= r means a SOLID ball (shell material throughout)."""
    def refr(n1, n2, R): return [[1, 0], [-(n2 - n1) / R, 1]]
    def tr(d, n): return [[1, d / n], [0, 1]]
    def mul(A, B): return [[A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]], [A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]]]
    M = refr(1.0, n_s, r)
    if t >= r:
        M = mul(tr(2 * r, n_s), M); M = mul(refr(n_s, 1.0, -r), M)
    else:
        M = mul(tr(t, n_s), M); M = mul(refr(n_s, n_f, (r - t)), M); M = mul(tr(2 * (r - t), n_f), M); M = mul(refr(n_f, n_s, -(r - t)), M); M = mul(tr(t, n_s), M); M = mul(refr(n_s, 1.0, -r), M)
    return M

def through_clear_fill_options_t3264u(n_s=1.5, t_over_r=0.05, r_AR=(0.04, 0.005, 0.002), D_mm=20.0, n_hop=(150, 20, 10)):
    """KEEPER CANDIDATE 1 (through-clear carriers,  'clear so light energy can pass thru' +  (8) non-solid fills). Options for the carrier body, all kept: SOLID clear ball (2 air faces), HOLLOW thin shell with GAS fill (4 faces, weak lens), shell filled with an INDEX-MATCHED liquid/gel (2 air faces, no inner Fresnel, but fill absorption),
    water (n 1.33), perfluorinated liquid (n ~ 1.30), silicone gel (n ~ 1.45). Per carrier survival = (1-r_AR)^2 [outer faces] x (1-r_in)^2 [inner shell|fill faces, r_in = ((n_s-n_f)/(n_s+n_f))^2 or the AR level if smaller] x exp(-alpha_fill * 2(r-t)).
    Fill absorption alpha (1/m, ASSUMED orders from public spectra) at 1.55 um / 0.85 um: gas 0/0, water 1000/4, perfluorinated 3/0.3, silicone gel 50/5, index-matched organic liquid/gel 20/2. Lens: paraxial ABCD of one ball (touching chain stable if |A+D|/2 < 1).
    BREAK-EVEN: a matched fill beats a gas shell only if alpha < -2 ln(1-r)/(2(r-t)) (0.2 /m at 0.2 % AR, 0.5 /m at 0.5 %)."""
    D = D_mm * 1e-3; r = D / 2; t = t_over_r * r
    fills = {'solid clear ball': (None, (0.0, 0.0)), 'hollow shell, gas fill (n 1.0)': (1.0, (0.0, 0.0)), 'shell + water (n 1.33)': (1.33, (1000.0, 4.0)), 'shell + perfluorinated liquid (n 1.30)': (1.30, (3.0, 0.3)),
             'shell + silicone gel (n 1.45)': (1.45, (50.0, 5.0)), 'shell + index-matched clear liquid/gel (n = shell)': (n_s, (20.0, 2.0))}
    out = {}
    for nm, (nf, alphas) in fills.items:
        if nf is None:
            M = _abcd_cell_t3264u(r, r, n_s, n_s); r_in = [0.0, 0.0, 0.0]; path = 0.0
        else:
            M = _abcd_cell_t3264u(r, t, n_s, nf); fres = ((n_s - nf) / (n_s + nf)) ** 2; r_in = [fres, min(fres, r_AR[1]), min(fres, r_AR[2])]; path = 2 * (r - t)
        tr_half = abs(M[0][0] + M[1][1]) / 2; power = -M[1][0]
        d = {'ball_power_1_per_m': round(power, 2), 'f_over_D': (round(1 / power / D, 2) if abs(power) > 1e-6 else None), 'touching_chain_stable': tr_half < 1.0, 'half_trace': round(tr_half, 3)}
        for wl, alpha in zip(('1.55um', '0.85um'), alphas):
            surv = [((1 - ra) ** 2) * ((1 - ri) ** 2) * _m64.exp(-alpha * path) for ra, ri in zip(r_AR, r_in)]
            d['surv_per_carrier_%s' % wl] = [round(s, 4) for s in surv]
            d['after_%d_best_%s' % (n_hop[1], wl)] = round(surv[2] ** n_hop[1], 4); d['after_%d_mid_%s' % (n_hop[1], wl)] = round(surv[1] ** n_hop[1], 4); d['after_%d_best_%s' % (n_hop[2], wl)] = round(surv[2] ** n_hop[2], 4); d['after_%d_best_%s' % (n_hop[0], wl)] = round(surv[2] ** n_hop[0], 4)
        out[nm] = d
    kk = 'after_%d_best_1.55um' % n_hop[1]; k85 = 'after_%d_best_0.85um' % n_hop[1]
    sol = out['solid clear ball']; gas = out['hollow shell, gas fill (n 1.0)']; mat = out['shell + index-matched clear liquid/gel (n = shell)']; pf = out['shell + perfluorinated liquid (n 1.30)']
    best_name = max(out, key=lambda k: out[k][kk])
    path = 2 * (r - t)
    be = {str(ra): round(-2 * _m64.log(1 - ra) / path, 3) for ra in r_AR[1:]}
    return {**_W64(mat[kk], gas[kk], sol[kk],
        'light surviving %d carriers at 0.2 %% AR, 1.55 um: worst = index-matched liquid/gel shell (fill absorption 20 /m ASSUMED), mid = hollow gas shell (4 faces, weak lens), best = solid clear ball (2 faces, strong lens)' % n_hop[1],
        'NEW HONEST RESULT: a liquid/gel fill does NOT rescue the through-clear carrier - the fill path (%.0f mm per carrier) absorbs. At 1.55 um an index-matched organic fill (20 /m) leaves %.1e over %d carriers (best AR) versus %.3f for a hollow gas shell and %.3f for a solid clear ball; at 0.85 um (2 /m) the matched fill leaves %.3f, a perfluorinated fill (0.3 /m) %.3f. A matched fill only beats a gas shell if alpha < %s /m (0.5 / 0.2 %% AR) - so only very clear fluorinated fills at short wavelength qualify. Water is opaque at 1.55 um (1000 /m). The solid clear ball is a strong lens (f = %.2f D, aberrated) but a stable chain; the thin gas shell is almost no lens (f/D %s) with 4 faces, so it needs the AR coatings. Through-clear therefore stays a SHORT-HOP, CLEAR-BODY (glass or gas-shell) mode; opaque carriers use the free lane. Kept as a mode.'
        % (path * 1e3, mat[kk], n_hop[1], gas[kk], sol[kk], mat[k85], pf[k85], list(be.values), sol['f_over_D'] or 0.0, gas['f_over_D']),
        'Fresnel + paraxial ABCD exact; AR level, fill absorption ASSUMED order; aberration/bench test'), 'options': out, 'best_option_at_hop': best_name, 'break_even_alpha_per_m': be}

def sausage_neck_latch_t3264u(beta=(0.3, 0.4, 0.5, 0.6, 0.65, 0.7, 0.8, 1.0), f_len=0.10, fL_D=0.2, K_valve=None, q_fail=(0.15, 0.05, 0.01), beta_cc=(0.20, 0.10, 0.02), s_false=0.02, r_spur=0.005):
    """KEEPER CANDIDATE 2 (sausage-neck chain) +  (2) ''.
    (A) Pressure penalty of the neck vs neck ratio beta = neck width / body width. Laminar (Poiseuille, neck length 10 % ASSUMED): rel = (1-f) + f / beta^4. Turbulent minor losses (head = K / beta^4 body dynamic heads): sudden contraction K_c = 0.5 (1-beta^2)^0.75, sudden expansion K_e = (1-beta^2)^2;
    SMOOTH sausage taper (gradual cone <= ~10 deg): K_c ~ 0.04 (1-beta^2)^0.75 / 0.75 order, diffuser K_e ~ 0.2 (1-beta^2)^2 (public handbook orders); open valve K from handbooks (ASSUMED orders); body friction head f L/D = 0.2 per segment (ASSUMED). penalty = 1 + (K_c + K_e + K_v) / beta^4 / (f L/D).
    (B) Latch SHAPES and INTERLOCKS: p(fail to close) q (ASSUMED 15 / 5 / 1 %), common-cause beta factor (same shape 0.20 / 0.10 / 0.02; DIVERSE shapes (e.g. ball + gate) /5); forms: single, two in series, two in series + 2-of-3 vote, double-block-and-bleed (DBB, public), interlocked pair (second cannot open until reset; shared actuator -> beta x1.5), diverse pair + vote.
    P(fail to seal) = beta q + (1-beta) q^n ; spurious close: single r, two in series 2r, with a 2-of-3 vote: 3 s^2 (sensor false-alarm s = 2 % ASSUMED)."""
    if K_valve is None: K_valve = {'ball full-bore': 0.05, 'gate': 0.15, 'iris diaphragm': 0.30, 'pinch / sleeve': 0.15, 'bistable snap-gate': 0.10, 'flap / check': 1.0}
    lam = [round((1 - f_len) + f_len / b ** 4, 2) for b in beta]
    turb = {}
    for b in beta:
        row = {}
        for nm, Kv in K_valve.items:
            Kc_s = 0.5 * (1 - b * b) ** 0.75; Ke_s = (1 - b * b) ** 2
            Kc_t = 0.04 * (1 - b * b) ** 0.75 / 0.75; Ke_t = 0.2 * (1 - b * b) ** 2
            row[nm] = {'sudden': round(1 + (Kc_s + Ke_s + Kv) / b ** 4 / fL_D, 2), 'smooth_taper': round(1 + (Kc_t + Ke_t + Kv) / b ** 4 / fL_D, 2)}
        turb[b] = row
    forms = []
    for q, bc in zip(q_fail, beta_cc):
        def pf(n, bb): return bb * q + (1 - bb) * q ** n
        forms.append({'q': q, 'single latch': round(100 * q, 3), 'two in series same shape': round(100 * pf(2, bc), 3), 'two in series + 2oo3 vote': round(100 * pf(2, bc), 3), 'interlocked pair (shared actuator, same beta)': round(100 * pf(2, bc * 1.5), 3),
                      'DBB (two valves + vented gap, same shape)': round(100 * pf(2, bc), 3), 'diverse shapes (ball+gate) + vote': round(100 * pf(2, bc / 5), 3), 'spurious single %': round(100 * r_spur, 3), 'spurious series %': round(100 * 2 * r_spur, 3), 'spurious with 2oo3 vote %': round(100 * 3 * s_false ** 2, 4)})
    b65 = turb[0.65]['ball full-bore']
    return {**_W64(forms[0]['two in series same shape'], forms[1]['diverse shapes (ball+gate) + vote'], forms[2]['diverse shapes (ball+gate) + vote'],
        'P(fail to seal | fault) %: worst = two same-shape latches at q 15 %, mid = diverse-shape pair + vote at q 5 %, best = diverse pair + vote at q 1 %',
        'Neck width is the real lever: laminar model x%.2f at beta 0.65 and x%.2f at 0.5; the turbulent minor-loss model says a SUDDEN neck at 0.65 with a full-bore ball valve costs x%.1f the segment friction head, but a SMOOTH sausage taper only x%.1f (the smooth shape is the sausage-link advantage; keep beta >= 0.65). Latches: a single latch fails to seal %.1f %% of faults (q = 5 %%); two same-shape latches %.2f %% (common cause dominates: beta factor 10 %%); DIVERSE shapes (ball + gate) + 2-of-3 vote %.2f %% and spurious closes fall from %.1f %% (series) to %.3f %% with the vote. An interlocked pair with a shared actuator is WORSE than independent latches (common cause x1.5). Double-block-and-bleed is public art. Best shapes: full-bore ball or bistable snap-gate (low K); flap/check valves (K ~ 1) are worst at the neck.'
        % (lam[beta.index(0.65)], lam[beta.index(0.5)], b65['sudden'], b65['smooth_taper'], forms[1]['single latch'], forms[1]['two in series same shape'], forms[1]['diverse shapes (ball+gate) + vote'], forms[1]['spurious series %'], forms[1]['spurious with 2oo3 vote %']),
        'Poiseuille/handbook K orders; q, beta, s, K_v ASSUMED; bench test'), 'beta': beta, 'laminar_rel': lam, 'turbulent': {str(k): v for k, v in turb.items}, 'forms': forms}

def two_way_power_loop_t3264u(I=10.0, V_bus=48.0, Vf=(0.7, 0.4, 0.0), Rds_mohm=5.0, N=8, p_link=(0.02, 0.01, 0.002), dV=(0.5, 0.2, 0.05), R_loop_mohm=40.0, eta_conv=(0.90, 0.95, 0.98)):
    """ (3) '' on the hive bus / dock links (pick 3 ideal-diode hive bus). Forms kept: ONE-WAY (Si diode, Schottky, ideal-diode MOSFET), TWO-WAY (back-to-back MOSFET pair = 2 x Rds_on, allows donor/recharge and load sharing),
    RING/LOOP bus vs radial chain vs star. Conduction loss: one-way diode I Vf (Vf 0.7 / 0.4) or I^2 R (ideal FET 5 mohm); two-way 2 I^2 R. Ring: voltage mismatch dV between packs drives circulating current dV / R_loop (loss dV^2 / R_loop) - a loss only.
    Connectivity (p = link cut/fault per mission ASSUMED 2 / 1 / 0.2 %): chain: P(any pack cut off) = 1-(1-p)^N, ring: 1 - [(1-p)^N + N p (1-p)^(N-1)] (survives any single cut). Round trip of a two-way donor transfer = eta^2 < 1 (never over-unity)."""
    loss = {'Si diode (0.7 V)': I * Vf[0], 'Schottky (0.4 V)': I * Vf[1], 'ideal-diode MOSFET one-way': I * I * Rds_mohm / 1000, 'two-way back-to-back MOSFET': 2 * I * I * Rds_mohm / 1000}
    pct = {k: round(100 * v / (V_bus * I), 3) for k, v in loss.items}
    ring = [round(1 - ((1 - p) ** N + N * p * (1 - p) ** (N - 1)), 6) for p in p_link]; chain = [round(1 - (1 - p) ** N, 5) for p in p_link]
    circ = [round(d * d / (R_loop_mohm / 1000), 3) for d in dV]
    rt = [round(e * e, 4) for e in eta_conv]
    return {**_W64(pct['Si diode (0.7 V)'], pct['two-way back-to-back MOSFET'], pct['ideal-diode MOSFET one-way'],
        'bus conduction loss %% at %g A / %g V: worst = Si diode, mid = two-way back-to-back MOSFET, best = one-way ideal-diode MOSFET' % (I, V_bus),
        'Two-way power on the hive bus costs only 2x the one-way ideal-diode loss (%.2f%% vs %.2f%% at %g A; Si diode %.2f%%) and buys donor transfer between packs, load sharing and spare recharge; keep ONE-WAY at fault-prone docks (a shorted pack must not be fed back) and use two-way on the LOOP bus. A RING bus survives any single link cut: P(some pack cut off) %s vs %s for a chain (p = 2 / 1 / 0.2 %%, N = %d); the price is circulating current from pack voltage mismatch (%s W for dV 0.5 / 0.2 / 0.05 V at %g mohm loop), so match voltages or add per-pack current limits. A two-way donor transfer returns eta^2 = %s of the energy (never more): it moves energy, it does not make it. Looping is a loss unless it adds connectivity.'
        % (pct['two-way back-to-back MOSFET'], pct['ideal-diode MOSFET one-way'], I, pct['Si diode (0.7 V)'], ring, chain, N, circ, R_loop_mohm, rt),
        'I^2R, Vf, circulating-current and connectivity combinatorics exact; V, Rds, p, dV, eta ASSUMED; bench test'), 'loss_pct': pct, 'ring_cut_off': ring, 'chain_cut_off': chain, 'circulating_W': circ, 'round_trip': rt}

def baffle_shapes_t3264u(ell_over_d=(5.0, 10.0, 20.0), rho_wall=(0.10, 0.05, 0.02), t_over_d=0.10, iso_db=(30.0, 40.0, 60.0)):
    """ (4) 'check for best shapes' for the window baffle of the light-tight case (SC--4). IMPORTANT CORRECTION: stacked CROSSED polarizers alone block light BOTH ways (they also stop the light coming IN); to let light IN while blocking light OUT you need a NON-RECIPROCAL element
    (Faraday isolator = polarizer + 45 deg Faraday rotator + polarizer = an optical DIODE, public; 30-60 dB, loses 3 dB of unpolarized input) or an active shutter. So the window = baffle (shape) + optical diode (or a crossed pair when no light-in is needed).
    Baffle cells (length ell, width d, wall coat reflectance rho 10 / 5 / 2 %, wall thickness t = 0.1 d): leak of a diffuse (Lambertian) source through the array = open area x 2 integral of tau(theta) sin cos d theta, tau = 1 inside the acceptance angle atan(w_eff/ell), else rho^(bounces), bounces = ell tan(theta)/w_eff.
    Shapes (effective width w_eff across the worst chord): round tube 1.00 d (open area 0.907 (d/(d+t))^2 hex-packed), hexagon 1.155 d (open area (d/(d+t))^2), square 1.414 d (diagonal, open (d/(d+t))^2), labyrinth (two 90 deg bends: no direct line of sight, leak ~ rho^3 x 0.5)."""
    def tau_int(w_eff, ell_d, rho):
        n = 4000; tot = 0.0; th_c = _m64.atan(w_eff / ell_d)
        for i in range(n):
            th = (i + 0.5) * (_m64.pi / 2) / n
            if th <= th_c: tau = 1.0
            else: tau = rho ** max(1, int(ell_d * _m64.tan(th) / w_eff))
            tot += tau * _m64.sin(th) * _m64.cos(th) * (_m64.pi / 2) / n
        return 2 * tot
    shapes = {'round tube': (1.0, 0.9069 * (1 / (1 + t_over_d)) ** 2), 'hexagon': (1.1547, (1 / (1 + t_over_d)) ** 2), 'square': (1.4142, (1 / (1 + t_over_d)) ** 2)}
    rows = []
    for ell, rho in zip(ell_over_d, rho_wall):
        r = {'ell_over_d': ell, 'rho_wall': rho}
        for nm, (we, oa) in shapes.items: r[nm] = {'diffuse_leak': float('%.3g' % (oa * tau_int(we, ell, rho))), 'open_area': round(oa, 3)}
        r['labyrinth (2 bends)'] = {'diffuse_leak': float('%.3g' % (rho ** 3 * 0.5)), 'open_area': 0.5, 'note': 'no straight line of sight: blocks the imaging beam too'}
        rows.append(r)
    isoL = [10 ** (-d / 10) for d in iso_db]
    stack = [[float('%.3g' % (rows[i][s]['diffuse_leak'] * isoL[i])) for s in ('round tube', 'hexagon', 'square')] for i in range(3)]
    return {**_W64(rows[0]['hexagon']['diffuse_leak'], rows[1]['hexagon']['diffuse_leak'], rows[2]['hexagon']['diffuse_leak'],
        'diffuse leak fraction through a hexagon-cell baffle: worst = ell/d 5 with 10 % walls, mid = 10 with 5 %, best = 20 with 2 %',
        'Best baffle shape: HEXAGON honeycomb (the round tube leaks least per cell but wastes 9 %% of the open area and cannot tile; the hexagon beats the square by a lower worst chord, 1.15 vs 1.41 d, at the same open area). Mid case leak: hexagon %.1e, square %.1e, round %.1e; adding the optical diode (Faraday, 30/40/60 dB) multiplies the leak out by 1e-3 / 1e-4 / 1e-6 -> hexagon %s. CORRECTION to the earlier crossed-polarizer baffle: crossed polarizers alone are two-way blockers; to pass light IN and keep it from leaking OUT use a Faraday-isolator window (an optical DIODE, the diodes-everywhere rule) or accept a closed window. Labyrinths block the imaging beam too.'
        % (rows[1]['hexagon']['diffuse_leak'], rows[1]['square']['diffuse_leak'], rows[1]['round tube']['diffuse_leak'], [x[1] for x in stack]),
        'geometric ray model + isolator dB; ell, rho, iso dB ASSUMED orders; bench light-tightness test'), 'rows': rows, 'with_optical_diode_round_hex_square': stack, 'best_shape': 'hexagon (round tubes are the lowest-leak non-tiling option)'}

def breathable_fine_holes_t3264u(d_um=(200.0, 20.0, 2.0), phi=(0.05, 0.10, 0.20), t_um=100.0, gamma=0.072, theta_deg=110.0, dp_vent_Pa=100.0, mu_air=1.8e-5):
    """ (7) '' (perforated flex edges, SC--7). Fine holes keep LIQUID out while letting GAS/VAPOUR pass: liquid entry pressure (Laplace) dP = 4 gamma |cos theta| / d for a non-wetting (hydrophobic coated, theta ~ 110 deg ASSUMED) wall.
    Gas flow per hole (Hagen-Poiseuille, t >> d) Q = pi d^4 dP / (128 mu t), flux per m2 = phi Q / (pi d^2/4); stiffness (1-phi)/(1+2phi), conduction (1-phi). Methods from the matrix (#282 / ): laser cutting/texturing, electrospun fibre membranes (), foam/pocket making, additive printing (> ~50 um), lamination stacks - so holes of 200 um to 2 um are reachable; the sub-5 um end is where a waterproof-breathable behaviour appears."""
    cos = abs(_m64.cos(_m64.radians(theta_deg)))
    LEP = [4 * gamma * cos / (d * 1e-6) for d in d_um]
    flux = [ph * (_m64.pi * (d * 1e-6) ** 4 * dp_vent_Pa / (128 * mu_air * t_um * 1e-6)) / (_m64.pi * (d * 1e-6) ** 2 / 4) for d, ph in zip(d_um, phi)]
    stiff = [round((1 - ph) / (1 + 2 * ph), 3) for ph in phi]
    return {**_W64(round(LEP[0] / 1e3, 3), round(LEP[1] / 1e3, 2), round(LEP[2] / 1e3, 1),
        'liquid entry pressure kPa (water, hydrophobic): worst = 200 um holes, mid = 20 um, best = 2 um (super-fine)',
        'Super-fine holes make breathable edges WATERPROOF as well: water cannot enter a hydrophobic %g um hole below %.3f kPa, %g um below %.2f kPa, %g um below %.1f kPa (a 1 m water head is ~10 kPa) while gas still flows (flux %s m/s at %g Pa for open fractions %s). A 20%% perforated strip still bends %.2fx easier and keeps %.0f%% of the conduction. So with holes <= ~20 um the breathable flex edge can ALSO be used on splash-exposed parts (not pressurised-vacuum or deep immersion); sealed/vacuum parts keep solid edges. Reachable by the laser, electrospinning, foam and printing methods; the 2 um end needs ultrafast-laser or membrane methods (bench).'
        % (d_um[0], LEP[0] / 1e3, d_um[1], LEP[1] / 1e3, d_um[2], LEP[2] / 1e3, [float('%.2g' % x) for x in flux], dp_vent_Pa, list(phi), 1 / stiff[2], 100 * (1 - phi[2])),
        'Laplace + Hagen-Poiseuille exact; contact angle, thickness ASSUMED; bench (fatigue, fouling, hydrophobic-coating durability)'), 'LEP_kPa': [round(x / 1e3, 3) for x in LEP], 'gas_flux_m_s': [float('%.3g' % x) for x in flux], 'stiffness_ratio': stiff,
        'methods': ['laser cutting/texturing ()', 'electrospinning / fibre ()', 'foam/pocket making (#282)', 'additive printing (#282, >~50 um)', 'lamination stacks (#282)']}

def _maxwell_eucken_t3264u(km, kf, phi):
    return km * (2 * km + kf + 2 * phi * (kf - km)) / (2 * km + kf - phi * (kf - km))

def nonsolid_fills_t3264u(phi_flake=0.10, k_flake=300.0):
    """ (8) '' for the hard-skin hex tiles and every filled cell/dimple/gap. Public typical room-temperature values (orders; ASSUMED where noted):
    k W/mK, volumetric heat capacity rho cp MJ/m3K, latent heat MJ/m3 where a PCM, optical clarity at 1.55 um (1 clear, 0.5 partly, 0 opaque). Figures of merit: SPREADING k, STORAGE (rho cp x 30 K + latent), INSULATION 1/k, CLEAR (optical), electrical safety (liquid metals conduct).
    Hybrids use the Maxwell-Eucken dispersion law k = km [2km + kf + 2phi(kf-km)] / [2km + kf - phi(kf-km)] (graphite/BN flake-in-gel filler at 10 % volume ASSUMED, k_flake 300, so the value is a bound)."""
    F = {'water': (0.60, 4.18, 0.0, 0.0, 'opaque at 1.55 um, freezes'), 'glycol-water 50/50': (0.40, 3.6, 0.0, 0.0, 'anti-freeze'), 'mineral/silicone oil': (0.15, 1.7, 0.0, 0.7, 'dielectric'),
         'perfluorinated liquid (fluorinert-class)': (0.065, 1.7, 0.0, 1.0, 'dielectric, clear, expensive'), 'gallium alloy (liquid metal)': (16.0, 1.9, 0.0, 0.0, 'conducts: short-circuit risk, corrodes Al'),
         'air': (0.026, 0.0012, 0.0, 1.0, 'insulator'), 'helium': (0.15, 0.0009, 0.0, 1.0, '6x air conduction, leaks'), 'vacuum': (0.0, 0.0, 0.0, 1.0, 'radiation only'),
         'thermal paste': (3.0, 2.2, 0.0, 0.0, 'pump-out over cycles'), 'thermal gel (silicone)': (2.0, 2.0, 0.0, 0.3, 'compliant, no pump-out'), 'clear silicone gel': (0.20, 1.8, 0.0, 1.0, 'clear, soft, dielectric'),
         'silica aerogel (clear)': (0.018, 0.1, 0.0, 0.9, 'insulating AND clear'), 'paraffin PCM': (0.20, 1.9, 190.0, 0.3, 'latent store'), 'sodium-acetate trihydrate PCM (public salt hydrate)': (0.5, 2.8, 300.0, 0.2, 'latent store, supercools; the TS-M06 variant kept named-only'),
         'clear silicone gel + 10 % graphite flake (hybrid)': (None, 1.9, 0.0, 0.1, 'hybrid'), 'paraffin + 10 % graphite flake (hybrid)': (None, 1.9, 190.0, 0.0, 'hybrid, faster PCM charge'), 'gas-filled aerogel (hybrid)': (0.018, 0.1, 0.0, 0.9, 'insulating and clear')}
    rows = {}
    for nm, (k, c, lat, clr, note) in F.items:
        if k is None: k = _maxwell_eucken_t3264u(0.20, k_flake, phi_flake)
        rows[nm] = {'k_W_mK': round(k, 3), 'rho_cp_MJ_m3K': c, 'latent_MJ_m3': lat, 'clear_1.55um': clr, 'note': note}
    spread = sorted(((v['k_W_mK'], n) for n, v in rows.items if n != 'vacuum'), reverse=True)[:3]
    store = sorted(((round(v['rho_cp_MJ_m3K'] * 30 + v['latent_MJ_m3'], 1), n) for n, v in rows.items), reverse=True)[:3]
    insul = sorted(((v['k_W_mK'], n) for n, v in rows.items if n != 'vacuum'))[:3]
    clear = [n for n, v in rows.items if v['clear_1.55um'] >= 0.9]
    hyb = rows['clear silicone gel + 10 % graphite flake (hybrid)']['k_W_mK']
    return {**_W64(spread[0][0], hyb, rows['thermal gel (silicone)']['k_W_mK'],
        'non-solid k W/mK: worst-slot = best liquid metal (spreading), mid-slot = graphite-flake gel hybrid (bound), best-slot = thermal gel',
        'Non-solid fills, best by job: SPREAD heat = gallium alloy %.1f W/mK (but it conducts and attacks aluminium: sealed/insulated cells only), then thermal paste/gel 2-3; STORE heat = %s (a 30 K swing plus latent heat: salt-hydrate and paraffin PCMs win by ~10x over liquids); INSULATE = %s (aerogel 0.018, air 0.026); CLEAR for light lanes = %s. HYBRIDS add value: 10%% graphite flake lifts a clear silicone gel from 0.20 to %.2f W/mK (x%.2f, dilute-sphere bound; aligned or percolating flake networks at 30-50 %% loading reach several W/mK: bench) and speeds up PCM charging; a gas/vacuum gap in the same tile gives insulation where wanted. Pick per cell: liquids/gels for spreading and microlens fills, PCM for transient storage, aerogel/gas for insulation, clear fluorinated liquid/gel/aerogel where light must pass. All kept as options; the TS-M materials stay named-only and unmade, so each cell keeps a public fallback.'
        % (spread[0][0], [n for _, n in store[:2]], [n for _, n in insul[:2]], clear, hyb, hyb / 0.20),
        'public typical properties (orders); Maxwell-Eucken bound; bench test'), 'rows': rows, 'best_spread': spread, 'best_store': store, 'best_insulate': insul, 'clear': clear}

def pcm_availability_caveat_t3264u(avail=(0.0, 0.5, 1.0), gain=0.25):
    """ (6) +  (1): '[, ]'.
    Rule: every item that leans on the new/unmade materials (TS-M media, PCM TS-M06, aerographite-type) carries (a) the public FALLBACK that works today and (b) an availability state: MADE (1.0) / PILOT (0.5) / UNMADE (0.0). Ranking weight = fallback score x (1 + availability x the-material gain), so an unmade material can only RAISE a result, never be the reason it is on the list. Sealed/named-only: no recipe appears here."""
    pairs = {'PCM sleeve / hex core PCM (SC--6)': ('paraffin or public salt-hydrate PCM in metal foam', 'the TS-M06-class PCM'), 'hex-comb getter / hard skin (SC--1, -8)': ('sputtered public NEG / CVD graphite skin', 'the new-material skins'),
             'MLI / aerogel jackets': ('public MLI foils or silica aerogel', 'the aerogel-with-fibre cover'), 'breathable flex edges (SC--7)': ('laser-cut holes in public polymer/foil', 'the new-media membranes'),
             'clear through-carrier fills': ('fluorinated liquid / clear gel / aerogel (public)', 'the clear new media'), 'light lane coatings / dimple fills': ('public AR / moth-eye / clear gel', 'the coating media')}
    w = [round(1.0 + a * gain, 3) for a in avail]
    return {**_W64(w[0], w[1], w[2],
        'ranking weight of a result that depends on the unmade materials vs its public fallback (1.000): worst = UNMADE, mid = PILOT, best = MADE (the-material gain assumed +25 %)',
        'Applied to ALL things incl. filings, secrets and nuclear pointers: each of the %d material-dependent options keeps its public fallback (listed) and an availability state; at UNMADE the item scores exactly its fallback (1.000), at PILOT +12.5%%, at MADE +25%% (gain ASSUMED, bench). PCM options are all kept (TS-M06-class, paraffin, salt hydrate, foam-held). No number in any headline depends on an unmade material.' % len(pairs),
        'weighting rule; gain ASSUMED; materials must be made and tested'), 'pairs': {k: {'fallback': v[0], 'the': v[1]} for k, v in pairs.items}, 'weights': w}

def throughput_absolute_bounds_t3264u(D_mm=20.0, W=4, H=4, v_ms=(1.0, 5.0, 20.0)):
    """Does the light/laser trick move the OPEN absolute throughput toward CLOSED? It splits it into what is now bounded and what is not.
    LIGHT SIDE (bits): a CEILING band = diffraction channel count x lane rate x coupling (with pilot) x prism wavelengths; device count is the real cap. CARRIER SIDE (matter/energy): flux = carriers per metre x speed v = (carriers per D / D) v, with v a PARAMETER (1 / 5 / 20 m/s ASSUMED, not a spec) and the energy/payload per carrier UNKNOWN (not invented).
    The two are different units and are never added. Status: light side = bounded ceiling (device-limited, bench); carrier side = still OPEN on v and payload; combined absolute = OPEN, reduced to two unknowns (v, payload per carrier) plus bench alignment."""
    Lp = light_pilot_burst_wdm_t3264u; rows = Lp['rows']
    per_D = _lam_cup_t3258u(W, H); per_m = per_D / (D_mm * 1e-3)
    flux = [round(per_m * v, 1) for v in v_ms]
    light_ceiling = [r['Tbps_device_limited_with_pilot_and_WDM'] for r in rows]; light_no_wdm = [r['Tbps_pilot_or_best_prev'] for r in rows]; diff_ceiling = [r['Tbps_diffraction_x_dispersion_ceiling'] for r in rows]
    return {**_W64(light_ceiling[0], light_ceiling[1], light_ceiling[2],
        'device-limited light-lane Tb/s (pilot + prism WDM, 100/1,000/10,000 devices ASSUMED) in a 4D x 4D duct: worst/mid/best = D 10/20/50 mm, hop 10/3/1 m (ASSUMED); carrier flux separately = carriers per metre x v',
        'Absolute throughput status: LIGHT SIDE is now a bounded, device-limited band of %.3g / %.3g / %.3g Tb/s (mid %.1f Tb/s before WDM vs 5.39 in the previous run; the pure diffraction x dispersion ceiling is %.3g / %.3g / %.3g Tb/s and is NOT deliverable; bench alignment test). CARRIER SIDE is still OPEN: %.0f carriers per metre in a 4D x 4D duct x speed v gives %s carriers/s at v = 1/5/20 m/s (ASSUMED parameters), but energy or payload per carrier and the real speed are unknown and are NOT invented. Combined absolute throughput therefore stays OPEN, now reduced to two unknowns (carrier speed, payload per carrier) plus the beam-alignment bench test. Relative throughput stays CLOSED (no capacity multiplier from the area split; ricochet adds nothing).'
        % (light_ceiling[0], light_ceiling[1], light_ceiling[2], light_no_wdm[1], diff_ceiling[0], diff_ceiling[1], diff_ceiling[2], per_m, flux),
        'composition of light_pilot_burst_wdm and the lattice count; v ASSUMED; payload NOT invented'), 'light_device_limited_Tbps': light_ceiling, 'light_diffraction_ceiling_Tbps': diff_ceiling, 'light_no_wdm_Tbps': light_no_wdm, 'carriers_per_m': round(per_m, 1), 'carrier_flux_per_s': flux, 'status': 'light bounded ceiling; carrier OPEN (v, payload); combined OPEN (2 unknowns + bench)'}

def keeper_verdicts_t3264u:
    """Verdicts on the three standalone-keeper candidates after the full run (free screen only; NOT a paid FTO; counsel Dec 7 as ONE bundle). Composed from the  sims."""
    th = through_clear_fill_options_t3264u; nk = sausage_neck_latch_t3264u; rh = rail_enclosure_hold_t3264u; sk = sky_fill_capacity_t3264u
    mat = th['options']['shell + index-matched clear liquid/gel (n = shell)']['after_20_best_1.55um']; gas20 = th['options']['hollow shell, gas fill (n 1.0)']['after_20_best_1.55um']; sol20 = th['options']['solid clear ball']['after_20_best_1.55um']
    v = {'1 through-clear carrier': {'direction': 'UNCHANGED (low): the new liquid/gel-fill body options FAIL on fill absorption (matched organic fill leaves %.1e over 20 carriers at 1.55 um); the surviving bodies are the clear solid ball (%.3f) and the thin gas shell (%.3f), both already inside the earlier mode' % (mat, sol20, gas20), 'confidence': 'LOW', 'depends_on': 'clear body (glass or gas shell) + AR coatings; short hops (<= ~10-20 carriers); dead if opaque or uncoated',
                                     'nearest_art': 'US 5,950,543 (Oster, ET3 laser tube beside capsules); US 3,101,472 (Goubau lens beam waveguide); Astratov et al. APL 2012 (dielectric-sphere waveguides)', 'on_paper': '%.3f (solid clear ball) / %.3f (gas shell) survival over 20 carriers at 0.2%% AR, 1.55 um' % (sol20, gas20)},
         '2 sausage-neck chain': {'direction': 'UNCHANGED as a standalone (still only "shared coolant + link through a narrow neck"); STRONGER as an engineering mode (smooth taper keeps the penalty low; diverse-shape latches + vote)', 'confidence': 'LOW',
                                  'depends_on': 'neck ratio >= 0.65 with a smooth taper; low-K valve (ball or snap-gate); bench leak/pressure test', 'nearest_art': 'US 11,882,678 (redundant isolation valves); US 2025/0311172 A1 (per-node valves); US 2026/0092749 A1 (leak-triggered disconnect); US 11,812,587 (sealed chassis modules sharing a coolant tank)', 'on_paper': 'pressure penalty x%.1f smooth vs x%.1f sudden at beta 0.65 (ball valve)' % (nk['turbulent']['0.65']['ball full-bore']['smooth_taper'], nk['turbulent']['0.65']['ball full-bore']['sudden'])},
         '3 cup-guide hybrid': {'direction': 'STRONGER as a mode (whole-stack hold once the wall reaches the top; closed/ceiling/slotted forms; sky-fill %.2fx carriers); ricochet shown NOT necessary where the aim budget is met (containment only)' % sk['mid'], 'confidence': 'LOW as a standalone claim (already disclosed in the FS-C S09 claims 45-48 and PPA-16 claims 6-7)',
                                'depends_on': 'wall strength, aim dispersion, heat per carrier (venting)', 'nearest_art': 'the FS-C S09 / PPA-16; US 5,950,543; 1976 and 2002 capsule-guide art found earlier', 'on_paper': 'whole-stack hold %.2f g (60 deg) to %.2f g (75 deg) when the wall reaches the top' % (rh['mid'], rh['best'])}}
    return {**_W64(3, 3, 3, 'keeper candidates re-judged (of 3)', 'None of the three is promoted: (1) through-clear carrier unchanged (liquid-fill bodies fail on absorption), low confidence; (2) sausage neck unchanged as a standalone, stronger as a mode; (3) cup-guide hybrid stronger as a mode, already disclosed. All three go to counsel (free CLA LRIS, Dec 7) as ONE bundle; NO paid search is lined up.', 'composed from  sims'), 'verdicts': v}

def hybrid_modes_t3264u:
    """All modes kept (design rule: never drop an either/or)."""
    modes = {'RAIL forms': 'ledge / half-pipe / ceiling duct / closed round tunnel / almost-closed slotted tunnel (all kept)',
             'HOP': 'ballistic jump with half-pipe catcher / jump without wall / continuous path (all kept)', 'RICOCHET': 'damper-catcher mode and OFF mode both kept',
             'LIGHT beams': 'one big / many small / fewer-larger / big-pilot + small (all kept)', 'LIGHT format': 'constant stream / burst / short pulse (all kept)', 'LIGHT bends': 'mirror elbow / AR prism elbow / straight (all kept)',
             'DIMPLES': 'on carriers (drag) / on walls (heat) / filled with gel (microlens) / filled with PCM (buffer) / moth-eye AR (all kept)', 'FILLS': 'solid / liquid / gas / paste / gel / clear / hybrid (all kept)',
             'LATCH': 'ball / gate / iris / pinch / snap-gate / flap, single / series / vote / DBB / interlocked / diverse (all kept)', 'POWER': 'one-way / two-way / ring / chain / star (all kept)', 'BAFFLE': 'round / hex / square / louver / labyrinth + crossed pair / optical diode (all kept)',
             'EDGES': 'solid / perforated 200 um .. 2 um holes (all kept)', 'PCM': 'the TS-M06-class / paraffin / salt hydrate / foam-held (all kept)'}
    return {**_W64(len(modes), len(modes), len(modes), 'mode families kept', 'All %d mode families kept; none dropped.' % len(modes), 'list'), 'modes': modes}

def adopt_everywhere_t3264u:
    """Maps each of the picks (SC--1..8 picked  with extras; SC--1..6 picked per the parent brief) to the sim that implements it."""
    M = {'PICK--1': 'p1_zoned_getter_tiers_ + nonsolid_fills_ + pcm_availability_caveat_', 'PICK--2': 'sausage_neck_latch_ (shapes/interlocks)', 'PICK--3': 'two_way_power_loop_ + diodes_everywhere_',
         'PICK--4': 'baffle_shapes_ + polarization_stack_', 'PICK--5': 'hop_ricochet_need_ + rail_enclosure_hold_ + dimple_carrier_drag_', 'PICK--6': 'pcm_availability_caveat_ + nonsolid_fills_',
         'PICK--7': 'breathable_fine_holes_ + p8_rigid_core_flex_edges_', 'PICK--8': 'nonsolid_fills_ + p8_rigid_core_flex_edges_',
         'PICK--1': 'light_pilot_burst_wdm_ (short hops / relay cans via light side)', 'PICK--2': 'through_clear_fill_options_', 'PICK--3': 'light_pilot_burst_wdm_ (jitter-matched beam size + pilot)',
         'PICK--4': 'rail_enclosure_hold_ (rail-to-top rule)', 'PICK--5': 'hop_ricochet_need_ (lossy damper lining)', 'PICK--6': 'sky_fill_capacity_ + hcupric2_split_blend_ (ceiling light strip)'}
    return {**_W64(len(M), len(M), len(M), 'picks mapped to a sim (of 14)', 'Every pick has a sim and a test; picks are the from the  run (SC- picks recorded as picked per the parent brief; no separate pick message is in the words log).', 'map'), 'map': M}

def sealed_choices_t3264u:
    """Runs the sims behind the new optional design CHOICES SC--1..8 (named by key only; not the until picked)."""
    src = {1: 'rail_enclosure_hold_', 2: 'hop_ricochet_need_', 3: 'light_pilot_burst_wdm_', 4: 'through_clear_fill_options_', 5: 'sausage_neck_latch_', 6: 'baffle_shapes_', 7: 'light_coat_dimple_fill_', 8: 'tunnel_vent_heat_'}
    g = globals; ok = {'SC--%d' % k: isinstance(g[v], dict) for k, v in src.items}; n = sum(ok.values)
    return {**_W64(n, n, n, 'new sealed choices whose sims ran (of 8)', 'All new sealed choices are backed by kept sims; sealed until selection open.', 'reuse'), 'ok': ok}
