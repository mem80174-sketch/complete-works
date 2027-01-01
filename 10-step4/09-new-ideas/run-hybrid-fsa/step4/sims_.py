
# ======================= : HCUPRIC2 = cup stacking + ricochet guide rail split against the CONFIRMED FILED light-only path (PPA-FS-A free-space optical path / PPA-FS-C S07 free-space light + S09 stacked cups / PPA-16 8.3 light cable) =======================
import math as _m58
_W58 = W   # simlib's W(worst, mid, best, unit, verdict, note)

def _lam_cup_t3258u(Wd, Hd, kind='fcc'):
    """Carriers (diameter 1 D) per 1 D of path length in a Wd x Hd (in D) duct.
    'sc' = simple stack floor(W)*floor(H).  'fcc' = the 4 cars + 1 on top (4-cup): square layers, each upper layer in the hollows of the 4 below
    (layer spacing sqrt(2)/2 D), alternate layers shifted half a carrier across.  Exact lattice count; matches the  windows within ~5 %."""
    if Wd < 1 or Hd < 1: return 0
    if kind == 'sc': return int(Wd + 1e-9) * int(Hd + 1e-9)
    layers = int((Hd - 1) / (_m58.sqrt(2) / 2) + 1e-9) + 1
    return sum(int(Wd + 1e-9) if j % 2 == 0 else int(Wd - 0.5 + 1e-9) for j in range(layers))

def _beam_w_t3258u(w0, lam, L):
    zr = _m58.pi * w0 * w0 / lam
    return w0 * _m58.sqrt(1 + (L / zr) ** 2)

def _w0_for_w_L_t3258u(wL, lam, L):
    """collimated-side root: waist whose radius after L equals wL (needs wL >= sqrt(2 lam L / pi))."""
    c = lam * L / _m58.pi
    d = wL ** 4 - 4 * c * c
    if d < 0: return None
    return _m58.sqrt((wL * wL + _m58.sqrt(d)) / 2)

def _light_grid_t3258u(a_m, b_m, pitch_m):
    return int(a_m / pitch_m + 1e-9) * int(b_m / pitch_m + 1e-9)

def hcupric2_light_side_t3258u(lam_um=1.55, D_mm=(10.0, 20.0, 50.0), L_hop_m=(10.0, 3.0, 1.0), jitter_mrad=(1.0, 0.5, 0.1), pitch_k=(4.0, 3.0, 2.5), R_lane_gbps=(25.6, 51.2, 102.4), W=4, H=4, L_pkg_mm=5.0):
    """the CONFIRMED FILED LIGHT-ONLY PATH as the 'light' side of the hybrid. Light goes straight through free space (air or clear window, NOT fiber); power/ground stay metal.
    Three kept modes (the 'one big or lots of smalls', prism concept section 8; FS-A/FS-C): (b) ONE big beam, (a) MANY small parallel channels, hybrid FEWER slightly-LARGER channels.
    Physics: Gaussian beam, optimal waist w0 = sqrt(lam L / pi) so w(L) = sqrt(2) w0; channels on a pitch of k*w(L) (k = 4/3/2.5 for worst/mid/best isolation, ASSUMED); lane rate cited from the concept (25.6 / 51.2 / 102.4 Gb/s, section 8.4 rows);
    pointing jitter theta (ASSUMED 1 / 0.5 / 0.1 mrad) gives an offset delta = theta L at the far end; coupling = exp(-delta^2 / w(L)^2) (equal Gaussians). Hop length L = distance between coupling cans (the lying-down can re-collimates, ) ASSUMED 10 / 3 / 1 m.
    Capsule diameter D ASSUMED 10 / 20 / 50 mm; the path is W x H carrier diameters (default 4D x 4D, the  window).  Numbers are pointers; bench test (alignment, scatter, dust, vibration)."""
    lam = lam_um * 1e-6
    cases = []
    for i, nm in enumerate(('worst', 'mid', 'best')):
        D = D_mm[i] * 1e-3; L = L_hop_m[i]; th = jitter_mrad[i] * 1e-3; k = pitch_k[i]; R = R_lane_gbps[i]
        Wp, Hp = W * D, H * D
        w_opt = _m58.sqrt(lam * L / _m58.pi); wL_min = _m58.sqrt(2) * w_opt
        delta = th * L
        def mode(w0, label):
            wL = _beam_w_t3258u(w0, lam, L); pitch = k * wL
            n = _light_grid_t3258u(Wp, Hp, pitch)
            eta = _m58.exp(-(delta / wL) ** 2)
            return {'label': label, 'w0_mm': round(w0 * 1e3, 3), 'w_at_hop_mm': round(wL * 1e3, 3), 'channels': n, 'coupling_eta': round(eta, 4), 'Tbps_effective': round(n * R * eta / 1000.0, 3), 'Gbps_each': R}
        many = mode(w_opt, 'MANY smalls (diffraction-optimal waist)')
        fewer2 = mode(2 * w_opt, 'FEWER larger x2 waist')
        fewer4 = mode(4 * w_opt, 'FEWER larger x4 waist')
        wbig = min(Wp, Hp) / k
        w0big = _w0_for_w_L_t3258u(max(wbig, wL_min), lam, L)
        one = mode(w0big, 'ONE big beam (fills the lane)')
        one['channels'] = 1; one['Tbps_effective'] = round(R * one['coupling_eta'] / 1000.0, 3)
        best = max((many, fewer2, fewer4, one), key=lambda m: m['Tbps_effective'])
        cases.append({'case': nm, 'D_mm': D_mm[i], 'hop_m': L, 'jitter_mrad': jitter_mrad[i], 'pitch_k': k, 'delta_mm': round(delta * 1e3, 3), 'w_opt_mm': round(w_opt * 1e3, 3),
                      'modes': [many, fewer2, fewer4, one], 'best_mode': best['label'],
                      'dof_ceiling_note': 'theoretical spatial-mode ceiling ~ (A/(lam L))^2 needs MIMO-style mode sorting; NOT buildable here and NOT claimed'})
    # package scale (the FS-A column through a thinned stack, ASSUMED 5 mm tall): same law, 10^3 more channels per area
    Lp = L_pkg_mm * 1e-3; wp = _m58.sqrt(2 * lam * Lp / _m58.pi); pk = pitch_k[1] * wp
    pkg = {'L_mm': L_pkg_mm, 'w_at_L_um': round(wp * 1e6, 1), 'pitch_um': round(pk * 1e6, 1), 'channels_per_mm2': round(1e-6 / (pk * pk), 1)}
    n_mid = cases[1]['modes'][0]['channels']; t_w, t_m, t_b = (max(m['Tbps_effective'] for m in c['modes']) for c in cases)
    mirror = {R_: {n_: round(R_ ** n_, 4) for n_ in (1, 5, 20, 100)} for R_ in (0.98, 0.99, 0.999)}   # light 'ricochet' off a mirror-lined lane: only loses (R^n)
    return {**_W58(t_w, t_m, t_b, 'Tb/s of the BEST light mode filling the whole 4Dx4D duct, after pointing loss (worst/mid/best = D 10/20/50 mm, hop 10/3/1 m, jitter 1/0.5/0.1 mrad)',
        'Light-only side of the hybrid (the filed free-space path): in the mid case a %.0f mm-capsule duct (4Dx4D = %.0f mm square) carries %d diffraction-limited channels x %.1f Gb/s = %.2f Tb/s with MANY smalls, but the many-smalls beams (w = %.2f mm) are the most exposed to pointing jitter (coupling %.2f at %.1f mrad over %.0f m); the best mode in the worst case is "%s" and in the mid case "%s". One big beam is always 1 lane (%.3f Tb/s): it is the most jitter-tolerant and the least capable. Channel count scales as 1/(lam L): at package scale (L = %.0f mm, FS-A column) the same law gives ~%.0f channels per mm2. Diffraction is not the practical cap: a laser, modulator and detector per lane are, so the channel counts are ceilings, not deliverables. Light that ricochets off a mirror-lined lane only loses (R^n: R = 0.99 keeps %.3f after 5 bounces); the straight shot has no bounces.'
        % (D_mm[1], 4 * D_mm[1], n_mid, R_lane_gbps[1], t_m, cases[1]['modes'][0]['w_at_hop_mm'], cases[1]['modes'][0]['coupling_eta'], jitter_mrad[1], L_hop_m[1], cases[0]['best_mode'], cases[1]['best_mode'], cases[1]['modes'][3]['Tbps_effective'], L_pkg_mm, pkg['channels_per_mm2'], mirror[0.99][5]),
        'Gaussian optics exact; D, hop L, jitter, pitch k ASSUMED; lane rates cited (concept 8.4); bench test'),
        'cases': cases, 'package_scale': pkg, 'mirror_bounce_survival': mirror}

def hcupric2_split_blend_t3258u(Wd=(4, 6, 10), Hd=(4, 6, 10), t_rail=(0.2, 0.1, 0.05), D_mm=20.0, L_hop_m=3.0, k=3.0, lam_um=1.55):
    """The split: ' ... and the cup stacking one' + 'holding them in place ... the whole way'.
    AREA split inside one W x H duct (carrier diameters D): a light lane strip of width b (side layout S: b is taken off the width; ceiling layout C: b is taken off the height) + an interior guide rail of thickness t.
    x = carrier flow vs a pure cup-stacking duct (carriers per D of length, exact lattice count), y = light channels vs a pure light-only duct (diffraction-limited grid).
    The honest yardstick is the LENGTH/TIME split (use the path half as light-only hops and half as cups): it gives x + y = 1 exactly. The area-split hybrid beats that only if x + y > 1."""
    lam = lam_um * 1e-6; D = D_mm * 1e-3; wL = _m58.sqrt(2 * lam * L_hop_m / _m58.pi); pitch = k * wL
    out = []
    for W0, H0, tr in zip(Wd, Hd, t_rail):
        base = _lam_cup_t3258u(W0, H0); nL0 = _light_grid_t3258u(W0 * D, H0 * D, pitch)
        rows = []
        for lay in ('S side strip', 'C ceiling strip'):
            for b in [0.5 * i for i in range(1, int(2 * (W0 if lay[0] == 'S' else H0)))]:
                if lay[0] == 'S': x = _lam_cup_t3258u(W0 - b - tr, H0) / base; y = _light_grid_t3258u(b * D, H0 * D, pitch) / nL0
                else: x = _lam_cup_t3258u(W0, H0 - b - tr) / base; y = _light_grid_t3258u(W0 * D, b * D, pitch) / nL0
                rows.append({'layout': lay, 'b_D': b, 'x_cups': round(x, 3), 'y_light': round(y, 3), 'x_plus_y': round(x + y, 3)})
        genuine = [r for r in rows if min(r['x_cups'], r['y_light']) >= 0.2]   # a real split: both sides keep at least 20 % of their pure-mode capacity
        top = max(genuine, key=lambda r: r['x_plus_y'])
        out.append({'duct_D': '%dx%d' % (W0, H0), 'rail_t_D': tr, 'pure_cup_per_D': base, 'pure_light_channels': nL0, 'best_split': top, 'rows': rows})
    sums = [o['best_split']['x_plus_y'] for o in out]
    # equal-weight figure of merit: both jobs weighted 50/50 (ASSUMED); the time/length split is 0.5
    return {**_W58(sums[0], sums[1], sums[2], 'best x+y over the area splits (1.000 = the same as using the path half as light-only hops and half as cup carriers); worst/mid/best = 4x4 / 6x6 / 10x10 duct with rail 0.2 / 0.1 / 0.05 D',
        'Area split inside one duct (real splits only: both sides keep >= 20 %% of their pure capacity): best x+y = %s (4Dx4D, rail 0.2 D: %s), (6Dx6D, rail 0.1 D: %s), (10Dx10D, rail 0.05 D: %s). Values at or under about 1.05 (the counting tolerance, the lattice count differs from the  windows by ~5 %%) mean the area split does not beat simply alternating the path between light-only hops and cup carriers on raw capacity: the rail and the whole-carrier quantization cost a little, and any value just above 1.0 is whole-carrier rounding luck. What the hybrid buys is BOTH jobs at once in one tube (a light lane that never stops while carriers move, no second cable) and the rail hold in the next sim, not extra capacity. Pure-cup flow at 10Dx10D is %d carriers per D of length; pure light %d channels.'
        % (sums[0], out[0]['best_split']['layout'] + ' b=%sD' % out[0]['best_split']['b_D'], sums[1], sums[2], out[2]['pure_cup_per_D'], out[2]['pure_light_channels']),
        'exact lattice count + diffraction grid; D, hop, rail thickness ASSUMED; carrier speed v OPEN so absolute carriers/s is NOT given'),
        'ducts': out, 'check_vs_': {'4x4': (_lam_cup_t3258u(4, 4), 17.4), '10x10': (_lam_cup_t3258u(10, 10), 118.6)}}

def hcupric2_rail_hold_t3258u(r=0.5, layers=(3, 5, 8), targets_g=(1.0, 1.7320508, 3.7320508)):
    """Hold the carriers 'in place ... the whole way' with a guide rail.  Exact statics (carrier = rigid sphere radius r, frictionless; D = 1):
    plain cups tip at a/g = 0.354 (3-cup) / 0.707 (4-cup, toward an edge) [1.0 toward a vertex].  A rail whose top edge stands h above the carrier's lowest point holds the carrier against sideways acceleration up to
    a/g = sqrt(2h/r - (h/r)^2) / (1 - h/r) = tan(theta) with cos(theta) = 1 - h/r  (theta = the wall contact angle; 45/60/75 deg = rail at 0.29/0.50/0.74 of the carrier radius).  A rail only helps the layers it reaches:
    every layer whose centre is under the rail top is rail-held; layers above stay at the cup-only limit.  So the whole stack is held only if the rail reaches the TOP carrier's contact height (a duct wall or ceiling).
    Ricochet is a settling damper only: each bounce keeps e^2 of the kinetic energy (never more)."""
    def hold(hr): return _m58.sqrt(max(0.0, 2 * hr - hr * hr)) / (1 - hr) if hr < 1 else float('inf')
    h_frac = {t: 1 - 1 / _m58.sqrt(1 + t * t) for t in targets_g}          # h / r for each target a/g
    z = lambda j: 0.5 + (_m58.sqrt(2) / 2) * (j - 1)                        # centre height of layer j (4-cup stack, D=1)
    need = {}
    for n in layers:
        zt = z(n)
        need[n] = {'rail_top_for_all_layers_D': round(zt, 3),
                   **{'rail_top_for_%.2fg_D' % t: round(zt - r + h_frac[t] * r, 3) for t in targets_g}}
    cup3 = (1 / (2 * _m58.sqrt(3))) / (_m58.sqrt(8 / 3) / 2); cup4e = 0.5 / (_m58.sqrt(2) / 2); cup4v = 1.0
    e_set = (0.5, 0.8, 0.95)
    settle = {e: int(_m58.ceil(_m58.log(0.1) / (2 * _m58.log(e)))) for e in e_set}      # bounces to drop lateral KE to 10 %
    partial = {'rail reaches only the lower half of the stack': round(cup3, 3), 'rail reaches top-carrier equator or higher': 'wall-limited (geometry no longer limits; wall strength does, bench test)'}
    return {**_W58(round(cup3, 3), round(hold(0.5), 3), round(hold(1 - _m58.cos(_m58.radians(75))), 3),
        'lateral hold a/g: worst = no rail (3-cup), mid = rail at 0.50 r above the carrier base (60 deg), best = rail at 0.74 r (75 deg)',
        'Plain cups hold only %.3f g (3-cup) to %.3f g (4-cup, toward an edge; %.1f g toward a vertex). A guide rail at 0.29 / 0.50 / 0.74 of the carrier radius lifts that to 1.00 / 1.73 / 3.73 g, but ONLY for layers under the rail top: a rail that reaches just the lower half of a stack leaves the upper carriers at the cup-only %.3f g. Whole-stack hold needs the rail at the top carrier contact height (5 layers: %.2f D; 8 layers: %.2f D) - effectively a half-pipe wall or a ceiling duct, which is exactly the FS-C half-pipe/ceiling wording. Ricochet keeps e^2 per bounce and needs %s bounces to damp lateral energy to 10 %% at e = 0.5 / 0.8 / 0.95: it settles carriers, it never adds energy.'
        % (cup3, cup4e, cup4v, cup3, need[5]['rail_top_for_all_layers_D'], need[8]['rail_top_for_all_layers_D'], [settle[e] for e in e_set]),
        'exact statics (rigid frictionless spheres); rail height, e ASSUMED; real cup-guide dynamics = bench test'),
        'cup_hold_g': {'3-cup edge': round(cup3, 3), '3-cup vertex': round(0.2887 / 0.4082, 3), '4-cup edge': round(cup4e, 3), '4-cup vertex': cup4v},
        'rail_h_over_r': {str(round(t, 3)): round(h_frac[t], 3) for t in targets_g}, 'rail_top_needed': need, 'bounces_to_10pct_lateral_KE': settle, 'ke_kept_per_bounce': [round(e * e, 3) for e in e_set],
        'partial_rail': partial, 'vertical_hold': 'plain cup lifts out at a_up >= 1 g (net weight zero); a ceiling/closed duct stops lift-out up to the ceiling strength (bench test)'}

def hcupric2_clear_through_t3258u(n_ball=1.5, loss_per_surface=(0.04, 0.005, 0.002), carriers_in_hop=None, D_mm=20.0, L_hop_m=3.0, Wd=4, Hd=4, a_clear=0.6, k=3.0, lam_um=1.55):
    """ idea '' fed into the hybrid: the light shoots straight THROUGH the cup stack, so no lane area is given up (x = 1 for carriers) but the beam crosses 2 surfaces per carrier.
    Transmission T = (1 - r)^(2 n) over n carriers in one hop; r = uncoated Fresnel ((n-1)/(n+1))^2 = 4 % / good AR 0.5 % / best AR 0.2 % per surface (ASSUMED coating orders).
    Spherical carriers are ball lenses: paraxial f = nD/(4(n-1)) = 0.75 D at n = 1.5, touching spacing d = D gives d/f = 1.33 < 4, so a touching chain is paraxially STABLE (a lens waveguide); real balls have large spherical aberration (bench).
    The through-light is blocked by any opaque carrier, so this mode needs clear-shell, clear-fill carriers (or windowed ones)."""
    n = carriers_in_hop if carriers_in_hop else int(L_hop_m / (D_mm * 1e-3))
    fres = ((n_ball - 1) / (n_ball + 1)) ** 2
    T = [(1 - r) ** (2 * n) for r in loss_per_surface]
    Tn = {m: [round((1 - r) ** (2 * m), 4) for r in loss_per_surface] for m in (1, 5, 10, 20, 50, 150)}
    f = n_ball / (4 * (n_ball - 1)); stable = (1.0 / f) < 4
    # break-even: through-light beats the area split (y_area ~ 1 - cup share) when T exceeds the cups-area share that a lane would take (~10 % of the duct for one strip, ASSUMED)
    r_max = lambda Tneed, m: 1 - Tneed ** (1 / (2 * m))
    # through-channels: one file (row) of carriers per cross-section site; each row's clear aperture (a_clear*D, ASSUMED 0.6 D, flat-ended clear carriers) carries a small grid of beams
    D = D_mm * 1e-3; lam = lam_um * 1e-6; wL = _m58.sqrt(2 * lam * L_hop_m / _m58.pi); pitch = k * wL
    rows = _lam_cup_t3258u(Wd, Hd); per_row = _light_grid_t3258u(a_clear * D, a_clear * D, pitch); n_thru = rows * per_row
    n_free = _light_grid_t3258u(Wd * D, Hd * D, pitch); y_thru = [round(t * n_thru / n_free, 4) for t in T]
    return {**_W58(round(T[0], 6), round(T[1], 4), round(T[2], 4), 'fraction of light surviving %d clear carriers in one %.0f m hop (worst = uncoated 4 %%/surface, mid = 0.5 %%, best = 0.2 %%)' % (n, L_hop_m),
        'Light through the clear carriers: uncoated Fresnel (%.1f %%/surface) leaves %.1e after %d carriers (dead); good AR (0.5 %%) leaves %.3f; best AR (0.2 %%) leaves %.3f. So through-light works only for short hops (<= ~10-20 carriers) or very good coatings: per-carrier survival 0.5 %% = %s, 0.2 %% = %s. Touching spheres form a paraxially stable lens waveguide (d/f = %.2f < 4) but aberration is untested. It gives up NO lane area (carriers stay at x = 1) which is the only way the combination can beat the length/time split on capacity. One beam grid per carrier file gives %d through-channels (vs %d in a free lane of the same duct), so with carriers at full flow x + y = 1 + %s (uncoated / 0.5 %% / 0.2 %% coatings): a small gain only with good AR coatings and short hops.'
        % (100 * fres, T[0], n, T[1], T[2], Tn[1][1], Tn[1][2], 1.0 / f, n_thru, n_free, [round(1 + y, 3) for y in y_thru]),
        'Fresnel + paraxial ABCD exact; coating losses ASSUMED; ball-lens aberration/bench test'),
        'n_carriers': n, 'through_channels': n_thru, 'free_lane_channels_same_duct': n_free, 'y_through_vs_pure_light': y_thru, 'x_plus_y_through': [round(1 + y, 4) for y in y_thru], 'survive_by_chain_length': Tn, 'ball_lens_f_over_D': round(f, 3), 'chain_stable_paraxial': stable, 'uncoated_fresnel': round(fres, 4),
        'max_loss_per_surface_for_50pct_at_n': {m: round(r_max(0.5, m), 5) for m in (10, 20, 50, 150)}}

def hcupric2_verdict_t3258u:
    """Does the cup+ricochet+FS-A-light hybrid beat FS-A alone, plain cup stacking, or is it only a combination? Built from the four sims above (no new inputs)."""
    L = hcupric2_light_side_t3258u; B = hcupric2_split_blend_t3258u; Rh = hcupric2_rail_hold_t3258u; T = hcupric2_clear_through_t3258u
    split_mid = B['ducts'][1]['best_split']['x_plus_y']; split_best = B['ducts'][2]['best_split']['x_plus_y']
    thr_mid = T['x_plus_y_through'][1]
    beats_line = max(split_mid, split_best) > 1.05
    mat = {
     'vs plain cup stacking (#258 / FS-C S09, claims 45-48)': 'hold: +%.2f g to +%.2f g only where a rail/half-pipe/ceiling reaches each layer (mid %.2f g vs %.3f g); capacity: gives up %.0f%% of carriers at the best split on a 6x6 duct for a light lane; ADDS a never-stopping light lane' % (Rh['mid'] - Rh['worst'], Rh['best'] - Rh['worst'], Rh['mid'], Rh['worst'], 100 * (1 - B['ducts'][1]['best_split']['x_cups'])),
     'vs light-only alone (FS-A column / FS-C S07 / #261 cable)': 'ADDS matter-carrying + a store-less buffer of loaded carriers; gives up the light lane share y = %.2f of channels at the best 6x6 split; light is exposed to carrier vibration (use the fewer-larger beams in the light sim)' % B['ducts'][1]['best_split']['y_light'],
     'capacity vs alternating light-only hops and cups (length/time split = 1.000)': 'area split best x+y = %.3f (6x6), %.3f (10x10): %s; through-clear-carrier mode keeps x = 1 and light survives %.3f over %d carriers (0.5 %% coating), giving x+y = %.3f (uncoated %.3f, 0.2 %% coating %.3f)' % (split_mid, split_best, 'above the 1.05 tolerance' if beats_line else 'within the 1.05 counting tolerance of 1.000: no capacity gain, capability union only', T['mid'], T['n_carriers'], thr_mid, T['x_plus_y_through'][0], T['x_plus_y_through'][2])}
    return {**_W58(split_mid, split_best, thr_mid, 'x+y capacity of the hybrid vs the length/time split baseline (1.000): worst = best area split 6x6, mid = best area split 10x10, best = through-clear-carriers with 0.5 % AR coatings (150 carriers per hop)',
        'MOSTLY ONLY A COMBINATION on capacity: the area split does not beat alternating the path (x+y %.3f / %.3f vs 1.000). The one on-paper exception is the through-clear-carrier mode (+%.0f %% with 0.5 %% AR coatings, up to +%.0f %% with 0.2 %%; dead if uncoated), which depends on coatings and ball/flat aberration that only a bench can settle. It is a real capability union (light lane + carriers + rail hold in one tube) and the rail hold is a genuine, bounded gain, but throughput stays OPEN in absolute terms because carrier speed v, capsule energy content and real beam alignment are unknown. The relative throughput question IS closed: no hidden capacity multiplier, ricochet adds nothing.' % (split_mid, split_best, 100 * (thr_mid - 1), 100 * (T['x_plus_y_through'][2] - 1)),
        'composed from the four  sims; no new inputs'), 'matrix': mat, 'beats_time_split': beats_line, 'throughput_status': 'relative closed (no capacity gain from area split); absolute OPEN (v, D, real alignment)'}

def hcupric2_modes_t3258u:
    """All modes kept (design rule: options with choices keep all choices)."""
    modes = {'LIGHT-ONLY free-space column (FS-A optical path; FS-C S07)': 'one big beam / many small channels / fewer-larger (all three kept)',
             'LIGHT-ONLY thick light cable (#261, PPA-16 8.3 claim 6)': 'stripped path: no store, no feed, coupling cans every hop',
             'CUP-ONLY (#258, FS-C S09, claims 45-48)': 'carriers in neighbour cups, 0.354 / 0.707 g hold',
             'CUP-GUIDE (HCUPRIC1)': 'cups + half-pipe/ceiling rail, ricochet damper',
             'CUP-GUIDE + SIDE LIGHT LANE (HCUPRIC2-S)': 'area split, side strip + rail', 'CUP-GUIDE + CEILING LIGHT LANE (HCUPRIC2-C)': 'area split, ceiling strip + rail',
             'CUP-GUIDE + THROUGH CLEAR CARRIERS (HCUPRIC2-T)': 'light passes through clear carriers, no lane area given up, short hops only',
             'LENGTH/TIME SPLIT (baseline)': 'alternate light-only hops and cup sections: x+y = 1.000'}
    return {**_W58(len(modes), len(modes), len(modes), 'modes kept', 'All %d modes kept; none dropped.' % len(modes), 'list'), 'modes': modes}

def sealed_choices_t3258u:
    """Runs the sims behind the new optional design CHOICES SC--1..6 (named by key only; not the until picked)."""
    src = {1: 'hcupric2_light_side_', 2: 'hcupric2_clear_through_', 3: 'hcupric2_light_side_', 4: 'hcupric2_rail_hold_', 5: 'hcupric2_rail_hold_', 6: 'hcupric2_split_blend_'}
    g = globals; ok = {'SC--%d' % k: isinstance(g[v], dict) for k, v in src.items}; n = sum(ok.values)
    return {**_W58(n, n, n, 'new sealed choices whose sims ran (of 6)', 'All new sealed choices are backed by kept sims; sealed until selection open.', 'reuse'), 'ok': ok}
