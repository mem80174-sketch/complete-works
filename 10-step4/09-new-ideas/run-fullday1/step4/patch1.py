import re
src=open('sims_.py').read
def replace_func(src,name,new):
    m=re.search(r'^def %s\(.*?(?=^def |\Z)'%name,src,re.S|re.M)
    assert m,name
    return src[:m.start]+new.strip('\n')+'\n\n'+src[m.end:]

NEW_PILOT='''
def light_pilot_burst_wdm_(lam_um=1.55, D_mm=(10.0, 20.0, 50.0), L_hop_m=(10.0, 3.0, 1.0), jitter_mrad=(1.0, 0.5, 0.1), pitch_k=(4.0, 3.0, 2.5), R_lane=(25.6, 51.2, 102.4),
                           G_loop=(1.0, 3.0, 10.0), f_pilot=(0.10, 0.08, 0.05), P_lane_mW=(0.1, 1.0, 10.0), N_phot=(1000.0, 100.0, 20.0), util=(0.1, 0.3, 0.8), eps=(0.20, 0.10, 0.02), duty=(0.25, 0.25, 0.25),
                           b_prism_mm=(20.0, 50.0, 100.0), dn_dlam_per_um=0.012, window_nm=(40.0, 60.0, 100.0), guard=2.0, dev_cap=(100, 1000, 10000), W=4, H=4):
    """: ' ... plus prism tech and the rest'. Four separate levers, all kept:
    (1) BIG + SMALL: ONE big beam used as a PILOT (jitter-robust) that senses pointing error so the many small data beams are steered (closed-loop rejection G ASSUMED 1 / 3 / 10); it takes an area share f of the duct (ASSUMED 10 / 8 / 5 %). Residual jitter = sigma / G; coupling = exp(-(sigma L / G / w)^2).
    (2) PHOTON BUDGET: rate_photon = eta P / (h nu N_phot) (N_phot photons per bit ASSUMED 1000 / 100 / 20; P per lane 0.1 / 1 / 10 mW): if it exceeds the lane electronics rate R the lane is BANDWIDTH-limited and pulse/burst/CW cannot raise it.
    (3) FORMAT: CW = R always; BURST = R (1 - eps) while sending, laser off between (eps = preamble/guard overhead ASSUMED 20 / 10 / 2 %); short PULSE (RZ) with duty d needs 1/d the modulator bandwidth for the same bit rate, so at fixed electronics it gives d x R. Laser-on energy per delivered bit: CW 1/util, burst 1/(1-eps) (util = traffic duty ASSUMED 0.1 / 0.3 / 0.8).
    (4) PRISM WDM (prism tech, the FS-A column; WDM and prism demux are public art): resolving power R_p = b |dn/dlam| (b = prism base 20 / 50 / 100 mm, |dn/dlam| = 0.012 /um fused-silica order ASSUMED) -> min spacing dlam = lam / R_p, channels N_lam = floor(window / (guard dlam)) (window 40 / 60 / 100 nm ASSUMED).
    DEVICE CAP: each beam-wavelength needs its own laser + modulator + detector; the deliverable count is capped at dev_cap per duct (ASSUMED 100 / 1,000 / 10,000), so the headline is device-limited and the diffraction x dispersion product is only the ceiling."""
    lam = lam_um * 1e-6; hnu = 6.62607e-34 * 2.99792458e8 / lam; rows = []
    prev = hcupric2_light_side_['cases']
    for i, nm in enumerate(('worst', 'mid', 'best')):
        D = D_mm[i] * 1e-3; L = L_hop_m[i]; th = jitter_mrad[i] * 1e-3; k = pitch_k[i]; R = R_lane[i]
        Wp, Hp = W * D, H * D
        w0 = _m64.sqrt(lam * L / _m64.pi); wL = _beam_w_(w0, lam, L); pitch = k * wL; n = _light_grid_(Wp, Hp, pitch)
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
'''
src=replace_func(src,'light_pilot_burst_wdm_',NEW_PILOT)

NEW_DRAG='''
def dimple_carrier_drag_(cases=((20.0, 1.0, 5.0), (20.0, 1.0, 40.0), (50.0, 1.0, 40.0)), extra=((20.0, 0.1, 40.0), (20.0, 1.0, 100.0)), Re_crit_smooth=3.0e5, Re_crit_dimple=4.0e4, Cd_smooth_sub=0.47, Cd_smooth_post=0.10, Cd_dimple_post=0.25, nu_air=1.5e-5):
    """Golf-ball DIMPLES on the carriers ( pick 2 'golf-ball-style dimples here and anywhere they may help'): a dimpled sphere trips the boundary layer so the drag crisis arrives at Re ~ 4e4 instead of ~3e5 and Cd falls from ~0.47 to ~0.25 (published golf-ball range 0.25-0.3), while a smooth sphere stays at 0.47 until Re ~ 3e5 and then drops to ~0.1 (public fluid-mechanics values).
    Re = v D / nu with nu = nu_air / rho_rel (rho_rel = tunnel gas density vs air). Dimples help only when 4e4 <= Re < 3e5. Cases are (D mm, rho_rel, v m/s) PARAMETERS (ASSUMED), not carrier specs: worst = 20 mm at 5 m/s in air, mid = 20 mm at 40 m/s, best = 50 mm at 40 m/s; extra rows: 0.1 atm tunnel at 40 m/s and 100 m/s in air."""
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
'''
src=replace_func(src,'dimple_carrier_drag_',NEW_DRAG)

NEW_THRU='''
def through_clear_fill_options_(n_s=1.5, t_over_r=0.05, r_AR=(0.04, 0.005, 0.002), D_mm=20.0, n_hop=(150, 20, 10)):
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
            M = _abcd_cell_(r, r, n_s, n_s); r_in = [0.0, 0.0, 0.0]; path = 0.0
        else:
            M = _abcd_cell_(r, t, n_s, nf); fres = ((n_s - nf) / (n_s + nf)) ** 2; r_in = [fres, min(fres, r_AR[1]), min(fres, r_AR[2])]; path = 2 * (r - t)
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
'''
src=replace_func(src,'through_clear_fill_options_',NEW_THRU)

# throughput bounds: use device-limited figure
src=src.replace("light_ceiling = [r['Tbps_with_pilot_and_WDM_ceiling'] for r in rows]; light_no_wdm = [r['Tbps_with_pilot'] for r in rows]",
 "light_ceiling = [r['Tbps_device_limited_with_pilot_and_WDM'] for r in rows]; light_no_wdm = [r['Tbps_pilot_or_best_prev'] for r in rows]; diff_ceiling = [r['Tbps_diffraction_x_dispersion_ceiling'] for r in rows]")
src=src.replace("'light-lane CEILING Tb/s (pilot + prism WDM) in a 4D x 4D duct: worst/mid/best = D 10/20/50 mm, hop 10/3/1 m (ASSUMED); carrier flux separately = carriers per metre x v'",
 "'device-limited light-lane Tb/s (pilot + prism WDM, 100/1,000/10,000 devices ASSUMED) in a 4D x 4D duct: worst/mid/best = D 10/20/50 mm, hop 10/3/1 m (ASSUMED); carrier flux separately = carriers per metre x v'")
src=src.replace("'Absolute throughput status: LIGHT SIDE is now a bounded CEILING band of %.3g / %.3g / %.3g Tb/s (mid %.1f Tb/s without WDM vs 5.39 in the previous run; device count, not diffraction, is the real cap; bench alignment test).",
 "'Absolute throughput status: LIGHT SIDE is now a bounded, device-limited band of %.3g / %.3g / %.3g Tb/s (mid %.1f Tb/s before WDM vs 5.39 in the previous run; the pure diffraction x dispersion ceiling is %.3g / %.3g / %.3g Tb/s and is NOT deliverable; bench alignment test).")
src=src.replace("% (light_ceiling[0], light_ceiling[1], light_ceiling[2], light_no_wdm[1], per_m, flux),","% (light_ceiling[0], light_ceiling[1], light_ceiling[2], light_no_wdm[1], diff_ceiling[0], diff_ceiling[1], diff_ceiling[2], per_m, flux),")
src=src.replace("'light_ceiling_Tbps': light_ceiling,","'light_device_limited_Tbps': light_ceiling, 'light_diffraction_ceiling_Tbps': diff_ceiling,")
open('sims_.py','w').write(src)
