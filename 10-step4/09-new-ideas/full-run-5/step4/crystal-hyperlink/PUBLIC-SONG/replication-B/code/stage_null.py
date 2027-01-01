import os
os.environ['OMP_NUM_THREADS']='1'; os.environ['OPENBLAS_NUM_THREADS']='1'; os.environ['MKL_NUM_THREADS']='1'
import numpy as np, sys, time
from multiprocessing import Pool
from repb_common import *
from repb_lib import *
names = series_names(); d, c = blocks()
X0 = None; MASK = None
def init():
    global X0, MASK
    X0 = [norm(load_series(n)[block_slice(d)]) for n in names]
    MASK = mask_for(d)
SURR = {'iaaft': iaaft, 'pr': phase_random, 'bg': bg_resample}
def rep(r):
    fn = f'{WORK}/null_{r:04d}.npz'
    if os.path.exists(fn): return r
    st = np.zeros((3, len(names), len(METHODS))); pmx = np.zeros((3, len(names), len(names)), np.float32); pmn = np.zeros_like(pmx)
    for ni, nt in enumerate(NULLS):
        Xs = []
        for si, x in enumerate(X0):
            rng = np.random.default_rng([SEED, 3, r, si, ni])
            y = SURR[nt](x, rng)
            o = block_stats(y, MASK)
            st[ni, si] = [o[m] for m in METHODS]
            Xs.append(welch_X(y))
        a, b = pair_stats(Xs); pmx[ni] = a; pmn[ni] = b
    np.savez(fn+'.tmp.npz', st=st, pmx=pmx, pmn=pmn); os.rename(fn+'.tmp.npz', fn)
    return r
if __name__ == '__main__':
    lo, hi, nw = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    with Pool(nw, initializer=init) as p:
        for i, r in enumerate(p.imap_unordered(rep, range(lo, hi))):
            if i % 25 == 0: print(i, time.strftime('%H:%M:%S'), flush=True)
