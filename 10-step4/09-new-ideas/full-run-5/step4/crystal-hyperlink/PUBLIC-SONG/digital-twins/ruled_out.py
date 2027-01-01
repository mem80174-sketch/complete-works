#!/usr/bin/env python3
"""RULED-OUT table + SURPRISE-COMBO list (). Reads module JSONs; sourced numbers only. Writes ../RULED-OUT-.md and twin-results/ruled_out.json."""
import json, os, numpy as np
from scipy.stats import chi2 as chi2d, norm
HERE = os.path.dirname(os.path.abspath(__file__)); TR = os.path.join(HERE, "twin-results"); P = os.path.normpath(os.path.join(HERE, ".."))
J = lambda f: json.load(open(os.path.join(TR, f)))
dg = J("dark_gears.json"); lp = J("ldde_profiles.json"); fo = J("foam_reverse.json")["GRB090510_ENERGY_DEPENDENT_TIMING"]; wr = J("wave_ride_pump.json"); wr1 = J("wave_ride_pump_f100.json")
cm = J("cosmic_magnetism.json"); cc = J("ccc_tree_rings.json"); le = J("look_elsewhere.json"); hb = J("hybrid-salt-unsealed.json") if os.path.exists(os.path.join(TR, "hybrid-salt-unsealed.json")) else None
for _f, _k in [("pump-echo-salt-unsealed.json", "H9"), ("gw-patch-salt-unsealed.json", "H11"), ("shadow-graviton-salt-unsealed.json", "H12"), ("graviton-trap-salt-unsealed.json", "H13"), ("mini-inflate-salt-unsealed.json", "H14"), ("mirror-light-salt-unsealed.json", "H15"), ("dent-seesaw-hybrid-salt-unsealed.json", "H16"), ("lattice-check-salt-unsealed.json", "H17"), ("limb-lock-salt-unsealed.json", "H18"), ("moon-song-salt-unsealed.json", "H19"), ("moon-song-salt-unsealed.json", "H20"), ("bounce-steady-salt-unsealed.json", "H21"), ("bounce-steady-salt-unsealed.json", "H22")]:
    if os.path.exists(os.path.join(TR, _f)):
        _u = J(_f)[_k]; hb = hb or {}
        hb[_k] = dict(n=_u.get("injected", 0) + _u.get("nulls", 0), n_injected=_u["injected"], recovered=_u["recovered"], recovery_rate=(_u["recovered"] / _u["injected"]) if _u["injected"] else None, false_positives=_u.get("false_flags", 0), missed_amps=[])
if os.path.exists(os.path.join(TR, "clacker-salt-unsealed.json")):
    cku = J("clacker-salt-unsealed.json"); hb = hb or {}; hb.update({k: v for k, v in cku.items if k.startswith("H")}); hb["clacker_key_sha256"] = cku["key_sha256"]
NT = le["total_trials_excluding_ALP"]
rows_fit = {r["key"]: r for r in dg["FITS"]["rows"]}
# conversion of dimensionless drag A -> A_ds [b/GeV]: A = A_ds * rho_DE0 * c / H0, rho_crit0 = 1.05375e-5 h^2 GeV cm^-3 (standard value, FROM MEMORY)
xd = rows_fit["ds"]["params"]; h = xd[1]; Ode = 1 - xd[0] - 0.0000  # radiation negligible here
per_bGeV = 1e-24 * (1.05375e-5 * h**2 * Ode) * 2.998e10 / (h * 3.2408e-18)
def iv(x): return "[%s, %s]" % (("%.3g" % x[0]), ("%.3g" % x[1])) if x else "none on grid"
xi95 = dg["PROFILES"]["qvac_xi_95"][0]; A95 = dg["PROFILES"]["ds_A_95_at_w_m0p9"][0]
T = []
def row(module, param, ours, cl, data, published, verdict, flag=""):
    T.append(dict(module=module, parameter=param, our_limit=ours, CL=cl, data=data, best_published=published, comparison=verdict, flag=flag))
DATA_DG = "DESI DR2 BAO + Pantheon+ + compressed Planck CMB + S8 (DES Y6, KiDS-Legacy, HSC Y3) + BOSS/eBOSS fsigma8"
row("DARK-GEARS energy transfer (Q = xi H rho_DE)", "xi (xi>0: DE->DM)", "95% interval " + iv(xi95) + " (grid step 0.02)", "95% (dchi2 3.84, profile)", DATA_DG,
    "Li et al. 2025 (arXiv:2503.23225, PRD): CMB+DESI DR2+Pantheon+ xi = -0.116 +0.060 -0.050 (68%); CMB+DESI DR2 xi > -0.254 (95%)",
    "Ours is narrower and excludes their best fit, but only because we add S8/fsigma8 growth data with the primordial amplitude FIXED and a compressed CMB; not a like-for-like or robust limit.",
    "APPARENTLY TIGHTER - approximation-driven, NOT claimed")
row("DARK-GEARS momentum transfer (dark scattering)", "A (dimensionless drag) at w = -0.9", "95%% upper ~%s (grid 0, 0.5, 1, ...) = ~%.0f b/GeV" % (A95[1] if A95 else "?", (A95[1] if A95 else 0) / per_bGeV), "95% (profile, w fixed -0.9)", DATA_DG,
    "Carrilho et al. 2024 MNRAS (stae1663): KiDS-1000 alone |A_ds| < ~20 b/GeV (68%); KiDS-1000+CMB+BAO A_ds = 10.6 +4.5 -7.3 b/GeV (68%); BOSS DR12 + DES Y3 full shape (arXiv:2502.03390): A_ds = -0.2 +4.6 -5.9 b/GeV (68%, w free)",
    "Comparable order to published; not tighter (ours fixes w, uses linear growth only, and converts A with a from-memory rho_crit).", "")
names = dict(SFR_rate_A_lag4=("LIGHT-DRIVEN-DE (SFR-rate kernel, lag 4 Gyr)", "A (DE fraction tracking SFR)"), DOWNHILL_ent_rate_A_lag3=("DOWNHILL (entropy-rate kernel, lag 3 Gyr)", "A"),
             BALANCE_RIPPLE_osc_rho_A_P10=("BALANCE-RIPPLE (rho_DE(t) oscillation, P 10 Gyr)", "A (fractional oscillation)"), REACTION_oneminusB_tau0p72=("REACTION (tau 0.72 Gyr)", "B (base fraction; reaction share 1-B)"), REACTION_oneminusB_tau8=("REACTION (tau 8 Gyr)", "B (base fraction; reaction share 1-B)"))
for k, (m, par) in names.items:
    r = lp[k]; ivl = r["interval95"]; excl0 = bool(ivl and k.startswith(("SFR", "DOWNHILL", "BALANCE")) and ivl[0] > 0)
    row(m, par, "95% interval " + iv(ivl) + ("; grid edge open" if any(r["edge_open"]) else ""), "95% (dchi2 3.84, profile; local)", "DESI DR2 BAO + Pantheon+ + compressed CMB",
        "No published limit for this project-specific kernel (context: DESI DR2 w0wa preference, DESI 2025)",
        ("Interval EXCLUDES zero locally (the same ~2.5-3 sigma low-z pull that drives the DESI w0wa preference), but dBIC is positive (disfavoured) and the shifted/shuffled-history null gives p 0.22 - not a hit after look-elsewhere. " if excl0 else "") + "New parametrisation, so the limit is new by construction; not physically tighter than w(z) constraints.",
        "LOCAL PREFERENCE, not a hit" if excl0 else "NEW (parametrisation only)")
row("CCC tree-rings (low-variance rings)", "rings with annulus z < -3", "0 rings (sims mean 0.43); deepest z = -2.65; p_global 0.987; sensitive to an annulus with sigma x 0.5 (70% recovery), blind at sigma x >= 0.7", "max-statistic over centres x radii, 300 Gaussian skies", "Planck SMICA-noSZ (nside 128, |b| > 30)",
    "Moss, Scott & Zibin 2011 JCAP 04, 033 and Wehus & Eriksen 2011 ApJL 733, L29 (WMAP7, 1000 LCDM sims): consistent with Gaussian LCDM", "Agrees with the published nulls on newer (Planck) data; sensitivity not quantified like-for-like, so not claimed tighter.", "")
row("FOAM-REVERSE (GRB 090510 band lags)", "E_QG,1 (linear LIV)", "> %.2e GeV = %.3f E_Planck" % (fo["E_QG1_lower_95_GeV"], fo["in_Planck_units"]), "95%", "Fermi GBM NaI n6/n7/n9 + BGO b1 + LLE",
    "Abdo et al. 2009 Nature 462, 331: > 1.2 E_Planck (99%); Vasileiou et al. 2013 PRD 87, 122001: > 7.6 E_Planck (95%, no intrinsic dispersion), ~2 E_Planck robust", "~%d-%d x weaker (no LAT > 1 GeV photons; intrinsic lags)." % (round(1.2 / fo["in_Planck_units"]), round(7.6 / fo["in_Planck_units"])), "")
w = wr["WAVE_RIDE_GRB090510_PERIODICITY"]; w1 = wr1["WAVE_RIDE_GRB090510_PERIODICITY"]
row("WAVE-RIDE (GW-band periodic timing modulation)", "sinusoidal rate-modulation fraction m, 50-500 Hz", "no detection: p_global %.3f (50-500 Hz), %.3f (100-500 Hz), x2 bands -> > 0.08; detection power 1.0 at m = 0.1, 0.1 at m = 0.05 (137 Hz injections)" % (w["p_global"], w1["p_global"]), "max-statistic vs envelope-preserving Poisson nulls (200)", "GRB 090510 GBM NaI TTE, 0-1.2 s",
    "No published counterpart located (search not exhaustive). Expected GR effect from the allowed GW background ~1e-26 s (LVK O3 Omega_GW < 5.8e-9)", "Sensitivity-type statement, not a formal upper limit; physics reach nil because the predicted signal is ~23 orders below 1 ms.", "")
pm = cm["PHASE_MATCH_BALANCE_RIPPLE"]
row("NUCLEAR-HAND x BALANCE-RIPPLE (alpha-dot coupling kappa)", "kappa = (alpha-dot/alpha) / (d ln rho_DE/dt)", "|kappa| < 5.8e-8 (osc_rho), 3.3e-8 (osc_w), 2.3e-8 (w0wa)", "2 sigma", "Filzinger et al. 2023 alpha-dot/alpha = 1.8(2.5)e-19/yr + this run's DE fits",
    "No published kappa limit (derived from published alpha-dot); Th-229 one-year repeat would be ~700x weaker than Filzinger 2023", "New parametrisation of existing data, not new data.", "NEW (parametrisation only)")
for m, why, pub in (("INFLATION-PUMP / RECYCLE / BOUNCE magnetogenesis", "no own data fit (summary tests only)", "Planck 2015 XIX: B_1Mpc < 4.4 nG (non-helical), < 5.6 nG (helical); Kobayashi & Afshordi 2014: < 1e-30 G (Schwinger, f^2F^2)"),
                    ("MAG-WEB", "budget comparison, no fit", "Neronov & Vovk 2010: void B > 3e-16 G; Carretti 2023 filaments 39-84 nG"),
                    ("JET-MAGNET", "catalogs PENDING", "Hutsemekers alignments; Taylor & Jagannathan 2016 (DISPUTED)"),
                    ("JITTER grid / TIME-CRYSTAL / bench twins", "twin or ANALOG only, no data", "Holometer (Richardson et al. 2021 PRL 126, 241301) for bent-arm rotational noise"),
                    ("GW speed (WAVE-RIDE part 3)", "literature only", "Abbott et al. 2017 ApJL 848, L13: -3e-15 < dv/c < 7e-16")):
    row(m, "-", "no limit derived (" + why + ")", "-", "-", pub, "Not compared (no own limit).", "")
# hybrids
for k in ("reaction_ds", "ent_rate_ds", "osc_rho_ds", "qvac_ds"):
    r = rows_fit[k]; row(r["model"], "drag A (best fit)", "best A = %.3g; dchi2 vs LCDM %.2f, dBIC %+.2f" % (r["params"][-1], r["dchi2_vs_LCDM"], r["dBIC_vs_LCDM"]), "best fit (no profile)", DATA_DG, "No published hybrid counterpart", "No hit; limit not profiled for hybrids (PENDING).", "")
# CLACKER / FUEL-CYCLE / HILL-RESET
ck = J("clacker_cosmo.json") if os.path.exists(os.path.join(TR, "clacker_cosmo.json")) else None
if ck:
    for r in ck["rows"][2:]:
        row(r["model"], "A, P, phi, lag", "best dchi2 vs LCDM %.2f, dBIC %+.2f" % (r["dchi2_vs_LCDM"], r["dBIC_vs_LCDM"]), "best fit on P x lag grid", DATA_DG, "No published counterpart", "No hit (BIC); anti minus in-phase dchi2 = %.2f." % ck["anti_vs_in_dchi2"], "")
fc = J("fuel_cycle.json"); rr = fc["RHYTHM_CHECK"]["rows"]
row("FUEL-CYCLE rhythm (BH feedback history vs BALANCE-RIPPLE/CLACKER timing)", "|corr| with fitted sinusoid", "; ".join("%s: |r| %.2f, p %.2f" % (x["target"], x["abs_corr"], x["p_random_phase_period"]) for x in rr), "random-phase/period null (5000)", "Madau & Dickinson psi(z), BHAR ~ SFRD^1.4, Marconi 2004 rho_BH, Merloni & Heinz 2008 eps_kin", "No published counterpart", "No rhythm link.", "")
hr = J("hill_reset.json")
row("HILL-RESET cyclic/bounce variants", "r, n_s", "scored, not fitted (see hill_reset.json)", "BK18 r < 0.036 (95%); Planck n_s", "literature summaries", "BICEP/Keck 2021 PRL 127, 151301; LiteBIRD PTEP 2023 delta r < 0.001", "Ekpyrotic/cyclic variants pass r (negligible r); a LiteBIRD detection above ~0.002 would rule them out.", "")
def _J(f): return J(f) if os.path.exists(os.path.join(TR, f)) else None
pe = _J("pump_echo.json")
if pe:
    fr = pe["fits"]["30f_fs{hd}_ceffyl"]
    for n in ["ECHO_BPL", "ECHO_LOGNORMAL", "ECHO_BLUE_INFLATION", "HYB_PL13/3+LOGNORMAL"]:
        r = fr[n]; row("PUMP-ECHO " + n, "spectral params %s" % [round(x, 3) for x in r["params"]], "dBIC vs free-gamma SMBHB %+.2f; dNeff %s" % (r["dBIC_vs_SMBHB_free_gamma"], ("%.2g" % r["dNeff"]) if r["dNeff"] is not None else "-"), "BIC; dNeff<0.3 adopted", "NANOGrav 15-yr HD free spectrum (KDE, Zenodo 8060824)", "Afzal et al. 2023 ApJL 951 L11 (+erratum 2024 ApJL 971 L27): cosmological spectra fit, Bayes factors 10-100 model-dependent, not evidence", "No preference over the free-slope SMBHB power law." if r["dBIC_vs_SMBHB_free_gamma"] > 0 else "Local BIC preference only; see twins/look-elsewhere.", "")
gp = _J("gw_patch.json")
if gp:
    row("GW-PATCH (anisotropy x LSS)", "Pearson r with 2MRS / CMB dipole", "min p %.2f over %d tests; Sidak %.2f" % (gp["p_min"], gp["n_trials"], gp["sidak_global"]), "random-rotation null (2000)", "NANOGrav 15-yr radiometer maps (digitized)", "Agazie et al. 2023 ApJL 956 L3: C1/C0 < 27% (95%)", "No hot/cold-spot link to structure.", "")
sg = _J("shadow_graviton.json")
if sg:
    row("SHADOW-GRAVITON (bigravity oscillation)", "B = y*^2 tan^2(theta), Phi", "B unconstrained at 95% (profile reaches 1); 19-37% of the (B, Phi) grid excluded", "dchi2 5.99 (grid)", "GW170817 H0 70.0 +12/-8; GWTC-3 dark sirens 67 +12/-13", "Max, Platscher & Smirnov 2017 PRL 119 111101 (own limits)", "No constraint beyond published; no hit.", "")
gt = _J("graviton_trap.json")
if gt:
    row("GRAVITON-TRAP / SPLIT-TIMING", "routes 1-3; remote shift", "demo twins only", "-", "none (design)", "Tobar et al. 2024; Bose et al. 2017; Moore & Geraci 2021; Donadi et al. 2021; Helou et al. 2017", "Design/forecast only; standard QM predicts no remote effect.", "")
mi = _J("mini_inflate.json")
if mi:
    row("MINI-INFLATE (ring BEC, ANALOG)", "quanta after snap-back", "twin", "-", "none (analog)", "Eckel et al. 2018 PRX 8 021021; Viermann et al. 2022 Nature", "ANALOG: split at turnaround changes local pair counts only.", "")
ml = _J("mirror_light.json")
if ml:
    row("MIRROR-LIGHT (hidden/mirror photon, LSW twin)", "kinetic mixing chi (meV masses)", "no new data; twin floor %.3g vs ALPS I Fig.5 digitised floor 2.91e-7" % ml["lsw_twin"]["calibration"]["twin_chi_at_optimal_mass"], "95%", "ALPS I Table 1 probability limits (published)", "ALPS II 2025/26: |eps| < 2.0e-7 (arXiv:2512.14110)", "No new limit; design/calibration only. Standard DM does not couple to photons.", "")
    row("MIRROR matter n->n' (cited)", "regeneration transmission", "not re-analysed", "95%", "Broussard et al. 2022", "transmission < 2.5e-8 (PRL 128 212503)", "Published limit quoted; no new analysis.", "")
    g = ml["mirror_stars"]["gaia_feasibility"]
    row("MIRROR-STARS (Gaia feasibility)", "faint-blue sources within 100 pc", "%d in box, %d after quality cuts, of %d stars; X-ray cross-match: see MIRROR-STARS X-ray row" % (g["n_faint_blue"], g["n_after_quality_cuts"], g["n_100pc"]), "-", "Gaia DR3 (live ADQL query)", "Curtin & Setford 2020 JHEP 03 041 (forecast)", "Feasibility only; candidates expected to be ordinary faint WDs/artefacts.", "")

hs = _J("hidden_suite.json"); lc = _J("lattice_check.json"); ll = _J("limb_lock.json"); ms = _J("moon_song.json"); bs = _J("bounce_steady.json"); xr = _J("mirror_stars_xray.json"); ss = _J("shadow_selfaccel.json")
if hs:
    xm = hs["x_max"]; k12 = [c for c in xm if c.startswith("N=12 massless gauge only")][0]; k8 = [c for c in xm if c.startswith("N=8 massless gauge only")][0]; kA = "ACT DR6 P-ACT-LB"; kP = "Planck 2018 TT,TE,EE+lowE (PDG)"; kB = "BBN only (Yp + D/H), PDG 2025"
    row("HIDDEN-COUNT (N hidden massless gauge bosons, T'/T)", "max T'/T (95%, truncated at dNeff>=0)", "N=12: %.2f (Planck 2018) / %.2f (ACT DR6) / %.2f (BBN); N=8: %.2f / %.2f / %.2f; at T'/T = 1 no hidden gauge boson fits (dNeff 1.14 each); untruncated one-sided ACT bound: x < %.2f (N=12)" % (xm[k12][kP], xm[k12][kA], xm[k12][kB], xm[k8][kP], xm[k8][kA], xm[k8][kB], hs["x_max_untruncated"][k12][kA]), "95%", "Planck 2018, ACT DR6 P-ACT-LB, PDG 2025 BBN (Yp, D/H)",
        "Berezhiani, Comelli & Villante 2001 (full mirror: x < 0.64 for dN<1; REPRODUCED %.3f as calibration)" % hs["BCV_check"]["x_for_dN1"], "Own calculation with published Neff numbers; the calibration check reproduces the 2001 number.", "OUR DERIVATION (not new data)")
    wr_ = hs["wheel_ratio"]; row("WHEEL-RATIO / RECIPROCAL-VIEW (mirror-baryon dark matter)", "Omega_c/Omega_b; mirror fraction", "Planck 2018: %.2f +- %.2f; mirror fraction %.3f +- %.3f (project 85/15 is %.1f sigma away; 75/25 variant far away); eta'/eta of %.0f-%.0f needed at the BBN/CMB T'/T ceiling (0.40-0.46) for 5.4:1" % (wr_["Omega_c_over_Omega_b"], wr_["sigma"], wr_["mirror_fraction_of_matter_baryon_plus_cdm"], wr_["sigma_f"], wr_["rows"][1]["sigma_from_planck_ratio"], wr_["rows"][0]["etaratio_needed_at_xmax"][kP], wr_["rows"][0]["etaratio_needed_at_xmax"][kA]), "propagated 1 sigma; no covariance", "Planck 2018 Omega_c h^2 = 0.1200(12), Omega_b h^2 = 0.02237(15)", "Berezhiani et al. asymmetric mirror models (secondary slides: x < 0.2-0.5, Omega_b'/Omega_b 1-5)", "A 3:1 or 85/15 split is inconsistent with Planck (dark energy not part of the split); 5.4:1 needs a strongly asymmetric baryon number in the mirror sector.", "")
    gp_ = hs["ghost_pass"]; row("GHOST-PASS (mirror plasma / dissipative DM vs clusters and LZ)", "sigma_T/m (Rutherford plasma, lnL = 20)", "ionised mirror plasma gives %.3g cm^2/g at 3000 km/s (%.0fx the Harvey 2015 0.47 cm^2/g bound); neutral mirror atoms not computed; LZ covers only m >= 9 GeV (point 2.2e-48 cm^2 at 40 GeV)" % (gp_["rutherford_sigmaT_over_m_cm2_per_g"]["3000"], gp_["ratio_to_bound_at_3000kms"]), "90-95% quoted bounds", "Bullet Cluster (Randall 2008; Harvey 2015), LZ PRL 135 011802", "Clowe 2006; Randall 2008 (< 1.25 cm^2/g); Harvey 2015 (< 0.47); LZ 2025", "Free ionised mirror plasma without screening would be excluded by clusters; neutral/screened mirror atoms are not excluded by this crude estimate.", "OUR ESTIMATE (crude)")
if lc:
    row("LATTICE-CHECK (cubic spacetime lattice; simulation-hypothesis test)", "b (lattice spacing) and aligned fraction f", "b < %.2e fm (from E_max = 166 EeV, E_cut = pi hbar c / b, FM); cubic-alignment statistic T = %.2f, p = %.2f; 95%% UL on events in 20-deg cones f < %.2f" % (lc["b_bound_fm"], lc["T_obs"], lc["p_value_obs"], lc["f_UL95"] if lc["f_UL95"] else float("nan")), "95%", "Pierre Auger open data: 109 highest-energy events (E 46-166 EeV); analytic exposure", "Beane, Davoudi & Savage 2012 (arXiv 1210.1847): b <~ 1e-12 fm-order (FM)", "Consistent with isotropy; own statistic, not a published limit; exposure analytic.", "")
if ll:
    row("LIMB-LOCK (two-satellite limb beam)", "fractional change of GR limb deflection; Yukawa alpha", "GR deflection 2.78e-9 rad at the surface (brief had 1.4e-9: corrected, factor 2); gravity beats refraction above ~96-127 km (exp. atmosphere), 110 km from COSMIC-2 fitted H = %.1f km; twin MDC5 = %.1e (PAPER) to %.1e (WORST) of the GR signal vs Cassini 2.3e-5; COSMIC-2 first look: noise/GR = %.0f" % (ll["atmosphere"]["COSMIC2_fit_H_km_25_45km"], ll["twin"]["MDC5_fraction"]["PAPER"], ll["twin"]["MDC5_fraction"]["WORST"], ll["cosmic2"]["window_60_80"]["ratio_noise_over_GR"]), "5 sigma (twin), idealised", "COSMIC-2 atmPrf day 2026/300 (112 profiles, first 40 MB) + twin (GRACE-FO LRI noise)", "Cassini: gamma-1 = (2.1 +- 2.3)e-5 (Bertotti 2003); Hofmann & Muller 2018 gamma-1 = (-1.2 +- 1.2)e-4 (LLR)", "Idealised twin only (no orbit-determination error, no atmosphere); real GNSS-RO sample is ~3000x too noisy: not usable for gravity.", "OUR FORECAST (not a bound)")
if bs:
    row("BOUNCE-BACK-GRAVITY (LLR EP / Yukawa / galactic-DM acceleration) + atom interferometers", "Delta(mg/mi)_EM", "twin with sigma_eff = 15 cm per normal point (one free parameter) gives %.2e vs published 5e-14 (stats-only 2 cm would give %.1e); no new data" % (bs["calibration"]["sigma_Delta"], bs["calibration"]["stats_only_2cm"]), "1 sigma", "none (twin); published LLR: Hofmann & Muller 2018; Hannover 2020 update", "Delta(mg/mi) = (-3 +- 5)e-14 (HM2018); (-2.1 +- 2.4)e-14 (2020); eta = (-0.2 +- 1.1)e-4; Gdot/G = (7.1 +- 7.6)e-14/yr; MICROSCOPE eta = (-1.5 +- 2.3 +- 1.5)e-15; LLR galactic-DM delta a = (2.3 +- 4.1)e-17 m/s^2", "Quoted bounds only; our twin reproduces the order of magnitude after one calibration parameter. MAGIS/AION curves PENDING.", "QUOTED + calibration")
    row("STEADY-STREAM (GRACE-FO LRI narrow lines) + LISA continuous-link forecast", "5-sigma narrow-line amplitude, 1 day", "twin: %.1e m (1 nm/rtHz) to %.1e m (80 nm/rtHz); LISA 15 pm/rtHz, 1 yr: %.1e m (forecast); REAL GRACE-FO L1B NOT REACHED (login-gated)" % (bs["steady_stream"]["line_MDC5_1day_m"]["PAPER"], bs["steady_stream"]["line_MDC5_1day_m"]["WORST"], bs["steady_stream"]["LISA"]["MDC5_line_displacement_m"]), "5 sigma", "none (twin)", "Abich et al. 2019: LRI 1 nm/rtHz above 100 mHz, 80 nm/rtHz requirement", "No real-data result; instrument-noise forecast only.", "FORECAST")
if ms:
    a12 = ms["apollo12"]; row("MOON-SONG (Apollo 12 LM impact + deep-moonquake periodicity)", "coda duration; non-tidal periods", "impact coda %.0f s above 2x pre-impact noise (30 s windows; clipping: %d samples in the impact hour); %d deep-moonquake-type events 1971-77: peaks at 13.6, 27.5, 14.8, 29.6 d (tidal: explained) and 203 d (near the literature 206 d, FM); spectral-line detector false-flags 3/8 -> no line claims" % (a12["coda_above_2x_noise_s"], a12["n_clipped_samples_impact_hour"], ms["periodicity"]["n_A_events_1971_1977"]), "block-shuffle 99%", "Apollo 12 PSE MHZ (IRIS mirror) + Nakamura-type event catalog", "Lognonne et al. 2003 (impact table)", "Confirms known tidal modulation; nothing unexplained claimed.", "")
if xr:
    row("MIRROR-STARS X-ray cross-match (57 faint-blue Gaia DR3 candidates)", "X-ray detections within 30 arcsec", "eRASS1: %d matches (control %.2f/set; %d of 57 inside the eRASS1 footprint test); ROSAT 2RXS: %d matches (control %.2f/set)" % (xr["eRASS1"]["n_matched"], xr["eRASS1"]["control_mean"], xr["eRASS1"]["n_in_footprint_1deg_test"], xr["2RXS"]["n_matched"], xr["2RXS"]["control_mean"]), "counts", "eROSITA-DE DR1 (HEASARC erass1main), ROSAT 2RXS (rass2rxs)", "Merloni et al. 2024; Boller et al. 2016", "No X-ray counterparts; mundane faint white-dwarf / M-dwarf candidates are X-ray faint: no mirror-star claim.", "")

_pe = json.load(open(os.path.join(TR, "pta_epta_fit.json"))) if os.path.exists(os.path.join(TR, "pta_epta_fit.json")) else None
_pp = json.load(open(os.path.join(TR, "pta_ppta_ipta_fit.json"))) if os.path.exists(os.path.join(TR, "pta_ppta_ipta_fit.json")) else None
if _pe and _pp:
    f = lambda d: "%.2f(+%.2f/-%.2f)" % (d["median"], d["plus90"] if "plus90" in d else d["plus"], d["minus90"] if "minus90" in d else d["minus"])
    row("PTA free-spectrum power-law fits: EPTA DR2 (real chains)", "log10 A, gamma (HD free spectrum, independent-bin KDE)", "DR2full: log10A %s, gamma %s; DR2new: log10A %s, gamma %s; fixed 13/3: DR2full %s, DR2new %s (90%%)" % (f(_pe["DR2full"]["free_spectrum_fit"]["logA"]), f(_pe["DR2full"]["free_spectrum_fit"]["gamma"]), f(_pe["DR2new"]["free_spectrum_fit"]["logA"]), f(_pe["DR2new"]["free_spectrum_fit"]["gamma"]), f(_pe["DR2full"]["free_spectrum_fit"]["logA_fixed13_3"]), f(_pe["DR2new"]["free_spectrum_fit"]["logA_fixed13_3"])), "90%", "EPTA DR2 hd_fs chains (Zenodo 8091568, CC-BY 4.0)", "Antoniadis et al. 2023 A&A 678 A50 Table 2: DR2full -14.54(+0.28/-0.41), 4.19(+0.73/-0.63); DR2new -13.94(+0.23/-0.48), 2.71(+1.18/-0.71); 13/3: -14.61(+0.11/-0.12)", "CALIBRATED: all medians inside the published 90% intervals (DR2new fixed-13/3 amplitude is at the interval edge). Background amplitude, not a hidden-force coupling.", "")
    _ip = _pp["IPTA_DR2_CP"]; _pa = _pp["PPTA_DR3_CURN"]
    row("PTA free-spectrum power-law fits: IPTA DR2 (real chain)", "log10 A, gamma (CP free spectrum, 30 bins)", "log10A %s, gamma %s; fixed 13/3: %s (95%%)" % (f(_ip["nb30"]["logA"]), f(_ip["nb30"]["gamma"]), f(_ip["nb30"]["logA_fixed13_3"])), "95%", "IPTA DR2 free_spec_CP chain (Zenodo 5787557, CC-BY 4.0)", "Antoniadis et al. 2022 MNRAS 510 4873: A = 3.8 +6.3/-2.5 e-15 (log10 -14.42 +0.42/-0.47), alpha = -0.5 +-0.5 (95%); alpha=-2/3: 2.8 +1.2/-0.8 e-15", "Consistent (A and gamma inside the published 95% intervals; the fixed-13/3 median sits at the published upper edge). Fits with fewer bins (5, 10) drift upward in A.", "")
    row("PTA free-spectrum power-law fits: PPTA DR3 (real chain)", "log10 A, gamma (CURN free spectrum)", "30 bins: log10A %s, gamma %s; fixed 13/3: %s; 60 bins: log10A %s, gamma %s (68%%)" % (f(_pa["nb30"]["logA"]), f(_pa["nb30"]["gamma"]), f(_pa["nb30"]["logA_fixed13_3"]), f(_pa["nb60"]["logA"]), f(_pa["nb60"]["gamma"])), "68%", "PPTA-DR3 GitHub chain commonNoise_freespec_nocorr_DE440", "Reardon et al. 2023 ApJL 951 L6: A = 3.1 +1.3/-0.9 e-15 (log10 -14.51 +-0.15), alpha = -0.45 +-0.20 (gamma 3.9 +-0.4); alpha=-2/3: 2.04 +0.25/-0.22 e-15 (log10 -14.69 +-0.05)", "NOT well calibrated: 30-bin fit is 1.3 sigma (gamma) and 1.5 sigma (fixed-13/3 A) from the published values; the 60-bin fit fails (gamma 2.6). The chain's prior on log10 rho is not documented (assumed flat on [-9,-4]). Treat as UNCALIBRATED.", "UNCALIBRATED")
if ss:
    row("SHADOW-GRAVITON self-acceleration (infinite-branch beta1-beta4 bigravity)", "b = beta4/beta1", "chi2 %.0f vs LCDM %.0f (+%.0f, dBIC +%.0f); allowed b (95%% on grid): %s" % (ss["fits"]["bigrav"]["chi2"], ss["lcdm_chi2"], -ss["fits"]["bigrav"]["dchi2_vs_LCDM"], ss["fits"]["bigrav"]["dBIC_vs_LCDM"], ss["allowed_b_95"]), "dchi2 3.84", "DESI DR2 + Pantheon+ + compressed CMB + S8 + fsigma8", "Koennig et al. 2014 (background model)", "Strongly disfavoured under GR-growth approximation; a background-implementation error is not fully excluded (sanity grid only).", "")
# older modules carried from the ranking record
try:
    old = J("discovery_ranking.json")["rows"]
    late_src = {"light_driven_de.json", "ccc_tree_rings.json", "bounce_check.json", "foam_reverse.json", "cosmic_magnetism.json", "recycle_bounce.json", "wave_ride_pump.json", "time_crystal_analog.json"}
    carried = [dict(module=o["module"], record=o["note"], source=o["source"]) for o in old if o["source"] not in late_src]
except Exception as e: carried = [dict(module="(ranking record unavailable)", record=str(e), source="-")]
# surprise combos
sc = []
fam = dict(reaction_ds=("reaction", "ds"), ent_rate_ds=("ent_rate", "ds"), osc_rho_ds=("osc_rho", "ds"), qvac_ds=("qvac", "ds"))
if ck:
    for r in ck["rows"][2:]:
        key_ = "clack_anti" if "anti" in r["model"] else "clack_in"
        rows_fit[key_] = dict(model=r["model"], chi2=r["chi2"], k=r["k"], key=key_); fam[key_] = ("osc_rho", "qvac")
for hk, parents in fam.items:
    hrow = rows_fit[hk]; best_p = min((rows_fit[p] for p in parents), key=lambda r: r["chi2"] + r["k"] * np.log(dg["FITS"]["N_data"]))
    dchi = best_p["chi2"] - hrow["chi2"]; dk = hrow["k"] - best_p["k"]; dbic = (hrow["chi2"] + hrow["k"] * np.log(dg["FITS"]["N_data"])) - (best_p["chi2"] + best_p["k"] * np.log(dg["FITS"]["N_data"]))
    pl = float(chi2d.sf(max(dchi, 0), max(dk, 1))); pg = float(1 - (1 - pl) ** NT)
    sc.append(dict(hybrid=hrow["model"], best_parent=best_p["model"], dchi2_vs_best_parent=dchi, extra_params=dk, dBIC_vs_best_parent=dbic, p_local=pl, p_global_all_trials=pg, surprise=bool(dbic < 0 and pg < 0.0027)))
R = dict(rows=T, carried_older_modules=carried, surprise_combos=sc, total_trials=NT, hybrid_blind=hb, conversion_A_per_bGeV=per_bGeV)
json.dump(R, open(os.path.join(TR, "ruled_out.json"), "w"), indent=1, default=float)
md = ["# RULED-OUT ()", "", "Credit: the project (module ideas and names), analysis by the optional. Every module and hybrid with **no hit**: the limit we actually reached, the confidence level, the data, and the best published limit (sourced). 'NEW' only marks a new parametrisation; **no row is a new or tighter physical limit** unless stated, and none is.", "",
      "| module | parameter | our limit | CL | data | best published | comparison | flag |", "|---|---|---|---|---|---|---|---|"] + ["| %s |" % " | ".join(str(r[c]).replace("|", "/") for c in ("module", "parameter", "our_limit", "CL", "data", "best_published", "comparison", "flag")) for r in T]
md += ["", "## Open leads (NOT ruled out, NOT evidence)", "", "- BOUNCE low-l cutoff: fixed-amplitude dchi2 10.47, module p_global ~0.001 with an APPROXIMATE low-l likelihood (not Commander); free-amplitude p 0.01; the known low-l deficit cannot uniquely identify a bounce. Across the run's %d trials this is not evidence (Sidak: 1-(1-0.001)^N ~ 1)." % NT,
       "- LIGHT-DRIVEN-DE / DOWNHILL rate kernels: dchi2 ~9.3-9.4 vs LCDM but dBIC +5.3 to +5.5 (disfavoured) and the shifted/shuffled null gives p 0.22 for the SFR-specific link.", "",
       "## Surprise combos (hybrid beats BOTH parts on BIC, with look-elsewhere-corrected significance)", "", "| hybrid | best parent | dchi2 vs parent | extra params | dBIC vs parent | p local | p global (%d trials) | surprise? |" % NT, "|---|---|---|---|---|---|---|---|"]
md += ["| %s | %s | %.2f | %d | %+.2f | %.3g | %.3g | %s |" % (s["hybrid"], s["best_parent"], s["dchi2_vs_best_parent"], s["extra_params"], s["dBIC_vs_best_parent"], s["p_local"], s["p_global_all_trials"], "YES" if s["surprise"] else "no") for s in sc]
md += ["", "**Surprise-combo list: %s.**" % (", ".join(s["hybrid"] for s in sc if s["surprise"]) or "empty - no hybrid beats its parts after the BIC penalty and look-elsewhere correction"), ""]
if hb:
    md += ["## Blind injections inside the hybrids (Big-Dog style; keys sealed in PRIVATE-LAYER, sha256 %s / CLACKER %s)" % (hb.get("key_sha256", "-"), hb.get("clacker_key_sha256", "-")), "", "| hybrid | mocks | injected | recovered | recovery rate | false positives | missed amplitudes |", "|---|---|---|---|---|---|---|"]
    lab = dict(H16="MINI-INFLATE x DENT-SEESAW parametric drive (ring-BEC twin; threshold too strict: low recovery)", H17="LATTICE-CHECK cubic alignment (Auger-exposure twin)", H18="LIMB-LOCK Shapiro-amplitude change (LRI-class twin)", H19="MOON-SONG deep-moonquake count periodicity", H20="MOON-SONG narrow line in Apollo 12 noise (false flags: detector NOT trusted)", H21="BOUNCE-BACK-GRAVITY LLR EP twin", H22="STEADY-STREAM narrow line (LRI-like noise)", H9="PUMP-ECHO peak inside SMBHB power law (NG15 twin)", H11="GW-PATCH LSS pattern in NG15 radiometer map", H12="SHADOW-GRAVITON envelope (forecast sirens)", H13="SPLIT-TIMING remote shift (bench)", H14="MINI-INFLATE anomalous quanta at split (ring BEC)", H15="MIRROR-STARS nugget-like sources in Gaia 100 pc box (selection twin)", H7="CLACKER anti-phase (cosmology mocks)", H8="CLACKER weak drive in damped FPUT chain (analog)", H1="REACTION + DARK-GEARS", H2="BALANCE-RIPPLE + DARK-GEARS", H3="DARK-GEARS energy + momentum", H4="NUCLEAR-HAND + BALANCE-RIPPLE (clock)", H5="BOUNCE + INFLATION-PUMP + MAG-WEB (low-l leg)", H6="WAVE-RIDE + MAG-WEB (periodicity leg)")
    md += ["| %s | %d | %d | %d | %s | %d | %s |" % (lab[k], v["n"], v["n_injected"], v["recovered"], ("%.2f" % v["recovery_rate"]) if v["recovery_rate"] is not None else "-", v["false_positives"], ", ".join("%.3g" % a for a in v["missed_amps"]) or "-") for k, v in hb.items if k.startswith("H")]
md += ["", "## Older modules (limits as recorded in each module; not re-verified this pass)", ""] + ["- **%s**: %s (source: %s)" % (c["module"], c["record"], c["source"]) for c in carried]
md += ["", "Lean (SongProofs/Hybrids.lean) checks only the bookkeeping invariants used here (trial counts never drop when hybrids are added, Bonferroni monotone, nested-hybrid bound, BIC rule, recovery rate <= 1). It proves nothing about the physics."]
open(os.path.join(P, "RULED-OUT-.md"), "w").write("\n".join(md) + "\n"); print(json.dumps(sc, default=float)); print("rows", len(T), "carried", len(carried))
