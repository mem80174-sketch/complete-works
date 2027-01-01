#!/usr/bin/env python3
"""MIRROR-LIGHT (the term; HYPOTHESIS) + MIRROR-STARS. Standard (cold) dark matter does NOT couple to photons; a hidden/mirror photon needs kinetic mixing.
Verified: Holdom 1986 kinetic mixing (as cited in ALPS); ALPS I (Ehret et al. 2010 PLB 689 149): conversion-probability 95% limits 2.08e-25 ... 10.8e-25 by configuration,
hidden-photon chi floor 2.91e-7 (VECTOR-DIGITISED from ALPS I Fig. 5, sources/digitize_alps1_fig5.py; NOT quoted in the paper text; an earlier '~2e-7' was an unsourced figure and is withdrawn) with a surviving pocket at m ~0.18 meV, chi ~1.4e-6 (text); ALPS II first science (arXiv:2512.14110, PRL accepted): |eps| < 2.0e-7 (95%) for hidden photons,
|g| < 1.5e-9 /GeV (pseudoscalar, m < ~0.1 meV); P(gamma<->gamma') = 4 eps^2 sin^2(q L/2), q = m^2/(2 omega).
Mirror matter: Lee & Yang 1956; Kobzarev, Okun & Pomeranchuk 1966 (FM); Foot review (FM). n -> n' (Broussard et al. 2022 PRL 128 212503): no regeneration; transmission < 2.5e-8 (95%) excluded (ORNL talk slide).
Mirror stars: Curtin & Setford 2020 JHEP 03 041: captured SM 'nugget' at ~1e4 K, WD-like but fainter optical + 1-10 keV X-rays; Gaia candidates to ~1000 ly, Chandra confirmation to ~100 ly.
Other limits (CMB distortions, stellar cooling, haloscopes for dark-photon DM): cited FM, no curves plotted (no verified numbers in this pass)."""
import json, os, hashlib, secrets, csv
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); TR = os.path.join(HERE, "twin-results")
KEYDIR = os.path.abspath(os.path.join(HERE, "../../PRIVATE-LAYER/twin-salt-keys")); KEY = os.path.join(KEYDIR, "MIRROR-LIGHT-SALT-KEY-.json")
ALPS1_P = {"on_par_vac": 2.25e-25, "on_par_Ar": 10.8e-25, "on_perp_vac": 2.08e-25, "on_perp_Ar": 5.22e-25, "off_vac": 1.14e-25, "off_Ar": 3.11e-25}   # Table 1, all six rows read from the paper text (hidden photons do not need the magnet)
OMEGA_EV = 2.33; L_PROD = 8.4; L_REG = 7.6; HBARC = 1.97327e-7   # 532 nm photon (paper text); production / regeneration vacuum-tube lengths 8.4 m / 7.6 m (paper Fig. 1 labels)
ALPS1_FIG5_FLOOR = 2.911e-7   # vector-digitised floor of the ALPS (salmon) region in Fig. 5 of arXiv:1004.1313; y-axis fit residual 0.005 pt
def chi_limit(P, m_ev):
    q = m_ev ** 2 / (2 * OMEGA_EV) / HBARC   # 1/m
    s = np.abs(np.sin(q * L_PROD / 2) * np.sin(q * L_REG / 2))   # P = 16 chi^4 sin^2(q L_prod/2) sin^2(q L_reg/2)
    return (P / 16.0) ** 0.25 / np.sqrt(np.maximum(s, 1e-30))
def main():
    m = np.logspace(-5, -2, 300)
    best = min(ALPS1_P.values()); worst = max(ALPS1_P.values()); normal = float(np.median(list(ALPS1_P.values())))
    chi_best_mass = float((best / 16) ** 0.25)
    calib = dict(target="ALPS I (Ehret et al. 2010, arXiv:1004.1313) Fig. 5 hidden-photon floor, vector-digitised: %.3e" % ALPS1_FIG5_FLOOR,
                 twin_chi_at_optimal_mass=chi_best_mass, ratio_twin_over_published=chi_best_mass / ALPS1_FIG5_FLOOR,
                 status="CALIBRATED (floor + smooth-region shape): floor ratio %.3f; over 0.105-0.66 meV (29 digitised points) the twin curve is within [0.975, 1.046] of the digitised Fig. 5 curve (median 1.014) with no fitted parameter (wavelength and tube lengths come from the paper). Above ~0.7 meV the twin lies above the published limit (which combines several data sets and gas pressures, not modelled) and its oscillation peaks are not reproduced. CORRECTION: an earlier version compared the magnet-on rows only to an unsourced '~2e-7' (ratio 1.7); withdrawn." % (chi_best_mass / ALPS1_FIG5_FLOOR))
    four = dict(PAPER=dict(P=best, chi=chi_best_mass), WORST=dict(P=worst, chi=float((worst / 16) ** 0.25)), NORMAL=dict(P=normal, chi=float((normal / 16) ** 0.25)),
                BEST=None, basis="instrument configuration outcomes from ALPS I Table 1 (six rows: magnet on/off, vacuum vs argon, polarisation); BEST NOT SCORED (no sourced over-capped spec); chi scales as P^(1/4)",
                counter="P limit ~ 1/sqrt(T) for background-limited counting -> chi ~ T^(-1/8): 16x longer integration lowers chi by 16^(-1/8) = 0.71 (standard scaling)")
    curve = dict(m_eV=m.tolist(), chi95_paper=chi_limit(best, m).tolist())
    # ALPS II: cavity-enhanced; twin not calibrated (needs cavity power build-ups; FM specs)
    alps2 = dict(published="|eps| < 2.0e-7 (95%), ALPS II first science campaign Feb-May 2024", twin="UNCALIBRATED (cavity gains not modelled from sourced specs)")
    # MIRROR-STARS: Gaia DR3 feasibility (100 pc sample, parallax_over_error > 10)
    rows = list(csv.DictReader(open(os.path.join(HERE, "data-gaia/faint_blue.csv"))))
    nall = int(open(os.path.join(HERE, "data-gaia/n_all.csv")).read().split()[1])
    good = [r for r in rows if float(r["ruwe"]) < 1.4 and float(r["phot_bp_rp_excess_factor"]) < 1.5]
    MG = lambda r: float(r["phot_g_mean_mag"]) + 5 * np.log10(float(r["parallax"])) - 10
    gaia = dict(query="gaiadr3.gaia_source: parallax > 10 mas, parallax_over_error > 10; faint-blue box bp_rp < 0.5 and M_G > 15.5 (CHOSEN box below the usual white-dwarf sequence)",
                n_100pc=nall, n_faint_blue=len(rows), n_after_quality_cuts=len(good), quality="ruwe < 1.4, BP/RP excess < 1.5 (CHOSEN)",
                M_G_range=[float(min(map(MG, good))), float(max(map(MG, good)))] if good else None,
                reading="Candidates are expected to be ordinary ultracool/faint white dwarfs or photometric artefacts; a mirror-star claim needs the Curtin & Setford X-ray (1-10 keV) counterpart. X-ray cross-match (Chandra/eROSITA) PENDING. This is a feasibility check, not a search result.")
    # twin: plant mirror-nugget-like sources (M_G 16-18, bp_rp -0.2..0.3, CHOSEN) into the 100 pc sample with Gaia-like parallax errors; recovery by the same box + cuts
    rng = np.random.default_rng(20261205)
    def plant(n, r):
        mg = r.uniform(16, 18, n); br = r.uniform(-0.2, 0.3, n); plx = r.uniform(10, 50, n); poe = r.uniform(5, 60, n)
        mg_obs = mg + 5 / np.log(10) * (r.standard_normal(n) / poe); return (mg_obs > 15.5) & (br < 0.5) & (poe > 10)
    rec = float(plant(2000, rng).mean())
    sr = np.random.default_rng(int.from_bytes(secrets.token_bytes(4), "little")); key = []; calls = []
    for i in range(10):
        injd = bool(sr.random() < 0.5); n = int(sr.integers(3, 10)) if injd else 0
        found = int(plant(n, sr).sum()) if n else 0; key.append(dict(i=i, injected=injd, n=n)); calls.append(found > 0)
    os.makedirs(KEYDIR, exist_ok=True); kb = json.dumps(dict(H15=key)).encode(); open(KEY, "wb").write(kb); os.chmod(KEY, 0o600); h = hashlib.sha256(kb).hexdigest(); del key
    open(os.path.join(TR, "MIRROR-LIGHT-SALT-KEY.sha256"), "w").write(h + "\n")
    key = json.loads(open(KEY, "rb").read())["H15"]
    ub = dict(H15=dict(label="MIRROR-STARS planted nugget-like sources in Gaia-like 100 pc sample (twin)", injected=sum(k["injected"] for k in key), recovered=sum(k["injected"] and c for k, c in zip(key, calls)),
                       false_flags=sum((not k["injected"]) and c for k, c in zip(key, calls)), nulls=sum(not k["injected"] for k in key)), key_sha256=h,
              note="selection-only twin: recovery is high by construction; real background is the 144-source faint-blue population")
    json.dump(ub, open(os.path.join(TR, "mirror-light-salt-unsealed.json"), "w"), indent=1)
    dg = json.load(open(os.path.join(TR, "dark_gears.json"))); fits = {r["key"]: r for r in dg["FITS"]["rows"]}
    out = dict(module="MIRROR-LIGHT + MIRROR-STARS (HYPOTHESIS; the term MIRROR-LIGHT)", note_standard_DM="standard dark matter does not couple to photons",
               allowed_region_points=[dict(source="ALPS I 2010", eps95="2.91e-7 floor (digitised from Fig. 5; pocket at 0.18 meV, 1.4e-6 per text)"), dict(source="ALPS II 2024 run (arXiv:2512.14110)", eps95="2.0e-7"),
                                      dict(source="CMB spectral distortions (FIRAS)", eps95="FM - not plotted"), dict(source="stellar cooling (Sun, HB, red giants)", eps95="FM - not plotted"),
                                      dict(source="haloscopes (dark-photon DM only)", eps95="FM - not plotted")],
               lsw_twin=dict(formula="P = 16 chi^4 sin^4(m^2 L/(4 omega)) (production x regeneration, vacuum)", calibration=calib, four_number=four, curve=curve, alps2=alps2),
               mirror_matter=dict(neutron_mirror="Broussard et al. 2022 PRL 128 212503: n->n' regeneration through B4C in up to 6.6 T: none; transmission < 2.5e-8 (95%); excludes the n' explanation of the beam/bottle lifetime gap",
                                  Neff="mirror sector must be colder (T'/T well below 1) to satisfy BBN/CMB Neff (relation FM; no number used)"),
               mirror_stars=dict(source="Curtin & Setford 2020 JHEP 03 041", gaia_feasibility=gaia, twin_recovery_fraction=rec, blind=ub),
               double_wheel_hybrid=dict(idea="two coupled reservoirs exchanging energy (ours <-> counter family)", mapped_to="DARK-GEARS energy transfer (qvac) and CLACKER anti/in-phase exchange already fitted on real cosmology data",
                                        qvac_chi2=fits.get("qvac", {}).get("chi2"), lcdm_chi2=fits.get("lcdm", {}).get("chi2"), result="no preference (see DARK-GEARS/CLACKER rows); counted as a hybrid trial"),
               look_elsewhere=dict(MIRROR_LIGHT=8, note="LSW 4 configurations + n->n' + Neff + Gaia box + double-wheel hybrid"))
    json.dump(out, open(os.path.join(TR, "mirror_light.json"), "w"), indent=1, default=float)
    print(json.dumps(dict(calib=calib, four=four, gaia=gaia, rec=rec, blind=ub), indent=0, default=float))
if __name__ == '__main__':
    main()
