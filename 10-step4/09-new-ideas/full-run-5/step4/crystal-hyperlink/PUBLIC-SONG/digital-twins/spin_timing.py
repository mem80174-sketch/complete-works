#!/usr/bin/env python3
"""SPIN-TIMING + KEPLER baseline + BIG-WAVE (). Public data, twins, honest nulls.
 (0) Kepler's harmonic law (Harmonices Mundi 1619, T^2 ~ a^3) baseline: solar-system planets and Galilean moons (textbook values, from memory, UNVERIFIED digits) and exoplanet multi-planet systems (NASA Exoplanet Archive pscomppars, fetched).
 (1) SPARC (Lelli, McGaugh & Schombert 2016): per-galaxy departure from Keplerian falloff = outer-curve slope d lnV / d lnR (Kepler -0.5, flat 0) and the radial-acceleration-relation residual (McGaugh, Lelli & Schombert 2016 form g_obs = g_bar/(1 - exp(-sqrt(g_bar/g_dagger))), g_dagger = 1.2e-10 m/s^2; Upsilon_disk 0.5, Upsilon_bulge 0.7 ASSUMED). Correlated with environment from 2MRS (Huchra et al. 2012, VizieR J/ApJS/199/26): external gravitational acceleration, tidal tensor strength, neighbour count, and the excess of neighbours in the BAO shell (~147 Mpc), with shuffled-environment nulls and a max-statistic global p (look-elsewhere).
 (2) ATNF pulsars (psrcat 2.9.0): intrinsic Pdot after Shklovskii (Pdot/P = mu^2 d / c) and planar Galactic acceleration (Damour & Taylor 1991 flat-rotation form), residual vs log P, dipole fit and CMB-dipole-axis projection, shuffle nulls.
 (3) Sandage-Loeb redshift drift (Sandage 1962; McVittie 1962; Loeb 1998 ApJ 499 L111; Liske et al. 2008 MNRAS 386 1192) LCDM prediction (method + fiducial parameters ASSUMED), compared with the ESPRESSO limit (public, verified).
 (4) GOLDEN-RATIO NUMEROLOGY TEST: window-scan null on adjacent period/semi-major-axis ratios with look-elsewhere correction.
 (5) Spin-axis alignment power twin (Codis et al. 2012 mass-dependent flip; Tempel & Libeskind 2013) and BIG-WAVE notes. Spin-axis orientation data (position angles) are NOT in SPARC: real test PENDING.
Twins cannot prove physics; nothing here is a detection."""
import numpy as np, json, os, glob, re
from scipy.stats import spearmanr, norm
HERE = os.path.dirname(os.path.abspath(__file__)); CD = os.path.join(HERE, "cosmic-data"); R = {}
rng = np.random.default_rng(4460)
# ---------------- (0) Kepler baseline
pl = dict(Mercury=(0.387, 0.2408), Venus=(0.723, 0.6152), Earth=(1.0, 1.0), Mars=(1.524, 1.8808), Jupiter=(5.203, 11.862), Saturn=(9.537, 29.457), Uranus=(19.19, 84.01), Neptune=(30.07, 164.8))
gal = dict(Io=(421800, 1.769), Europa=(671100, 3.551), Ganymede=(1070400, 7.155), Callisto=(1882700, 16.689))
def kfit(d):
    a = np.log([v[0] for v in d.values()]); T = np.log([v[1] for v in d.values()]); A = np.vstack([a, np.ones_like(a)]).T; (s, c), *_ = np.linalg.lstsq(A, T, rcond=None); res = T - (s * a + c); return float(s), float(np.sqrt(np.mean(res**2))), res.tolist()
sp, rp, resp = kfit(pl); sg, rg, resg = kfit(gal)
import csv
ex = {}
for r in csv.DictReader(open(os.path.join(CD, "nasa_exoplanet_archive_multiplanet.csv"))):
    try: ex.setdefault(r["hostname"], []).append((float(r["pl_orbper"]), float(r["pl_orbsmax"]) if r["pl_orbsmax"] else np.nan))
    except Exception: pass
# Kepler's law for exoplanet systems needs stellar mass: using T^2/a^3 equality WITHIN a system (same star): slope log T vs log a should be 1.5
sl = []
for h, v in ex.items():
    v = [x for x in v if np.isfinite(x[1]) and x[0] > 0 and x[1] > 0]
    if len(v) >= 3: a = np.log([x[1] for x in v]); T = np.log([x[0] for x in v]); sl.append(np.polyfit(a, T, 1)[0])
R["KEPLER_BASELINE"] = dict(label="Kepler's third law (Harmonices Mundi, 1619): T^2 proportional to a^3; fitted log T vs log a slope should be 1.5. Solar-system and Jovian-moon numbers are textbook values typed from memory (UNVERIFIED digits).",
    planets=dict(slope=sp, rms_log_residual=rp, residuals=dict(zip(pl, resp))), galilean_moons=dict(slope=sg, rms_log_residual=rg, residuals=dict(zip(gal, resg))),
    exoplanet_systems=dict(n_systems_with_3plus=len(sl), median_slope=float(np.median(sl)), p16_p84=[float(np.percentile(sl, 16)), float(np.percentile(sl, 84))], source="NASA Exoplanet Archive pscomppars (public, fetched), slope of ln P vs ln a within each multi-planet system; scatter reflects a/P measurement choices and planetary masses"),
    reading="Kepler's harmonic law is the baseline, not a test of anything new; departures in disc galaxies are the physically interesting analogue (flat outer curves instead of Keplerian falloff).")
# ---------------- (1) SPARC
gcon = 3.0857e19
def load_table1():
    L = open(os.path.join(CD, "SPARC_Lelli2016c.mrt")).read().splitlines(); out = {}
    for ln in L[97:]:
        t = ln.split()
        if len(t) < 19: continue
        try: out[t[0]] = dict(T=int(t[1]), D=float(t[2]), Inc=float(t[5]), L36=float(t[7]), Rdisk=float(t[11]), MHI=float(t[13]), Vflat=float(t[15]), Q=int(t[17]))
        except Exception: pass
    return out
T1 = load_table1()
coords = {}
for ln in open(os.path.join(CD, "sparc_coords_vizier.tsv")):
    if ln.startswith("#") or not ln.strip() or ln.startswith("_RAJ") or ln.startswith("deg") or ln.startswith("---"): continue
    t = ln.split("\t")
    if len(t) >= 4:
        try: coords[t[2].strip()] = (float(t[0]), float(t[1]))
        except Exception: pass
def gRAR(gb): gd = 1.2e-10; return gb / (1 - np.exp(-np.sqrt(gb / gd)))
rows = []
for name, t in T1.items():
    f = os.path.join(CD, "sparc_rotmod", name + "_rotmod.dat")
    if not os.path.exists(f) or name not in coords: continue
    d = np.loadtxt(f, comments="#"); Rk, V, eV, Vg, Vd, Vb = d[:, 0], d[:, 1], d[:, 2], d[:, 3], d[:, 4], d[:, 5]
    if len(Rk) < 8: continue
    m = (Rk >= 0.5 * Rk.max()) & (V > 0)
    if m.sum() < 4: continue
    w = 1 / np.maximum(eV[m] / V[m], 0.01); lx = np.log(Rk[m]); ly = np.log(V[m]); A = np.vstack([lx, np.ones_like(lx)]).T * w[:, None]; coef, *_ = np.linalg.lstsq(A, ly * w, rcond=None); cov = np.linalg.inv(A.T @ A); resid = ly * w - A @ coef; s2 = (resid**2).sum() / max(m.sum() - 2, 1); slope = coef[0]; sd = np.sqrt(s2 * cov[0, 0])
    gb = (Vg * np.abs(Vg) + 0.5 * Vd**2 + 0.7 * Vb**2) / Rk * 1e6 / gcon; go = V**2 / Rk * 1e6 / gcon; ok = m & (gb > 0)
    if ok.sum() < 3: continue
    dRAR = float(np.mean(np.log10(go[ok]) - np.log10(gRAR(gb[ok])))); mdm = float(np.mean(np.log10(go[ok] / gb[ok])))
    rows.append(dict(name=name, slope=float(slope), sd_slope=float(sd), dRAR=dRAR, DMdom=mdm, Vflat=t["Vflat"], L36=t["L36"], T=t["T"], D=t["D"], Inc=t["Inc"], Q=t["Q"], ra=coords[name][0], dec=coords[name][1], gb_out=float(np.mean(gb[ok]))))
q = [r for r in rows if r["Q"] <= 2 and r["Inc"] >= 30 and r["Vflat"] > 0 and r["sd_slope"] < 0.5]
sl_ = np.array([r["slope"] for r in q]); dR = np.array([r["dRAR"] for r in q]); Vf = np.array([r["Vflat"] for r in q]); L36 = np.array([r["L36"] for r in q]); DM = np.array([r["DMdom"] for r in q])
R["SPARC_departure"] = dict(n_all=len(rows), n_quality=len(q), cuts="Q<=2, inclination>=30 deg, Vflat>0, slope sd<0.5", outer_slope=dict(median=float(np.median(sl_)), p16_p84=[float(np.percentile(sl_, 16)), float(np.percentile(sl_, 84))], keplerian=-0.5, frac_steeper_than_minus0p3=float(np.mean(sl_ < -0.3)), frac_rising=float(np.mean(sl_ > 0.05))),
    RAR=dict(mean_resid_dex=float(dR.mean()), scatter_dex=float(dR.std()), Upsilon="0.5 disk, 0.7 bulge, ASSUMED"),
    mass_trends=dict(DMdominance_vs_logVflat_spearman=float(spearmanr(np.log10(Vf), DM)[0]), outer_slope_vs_logVflat_spearman=float(spearmanr(np.log10(Vf), sl_)[0]), RAR_resid_vs_logVflat_spearman=float(spearmanr(np.log10(Vf), dR)[0]), note="HONEST: flat outer curves occur at ALL masses; the smallest (dwarf) galaxies have the largest dark/phantom-matter fraction at the outer radius (log g_obs/g_bar positive trend with decreasing Vflat if the first coefficient is negative)"))
# ---------------- environment from 2MRS
ra_, de_, K_, cz_ = [], [], [], []
for ln in open(os.path.join(CD, "twomrs_vizier_J_ApJS_199_26.tsv")):
    if ln.startswith("#") or not ln.strip() or ln.startswith("RAJ") or ln.startswith("deg") or ln.startswith("---"): continue
    t = ln.split("\t")
    try: v4 = (float(t[0]), float(t[1]), float(t[2]), float(t[3]))
    except Exception: continue
    ra_.append(v4[0]); de_.append(v4[1]); K_.append(v4[2]); cz_.append(v4[3])
ra_, de_, K_, cz_ = map(np.array, (ra_, de_, K_, cz_)); H0 = 73.0; G = 6.674e-11; Msun = 1.989e30; Mpc = 3.0857e22
good = cz_ > 300; dj = cz_ / H0                                       # Hubble-flow distance (Mpc), poor below ~ 5 Mpc
def xyz(ra, de, d): r, dd = np.radians(ra), np.radians(de); return np.stack([d * np.cos(dd) * np.cos(r), d * np.cos(dd) * np.sin(r), d * np.sin(dd)], -1)
Xj = xyz(ra_[good], de_[good], dj[good]); Kj = K_[good]; dj_ = dj[good]; Mj = 1.0 * 10 ** (-0.4 * (Kj - 5 * np.log10(dj_ * 1e5) - 3.27)) * 1.0   # stellar mass proxy: Upsilon_K = 1 ASSUMED, M_K,sun = 3.27
env = []
for r in q:
    x0 = xyz(np.array([r["ra"]]), np.array([r["dec"]]), np.array([r["D"]]))[0]; dv = Xj - x0; rr = np.linalg.norm(dv, axis=1); ang = np.degrees(np.arccos(np.clip((dv @ x0) / np.maximum(rr * np.linalg.norm(x0), 1e-9), -1, 1)))
    ok = (rr > 0.3) & (rr < 20.0) & ~((np.abs(ra_[good] - r["ra"]) < 0.01) & (np.abs(de_[good] - r["dec"]) < 0.01))      # floor 0.3 Mpc: distance errors; self excluded
    nvec = dv[ok] / rr[ok][:, None]; gm = G * Mj[ok] * Msun; gext_v = (gm / (rr[ok] * Mpc) ** 2)[:, None] * nvec; gext = float(np.linalg.norm(gext_v.sum(0)))
    Tt = np.zeros((3, 3))
    for n_, g_, r_ in zip(nvec, gm, rr[ok]): Tt += g_ / (r_ * Mpc) ** 3 * (3 * np.outer(n_, n_) - np.eye(3))
    ev = np.linalg.eigvalsh(Tt); tid = float(np.abs(ev).max())
    nn1 = int(((rr > 0.3) & (rr < 1.0)).sum()); shell = (rr > 140) & (rr < 160); ref = ((rr > 110) & (rr < 130)) | ((rr > 170) & (rr < 190)); bao = float(shell.sum() / max(ref.sum() / 2.0, 1.0) - 1.0)
    env.append((np.log10(max(gext, 1e-16)), np.log10(max(tid, 1e-40)), nn1, bao))
env = np.array(env)
names_env = ["log10 g_ext (m/s^2)", "log10 tidal strength (s^-2)", "N neighbours 0.3-1 Mpc", "BAO-shell excess (140-160 Mpc vs 110-130, 170-190)"]; names_dep = ["outer slope", "RAR residual", "DM dominance (log gobs/gbar)"]
dep = np.stack([sl_, dR, DM], 1)
def resid_on(y, x): A = np.vstack([x, np.ones_like(x)]).T; c, *_ = np.linalg.lstsq(A, y, rcond=None); return y - A @ c
x_mass = np.log10(Vf)
def stats(E, D, controlled):
    S = np.zeros((E.shape[1], D.shape[1]))
    for i in range(E.shape[1]):
        e = resid_on(E[:, i], x_mass) if controlled else E[:, i]
        for j in range(D.shape[1]): d = resid_on(D[:, j], x_mass) if controlled else D[:, j]; S[i, j] = spearmanr(e, d)[0]
    return S
def permtest(controlled, nperm=2000):
    S0 = stats(env, dep, controlled); mx = []
    allS = []
    for _ in range(nperm): p = rng.permutation(len(env)); Sp = stats(env[p], dep, controlled); allS.append(Sp); mx.append(np.abs(Sp).max())
    allS = np.array(allS); pl_ = (np.abs(allS) >= np.abs(S0)[None]).mean(0); pg = float((np.array(mx) >= np.abs(S0).max()).mean()); return S0, pl_, pg
S0, pl0, pg0 = permtest(False, 1000); S1, pl1, pg1 = permtest(True, 1000)
R["BIG_WAVE_environment"] = dict(
    label="BIG-WAVE what-if (big galaxies' tidal/external fields change outer rotation curves). Method: external acceleration and tidal tensor from 2MRS neighbours (stellar-mass proxy only, K-band, Upsilon_K=1 ASSUMED; Hubble-flow distances; floor 0.3 Mpc), correlated with SPARC departures. Citations: tidal torque theory Peebles 1969 (ApJ 155, 393) and White 1984 (ApJ 286, 38) (from memory, UNVERIFIED digits); MOND external field effect and claimed detection Chae et al. 2020 ApJ 904, 51 (CONTESTED; see notes).",
    n=len(env), env_names=names_env, dep_names=names_dep, spearman_raw=S0.tolist(), local_perm_p_raw=pl0.tolist(), global_perm_p_raw_maxstat=pg0, spearman_mass_controlled=S1.tolist(), local_perm_p_controlled=pl1.tolist(), global_perm_p_controlled_maxstat=pg1,
    look_elsewhere=dict(tests=len(names_env) * len(names_dep), note="global p = fraction of environment-shuffled datasets whose largest |rho| over all %d tests exceeds the observed largest |rho| (max-statistic permutation); mass-controlled version removes the shared dependence on log Vflat" % (len(names_env) * len(names_dep))),
    caveats=["distances to neighbours come from cz/H0 and are uncertain at the Mpc level for nearby galaxies; g_ext is a noisy proxy", "halo/gas mass of neighbours is not included, so g_ext is a lower proxy", "SPARC is not a volume-limited or environment-balanced sample", "spin-axis vs tidal eigenvector test needs galaxy position angles, which SPARC does not provide: PENDING (HyperLEDA/NED or Galaxy Zoo PAs)", "flat outer curves occur in galaxies of ALL sizes; dwarfs are the most dark-matter dominated, so a mass trend must be removed before any environment effect is claimed"])
# twin: power to detect an EFE-like dependence of RAR residual on log g_ext
def power(a_dex, nsim=40, nperm=300):
    hit = 0; thr = None
    for s in range(nsim):
        d = dR[rng.permutation(len(dR))] - a_dex * (env[:, 0] - env[:, 0].mean()) / env[:, 0].std()
        Dm = np.stack([d, sl_, DM], 1); S = stats(env[:, :1], Dm[:, :1], False)[0, 0]; sp = []
        for _ in range(nperm): p = rng.permutation(len(env)); sp.append(abs(stats(env[p][:, :1], Dm[:, :1], False)[0, 0]))
        hit += abs(S) > np.percentile(sp, 99.73)
    return hit / nsim
R["BIG_WAVE_twin_power"] = dict(note="inject a signal of amplitude a dex per sigma of log g_ext into shuffled RAR residuals (observed scatter and environment kept), detect with a single-test permutation at the 3-sigma level", power={str(a): power(a) for a in (0.02, 0.05, 0.1, 0.2)}, observed_RAR_scatter_dex=float(dR.std()))
# ---------------- (2) pulsars
txt = open(os.path.join(CD, "atnf_psrcat_v2.9.0.db")).read().split("@-----------------------------------------------------------------")
from astropy.coordinates import SkyCoord; import astropy.units as u
recs = []
for blk in txt:
    d = {}
    for ln in blk.splitlines():
        if not ln.strip() or ln.startswith("#"): continue
        t = ln.split()
        if len(t) >= 2: d[t[0]] = t[1]
    if "PSRJ" not in d or "RAJ" not in d or "DECJ" not in d: continue
    try:
        P = float(d["P0"]) if "P0" in d else (1 / float(d["F0"]) if "F0" in d else None)
        Pd = float(d["P1"]) if "P1" in d else ((-float(d["F1"]) / float(d["F0"]) ** 2) if ("F1" in d and "F0" in d) else None)
        dist = float(d["DIST_A"]) if "DIST_A" in d else (float(d["DIST_DM"]) if "DIST_DM" in d else None)
        pm = np.hypot(float(d["PMRA"]), float(d["PMDEC"])) if "PMRA" in d and "PMDEC" in d else None
        if P is None or Pd is None or dist is None or pm is None or P <= 0 or Pd <= 0: continue
        c = SkyCoord(d["RAJ"], d["DECJ"], unit=(u.hourangle, u.deg)).galactic; recs.append((d["PSRJ"], P, Pd, dist, pm, c.l.deg, c.b.deg, "GC:" in d.get("ASSOC", "")))
    except Exception: continue
P_ = np.array([r[1] for r in recs]); Pd_ = np.array([r[2] for r in recs]); d_ = np.array([r[3] for r in recs]); pm_ = np.array([r[4] for r in recs]); l_ = np.radians([r[5] for r in recs]); b_ = np.radians([r[6] for r in recs])
cc = 2.998e8; kpc = 3.0857e19; mu = pm_ * 4.8481e-9 / 3.156e7; shk = mu**2 * d_ * kpc / cc                       # Pdot/P Shklovskii (1/s)
R0, Th0 = 8.2, 236.0   # kpc, km/s: standard values from memory, ASSUMED
beta = d_ / R0 * np.cos(b_) - np.cos(l_); galacc = -(np.cos(b_) / cc) * (Th0 * 1e3) ** 2 / (R0 * kpc) * (np.cos(l_) + beta / (np.sin(l_) ** 2 + beta**2))
Pd_int = Pd_ - P_ * (shk + galacc)
isgc = np.array([r[7] for r in recs]); msp = P_ < 0.03
def dip_test(sel, label):
    m = sel & (Pd_int > 0); y = np.log10(Pd_int[m]); x = np.log10(P_[m]); res = resid_on(y, x); n = np.stack([np.cos(b_[m]) * np.cos(l_[m]), np.cos(b_[m]) * np.sin(l_[m]), np.sin(b_[m])], 1)
    A = np.hstack([n, np.ones((m.sum(), 1))]); c, *_ = np.linalg.lstsq(A, res, rcond=None); D = c[:3]; amp = float(np.linalg.norm(D)); cmb = np.array([np.cos(np.radians(48.253)) * np.cos(np.radians(264.021)), np.cos(np.radians(48.253)) * np.sin(np.radians(264.021)), np.sin(np.radians(48.253))]); pc = float(D @ cmb)
    am, pcs = [], []
    for _ in range(3000): rp = rng.permutation(res); cp, *_ = np.linalg.lstsq(A, rp, rcond=None); am.append(np.linalg.norm(cp[:3])); pcs.append(abs(cp[:3] @ cmb))
    return dict(sample=label, n=int(m.sum()), n_negative_intrinsic_dropped=int((sel & (Pd_int <= 0)).sum()), residual_rms_dex=float(res.std()), dipole_amp_dex=amp, p_dipole_shuffle=float((np.array(am) >= amp).mean()), cmb_axis_projection_dex=pc, p_cmb_axis_shuffle=float((np.array(pcs) >= abs(pc)).mean()))
dt = [dip_test(msp & ~isgc, "millisecond (P<30 ms), NOT in globular clusters (primary)"), dip_test(~msp & ~isgc, "normal (P>=30 ms), not in GCs (primary)")]
dt_gc = [dip_test(msp, "millisecond incl. globular-cluster pulsars (sensitivity)"), dip_test(~msp, "normal incl. GC (sensitivity)")]
pmin = min(min(x["p_dipole_shuffle"], x["p_cmb_axis_shuffle"]) for x in dt)
R["PULSAR_SPIN"] = dict(sensitivity_including_GC_pulsars=dt_gc, n_globular_cluster_pulsars=int(isgc.sum()), label="ATNF psrcat 2.9.0 (public, fetched; %d pulsars with P, Pdot, distance, proper motion), intrinsic Pdot = Pdot_obs - P (Shklovskii + planar Galactic acceleration). Pulsars are all inside the Milky Way, so 'position in the space map' = sky direction only (no large-scale-structure position). Z-direction Galactic acceleration and distance errors omitted (affects high-latitude millisecond pulsars)." % len(recs), tests=dt, n_pulsars=len(recs), shklovskii_fraction_of_Pdot_msp_median=float(np.median((P_ * shk / Pd_)[msp])), look_elsewhere=dict(tests=4, bonferroni_min_p=float(min(1.0, pmin * 4))), assumptions=dict(R0_kpc=R0, Theta0_km_s=Th0, note="textbook values from memory, ASSUMED"),
    reading="A dipole in intrinsic Pdot residuals would be FRINGE; the correction pipeline (Shklovskii + Galactic) dominates millisecond-pulsar Pdot and its distance errors can mimic sky structure.")
# ---------------- (3) Sandage-Loeb
def drift(z, Om=0.31, H0_=67.7):
    Hz = lambda zz: H0_ * np.sqrt(Om * (1 + zz) ** 3 + 1 - Om); H0s = H0_ * 1e3 / (3.0857e22); Hs = Hz(z) * 1e3 / 3.0857e22; zdot = (1 + z) * H0s - Hs; yr = 3.156e7
    return float(zdot * yr), float(2.998e8 / (1 + z) * zdot * yr)
rows3 = []
for z in (0.5, 1, 2, 3, 4, 5): zd, vd = drift(z); zd1, vd1 = drift(z, Om=1.0); rows3.append(dict(z=z, LCDM_zdot_per_yr=zd, LCDM_vdot_cm_s_per_yr=vd * 100, EdS_vdot_cm_s_per_yr=vd1 * 100))
R["SANDAGE_LOEB"] = dict(label="Direct expansion speed-up/slow-down test. LCDM fiducial Om=0.31, H0=67.7 km/s/Mpc ASSUMED. dz/dt0 = (1+z) H0 - H(z); dv/dt = c/(1+z) dz/dt.", rows=rows3, ESPRESSO_limit="v_dot = -3.5 +- 3.6 m/s/yr at z=3.962 (ESPRESSO redshift-drift experiment III, INSPIRE; public), i.e. ~ -350 +- 360 cm/s/yr, ~2 orders above the LCDM prediction in the table", future="ELT-class high-resolution spectrograph (ANDES, CODEX heritage): Liske et al. 2008 estimate a 42 m telescope detects the drift over ~20 yr with ~4000 h (VERIFIED). METHOD ONLY: no data fetched; no new measurement.")
# ---------------- (4) golden ratio numerology
phi = (1 + 5 ** 0.5) / 2
def window_scan(ratios, centre, eps, lo=1.1, hi=3.0, ncon=400):
    ratios = np.asarray(ratios); cs = np.linspace(lo, hi, ncon); cnt = np.array([np.sum(np.abs(ratios - c) <= eps) for c in cs]); c0 = int(np.sum(np.abs(ratios - centre) <= eps)); p = float((cnt >= c0).mean()); return c0, float(cnt.mean()), p
rat_P, rat_a = [], []
for h, v in ex.items():
    v = sorted([x for x in v if x[0] > 0]);
    for i in range(len(v) - 1): rat_P.append(v[i + 1][0] / v[i][0])
    va = sorted([x for x in v if np.isfinite(x[1]) and x[1] > 0], key=lambda x: x[1])
    for i in range(len(va) - 1): rat_a.append(va[i + 1][1] / va[i][1])
sets = dict(exoplanet_period_ratios=rat_P, exoplanet_sma_ratios=rat_a, solar_planet_a_ratios=[pl[k2][0] / pl[k1][0] for k1, k2 in zip(list(pl)[:-1], list(pl)[1:])], galilean_a_ratios=[gal[k2][0] / gal[k1][0] for k1, k2 in zip(list(gal)[:-1], list(gal)[1:])])
gr = []; ntests = 0
for sname, rr_ in sets.items():
    rr_ = [x for x in rr_ if x > 1.0]
    for centre, lab in ((phi, "phi=1.618"), (phi ** 2, "phi^2=2.618")):
        for eps in (0.01, 0.02, 0.05):
            c0, mean_c, p = window_scan(rr_, centre, eps); ntests += 1; gr.append(dict(dataset=sname, n_ratios=len(rr_), target=lab, eps=eps, count=c0, mean_control_count=mean_c, local_p_window_scan=p))
# 1/phi and -0.618: reciprocal ratios are the same set inverted (identical test as phi); a signed (-0.618) target has no natural signed ratio in these data
R["GOLDEN_RATIO_NUMEROLOGY_TEST"] = dict(label="NUMEROLOGY TEST (honest label): are adjacent period or spacing ratios clustered near phi? 1/phi is the same test on inverted ratios; -0.618 needs signed ratios and none exist in the fetched data (target defined, 0 tests run). Null = window-scan: the count in a window of half-width eps at phi vs the counts in 400 control windows across 1.1-3.0 (empirical local p); resonances (3:2, 5:3, 2:1) pile up near phi, so a raw excess near 1.618 is expected and is NOT evidence.",
    rows=gr, n_tests=ntests, bonferroni_global_threshold_3sigma=float(0.0027 / ntests), min_local_p=float(min(r["local_p_window_scan"] for r in gr)), global_p_sidak_of_min=float(1 - (1 - min(r["local_p_window_scan"] for r in gr)) ** ntests),
    near_resonance_note="5:3 = 1.667 is 0.049 from phi, 3:2 = 1.5 is 0.118 away: eps = 0.05 windows overlap the 5:3 resonance by construction")
# ---------------- (5) spin-axis power twin
Nn = [300, 1000, 3000, 10000, 30000]; R["SPIN_AXIS_POWER_TWIN"] = dict(label="Power of an alignment test: <|cos theta|> between galaxy spin axes and the nearest filament direction (isotropic 0.5, sd 0.2887/sqrt(N)). Codis et al. 2012 (MNRAS 427, 3320; VERIFIED): spin of halos above a critical mass (~5e12 Msun, scaling (1+z)^-2.5) tends perpendicular to the filament, below it parallel. Tempel & Libeskind 2013 (ApJ 775, L42; VERIFIED): spiral spins align with filaments, elliptical minor axes perpendicular, SDSS + Bisous filaments.",
    mde_5sigma_shift_in_mean_abs_cos={str(n): float(5 * 0.2887 / np.sqrt(n)) for n in Nn}, mde_flip_between_two_mass_bins_5sigma={str(n): float(5 * 0.2887 * np.sqrt(2 / (n / 2))) for n in Nn},
    BAO_shell_binning="splitting by the BAO shell (distance bins) multiplies the trials; with 4 radial bins x 2 mass bins the 3-sigma global local-z is %.2f" % float(norm.isf(0.5 * (1 - (1 - 0.0027) ** (1 / 8)))),
    DISPUTED="spin-handedness (clockwise/anticlockwise) cosmic asymmetry: Longo 2011 (PLB 699, 224: dipole -0.0408 +- 0.011 from 15158 SDSS spirals, chance p 7.9e-4; VERIFIED abstract) and Shamir (PLB 715, 25, 2012; ApJ 823, 32, 2016) claim it; Hayes, Davis & Silva (MNRAS 2017, doi 10.1093/mnras/stw3290) show the Galaxy Zoo S-wise excess is a human selection effect and find handedness consistent with a fair coin. DISPUTED, not adopted.", real_data="PENDING: needs SDSS/Galaxy Zoo orientation catalogs and a filament catalog (Tempel); not fetched")
R["BIG_WAVE_analog"] = dict(label="ANALOG (the dent bench): wave shoaling. Green's law for a long wave entering shallow water: amplitude ~ h^(-1/4), speed c = sqrt(g h); so edges (shallow) slow the wave and raise it, the opposite of 'speeding the edges'. Analog only, not spacetime; no tsunami of spacetime exists in the physical-GR sense for a galaxy (its gravitational-wave emission is negligible; tidal and dynamical-friction effects are Newtonian/standard).", Green_amp_ratio_for_depth_ratio_4=float(4 ** 0.25), speed_ratio_for_depth_ratio_4=float(0.5))
R["EFE_note"] = "MOND external field effect (Milgrom 1983): the internal dynamics of a galaxy in an external field g_ext are suppressed toward Newtonian when g_ext exceeds the internal acceleration; Chae et al. 2020 (ApJ 904, 51) claimed a detection from SPARC with 2MRS-like neighbour fields (CONTESTED: e.g. dependence on halo/neighbour modelling, Upsilon, distance errors; CDM-halo explanations; not adopted here). Our proxy is far cruder than theirs; a null is weak."
R["look_elsewhere_trials"] = dict(BIG_WAVE_env=len(names_env) * len(names_dep), pulsar=4, golden=ntests, SPARC_mass_controlled_additional=len(names_env) * len(names_dep))
json.dump(R, open(os.path.join(HERE, "twin-results", "spin_timing.json"), "w"), indent=1, default=float)
print(json.dumps(R["KEPLER_BASELINE"]["planets"]["slope"]), R["KEPLER_BASELINE"]["exoplanet_systems"]["median_slope"], json.dumps(R["SPARC_departure"]), json.dumps({k: R["BIG_WAVE_environment"][k] for k in ("n", "spearman_raw", "local_perm_p_raw", "global_perm_p_raw_maxstat", "spearman_mass_controlled", "global_perm_p_controlled_maxstat")}), json.dumps(R["BIG_WAVE_twin_power"]["power"]), json.dumps(R["PULSAR_SPIN"]["tests"]), json.dumps(R["SANDAGE_LOEB"]["rows"][:3]), R["GOLDEN_RATIO_NUMEROLOGY_TEST"]["n_tests"], R["GOLDEN_RATIO_NUMEROLOGY_TEST"]["min_local_p"], [r for r in gr if r["dataset"] == "exoplanet_period_ratios"][:3])
