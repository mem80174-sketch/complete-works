import numpy as np, glob, json
from scipy.stats import genpareto, norm as N, kstest
from repb_common import *
R = np.load(WORK+'/real_blocks.npz', allow_pickle=True); names = list(R['names']); S = len(names)
fs = sorted(glob.glob(WORK+'/null_0*.npz')); B = len(fs)
NS = np.stack([np.load(f)['st'] for f in fs]); PX = np.stack([np.load(f)['pmx'] for f in fs]); PN = np.stack([np.load(f)['pmn'] for f in fs])
NT = S*7+S*(S-1)    # cells + 2 pair stats per pair
LINE = ['mt_F', 'ls']
def primary(m): return 1 if False else (2 if m in LINE else 0)   # index into NULLS: bg for line stats, iaaft otherwise
def ext_p(null, obs, two):
    v = null[np.isfinite(null)]; n = len(v)
    if not np.isfinite(obs): return np.nan, 'nan'
    if two:
        z = (obs-v.mean())/v.std(); p = 2*N.sf(abs(z)); emp = (1+min(np.sum(v >= obs), np.sum(v <= obs)))/(1+n)*2
        return float(max(min(1, p), 0)) if abs(z) > 3.3 else float(min(1, emp)), f'z={z:.2f}'
    emp = (1+np.sum(v >= obs))/(1+n)
    if emp > 0.01: return float(emp), 'empirical'
    u = np.quantile(v, 0.9); ex = v[v > u]-u
    xi, loc, sc = genpareto.fit(ex, floc=0)
    if obs <= u: return float(emp), 'empirical'
    sf = genpareto.sf(obs-u, xi, loc=0, scale=sc)*0.1
    # if the tail fit says the support ends below obs (xi<0) sf=0 -> report bound of 1/(1+n)*1e-? by using empirical floor
    return float(max(sf, 1e-300)) if sf > 0 else float(0.0), 'GPD'
out = dict(B=B, N_tests=NT, cells=[], pairs=[])
for blk, st in [('disc', R['disc_stats']), ('conf', R['conf_stats'])]:
    pass
for s in range(S):
    for mi, m in enumerate(METHODS):
        two = m in ('sampen', 'hfd'); d = dict(series=names[s], method=m, obs_disc=float(R['disc_stats'][s, mi]), obs_conf=float(R['conf_stats'][s, mi]), ext_p={}, how={}, z={}, null_mean={}, null_sd={})
        for ni, nn in enumerate(NULLS):
            v = NS[:, ni, s, mi]; p, how = ext_p(v, R['disc_stats'][s, mi], two)
            d['ext_p'][nn] = p; d['how'][nn] = how; d['null_mean'][nn] = float(np.nanmean(v)); d['null_sd'][nn] = float(np.nanstd(v))
            d['z'][nn] = float((R['disc_stats'][s, mi]-np.nanmean(v))/np.nanstd(v)) if np.nanstd(v) > 0 else None
        d['global_p_bonf_primary'] = float(min(1, d['ext_p'][NULLS[primary(m)]]*NT)) if np.isfinite(d['ext_p'][NULLS[primary(m)]]) else None
        out['cells'].append(d)
# pairs: pooled IAAFT null over all pairs (946k values) -- coherence nulls are close to universal for independent surrogates
iu = np.triu_indices(S, 1)
poolmax = np.sort(PX[:, 0][:, iu[0], iu[1]].ravel().astype(float)); poolmean = np.sort(PN[:, 0][:, iu[0], iu[1]].ravel().astype(float))
npool = len(poolmax)
def pool_p(sorted_null, x): return (1+(npool-np.searchsorted(sorted_null, x, side='left')))/(1+npool)
for s, t in zip(*iu):
    for kind, dm, cm, pool in [('pair_max', R['disc_pmax'], R['conf_pmax'], poolmax), ('pair_mean', R['disc_pmean'], R['conf_pmean'], poolmean)]:
        pd_ = pool_p(pool, dm[s, t]); pc = pool_p(pool, cm[s, t])
        own = PX[:, 0, s, t] if kind == 'pair_max' else PN[:, 0, s, t]
        out['pairs'].append(dict(a=names[s], b=names[t], kind=kind, obs_disc=float(dm[s, t]), obs_conf=float(cm[s, t]), pooled_p_disc=float(pd_), pooled_p_conf=float(pc), global_p_bonf=float(min(1, pd_*NT)), own_null_p=float((1+np.sum(own >= dm[s, t]))/(1+B))))
json.dump(out, open(WORK+'/tierB_final.json', 'w'), indent=1, default=float)
el = [d for d in out['cells'] if d['global_p_bonf_primary'] is not None and d['global_p_bonf_primary'] <= 0.05]
print('cells with extrapolated global (Bonferroni) p<=0.05 vs primary null:', len(el))
for d in el: print(d['series'], d['method'], 'obs', round(d['obs_disc'], 4), 'p_ext', '%.1e' % d['ext_p'][NULLS[primary(d['method'])]], d['how'][NULLS[primary(d['method'])]], 'z_primary', d['z'][NULLS[primary(d['method'])]])
pe = [d for d in out['pairs'] if d['global_p_bonf'] <= 0.05]
print('pairs <=0.05:', len(pe)); 
for d in pe: print(d['a'], d['b'], d['kind'], round(d['obs_disc'], 4), '%.1e' % d['pooled_p_disc'], 'conf', round(d['obs_conf'], 4), '%.1e' % d['pooled_p_conf'])
print('pooled nulls: max-coh 99.99% =', np.quantile(poolmax, 0.9999), ' mean-coh 99.99% =', np.quantile(poolmean, 0.9999))
