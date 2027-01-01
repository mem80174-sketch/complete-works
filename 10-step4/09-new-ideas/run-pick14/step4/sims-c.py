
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
