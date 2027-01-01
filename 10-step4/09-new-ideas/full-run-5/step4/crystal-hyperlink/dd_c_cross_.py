"""DEEP-DIG part C: coherence matrix, bicoherence vs surrogates, wavelet, EMD/HHT, persistent homology; PNGs."""
import json, math, os, sys, time
from pathlib import Path
import numpy as np
from scipy import signal
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).parent))
import dd_b_lib_t4460u as B
D = Path("PUBLIC-SONG/deep-dig"); RES = Path("PUBLIC-SONG/residuals")
t0 = time.time()
files = sorted(RES.glob("RESIDUAL-*.npy"))
names = [f.name.replace("RESIDUAL-", "").replace("-.npy", "") for f in files]
NS = 2**20
X = np.stack([np.load(f, mmap_mode="r")[44100:44100+NS].astype(np.float64) for f in files])
out = {}
def savepng(fig, name):
    p = D/name; tmp = str(p)+".tmp.png"
    fig.savefig(tmp, dpi=130, bbox_inches="tight"); plt.close(fig)
    if not p.exists(): os.replace(tmp, p); os.chmod(p, 0o600)
    else: os.remove(tmp)
# zero-lag correlation
sd = X.std(1); sd[sd == 0] = np.inf
Cm = np.corrcoef(np.where(np.isfinite(sd)[:, None], X, np.random.default_rng(0).normal(size=X.shape)*1e-30))
np.fill_diagonal(Cm, np.nan)
iu = np.triu_indices(len(names), 1)
vals = Cm[iu]
null_sd = 1/math.sqrt(NS)
big = [(names[i], names[j], float(Cm[i, j])) for i, j in zip(*iu) if abs(Cm[i, j]) > 6*null_sd]
out["corr_matrix"] = dict(n_pairs=len(vals), null_sd=null_sd, max_abs=float(np.nanmax(np.abs(vals))),
                          pairs_above_6sd=sorted(big, key=lambda t: -abs(t[2]))[:40], n_pairs_above_6sd=len(big))
# MSC coherence matrix (50-5000 Hz mean)
M = np.full((len(names), len(names)), np.nan)
for i in range(len(names)):
    for j in range(i+1, len(names)):
        if not (np.isfinite(sd[i]) and np.isfinite(sd[j])): continue
        f, C = signal.coherence(X[i], X[j], fs=44100, nperseg=4096)
        M[i, j] = M[j, i] = C[(f > 50) & (f < 5000)].mean()
nseg = 2*NS//4096 - 1
out["msc_matrix"] = dict(expected_null_mean_approx=1.0/nseg, mean=float(np.nanmean(M)), max=float(np.nanmax(M)),
                         argmax=[names[k] for k in np.unravel_index(np.nanargmax(M), M.shape)])
fig, ax = plt.subplots(figsize=(9, 8)); im = ax.imshow(M, cmap="viridis", vmin=0, vmax=min(1, np.nanmax(M)))
ax.set_xticks(range(len(names))); ax.set_xticklabels(names, rotation=90, fontsize=5); ax.set_yticks(range(len(names))); ax.set_yticklabels(names, fontsize=5)
plt.colorbar(im, label="mean MSC 50-5000 Hz"); ax.set_title("Residual coherence matrix (44 arrays)")
savepng(fig, "RESIDUAL-COHERENCE-MATRIX-.png")
print("coh", round(time.time()-t0), flush=True)
# bicoherence: fullmix + 3 voices; surrogates for fullmix
bi = {}
rng = np.random.default_rng(5)
for nm in ["FULLMIX", "NOTE-percussion_eye", "NOTE-HIS41", "NOTE-harmonica"]:
    k = names.index(nm); f, b2, nsg = B.bicoherence(X[k])
    bi[nm] = dict(max=float(b2.max()), mean=float(b2.mean()), n_segments=nsg, argmax_f1_f2=[float(f[i]) for i in np.unravel_index(b2.argmax(), b2.shape)])
    if nm == "FULLMIX": b2_full = b2; fb = f
    if nm == "NOTE-percussion_eye": b2_perc = b2
sur = []
for s in range(19):
    _, b2s, _ = B.bicoherence(B.phase_rand(X[names.index("FULLMIX")], rng)); sur.append((b2s.max(), b2s.mean()))
sur = np.array(sur)
bi["FULLMIX"]["surr_max_mean_sd"] = [float(sur[:, 0].mean()), float(sur[:, 0].std())]
bi["FULLMIX"]["surr_mean_mean_sd"] = [float(sur[:, 1].mean()), float(sur[:, 1].std())]
bi["FULLMIX"]["rank_p_max"] = float((1+np.sum(sur[:, 0] >= bi["FULLMIX"]["max"]))/20)
bi["expected_null_b2_approx"] = 1.0/bi["FULLMIX"]["n_segments"]
out["bicoherence"] = bi
fig, axs = plt.subplots(1, 3, figsize=(15, 4.6))
for ax, (b2, t) in zip(axs, [(b2_full, "full-mix residual"), (b2_perc, "percussion-voice residual"), (b2s, "phase-randomized surrogate")]):
    im = ax.imshow(b2.T, origin="lower", extent=[fb[0], fb[-1], fb[0], fb[-1]], cmap="magma", vmin=0, vmax=max(5/bi['FULLMIX']['n_segments'], float(b2_perc.max())))
    ax.set_title("bicoherence: " + t); ax.set_xlabel("f1 Hz"); ax.set_ylabel("f2 Hz")
plt.colorbar(im, ax=axs, label="b^2"); savepng(fig, "BICOHERENCE-MAP-.png")
print("bic", round(time.time()-t0), flush=True)
# wavelet (Morlet) on envelope of fullmix vs FT surrogate envelopes
import pywt
k = names.index("FULLMIX")
fe, Pe, e, fs = B.envelope_spectrum(np.load(files[k]))
scales = np.geomspace(2, 512, 40)
cw, freqs = pywt.cwt(e, scales, "morl", sampling_period=1/fs)
pw = (np.abs(cw)**2).mean(1)
sp = []
full = np.load(files[k])
for s in range(19):
    _, _, es, _ = B.envelope_spectrum(B.phase_rand(full, rng)); c2, _ = pywt.cwt(es, scales, "morl", sampling_period=1/fs); sp.append((np.abs(c2)**2).mean(1))
sp = np.array(sp); zsc = (pw - sp.mean(0))/(sp.std(0)+1e-300)
out["wavelet_envelope"] = dict(freqs_Hz=[float(v) for v in freqs], z_vs_surrogates=[float(v) for v in zsc], max_abs_z=float(np.max(np.abs(zsc))),
                               argmax_f=float(freqs[np.argmax(np.abs(zsc))]))
print("wav", round(time.time()-t0), flush=True)
# EMD / HHT on 20000-sample segment of fullmix vs white uniform
from PyEMD import EMD
def emd_stats(x):
    imfs = EMD(spline_kind="cubic").emd(x, max_imf=10)
    en = (imfs**2).mean(1); per = []
    from scipy.signal import hilbert
    for im in imfs:
        zc = np.sum(np.diff(np.sign(im)) != 0); per.append(2*len(im)/max(zc, 1))
    return imfs.shape[0], en/en.sum(), np.array(per)
seg = full[len(full)//2: len(full)//2+20000]
nI, en, per = emd_stats(seg)
wseg = rng.uniform(-0.5, 0.5, 20000)*B.LSB
nW, enW, perW = emd_stats(wseg)
sl = np.polyfit(np.log(per[:-1]), np.log(en[:-1]), 1)[0]; slW = np.polyfit(np.log(perW[:-1]), np.log(enW[:-1]), 1)[0]
out["emd_hht"] = dict(n_imfs=int(nI), energy_share=[float(v) for v in en], mean_period_samples=[float(v) for v in per],
                      log_energy_vs_log_period_slope=float(sl), white_noise_slope=float(slW),
                      note="Wu & Huang (2004): for white noise EMD acts as a dyadic filter bank; IMF periods roughly double and log-energy vs log-period slope is near -1.")
print("emd", round(time.time()-t0), flush=True)
# persistent homology
from ripser import ripser
def h1max(x):
    pts = np.stack([x[:-2], x[1:-1], x[2:]], 1)[:500]
    dg = ripser(pts/np.std(pts), maxdim=1)["dgms"][1]
    return float((dg[:, 1]-dg[:, 0]).max()) if len(dg) else 0.0
seg5 = full[len(full)//2: len(full)//2+502]
h = h1max(seg5); hs = [h1max(B.phase_rand(seg5, rng)) for _ in range(19)]
out["persistent_homology"] = dict(H1_max_persistence=h, surr_mean=float(np.mean(hs)), surr_sd=float(np.std(hs)),
                                  rank_p=float((1+np.sum(np.array(hs) >= h))/20))
# surrogate distribution PNG (Higuchi & sampen from part B, bicoherence max)
pb = json.load(open(D/"DD-PART-B-PER-ARRAY-.json"))
rows = pb["rows"]
fig, axs = plt.subplots(1, 3, figsize=(15, 4))
zh = [(r["higuchi"]-r["higuchi_surr_mean"])/max(r["higuchi_surr_sd"], 1e-12) for r in rows]
zs = [(r["sampen"]-r["sampen_surr_mean"])/max(r["sampen_surr_sd"], 1e-12) for r in rows if np.isfinite(r["sampen"])]
axs[0].hist(zh, bins=20); axs[0].set_title("Higuchi FD: z vs surrogates (44 arrays)")
axs[1].hist(zs, bins=20); axs[1].set_title("Sample entropy: z vs IAAFT")
axs[2].hist(sur[:, 0], bins=10, label="surrogates"); axs[2].axvline(bi["FULLMIX"]["max"], color="r", label="full-mix residual"); axs[2].legend(); axs[2].set_title("bicoherence max")
savepng(fig, "SURROGATE-DISTRIBUTIONS-.png")
out["runtime_s"] = round(time.time()-t0)
p = D/"DD-PART-C-CROSS-.json"
if not p.exists():
    fd = os.open(p, os.O_WRONLY|os.O_CREAT|os.O_EXCL, 0o600); os.write(fd, json.dumps(out, indent=1).encode()); os.close(fd)
print(json.dumps(out, indent=1)[:5000])
