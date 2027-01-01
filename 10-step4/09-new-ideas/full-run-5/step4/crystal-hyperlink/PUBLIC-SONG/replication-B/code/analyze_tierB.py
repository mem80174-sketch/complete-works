import numpy as np, glob, json, sys
from repb_common import *
R = np.load(WORK+'/real_blocks.npz', allow_pickle=True)
names = list(R['names']); S = len(names)
files = sorted(glob.glob(WORK+'/null_*.npz')); B = len(files)
NS = np.zeros((B, 3, S, 7)); PX = np.zeros((B, 3, S, S), np.float32); PN = np.zeros_like(PX)
for i, f in enumerate(files):
    z = np.load(f); NS[i] = z['st']; PX[i] = z['pmx']; PN[i] = z['pmn']
TWO = [METHODS.index('sampen'), METHODS.index('hfd')]
def local_p(null, obs, two):
    null = null[np.isfinite(null)]
    if not np.isfinite(obs) or len(null) == 0: return np.nan, 0
    up = (1+np.sum(null >= obs))/(1+len(null)); lo = (1+np.sum(null <= obs))/(1+len(null))
    return (min(1.0, 2*min(up, lo)) if two else up), len(null)
tests = []   # (kind, s, t, method, obs)
def build(stats, pmax, pmean):
    T = []
    for s in range(S):
        for m in range(7): T.append(('cell', s, -1, m, stats[s, m]))
    for s in range(S):
        for t in range(s+1, S):
            T.append(('pair_max', s, t, -1, pmax[s, t])); T.append(('pair_mean', s, t, -1, pmean[s, t]))
    return T
def null_vec(ni, tst):
    kind, s, t, m, _ = tst
    if kind == 'cell': return NS[:, ni, s, m]
    if kind == 'pair_max': return PX[:, ni, s, t].astype(float)
    return PN[:, ni, s, t].astype(float)
def run(tag, stats, pmax, pmean):
    T = build(stats, pmax, pmean); out = []
    # ranks for WY: for each test and null, p_b of each replicate
    minp_rep = np.ones((3, B))
    pl = np.zeros((len(T), 3))
    for k, tst in enumerate(T):
        two = tst[0] == 'cell' and tst[3] in TWO
        for ni in range(3):
            nv = null_vec(ni, tst)
            pl[k, ni], _ = local_p(nv, tst[4], two)
            ok = np.isfinite(nv)
            if ok.sum() < 20: continue
            v = nv.copy(); v[~ok] = np.nan
            # leave-one-out upper-tail p of each replicate
            srt = np.sort(v[ok]); n = ok.sum()
            ge = n-np.searchsorted(srt, v[ok], side='left')   # number >= v including itself
            pu = ge/n                                          # (1+#others>=)/n
            if two:
                le = np.searchsorted(srt, v[ok], side='right')
                pb = np.minimum(1, 2*np.minimum(pu, le/n))
            else: pb = pu
            idx = np.where(ok)[0]
            minp_rep[ni, idx] = np.minimum(minp_rep[ni, idx], pb)
    res = dict(tag=tag, B=B, n_tests=len(T), tests=[], global_p={})
    for ni, nn in enumerate(NULLS):
        mo = np.nanmin(pl[:, ni])
        res['global_p'][nn] = float((1+np.sum(minp_rep[ni] <= mo))/(1+B))
        res.setdefault('min_local_p', {})[nn] = float(mo)
    for k, tst in enumerate(T):
        d = dict(kind=tst[0], a=names[tst[1]], b=(names[tst[2]] if tst[2] >= 0 else None), method=(METHODS[tst[3]] if tst[3] >= 0 else tst[0]), obs=float(tst[4]), local_p={nn: float(pl[k, ni]) for ni, nn in enumerate(NULLS)})
        d['wy_adj_p'] = {nn: float((1+np.sum(minp_rep[ni] <= pl[k, ni]))/(1+B)) if np.isfinite(pl[k, ni]) else None for ni, nn in enumerate(NULLS)}
        d['sidak_p'] = {nn: float(min(1, len(T)*pl[k, ni])) if np.isfinite(pl[k, ni]) else None for ni, nn in enumerate(NULLS)}
        res['tests'].append(d)
    # BH q over tests, per null
    for ni, nn in enumerate(NULLS):
        p = np.array([d['local_p'][nn] if np.isfinite(d['local_p'][nn]) else 1.0 for d in res['tests']])
        o = np.argsort(p); q = np.empty_like(p); m = len(p)
        q[o] = np.minimum.accumulate((p[o]*m/(np.arange(m)+1))[::-1])[::-1]
        for d, qq in zip(res['tests'], q): d.setdefault('bh_q', {})[nn] = float(min(1, qq))
    return res
if __name__ == '__main__':
    disc = run('discovery', R['disc_stats'], R['disc_pmax'], R['disc_pmean'])
    json.dump(disc, open(WORK+'/tierB_discovery.json', 'w'), default=float)
    print('B =', B, 'tests =', disc['n_tests'], 'global p:', disc['global_p'], 'min local:', disc['min_local_p'])
    # expected number with local p<=0.01 by chance and observed
    for nn in NULLS:
        n01 = sum(1 for d in disc['tests'] if d['local_p'][nn] is not None and np.isfinite(d['local_p'][nn]) and d['local_p'][nn] <= 0.01)
        print(nn, 'tests with local p<=0.01:', n01, 'expected by chance ~', round(0.01*disc['n_tests'], 1))
