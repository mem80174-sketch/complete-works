#!/usr/bin/env python3
"""FUEL-CYCLE (). the project: 'the cradle's leak is black holes and gravity siphoning and recycling energy back where it is needed, as part of a fuel cycle.' LABEL: HYPOTHESIS.
(1) Cosmic BH energy ledger: accretion rest-mass energy in vs radiative + kinetic feedback out, over cosmic time; rhythm check vs BALANCE-RIPPLE / CLACKER timing (look-elsewhere by random-phase/period null).
(2) Notes: Penrose 1969 (Riv. Nuovo Cimento 1, 252); Fabian 2012 ARA&A 50, 455 (AGN feedback, heating/cooling balance); Fabian et al. 2003 MNRAS 344, L43 (Perseus ripples: ~11 kpc spacing,
    ~1170 km/s at 5 keV -> period ~9.6e6 yr); Chandra press release 03-284 (9 Sep 2003) and Chandra Chronicle (16 Sep 2003).
(3) Perseus added to the PUBLIC universal song as a sourced note, transposed UP 57 octaves, with JSON provenance.
Sources (verified 2026-12-05): BHAR density ~ SFRD^(1.4 +- 0.2) (Aird et al. 2010; Delvecchio et al. 2014; Ueda et al. 2014, as summarised in MNRAS stab1794); Aird et al. 2015 MNRAS 451, 1892:
accretion luminosity density peaks at z = 1.76 +- 0.05; Madau & Dickinson 2014 ARA&A 52, 415 (psi(z); Soltan argument with eps = 0.1); Marconi et al. 2004 MNRAS 351, 169: rho_BH = 4.6 (+1.9 -1.4) e5 Msun/Mpc^3,
eps = 0.04-0.16; Merloni & Heinz 2008 MNRAS 388, 1011: <eps_kin> = 0.0028 +- 0.0008 (flat-spectrum) or 0.0053 +- 0.0015 (with steep-spectrum); z = 0 kinetic power density 2.5-10e39 erg/s/Mpc^3; AGN radiative ~1.6e40 erg/s/Mpc^3."""
import os, json, numpy as np, wave
HERE = os.path.dirname(os.path.abspath(__file__)); TR = os.path.join(HERE, "twin-results"); P = os.path.normpath(os.path.join(HERE, ".."))
import dg_core as D
TF = D.TF; aa = D.aa; z = 1 / aa - 1; G = D.G; psi = G["psi_md14"]
Msun = 1.989e33; c = 2.998e10; Gyr = 3.15576e16; Mpc3 = (3.0857e24) ** 3
m = (z <= 6.0)
R = {"label": "HYPOTHESIS"}
ledgers = {}
for lab, expo in (("BHAR ~ SFRD^1.4", 1.4), ("BHAR ~ SFRD (tracking)", 1.0)):
    for eps in (0.04, 0.1, 0.16):
        shp = np.where(m, psi(np.clip(z, 0, 6)) ** expo, 0.0)
        integ = np.sum(0.5 * (shp[1:] + shp[:-1]) * np.diff(TF))                         # Gyr x shape units
        norm = 4.6e5 / ((1 - eps) * integ)                                               # rho_BH,0 = (1-eps) int Mdot dt  (Soltan, no mergers/wanderers)
        mdot = norm * shp                                                                # Msun / Mpc^3 / Gyr
        Pin = mdot * Msun * c**2 / Gyr                                                   # erg/s/Mpc^3 rest-mass inflow
        led = dict(rad=eps * Pin, kin_FS=0.0028 * Pin, kin_FSSS=0.0053 * Pin, Pin=Pin)
        ledgers[(lab, eps)] = led
        i0 = -1; ip = int(np.argmax(Pin))
        E_in = float(np.sum(0.5 * (Pin[1:] + Pin[:-1]) * np.diff(TF)) * Gyr)            # erg/Mpc^3 integrated
        R.setdefault("LEDGER", []).append(dict(shape=lab, eps_rad=eps, rest_mass_energy_in_erg_per_Mpc3=E_in, radiated_erg_per_Mpc3=eps * E_in, kinetic_erg_per_Mpc3_range=[0.0028 * E_in, 0.0053 * E_in],
            locked_in_BH_fraction=1 - eps - 0.0053, z_peak_inflow=float(z[ip]), t_peak_Gyr=float(TF[ip]), z0_radiative_erg_s_Mpc3=float(led["rad"][i0]), z0_kinetic_erg_s_Mpc3_range=[float(led["kin_FS"][i0]), float(led["kin_FSSS"][i0])]))
R["LEDGER_crosscheck"] = "Merloni & Heinz 2008 z=0: radiative ~1.6e40, kinetic 2.5-10e39 erg/s/Mpc^3 (compare z0 rows; our kinetic uses the mass-weighted mean efficiency, while theirs rises at late times for massive holes)."
R["ledger_reading"] = ["Of the accreted rest-mass energy, ~4-16% leaves as radiation and ~0.3-0.5% as jet/kinetic power; the remaining ~84-96% is LOCKED into black-hole mass (siphoned, not recycled).",
    "Kinetic feedback does re-heat gas where cooling would otherwise run away (Fabian 2012: heating/cooling balance in cool cores) - a real local 'fuel cycle' for gas, not a net energy gain.",
    "Second-law caveat: supermassive black holes dominate the entropy budget of the observable universe (Egan & Lineweaver 2010, ApJ 710, 1825); feeding them is strongly entropy-producing - the cycle runs one way overall."]
# rhythm check vs BALANCE-RIPPLE / CLACKER fitted timing
def best(fn, key):
    try:
        d = json.load(open(os.path.join(TR, fn)));
        rows = d["FITS"]["rows"] if "FITS" in d else d["rows"]
        return rows
    except Exception: return None
rng = np.random.default_rng(446300)
fb = ledgers[("BHAR ~ SFRD^1.4", 0.1)]["rad"] + ledgers[("BHAR ~ SFRD^1.4", 0.1)]["kin_FSSS"]; t = TF[m]; y = fb[m]; y = (y - y.mean()) / y.std()
def corr(P_, ph): s = np.sin(2 * np.pi * t / P_ + ph); s = (s - s.mean()) / s.std(); return float(np.mean(s * y))
targets = []
dgj = os.path.join(TR, "dark_gears.json")
if os.path.exists(dgj):
    for r in json.load(open(dgj))["FITS"]["rows"]:
        if r["key"] == "osc_rho": targets.append(("BALANCE-RIPPLE osc_rho (DARK-GEARS refit)", r["params"][4], r["params"][5]))
ldj = json.load(open(os.path.join(TR, "light_driven_de.json")))["FITS_DESI_DR2_BAO+PantheonPlus+compressedCMB"]["rows"]
for r in ldj:
    if r["model"].startswith("BALANCE-RIPPLE energy-trading"): targets.append(("BALANCE-RIPPLE osc_rho (LDDE fit)", r["params"]["period_Gyr"], r["params"]["x"][4]))
ckj = os.path.join(TR, "clacker_cosmo.json")
if os.path.exists(ckj):
    for r in json.load(open(ckj))["rows"]:
        if "params" in r: targets.append((r["model"], r["params"][4], r["params"][5]))
null = np.array([abs(corr(rng.uniform(2, 25), rng.uniform(0, 2 * np.pi))) for _ in range(5000)])
R["RHYTHM_CHECK"] = dict(series="radiative + kinetic feedback power, BHAR ~ SFRD^1.4, eps 0.1, z <= 6", rows=[dict(target=a, P_Gyr=b, phi=c_, abs_corr=abs(corr(b, c_)), p_random_phase_period=float((1 + np.sum(null >= abs(corr(b, c_)))) / (1 + len(null)))) for a, b, c_ in targets],
    null="|corr| for random P in [2, 25] Gyr and random phase (the BALANCE-RIPPLE prior box)", reading="The feedback history is a single broad hump (peak z ~ 2); any long-period sinusoid can correlate with it, so only the random-phase/period null is meaningful.")
R["look_elsewhere"] = dict(trials=len(targets) * 2, note="targets x 2 ledger shapes (shape variants are correlated)")
R["NOTES"] = dict(Penrose_1969="Penrose, Riv. Nuovo Cimento 1, 252 (1969): energy can be extracted from a rotating (Kerr) black hole's ergosphere - a real gravitational 'siphon back'; the extractable rotational energy is bounded (up to ~29% of the mass for a maximally spinning hole, FROM MEMORY) and spins the hole down.",
    Fabian_2012="AGN feedback in cool cores: jet-blown bubbles + sound waves/weak shocks; energy flow roughly continuous; heating offsets radiative cooling and cuts cooling/star formation by an order of magnitude (ARA&A 50, 455).",
    Perseus_2003="Fabian et al. 2003 MNRAS 344, L43: ripples ~11 kpc apart, sound speed ~1170 km/s (5 keV) -> period ~9.6e6 yr; sound-wave/weak-shock work balances cooling within ~50 kpc.",
    citation_correction="The Chandra Chronicle states the note is ~57 octaves below the B-flat ABOVE middle C (they quote 475 Hz); the press release's 'B flat, 57 octaves lower than middle-C' is a loose phrasing. 2^57 / (9.6e6 yr) = %.1f Hz, i.e. ~B-flat 4 (466.16 Hz in A440 equal temperament) +%.0f cents." % (2**57 / (9.6e6 * 3.15576e7), 1200 * np.log2(2**57 / (9.6e6 * 3.15576e7) / 466.1638)))
json.dump(R, open(os.path.join(TR, "fuel_cycle.json"), "w"), indent=1, default=float)
# ---- Perseus note in the PUBLIC universal song ----
f0 = 1 / (9.6e6 * 3.15576e7); k = 57; fa = f0 * 2**k
prov = dict(note="PERSEUS black-hole sound wave (B-flat)", source="Fabian et al. 2003, MNRAS 344, L43 (doi:10.1046/j.1365-8711.2003.06902.x): period ~9.6e6 yr from ~11 kpc ripple spacing at ~1170 km/s; Chandra press release 03-284 (2003-09-09) and Chandra Chronicle (2003-09-16)",
            exact_value=9.6e6, exact_unit="yr (period)", derived_Hz=f0, derivation="f = 1/period, 1 yr = 3.15576e7 s (Julian)", octave_k=k, transposition="UP 57 octaves (x 2^57)", audible_Hz=fa,
            nearest_equal_tempered="B-flat 4 = 466.16 Hz (A4 = 440 Hz)", cents_from_Bb4=float(1200 * np.log2(fa / 466.1638)), uncertainty="'about' 11 kpc and 'about' 1170 km/s in the source -> the period is approximate; the pitch is good to roughly a semitone at best", credit="note added at the project request (FUEL-CYCLE)")
json.dump(prov, open(os.path.join(P, "PERSEUS-NOTE-PROVENANCE-.json"), "w"), indent=1)
import csv
with open(os.path.join(P, "NOTE-POOL-ADD-PERSEUS-.csv"), "w", newline="") as fh:
    w = csv.writer(fh); w.writerow("section,name,scale,source,exact_value,exact_unit,derived_Hz,derivation,octave_k,audible_Hz,parity,sign,notes".split(","))
    w.writerow(["BLACK-HOLE", "Perseus cluster sound wave (B-flat)", "cluster/SMBH feedback", prov["source"], 9.6e6, "yr", f0, prov["derivation"], k, fa, "n/a", "+", "transposed UP 57 octaves; ~B-flat 4; approximate (source says 'about')"])
sr = 44100; tt = np.arange(int(sr * 4.0)) / sr; env = np.minimum(1, tt / 0.05) * np.minimum(1, (4.0 - tt) / 0.5); sig = 0.3 * env * np.sin(2 * np.pi * fa * tt)
with wave.open(os.path.join(P, "PUBLIC-PERSEUS-NOTE-.wav"), "w") as wv:
    wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(sr); wv.writeframes((sig * 32767).astype(np.int16).tobytes())
print(json.dumps(R["LEDGER"][1], default=float)); print(R["RHYTHM_CHECK"]["rows"]); print(prov["audible_Hz"], prov["cents_from_Bb4"])
