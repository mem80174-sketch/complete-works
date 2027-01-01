import os
os.environ['OMP_NUM_THREADS']='1'
import numpy as np, sys, json
from multiprocessing import Pool
from scipy.signal import find_peaks
from repb_common import *
from repb_lib import *
import stage_tierA as TA
names = series_names()
nind = 2**20   # native bins N/2 (addendum 2)
M = nind*len(names)
THR = 6*((0.05/M)**(-1/6)-1)       # analytic F threshold for global (Bonferroni) 5% over all tierA tests
def job(n):
    raw = load_series(n)[TIERA_START:TIERA_START+TIERA_LEN]
    sig = float(raw.std()); x = norm(raw)
    F, lo = TA.tierA_F(x); nfft = TA.OV*len(x)
    pk, _ = find_peaks(F, height=THR, distance=TA.OV*6)
    t = np.arange(len(x)); w = np.hanning(len(x))
    lines = []
    ntot = len(pk); pk = pk[np.argsort(-F[pk])][:300]
    for p in pk:
        f = (p+lo)*FS/nfft
        z = np.sum(w*x*np.exp(-2j*np.pi*f*t/FS)); A = 2*abs(z)/np.sum(w)   # amplitude in units of sigma
        lines.append(dict(f=float(f), F=float(F[p]), A_over_sigma=float(A), p_local=float((1+F[p]/6)**-6)))
    lines.sort(key=lambda d: -d['F'])
    return dict(name=n, sigma=sig, n_lines=ntot, max_F=float(F.max()), lines=lines[:300],
                n_above_old_thr=int(len(find_peaks(F, height=125.85, distance=TA.OV*6)[0])), n_above_p1e3=int(len(find_peaks(F, height=6*((1e-3)**(-1/6)-1), distance=TA.OV*6)[0])))
if __name__ == '__main__':
    nw = int(sys.argv[1])
    with Pool(nw) as p: res = p.map(job, names, chunksize=1)
    json.dump(dict(THR=THR, nind=nind, M=M, series=res), open(WORK+'/tierA_lines.json', 'w'))
    print('done', THR)
