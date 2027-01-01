#!/usr/bin/env python3
"""BH-BREATH / CCC rings read 'like tree rings' () - the project reading. LABEL: HYPOTHESIS / DISPUTED.
Gurzadyan & Penrose 2010 (arXiv:1011.3706) reported concentric low-variance circles in WMAP; null replies: Wehus & Eriksen 2011 ApJL 733 L29,
Moss, Scott & Zibin 2011 JCAP 04 033, Hajian 2011 ApJL 740 L52 (consistent with Gaussian LCDM skies). Hawking points: An, Meissner, Nurowski & Penrose
2020 MNRAS 495 3403; rebuttal Jow & Scott 2020 JCAP 03 021. (verified earlier this run.)
DATA: Planck 2018 SMICA-noSZ temperature map (Zenodo record 16283859, md5 checked), Galactic |b| < 30 deg masked (Planck common mask not reachable;
a conservative latitude cut is used, identical for data and sims). Sims: Gaussian skies from the Planck 2018 TT full spectrum (COM_PowerSpect_CMB-TT-full_R3.01,
smoothed for l > 30), same beam/pixel/smoothing/mask.
Tree-ring statistics per sky, ALL vs the Gaussian sims (look-elsewhere: max-statistic over centres x radii): ring count, radius distribution,
nesting (centres with >= 2 rings; ring spacing), profile shape (neighbour z), ring mean temperature.
Twin: injected low-variance rings in sims, recovery vs depth. Cannot prove a previous aeon."""
import numpy as np, healpy as hp, json, os, time
from astropy.io import fits
from scipy.stats import ks_2samp
HERE = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(446088); R = {}
PL = os.environ.get("PLANCK_DIR", "/workspace/baorewind-/planck")
CNS = int(os.environ.get("CCC_CNS", "16")); NSIDE = 128; FWHM_DEG = 1.0; NSIM = int(os.environ.get("CCC_NSIM", "100")); BCUT = 30.0
RADII = np.arange(2.0, 20.01, 0.5); WIDTH = 0.5; ZTH = -3.0; nb = len(RADII)
t0 = time.time()
m = fits.getdata(os.path.join(PL, "COM_CMB_IQU-smica-nosz_2048_R3.00_full.fits"), 1)["I_STOKES"].astype(np.float64)
m = hp.reorder(m, n2r=True) * 1e6
m = hp.ud_grade(m, NSIDE); m = hp.smoothing(m, fwhm=np.radians(FWHM_DEG), iter=1)
npix = hp.nside2npix(NSIDE); th, ph = hp.pix2ang(NSIDE, np.arange(npix)); b = 90 - np.degrees(th); mask = np.abs(b) > BCUT
vec = np.array(hp.pix2vec(NSIDE, np.arange(npix))).T
d = np.loadtxt(os.path.join(PL, "COM_PowerSpect_CMB-TT-full_R3.01.txt")); ell = d[:, 0].astype(int); Dl = d[:, 1]
LMAX = 3 * NSIDE - 1; cl = np.zeros(LMAX + 1); l = ell[ell <= LMAX]; Dsm = Dl[ell <= LMAX].copy()
Dsm2 = np.convolve(Dsm, np.ones(11) / 11, mode="same"); Dsm = np.where(l > 30, Dsm2, Dsm); cl[l] = Dsm * 2 * np.pi / (l * (l + 1))
beam_tot = np.sqrt(FWHM_DEG**2 + (5.0 / 60) ** 2)
def sim(): return hp.synfast(cl, NSIDE, fwhm=np.radians(beam_tot), pixwin=True, new=True)
cth, cph = hp.pix2ang(CNS, np.arange(hp.nside2npix(CNS))); cbb = 90 - np.degrees(cth); cent = np.where(np.abs(cbb) > BCUT + 5)[0]
cvec = np.array(hp.pix2vec(CNS, cent)).T
rings = []; valid = np.zeros((len(cent), nb), bool)
for ci, cv in enumerate(cvec):
    ang = np.degrees(np.arccos(np.clip(vec @ cv, -1, 1))); bi = np.floor((ang - (RADII[0] - WIDTH / 2)) / WIDTH).astype(int)
    sel = (bi >= 0) & (bi < nb); allc = np.bincount(bi[sel], minlength=nb); sel &= mask; good = np.bincount(bi[sel], minlength=nb)
    valid[ci] = good >= 0.8 * allc; rings.append((np.where(sel)[0], bi[sel]))
def profiles(mp):
    V = np.full((len(cent), nb), np.nan); T = np.full((len(cent), nb), np.nan)
    for ci, (pix, bi) in enumerate(rings):
        x = mp[pix]; n = np.maximum(np.bincount(bi, minlength=nb), 1); s1 = np.bincount(bi, x, minlength=nb); s2 = np.bincount(bi, x * x, minlength=nb)
        mu = s1 / n; V[ci] = np.sqrt(np.maximum(s2 / n - mu**2, 0)); T[ci] = mu
    V[~valid] = np.nan; T[~valid] = np.nan; return V, T
Vd, Td = profiles(m); print("data profiles", time.time() - t0, flush=True)
Vs, Ts = [], []
for i in range(NSIM):
    v, t = profiles(sim()); Vs.append(v); Ts.append(t)
Vs = np.array(Vs); Ts = np.array(Ts); print("sims", time.time() - t0, flush=True)
# z per cell: (sigma - per-sky median at that radius) / (sim spread of the per-sky-normalised sigma at that radius)
def norm_sigma(V): return V / np.nanmedian(V, axis=0)
sd_r = np.nanstd(np.array([norm_sigma(v) for v in Vs]), axis=(0, 1))
def zmap(V): return (norm_sigma(V) - 1) / sd_r
def tree_stats(V, T):
    z = zmap(V); hit = (z < ZTH) & np.isfinite(z); cnt = int(hit.sum()); per_c = hit.sum(1)
    rad = RADII[np.where(hit)[1]] if cnt else np.array([]); spac = []
    for ci in np.where(per_c >= 2)[0]: spac += list(np.diff(np.sort(RADII[hit[ci]])))
    shp = [[z[ci, ri - 1], z[ci, ri], z[ci, ri + 1]] for ci, ri in zip(*np.where(hit)) if 0 < ri < nb - 1]
    return dict(count=cnt, centres_with_2plus=int((per_c >= 2).sum()), radii=rad.tolist(), spacings=spac, zmin=float(np.nanmin(z)),
                shape_mean=(np.nanmean(shp, 0).tolist() if shp else None), ring_mean_T_uK=(float(np.nanmean(T[hit])) if cnt else None))
sd_ = tree_stats(Vd, Td); ss = [tree_stats(Vs[i], Ts[i]) for i in range(NSIM)]
def pval(obs, arr, low=False):
    arr = np.asarray(arr, float); return float((1 + np.sum(arr <= obs if low else arr >= obs)) / (1 + len(arr)))
cnts = [s["count"] for s in ss]; nests = [s["centres_with_2plus"] for s in ss]; zmins = [s["zmin"] for s in ss]
allr = np.concatenate([s["radii"] for s in ss]); allsp = np.concatenate([s["spacings"] for s in ss] + [[]])
ks = float(ks_2samp(sd_["radii"], allr).pvalue) if len(sd_["radii"]) > 2 and len(allr) > 2 else None
ks_sp = float(ks_2samp(sd_["spacings"], allsp).pvalue) if len(sd_["spacings"]) > 2 and len(allsp) > 2 else None
R["DATA_vs_GAUSSIAN_SKIES"] = dict(n_centres=int(len(cent)), n_radii=int(nb), radii_deg_min_max_width=[float(RADII[0]), float(RADII[-1]), WIDTH], threshold_z=ZTH, n_sims=NSIM,
    data=sd_, sims=dict(count_mean=float(np.mean(cnts)), count_sd=float(np.std(cnts)), nest_mean=float(np.mean(nests)), zmin_quantiles_1_5_50=np.percentile(zmins, [1, 5, 50]).tolist(),
              shape_mean_avg=(np.nanmean([s["shape_mean"] for s in ss if s["shape_mean"]], 0).tolist() if any(s["shape_mean"] for s in ss) else None),
              ring_T_uK_quantiles=np.nanpercentile([s["ring_mean_T_uK"] for s in ss if s["ring_mean_T_uK"] is not None], [5, 50, 95]).tolist() if any(s["ring_mean_T_uK"] is not None for s in ss) else None),
    p_count_high=pval(sd_["count"], cnts), p_nesting_high=pval(sd_["centres_with_2plus"], nests), p_global_deepest_ring_maxstat=pval(sd_["zmin"], zmins, low=True),
    KS_p_radii_vs_sims=ks, KS_p_spacings_vs_sims=ks_sp,
    look_elsewhere="p_global_deepest_ring uses the minimum z over ALL %d centres x %d radii in each sim (max-statistic, already corrected); the 5 tree-ring statistics add a Bonferroni factor 5" % (len(cent), nb))
R["DATA_POWER_CHECK"] = dict(radii_deg=[2, 6, 11, 20], data_median_ring_sigma_uK=np.nanmedian(Vd, 0)[[0, 8, 18, 36]].tolist(), sims_mean_ring_sigma_uK=np.nanmean(np.nanmedian(Vs, axis=1), 0)[[0, 8, 18, 36]].tolist(),
    note="per-sky median normalisation removes a data/sim level mismatch before thresholding")
tw = []
for f in (0.5, 0.7, 0.8, 0.9):
    rec = 0; ntry = int(os.environ.get("CCC_NTW", "20"))
    for j in range(ntry):
        s = sim(); ci = rng.integers(len(cent)); ri = rng.integers(2, nb - 2)
        while not valid[ci, ri]: ci = rng.integers(len(cent)); ri = rng.integers(2, nb - 2)
        pix, bi = rings[ci]; sel = pix[bi == ri]; s[sel] = s[sel].mean() + f * (s[sel] - s[sel].mean())
        v, _ = profiles(s); rec += int(zmap(v)[ci, ri] < ZTH)
    tw.append(dict(sigma_factor_in_annulus=f, recovered_fraction=rec / ntry))
R["TWIN_injection_recovery"] = dict(rows=tw, note="one 0.5-deg annulus has its fluctuation sigma multiplied by f (chosen); recovered = that cell passes z < %.1f" % ZTH)
R["interpretation"] = dict(label="HYPOTHESIS / DISPUTED", reading="The tree-ring reading only means something if our sky differs from Gaussian LCDM skies after the max-statistic correction; if the p-values are unremarkable there is no record of a previous aeon to read in these statistics (agrees with Wehus & Eriksen 2011, Moss et al. 2011).",
    caveats=["latitude cut instead of the Planck common mask", "1-deg smoothing at nside 128: rings narrower than ~0.5 deg not probed", "sims use the observed TT spectrum (smoothed), no SMICA noise sims"])
R["look_elsewhere_trials"] = dict(centres_x_radii=int(len(cent) * nb), handled_by_maxstat=True, extra_statistics=5)
json.dump(R, open(os.path.join(HERE, "twin-results", "ccc_tree_rings.json"), "w"), indent=1, default=float)
D_ = R["DATA_vs_GAUSSIAN_SKIES"]; print({k: D_[k] for k in ("p_count_high", "p_nesting_high", "p_global_deepest_ring_maxstat", "KS_p_radii_vs_sims", "KS_p_spacings_vs_sims")}, D_["data"]["count"], D_["data"]["zmin"], D_["sims"], tw, R["DATA_POWER_CHECK"], time.time() - t0)
