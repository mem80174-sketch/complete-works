#!/usr/bin/env python3
"""GW-PATCH (the term; HYPOTHESIS): patchy GW 'speed' from many overlapping waves -> hot/cold areas.
GR note: vacuum speed is c; arrival offsets come from path (Shapiro) delays and lensing.
Data: NANOGrav 15-yr anisotropy paper (Agazie et al. 2023 ApJL 956 L3, arXiv 2306.16221) radiometer maps (frequentist + Bayesian, Nside 8),
DIGITIZED from the embedded rasters in the arXiv source figures (colour -> value via the colourbar; APPROXIMATION).
Templates: 2MRS (Huchra et al. 2012 ApJS 199 26) galaxy counts and K-light (cz 1000-15000 km/s, CHOSEN), CMB dipole direction (FM).
Null: random SO(3) rotations of each template. Twins + blind (sealed key)."""
import json, os, hashlib, secrets
import numpy as np, healpy as hp
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); TR = os.path.join(HERE, "twin-results"); AD = os.path.join(HERE, "data-ng15/anisotropy")
KEYDIR = os.path.abspath(os.path.join(HERE, "../../PRIVATE-LAYER/twin-salt-keys")); KEY = os.path.join(KEYDIR, "GW-PATCH-SALT-KEY-.json")
NSIDE = 8; NPIX = hp.nside2npix(NSIDE); NROT = 2000
# colourbar calibration from the PDF tick-label boxes (points); frame 16.75-276.25 pt detected on the 288-dpi render
MAPS = {"frequentist_radiometer": ("radimg-000.png", "radimg-002.png", (76.37, 27.437, 0.0)),
        "bayesian_radiometer": ("bayimg-000.png", "bayimg-002.png", (41.82, 58.66, 2.0))}
FRAME = (16.75, 276.25)
def moll_xy(ra_deg, dec_deg):
    lam = -np.radians(ra_deg - 180.0); lam = (lam + np.pi) % (2 * np.pi) - np.pi; phi = np.radians(dec_deg)
    th = phi.copy()
    for _ in range(60):
        f = 2 * th + np.sin(2 * th) - np.pi * np.sin(phi); d = 2 + 2 * np.cos(2 * th); th = th - np.where(np.abs(d) > 1e-9, f / d, 0)
    return lam / np.pi * np.cos(th), np.sin(th)   # u in [-1,1], v in [-1,1]
def digitize(name):
    mimg, cimg, (x0, s, v0) = MAPS[name]
    a = np.array(Image.open(os.path.join(AD, mimg)).convert("RGB")).astype(float); H, W, _ = a.shape
    cb = np.array(Image.open(os.path.join(AD, cimg)).convert("RGB")).astype(float); row = cb[cb.shape[0] // 2]
    vl = v0 + (FRAME[0] - x0) / s; vr = v0 + (FRAME[1] - x0) / s; vals = np.linspace(vl, vr, row.shape[0])
    th, ph = hp.pix2ang(NSIDE, np.arange(NPIX)); ra = np.degrees(ph); dec = 90 - np.degrees(th)
    out = np.zeros(NPIX); err = np.zeros(NPIX)
    for i in range(NPIX):
        u, v = moll_xy(np.array([ra[i]]), np.array([dec[i]])); u = u[0] * 0.995; v = v[0] * 0.995
        px = int(round((u + 1) / 2 * (W - 1))); py = int(round((1 - v) / 2 * (H - 1)))
        c = a[max(py - 1, 0):py + 2, max(px - 1, 0):px + 2].reshape(-1, 3).mean(0)
        dd = ((row - c) ** 2).sum(1); j = int(np.argmin(dd)); out[i] = vals[j]; err[i] = np.sqrt(dd[j])
    return out * 1e-15, err, (vl, vr)
def eq_to_vec(ra, dec): return hp.ang2vec(np.radians(90 - dec), np.radians(ra))
def load_2mrs():
    ra, dec, k, cz = [], [], [], []
    for ln in open(os.path.join(HERE, "cosmic-data/twomrs_vizier_J_ApJS_199_26.tsv")):
        p = ln.rstrip("\n").split("\t")
        if len(p) < 4 or ln.startswith("#"): continue
        try: v = (float(p[0]), float(p[1]), float(p[2]), float(p[3]))
        except ValueError: continue
        ra.append(v[0]); dec.append(v[1]); k.append(v[2]); cz.append(v[3])
    return np.array(ra), np.array(dec), np.array(k), np.array(cz)
def template_from_vecs(vecs, w, fwhm_deg=20.0):
    m = np.bincount(hp.vec2pix(NSIDE, vecs[:, 0], vecs[:, 1], vecs[:, 2]), weights=w, minlength=NPIX).astype(float)
    m = m / m.mean() - 1 if m.mean() > 0 else m
    return hp.smoothing(m, fwhm=np.radians(fwhm_deg), iter=1)
def rand_rot(rng):
    q = rng.standard_normal(4); q /= np.linalg.norm(q); a, b, c, d = q
    return np.array([[a*a+b*b-c*c-d*d, 2*(b*c-a*d), 2*(b*d+a*c)], [2*(b*c+a*d), a*a-b*b+c*c-d*d, 2*(c*d-a*b)], [2*(b*d-a*c), 2*(c*d+a*b), a*a-b*b-c*c+d*d]])
def corr(x, y): x = x - x.mean(); y = y - y.mean(); return float((x * y).sum() / np.sqrt((x * x).sum() * (y * y).sum()))
def main():
    rng = np.random.default_rng(20261205)
    maps = {}; dig = {}
    for n in MAPS:
        m, e, rngv = digitize(n); maps[n] = m
        th, ph = hp.pix2ang(NSIDE, np.arange(NPIX)); imax, imin = int(np.argmax(m)), int(np.argmin(m))
        dig[n] = dict(colourbar_range_1e15=list(rngv), median_rgb_mismatch=float(np.median(e)), max_rgb_mismatch=float(e.max()),
                      hot_ra_dec=[float(np.degrees(ph[imax])), float(90 - np.degrees(th[imax]))], cold_ra_dec=[float(np.degrees(ph[imin])), float(90 - np.degrees(th[imin]))],
                      max=float(m.max()), min=float(m.min()), mean=float(m.mean()))
    ra, dec, k, cz = load_2mrs(); sel = (cz > 1000) & (cz < 15000)
    vec = eq_to_vec(ra[sel], dec[sel]); lum = 10 ** (-0.4 * k[sel]) * cz[sel] ** 2   # K-light proxy ~ flux x distance^2 (Hubble-flow distance, CHOSEN)
    tdefs = {"2MRS_counts": (vec, np.ones(sel.sum())), "2MRS_Klight": (vec, lum)}
    dip = eq_to_vec(np.array([167.94]), np.array([-6.94]))[0]   # CMB dipole (l,b)=(264.0,48.3) -> (RA,Dec) ~ (167.9,-6.9) FM
    pixv = np.array(hp.pix2vec(NSIDE, np.arange(NPIX))).T
    res = {}; ntr = 0; nullmax = []
    real_tabs = {}
    for tn, (v, w) in tdefs.items():
        t0 = template_from_vecs(v, w); rots = [rand_rot(rng) for _ in range(NROT)]
        tr = [template_from_vecs(v @ R.T, w) for R in rots]
        for mn, m in maps.items():
            r0 = corr(m, t0); rn = np.array([corr(m, t) for t in tr]); ntr += 1
            res["%s x %s" % (mn, tn)] = dict(r=r0, p_two_sided=float((1 + (np.abs(rn) >= abs(r0)).sum()) / (NROT + 1)), null_sd=float(rn.std()))
        real_tabs[tn] = (t0, tr)
    rotsd = [rand_rot(rng) for _ in range(NROT)]
    for mn, m in maps.items():
        r0 = corr(m, pixv @ dip); rn = np.array([corr(m, pixv @ (R @ dip)) for R in rotsd]); ntr += 1
        res["%s x CMB_dipole" % mn] = dict(r=r0, p_two_sided=float((1 + (np.abs(rn) >= abs(r0)).sum()) / (NROT + 1)), null_sd=float(rn.std()))
    pmin = min(v["p_two_sided"] for v in res.values()); sidak = 1 - (1 - pmin) ** ntr
    # twins: inject K-light template into the frequentist map at fractions of the map rms; recovery = p<0.01 against rotations
    m = maps["frequentist_radiometer"]; t0, tr = real_tabs["2MRS_Klight"]; tz = (t0 - t0.mean()) / t0.std()
    inj = []
    for frac in [0.25, 0.5, 1.0]:
        hits = 0
        for _ in range(10):
            R = rand_rot(rng); base = hp.Rotator(rot=list(rng.uniform(0, 360, 3)), deg=True).rotate_map_pixel(m) if hasattr(hp.Rotator, "rotate_map_pixel") else np.roll(m, rng.integers(NPIX))
            mm = base + frac * m.std() * tz; r0 = corr(mm, t0); rn = np.array([corr(mm, t) for t in tr[:400]])
            hits += (1 + (np.abs(rn) >= abs(r0)).sum()) / 401 < 0.01
        inj.append(dict(injected_fraction_of_map_rms=frac, recovered=int(hits), of=10))
    # blind H11
    srng = np.random.default_rng(int.from_bytes(secrets.token_bytes(4), "little")); key = []; mocks = []
    for i in range(10):
        injd = bool(srng.random() < 0.5); fr = float(srng.uniform(0.4, 1.0)) if injd else 0.0
        base = hp.Rotator(rot=list(srng.uniform(0, 360, 3)), deg=True).rotate_map_pixel(m)
        mocks.append((base + fr * m.std() * tz).tolist()); key.append(dict(i=i, injected=injd, fraction=fr))
    os.makedirs(KEYDIR, exist_ok=True); kb = json.dumps(dict(H11=key)).encode(); open(KEY, "wb").write(kb); os.chmod(KEY, 0o600); h = hashlib.sha256(kb).hexdigest()
    open(os.path.join(TR, "GW-PATCH-SALT-KEY.sha256"), "w").write(h + "\n"); del key
    calls = []
    for s in mocks:
        s = np.array(s); r0 = corr(s, t0); rn = np.array([corr(s, t) for t in tr[:400]]); calls.append(bool((1 + (np.abs(rn) >= abs(r0)).sum()) / 401 < 0.01))
    json.dump(dict(rule="p<0.01 vs 400 rotations of the 2MRS K-light template (frozen)", calls=calls), open(os.path.join(TR, "gw-patch-salt-analysis.json"), "w"))
    kb2 = open(KEY, "rb").read(); assert hashlib.sha256(kb2).hexdigest() == h; key = json.loads(kb2)["H11"]
    ub = dict(H11=dict(label="GW-PATCH: 2MRS K-light pattern planted in rotated NG15 radiometer map", injected=sum(k["injected"] for k in key),
                       recovered=sum(k["injected"] and c for k, c in zip(key, calls)), false_flags=sum((not k["injected"]) and c for k, c in zip(key, calls)),
                       nulls=sum(not k["injected"] for k in key)), key_sha256=h)
    json.dump(ub, open(os.path.join(TR, "gw-patch-salt-unsealed.json"), "w"), indent=1)
    out = dict(module="GW-PATCH (HYPOTHESIS; the term)", source="Agazie et al. 2023 ApJL 956 L3 (NANOGrav 15-yr anisotropy): no significant anisotropy; dipole C1/C0 < 27% (95%), broadband C(l>0)/C0 < 20% (arXiv v1 abstract); anisotropy S/N ~4 at p=0.05",
               digitization=dig, maps_note="Nside 8 maps digitized from figure rasters: APPROXIMATION, no noise covariance", tests=res, n_trials=ntr, p_min=pmin, sidak_global=sidak,
               twins=dict(injections=inj), blind=ub, templates_note="2MRS cz 1000-15000 km/s (CHOSEN), 20 deg FWHM smoothing (CHOSEN); CMB dipole (l,b)=(264.0,48.3) FM",
               look_elsewhere=dict(GW_PATCH=ntr, note="2 maps x 3 templates"))
    json.dump(out, open(os.path.join(TR, "gw_patch.json"), "w"), indent=1)
    print(json.dumps(dict(dig=dig, tests=res, sidak=sidak, inj=inj, blind=ub), indent=0))
main()
