"""Stage 2: extra surrogates for cells with local p<=0.01 against their appropriate null; confirmation-block replication."""
import os
os.environ['OMP_NUM_THREADS']='1'
import numpy as np, json, sys
from multiprocessing import Pool
from repb_common import *
from repb_lib import *
names = series_names(); d, c = blocks()
R = np.load(WORK+'/real_blocks.npz', allow_pickle=True)
NEXTRA = {'iaaft': 0, 'pr': 0, 'bg': 0}   # addendum 2: disc extension replaced by z/GPD extrapolation; conf-block only
CONF = 1000
SURR = {'iaaft': iaaft, 'pr': phase_random, 'bg': bg_resample}
def one_stat(m, y, mask):
    if m == 'mt_F':
        F = mt_ftest(y, nfft=4*len(y)); lo = int(20/(FS/(4*len(y))))+1; return F[lo:-2].max()
    if m == 'ls':
        P = ls_power(y, mask); lo = int(20/(FS/len(y)))+1; return P[lo:-2].max()
    if m == 'bic': return bicoherence(y).max()
    if m == 'hht': return hht_stat(y)[0]
    if m == 'sampen': return sampen(y[:4096])
    if m == 'hfd': return higuchi(y)
    if m == 'mp': return mp_best(y[:4096])[0]
def job(a):
    s, m, nn, blk, seed0, n = a
    nm = names[s]; x = norm(load_series(nm)[block_slice(blk)]); mask = mask_for(blk)
    out = []
    for r in range(n):
        rng = np.random.default_rng([SEED, 7, blk, s, METHODS.index(m), NULLS.index(nn), seed0+r])
        out.append(one_stat(m, SURR[nn](x, rng), mask))
    return out
if __name__ == '__main__':
    cells = json.load(open(sys.argv[1]))      # list of dict(s,m,nn)
    nw = int(sys.argv[2]); res = []
    jobs = []
    for ci, cell in enumerate(cells):
        for blk, n in [(d, NEXTRA[cell['nn']]), (c, CONF)]:
            chunk = 250
            for s0 in range(0, n, chunk): jobs.append((cell['s'], cell['m'], cell['nn'], blk, s0, min(chunk, n-s0)))
    with Pool(nw) as p: outs = p.map(job, jobs, chunksize=1)
    agg = {}
    for (s, m, nn, blk, s0, n), o in zip(jobs, outs): agg.setdefault((s, m, nn, blk), []).extend(o)
    json.dump([dict(s=k[0], m=k[1], nn=k[2], blk=k[3], vals=v) for k, v in agg.items()], open(WORK+'/stage2_nulls.json', 'w'))
    print('done')
