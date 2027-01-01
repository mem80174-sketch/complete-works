import os
os.environ['OMP_NUM_THREADS']='1'
import numpy as np, glob, json, sys
from multiprocessing import Pool
from scipy.stats import genpareto
from repb_common import *
from repb_lib import *
names = series_names(); d, c = blocks(); S = len(names)
NOTES = [n for n in names if n.startswith('NOTE-')]
CHOSEN = ['FULLMIX'] + list(np.random.default_rng([SEED, 5]).choice(NOTES, 3, replace=False))
LEVELS = [0.0, 0.02, 0.04, 0.08, 0.16, 0.32, 0.64]
NTR = 100
def load_nulls():
    files = sorted(glob.glob(WORK+'/null_*.npz'))
    NS = np.stack([np.load(f)['st'] for f in files]); PX = np.stack([np.load(f)['pmx'] for f in files])
    return NS, PX
def gpd_thr(v, p, upper=True):
    v = np.asarray(v, float); v = v[np.isfinite(v)]
    if not upper: v = -v
    n = len(v); u = np.quantile(v, 0.9); ex = v[v > u]-u
    xi, loc, sc = genpareto.fit(ex, floc=0)
    q = u + sc/xi*((p*n/len(ex))**(-xi)-1) if abs(xi) > 1e-6 else u - sc*np.log(p*n/len(ex))
    return q if upper else -q
def make_thresholds():
    NS, PX = load_nulls(); p = 0.05/(S*7); th = {}
    for nm in CHOSEN:
        s = names.index(nm); th[nm] = {}
        for mi, m in enumerate(METHODS):
            for ni, nn in enumerate(NULLS):
                v = NS[:, ni, s, mi]
                if m in ('sampen', 'hfd'):
                    med = np.nanmedian(v); th[nm][f'{m}|{nn}'] = (float(med), float(gpd_thr(np.abs(v-med), p)))   # |stat-med| >= thr
                else: th[nm][f'{m}|{nn}'] = float(gpd_thr(v, p))
        vv = np.concatenate([PX[:, 0, s, t].astype(float) for t in range(S) if t != s]); th[nm]['xcoh_max|iaaft'] = float(gpd_thr(vv, 0.05/(S*(S-1)/2*2)))
    return th
TH = None
def inj(kind, A, rng, n=NBLK):
    t = np.arange(n); fs = FS
    if kind == 'sine':
        f = rng.uniform(100, 20000); return A*np.sin(2*np.pi*f*t/fs+rng.uniform(0, 6.28)), dict(f=f)
    if kind == 'coupled':
        f1 = rng.uniform(500, 6000); f2 = rng.uniform(500, 6000); p1, p2 = rng.uniform(0, 6.28, 2)
        return A*(np.sin(2*np.pi*f1*t/fs+p1)+np.sin(2*np.pi*f2*t/fs+p2)+np.sin(2*np.pi*(f1+f2)*t/fs+p1+p2)), dict(f1=f1, f2=f2)
    if kind == 'motif':
        pat = rng.standard_normal(64); z = np.zeros(n); pos = rng.choice(np.arange(0, 4096-64, 80), 8, replace=False)
        for q in pos: z[q:q+64] += pat
        return A*z, {}
    if kind == 'chaos':
        x = np.empty(n); x[0] = rng.uniform(0.1, 0.9)
        for i in range(1, n): x[i] = 3.9*x[i-1]*(1-x[i-1])
        x = (x-x.mean())/x.std(); return A*x, {}
def job(args):
    nm, kind, A, k = args
    s = names.index(nm); x0 = norm(load_series(nm)[block_slice(d)]); mask = mask_for(d)
    th = TH[nm]; rec = {}
    rows = []
    for tr in range(NTR):
        rng = np.random.default_rng([SEED, 6, k, tr])
        y = iaaft(x0, rng)
        if kind == 'common_line':
            y2 = iaaft(norm(load_series(names[(s+1) % S])[block_slice(d)]), rng)
            sig, _ = inj('sine', A, rng); y = y+sig; y2 = y2+sig
            pm, _ = pair_stats([welch_X(y), welch_X(y2)]); rows.append({'xcoh_max|iaaft': pm[0, 1] >= th['xcoh_max|iaaft']})
            continue
        if A > 0:
            sig, _ = inj(kind, A, rng); y = y+sig
        o = block_stats(y, mask); r = {}
        for m in METHODS:
            for nn in NULLS:
                t = th[f'{m}|{nn}']
                if m in ('sampen', 'hfd'): r[f'{m}|{nn}'] = bool(np.isfinite(o[m]) and abs(o[m]-t[0]) >= t[1])
                else: r[f'{m}|{nn}'] = bool(o[m] >= t)
        rows.append(r)
    keys = rows[0].keys()
    return dict(series=nm, kind=kind, A=A, recovery={k2: float(np.mean([r[k2] for r in rows])) for k2 in keys})
if __name__ == '__main__':
    TH = make_thresholds(); json.dump(TH, open(WORK+'/inject_thresholds.json', 'w'), default=float)
    jobs = []; k = 0
    for nm in CHOSEN:
        for kind in ['sine', 'coupled', 'motif', 'chaos', 'common_line']:
            for A in LEVELS:
                if kind == 'common_line' and A == 0: continue
                jobs.append((nm, kind, A, k)); k += 1
    with Pool(int(sys.argv[1])) as p: res = p.map(job, jobs, chunksize=1)
    json.dump(dict(chosen=CHOSEN, levels=LEVELS, trials=NTR, results=res), open(WORK+'/inject_results.json', 'w'), default=float)
    print('done', len(res))
