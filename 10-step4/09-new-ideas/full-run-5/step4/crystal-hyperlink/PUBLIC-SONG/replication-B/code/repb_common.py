import numpy as np, glob, os, json
PS = '/workspace/legal/09-new-ideas/full-run-/step4/crystal-hyperlink-/PUBLIC-SONG'
RB = PS + '/replication-B'
WORK = RB + '/work'
SEED = 20261205
NBLK = 8192
NSURR = 1000
METHODS = ['mt_F', 'ls', 'bic', 'hht', 'sampen', 'hfd', 'mp']
NULLS = ['iaaft', 'pr', 'bg']
def series_names():
    fs = sorted(glob.glob(PS + '/residuals/RESIDUAL-*-.npy'))
    allnames = [os.path.basename(f)[len('RESIDUAL-'):-len('-.npy')] for f in fs]
    return [n for n in allnames if n not in EXCLUDED]
EXCLUDED = ['NOTE-decay_Th232']   # identically zero array (addendum 1)
def load_series(name):
    return np.load(f'{PS}/residuals/RESIDUAL-{name}-.npy')
def blocks():
    nb = 2646000 // NBLK
    rng = np.random.default_rng([SEED, 1])
    d = int(rng.integers(8, nb-8))
    while True:
        c = int(rng.integers(8, nb-8))
        if abs(c-d) > 1: break
    return d, c
def block_slice(b):
    return slice(b*NBLK, (b+1)*NBLK)
def mask_for(b):
    return np.random.default_rng([SEED, 2, b]).random(NBLK) < 0.6
TIERA_START = 250000
TIERA_LEN = 2**21

def norm(x):
    x = np.asarray(x, float); s = x.std()
    return x/s if s > 0 else x
