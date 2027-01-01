
# ===== : PICK--1..5 (numeral sentences, bench plan, manifold models, real flow lengths, offering matrix) =====
import json as _j78, math as _m78
_W78 = W
_D78 = '/workspace/legal/09-new-ideas/run-pick5-/'
_WM78 = (0.005, 0.01, 0.02, 0.04, 0.08)   # 5 mm is the narrowest practical full-height slot (ASSUMED manufacturing limit);          # header width options, m (design variable)
_CFG78 = ('U', 'Z')                              # header arrangement: U = inlet and outlet on the same side, Z = opposite sides
_K78 = {'K_port_in': 1.0, 'K_port_out': 1.0, 'regain': 1.0, 'mom_return': 1.0, 'kappa_lam': 0.5, 'kappa_turb': 0.36}   # ASSUMED loss coefficients (bench test B11)

def _man_eval78(shape, fl, mat, dPt, H, t, S, pat, wall, dT, L, W_, wm, cfg):
    """One fin design inside a block with an inlet and an outlet header (width wm, full fin height H, running along the block width W_), flow length L.
    Header loss = two port / entry losses (K 1.0 each, port = header section, ASSUMED) + the friction of both headers (uniform withdrawal / return: factor 1/2 laminar, 0.36 turbulent). The fin gets what is left of the pump head (fixed point).
    Maldistribution across the channels: U type: far channels starved by (friction of both headers); Z type: friction cancels, momentum regain and loss add (ASSUMED K = 1 x dynamic head each, i.e. 50 % of ideal recovery); channel pressure spread linear about the mean.
    Area overhead = the two headers: footprint L + 2 wm. Returns dict or None."""
    f = _LIQ73[fl]; rho, nu = f['rho'], f['nu']
    dPf = dPt; info = None
    for _ in range(40):
        try: q, pump, dPu, mass, U = _liq_q73(shape, fl, dPf, H, t, S, mat, pat, wall, dT, L)
        except Exception: return None
        if q <= 0 or dPf <= 0: return None
        Q = (pump / dPf) * W_ * L
        A = H * wm; u = Q / A; Dh = 2 * H * wm / (H + wm); Re = u * Dh / nu; dyn = 0.5 * rho * u * u
        fre = _rect_fre_nu73(min(H, wm) / max(H, wm))[0]; fl_ = fre / max(Re, 1e-9); ft_ = 0.316 * max(Re, 1.0) ** -0.25
        turb = ft_ > fl_; fD = max(fl_, ft_); kap = _K78['kappa_turb'] if turb else _K78['kappa_lam']
        fric = kap * fD * (W_ / Dh) * dyn
        ports = (_K78['K_port_in'] + _K78['K_port_out']) * dyn
        man = ports + 2 * fric
        new = dPt - man
        info = (q, pump, mass, Q, u, Re, dyn, fric, ports, man, dPf, turb)
        if new <= 0.02 * dPt: return {'q_fin': 0.0, 'man_loss_Pa': man, 'limited': True}
        if abs(new - dPf) < 1e-4 * dPt: dPf = new; break
        dPf = 0.5 * dPf + 0.5 * new
    q, pump, mass, Q, u, Re, dyn, fric, ports, man, _, turb = info
    q, pump, dPu, mass, U = _liq_q73(shape, fl, dPf, H, t, S, mat, pat, wall, dT, L)
    delta = abs(-2 * fric + (_K78['regain'] - _K78['mom_return']) * dyn) if cfg == 'U' else abs(-fric + fric + (_K78['regain'] + _K78['mom_return']) * dyn)
    qs = []
    for i in range(5):
        dp = max(dPf + delta * (i / 4.0 - 0.5), 1e-3 * dPf)
        try: qs.append(_liq_q73(shape, fl, dp, H, t, S, mat, pat, wall, dT, L)[0])
        except Exception: qs.append(0.0)
    qmean = sum(qs) / 5.0; qworst = min(qs); ov = L / (L + 2 * wm)
    return {'q_fin': q, 'q_mean': qmean, 'q_worst': qworst, 'q_foot_mean': qmean * ov, 'q_foot_worst': qworst * ov, 'area_factor': ov, 'man_loss_Pa': man, 'man_frac': man / dPt, 'delta_Pa': delta, 'u_header': u, 'Re_header': Re, 'turbulent': turb, 'limited': False, 'Q_m3s': Q, 'dPfin_Pa': dPf}

def _man_best78(fl, mat, shape, dPt, H, dT=20.0, L=0.10, W_=0.10, wall=False, cfgs=_CFG78, wms=_WM78):
    """Best (fin design x header width x header arrangement) for one mode with the manifold in the loop: maximises the MEAN footprint heat flux. Also returns the best of each arrangement, and the no-manifold value of the same search for comparison."""
    best = None; bycfg = {}
    ts = _tlist73(shape); ss = _slist73(shape)
    pats = ((2e-4, 0.10), (2e-4, 0.20)) if wall else ((0.0, 0.0),)
    for t in ts:
        if (not shape.startswith('open')) and t < 2e-4: continue
        for S_ in ss:
            if S_ < 2e-4: continue
            for pat in pats:
                for wm in wms:
                    for cfg in cfgs:
                        r = _man_eval78(shape, fl, mat, dPt, H, t, S_, pat, wall, dT, L, W_, wm, cfg)
                        if not r or r.get('limited'): continue
                        r = dict(r, t=t, S=S_, pat=pat, wm=wm, cfg=cfg)
                        if best is None or r['q_foot_mean'] > best['q_foot_mean']: best = r
                        if cfg not in bycfg or r['q_foot_mean'] > bycfg[cfg]['q_foot_mean']: bycfg[cfg] = r
    return best, bycfg

def hybrid_manifold_t3278u(dT=20.0, L=0.10, W_=0.10):
    """ pick 4 (SC--4): the hybrid wall-flow fin with the header model in the loop, replacing the ASSUMED 0 / 10 / 20 % manifold overhead of . Both the hybrid and the best plain fin of ANY shape get the same header model (loss, area, spread). Al, 60 and 100 mm fins, pump head 0.5 to 50 kPa. worst / mid / best = the lowest / mean / highest hybrid / best-plain ratio over fluids at 2 kPa, 100 mm."""
    grid = (500, 1000, 2000, 3000, 5000, 10000, 20000, 50000); res = {}
    for H in (0.06, 0.10):
        res[H] = {}
        for fl in _LIQ73:
            rows = []
            for dP in grid:
                hb, _ = _man_best78(fl, 'Al', 'plate (stretched vertical rect duct)', dP, H, dT, L, W_, True)
                pl = 0.0; pshape = None
                for sh in _SH73:
                    b, _ = _man_best78(fl, 'Al', sh, dP, H, dT, L, W_, False)
                    if b and b['q_foot_mean'] > pl: pl = b['q_foot_mean']; pshape = sh
                hq = hb['q_foot_mean'] if hb else 0.0
                rows.append({'dP_Pa': dP, 'hybrid_q': round(hq), 'plain_best_q': round(pl), 'plain_shape': pshape, 'ratio': round(hq / pl, 3) if pl else None, 'hybrid_wm_mm': hb['wm'] * 1e3 if hb else None, 'hybrid_man_frac': round(hb['man_frac'], 3) if hb else None})
            res[H][fl] = rows
    def at(H, fl, dP): return [r for r in res[H][fl] if r['dP_Pa'] == dP][0]
    r2 = [at(0.10, fl, 2000)['ratio'] for fl in _LIQ73]
    cross = {}
    for H in res:
        for fl in res[H]:
            ok = [r['dP_Pa'] for r in res[H][fl] if r['ratio'] and r['ratio'] > 1.0]
            cross['%s H %d mm' % (fl, round(H * 1e3))] = max(ok) if ok else None
    gain = {k: v for k, v in cross.items if v}
    return {**_W78(round(min(r2), 3), round(sum(r2) / 3, 3), round(max(r2), 3), 'hybrid / best plain fin (any shape), both with the computed header model, 2 kPa, 100 mm, Al; lowest / mean / highest over fluids',
        'Hybrid with the computed header model: ratio at 2 kPa (100 mm): %s. Cases with any gain over the best plain fin: %s. Replaces the assumed 0 / 10 / 20 %% overhead; header loss coefficients ASSUMED; bench test B11.' % (', '.join('%s %.2f' % (fl.split(' (')[0], at(0.10, fl, 2000)['ratio']) for fl in _LIQ73), gain if gain else 'none'),
        'same ASSUMED fin multipliers and pump classes; header K coefficients ASSUMED'), 'res': {str(round(H * 1e3)): v for H, v in res.items}, 'cross': cross}

# ---- real flow lengths per build (: ".") ----
_BUILD78 = {   # build -> (W block width m, L options m, H options m, source of the size)
    'B-CHIP': (0.063, (0.03, 0.05, 0.063, 0.09), (0.01, 0.02), 'module cold plate; 63 x 63 mm is the CoolIT reference plate in the Supermicro / CoolIT white paper; the other L are ASSUMED options'),
    'B-TRAY': (0.19, (0.10, 0.19, 0.235), (0.015, 0.025), 'tray cold plate; 235 x 190 x 30 mm is the envelope of the ToneCooling GB200 kit datasheet (a published example); heights limited by the 30 mm envelope'),
    'B-RACK': (0.45, (0.20, 0.30, 0.45), (0.06, 0.10, 0.15), 'rack-width fin block; the 19 in rack opening (EIA-310, about 450 mm) sets the largest L; the others are ASSUMED options'),
    'B-CAMPUS': (1.0, (0.30, 0.60, 1.00), (0.10, 0.15, 0.30), 'campus loop heat-exchange block; sizes ASSUMED (no named product found)')}
_REF78 = [   # published figures (read from the pages named); G = 1 / (R x plate area) is per plate FOOTPRINT, so it is a floor if the heat source is smaller than the plate
    {'id': 'CoolIT reference cold plate (Cu, 100 fins / in = 0.26 mm pitch)', 'R_C_per_W': 0.046, 'area_m2': 0.063 * 0.063, 'flow': '1 L/min', 'dP_Pa': 6070.0, 'src': 'Supermicro / CoolIT white paper, Table 1.2 (0.046 C/W at 1 L/min, 0.88 psi, 63 x 63 mm)', 'build': 'B-CHIP', 'L': 0.063, 'W': 0.063, 'mat': 'Cu', 'Hs': (0.005, 0.008, 0.012)},
    {'id': 'Lytron CP25 Ascent flat-tube cold plate (all Cu, 3 mm thick)', 'Rpp_C_cm2_per_W': 0.33, 'flow': '1 gpm = 3.8 L/min', 'dP_Pa': None, 'src': 'Lytron CP20 / CP25 datasheet (0.05 C-in2/W = 0.33 C-cm2/W at 1 gpm); plate size and dP not read, L 0.05 m and fin height 1.5 to 3 mm ASSUMED', 'build': 'B-CHIP', 'L': 0.05, 'W': 0.05, 'mat': 'Cu', 'Hs': (0.0015, 0.003)},
    {'id': 'Lytron CP20 flat-tube cold plate (Al, 3.3 mm thick)', 'Rpp_C_cm2_per_W': 0.84, 'flow': '1 gpm = 3.8 L/min', 'dP_Pa': None, 'src': 'Lytron CP20 / CP25 datasheet (0.13 C-in2/W = 0.84 C-cm2/W at 1 gpm); L 0.05 m and fin height 1.5 to 3 mm ASSUMED', 'build': 'B-CHIP', 'L': 0.05, 'W': 0.05, 'mat': 'Al', 'Hs': (0.0015, 0.003)},
    {'id': 'Lytron CP12G01 tubed cold plate (Al plate, Cu tube, 6 x 5 in)', 'R_C_per_W': 0.02, 'area_m2': 0.1524 * 0.127, 'flow': '0.5 gpm', 'dP_Pa': 6895.0, 'src': 'Lytron CP12G01 listing (0.02 C/W at 0.5 gpm, 1.0 psi; 6 in x 5 in plate)', 'build': 'B-TRAY', 'L': 0.127, 'W': 0.1524, 'mat': 'Al', 'Hs': (0.005, 0.01)},
    {'id': 'Tuckerman and Pease 1981 silicon microchannel sink (research benchmark)', 'G_direct': 790e4 / 71.0, 'flow': 'water', 'dP_Pa': 214e3, 'src': 'IEEE EDL-2 (1981): 790 W/cm2 at 71 K rise, 214 kPa, 1 x 1 cm, 50 um channels 302 um deep', 'build': 'B-CHIP', 'L': 0.01, 'W': 0.01, 'mat': 'Si', 'Hs': (0.0003, 0.001, 0.003)}]

def _ref_G78(r):
    if 'G_direct' in r: return r['G_direct']
    if 'Rpp_C_cm2_per_W' in r: return 1.0 / (r['Rpp_C_cm2_per_W'] * 1e-4)
    return 1.0 / (r['R_C_per_W'] * r['area_m2'])

def _flow_cell78(job):
    bld, tier, dP, L, H, fl, mat = job
    W_ = _BUILD78[bld][0]; out = {}
    for sh in _COMMON76 + _HIS76:
        b, _ = _man_best78(fl, mat, sh, dP, H, 20.0, L, W_, False)
        if b: out[sh] = (b['q_foot_mean'], b['q_foot_worst'], b['wm'] * 1e3, b['cfg'], b['man_frac'])
    if not out: return job, None
    best = max(out, key=lambda s: out[s][0]); dflt = max([s for s in out if s in _DEF76[fl]], key=lambda s: out[s][0]) if any(s in out for s in _DEF76[fl]) else best
    return job, {'best_shape': best, 'q_best': out[best][0], 'q_worst_best': out[best][1], 'default_shape': dflt, 'q_default': out[dflt][0], 'wm_mm': out[best][2], 'cfg': out[best][3], 'man_frac': out[best][4], 'n_shapes': len(out)}

def flow_length_builds_t3278u:
    """Real flow lengths per build, read from the cache written by scratch/build_flowlen.py (model above): per build, tier (C / M / P pump classes), L option, fin height option, fluid, material: best shape and the named default shape with the computed header model. worst / mid / best = number of option cells at tier C / M / P."""
    d = _j78.load(open(_D78 + 'flowlen/flowlen-cells.json'))
    n = {t: sum(1 for k in d['cells'] if '|%s|' % t in k) for t in 'CMP'}
    r = d['ratio_L']
    return {**_W78(n['C'], n['M'], n['P'], 'build option cells at tier C / M / P (build x L x fin height x fluid x material)',
        'Real L per build: %s. %d option cells (%d per tier). Heat flux per footprint falls with L: q(longest L) / q(shortest L) at tier M = %s. Builds with a size source: %s.' % ('; '.join('%s W %.3g m, L %s m, H %s mm' % (b, v[0], '/'.join('%.3g' % x for x in v[1]), '/'.join('%.3g' % (x * 1e3) for x in v[2])) for b, v in _BUILD78.items), len(d['cells']), n['M'], r, 'B-CHIP, B-TRAY, B-RACK (partly)'),
        'sizes ASSUMED unless a named source; same ASSUMED pump classes and header K'), 'cells': d['cells'], 'ratio_L': r}

def commercial_compare_t3278u:
    """Lower tiers against today's named products, on one matched metric: conductance per FOOTPRINT G = q / 20 K in W/m2K (model: base to inlet liquid, with the computed header model, water, tier head or the product's own head). Product G = 1 / (R x plate area) from the published figure, so it is per plate footprint. Read from the cache written by scratch/build_flowlen.py. worst / mid / best = lowest / median / highest ratio model-C-tier / product."""
    d = _j78.load(open(_D78 + 'flowlen/commercial-compare.json'))
    rc = sorted(x['ratio_C'] for x in d['rows'])
    return {**_W78(round(rc[0], 2), round(rc[len(rc) // 2], 2), round(rc[-1], 2), 'model tier C (2 kPa) / published product value, same metric (G per footprint)',
        'Compared with %d named products or benchmarks: %s. Where a ratio is 1.0 or more the model says the lower tier equals or beats the product on THIS metric; the model is an ideal base-to-liquid value (no spreading, no thermal interface, no fouling) so the size of any gap is NOT trusted, only its direction; bench test B13 on equal terms is needed.' % (len(d['rows']), '; '.join('%s: C %.1f / M %.1f / P %.1f x' % (x['id'].split(' (')[0], x['ratio_C'], x['ratio_M'], x['ratio_P']) for x in d['rows'])),
        'published figures read from the pages named; matched geometry ASSUMED where noted'), 'rows': d['rows']}
