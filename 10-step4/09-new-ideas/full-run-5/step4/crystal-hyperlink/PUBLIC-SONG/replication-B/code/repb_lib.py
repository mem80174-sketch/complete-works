"""REPLICATION-B analysis library. Written from scratch (numpy/scipy only).
the project, with the AI assistant review (Project-tooling Bot). Public, open science."""
import numpy as np
from numpy.fft import rfft, irfft, fft
from scipy.signal.windows import dpss
from scipy.interpolate import CubicSpline
from scipy.ndimage import median_filter
from scipy.spatial import cKDTree

FS = 44100

# ---------------- surrogates ----------------
def phase_random(x, rng):
    X = rfft(x); n = len(X)
    ph = rng.uniform(0, 2*np.pi, n); ph[0] = 0
    if len(x) % 2 == 0: ph[-1] = 0
    return irfft(np.abs(X)*np.exp(1j*ph), len(x))

def iaaft(x, rng, iters=40):
    xs = np.sort(x); amp = np.abs(rfft(x))
    y = rng.permutation(x)
    prev = None
    for _ in range(iters):
        Y = rfft(y)
        y = irfft(amp*np.exp(1j*np.angle(Y)), len(x))
        order = np.argsort(y); r = np.empty(len(x), int); r[order] = np.arange(len(x))
        y = xs[r]
        if prev is not None and np.array_equal(r, prev): break
        prev = r
    return y

def bg_resample(x, rng, med=129):
    """Gaussian noise with the locally smoothed (running-median) spectrum of x: destroys narrow lines."""
    X = rfft(x); P = np.abs(X)**2
    Ps = median_filter(P, size=med, mode='reflect')/np.log(2)
    n = len(X)
    Y = np.sqrt(Ps/2)*(rng.standard_normal(n)+1j*rng.standard_normal(n))
    Y[0] = Y[0].real*np.sqrt(2)
    if len(x) % 2 == 0: Y[-1] = Y[-1].real*np.sqrt(2)
    return irfft(Y, len(x))

# ---------------- multitaper F-test ----------------
_TAPERS = {}
def tapers(n, NW=4.0, K=7):
    key = (n, NW, K)
    if key not in _TAPERS:
        h = dpss(n, NW, K)   # (K, n), unit energy
        _TAPERS[key] = (h, h.sum(axis=1))
    return _TAPERS[key]

def mt_ftest(x, NW=4.0, K=7, nfft=None):
    n = len(x); h, H0 = tapers(n, NW, K); nfft = nfft or n
    x = x - x.mean
    Y = rfft(h*x[None, :], nfft, axis=1)       # K x F
    ev = H0 != 0
    # zero-frequency taper response H_k(0); use all tapers with nonzero response
    num = (H0[ev, None]*Y[ev]).sum(0)/np.sum(H0[ev]**2)
    resid = (np.abs(Y - num[None, :]*H0[:, None])**2).sum(0)
    F = (K-1)*np.abs(num)**2*np.sum(H0**2)/np.maximum(resid, 1e-300)
    # dof: 2 and 2K-2 with all K tapers counted (only even tapers carry mean); standard Thomson form
    return F

def ftest_p(F, K=7):
    return (1+F/(K-1))**(-(K-1))   # survival of F(2,2K-2)

# ---------------- Lomb-Scargle via masked FFTs ----------------
def ls_power(x, mask):
    n = len(x); m = mask.astype(float)
    xm = (x - x[mask].mean)*m
    X = rfft(xm); Mf = fft(m); Nm = m.sum
    j = np.arange(len(X))
    M2 = Mf[(2*j) % n]
    C = X.real; S = -X.imag
    CC = 0.5*(Nm+M2.real); SS = 0.5*(Nm-M2.real); CS = -0.5*M2.imag
    den = CC*SS-CS**2
    with np.errstate(divide='ignore', invalid='ignore'):
        d = (C**2*SS+S**2*CC-2*C*S*CS)/den
    d[~np.isfinite(d)] = 0
    return d/np.sum(xm**2)

# ---------------- bicoherence ----------------
def bicoherence(x, L=256, fmax_bin=64):
    n = len(x); hop = L//2; w = np.hanning(L)
    segs = np.array([x[i:i+L]*w for i in range(0, n-L+1, hop)])
    segs = segs - segs.mean(1, keepdims=True)
    X = rfft(segs, axis=1)                # S x (L/2+1)
    S = X.shape[0]; nb = fmax_bin
    a = X[:, 1:nb+1]                       # f1 bins 1..nb
    i = np.arange(1, nb+1)
    idx = i[:, None]+i[None, :]            # f1+f2 bin
    valid = idx <= L//2
    idxc = np.minimum(idx, L//2)
    X3 = X[:, idxc]                        # S x nb x nb
    prod = a[:, :, None]*a[:, None, :]
    num = np.abs((prod*np.conj(X3)).mean(0))**2
    den = (np.abs(prod)**2).mean(0)*(np.abs(X3)**2).mean(0)
    b2 = num/den
    tri = np.tril(np.ones((nb, nb), bool)) & valid   # f1>=f2
    b2 = np.where(tri, b2, 0)
    return b2

# ---------------- Hilbert-Huang ----------------
def _extrema(h):
    d = np.diff(h)
    mx = np.where((d[:-1] > 0) & (d[1:] <= 0))[0]+1
    mn = np.where((d[:-1] < 0) & (d[1:] >= 0))[0]+1
    return mx, mn

def emd(x, max_imf=9, max_sift=10, sd_thr=0.2):
    n = len(x); t = np.arange(n)
    imfs = []; r = x.astype(float).copy
    for _ in range(max_imf):
        h = r.copy
        for _s in range(max_sift):
            mx, mn = _extrema(h)
            if len(mx) < 4 or len(mn) < 4: break
            tx = np.r_[0, mx, n-1]; tn = np.r_[0, mn, n-1]
            up = CubicSpline(tx, h[tx])(t); lo = CubicSpline(tn, h[tn])(t)
            hn = h-(up+lo)/2
            sd = np.sum((h-hn)**2)/max(np.sum(h**2), 1e-300)
            h = hn
            if sd < sd_thr: break
        imfs.append(h); r = r-h
        mx, mn = _extrema(r)
        if len(mx)+len(mn) < 6: break
    return np.array(imfs), r

def hht_stat(x):
    imfs, _ = emd(x - x.mean)
    from scipy.signal import hilbert
    tot = np.sum((x-x.mean)**2)
    best = 0.0; info = (0, 0.0)
    for i, im in enumerate(imfs):
        e = np.sum(im**2)/tot
        if e < 1e-3: continue
        z = hilbert(im); amp = np.abs(z)
        ph = np.unwrap(np.angle(z)); f = np.diff(ph)*FS/(2*np.pi)
        w = amp[:-1]**2
        mu = np.sum(w*f)/np.sum(w); sd = np.sqrt(np.sum(w*(f-mu)**2)/np.sum(w))
        q = sd/max(abs(mu), 1e-9)
        s = e/max(q, 1e-6)
        if s > best: best = s; info = (i+1, mu)
    return best, info

# ---------------- entropy / fractal dimension ----------------
def sampen(x, m=2, rfrac=0.2):
    x = (x-x.mean)/x.std; r = rfrac
    n = len(x)
    def cnt(mm):
        emb = np.lib.stride_tricks.sliding_window_view(x, mm)[:n-m]
        t = cKDTree(emb)
        return t.count_neighbors(t, r, p=np.inf)-len(emb)
    B = cnt(m); A = cnt(m+1)
    if A == 0 or B == 0: return np.nan
    return -np.log(A/B)

def higuchi(x, kmax=16):
    n = len(x); Lk = []
    ks = np.arange(1, kmax+1)
    for k in ks:
        L = []
        for m in range(k):
            idx = np.arange(m, n, k)
            if len(idx) < 3: continue
            d = np.abs(np.diff(x[idx])).sum
            L.append(d*(n-1)/((len(idx)-1)*k)/k)
        Lk.append(np.mean(L))
    p = np.polyfit(np.log(1/ks), np.log(Lk), 1)
    return p[0]

# ---------------- matrix profile (best motif) ----------------
def mp_best(x, m=64, excl=None):
    n = len(x); excl = excl or m
    c = np.cumsum(np.r_[0, x]); c2 = np.cumsum(np.r_[0, x*x])
    ns = n-m+1
    mu = (c[m:]-c[:-m])/m
    var = (c2[m:]-c2[:-m])/m-mu**2
    sd = np.sqrt(np.maximum(var, 1e-300))
    best = -1.0; bi = (0, 0)
    for k in range(excl, ns):
        p = x[:n-k]*x[k:]
        cp = np.cumsum(np.r_[0, p])
        dot = cp[m:]-cp[:-m]                      # length n-k-m+1 = ns-k
        L = ns-k
        r = (dot/m - mu[:L]*mu[k:k+L])/(sd[:L]*sd[k:k+L])
        j = np.argmax(r)
        if r[j] > best: best = r[j]; bi = (j, j+k)
    return best, bi

# ---------------- cross coherence ----------------
def welch_X(x, L=256):
    n = len(x); hop = L//2; w = np.hanning(L)
    segs = np.array([x[i:i+L]*w for i in range(0, n-L+1, hop)])
    segs = segs-segs.mean(1, keepdims=True)
    return rfft(segs, axis=1)       # S x F

def coherence_matrix(Xs):
    """Xs: list of S x F arrays -> coh[f,i,j] magnitude-squared coherence (F x P x P)."""
    A = np.stack(Xs, axis=2)        # S x F x P
    A = np.transpose(A, (1, 0, 2))  # F x S x P
    Sxy = np.einsum('fsp,fsq->fpq', np.conj(A), A)
    d = np.real(np.einsum('fpp->fp', Sxy))
    coh = np.abs(Sxy)**2/(d[:, :, None]*d[:, None, :])
    return coh

def pair_stats(Xs):
    coh = coherence_matrix(Xs)[1:-1]     # drop DC & Nyquist bins
    return coh.max(0), coh.mean(0)       # P x P each (max-over-bin, broadband mean)

# ---------------- bundle ----------------
def block_stats(x, mask, mp_n=4096, se_n=4096, with_info=False):
    out = {}
    ov = 4
    F = mt_ftest(x, nfft=ov*len(x)); lo = int(20/(FS/(ov*len(x))))+1
    Fm = F[lo:-2]; j = int(np.argmax(Fm)); out['mt_F'] = Fm[j]; out['mt_f'] = (j+lo)*FS/(ov*len(x))
    P = ls_power(x, mask); Pm = P[lo:-2]; j = int(np.argmax(Pm)); out['ls'] = Pm[j]; out['ls_f'] = (j+lo)*FS/len(x)
    b2 = bicoherence(x); out['bic'] = b2.max; k = np.unravel_index(np.argmax(b2), b2.shape); out['bic_f'] = ((k[0]+1)*FS/256, (k[1]+1)*FS/256)
    s, info = hht_stat(x); out['hht'] = s; out['hht_imf'] = info[0]; out['hht_f'] = info[1]
    out['sampen'] = sampen(x[:se_n]); out['hfd'] = higuchi(x)
    r, bi = mp_best(x[:mp_n]); out['mp'] = r; out['mp_i'] = bi
    return out
