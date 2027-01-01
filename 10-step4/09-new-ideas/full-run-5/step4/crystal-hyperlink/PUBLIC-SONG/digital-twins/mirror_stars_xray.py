#!/usr/bin/env python3
"""MIRROR-STARS X-ray cross-match: the 57 quality-cut faint-blue Gaia DR3 candidates (data-gaia/faint_blue.csv, mirror_light.py box)
against eROSITA-DE DR1 eRASS1 main (HEASARC 'erass1main', 0.2-2.3 keV; Merloni et al. 2024 A&A 682 A34) and ROSAT 2RXS ('rass2rxs'; Boller et al. 2016 A&A 588 A103).
Gaia positions (epoch 2016.0) are propagated with their proper motions to ~2020.0 (eRASS1; epoch CHOSEN/FM) and ~1991.0 (RASS; FM).
Control: the same matching on sky-shifted positions (1-3 deg random offsets, 6 sets) estimates the chance-match rate.
Search radius 30 arcsec (CHOSEN). Candidate X-ray detection is NOT a mirror-star claim: M-dwarf/WD+dM companions and AGN/clusters are the mundane explanations."""
import csv, os, json, sys, numpy as np, io, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor
from astropy.io.votable import parse_single_table
from astropy.coordinates import SkyCoord
import astropy.units as u
HERE = os.path.dirname(os.path.abspath(__file__)); TR = os.path.join(HERE, "twin-results")
URL = "https://heasarc.gsfc.nasa.gov/xamin/vo/tap/sync"
def tap(q):
    d = urllib.parse.urlencode(dict(REQUEST="doQuery", LANG="ADQL", QUERY=q)).encode()
    for k in range(3):
        try: return parse_single_table(io.BytesIO(urllib.request.urlopen(urllib.request.Request(URL, d), timeout=120).read())).to_table()
        except Exception as e: err = e
    raise err
rows = [r for r in csv.DictReader(open(os.path.join(HERE, "data-gaia/faint_blue.csv"))) if float(r["ruwe"]) < 1.4 and float(r["phot_bp_rp_excess_factor"]) < 1.5]
ra0 = np.array([float(r["ra"]) for r in rows]); de0 = np.array([float(r["dec"]) for r in rows]); pa = np.array([float(r["pmra"]) for r in rows]); pd = np.array([float(r["pmdec"]) for r in rows]); plx = np.array([float(r["parallax"]) for r in rows])
def prop(t):
    dt = t - 2016.0
    return ra0 + pa * dt / np.cos(np.radians(de0)) / 3.6e6, de0 + pd * dt / 3.6e6
def cone(tb, cols, ra, dec, rad=30.0):
    q = "SELECT %s, ra AS xra, dec AS xdec FROM %s WHERE CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', %.6f, %.6f, %.8f)) = 1" % (cols, tb, ra, dec, rad / 3600.0)
    t = tap(q); return t
def run_set(tb, cols, ra, dec, fluxcol):
    def one(i):
        t = cone(tb, cols, ra[i], dec[i]); out = []
        for r in t:
            sep = SkyCoord(ra[i] * u.deg, dec[i] * u.deg).separation(SkyCoord(float(r["xra"]) * u.deg, float(r["xdec"]) * u.deg)).arcsec
            out.append(dict(sep=float(sep), **{c: (None if np.ma.is_masked(r[c]) else (float(r[c]) if np.issubdtype(type(r[c]), np.number) else str(r[c]))) for c in cols.split(", ")}))
        return out
    with ThreadPoolExecutor(8) as ex: return list(ex.map(one, range(len(ra))))
res = {}
for name, tb, cols, epoch in (("eRASS1", "erass1main", "name, p1_detect_likelihood, b1_flux, b1_flux_error", 2020.0), ("2RXS", "rass2rxs", "name, count_rate, detection_likelihood", 1991.0)):
    ra, de = prop(epoch)
    real = run_set(tb, cols, ra, de, None)
    rng = np.random.default_rng(4460 if name == "eRASS1" else 4461); ctl = []
    for k in range(6):
        ang = rng.uniform(0, 2 * np.pi, len(ra)); off = rng.uniform(1.0, 3.0, len(ra))
        ctl.append(sum(1 for m in run_set(tb, cols, ra + off * np.cos(ang) / np.cos(np.radians(de)), np.clip(de + off * np.sin(ang), -89.9, 89.9), None) if m))
    # coverage: sources within 1 deg of each candidate
    cov = []
    for i in range(0, len(ra), 1):
        pass
    res[name] = dict(epoch_used=epoch, radius_arcsec=30, n_candidates=len(ra), n_matched=sum(1 for m in real if m), matches=[dict(source_id=rows[i]["source_id"], d_pc=1000 / plx[i], G=float(rows[i]["phot_g_mean_mag"]), bp_rp=float(rows[i]["bp_rp"]), x=m) for i, m in enumerate(real) if m],
                     control_matches_per_set=ctl, control_mean=float(np.mean(ctl)), control_sd=float(np.std(ctl)))
# footprint coverage (eRASS1 German half): candidates with >=1 eRASS1 source inside 1 deg
ra, de = prop(2020.0)
def covq(i): return len(cone("erass1main", "name", ra[i], de[i], 3600.0)) > 0
with ThreadPoolExecutor(8) as ex: cv = list(ex.map(covq, range(len(ra))))
res["eRASS1"]["n_in_footprint_1deg_test"] = int(sum(cv))
gl = SkyCoord(ra0 * u.deg, de0 * u.deg).galactic.l.deg; res["eRASS1"]["n_with_gal_l_gt_180"] = int((gl > 180).sum())
json.dump(res, open(os.path.join(TR, "mirror_stars_xray.json"), "w"), indent=1, default=float)
for k, v in res.items(): print(k, "cands", v["n_candidates"], "matched", v["n_matched"], "control per set", v["control_matches_per_set"], "footprint", v.get("n_in_footprint_1deg_test"), v.get("n_with_gal_l_gt_180"))
