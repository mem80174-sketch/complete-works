#!/usr/bin/env python3
"""NUCLEAR-HAND + MAG-WEB + JET-MAGNET (). the project what-ifs, LABEL: HYPOTHESIS. Sourced values only; every number below is quoted from the cited
paper (verified this run at abstract/excerpt level) or computed from them / from CODATA constants (scipy.constants), or is a CHOSEN twin parameter (marked).
"""
import numpy as np, json, os
from scipy import constants as sc
HERE = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(446133); R = {}
LD = json.load(open(os.path.join(HERE, "twin-results", "light_driven_de.json")))
# ===================== NUCLEAR-HAND (1): nuclear-vs-atomic clocks =====================
TH = dict(Zhang2024_Nature_633_63="nu(Th-229m)/nu(Sr-87) = 4.707072615078(5); nu_Th = 2,020,407,384,335(2) kHz in CaF2 at 150(1) K; two-week campaign; systematics 'to be explored'",
          Tiedau2024_PRL_132_182501="first laser excitation: 148.3821(5) nm, 2020.409(7) THz, in-crystal lifetime 630(15) s (isomer half-life 1740(50) s in vacuum)",
          Flambaum2006_PRL_97_092502="predicted enhancement of alpha and m_q/Lambda_QCD sensitivity by 5-6 orders of magnitude (i.e. K ~ 1e5)",
          K_current="Beeks et al. 2025 Nat. Commun. 16, 9147: K = 5900(2300); Yamaguchi et al. 2024 Nature 628, 62 (Th3+): K = 4(13)e3. So the enhancement verified today is ~6e3 (not 1e5), still >> atomic clocks (K < 10 per Yamaguchi 2024).")
ratio_frac_unc = 5e-12 / 4.707072615078
ADOT = dict(value=1.8e-19, sigma=2.5e-19, src="Filzinger et al. 2023 PRL 130, 253001 (PTB Yb+ E3/E2, ~235 days over 26 months + earlier data): (1/alpha) d alpha/dt = 1.8(2.5)e-19 /yr; ratio drift -1.2(1.8)e-18 /yr; sinusoidal ratio modulations < 2e-17 (95%) for frequencies > 1/T, T ~ 2 yr; d_e limits for m ~ 1e-24 - 1e-17 eV")
K = 5900.0; Ksig = 2300.0
def th_rate_needed(years): return K * ADOT["sigma"] * years       # fractional Th/Sr ratio precision needed to match the Yb+ alpha-dot sigma after a baseline of `years`
R["NUCLEAR_CLOCK_STATUS"] = dict(Th229=TH, atomic_limits=ADOT, Th_Sr_fractional_uncertainty_2024=ratio_frac_unc,
    alpha_dot_reach_if_repeated_after_1yr_at_2024_precision=float(ratio_frac_unc / K), alpha_dot_reach_if_repeated_after_3yr=float(ratio_frac_unc / (3 * K)),
    Th_Sr_ratio_precision_needed_to_match_Yb_sigma=dict(after_1yr=th_rate_needed(1), after_3yr=th_rate_needed(3)),
    reading="A drift search with Th-229 needs a SECOND measurement campaign; only one ratio (2024) is published, so no nuclear drift or oscillation search can be run from public data today. With K = 5900 and the 2024 statistical precision (~1.1e-12), a repeat after one year reaches |alpha-dot/alpha| ~ 1.8e-16 /yr, about 700 x weaker than the Yb+ limit; the ratio must reach ~1.5e-15 (1 yr) to compete. Systematics of the solid-state host are not yet evaluated.")
# phase-match with the BALANCE-RIPPLE fits: if alpha couples to the DE field as d ln alpha = kappa d ln rho_DE, today's alpha-dot/alpha = kappa (d ln rho_DE/dt)_0
rows = LD["FITS_DESI_DR2_BAO+PantheonPlus+compressedCMB"]["rows"]; T0 = 13.8   # Gyr; matches the fiducial age used in light_driven_de.py to ~0.1 Gyr (re-derived below)
osc_rho = [r for r in rows if r["model"].startswith("BALANCE-RIPPLE energy-trading")][0]; osc_w = [r for r in rows if r["model"].startswith("BALANCE-RIPPLE oscillating w")][0]
w0wa = [r for r in rows if r["model"] == "w0wa"][0]
import importlib.util, sys
# re-derive the fiducial cosmic age exactly as in light_driven_de.py
ORAD = 2.4728e-5 * (1 + 0.2271 * 3.044); la = np.linspace(np.log(1e-8), 0, 6001); aa = np.exp(la); h = 0.6736; Om = 0.3153
f = 1 / np.sqrt(Om * aa**-3 + ORAD / h**2 * aa**-4 + (1 - Om - ORAD / h**2)); t = np.concatenate([[0], np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(la))]) * 977.8 / (100 * h); T0 = float(t[-1])
A, P, phi = osc_rho["params"]["x"][3], osc_rho["params"]["period_Gyr"], osc_rho["params"]["x"][4]
dlnrho_dt_rho = A * (2 * np.pi / P) * np.cos(2 * np.pi * T0 / P + phi) / (1 + A * np.sin(2 * np.pi * T0 / P + phi)) / 1e9      # per yr
H0_yr = 100 * w0wa["params"][1] / 977.8 / 1e9
w0, Aw, phw = osc_w["params"]["x"][3:6]; Pw = osc_w["params"]["period_lna"]; w_today = w0 + Aw * np.sin(phw); dlnrho_dt_w = -3 * (1 + w_today) * 100 * osc_w["params"]["x"][1] / 977.8 / 1e9
dlnrho_dt_w0wa = -3 * (1 + w0wa["params"][3]) * H0_yr
bound2s = abs(ADOT["value"]) + 2 * ADOT["sigma"]
R["PHASE_MATCH_BALANCE_RIPPLE"] = dict(fiducial_age_Gyr=T0, energy_trading_fit=dict(A=A, P_Gyr=P, phi=phi, dlnrhoDE_dt_today_per_yr=float(dlnrho_dt_rho)), osc_w_fit=dict(w_today=float(w_today), dlnrhoDE_dt_today_per_yr=float(dlnrho_dt_w)),
    w0wa_fit=dict(w0=w0wa["params"][3], dlnrhoDE_dt_today_per_yr=float(dlnrho_dt_w0wa)),
    kappa_upper_2sigma=dict(energy_trading=float(bound2s / abs(dlnrho_dt_rho)) if dlnrho_dt_rho else None, osc_w=float(bound2s / abs(dlnrho_dt_w)) if dlnrho_dt_w else None, w0wa=float(bound2s / abs(dlnrho_dt_w0wa))),
    reading="A Gyr-period DE oscillation is effectively a constant slope over any lab baseline (years), so 'phase-matching' reduces to the present-day slope d ln rho_DE/dt. Clocks then bound a coupling kappa (d ln alpha = kappa d ln rho_DE) to the values above; no oscillation phase can be tested in years of data. The BALANCE-RIPPLE fits themselves are not preferred by BIC (light_driven_de.json).",
    caveat="kappa is a phenomenological coupling introduced here; quintessence-alpha couplings are standard in the literature but no specific model is fitted.")
# twin: clock-ratio series with injected slope and annual term; recovery
days = np.arange(0, 730, 3.0); yrs = days / 365.25; sig = 1e-17                       # CHOSEN per-point fractional noise
tw = []
for kap_true in (0.0, 1e-8, 1e-7):
    slopes = []
    for k in range(200):
        drift = kap_true * dlnrho_dt_rho * yrs; y = drift + sig * rng.normal(size=len(yrs)) + 5e-18 * rng.normal() * np.sin(2 * np.pi * yrs + rng.uniform(0, 6.3))
        X = np.column_stack([np.ones_like(yrs), yrs, np.sin(2 * np.pi * yrs), np.cos(2 * np.pi * yrs)]); b, *_ = np.linalg.lstsq(X, y, rcond=None); slopes.append(b[1])
    slopes = np.array(slopes); tw.append(dict(kappa_true=kap_true, injected_slope_per_yr=float(kap_true * dlnrho_dt_rho), recovered_mean=float(slopes.mean()), recovered_sd=float(slopes.std())))
R["TWIN_clock_slope_recovery"] = dict(rows=tw, chosen=dict(per_point_noise=sig, cadence_days=3, span_days=730, annual_term_amp=5e-18), note="ratio taken to measure alpha directly (k_alpha = 1 for illustration; real ratios have their own sensitivity coefficients)")
R["NUCLEAR_HAND_look_elsewhere"] = dict(trials=1, note="one prespecified coupling test per DE model (3 models); clock periods not scanned here (no raw data)")
# ===================== NUCLEAR-HAND (2) + MAG-WEB: scales table =====================
muN = sc.physical_constants["nuclear magneton"]; mup = sc.physical_constants["proton mag. mom. to nuclear magneton ratio"]
R["SAME_PATTERN_MANY_SCALES"] = dict(label="sourced values only; 'same pattern' = magnetic dipole/field structure recurs, not one mechanism", rows=[
    dict(scale="nucleus", quantity="nuclear magneton", value=f"{muN[0]:.10e} {muN[1]}", src="CODATA via scipy.constants"),
    dict(scale="proton", quantity="magnetic moment / mu_N", value=f"{mup[0]:.9f}", src="CODATA via scipy.constants"),
    dict(scale="magnetar surface", quantity="B", value="~1e14 - 1e15 G (dipole spin-down estimate B = 3.2e19 sqrt(P Pdot) G; SGR 1806-20 ~8e14 G)", src="Kaspi & Beloborodov 2017 ARA&A 55, 261"),
    dict(scale="M87* near-horizon plasma", quantity="B", value="~1 - 30 G (one-zone models), MAD GRMHD favoured", src="EHT Collaboration 2021 ApJL 910, L13 (Paper VIII); polarization: ApJL 910, L12"),
    dict(scale="galaxies and clusters", quantity="B", value="1e-7 - 1e-5 G on ~Mpc scales", src="Widrow 2002 Rev. Mod. Phys. 74, 775"),
    dict(scale="galaxy clusters", quantity="B", value="~1 uG typical; 10 - 40 uG in cooling-flow cores", src="Carilli & Taylor 2002 ARA&A 40, 319"),
    dict(scale="cosmic-web filaments", quantity="B", value="mean 39 - 84 nG at z = 0; 8 - 26 nG at overdensity 10; ~30 nG (Paper I); 30 - 60 nG from stacked synchrotron (Vernstrom 2021, quoted)", src="Carretti et al. 2023 MNRAS 518, 2273 (LoTSS DR2 RM); Carretti et al. 2022"),
    dict(scale="voids (IGMF)", quantity="B lower bound", value=">= 3e-16 G (lambda >~ 1 Mpc; scales as lambda^-1/2 below); > 3e-16 G for lambda >~ 10 kpc with t_max = 10 yr; > 3e-13 G for t_max = 1e7 yr", src="Neronov & Vovk 2010 Science 328, 73; Ackermann et al. (Fermi-LAT) 2018 ApJS 237, 32"),
    dict(scale="void filling", quantity="required filling factor", value=">~ 60 % (80 % for top-hat filament-only fields)", src="Dolag et al. 2011 ApJL 727, L4"),
    dict(scale="primordial (CMB)", quantity="B_1Mpc upper", value="< 4.4 nG (95%, non-helical); < 2.0 nG nearly scale-invariant; < 0.9 nG with ionization history", src="Planck 2015 XIX, A&A 594, A19"),
    dict(scale="seed fields", quantity="B_seed", value="'of order 1e-20 G' easily generated before galaxy formation", src="Kulsrud & Zweibel 2008 Rep. Prog. Phys. 71, 046901")])
# MAG-WEB comparison
R["MAG_WEB_COMPARISON"] = dict(label="HYPOTHESIS (project: jets + bursts reused over time, plus the new force)",
    primordial_vs_astrophysical=[
     "Filaments: Carretti et al. 2023 favour a primordial STOCHASTIC field with B_Mpc = 0.04 - 0.11 nG and reject a primordial UNIFORM field (their five-scenario simulation comparison). That is consistent with the Planck B_1Mpc < few nG bound.",
     "Voids: the blazar bound needs fields >~ 3e-16 G filling >~ 60 % of space (Dolag 2011). Quasar outflow bubbles fill ~5 - 20 % of the IGM volume by z ~ 3 (Furlanetto & Loeb 2001 ApJ 556, 619). Daly & Loeb 1990 ApJ 364, 451 proposed a galactic-field origin (title-level verification only).",
     "Clusters: ~uG fields are reachable from either seed class via compression + turbulent dynamo; clusters do not discriminate origins."],
    gap=dict(required_void_filling_min=0.6, outflow_filling_range=[0.05, 0.20], shortfall_factor_range=[0.6 / 0.20, 0.6 / 0.05],
             reading="The 'extra source needed' gap: outflow models as quoted fill 3 - 12 x too little volume for the void bound (if the bound and the outflow numbers both hold, and ignoring later outflow growth after z ~ 3, which Furlanetto & Loeb do not exclude). Candidates: primordial (space-filling) fields, galactic winds, or a new space-filling source; a 'new force' would have to act HERE, in the voids, generating or transporting field. No evidence for such a force is presented; the gap is also closable by standard primordial magnetogenesis."))
# seed-to-dynamo chain twin
def chain(Bseed, Bsat, growth_per_teddy=1.0):
    efolds = np.log(Bsat / Bseed); return dict(B_seed_G=Bseed, B_target_G=Bsat, efolds_needed=float(efolds), eddy_turnovers_needed=float(efolds / growth_per_teddy))
compress = dict(delta=10, factor=10 ** (2 / 3), primordial_Bmpc_nG=[0.04, 0.11], compressed_nG=[0.04 * 10 ** (2 / 3), 0.11 * 10 ** (2 / 3)], measured_nG_at_delta10=[8, 26],
                reading="Flux-freezing alone (B ~ rho^(2/3)) lifts 0.04 - 0.11 nG to 0.19 - 0.51 nG at overdensity 10, a factor ~16 - 140 below the 8 - 26 nG measured; the rest must come from structure-formation amplification in the simulations Carretti et al. compare to (details not re-verified here).")
R["TWIN_seed_to_dynamo_chain"] = dict(chosen="growth rate = 1 e-fold per eddy turnover (CHOSEN illustrative; kinematic small-scale dynamos are often quoted faster at small scales)",
    rows=[chain(1e-20, 1e-6), chain(1e-20, 30e-9), chain(3e-16, 1e-6), chain(0.04e-9, 1e-6)], adiabatic_compression=compress,
    biermann_note="Biermann battery: dB/dt = (c / (n_e e)) grad p_e x grad n_e (non-parallel pressure and density gradients, e.g. ionization fronts, shocks), giving seeds of the 1e-20 G order quoted by Kulsrud & Zweibel 2008; a dynamo then needs the e-folds listed. Voids have little turbulence, so dynamo growth there is not expected; void fields must be space-filling at birth or transported.")
R["MAG_WEB_look_elsewhere"] = dict(trials=3, note="three environment comparisons (void, filament, cluster); no data fit performed beyond quoted values")
# ===================== JET-MAGNET =====================
R["JET_MAGNET"] = dict(label="HYPOTHESIS (project: black holes as giant magnets whose hidden side acts as an opposite pole so forces balance)",
    citations=["Blandford & Znajek 1977 MNRAS 179, 433 (electromagnetic extraction of energy from Kerr black holes) - verified via Crossref",
               "EHT Collaboration 2021 ApJL 910, L12 (M87* polarization: only part of ring polarized, ~15% peak, nearly azimuthal EVPA) and L13 (B ~ 1 - 30 G)",
               "Taylor & Jagannathan 2016 MNRAS 459, L36 [volume/page from memory; DOI 10.1093/mnrasl/slw038 verified]: 65 jets in ELAIS-N1 aligned along a ~1 deg filament, chance < 0.1% (DISPUTED / small field)",
               "Hutsemekers 1998 A&A 332, 410 [volume/page from memory]: large-scale quasar optical polarization alignments (170 quasars), follow-ups Hutsemekers & Lamy 2001; Hutsemekers et al. 2014 (polarization parallel/perpendicular to large-quasar-group axes, ~1% chance)",
               "Eddington 1930 MNRAS 90, 668 (instability of Einstein's static universe)"],
    static_balance="An exact static balance of attraction and repulsion (Einstein 1917 static universe) is unstable (Eddington 1930): a small perturbation grows. The data show acceleration (DESI/SNe/CMB), not balance; a 'balance' reading would have to be dynamical (an attractor), which is what the DE models in light_driven_de.py test.",
    test_design=dict(stat="mean cos(2 dPA) between jet/polarization position angles and the local filament direction (projected), and the dispersion-of-PA nearest-neighbour statistic (Hutsemekers-type)", null="random-rotation null: rotate all position angles by independent uniform angles (keeps positions and filament map) 10^4 times; global p over the 3 statistics x 2 catalogs",
                     status="REAL-DATA PENDING: FIRST/LoTSS jet-axis catalogues, NVSS polarization angles and a filament map (e.g. DisPerSE on SDSS) were not fetched this round (CDS/VizieR was unreachable earlier in the run). The twin below sets the minimum detectable alignment."))
# twin: random-rotation null and MDE for alignment amplitude
def align_stat(dpa): return np.mean(np.cos(2 * dpa))
mde = []
for N in (65, 1000, 20000):
    null = np.array([align_stat(rng.uniform(0, np.pi, N)) for _ in range(2000)]); thr = np.quantile(null, 0.9999997)
    for a in (0.02, 0.05, 0.1, 0.3):
        # von-Mises-like concentration on axial angles giving <cos 2dPA> ~ a: draw from mixture (fraction a aligned)
        det = np.mean([align_stat(np.where(rng.random(N) < a, rng.normal(0, 0.05, N), rng.uniform(0, np.pi, N))) > np.std(null) * 5 for _ in range(200)])
        mde.append(dict(N=N, aligned_fraction=a, power_5sigma=float(det)))
R["JET_MAGNET_TWIN_random_rotation"] = dict(rows=mde, note="aligned fraction a = share of objects with PA within ~3 deg of the filament axis (CHOSEN); 5-sigma via null sd (Gaussian approx; empirical 0.9999997 quantile needs 1e7 draws)")
R["JET_MAGNET_look_elsewhere"] = dict(trials=6, note="3 statistics x 2 catalogs, handled by the global random-rotation null when data exist")
json.dump(R, open(os.path.join(HERE, "twin-results", "cosmic_magnetism.json"), "w"), indent=1, default=float)
print(json.dumps(R["NUCLEAR_CLOCK_STATUS"], default=float)[:900]); print(R["PHASE_MATCH_BALANCE_RIPPLE"]); print(tw); print(R["MAG_WEB_COMPARISON"]["gap"]); print(R["TWIN_seed_to_dynamo_chain"]["rows"]); print(mde)
