
# ===== : PICK--5 manifold v2 (tree manifold, header widths below the 5 mm floor, hybrid fin re-tested) =====
import json as _j80, math as _m80
_W80 = W
_D80 = '/workspace/legal/09-new-ideas/run-pick5-/'
_WFLAT80 = (0.001, 0.002, 0.003, 0.004, 0.005, 0.01, 0.02, 0.04, 0.08)   # flat header widths, m (1 to 4 mm are options BELOW the old 5 mm floor; ASSUMED to be makeable)
_WBR80 = (0.001, 0.002, 0.003, 0.004, 0.005, 0.01, 0.02)                  # tree branch widths, m
_WT80 = (0.002, 0.003, 0.005, 0.01, 0.02)                              # trunk widths, m (2 and 3 mm are options below the 5 mm floor)
_KB80 = (1, 2, 4, 8)                                                     # branches
_FLOORS80 = (0.001, 0.002, 0.003, 0.005)                                 # minimum makeable width cases, m
_K80 = dict(_K78 if '_K78' in globals() else {'K_port_in': 1.0, 'K_port_out': 1.0, 'regain': 1.0, 'mom_return': 1.0, 'kappa_lam': 0.5, 'kappa_turb': 0.36})
_K80.update({'K_tee': 0.5, 'K_trunk_in': 1.0, 'K_trunk_out': 1.0, 'trunk_imbalance': 0.5})   # ASSUMED (bench test B11)

def _hdr80(Q, H, w, Ln):
    """flow Q (m3/s) through a header section of width w, height H, length Ln: returns (u, Re, dyn, friction-loss Pa); uniform withdrawal factor kappa."""
    f = _LIQ73[_hdr80.fl]; rho, nu = f['rho'], f['nu']
    A = H * w; u = Q / A; Dh = 2 * H * w / (H + w); Re = u * Dh / nu; dyn = 0.5 * rho * u * u
    fre = _rect_fre_nu73(min(H, w) / max(H, w))[0]; fl_ = fre / max(Re, 1e-9); ft_ = 0.316 * max(Re, 1.0) ** -0.25
    turb = ft_ > fl_; fD = max(fl_, ft_); kap = _K80['kappa_turb'] if turb else _K80['kappa_lam']
    return u, Re, dyn, kap * fD * (Ln / Dh) * dyn, turb

def _man_eval80(shape, fl, mat, dPt, H, t, S, pat, wall, dT, L, W_, wm, cfg, k=1, wt=0.0):
    """Flat header (k = 1, same model as , width wm any of 1 to 80 mm) or tree manifold: trunk of width wt feeding k branch headers of width wm, each serving W_/k of the block width.
    Loss = trunk ports (K 1.0 each) + trunk friction (length W_/2, both sides) + tee losses (K 0.5 x branch dynamic head per split level, both sides) + branch friction (length W_/k, both sides). Spread across channels = branch spread (as flat model) + 0.5 x trunk friction (branch-to-branch imbalance). Area overhead = both headers incl. trunk: footprint L + 2 (wm + wt). All K and the 0.5 factors ASSUMED."""
    _hdr80.fl = fl
    dPf = dPt; info = None; lev = int(round(_m80.log2(k)))
    for _ in range(40):
        try: q, pump, dPu, mass, U = _liq_q73(shape, fl, dPf, H, t, S, mat, pat, wall, dT, L)
        except Exception: return None
        if q <= 0 or dPf <= 0: return None
        Q = (pump / dPf) * W_ * L
        ub, Reb, dynb, fricb, turbb = _hdr80(Q / k, H, wm, W_ / k)
        if k == 1:
            fric_t = 0.0; ports = (_K80['K_port_in'] + _K80['K_port_out']) * dynb; trunk = 0.0
        else:
            ut, Ret, dynt, fric_t, _ = _hdr80(Q, H, wt, W_ / 2.0)
            ports = (_K80['K_trunk_in'] + _K80['K_trunk_out']) * dynt + 2 * lev * _K80['K_tee'] * dynb
        man = ports + 2 * fric_t + 2 * fricb
        new = dPt - man
        info = (q, pump, mass, Q, ub, Reb, dynb, fricb, fric_t, ports, man, dPf, turbb)
        if new <= 0.02 * dPt: return {'q_fin': 0.0, 'man_loss_Pa': man, 'limited': True}
        if abs(new - dPf) < 1e-4 * dPt: dPf = new; break
        dPf = 0.5 * dPf + 0.5 * new
    q, pump, mass, Q, ub, Reb, dynb, fricb, fric_t, ports, man, _, turbb = info
    q, pump, dPu, mass, U = _liq_q73(shape, fl, dPf, H, t, S, mat, pat, wall, dT, L)
    delta = abs(-2 * fricb + (_K80['regain'] - _K80['mom_return']) * dynb) if cfg == 'U' else abs((_K80['regain'] + _K80['mom_return']) * dynb)
    delta += _K80['trunk_imbalance'] * fric_t
    qs = []
    for i in range(5):
        dp = max(dPf + delta * (i / 4.0 - 0.5), 1e-3 * dPf)
        try: qs.append(_liq_q73(shape, fl, dp, H, t, S, mat, pat, wall, dT, L)[0])
        except Exception: qs.append(0.0)
    qmean = sum(qs) / 5.0; qworst = min(qs); ov = L / (L + 2 * (wm + (wt if k > 1 else 0.0)))
    return {'q_fin': q, 'q_mean': qmean, 'q_worst': qworst, 'q_foot_mean': qmean * ov, 'q_foot_worst': qworst * ov, 'area_factor': ov, 'man_loss_Pa': man, 'man_frac': man / dPt, 'delta_Pa': delta, 'u_header': ub, 'Re_header': Reb, 'limited': False, 'dPfin_Pa': dPf}

def _man_best80(fl, mat, shape, dPt, H, dT=20.0, L=0.10, W_=0.10, wall=False, cfgs=('U', 'Z')):
    """Best design per makeable-width floor (1, 2, 3, 5 mm) for one mode, over fin design x flat header width x arrangement x (k, branch width, trunk width) with the tree option. Returns {floor_mm: {'all': best, 'flat': best flat, 'tree': best tree or None}} (mean footprint heat flux). The 5 mm floor / flat-only entry reproduces ."""
    ts = _tlist73(shape); ss = _slist73(shape)
    pats = ((2e-4, 0.10), (2e-4, 0.20)) if wall else ((0.0, 0.0),)
    out = {int(round(f * 1e3)): {'all': None, 'flat': None, 'tree': None} for f in _FLOORS80}
    for t in ts:
        if (not shape.startswith('open')) and t < 2e-4: continue
        for S_ in ss:
            if S_ < 2e-4: continue
            for pat in pats:
                combos = [(1, wm, 0.0) for wm in _WFLAT80] + [(k, wm, wt) for k in _KB80[1:] for wm in _WBR80 for wt in _WT80]
                for (k, wm, wt) in combos:
                    for cfg in cfgs:
                        r = _man_eval80(shape, fl, mat, dPt, H, t, S_, pat, wall, dT, L, W_, wm, cfg, k, wt)
                        if not r or r.get('limited'): continue
                        r = dict(r, t=t, S=S_, pat=pat, wm=wm, cfg=cfg, k=k, wt=wt)
                        for f in _FLOORS80:
                            fm = int(round(f * 1e3))
                            if wm < f - 1e-9: continue
                            o = out[fm]
                            if o['all'] is None or r['q_foot_mean'] > o['all']['q_foot_mean']: o['all'] = r
                            kk = 'flat' if k == 1 else 'tree'
                            if o[kk] is None or r['q_foot_mean'] > o[kk]['q_foot_mean']: o[kk] = r
    return out
