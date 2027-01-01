import numpy as np, json
from repb_common import *
names = series_names(); out = []
N = 2**21
for n in names:
    x = norm(load_series(n)[TIERA_START:TIERA_START+N]); x = x-x.mean()
    X = np.fft.rfft(x, 2*N); ac = np.fft.irfft(np.abs(X)**2)[:N]; ac /= ac[0]
    lags = np.arange(1, N//2)
    a = ac[1:N//2]
    thr = 5.3/np.sqrt(N)                       # ~Bonferroni 5% over 1e6 lags for white noise
    idx = np.argsort(-np.abs(a))[:5]
    pk = [(int(lags[i]), float(a[i])) for i in idx]
    nsig = int(np.sum(np.abs(a) > thr))
    out.append(dict(name=n, thr=float(thr), top_lags=pk, n_lags_above_thr=nsig, max_acf=float(np.abs(a).max())))
    print(f"{n:20s} max|acf|={np.abs(a).max():.4f}  top lag={pk[0]}  n>thr={nsig}", flush=True)
json.dump(out, open(WORK+'/acf_period.json', 'w'))
