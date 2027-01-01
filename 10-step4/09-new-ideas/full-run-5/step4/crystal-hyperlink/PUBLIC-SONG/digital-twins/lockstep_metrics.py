"""LOCKSTEP metrics (): phase-locking value, offset stability and drive-to-phase transfer between two series A and B (Kuramoto/Pikovsky synchronization methods)."""
import numpy as np
def analytic_phase(x, f_lo=None, f_hi=None, fs=1.0):
    x = np.asarray(x, float) - np.mean(x); n = len(x); X = np.fft.fft(x); f = np.fft.fftfreq(n, 1 / fs)
    h = np.zeros(n); h[0] = 1; h[1:(n + 1) // 2] = 2
    if n % 2 == 0: h[n // 2] = 1
    band = np.ones(n) if f_lo is None else ((np.abs(f) >= f_lo) & (np.abs(f) <= f_hi)).astype(float)
    return np.angle(np.fft.ifft(X * h * band))
def plv(pa, pb): return float(np.abs(np.mean(np.exp(1j * (pa - pb)))))
def offset_mean(pa, pb): return float(np.angle(np.mean(np.exp(1j * (pa - pb)))))
def offset_stability(pa, pb, nwin=10):                                  # circular sd of the window-mean offset (small = stable)
    n = len(pa) // nwin; m = [np.angle(np.mean(np.exp(1j * (pa[i * n:(i + 1) * n] - pb[i * n:(i + 1) * n])))) for i in range(nwin)]
    R = np.abs(np.mean(np.exp(1j * np.array(m)))); return float(np.sqrt(-2 * np.log(max(R, 1e-12))))
def plv_null_mean(n_eff): return float(np.sqrt(np.pi / (4 * n_eff)))        # Rayleigh mean of PLV for independent phases
def surrogate_plv(pa, pb, nsur=200, rng=None, minshift=None):
    rng = rng or np.random.default_rng(0); n = len(pa); minshift = minshift or n // 10
    return np.array([plv(pa, np.roll(pb, int(rng.integers(minshift, n - minshift)))) for _ in range(nsur)])
def phase_transfer(pa_unwrapped, pb_unwrapped, kick_idx, pre=100, post=(40, 100)):
    """Phase shift of A and B after each kick, relative to the linear (free-running) trend fitted over the PRE samples before the kick; mean over the POST window. Inputs are UNWRAPPED phases."""
    da = []; db = []; keep = []
    for j, k in enumerate(kick_idx):
        if k - pre < 0 or k + post[1] >= len(pa_unwrapped): continue
        tt = np.arange(-pre, 0); out = []
        for p in (pa_unwrapped, pb_unwrapped):
            c = np.polyfit(tt, p[k - pre:k], 1); tp = np.arange(post[0], post[1]); out.append(float(np.mean(p[k + post[0]:k + post[1]] - np.polyval(c, tp))))
        da.append(out[0]); db.append(out[1]); keep.append(j)
    return np.array(da), np.array(db), np.array(keep)
