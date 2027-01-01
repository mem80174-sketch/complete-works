"""DEEP-DIG part B helpers: calibrated spectral tests, surrogates, complexity measures."""
import math
import numpy as np
from scipy import signal, stats
from scipy.fft import rfft, irfft, rfftfreq

SR = 44100
LSB = 1.0 / 32767.0

def phase_rand(x, rng):
    X = rfft(x)
    ph = rng.uniform(0, 2*np.pi, len(X)); ph[0] = 0
    if len(x) % 2 == 0: ph[-1] = 0
    return irfft(np.abs(X) * np.exp(1j*ph), n=len(x))

def iaaft(x, rng, it=30):
    A = np.abs(rfft(x)); s = np.sort(x)
    y = rng.permutation(x)
    for _ in range(it):
        Y = rfft(y); y = irfft(A * np.exp(1j*np.angle(Y)), n=len(x))
        y = s[np.argsort(np.argsort(y))]
    return y

_DP = {}
def dpss(n, NW=4, K=7):
    if n not in _DP:
        _DP[n] = signal.windows.dpss(n, NW, K)
    return _DP[n]

def mt_ftest(x, NW=4, K=7):
    """Thomson harmonic F-test; returns freqs, F, p (F(2,2K-2))."""
    n = len(x); V = dpss(n, NW, K)
    Y = np.stack([rfft(V[k]*x) for k in range(K)])
    U0 = V.sum(axis=1)
    mu = (U0[:, None]*Y).sum(0) / (U0**2).sum()
    num = (K-1) * np.abs(mu)**2 * (U0**2).sum()
    den = (np.abs(Y - U0[:, None]*mu[None, :])**2).sum(0)
    F = num / (den + 1e-300)
    p = stats.f.sf(F, 2, 2*K-2)
    return rfftfreq(n, 1/SR), F, p

def bh_line_p(x, med_w=101):
    """Blackman-Harris periodogram, local running median, exponential calibration p=exp(-P/mean)."""
    n = len(x); w = signal.windows.blackmanharris(n)
    P = np.abs(rfft(x*w))**2
    from scipy.ndimage import median_filter
    m = median_filter(P, size=med_w, mode="reflect") / math.log(2)
    xn = P / (m + 1e-300)
    return rfftfreq(n, 1/SR), xn, np.exp(-xn)

def old_count(x, zt=7.1502):
    nn = len(x); w = np.hanning(nn); ps = np.abs(rfft(x*w))**2
    med = np.median(ps); z = (ps-med)/med
    c = (z[2:-2] >= zt) & (z[2:-2] >= z[1:-3]) & (z[2:-2] >= z[3:-1])
    f = rfftfreq(nn, 1/SR)[2:-2][c]
    return int(c.sum()), f

def flatness(x):
    f, P = signal.welch(x, fs=SR, nperseg=8192)
    P = P[1:]
    return float(np.exp(np.mean(np.log(P+1e-300))) / np.mean(P))

def higuchi(x, kmax=10):
    N = len(x); Lk = []
    ks = np.arange(1, kmax+1)
    for k in ks:
        Lm = []
        for m in range(k):
            idx = np.arange(m, N, k)
            if len(idx) < 2: continue
            Lm.append(np.sum(np.abs(np.diff(x[idx]))) * (N-1) / ((len(idx)-1)*k) / k)
        Lk.append(np.mean(Lm))
    return float(-np.polyfit(np.log(ks), np.log(Lk), 1)[0])

def sampen(x, m=2, r=0.2):
    x = np.asarray(x); r = r*np.std(x); N = len(x)
    def cnt(mm):
        T = np.lib.stride_tricks.sliding_window_view(x, mm)[:N-m]
        c = 0
        for i in range(len(T)-1):
            d = np.max(np.abs(T[i+1:]-T[i]), axis=1)
            c += np.sum(d <= r)
        return c
    B = cnt(m); A = cnt(m+1)
    return float(-np.log((A+1e-12)/(B+1e-12)))

def bicoherence(x, nfft=256, maxseg=4096):
    segs = np.lib.stride_tricks.sliding_window_view(x, nfft)[::nfft][:maxseg]
    w = np.hanning(nfft)
    X = np.fft.rfft((segs - segs.mean(1, keepdims=True))*w, axis=1)
    H = nfft//4
    i1, i2 = np.meshgrid(np.arange(1, H), np.arange(1, H), indexing="ij")
    num = np.zeros(i1.shape, complex); d1 = np.zeros(i1.shape); d2 = np.zeros(i1.shape)
    for s in range(0, len(X), 512):
        Xs = X[s:s+512]
        a = Xs[:, i1]*Xs[:, i2]; c = np.conj(Xs[:, i1+i2])
        num += (a*c).sum(0); d1 += (np.abs(a)**2).sum(0); d2 += (np.abs(c)**2).sum(0)
    b2 = np.abs(num)**2 / (d1*d2 + 1e-300)
    f = np.fft.rfftfreq(nfft, 1/SR)[1:H]
    return f, b2, len(X)

def envelope_spectrum(x, block=441):
    e = (x[:len(x)//block*block]**2).reshape(-1, block).mean(1)
    e = e - e.mean()
    fs = SR / block
    P = np.abs(rfft(e*np.hanning(len(e))))**2
    return rfftfreq(len(e), 1/fs), P, e, fs
