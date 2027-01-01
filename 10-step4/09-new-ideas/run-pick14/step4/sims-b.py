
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
