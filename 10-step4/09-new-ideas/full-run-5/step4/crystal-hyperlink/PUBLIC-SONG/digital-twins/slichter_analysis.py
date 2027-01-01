import numpy as np, pickle, json, sys
from scipy.stats import gamma
rng = np.random.default_rng(4460)
S = pickle.load(open("slichter_series.pkl", "rb"))
Tw = 480.0; H0 = 48.0                         # hours after the event: analysis window start, length
lines = [0.893244, 0.929536, 0.997262, 1.002738, 1.895982, 1.932274, 2.0, 2.005476]   # cycles per day
fgrid = np.arange(1 / 8.0, 1 / 3.5, 1 / (4 * Tw))                                      # cph
band = (1 / 6.0, 1 / 4.6)                                                              # 4.6-6.0 h
dt_h = 300.0 / 3600.0
def prep(res, t0_event):
    a = res["LHZ"]; t_start = a[0]; y = a[2] * 1e9; n = len(y)
    th = (t_start + np.arange(n) * a[1] - t0_event) / 3600.0
    sel = (th >= H0) & (th < H0 + Tw); th = th[sel]; y = y[sel]
    cols = [np.ones_like(th)] + [((th - th.mean()) / Tw) ** k for k in (1, 2, 3)]
    for f in lines: cols += [np.sin(2 * np.pi * f / 24 * th), np.cos(2 * np.pi * f / 24 * th)]
    has_p = "LDO" in res
    if has_p:
        pa = res["LDO"]; pn = len(pa[2]); pth = (pa[0] + np.arange(pn) * pa[1] - t0_event) / 3600.0
        p = np.interp(th, pth, pa[2] / 100.0); p = p - p.mean(); cols.append(p)
    X = np.stack(cols, 1); mask = np.ones(len(y), bool)
    for it in range(3):
        b, *_ = np.linalg.lstsq(X[mask], y[mask], rcond=None); r = y - X @ b
        hp = r - np.convolve(r, np.ones(12) / 12, mode="same"); mad = np.median(np.abs(hp - np.median(hp))) * 1.4826
        bad = np.abs(hp) > 6 * mad; k = np.convolve(bad.astype(float), np.ones(25), mode="same") > 0; mask = ~k
    r = np.where(mask, r, 0.0)
    adm = float(b[-1]) if has_p else None
    return th, r, mask, adm
def spectrum(th, r, mask):
    ph = 2 * np.pi * np.outer(th, fgrid)                           # t(h) x f(cph)
    A = (r[:, None] * np.cos(ph)).sum(0); B = (r[:, None] * np.sin(ph)).sum(0); n = mask.sum()
    return (2.0 / n) ** 2 * (A ** 2 + B ** 2)
def normalize(Sp):
    # running median background over +-12 percent in frequency, divided by ln 2 (median of exponential)
    bg = np.empty_like(Sp)
    for i, f in enumerate(fgrid):
        m = (fgrid > 0.88 * f) & (fgrid < 1.12 * f) & (np.abs(fgrid - f) > 0.0 )
        bg[i] = np.median(Sp[m]) / np.log(2)
    return Sp / bg
rec = {}; adms = {}
EV = {"tohoku2011": 1299822360.0 - 0, "chile2010": 0.0}
from obspy import UTCDateTime
EVT = {"tohoku2011": UTCDateTime("2011-03-11T05:46:00").timestamp, "chile2010": UTCDateTime("2010-02-27T06:34:00").timestamp}
levels = {}
for (sta, ev), res in S.items():
    th, r, mask, adm = prep(res, EVT[ev]); rec[(sta, ev)] = (th, r, mask); adms[f"{sta}.{ev}"] = adm
    Sp = spectrum(th, r, mask); inb = (fgrid > band[0]) & (fgrid < band[1])
    levels[f"{sta}.{ev}"] = float(np.sqrt(np.median(Sp[inb])))
print("median band amplitude (nm/s2) per record:", {k: round(v, 3) for k, v in levels.items()}); print("pressure admittance nm/s2/hPa:", adms, flush=True)
WK = None
def stack(records):
    Hs = []
    for th, r, mask in records: Hs.append(normalize(spectrum(th, r, mask)))
    w = WK if WK is not None else np.ones(len(Hs)); w = w / w.sum()
    return np.tensordot(w, np.array(Hs), 1), len(Hs)
_lv = np.array([levels[f"{a}.{b}"] for (a, b) in rec.keys()]); WK = 1.0 / _lv ** 2   # inverse noise-power weights (fixed before looking at the spectra)
M_eff = float(WK.sum() ** 2 / (WK ** 2).sum())
Hobs, M = stack(list(rec.values()))
# models (hours)
models = {"Crossley 1993": (4.7594, 5.3017, 5.9697), "Rogister 2003": (4.77, 5.31, 5.98), "Smylie 2009": (4.6776, 5.1814, 5.7991), "Rosat 2006": (4.64776, 5.24395, 5.83488)}
def local_max(H, f0, tol=1 / Tw):
    m = (fgrid > f0 - tol) & (fgrid < f0 + tol); return float(H[m].max())
def triplet_stat(H, per):
    return sum(local_max(H, 1 / p) for p in per)
dlt = np.arange(0.019, 0.0246, 0.0007)
f0g = fgrid[(fgrid > band[0]) & (fgrid < band[1])][::2]
Hint = lambda H, f: np.interp(f, fgrid, H)
def split_scan(H):
    best = (-1, None, None)
    for f0 in f0g:
        for d in dlt:
            fs = (f0 - d, f0, f0 + d)
            if fs[0] < band[0] - 0.012 or fs[2] > band[1] + 0.012: continue
            v = sum(Hint(H, f) for f in fs)
            if v > best[0]: best = (v, float(f0), float(d))
    return best
def band_max(H):
    inb = (fgrid > band[0]) & (fgrid < band[1]); i = np.argmax(H[inb]); return float(H[inb][i]), float(fgrid[inb][i])
obs = dict(band_max=band_max(Hobs), split_scan=split_scan(Hobs), models={k: triplet_stat(Hobs, v) for k, v in models.items()}, M=M)
print("observed:", obs, flush=True)
# null by phase-randomised surrogates (per record), full pipeline
def surrogate(r):
    F = np.fft.rfft(r); ph = rng.uniform(0, 2 * np.pi, len(F)); ph[0] = 0; return np.fft.irfft(np.abs(F) * np.exp(1j * ph), len(r))
NMC = int(sys.argv[1]) if len(sys.argv) > 1 else 120
nul = dict(band_max=[], split=[], models={k: [] for k in models})
for it in range(NMC):
    recs = [(th, np.where(mask, surrogate(r), 0.0), mask) for th, r, mask in rec.values()]
    H, _ = stack(recs); nul["band_max"].append(band_max(H)[0]); nul["split"].append(split_scan(H)[0])
    for k, v in models.items(): nul["models"][k].append(triplet_stat(H, v))
    if it % 20 == 0: print("mc", it, flush=True)
def pval(x, arr): return float((np.sum(np.array(arr) >= x) + 1) / (len(arr) + 1))
out = dict(label="Public seismometer proxy for the Slichter search (IU LHZ, EarthScope FDSN), NOT IGETS superconducting gravimeters (IGETS needs registered SFTP).", records=list(levels.keys()), M=M, window_hours=[H0, H0 + Tw], band_hours=[4.6, 6.0],
    band_noise_median_amplitude_nm_s2=levels, pressure_admittance_nm_s2_per_hPa=adms, observed=obs, n_null=NMC,
    M_eff=M_eff, weights=dict(zip([f'{a}.{b}' for (a,b) in rec.keys()], (WK/WK.sum()).tolist())), p_global=dict(band_max=pval(obs["band_max"][0], nul["band_max"]), splitting_law_scan=pval(obs["split_scan"][0], nul["split"]), models={k: pval(obs["models"][k], nul["models"][k]) for k in models}),
    null_95pct=dict(band_max=float(np.percentile(nul["band_max"], 95)), split=float(np.percentile(nul["split"], 95)), models={k: float(np.percentile(v, 95)) for k, v in nul["models"].items()}),
    null_99pct=dict(band_max=float(np.percentile(nul["band_max"], 99)), split=float(np.percentile(nul["split"], 99))),
    Hobs_peak_table=[dict(period_h=float(1 / fgrid[i]), H=float(Hobs[i])) for i in np.argsort(Hobs[(fgrid > band[0]) & (fgrid < band[1])])[::-1][:6]])
# injection: triplet at Crossley periods plus split-law, random phase per record, amplitude A in nm/s2
inj = []
thr = out["null_99pct"]["split"]
per = models["Crossley 1993"]
for A in [0.0, 0.05, 0.1, 0.2, 0.5, 1.0]:
    det = []; vals = []
    for it in range(30):
        recs = []
        for th, r, mask in rec.values():
            y = r.copy()
            for p in per: y = y + np.where(mask, A * np.sin(2 * np.pi * th / p + rng.uniform(0, 2 * np.pi)), 0.0)
            recs.append((th, y, mask))
        H, _ = stack(recs); v = split_scan(H)[0]; vals.append(v); det.append(v > thr)
    inj.append(dict(A_nm_s2=A, detect_fraction_at_null99=float(np.mean(det)), mean_stat=float(np.mean(vals))))
    print("inj", inj[-1], flush=True)
out["injection_crossley_triplet"] = inj; out["null99_split_threshold"] = thr
json.dump(out, open("slichter_results.json", "w"), indent=1, default=float)
print(json.dumps(out["p_global"]), out["null_99pct"])
