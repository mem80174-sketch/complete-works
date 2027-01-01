import os
os.environ['OMP_NUM_THREADS']='1'
import numpy as np, sys, json
from multiprocessing import Pool
from repb_common import *
from repb_lib import *
import stage_tierA as TA
nind = 2**20; S = len(series_names()); M = nind*S   # native bins N/2 per series (addendum 2)
THR = 6*((0.05/M)**(-1/6)-1)
SER = ['FULLMIX', 'NOTE-Hbeta_vis', 'NOTE-528']
LEV = [0.004, 0.008, 0.016, 0.032, 0.064]
NTR = 8
def job(a):
    nm, A, tr = a
    rng = np.random.default_rng([SEED, 9, SER.index(nm), int(A*1e4), tr])
    x = norm(load_series(nm)[TIERA_START:TIERA_START+TIERA_LEN]); n = len(x)
    f = rng.uniform(200, 20000); t = np.arange(n)
    x = x + A*np.sin(2*np.pi*f*t/FS+rng.uniform(0, 6.28))
    F, lo = TA.tierA_F(x); nfft = TA.OV*n
    i0 = int(round(f/(FS/nfft)))-lo
    Fm = float(F[max(0, i0-12):i0+13].max())
    return dict(series=nm, A=A, f=float(f), F=Fm, recovered=bool(Fm >= THR))
if __name__ == '__main__':
    jobs = [(nm, A, tr) for nm in SER for A in LEV for tr in range(NTR)]
    with Pool(int(sys.argv[1])) as p: res = p.map(job, jobs, chunksize=1)
    json.dump(dict(THR=THR, series=SER, levels=LEV, trials=NTR, results=res), open(WORK+'/tierA_inject.json', 'w'))
    print('done')
