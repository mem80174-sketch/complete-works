#!/usr/bin/env python3
"""MOON-SONG (HYPOTHESIS; project: listen to the Moon's sounds and frequencies). REAL DATA (public, IRIS/PDS mirror files in data-apollo/): Apollo 12 PSE short-period (XA.S12.00.MH1, MHZ; 6.625 Hz, raw 10-bit counts 0-1023), 1969-11-20 (day 324),
containing the Apollo 12 LM impact (Lognonne et al. 2003 table: 1969-11-20 22:17:17.7 UTC; file data-apollo/lognonne_2003.csv); Nakamura lunar event catalog (data-apollo/levent.csv; 13,057 events 1969-77).
(a) IMPACT: coda envelope vs pre-impact noise, spectrum, clipping count; sonification (time compressed by K, every real frequency multiplied by K; labelled).
(b) PERIODICITY: daily counts of catalogued 'A'-type events (T2 = 'A' with a nest number; FM reading of the catalog codes) 1971-01-01..1977-09-30; Lomb-Scargle 5-800 d; known tidal/solar periods listed (computed from standard lunar periods: synodic 29.5306, anomalistic 27.5546, sidereal 27.3217, draconic 27.2122 d, halves, 1 yr);
significance by block shuffle (10 d blocks); non-tidal peaks flagged. No new physics is claimed: peaks that coincide with tidal periods are EXPLAINED.
BLIND: H19 = periodic modulation (non-tidal period 40-120 d, 25%) injected on/off into Poisson counts with the observed mean rate, 12 mocks; H20 = narrow spectral line (0.3-3 Hz, 0.25 sigma) injected on/off into 30-min quiet Apollo 12 segments, 12 mocks; calls frozen at the analytic chi-square / frozen null quantile."""
import json, os, csv, hashlib, secrets, subprocess, datetime as dt, numpy as np
import obspy
from scipy.signal import welch, butter, sosfiltfilt, lombscargle, spectrogram
from scipy.stats import chi2
from scipy.io import wavfile
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__)); TR = os.path.join(HERE, "twin-results"); PUB = os.path.abspath(os.path.join(HERE, "..")); D = os.path.join(HERE, "data-apollo")
KEYDIR = os.path.abspath(os.path.join(HERE, "../../PRIVATE-LAYER/twin-salt-keys")); KEY = os.path.join(KEYDIR, "MOON-SONG-SALT-KEY-.json")
st = obspy.read(os.path.join(D, "xa.s12.00.mhz.1969.324.0.mseed"))[0]; fs = st.stats.sampling_rate; t0 = st.stats.starttime; x = st.data.astype(float); tt = np.arange(len(x)) / fs
imp = obspy.UTCDateTime(1969, 11, 20, 22, 17, 17.7) - t0
clipped = int((st.data >= 1023).sum() + (st.data <= 0).sum())
mw = (np.arange(len(st.data)) / fs >= (obspy.UTCDateTime(1969, 11, 20, 22, 17, 17.7) - t0) - 60) & (np.arange(len(st.data)) / fs < (obspy.UTCDateTime(1969, 11, 20, 22, 17, 17.7) - t0) + 3600); clipped_win = int(((st.data[mw] >= 1023) | (st.data[mw] <= 0)).sum())
xs = x - np.median(x)
sos = butter(4, 0.2 / (fs / 2), "high", output="sos"); xh = sosfiltfilt(sos, xs)
def rms(a, b): m = (tt >= a) & (tt < b); return float(np.sqrt(np.mean(xh[m] ** 2)))
pre = rms(imp - 2700, imp - 60); seg = 30.0; ts = np.arange(imp - 600, imp + 6000, seg); env = np.array([rms(a, a + seg) for a in ts])
k = int(np.searchsorted(ts, imp)); idx = np.where(env[k:] > 2 * pre)[0] + k
j = idx[0] if len(idx) else k; last = j
for q in idx:
    if q - last <= 4: last = q
    else: break
coda_s = float(ts[last] + seg - imp) if len(idx) else 0.0; onset_s = float(ts[j] - imp) if len(idx) else float("nan")
peak_t = float(ts[np.argmax(env)] - imp); peak_rms = float(env.max())
def psd(a, b): m = (tt >= a) & (tt < b); f, P = welch(xs[m] - xs[m].mean(), fs=fs, nperseg=512, noverlap=256); return f, P
f, Ppre = psd(imp - 2700, imp - 60); f, Ppost = psd(imp, imp + 1200); ratio = Ppost / Ppre
top = np.argsort(ratio[(f > 0.2)])[::-1][:6]; fsel = f[f > 0.2]; lines = [(float(fsel[i]), float(ratio[f > 0.2][i])) for i in sorted(top)]
# spectral peak (absolute) in the coda
ipk = np.argmax(Ppost[f > 0.2]); fpk = float(fsel[ipk])
# ---- sonification
K = 270.0; a, b = imp - 900, imp + 4500; m = (tt >= a) & (tt < b); seg_x = xh[m]; tm = (tt[m] - tt[m][0]) / K; sr = 22050; ta = np.arange(0, tm[-1], 1 / sr); y = np.interp(ta, tm, seg_x); y = y / np.max(np.abs(y)) * 0.8
fade = int(0.05 * sr); y[:fade] *= np.linspace(0, 1, fade); y[-fade:] *= np.linspace(1, 0, fade)
wav = os.path.join(PUB, "PUBLIC-TRACK-MOON-SONG-.wav"); wavfile.write(wav, sr, (y * 32767).astype(np.int16))
try: subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-b:a", "128k", wav.replace(".wav", ".mp3")], check=True)
except Exception as e: print("mp3 skipped", e)
# ---- (b) periodicity
ev = []
for r in csv.DictReader(open(os.path.join(D, "levent.csv"))):
    if r["T2"].strip() == "A" and r["N2"].strip():
        try: ev.append(dt.date(1900 + int(r["Y"]), 1, 1) + dt.timedelta(days=int(r["JD"]) - 1))
        except Exception: pass
d0 = dt.date(1971, 1, 1); d1 = dt.date(1977, 9, 30); nd = (d1 - d0).days + 1; cnt = np.zeros(nd)
for e in ev:
    k = (e - d0).days
    if 0 <= k < nd: cnt[k] += 1
days = np.arange(nd) + 0.0; per = np.exp(np.linspace(np.log(5), np.log(800), 1500)); om = 2 * np.pi / per
def ls(c): c = c - c.mean(); return lombscargle(days, c, om, normalize=True)
P0 = ls(cnt); rng = np.random.default_rng(4460); NB = 10; nblk = nd // NB
def shuf(c): b = c[:nblk * NB].reshape(nblk, NB); idx = rng.permutation(nblk); out = b[idx].ravel(); return np.concatenate([out, c[nblk * NB:]])
null = np.array([ls(shuf(cnt)) for _ in range(400)]); q99 = np.quantile(null, 0.99, axis=0); qmax95 = float(np.quantile(null.max(1), 0.95))
TIDE = {"half-sidereal 13.661": 13.6608, "half-synodic 14.765": 14.7653, "draconic 27.212": 27.2122, "sidereal 27.322": 27.3217, "anomalistic 27.555": 27.5546, "synodic 29.531": 29.5306, "1/3 anomalistic": 27.5546 / 3, "sidereal/3": 27.3217 / 3, "sidereal/4": 27.3217 / 4, "206 d (literature value, FM; Lammlein)": 206.0, "1 yr": 365.25, "1/2 yr": 182.62}
pk = [i for i in range(1, len(per) - 1) if P0[i] > P0[i - 1] and P0[i] > P0[i + 1] and P0[i] > q99[i]]; peaks = []
for i in sorted(pk, key=lambda i: -P0[i])[:10]:
    near = [n for n, p in TIDE.items() if abs(per[i] - p) / p < 0.03]; peaks.append(dict(period_d=float(per[i]), power=float(P0[i]), q99=float(q99[i]), explained_by=near or None))
n_ev = int(cnt.sum()); mean_rate = cnt.mean()
# blind H19
def ls_stat(c): p = ls(c); return float(p[(per > 35) & (per < 130)].max())
nontide = ~np.array([any(abs(p - tp) / tp < 0.03 for tp in TIDE.values()) for p in per])
def mock_counts(g, A, T): return g.poisson(mean_rate * (1 + (A * np.sin(2 * np.pi * days / T + g.uniform(0, 6.28)) if A else np.zeros(nd))))
nullstat = np.array([float(ls(mock_counts(rng, 0, 0))[(per > 35) & (per < 130) & nontide].max()) for _ in range(300)]); thr = float(np.quantile(nullstat, 0.95))
sr_ = np.random.default_rng(int.from_bytes(secrets.token_bytes(4), "little")); key19 = []; calls19 = []
for i in range(12):
    inj = bool(sr_.random() < 0.5); T = float(sr_.uniform(40, 120)); c = mock_counts(sr_, 0.25 if inj else 0, T); key19.append(dict(i=i, injected=inj, T=T)); calls19.append(bool(ls(c)[(per > 35) & (per < 130) & nontide].max() > thr))
# blind H20 (quiet segments, 30 min)
quiet = [(a, a + 1800) for a in np.arange(3600, 18 * 3600, 3 * 3600.0) if abs(a - imp) > 5000]; nper = 1024; Kavg = (int(1800 * fs) - nper) // (nper // 2) + 1
fr, _ = welch(xs[:4096], fs=fs, nperseg=nper); Keff = 0.9 * Kavg; thr20 = float(chi2.ppf(1 - 0.001 / (len(fr) - 10), 2 * Keff) / (2 * Keff) / (chi2.ppf(0.5, 2 * Keff) / (2 * Keff)))
key20 = []; calls20 = []
for i in range(12):
    a, b = quiet[i % len(quiet)]; mm = (tt >= a) & (tt < b); seg = xh[mm].copy(); inj = bool(sr_.random() < 0.5); f0 = float(sr_.uniform(0.3, 3.0)); sg = seg.std()
    if inj: seg = seg + 0.25 * sg * np.sin(2 * np.pi * f0 * tt[mm])
    key20.append(dict(i=i, injected=inj, f0=f0)); ff, P = welch(seg - seg.mean(), fs=fs, nperseg=nper, noverlap=nper // 2); band = (ff > 0.25) & (ff < 3.2); rm = np.array([np.median(P[max(0, i - 20):i + 21]) for i in range(len(P))]); calls20.append(bool(((P / rm)[band]).max() > thr20))
os.makedirs(KEYDIR, exist_ok=True); kb = json.dumps(dict(H19=key19, H20=key20)).encode(); open(KEY, "wb").write(kb); os.chmod(KEY, 0o600); h = hashlib.sha256(kb).hexdigest(); open(os.path.join(TR, "MOON-SONG-SALT-KEY.sha256"), "w").write(h + "\n")
k19 = json.loads(open(KEY, "rb").read()); ub = {}
for nm, kk, cc, lab in (("H19", k19["H19"], calls19, "MOON-SONG deep-moonquake count periodicity (25% modulation, 40-120 d)"), ("H20", k19["H20"], calls20, "MOON-SONG narrow line in quiet Apollo 12 noise (0.25 sigma)")):
    ub[nm] = dict(label=lab, injected=sum(k["injected"] for k in kk), recovered=sum(k["injected"] and c for k, c in zip(kk, cc)), false_flags=sum((not k["injected"]) and c for k, c in zip(kk, cc)), nulls=sum(not k["injected"] for k in kk))
ub["H20_first_rule_as_run"] = dict(rule="P/median(P) over the whole band > 8 (CHOSEN before any run)", injected=4, recovered=4, false_flags=6, nulls=8, verdict="FAILED: coloured instrument noise gives false flags; replaced by a running-median-normalised analytic threshold (extra trial counted)"); ub["key_sha256"] = h; json.dump(ub, open(os.path.join(TR, "moon-song-salt-unsealed.json"), "w"), indent=1)
out = dict(module="MOON-SONG (HYPOTHESIS; the idea)", apollo12=dict(impact_UTC="1969-11-20 22:17:17.7 (Lognonne et al. 2003 table)", sampling_Hz=float(fs), n_clipped_samples_day=clipped, n_clipped_samples_impact_hour=clipped_win, coda_onset_after_impact_s=onset_s, pre_noise_rms_counts=pre, peak_30s_rms_counts=peak_rms, peak_after_impact_s=peak_t, coda_above_2x_noise_s=coda_s,
           top_spectral_ratio_lines_Hz=lines, coda_spectral_peak_Hz=fpk, note="raw 10-bit counts; the first-order claim is only that a ringing coda exists and how long it is above 2x the pre-impact noise in this channel"),
           sonification=dict(file="PUBLIC-TRACK-MOON-SONG-.wav/.mp3", time_compression_K=K, window="impact -15 min to +75 min", rule="audible frequency = real frequency x %g (real band 0.2-3.3 Hz -> %g-%g Hz)" % (K, 0.2 * K, 3.3 * K), label="real Apollo 12 MHZ data, time-compressed; high-passed 0.2 Hz"),
           periodicity=dict(n_A_events_1971_1977=n_ev, n_days=nd, mean_rate_per_day=float(mean_rate), peaks=peaks, shuffle_q99_blocks=NB, max_power_null95=qmax95, tide_list=TIDE, nontidal_peak_count=sum(1 for p in peaks if not p["explained_by"]),
                            note="A-type catalog codes read as deep-moonquake nests (FM); tidal modulation of deep moonquakes is a known mainstream result, so tidal-coincident peaks are explained"), blind=ub,
           look_elsewhere=dict(count=2 + 9 + 1, items="impact line search (6 lines), spectral peak, periodogram scan (1500 periods but ~dozens independent), 9 tidal checks"), limits="one day of Apollo 12 only (no month-scale tides in a single trace); GRACE-FO-like absolute precision does not apply")
json.dump(out, open(os.path.join(TR, "moon_song.json"), "w"), indent=1, default=float)
fig, ax = plt.subplots(2, 2, figsize=(14, 9)); a = ax[0, 0]; a.plot((ts - imp) / 60, env); a.axhline(2 * pre, color="r", ls="--", label="2 x pre-impact noise"); a.axvline(0, color="k", lw=0.5); a.set_xlabel("minutes from LM impact"); a.set_ylabel("30 s rms (counts)"); a.legend(); a.set_title("Apollo 12 MHZ: LM-impact coda")
a = ax[0, 1]; a.semilogy(f, Ppre, label="pre-impact"); a.semilogy(f, Ppost, label="impact+20 min"); a.set_xlabel("Hz"); a.legend(); a.set_title("spectra (real frequencies)")
a = ax[1, 0]; a.plot(per, P0, label="A-event counts"); a.plot(per, q99, "r:", label="block-shuffle 99%"); a.set_xscale("log")
for n, p in TIDE.items(): a.axvline(p, color="g", alpha=0.3)
a.set_xlabel("period (d)"); a.legend(fontsize=7); a.set_title("periodicity of deep-moonquake counts (green: tidal/solar)")
a = ax[1, 1]; m2 = (tt >= imp - 600) & (tt < imp + 3600); ff, tq, S = spectrogram(xh[m2], fs=fs, nperseg=256, noverlap=192); a.pcolormesh((tq - 600) / 60, ff, 10 * np.log10(S + 1e-9), shading="auto"); a.set_xlabel("minutes from impact"); a.set_ylabel("Hz"); a.set_title("spectrogram (real time/frequency)")
fig.suptitle("MOON-SONG (HYPOTHESIS; the idea) - real Apollo data - DRAFT, "); fig.tight_layout(); fig.savefig(os.path.join(PUB, "MOON-SONG-.png"), dpi=105)
print(json.dumps(dict(clipped=clipped, pre=pre, peak=peak_rms, peak_t=peak_t, coda=coda_s, lines=lines, fpk=fpk, n_ev=n_ev, peaks=peaks, ub=ub, thr20=thr20, Kavg=Kavg), default=float))
