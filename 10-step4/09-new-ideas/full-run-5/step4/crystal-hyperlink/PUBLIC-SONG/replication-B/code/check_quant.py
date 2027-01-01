import numpy as np, json
from scipy.stats import kurtosis, chi2
from repb_common import *
LSB = 2.0**-15; H = LSB/2
rows = []
for n in series_names():
    x = load_series(n); nz = x[x != 0] if False else x
    seg = x[TIERA_START:TIERA_START+TIERA_LEN]
    r = dict(name=n, max_abs_over_halfLSB=float(np.abs(x).max()/H), rms_over_LSB_sqrt12=float(x.std()/(LSB/np.sqrt(12))), kurtosis_excess=float(kurtosis(seg)), frac_nonzero=float(np.count_nonzero(x)/len(x)))
    hist, _ = np.histogram(seg, bins=64, range=(-H, H)); e = hist.sum()/64
    r['hist_chi2_uniform_p'] = float(chi2.sf(((hist-e)**2/e).sum(), 63)); r['frac_inside_halfLSB'] = float(hist.sum()/len(seg))
    rows.append(r)
json.dump(rows, open(WORK+'/check_quant.json', 'w'), indent=1)
for r in rows: print(f"{r['name']:20s} max/halfLSB={r['max_abs_over_halfLSB']:.4f} rms/(LSB/sqrt12)={r['rms_over_LSB_sqrt12']:.4f} exkurt={r['kurtosis_excess']:+.3f} chi2p={r['hist_chi2_uniform_p']:.3f} nz={r['frac_nonzero']:.3f}")
