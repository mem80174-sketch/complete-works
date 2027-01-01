
# ===== : selected SC--4 (deep thin liquid fin sweep) + "" =====
import math as _m73
_W73 = W
_LIQ73 = {'oil (mineral-oil class)': dict(k=0.13, rho=850.0, nu=1.0e-5, cp=1900.0, beta=7e-4, al=8e-8), 'dielectric (fluorinated class)': dict(k=0.065, rho=1700.0, nu=7e-7, cp=1100.0, beta=1.3e-3, al=3.3e-8), 'water': dict(k=0.60, rho=1000.0, nu=7e-7, cp=4180.0, beta=3e-4, al=1.5e-7)}
_NATNAME73 = {'oil (mineral-oil class)': 'mineral-oil class', 'dielectric (fluorinated class)': 'dielectric-fluorinated class', 'water': 'water'}
_MAT73 = {'Al': (200.0, 2700.0), 'Cu': (390.0, 8960.0)}
_PUMP73 = (2e3, 1e4, 5e4)    # worst / mid / best pump pressure budget over the 0.1 m flow length, Pa (ASSUMED pump classes)

def _rect_fre_nu73(al):
    """Shah-London rectangular duct, al = short/long side: Darcy fRe and constant-wall-T Nu."""
    fre = 96.0 * (1 - 1.3553 * al + 1.9467 * al ** 2 - 1.7012 * al ** 3 + 0.9564 * al ** 4 - 0.2537 * al ** 5)
    nu = 7.541 * (1 - 2.610 * al + 4.970 * al ** 2 - 5.119 * al ** 3 + 2.702 * al ** 4 - 0.548 * al ** 5)
    return fre, nu

def _quad_U73(a, b, dP):
    return (-b + _m73.sqrt(b * b + 4 * a * dP)) / (2 * a)

def _dev_nu73(Nu_inf, Dh, L, Re, Pr):
    Gz = (Dh / L) * Re * Pr
    return Nu_inf + 0.03 * Gz / (1 + 0.016 * Gz ** (2.0 / 3.0))

def _pin_Eu73(Re):
    return 12.0 * Re ** -0.6 + 0.35      # ASSUMED continuous bank Euler per row (Zukauskas-order)

def _fin_eff_gen73(h, k, per, A, H):
    m = _m73.sqrt(h * per / (k * A)); x = m * H
    return _m73.tanh(x) / x if x > 1e-9 else 1.0

def _liq_q73(shape, fl, dP, H, t, S, mat='Al', pat=(0.0, 0.0), wall=False, dT=20.0, L=0.10):
    """W per m2 of footprint at dT, PUMPED liquid at a pump pressure budget dP over the flow length L.
    Returns (q, pump W/m2, dP_used Pa, fin mass kg/m2, U m/s). wall = perforated fins separate supply / return channels (pressure difference across the fin)."""
    f = _LIQ73[fl]; k, rho_s = _MAT73[mat]; rho, nu, kf_, cp = f['rho'], f['nu'], f['k'], f['cp']; mu = rho * nu; Pr = nu / f['al']
    d_h, phi = pat
    FM = {'louvered plate': (1.7, 2.2), 'wavy plate': (1.35, 1.6), 'offset-strip plate': (2.0, 3.5)}
    plate_like = shape in ('plate (stretched vertical rect duct)', 'louvered plate', 'wavy plate', 'offset-strip plate')
    if plate_like:
        p = S + t; fre, nui = _rect_fre_nu73(min(S, H) / max(S, H)); Dh = 2 * S * H / (S + H); jm, fm = FM.get(shape, (1.0, 1.0))
        floor = S / p; area_fin = 2 * H / p; solid = t / p; opn = S / p
        kk = k; af = 1.0; the owner = 1.0
        if phi > 0:
            ph = d_h * _m73.sqrt(_m73.pi / (2 * _m73.sqrt(3) * phi)); kk = k * max(0.05, 1 - d_h / ph); af = 1 - phi; the owner = 1 + 0.5 * phi
            solid *= (1 - phi)
        a_ = 0.5 * rho * 1.5; b_ = fre * fm * mu * L / (2 * Dh ** 2)
        if not wall:
            U = _quad_U73(a_, b_, dP); Re = U * Dh / nu; Nu = _dev_nu73(nui, Dh, L, Re, Pr) * jm * the owner; h = Nu * kf_ / Dh; dPu = dP
            q_flow_cap = rho * cp * U * opn * (H / L)
        else:
            # perforated plates between supply and return channels: ALL flow crosses the holes; channel loss in series (distributed, 1/3 law)
            if phi <= 0: return 0.0, 0.0, 0.0, 0.0, 0.0
            a_h = 0.5 * rho / 0.36; b_h = 32 * mu * t / d_h ** 2 + 4 * mu * phi * L ** 2 / S ** 3   # hole laminar + supply channel
            v = _quad_U73(a_h, b_h, dP); dPu = dP
            NTU = 5.0 * kf_ * (4 * t / d_h) / (d_h * rho * cp * v) if v > 0 else 99
            h_hole = phi * rho * cp * v * (1 - _m73.exp(-NTU)); h_surf = nui * kf_ / Dh; h = h_surf + h_hole / max(af, 1e-3)
            U = v * phi * L / S   # mean supply-channel velocity
            q_flow_cap = rho * cp * v * phi * (H / p) * (1.0)
            pump = v * phi * (H / p) * dP
        et = _fin_eff_gen73(h, kk, 2.0, t, H) if True else 1.0
        # plate fin: m = sqrt(2h/(k t))
        m = _m73.sqrt(2 * h / (kk * t)); x = m * H; et = _m73.tanh(x) / x
        q = dT * (floor * h + area_fin * af * h * et)
        if not wall: pump = U * opn * (H / L) * dP
        q = q_flow_cap * dT * (1 - _m73.exp(-q / dT / q_flow_cap)) if q_flow_cap > 0 else 0.0
        mass = rho_s * solid * H
        return q, pump, dPu, mass, U
    if shape == 'hex honeycomb (the hex lattice)':
        Dh = S; A_cell = _m73.sqrt(3) / 2 * (S + t) ** 2; area_fin = 2 * _m73.sqrt(3) * S * H / A_cell; solid = 1 - (_m73.sqrt(3) / 2 * S ** 2) / A_cell; opn = 1 - solid
        U = _quad_U73(0.5 * rho * 1.5, 60.2 * mu * L / (2 * Dh ** 2), dP); Re = U * Dh / nu; h = _dev_nu73(3.35, Dh, L, Re, Pr) * kf_ / Dh
        m = _m73.sqrt(2 * h / (k * t)); x = m * H; et = _m73.tanh(x) / x
        q = dT * (opn * h + area_fin * h * et); cap = rho * cp * U * opn * (H / L); q = cap * dT * (1 - _m73.exp(-q / dT / cap))
        return q, U * opn * (H / L) * dP, dP, rho_s * solid * H, U
    if shape in ('pin round', 'pin hex (the hex)', 'pin elliptical'):
        d = t
        if shape == 'pin elliptical': PT, PL = S + d, S + 2 * d; per = 4.84 * d; Ap = _m73.pi * d * d / 2; Eum, Num = 0.6, 0.9; dd = d
        elif shape == 'pin hex (the hex)': PT = PL = S + d; per = 6 * d / _m73.sqrt(3); Ap = 3 * _m73.sqrt(3) / 2 * (d / _m73.sqrt(3)) ** 2; Eum, Num = 1.05, 0.95; dd = d
        else: PT = PL = S + d; per = _m73.pi * d; Ap = _m73.pi * d * d / 4; Eum, Num = 1.0, 1.0; dd = d
        rows = max(1.0, L / PL); opn = 1 - dd / PT; sq = PT * PL
        lo, hi = 1e-6, 50.0
        for _ in range(50):
            Uc = 0.5 * (lo + hi); Um = Uc / max(opn, 1e-3); Re = Um * dd / nu; dpc = rows * Eum * _pin_Eu73(Re) * 0.5 * rho * Um ** 2
            lo, hi = (Uc, hi) if dpc < dP else (lo, Uc)
        Uc = 0.5 * (lo + hi); Um = Uc / max(opn, 1e-3); Re = Um * dd / nu
        Nu = (0.9 * Re ** 0.4 if Re <= 100 else 0.52 * Re ** 0.5) * Pr ** 0.36 * Num; Nu = max(Nu, 2.0); h = Nu * kf_ / dd
        et = _fin_eff_gen73(h, k, per, Ap, H); area_fin = per * H / sq; solid = Ap / sq; floor = 1 - solid
        q = dT * (floor * h + area_fin * h * et); cap = rho * cp * Uc * opn * (H / L); q = cap * dT * (1 - _m73.exp(-q / dT / cap))
        return q, Uc * opn * (H / L) * dP, dP, rho_s * solid * H, Uc
    if shape == 'gyroid TPMS sheet lattice':
        a = S; sf = min(0.6, 3.09 * t / a); eps = 1 - sf; Av = 3.09 / a; Dh = 4 * eps / Av
        U = _quad_U73(0.5 * rho * 1.5 / eps ** 2, 110.0 * mu * L / (eps * 2 * Dh ** 2) , dP); Re = U * Dh / (eps * nu); h = 7.5 * kf_ / Dh
        keff = 0.5 * sf * k; m = _m73.sqrt(h * Av / keff); q = dT * keff * m * _m73.tanh(m * H)
        cap = rho * cp * U * H / L; q = cap * dT * (1 - _m73.exp(-q / dT / cap))
        return q, U * (H / L) * dP, dP, rho_s * sf * H, U
    if shape == 'open-cell metal foam':
        dp_ = S; eps = 1 - t; G = 1 - _m73.exp(-(1 - eps) / 0.04); dl = 1.18 * dp_ * _m73.sqrt((1 - eps) / (3 * _m73.pi)) / G
        Av = 3 * _m73.pi * dl / (0.59 * dp_) ** 2 * G; Kp = 0.00073 * (1 - eps) ** -0.224 * (dl / dp_) ** -1.11 * dp_ ** 2; Cf = 0.00212 * (1 - eps) ** -0.132 * (dl / dp_) ** -1.63
        U = _quad_U73(rho * Cf / _m73.sqrt(Kp), mu * L / Kp / 1.0, dP) if False else _quad_U73(rho * Cf * L / _m73.sqrt(Kp), mu * L / Kp, dP)
        Re = U * dl / (eps * nu); Nu = max(0.52 * Re ** 0.5 * Pr ** 0.37, 2.0); h = Nu * kf_ / dl
        keff = 0.7 * (1 - eps) * k; m = _m73.sqrt(h * Av / keff); q = dT * keff * m * _m73.tanh(m * H)
        cap = rho * cp * U * H / L; q = cap * dT * (1 - _m73.exp(-q / dT / cap))
        return q, U * (H / L) * dP, dP, rho_s * (1 - eps) * H, U
    raise ValueError(shape)

_SH73 = ['plate (stretched vertical rect duct)', 'louvered plate', 'wavy plate', 'offset-strip plate', 'hex honeycomb (the hex lattice)', 'pin round', 'pin hex (the hex)', 'pin elliptical', 'gyroid TPMS sheet lattice', 'open-cell metal foam']
_HS73 = (0.06, 0.08, 0.10, 0.15, 0.20, 0.30)
_SS73 = (1e-4, 2e-4, 3e-4, 5e-4, 7e-4, 9e-4)
_PLATE73 = ('plate (stretched vertical rect duct)', 'louvered plate', 'wavy plate', 'offset-strip plate')
_PATS73 = ((0.0, 0.0), (1e-4, 0.05), (2e-4, 0.10), (2e-4, 0.20))

def _tlist73(shape):
    if shape in _PLATE73: return (1e-4, 2e-4, 3e-4, 5e-4, 1e-3)
    if shape == 'hex honeycomb (the hex lattice)': return (1e-4, 2e-4, 3e-4, 5e-4)
    if shape.startswith('pin'): return (2e-4, 3e-4, 5e-4, 1e-3)
    if shape.startswith('gyroid'): return (1e-4, 1.5e-4, 2e-4, 3e-4)
    return (0.03, 0.05, 0.08, 0.12)   # foam: solid fraction

def _slist73(shape):
    if shape.startswith('gyroid'): return (6e-4, 9e-4, 1.2e-3, 1.5e-3)
    if shape.startswith('open-cell'): return (3e-4, 5e-4, 7e-4, 9e-4)
    return _SS73

def _designs73:
    for shape in _SH73:
        for H in _HS73:
            for t in _tlist73(shape):
                for S in _slist73(shape):
                    if shape in _PLATE73:
                        for pat in _PATS73:
                            if pat[0] > t: continue
                            for wall in ((False,) if pat[1] == 0 else (False, True)): yield shape, H, t, S, pat, wall
                    else: yield shape, H, t, S, (0.0, 0.0), False

def deep_thin_liquid_fin_sweep_t3273u(dT=20.0, L=0.10):
    """ pick 4 (SC--4) 'deep thin liquid fin sweep' + ''. W per m2 of FOOTPRINT at 20 K between base and inlet liquid, PUMPED liquid, flow length 0.1 m.
    SHAPES (10): plate / stretched vertical rectangle duct (Shah-London exact rectangular duct), louvered, wavy, offset-strip, hex honeycomb (the hex lattice), pin round / hex / elliptical, gyroid TPMS sheet lattice, open-cell metal foam.
    HOLES: none / 0.1 mm @ 5 % / 0.2 mm @ 10 % / 0.2 mm @ 20 % in plate-type fins, two cases: (1) NO pressure difference across the fin (parallel channels): ligament loss + lost area + small boundary-layer gain; (2) PRESSURE DIFFERENCE across the fin (supply / return channels, all flow crosses the holes, laminar hole + orifice + distributed supply-channel loss in series).
    SIZES: fin height 60 / 80 / 100 / 150 / 200 / 300 mm (above 60 mm); gaps 0.1-0.9 mm (all under 1 mm; gyroid cell 0.6-1.5 mm, foam pore 0.3-0.9 mm); wall 0.1-1 mm; Al (k 200) and Cu (k 390). FLUIDS: oil (mineral-oil class), dielectric (fluorinated class), water. PUMP classes worst / mid / best = 2 / 10 / 50 kPa over the flow length (ASSUMED).
    Fluid heat-up capped by the capacity rate (effectiveness law). Pump power = flow x dP per m2 of footprint. ASSUMED: compact-fin multipliers (louver j 1.7 f 2.2; wavy 1.35 / 1.6; offset 2.0 / 3.5), pin Euler, TPMS fRe 110 and Nu 7.5 and k_eff 0.5 sf k, foam Calmidi-Mahajan correlations (extrapolated), elliptical pin Eu x0.6 Nu x0.9. No measured parts; BENCH TEST."""
    res = {}
    for fl in _LIQ73:
        res[fl] = {}
        for mat in _MAT73:
            res[fl][mat] = {}
            for bi, bn in enumerate(('worst', 'mid', 'best')):
                dP = _PUMP73[bi]; best = None; per = {}; n = 0; allr = []
                for shape, H, t, S, pat, wall in _designs73:
                    q, pump, dPu, mass, U = _liq_q73(shape, fl, dP, H, t, S, mat, pat, wall, dT, L); n += 1
                    key = shape + (' + holes, ΔP across fin' if wall else (' + holes, no ΔP' if pat[1] > 0 else ''))
                    r = (q, pump, dPu, mass, shape, H, t, S, pat, wall, U)
                    if key not in per or q > per[key][0]: per[key] = r
                    allr.append(r)
                bq = max(allr, key=lambda r: r[0]); half = [r for r in allr if r[0] >= 0.5 * bq[0]]
                prac = [r for r in allr if r[7] >= 2e-4 and (r[6] >= 2e-4 or r[4].startswith('open'))]; res[fl][mat][bn] = {'practical': max(prac, key=lambda r: r[0]), 'by_q': bq, 'by_pump': max(half, key=lambda r: r[0] / max(r[1], 1e-12)), 'by_mass': max(half, key=lambda r: r[0] / max(r[3], 1e-12)), 'per_key': per, 'n': n}
    # natural (no pump) immersed, same families via the  liquid model (flow length 0.1 m), gaps < 1 mm and H > 60 mm, Al + Cu
    nat = {}
    for fl in _LIQ73:
        nat[fl] = {}
        for mat, (k, _) in _MAT73.items:
            bq = None
            for shape in ('plate (rect, stretched vertical)', 'pin round', 'pin hex', 'hex honeycomb', 'louvered plate', 'wavy plate', 'offset-strip plate'):
                for H in _HS73:
                    for t in ((3e-4, 5e-4, 1e-3) if not shape.startswith('pin') else (5e-4, 1e-3, 1.5e-3)):
                        for S in (1e-4, 3e-4, 5e-4, 9e-4, 1.5e-3, 3e-3):
                            q, _, ms, _h = _fin_q69(shape, 'liquid', _NATNAME73[fl], H, t, S, (0.0, 0.0), 0.05, k, dT, L)
                            if bq is None or q > bq[0]: bq = (q, shape, H, t, S)
            nat[fl][mat] = bq
    def fmt(r): return '%s H %.0f mm wall %.2g mm gap %.2g mm%s -> %.0f W/m2 at %.0f kPa, pump %.0f W/m2' % (r[4], r[5] * 1e3, r[6] * 1e3 if not r[4].startswith('open') else r[6], r[7] * 1e3, (', holes %.1f mm @ %.0f%% (%s)' % (r[8][0] * 1e3, 100 * r[8][1], 'ΔP across fin' if r[9] else 'no ΔP')) if r[8][1] > 0 else '', r[0], r[2] / 1e3, r[1])
    best_txt = []
    for fl in res:
        for mat in ('Al', 'Cu'):
            e = res[fl][mat]
            best_txt.append('%s %s: worst/mid/best %.0f / %.0f / %.0f W/m2 at 2 / 10 / 50 kPa; mid-best design: %s; PRACTICAL (gap and wall >= 0.2 mm) worst/mid/best %.0f / %.0f / %.0f, mid design: %s' % (fl, mat, e['worst']['by_q'][0], e['mid']['by_q'][0], e['best']['by_q'][0], fmt(e['mid']['by_q']), e['worst']['practical'][0], e['mid']['practical'][0], e['best']['practical'][0], fmt(e['mid']['practical'])))
    mid_best = max((res[fl][m]['mid']['by_q'][0] for fl in res for m in res[fl]))
    return {**_W73(round(max(res[fl]['Cu']['worst']['by_q'][0] for fl in res)), round(mid_best), round(max(res[fl]['Cu']['best']['by_q'][0] for fl in res)), 'W per m2 of footprint at 20 K: best design over fluids and materials at 2 / 10 / 50 kPa pump classes',
        'Deep thin pumped-liquid fin sweep (%d designs per case): ' % res['water']['Al']['mid']['n'] + ' || '.join(best_txt) + ' || NATURAL immersed (no pump, reference): ' + '; '.join('%s %s %.0f W/m2 (%s H %.0f mm gap %.2g mm)' % (fl, m, v[0], v[1].split(' (')[0], v[2] * 1e3, v[4] * 1e3) for fl, d in nat.items for m, v in d.items),
        'Shah-London duct, Zukauskas-type pins, Calmidi-Mahajan foam; compact-fin / TPMS / pin Euler / pump classes ASSUMED; bench test'), 'res': res, 'nat': nat}

def fin_holes_pressure_t3273u(dT=20.0, L=0.10):
    """Holes where a pressure difference exists vs where it does not, best plate-type fin per fluid (Al, mid pump class 10 kPa, H 60-200 mm, gap < 1 mm). Compares: no holes / holes in parallel channels (no dP across the fin) / holes in a supply-return wall (dP across the fin)."""
    out = {}
    for fl in _LIQ73:
        row = {}
        for nm, sel in (('no holes', lambda p, w: p[1] == 0), ('holes, no pressure difference', lambda p, w: p[1] > 0 and not w), ('holes, WITH pressure difference (wall flow)', lambda p, w: p[1] > 0 and w)):
            best = None
            for shape, H, t, S, pat, wall in _designs73:
                if shape not in _PLATE73 or not sel(pat, wall): continue
                q, pump, dPu, mass, U = _liq_q73(shape, fl, 1e4, H, t, S, 'Al', pat, wall, dT, L)
                if best is None or q > best[0]: best = (q, pump, shape, H, t, S, pat)
            row[nm] = best
        out[fl] = row
    gain = {fl: out[fl]['holes, no pressure difference'][0] / out[fl]['no holes'][0] for fl in out}; gain2 = {fl: out[fl]['holes, WITH pressure difference (wall flow)'][0] / out[fl]['no holes'][0] for fl in out}
    txt = ' | '.join('%s: no holes %.0f; holes no dP %.0f (x%.2f); holes WITH dP %.0f (x%.2f) W/m2' % (fl, out[fl]['no holes'][0], out[fl]['holes, no pressure difference'][0], gain[fl], out[fl]['holes, WITH pressure difference (wall flow)'][0], gain2[fl]) for fl in out)
    return {**_W73(round(min(gain2.values), 3), round(sum(gain2.values) / 3, 3), round(max(gain2.values), 3), 'ratio of best holed wall-flow fin to best plain fin (worst / mean / best over the three fluids)',
        'HOLES (10 kPa, Al): ' + txt + '. A hole only pays where it also lowers a bottleneck; with sub-mm channels the supply-channel loss in series usually dominates, so check the ratio per fluid.', 'laminar hole + orifice + 1/3-law supply channel; ASSUMED hole Nu 5; bench test'), 'rows': {fl: {k: (round(v[0]), round(v[1], 1), v[2], v[3] * 1e3, v[4] * 1e3, v[5] * 1e3, v[6]) for k, v in r.items} for fl, r in out.items}}

def thin_liquid_shape_rank_t3273u:
    """Per-shape ranking at the mid pump class (10 kPa), Al and Cu, per fluid (best over height / wall / gap / holes)."""
    sw = deep_thin_liquid_fin_sweep_t3273u['res']
    rank = {}
    for fl in sw:
        for mat in sw[fl]:
            per = {}
            for k, r in sw[fl][mat]['mid']['per_key'].items:
                base = k.split(' + ')[0]
                if base not in per or r[0] > per[base]: per[base] = r[0]
            rank[fl + ' ' + mat] = sorted(((round(v), k) for k, v in per.items), reverse=True)
    top = {k: v[0] for k, v in rank.items}
    return {**_W73(len(_SH73), len(_SH73), len(_SH73), 'shape families ranked per fluid and material', 'Shape rank at 10 kPa (W/m2): ' + ' || '.join('%s: ' % k + ' > '.join('%s %d' % (n.split(' (')[0], q) for q, n in v[:5]) for k, v in rank.items), 'sweep re-use'), 'rank': rank, 'top': {k: v for k, v in top.items}}

def sealed_choices_t3273u:
    C = [('SC--1', 'Complete-parts-and-assembly pass for PPA-14..18: build the five missing parts/assembly sections (parts table, sub-assemblies, assembly order, assembly drawing list) in PPA-20 format as a PPA-20C DRAFT for the review (content only, nothing filed).'),
         ('SC--2', 'Fix the PPA-20 template gaps I found (thin 20B lists, no assembly drawings, FS-A..G numerals not in filed drawings): a drawing-list and numeral cross-check table per filing.'),
         ('SC--3', 'Make the best-per-fluid deep thin fin the standard cooling block in the campus and rack builds (parts list + assembly steps for a pumped thin-fin plate), with the bench test list for the assumed multipliers.'),
         ('SC--4', 'Hybrid fin (plain thin fins + one perforated supply-return wall) as an option mode, only if the holes sweep shows a gain in at least one fluid.')]
    return {**_W73(len(C), len(C), len(C), 'new optional design choices (numbered; not the until picked)', '%d sealed choices written to sealed/ only.' % len(C), 'list'), 'choices': C}

def adopt_everywhere_t3273u:
    M = {'HCOMPLETE': 'filing completeness rule file + gap list (docs, no sim)', 'PICK--4': 'deep_thin_liquid_fin_sweep_ + fin_holes_pressure_ + thin_liquid_shape_rank_', 'CHOICE--1..4': 'sealed_choices_'}
    return {**_W73(len(M), len(M), len(M), 'keys mapped to sims', '%d keys mapped.' % len(M), 'registry map'), 'map': M}

def thin_liquid_sensitivity_t3273u(dT=20.0, L=0.10):
    """How the best deep thin liquid fin moves with fin height and gap (Al, mid pump class 10 kPa, plain wavy plate wall 0.2 mm, no holes) per fluid: shows where it saturates (fin efficiency, fluid heat-up, laminar loss)."""
    out = {}
    for fl in _LIQ73:
        byH = {round(H * 1e3): round(_liq_q73('wavy plate', fl, 1e4, H, 2e-4, 3e-4, 'Al', (0.0, 0.0), False, dT, L)[0]) for H in _HS73}
        byS = {round(S * 1e3, 2): round(_liq_q73('wavy plate', fl, 1e4, 0.10, 2e-4, S, 'Al', (0.0, 0.0), False, dT, L)[0]) for S in _SS73}
        out[fl] = {'W_per_m2_by_height_mm': byH, 'W_per_m2_by_gap_mm': byS}
    sat = {fl: out[fl]['W_per_m2_by_height_mm'][300] / out[fl]['W_per_m2_by_height_mm'][100] for fl in out}
    return {**_W73(round(min(sat.values), 3), round(sum(sat.values) / 3, 3), round(max(sat.values), 3), 'ratio of q at 300 mm fin height to q at 100 mm (worst / mean / best over fluids)',
        'Height / gap sensitivity (Al, wavy, 10 kPa): ' + ' | '.join('%s: by height mm %s; by gap mm %s' % (fl, out[fl]['W_per_m2_by_height_mm'], out[fl]['W_per_m2_by_gap_mm']) for fl in out), 'same model; ASSUMED multipliers; bench test'), 'sens': out}

_FT73 = '/workspace/legal/09-new-ideas/run-pick14-/scratch/filetxt/'
_F18_73 = [('PPA-1', '64/204,907'), ('PPA-2', '64/204,951'), ('PPA-3', '64/204,976'), ('PPA-4', '64/204,991'), ('PPA-5', '64/205,008'), ('PPA-6', '64/205,021'), ('PPA-FS-A', '64/205,038'), ('PPA-FS-B', '64/205,050'), ('PPA-FS-C', '64/205,061'), ('PPA-FS-D', '64/205,065'), ('PPA-FS-E', '64/205,075'), ('PPA-FS-F', '64/205,084'), ('PPA-FS-G', '64/205,090'), ('PPA-14', '64/205,094'), ('PPA-15', '64/205,101'), ('PPA-16', '64/205,358'), ('PPA-17', '64/206,028'), ('PPA-18', '64/206,175')]

def filing_completeness_gap_t3273u:
    """FILING-COMPLETENESS-RULE check ( / ). Live scan of the 18 filed spec texts and the unfiled PPA-20A / 20B draft texts: parts-list table (Ref. / Part / Where it goes / What it does / Made of), assembly order, and which application each PPA-20 section covers. worst / mid / best = filed with parts list / filed with an assembly order or steps / filings covered by PPA-20 (so worst 0 is the gap)."""
    import re as _re
    rows = []; n_parts = 0; n_asm = 0
    for nm, app in _F18_73:
        t = open(_FT73 + nm + '-specification-and-claims.txt', errors='ignore').read
        parts = bool(_re.search(r'Where it goes', t)); asm = bool(_re.search(r'assembly order|order of assembly|Assembly order', t))
        mk = len(_re.findall(r'method of (building|making|assembling|constructing|manufactur|fabricat)', t, _re.I)); flow = bool(_re.search(r'flow chart of a method of (manufacturing|making|building)', t))
        n_parts += parts; n_asm += asm
        rows.append({'filing': nm, 'app_no': app, 'parts_list_in_filed': parts, 'assembly_order_in_filed': asm, 'making_method_mentions': mk, 'making_flow_chart': flow})
    cov = {}
    for dn in ('PPA-20A', 'PPA-20B'):
        t = _re.sub(r'\s+', ' ', open(_FT73 + dn + '-specification-and-claims.txt', errors='ignore').read)
        for m in _re.finditer(r'\d\. [A-Z][^\[\]]{5,200}? ?\(application (64/20\d,\d{3})\)', t): cov.setdefault(m.group(1), dn)
        cov['_tables_' + dn] = len(_re.findall(r'Where it goes', t))
    covered = [a for _, a in _F18_73 if a in cov]; missing = [nm for nm, a in _F18_73 if a not in cov]
    for r in rows: r['in_ppa20'] = cov.get(r['app_no'], 'NOT COVERED')
    return {**_W73(n_parts, n_asm, len(covered), 'filed with a parts list / filed with an assembly order / filed covered by PPA-20 (of 18)',
        'Completeness scan: parts list in filed text %d/18; assembly order in filed text %d/18; PPA-20A+20B cover %d/18 with parts tables and assembly orders; NOT covered: %s.' % (n_parts, n_asm, len(covered), ', '.join(missing)), 'keyword scan of the spec texts; not a legal finding'), 'rows': rows, 'covered': covered, 'not_covered': missing}
