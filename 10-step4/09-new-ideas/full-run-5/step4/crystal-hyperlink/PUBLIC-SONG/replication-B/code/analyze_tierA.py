import numpy as np, json
from scipy.stats import binom
from repb_common import *
FS = 44100
D = json.load(open(WORK+'/tierA_lines.json')); THR = D['THR']; M = D['M']
res = []; tot = 0
for s in D['series']:
    L = s['lines']; tot += s['n_lines']
    f = np.array([l['f'] for l in L[:100]]); F = np.array([l['F'] for l in L[:100]])
    best = None
    if len(f) >= 8:
        tol = 0.015; Ls = np.arange(2, 30001)
        # fraction of lines within tol of an integer multiple of fs/L
        ph = (f[None, :]*Ls[:, None]/FS) % 1.0; dist = np.minimum(ph, 1-ph)*FS/Ls[:, None]
        sc = (dist < tol).sum(1); k = int(np.argmax(sc)); chance = np.mean(2*tol*Ls[k]/FS) if False else min(1, 2*tol*Ls[k]/FS)
        pb = float(binom.sf(sc[k]-1, len(f), chance)); 
        best = dict(period_samples=int(Ls[k]), f0_Hz=float(FS/Ls[k]), matched=int(sc[k]), of=len(f), chance_frac=float(chance), binom_p=pb, p_global=float(min(1, pb*len(Ls))))
    res.append(dict(name=s['name'], n_lines_global5pct=s['n_lines'], max_F=s['max_F'], p_local_max=float((1+s['max_F']/6)**-6), p_global_sidak=float(1-(1-(1+s['max_F']/6)**-6)**M) if (1+s['max_F']/6)**-6*M < 1e-6 else float(min(1, M*(1+s['max_F']/6)**-6)),
                   top_lines=L[:5], max_A_over_sigma=max([l['A_over_sigma'] for l in L], default=0.0), n_above_p1e3=s['n_above_p1e3'], comb=best))
json.dump(dict(THR=THR, M=M, total_lines=tot, series=res), open(WORK+'/tierA_analysis.json', 'w'), indent=1)
print('total lines above global-5% threshold:', tot, ' expected by chance at global 5%: 0.05')
for r in res:
    c = r['comb']
    print(f"{r['name']:20s} lines={r['n_lines_global5pct']:7d} maxF={r['max_F']:9.1f} A/sig={r['max_A_over_sigma']:.4f} comb={None if not c else (c['period_samples'], c['matched'], c['of'], '%.1e'%c['p_global'])}")
