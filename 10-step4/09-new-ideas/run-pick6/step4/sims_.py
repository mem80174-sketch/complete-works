
# ===== : selected SC--1..6 (); pick 4 black perforated fin + "best fins shapes n sizes" =====
import math as _m69
_W69 = W
_AIR = dict(k=0.0265, nu=1.65e-5, al=2.3e-5, beta=1 / 305.0, mu=1.85e-5, rho=1.15, cp=1007.0, Pr=0.71)
_RHO_AL = 2700.0

def _eta_f69(h, kt, th):   # kt = k*thickness-like numerator handled by caller
    pass

def _fin_eff69(h, k, t, H, kind):
    # plate fin: m = sqrt(2h/(k t)); round / hex pin of equivalent diameter t: m = sqrt(4h/(k t))
    m = _m69.sqrt((2.0 if kind == 'plate' else 4.0) * h / (k * t)); x = m * H
    return _m69.tanh(x) / x if x > 1e-9 else 1.0

_FLU69 = {'mineral-oil class': dict(k=0.13, nu=1.0e-5, al=8e-8, beta=7e-4), 'dielectric-fluorinated class': dict(k=0.065, nu=7e-7, al=3.3e-8, beta=1.3e-3), 'water': dict(k=0.60, nu=7e-7, al=1.5e-7, beta=3e-4)}

def _h_nat69(S, L=0.10, dT=20.0, f=None):
    f = f or _AIR
    El = 9.81 * f['beta'] * dT * S ** 4 / (f['nu'] * f['al'] * L)
    Nu = (576.0 / El ** 2 + 2.873 / _m69.sqrt(El)) ** -0.5
    return Nu * f['k'] / S

def _solve_plate_forced69(S, L, dP, fm=1.0, K=1.5):
    mu, rho = _AIR['mu'], _AIR['rho']; a = 0.5 * rho * K; b = fm * 12.0 * mu * L / S ** 2
    return (-b + _m69.sqrt(b * b + 4 * a * dP)) / (2 * a)

def _h_plate_forced69(S, L, U):
    Re = U * S / _AIR['nu']; Pr = _AIR['Pr']
    t1 = (Re * Pr * S / (2 * L)) ** -3; t2 = (0.664 * _m69.sqrt(Re) * Pr ** (1 / 3.0) * _m69.sqrt(1 + 3.65 / _m69.sqrt(Re))) ** -3
    return (t1 + t2) ** (-1 / 3.0) * _AIR['k'] / S

def _perf69(t, pat):
    d, phi = pat
    if phi <= 0: return 1.0, 1.0, 1.0   # k factor, area factor, h enhancement
    ph = d * _m69.sqrt(_m69.pi / (2 * _m69.sqrt(3) * phi)) ; lig = max(0.05, 1 - d / ph)
    return lig, (1 - phi), 1 + 0.5 * phi

_SHAPES69 = ['plate (rect, stretched vertical)', 'plate (horizontal orientation)', 'pin round', 'pin hex', 'hex honeycomb', 'louvered plate', 'wavy plate', 'offset-strip plate']
_FM69 = {'louvered plate': (1.7, 2.2, 0.90, 1.30), 'wavy plate': (1.35, 1.6, 0.95, 1.15), 'offset-strip plate': (2.0, 3.5, 0.75, 1.40)}   # (j mult forced, f mult forced, natural choke, liquid mult) ASSUMED public compact-HX orders

def _fin_q69(shape, mode, band, H, t, S, pat=(0.0, 0.0), eps=0.05, k=200.0, dT=20.0, L=0.10):
    """W per m2 of footprint at dT; returns (q, pumping W/m2 or 0, fin mass kg/m2, h)."""
    kf, af, he = _perf69(t, pat); kk = k * kf; plate = shape not in ('pin round', 'pin hex', 'hex honeycomb'); p = S + t
    if shape == 'hex honeycomb':   # across-flats duct S, wall t
        A_cell = _m69.sqrt(3) / 2 * (S + t) ** 2; area_fin = 2 * _m69.sqrt(3) * S * H / A_cell; solid = 1 - (_m69.sqrt(3) / 2 * S ** 2) / A_cell; floor = 1 - solid
    elif plate:
        area_fin = 2 * H / p; solid = t / p; floor = S / p
    else:
        P = p; sq = P * P; d = t
        if shape == 'pin hex': per = 6 * d / _m69.sqrt(3); Apin = 3 * _m69.sqrt(3) / 2 * (d / _m69.sqrt(3)) ** 2
        else: per = _m69.pi * d; Apin = _m69.pi * d * d / 4
        area_fin = per * H / sq; solid = Apin / sq; floor = 1 - solid
    kind = 'plate' if (plate or shape == 'hex honeycomb') else 'pin'
    pump = 0.0
    if mode == 'natural':
        mult = 1.0
        if shape == 'plate (horizontal orientation)': mult = 8.0 / 15.0
        elif shape in _FM69: mult = _FM69[shape][2]
        gapS = S * (0.7 if shape == 'hex honeycomb' else (0.8 if not plate else 1.0)) if not plate else S
        h = _h_nat69(max(gapS, 1e-4), L, dT) * mult * band * he * (0.8 if kind == 'pin' else 1.0) * (0.7 if shape == 'hex honeycomb' else 1.0)
    elif mode == 'forced':
        dP = band
        if shape == 'hex honeycomb':
            mu, rho = _AIR['mu'], _AIR['rho']; a_ = 0.5 * rho * 1.5; b_ = 30.1 * mu * L / S ** 2; U = (-b_ + _m69.sqrt(b_ * b_ + 4 * a_ * dP)) / (2 * a_); h = 3.35 * _AIR['k'] / S * the owner; Uinf = U * floor
        elif plate:
            jm, fm = (_FM69[shape][0], _FM69[shape][1]) if shape in _FM69 else (1.0, 1.0)
            U = _solve_plate_forced69(S, L, dP, fm); h = _h_plate_forced69(S, L, U) * jm * the owner; Uinf = U * S / p
        else:
            P = p; lo, hi = 1e-4, 60.0
            for _ in range(60):
                Uc = 0.5 * (lo + hi); Um = Uc * P / (P - t); Re = _AIR['rho'] * Um * t / _AIR['mu']; Eu = 1.2 * Re ** -0.16; dpc = (L / P) * Eu * 0.5 * _AIR['rho'] * Um ** 2
                lo, hi = (Uc, hi) if dpc < dP else (lo, Uc)
            Uc = 0.5 * (lo + hi); Um = Uc * P / (P - t); Re = _AIR['rho'] * Um * t / _AIR['mu']; Nu = 1.04 * Re ** 0.4 * _AIR['Pr'] ** 0.36
            h = Nu * _AIR['k'] / t * (0.95 if shape == 'pin hex' else 1.0) * the owner; Uinf = Uc
        pump = Uinf * dP; mdot_cp = _AIR['rho'] * _AIR['cp'] * Uinf
    elif mode == 'fixed_h':   # stationary gel / given film: h = band, conduction-only
        h = band
    else:   # liquid-immersed natural convection in a stirred / large bath (bulk isothermal): band = fluid-class name
        mult = _FM69[shape][3] if shape in _FM69 else (8.0 / 15.0 if shape == 'plate (horizontal orientation)' else 1.0)
        gapS = max(S * (0.7 if shape == 'hex honeycomb' else 1.0), 1e-4)
        h = _h_nat69(gapS, L, dT, _FLU69[band]) * mult * he * (0.8 if kind == 'pin' else 1.0) * (0.7 if shape == 'hex honeycomb' else 1.0)
    et = _fin_eff69(h, kk, t, H, kind)
    q = dT * (floor * h + area_fin * af * h * et)
    if mode == 'forced':   # air heat-up: effectiveness limit q <= mdot cp dT (1 - exp(-NTU)), NTU = (q/dT)/(mdot cp)
        q = mdot_cp * dT * (1 - _m69.exp(-(q / dT) / mdot_cp))
    # radiation (air modes): apparent emissivity of the slot
    if mode in ('natural', 'forced'):
        hr = 4 * _SIG * 310.0 ** 3; ea = eps / (eps + (1 - eps) * S / (S + 2 * H)); q += ea * hr * dT * (0.5 * (1 + et))
    mass = _RHO_AL * solid * H * (1 - (pat[1] if pat[1] > 0 else 0.0))
    return q, pump, mass, h

def _grid69:
    for shape in _SHAPES69:
        for H in (0.010, 0.020, 0.040, 0.060):
            for t in ((0.0003, 0.0006, 0.001, 0.0015, 0.0025) if shape not in ('pin round', 'pin hex') else (0.001, 0.0015, 0.0025, 0.004)):
                for S in (0.001, 0.002, 0.003, 0.004, 0.006, 0.008, 0.012):
                    yield shape, H, t, S

_MODES69 = {'natural air': ('natural', (0.7, 1.0, 1.3)), 'forced air': ('forced', (10.0, 30.0, 100.0)), 'liquid-immersed': ('liquid', ('mineral-oil class', 'dielectric-fluorinated class', 'water'))}

def fin_shape_size_sweep_t3269u(dT=20.0, L=0.10, pats=((0.0, 0.0), (2e-4, 0.05), (5e-4, 0.10), (1e-3, 0.20)), top=3):
    """ pick ' (SC--4 black perforated fin). Sweep per m2 of footprint at 20 K, aluminium k = 200 (Cu / graphite kept as modes), flow length 0.1 m:
    SHAPES: plate (rectangular, stretched vertical), plate (horizontal orientation,  record x 8/15), round pin, hex pin, hex honeycomb (the hexagon), louvered, wavy, offset-strip plates.
    SIZES: fin height 10 / 20 / 40 / 60 mm; thickness 0.3-2.5 mm (pins 1-4 mm dia); gap 1-12 mm; PINHOLES none / 0.2 mm @ 5 %% / 0.5 mm @ 10 %% / 1 mm @ 20 %%; emissivity 0.05 (bare) vs 0.9 (black).
    MODES / worst-mid-best: natural air (x1.0 / 1.0 / 1.3 correlation band; Bar-Cohen-Rohsenow channel law); forced air (fan pressure 10 / 30 / 100 Pa, laminar channel + entrance loss, Teertstra Nu; pins Zukauskas-type Nu and Euler); liquid-immersed single-phase natural convection in a stirred bath (Bar-Cohen-Rohsenow with fluid classes mineral-oil / dielectric-fluorinated / water, public typical properties, ASSUMED).
    ASSUMED: compact-fin multipliers (louver j 1.7, f 2.2; wavy 1.35 / 1.6; offset-strip 2.0 / 3.5, natural choke 0.9 / 0.95 / 0.75), perforation = ligament conduction loss + lost area + a small boundary-layer gain (1 + phi/2) with NO through-flow between parallel channels (no pressure difference), hex pins x0.95. Objectives: (A) max W/m2; (B) max W per kg of fin (mass per m2 of footprint); (C) forced: W per pumping watt. Constraints H <= 60 mm, gap >= 1 mm, t >= 0.3 mm."""
    res = {}
    for mname, (mode, bands) in _MODES69.items:
        out = {'worst': None, 'mid': None, 'best': None}
        for bi, bn in enumerate(('worst', 'mid', 'best')):
            band = bands[bi]; best_q = None; best_s = None; allr = []
            for shape, H, t, S in _grid69:
                for pat in pats:
                    for eps in ((0.05, 0.9) if mode != 'liquid' else (0.05,)):
                        q, pump, mass, h = _fin_q69(shape, mode, band, H, t, S, pat, eps, 200.0, dT, L)
                        allr.append((q, q / mass if mass > 0 else 0, q / pump if pump > 0 else 0, shape, H, t, S, pat, eps, pump, mass, h))
            by_q = max(allr, key=lambda r: r[0]); by_m = max([r for r in allr if r[0] >= 0.5 * by_q[0]], key=lambda r: r[1]); by_p = max([r for r in allr if r[0] >= 0.5 * by_q[0]], key=lambda r: r[2]) if mode == 'forced' else None
            # best per shape (by q)
            per = {}
            for r in allr:
                if r[3] not in per or r[0] > per[r[3]][0]: per[r[3]] = r
            out[bn] = {'by_q': by_q, 'by_mass': by_m, 'by_pump': by_p, 'per_shape': {k: (round(v[0]), v[4] * 1e3, v[5] * 1e3, v[6] * 1e3, v[7], v[8]) for k, v in per.items}, 'n_designs': len(allr)}
        res[mname] = out
    def fmt(r): return '%s H %.0f mm t %.2g mm gap %.0f mm, holes %s, eps %.2f -> %.0f W/m2 (%.1f kW/kg)' % (r[3], r[4] * 1e3, r[5] * 1e3, r[6] * 1e3, 'none' if r[7][1] == 0 else '%.1f mm @ %.0f%%' % (r[7][0] * 1e3, 100 * r[7][1]), r[8], r[0], r[1] / 1e3)
    mid = {m: res[m]['mid']['by_q'] for m in res}
    RANK69 = ' | '.join('%s: %s' % (m, ' > '.join('%s %.0f' % (k.split(' (')[0] if k.startswith('plate (rect') else k, v[0]) for k, v in sorted(res[m]['mid']['per_shape'].items, key=lambda kv: -kv[1][0]))) for m in res)
    n_nat = res['natural air']['mid']['n_designs']
    verdict = ('Fin sweep (%d designs x 3 bands x 3 modes): BEST per cooling mode at the MID band (max W per m2 of footprint at 20 K): NATURAL AIR: %s; FORCED AIR (30 Pa): %s; LIQUID-IMMERSED (dielectric-fluorinated class): %s. '
               'Worst / mid / best W per m2: natural %.0f / %.0f / %.0f, forced %.0f / %.0f / %.0f, liquid %.0f / %.0f / %.0f. '
               'Best per kg (mid): natural %s; forced %s; liquid %s. '
               'Sizes: in natural air the optimum gap tracks the chimney (a few mm; thin fins, tall); forced air wants a small gap and the shortest-path interrupted shapes if the fan has pressure; liquid wants the tallest, thinnest, closest fins the grid allows (H 60 mm, gap 1-2 mm: grid-edge limited, so the true optimum is beyond the allowed H and gap; shape matters less because eta falls). SHAPE RANKING (mid, best size each, W/m2): %s '
               'Pinholes do NOT help a fin between parallel channels (no pressure difference to drive flow; ligament loss and lost area win); they only help a vented wall (see black_perforated_fin_). Black (eps 0.9) helps natural air, most on shallow fins. All numbers are model results with ASSUMED correlations, bench test needed.') % (
        n_nat, fmt(mid['natural air']), fmt(mid['forced air']), fmt(mid['liquid-immersed']),
        res['natural air']['worst']['by_q'][0], res['natural air']['mid']['by_q'][0], res['natural air']['best']['by_q'][0],
        res['forced air']['worst']['by_q'][0], res['forced air']['mid']['by_q'][0], res['forced air']['best']['by_q'][0],
        res['liquid-immersed']['worst']['by_q'][0], res['liquid-immersed']['mid']['by_q'][0], res['liquid-immersed']['best']['by_q'][0],
        fmt(res['natural air']['mid']['by_mass']), fmt(res['forced air']['mid']['by_mass']), fmt(res['liquid-immersed']['mid']['by_mass']), RANK69)
    return {**_W69(round(mid['natural air'][0]), round(mid['forced air'][0]), round(mid['liquid-immersed'][0]), 'W per m2 of footprint at 20 K, best fin by cooling mode at the MID band (worst: natural air; mid: forced air 30 Pa; best: liquid-immersed dielectric class)', verdict,
        'correlations Bar-Cohen-Rohsenow / Teertstra / Zukauskas-type; compact-fin multipliers and perforation effects ASSUMED; no measured parts; bench test'), 'modes': {m: {b: {'by_q': list(res[m][b]['by_q']), 'by_mass': list(res[m][b]['by_mass']), 'by_pump': list(res[m][b]['by_pump']) if res[m][b]['by_pump'] else None, 'per_shape': res[m][b]['per_shape']} for b in ('worst', 'mid', 'best')} for m in res}}

def black_perforated_fin_t3269u(dT=20.0, dp_Pa=(10.0, 50.0, 100.0), h_nat=15.0, t_mm=2.0):
    """Pick 4 itself (SC--4 'black perforated fin: a black pinhole-vented plate fin for the tunnel wall: radiation plus through-flow in one skin'). Two uses compared.
    (A) FIN BETWEEN PARALLEL CHANNELS: black and holes change q by the sweep's model (holes cost conduction + area, gain little: no pressure difference across the fin).
    (B) VENTED TUNNEL WALL / WALL FIN with a pressure difference across it (fan or train air piston at 10 / 50 / 100 Pa): through-flow q = rho cp phi v dT_air (dT_air = 10 K ASSUMED) with the exact laminar + orifice series law, plus the wall film h_nat and radiation; black eps 0.05 -> 0.9 at 310 K.
    Four skins: plain bare; black; perforated bare (0.2 mm @ 5 %%, the no-compromise window); black + perforated. Metric: W per m2 of wall."""
    sw = fin_shape_size_sweep_t3269u
    hr = 4 * _SIG * 310.0 ** 3
    skins = {}
    for nm, eps, phi, d in (('plain bare', 0.05, 0.0, 0.2e-3), ('black', 0.9, 0.0, 0.2e-3), ('perforated bare (0.2 mm @ 5 %)', 0.05, 0.05, 0.2e-3), ('BLACK + PERFORATED (pick 4)', 0.9, 0.05, 0.2e-3)):
        row = {}
        for dp in dp_Pa:
            q_film = (h_nat + hr * eps) * dT
            q_thru = 0.0
            if phi > 0:
                v = _vent_v_t3267u(dp, d, t_mm * 1e-3); q_thru = _AIR['rho'] * _AIR['cp'] * phi * v * 10.0
            row[dp] = round(q_film + q_thru, 1)
        skins[nm] = row
    # fin-between-channels effect from the sweep (mid natural air, best plate vs best black perforated)
    nat = sw['modes']['natural air']['mid']
    plain = max((v for v in nat['per_shape'].values), key=lambda x: x[0])
    ratio = skins['BLACK + PERFORATED (pick 4)'][50.0] / skins['plain bare'][50.0]
    return {**_W69(skins['BLACK + PERFORATED (pick 4)'][10.0], skins['BLACK + PERFORATED (pick 4)'][50.0], skins['BLACK + PERFORATED (pick 4)'][100.0], 'W per m2 of wall for the black perforated skin at 10 / 50 / 100 Pa (plain bare wall: %.0f W/m2)' % skins['plain bare'][50.0],
        'BLACK PERFORATED FIN / SKIN: as a VENTED TUNNEL WALL it carries %.0f / %.0f / %.0f W/m2 at 10 / 50 / 100 Pa vs %.0f for the plain bare wall (x%.1f at 50 Pa); the black coat alone adds %.0f W/m2 (radiation, a fixed add), the 0.2 mm @ 5 %% perforation adds %.0f / %.0f / %.0f W/m2 of through-flow but ONLY with a pressure difference (fan or air piston) and a pumping cost. As a FIN BETWEEN PARALLEL CHANNELS the holes do not help (see the sweep: no pressure difference); there the black coat helps natural air and the holes slightly hurt. So pick 4 is right for a VENTED WALL SKIN, and the best FIN is chosen from the sweep. Black walls never go in the light path.'
        % (skins['BLACK + PERFORATED (pick 4)'][10.0], skins['BLACK + PERFORATED (pick 4)'][50.0], skins['BLACK + PERFORATED (pick 4)'][100.0], skins['plain bare'][50.0], ratio, skins['black'][50.0] - skins['plain bare'][50.0], skins['perforated bare (0.2 mm @ 5 %)'][10.0] - skins['plain bare'][10.0], skins['perforated bare (0.2 mm @ 5 %)'][50.0] - skins['plain bare'][50.0], skins['perforated bare (0.2 mm @ 5 %)'][100.0] - skins['plain bare'][100.0]),
        'film + radiation + exact orifice / laminar series; dT_air, phi, d ASSUMED; bench test'), 'skins': {k: {str(a): b for a, b in v.items} for k, v in skins.items}}

def fin_his_ways_composite_t3269u(dT=20.0, h_cp=(800.0, 2000.0, 5000.0), k_gel=(0.5, 1.0, 3.0), h_out=(8.0, 15.0, 100.0), gap=2e-3):
    """- fin ways re-run with the SWEEP-best fins: (1) underneath cold plate (equiv. h 800 / 2000 / 5000); (2) BOTH SIDES = cold plate + best top fins (natural / forced); (3) GEL or WATER ENCASING: fins in a gel of conductivity 0.5 / 1 / 3 W/mK (equivalent h = k / (gap / 2)), in series with the outside film of the case (8 / 15 / 100 W/m2K): the outside film decides; (4) liquid-immersed best fins + underneath plate. Worst / mid / best = band index."""
    sw = fin_shape_size_sweep_t3269u['modes']
    out = {}
    for i, bn in enumerate(('worst', 'mid', 'best')):
        qn = sw['natural air'][bn]['by_q'][0]; qf = sw['forced air'][bn]['by_q'][0]; ql = sw['liquid-immersed'][bn]['by_q'][0]
        qcp = h_cp[i] * dT
        hg = k_gel[i] / (gap / 2.0)
        # best plate fin inside gel: reuse liquid-mode correlation with h_free = hg, S_c = gap
        qg, _, _, _ = _fin_q69('plate (rect, stretched vertical)', 'fixed_h', hg, 0.04, 0.001, 0.003, (0.0, 0.0), 0.05, 200.0, dT)
        q_enc = 1.0 / (1.0 / max(qg, 1e-9) + 1.0 / (h_out[i] * dT))
        out[bn] = {'underneath cold plate': qcp, 'top fins natural': qn, 'top fins forced (30 Pa class)': qf, 'BOTH SIDES cold plate + natural fins': qcp + qn, 'BOTH SIDES cold plate + forced fins': qcp + qf, 'liquid-immersed best fins': ql, 'BOTH SIDES + liquid-immersed fins': qcp + ql, 'gel / water encased + outside film (series)': q_enc, 'gel encased inside only (no outside film)': qg}
    best = max(out['mid'], key=out['mid'].get)
    return {**_W69(round(out['worst']['BOTH SIDES cold plate + natural fins']), round(out['mid']['BOTH SIDES cold plate + natural fins']), round(out['best']['BOTH SIDES cold plate + natural fins']), 'W per m2 of base, BOTH SIDES (cold plate underneath + best natural-air fins on top), worst / mid / best',
        'The fin ways with the sweep-best fins (mid): underneath cold plate %.0f W/m2; top natural fins %.0f; BOTH SIDES %.0f (cold plate + natural fins) / %.0f (+ forced fins) / %.0f (+ liquid-immersed fins, best: %s); gel / water ENCASED fins reach %.0f W/m2 inside but only %.0f once the outside film (15 W/m2K natural) is in series: the outside film decides, so gel encasing needs forced air or a liquid loop outside the case. design rule "instead of or with fins" holds: with fins when the outside is air, instead of fins only when the medium itself reaches a cold plate or loop.'
        % (out['mid']['underneath cold plate'], out['mid']['top fins natural'], out['mid']['BOTH SIDES cold plate + natural fins'], out['mid']['BOTH SIDES cold plate + forced fins'], out['mid']['BOTH SIDES + liquid-immersed fins'], best, out['mid']['gel encased inside only (no outside film)'], out['mid']['gel / water encased + outside film (series)']),
        'composes sweep results with ASSUMED cold-plate / gel / outside-film bands'), 'rows': out, 'best_mid': best}

def picks_combined_t3269u(n_sites=1):
    """SC--1..6 combined ( 'yes' x6): (1) frequency-split stabilizer = hybrid gyro + pilot with a local loop (pilot_feedback_sensors both-ends Tb/s); (2) dot-count ledger capsule (metering steps); (3) lane edge on the carrier rows, ceiling first (ceiling-strip x + y); (4) black perforated fin (vented-wall W/m2 and sweep-best fin); (5) water-jacket light tube (annular transmission at 1.55 um); (6) three-stage latch ladder (strip + diverse pair + big/small pilot, P(fail to seal)).
    Combined Tb/s = both-ends pilot-loop Tb/s x (ceiling x + y / best pure-light 1.0) x water-jacket transmission over one 20 mm body; P(fail to seal) = beta q_pilot + product of the three stage failure probabilities (common-cause beta 10 / 5 / 1 %%, q stage values from the latch sim); thermal W/m2 from the sweep. Worst / mid / best = the three cases of each source sim; no over-unity (all factors <= 1 except the pilot loop that recovers pointing loss)."""
    pf = pilot_feedback_sensors_t3267u; ls = light_strip_layouts_t3267u; cb = clear_body_encase_t3267u; lt = latch_shapes_sizes_materials_t3267u; cd = capsule_dots_energy_t3267u
    rel = lt['reliability_pct']; qs = rel['strip array (>=80 % must close)'] / 100; qd = rel['diverse pair'] / 100; qb = rel['BIG+SMALL pilot (small fails -> big stays shut, ASSUMED 10x better)'] / 100
    betas = (0.10, 0.05, 0.01);     out = []
    for i, bn in enumerate(('worst', 'mid', 'best')):
        tb = (pf['worst'], pf['mid'], pf['best'])[i]; lay = (min(ls['worst'], ls['mid'], ls['best'], 1.0), min(ls['mid'], 1.0), 1.0)[i]   # lattice tolerance ~5 %: never above 1.0
        T = (cb['mid'], cb['best'], cb['best'])[i]   # worst: 100 um thin coat; mid / best: annular jacket (clear_body_encase_)
        comb = tb * lay * T
        pfail = betas[i] * qb + qs * qd * qb
        out.append({'case': bn, 'Tbps_pilot_loop': tb, 'lane_layout_factor': round(lay, 3), 'jacket_T': T, 'Tbps_combined': round(comb, 3), 'P_fail_to_seal': pfail})
    return {**_W69(out[0]['Tbps_combined'], out[1]['Tbps_combined'], out[2]['Tbps_combined'], 'combined Tb/s of picks 1 + 3 + 5 (worst / mid / best); picks 2, 4, 6 add metering, cooling and sealing',
        'Picks 1-6 combined (mid): pilot loop %.2f Tb/s x lane layout %.3f x jacket %.2f = %.2f Tb/s (worst %.2f, best %.2f); the ledger (pick 2) adds metering %s without changing throughput; the latch ladder (pick 6) cuts P(fail to seal) to %.1e (mid; single latch 5 %%), dominated by the common-cause term; the black perforated fin (pick 4) adds cooling, see the fin sims. Every pick keeps its options selectable (see picks_modes_). No energy is created.'
        % (out[1]['Tbps_pilot_loop'], out[1]['lane_layout_factor'], out[1]['jacket_T'], out[1]['Tbps_combined'], out[0]['Tbps_combined'], out[2]['Tbps_combined'], '(0.023 % steps, mid)', out[1]['P_fail_to_seal']),
        'product of source sims; cases are the source sims worst / mid / best; common-cause betas ASSUMED'), 'cases': out}

def picks_modes_t3269u:
    """Keep ALL options as selectable modes for the six picks (the standing rule: never drop an either/or)."""
    M = {'PICK--1 stabilizer': 'rigid / spring / passive gyro / self-righting / active gyro + FSM / solid-state / HYBRID fast gyro + slow pilot (+ local receiver loop; radio for housekeeping only)',
         'PICK--2 dot ledger': 'bulk fill / dots as energy claim (OPEN break-even g) / dots as count ledger / both',
         'PICK--3 lane edge': 'ceiling / floor / one side / both sides / top + bottom / ring / centre column / + / x / rotated; edge on lattice rows or free',
         'PICK--4 black perforated fin': 'plate (vertical / horizontal) / round pin / hex pin / hex honeycomb / louvered / wavy / offset-strip; bare vs black; no holes vs 0.2 / 0.5 / 1 mm pinholes; natural / forced / liquid-immersed; both sides; gel / water encased; Al / Cu / graphite',
         'PICK--5 water jacket tube': 'full fill / thin coat / annular jacket / clear gel core + jacket / fluorinated swap-in; 0.85 um vs 1.55 um',
         'PICK--6 latch ladder': 'single / pair / vote / DBB / diverse; strips / ball / gate / iris / pinch / snap-gate / big + small pilot; metal / PTFE / elastomer / ceramic / the unmade'}
    return {**_W69(len(M), len(M), len(M), 'pick families with all options kept as selectable modes', 'All %d pick families keep every option selectable; none dropped.' % len(M), 'list'), 'modes': M}

def adopt_everywhere_t3269u:
    M = {'PICK--1': 'gyro_stabilizer_options_ + pilot_feedback_sensors_ + picks_combined_', 'PICK--2': 'capsule_dots_energy_ + picks_combined_', 'PICK--3': 'light_strip_layouts_ + picks_combined_',
         'PICK--4': 'fin_shape_size_sweep_ + black_perforated_fin_ + fin_his_ways_composite_ + pinhole_vent_cool_speed_', 'PICK--5': 'clear_body_encase_ + picks_combined_', 'PICK--6': 'latch_shapes_sizes_materials_ + picks_combined_'}
    return {**_W69(len(M), len(M), len(M), 'picks mapped to sims', '%d picks mapped; every pick has at least one sim.' % len(M), 'registry map'), 'map': M}
