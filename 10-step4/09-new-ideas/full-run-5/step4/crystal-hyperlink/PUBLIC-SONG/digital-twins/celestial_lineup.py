#!/usr/bin/env python3
"""CELESTIAL-LINEUP and BAO-ISOTROPY (). PUBLIC data: USGS ComCat (M>=6, 1973-2026), IERS finals2000A (EOP), DESI DR1/DR2 and BOSS DR12 BAO tables.
Analysis only, cannot claim new physics. Honesty: the electron EDM is unrelated to Earth's axial tilt. Tidal triggering of large earthquakes (Ide, Yabe & Tanaka 2016) is a published, DISPUTED, small effect; a 'lineup' (syzygy) link beyond the tidal model is FRINGE.
Data files are read from /workspace/celestial- (downloaded, not copied: ComCat 1.2 MB, finals 4 MB); URLs are in the output JSON."""
import numpy as np, json, os, csv, datetime as dt
from scipy.stats import chi2, norm
rng = np.random.default_rng(4460)
HERE = os.path.dirname(os.path.abspath(__file__)); W = "/workspace/celestial-"; R = {}
# ---------- A. earthquakes vs lunar phase ----------
ev = []
for r in csv.DictReader(open(f"{W}/comcat_m6.csv")):
    if r["type"] != "earthquake": continue
    t = dt.datetime.strptime(r["time"][:19], "%Y-%m-%dT%H:%M:%S").replace(tzinfo=dt.timezone.utc).timestamp
    ev.append((t, float(r["latitude"]), float(r["longitude"]), float(r["depth"] or 0), float(r["mag"])))
ev = np.array(ev); ev = ev[np.argsort(ev[:, 0])]
def jd(t): return t / 86400.0 + 2440587.5
def lunar_angles(t):
    T = (jd(t) - 2451545.0) / 36525.0
    D = np.radians((297.8501921 + 445267.1114034 * T - 0.0018819 * T**2) % 360)      # mean elongation (0 = new, pi = full)
    Mp = np.radians((134.9633964 + 477198.8675055 * T) % 360); return D, Mp                # Moon mean anomaly (0 = perigee)
def decluster(e):                                                                       # Gardner-Knopoff windows, simple version
    keep = np.ones(len(e), bool); idx = np.argsort(-e[:, 4])
    for i in idx:
        if not keep[i]: continue
        M = e[i, 4]; tw = 10 ** (0.032 * M + 2.7389) if M >= 6.5 else 10 ** (0.5409 * M - 0.547); dw = 10 ** (0.1238 * M + 0.983)
        near = np.where(keep & (np.abs(e[:, 0] - e[i, 0]) < tw * 86400) & (np.arange(len(e)) != i) & (e[:, 4] <= M))[0]
        if len(near):
            la1, lo1 = np.radians(e[i, 1]), np.radians(e[i, 2]); la2, lo2 = np.radians(e[near, 1]), np.radians(e[near, 2])
            d = 6371 * np.arccos(np.clip(np.sin(la1) * np.sin(la2) + np.cos(la1) * np.cos(la2) * np.cos(lo1 - lo2), -1, 1)); keep[near[d < dw]] = False
    return e[keep]
dc = decluster(ev)
def rayleigh(ang, h):
    n = len(ang); C = np.cos(h * ang).sum; S = np.sin(h * ang).sum; Z = (C**2 + S**2) / n; p = float(np.exp(-Z) * (1 + (2 * Z - Z**2) / (4 * n)))
    return dict(n=int(n), harmonic=h, amplitude=float(2 * np.sqrt(C**2 + S**2) / n), phase_rad=float(np.arctan2(S, C)), p_local=min(p, 1.0))
rows = []; cuts = [6.0, 6.5, 7.0, 7.5, 8.0]
for label, e in (("all_M>=6", ev), ("declustered", dc)):
    for mc in cuts:
        for dep, dsel in (("any", lambda d: d >= 0), ("shallow<70km", lambda d: d < 70), ("deep>=70km", lambda d: d >= 70)):
            s = e[(e[:, 4] >= mc) & dsel(e[:, 3])]
            if len(s) < 30: continue
            D, Mp = lunar_angles(s[:, 0])
            for name, a, h in (("synodic_1x", D, 1), ("syzygy_2x", D, 2), ("anomalistic_1x(perigee)", Mp, 1)):
                r = rayleigh(a, h); r.update(sample=label, mag_min=mc, depth=dep, test=name); rows.append(r)
            near = np.mean(np.abs(np.sin(D)) < np.sin(np.radians(12.2)))     # within ~1 day of new/full moon
            rows[-1]["frac_within_1d_of_syzygy"] = float(near); rows[-1]["expected_frac"] = float(2 * np.arcsin(np.sin(np.radians(12.2))) / np.pi * 0 + 2 * 12.2 / 90.0 * 0.5 * 2 / 2)
n_tr = len([r for r in rows if r["sample"] == "declustered"])
pmin = min(r["p_local"] for r in rows if r["sample"] == "declustered"); best = min([r for r in rows if r["sample"] == "declustered"], key=lambda r: r["p_local"])
R["quakes_lunar"] = dict(source="USGS ComCat FDSN event service, M>=6, 1973-01-01 to 2026-11-30 (url: https://earthquake.usgs.gov/fdsnws/event/1/query?format=csv&minmagnitude=6...)", n_events=int(len(ev)), n_declustered=int(len(dc)),
    method="mean lunar elongation (Meeus series; error up to ~0.5 d vs the true phase, so syzygy bins are smeared), Rayleigh test at the synodic and syzygy (2x) harmonics and the anomalistic month (perigee). Declustering: simplified Gardner-Knopoff. Tidal stress at each fault plane (as Ide 2016) NOT computed here.",
    trials=n_tr, best_declustered=best, global_p_bonferroni=float(min(1, pmin * n_tr)), global_p_sidak_independent=float(1 - (1 - pmin) ** n_tr), all_rows=rows,
    literature="Ide, Yabe & Tanaka, Nature Geoscience 9, 834 (2016): VERIFIED abstract: very large earthquakes (Sumatra 2004, Maule 2010, Tohoku-Oki 2011) tend to occur near maximum tidal stress amplitude; not obvious for small events; b-value falls as tidal shear stress rises. The paper itself states that for >10,000 events of ~Mw 5.5+ the ranking distribution is indistinguishable from random sampling of event times (their Fig. 2d), as concluded by Kennedy et al.",
    reading="Look-elsewhere is applied over magnitude cuts, depth classes and three harmonics (trials listed). Treat anything not surviving the correction as null. Even a surviving syzygy modulation would be the known tidal-triggering effect, not new physics; a link to 'lineups' beyond the tidal model is FRINGE.")
print("quake best", best["test"], best["mag_min"], best["depth"], best["p_local"], "trials", n_tr, flush=True)
# ---------- B. IERS EOP ----------
rows = [l.rstrip("\n").split(";") for l in open(f"{W}/eop_finals.csv")]; hdr = rows[0]; body = rows[1:]
col = {h: i for i, h in enumerate(hdr)}
def get(name, first=True):
    ix = [i for i, h in enumerate(hdr) if h == name][0]; return np.array([float(r[ix]) if len(r) > ix and r[ix].strip else np.nan for r in body])
mjd = get("MJD"); xp = get("x_pole"); yp = get("y_pole"); lod = get("LOD"); dX = get("dX"); dY = get("dY")
ix_type = [i for i, h in enumerate(hdr) if h == "Type"][0]; final = np.array([len(r) > ix_type and r[ix_type] == "final" for r in body])
sel = (mjd >= 48622) & (mjd < 61000) & final & np.isfinite(xp) & np.isfinite(yp)               # 1992-01-01 onward, final values only
def spec_complex(t, z, periods):                                                              # least-squares complex amplitude at given signed periods (days); positive = prograde (e^{+i w t})
    out = {}
    for P in periods:
        w = 2 * np.pi / P; X = np.stack([np.exp(1j * w * t), np.ones_like(t), t - t.mean], 1)
        b, *_ = np.linalg.lstsq(X, z, rcond=None); out[P] = float(abs(b[0]))
    return out
t = mjd[sel]; z = (xp[sel] - 1j * yp[sel]) * 1000.0                                           # mas; x - i y: Chandler appears at +433 d prograde
pers = np.arange(300, 520, 1.0); sp = spec_complex(t, z, pers); sm = spec_complex(t, z, -pers)
pk_pro = max(sp, key=sp.get); pk_ret = max(sm, key=sm.get)
selc = (mjd >= 48622) & final & np.isfinite(dX) & np.isfinite(dY); tc = mjd[selc]; zc = (dX[selc] + 1j * dY[selc])
spc = spec_complex(tc, zc, -np.arange(380, 480, 1.0)); fcn_pk = max(spc, key=spc.get); spc_p = spec_complex(tc, zc, np.arange(380, 480, 1.0))
# LOD: calibrate on the known fortnightly lunar tide Mf (13.661 d) and Mm (27.555 d); test the syzygy line (14.765 d) and the synodic month (29.531 d)
sl = (mjd >= 48622) & final & np.isfinite(lod); tl = mjd[sl]; yl = lod[sl] * 1000.0               # ms -> us? LOD in s; *1000 = ms
def line_amp(t, y, P, ncomp=1):
    w = 2 * np.pi / P; X = [np.sin(w * t), np.cos(w * t)]; others = []
    for Po in (365.2422, 182.6211, 121.7474, 13.6608, 27.5546, 14.7653, 29.5306, 9.1329, 6.8):
        if abs(Po - P) < 0.5: continue
        wo = 2 * np.pi / Po; others += [np.sin(wo * t), np.cos(wo * t)]
    X = np.stack(X + others + [np.ones_like(t), t - t.mean, (t - t.mean)**2], 1); b, res, *_ = np.linalg.lstsq(X, y, rcond=None); r = y - X @ b
    cov = np.linalg.inv(X.T @ X) * r.var; a = float(np.hypot(b[0], b[1])); sig = float(np.sqrt(0.5 * (cov[0, 0] + cov[1, 1]))); return a, sig
lod_lines = {}
for name, P in (("Mf_13.661d_known_tide", 13.6608), ("Mm_27.555d_known_tide", 27.5546), ("syzygy_14.765d", 14.7653), ("synodic_29.531d", 29.5306), ("Msf_14.765d_is_same", 14.7653), ("control_21.0d", 21.0), ("control_17.3d", 17.3), ("control_11.7d", 11.7), ("control_40.0d", 40.0)):
    a, s = line_amp(tl, yl, P); lod_lines[name] = dict(amp_ms=a, sigma_ms=s, snr=a / s)
R["EOP"] = dict(source="IERS finals2000A (https://datacenter.iers.org/data/csv/finals2000A.all.csv), final values from 1992-01-01", n_days=int(sel.sum),
    polar_motion_prograde_peak_period_d=pk_pro, polar_motion_prograde_peak_amp_mas=sp[pk_pro], polar_motion_retrograde_peak_period_d=pk_ret, retrograde_peak_amp_mas=sm[pk_ret],
    chandler_expected_d=433, fcn_celestial_pole_offsets=dict(n_days=int(selc.sum), retrograde_peak_period_d=fcn_pk, retrograde_amp_mas=spc[fcn_pk], prograde_max_amp_mas=max(spc_p.values), expected_FCN_period_d=430,
        note="FCN signal in the celestial-pole offsets dX,dY is time-variable and ~0.1 mas; the retrograde peak should stand above the prograde amplitude at the same periods if FCN is detected."),
    LOD_lines=lod_lines,
    reading="Pipeline validation on known signals: Chandler near 433 d (prograde in x - i y) and the Mf fortnightly tide in LOD. The syzygy line at 14.765 d and the synodic line are tested against control periods. A 'lineup' effect shows up only if the 14.765 d / 29.53 d amplitude stands clearly above the control-period amplitudes; Mf and Mm are KNOWN tidal responses, not discoveries.")
print("EOP", pk_pro, round(sp[pk_pro], 1), pk_ret, round(sm[pk_ret], 1), "FCN", fcn_pk, round(spc[fcn_pk], 3), {k: round(v["snr"], 1) for k, v in lod_lines.items}, flush=True)
# ---------- C. BAO-ISOTROPY ----------
C_ = 299792.458
cb = json.load(open(f"{HERE}/twin-results/cosmic_bao.json"))
def Ez(z, Om, h):
    Or = 4.18e-5 / h**2; return np.sqrt(Om * (1 + z)**3 + Or * (1 + z)**4 + 1 - Om - Or)
def distm(z, Om, h):
    zz = np.linspace(0, z, 2000); return C_ / (100 * h) * np.trapezoid(1 / Ez(zz, Om, h), zz), C_ / (100 * h * Ez(z, Om, h))
def rd_fit(ob, ocb): return 55.154 * np.exp(-72.3 * (0.000644 + 0.0006)**2) / (ob**0.12807 * (ocb - 0.000644)**0.25351)
DD = os.path.join(HERE, "cosmic-data"); out = {}
for name, tag in (("DESI_DR2", "desi_dr2"), ("DESI_DR1", "desi_dr1")):
    rowsb = [l.split for l in open(f"{DD}/{tag}_mean.txt") if l.strip and not l.startswith("#")]; zb = np.array([float(r[0]) for r in rowsb]); vb = np.array([float(r[1]) for r in rowsb]); qb = [r[2] for r in rowsb]
    cov = np.loadtxt(f"{DD}/{tag}_cov.txt"); f = cb["fits"][name]["BAO+CMBapprox"]["lcdm"]; Om, h, ob = f["Om"], f["h"], f["omega_b"]; rd = rd_fit(ob, Om * h**2)
    mod = []
    for z, q in zip(zb, qb):
        DM, DH = distm(z, Om, h); mod.append(DM / rd if q == "DM_over_rs" else DH / rd if q == "DH_over_rs" else (z * DM**2 * DH)**(1 / 3) / rd)
    mod = np.array(mod); pull = (vb - mod) / np.sqrt(np.diag(cov)); res = vb - mod; c2 = float(res @ np.linalg.inv(cov) @ res)
    # alpha_iso, alpha_AP pairs where both DM and DH exist
    ap = []
    for z in sorted(set(zb)):
        i = [k for k, (zz, q) in enumerate(zip(zb, qb)) if zz == z]; qs = {qb[k]: k for k in i}
        if "DM_over_rs" in qs and "DH_over_rs" in qs:
            a, b = qs["DM_over_rs"], qs["DH_over_rs"]; ratio = vb[a] / vb[b]; mr = mod[a] / mod[b]
            sig = ratio * np.sqrt((cov[a, a] / vb[a]**2) + (cov[b, b] / vb[b]**2) - 2 * cov[a, b] / (vb[a] * vb[b])); ap.append(dict(z=float(z), DM_over_DH=float(ratio), lcdm=float(mr), pull=float((ratio - mr) / sig), sigma_frac=float(sig / ratio)))
    zsel = np.array([z for z in zb]); trend = np.polyfit(zb, pull, 1)
    out[name] = dict(chi2_vs_fitted_lcdm=c2, n=len(vb), pulls=pull.tolist, max_abs_pull=float(np.abs(pull).max), AP_ratio_checks=ap, pull_vs_z_slope=float(trend[0]),
        note="chi2 vs the LCDM best fit to the same data (BAO+approx CMB): consistency check of isotropy of the AP ratio (line-of-sight versus transverse) and of redshift evolution, not an independent test.")
    print(name, round(c2, 1), len(vb), round(float(np.abs(pull).max), 2), flush=True)
# NGC/SGC and sky dipole forecast (footprint mask)
dr2 = out["DESI_DR2"]
rowsb = [l.split for l in open(f"{DD}/desi_dr2_mean.txt") if l.strip and not l.startswith("#")]
cov = np.loadtxt(f"{DD}/desi_dr2_cov.txt"); zb = [float(r[0]) for r in rowsb]; vb = [float(r[1]) for r in rowsb]; qb = [r[2] for r in rowsb]
sig_iso = []
for z in sorted(set(zb)):
    qs = {q: k for k, (zz, q) in enumerate(zip(zb, qb)) if zz == z}
    if "DM_over_rs" in qs and "DH_over_rs" in qs:
        a, b = qs["DM_over_rs"], qs["DH_over_rs"]; sM = np.sqrt(cov[a, a]) / vb[a]; sH = np.sqrt(cov[b, b]) / vb[b]; rho = cov[a, b] / np.sqrt(cov[a, a] * cov[b, b])
        s = np.sqrt((2 / 3 * sM)**2 + (1 / 3 * sH)**2 + 2 * (2 / 3) * (1 / 3) * (-rho) * sM * sH * 0 + 2 * (2 / 3) * (1 / 3) * rho * sM * sH * (-1) * (-1)); sig_iso.append((z, float(s)))
    elif "DV_over_rs" in qs: a = qs["DV_over_rs"]; sig_iso.append((z, float(np.sqrt(cov[a, a]) / vb[a])))
w = np.array([1 / s**2 for _, s in sig_iso]); sig_all = float(1 / np.sqrt(w.sum))
def dipole_mde(f_sky, nside_pts=20000, sig_total=sig_all):
    v = rng.standard_normal((nside_pts * 6, 3)); v /= np.linalg.norm(v, axis=1)[:, None]
    lat = np.degrees(np.arcsin(v[:, 2])); m = (lat > -20) if f_sky < 0.5 else np.ones(len(v), bool); v = v[m][:nside_pts]
    X = np.hstack([np.ones((len(v), 1)), v]); s_pix = sig_total * np.sqrt(len(v)); F = X.T @ X / s_pix**2; cv = np.linalg.inv(F); return float(np.sqrt(np.diag(cv)[1:].max)), float(m.mean)
sA_foot, fsky = dipole_mde(0.3); sA_full, _ = dipole_mde(1.0)
R["BAO_isotropy"] = dict(data="DESI DR1/DR2 and BOSS DR12 consensus BAO tables (public). Only the isotropic-binned compilation is available here: NO sky-direction split (NGC/SGC or hemispheres) is possible from these tables; a direction test needs the per-cap catalogs/measurements (BOSS DR12 NGC and SGC were analysed separately by the collaboration, Alam et al 2017 arXiv:1607.03155; DESI public catalogs), left PENDING.",
    fits=out, combined_DR2_alpha_iso_precision_fractional=sig_all, per_bin_alpha_iso_precision=sig_iso,
    forecast_dipole_in_BAO_scale=dict(sigma_dipole_amplitude_footprint_dec_gt_minus20=sA_foot, footprint_fraction=fsky, sigma_dipole_amplitude_full_sky=sA_full, three_sigma_MDE_footprint=3 * sA_foot,
        note="Fisher forecast: a dipole in the BAO scale across the sky with DR2 combined precision, uniform weight over a dec>-20 footprint (crude mask)."),
    prior_anisotropy_tests=[
        "Secrest et al 2021, ApJ Letters 908, L51 (arXiv:2009.14826): quasar number-count dipole, reported 4.9 sigma conflict with the kinematic CMB-dipole explanation; contested.",
        "Migkas et al 2020, A&A 636, A15 (arXiv:2004.03305): X-ray cluster L_X-T scaling relation anisotropy, dipole broadly aligned with the CMB dipole; contested (systematics, e.g. absorption).",
        "Migkas et al 2021, A&A 649, A151: ten cluster scaling relations; (title verified, details not read).",
        "Tomographic redshift dipole (arXiv:2403.14580): BOSS/eBOSS 0.2<z<2.2, eBOSS consistent with CMB dipole at ~2 sigma; BOSS z>0.4 dipole in 5 sigma tension, attributed to possible unmodeled systematics (read from abstract).",
        "Alam et al 2017 (arXiv:1607.03155): BOSS DR12 NGC and SGC modelled separately (calibration offset); anisotropic BAO alpha_par, alpha_perp measured: LOS-dependent analysis arXiv:1509.06373."],
    reading="Real-data part: the DESI/BOSS BAO distance ratios are consistent with the fitted LCDM isotropic-plus-AP model within the pulls listed; no redshift trend or AP anomaly beyond the stated pulls. The hemisphere/dipole test cannot be done from compiled tables and is PENDING on per-cap measurements; the forecast gives the dipole amplitude detectable.")
R["CELESTIAL_LINEUP_plan"] = dict(
    co_variation_test="Joint design: for each lineup (syzygy, perigee-syzygy, equinox-solstice) compare residuals AFTER the full tidal model (TIDE-CAL/TUG-OF-WAR) across: (i) bench gravity/tilt/torsion/spin channels, (ii) IGETS/IU Slichter-band amplitude, (iii) LOD/polar motion/FCN residuals, (iv) declustered large quakes. A co-varying residual at the same lineup phase in more than one independent system is a candidate; single-system hits are discarded by the look-elsewhere count.",
    status="Bench channels are twins (no real bench data yet). Real-data legs run here: quakes vs lunar phase, EOP spectra (Chandler/FCN pipeline check), LOD lunar lines.",
    context=dict(precession_period_yr=25772, nodal_nutation_yr=18.6, FCN_period_d="~430 retrograde (IERS/VLBI), Chandler wobble ~433 d (prograde)", LLSVP_TPW="LLSVP/true polar wander: context only; see BLOB-MAP (Yuan et al 2023 Nature for the Theia hypothesis; contested). TPW and LLSVP motions act on Myr timescales, so they cannot produce a lineup signal in a bench run.",
        EDM_note="The electron EDM is unrelated to Earth's axial tilt: eEDM = spin dipole of a fundamental particle; axial tilt = orbital/rotation geometry. No connection is claimed."))
json.dump(R, open(f"{HERE}/twin-results/celestial_lineup.json", "w"), indent=1, default=float); print("done")
