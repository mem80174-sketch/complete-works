import os
os.environ['OMP_NUM_THREADS']='1'
import numpy as np, sys, time
from multiprocessing import Pool
from repb_common import *
from repb_lib import *
names = series_names()
OV = 4; NW = 4.0; K = 7
def tierA_F(x):
    """full-length multitaper harmonic F-test, oversampled x4; returns F array (float32) for f>=20 Hz"""
    n = len(x); h, H0 = tapers(n, NW, K); nfft = OV*n
    x = x - x.mean()
    Y = np.empty((K, nfft//2+1), np.complex64)
    for k in range(K): Y[k] = rfft(h[k]*x, nfft)
    ev = np.abs(H0) > 1e-3
    num = np.zeros(Y.shape[1], np.complex64)
    for k in np.where(ev)[0]: num += np.complex64(H0[k])*Y[k]
    num /= np.sum(H0[ev]**2)
    resid = np.zeros(Y.shape[1], np.float32)
    for k in range(K): resid += np.abs(Y[k]-num*np.float32(H0[k]))**2
    F = (K-1)*np.abs(num)**2*np.sum(H0**2)/np.maximum(resid, 1e-30)
    lo = int(20/(FS/nfft))+1
    return F[lo:-2].astype(np.float32), lo
def job(n):
    x = norm(load_series(n)[TIERA_START:TIERA_START+TIERA_LEN])
    F, lo = tierA_F(x)
    # keep top 40 local maxima separated by >= 1 base-resolution bin (OV*... ) 
    sep = OV*4
    idx = np.argsort(F)[::-1][:4000]; keep = []
    for i in idx:
        if all(abs(i-j) > sep for j in keep): keep.append(i)
        if len(keep) >= 40: break
    nfft = OV*len(x)
    fr = [(i+lo)*FS/nfft for i in keep]
    return n, fr, [float(F[i]) for i in keep], float(np.sqrt(np.mean(x**2)))
if __name__ == '__main__':
    nw = int(sys.argv[1])
    with Pool(nw) as p: res = p.map(job, names, chunksize=1)
    import json
    json.dump(res, open(WORK+'/tierA_top.json', 'w'))
    print('done')
