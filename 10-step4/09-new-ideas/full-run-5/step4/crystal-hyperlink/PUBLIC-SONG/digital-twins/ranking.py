#!/usr/bin/env python3
"""DISCOVERY-RANKING, TOP-5 and LOOK-ELSEWHERE (). Honest scoring: nothing is inflated; absolute numbers are NOT probabilities of new physics, only weights for ranking.
discovery_chance DC = p_prior x S x D x (1 - R)
  p_prior  prior that a clean result would be something genuinely new inside the module's reach (0.0003 very fringe ... 0.02 mainstream open question); stated per row; judgement.
  S        sensitivity vs existing bounds: 1.0 at/beyond published bound, 0.6 within ~1 order, 0.3 within 2-3, 0.1 within 4-6, 0.02 further; 0.5 when NO published bound exists (exploratory).
  D        twin-validated detectability (injection recovery at 2x the effective MDE; prediction-only modules get 0.0-0.1).
  R        systematics risk (0.1 clean ... 0.9 dominated by leaks).
Index per $ and per hour: DC / (cost_mid/1000 + 0.05) and DC / (hours/100); combined = DC / sqrt((cost_mid/1000 + 0.05) x (hours/100)).
Axis: gravity / light / heat-cold (project, 3:38 AM): gravity and light win ties (rows within 20 percent of the combined index); heat-cold rows are AMPLIFIER / NOISE-CONTROL modifiers and carry no extra score. FOUNDATION rows (calibration, noise ledger, blind injection) are required for every build and are listed separately, not ranked as discoveries."""
import numpy as np, json, csv, os
from scipy.stats import norm
HERE = os.path.dirname(os.path.abspath(__file__)); P = os.path.normpath(os.path.join(HERE, ".."))
# name, axis, tier, cost_lo, cost_hi, hours, S, D, R, p, status/note
rows = [
 ("TIDE-CAL + lunar-phase residual", "gravity", "home", 100, 200, 120, 0.5, 0.95, 0.5, 0.002, "known tide injected; residual = candidate; ocean-loading floor", "twin tide_cal"),
 ("ORIENTATION-FLIP (tilt/g-tied separation)", "gravity", "home", 30, 60, 30, 0.5, 1.0, 0.6, 0.001, "MDE 0.017 stated, x2.6 inflated", "pipeline_check"),
 ("SLICHTER-SEARCH (public seismometer+pressure proxy)", "gravity", "data", 0, 0, 80, 0.1, 1.0, 0.5, 0.005, "null so far: splitting-law p=0.77; bound ~0.2-0.5 nm/s2 (proxy, not IGETS)", "slichter_search.json"),
 ("LPI-ANNUAL home demo (dissimilar clocks)", "gravity", "home", 300, 500, 150, 0.02, 1.0, 0.7, 0.01, "home beta MDE ~115 (1 mK) vs published bounds many orders tighter", "lpi_clock"),
 ("LPI-ANNUAL / CLOCK-MOVE lab clocks", "gravity", "lab", 30000, 80000, 1500, 0.3, 0.9, 0.5, 0.01, "lab beta MDE 3e-7 with 1e-17 floor (projection)", "lpi_clock"),
 ("SPIN turntable + SPIN-MAG samples", "gravity", "home", 250, 650, 120, 0.5, 0.98, 0.6, 0.001, "spin matrix 98 percent at eps=8 sigma", "pipeline_check"),
 ("gyro-weight retest (earlier claims not replicated)", "gravity", "home", 200, 600, 100, 0.5, 0.9, 0.7, 0.0003, "FRINGE: weight anomaly claims unreplicated", "detector"),
 ("EdH-HELIX chiral torque", "gravity", "home", 300, 700, 150, 0.5, 0.95, 0.7, 0.0005, "ABBA recovers 0.4 as 0.416", "pipeline_check"),
 ("CELESTIAL-LINEUP quakes vs lunar/syzygy (public)", "gravity", "data", 0, 0, 40, 0.3, 1.0, 0.7, 0.001, "best local p=0.004 over 42 trials (global ~0.18): null", "celestial_lineup.json"),
 ("oil laser lever (song-locked)", "light", "home", 40, 80, 40, 0.5, 1.0, 0.6, 0.001, "stated MDE 0.035, x2.56", "pipeline_check"),
 ("dark port / still point", "light", "home", 100, 150, 60, 0.5, 1.0, 0.6, 0.001, "MDE 3.5e-4", "pipeline_check"),
 ("SORKIN triple-slit (Born rule)", "light", "home", 100, 250, 50, 0.1, 1.0, 0.6, 0.003, "home kappa floor ~6e-3 (detector nonlinearity) vs 3e-5 / 2e-3 published", "shadow_search"),
 ("PRISM-GRID", "light", "home", 400, 900, 100, 0.5, 0.6, 0.6, 0.0005, "4-sigma blind salt MISSED; detection 75 percent at 5 sigma", "pipeline_check"),
 ("TWISTED-LIGHT A/B/C", "light", "home", 30, 300, 60, 0.5, 0.1, 0.7, 0.0005, "prediction only (no estimator in the twin)", "pipeline_check"),
 ("GOLD-LAYER / SPR", "light", "home", 250, 500, 80, 0.5, 0.1, 0.7, 0.0005, "prediction only", "pipeline_check"),
 ("GOLD-HISS cross-spectrum", "light", "home", 150, 400, 80, 0.5, 0.9, 0.6, 0.0005, "cross estimate unbiased, 1.4x better than auto", "pipeline_check"),
 ("MULTI-ECHO / WGM cavity (alpha-drift differential null)", "light", "lab", 300, 800, 200, 0.02, 1.0, 0.6, 0.005, "alpha-drift MDE 7e-8..7e-10 vs published ~1e-16-class", "extra_forces"),
 ("COMB-SPLIT / TOOTH-GATE (generic boxcar)", "light", "lab", 400, 2000, 250, 0.3, 0.9, 0.6, 0.002, "splitting MDE 3190 Hz (1 h)", "pipeline_check"),
 ("DECAY-CONSTANCY (KCl, home)", "other", "home", 100, 250, 200, 0.1, 1.0, 0.6, 0.002, "stat MDE 2.3e-4 (annual); Pomme null; Jenkins-Fischbach disputed", "decay_constancy"),
 ("ALP narrowband home fluxgate + GNOME cross-check", "other", "home", 300, 1200, 150, 0.02, 1.0, 0.6, 0.01, "100x worse than a GNOME sensor; 5-sigma global 1.3 pT (1 h)", "extra_forces"),
 ("DRIVE-RESPONSE (sealed schedule, lag scan)", "other", "home", 100, 200, 80, 0.5, 1.0, 0.8, 0.0003, "FRINGE; coupling MDE 0.011 noise sd per unit drive (white); 1/f x2.7; zero-lag cannot be separated from pickup at 1 kHz", "noise_blind"),
 ("LOCKSTEP (PLV + kick transfer)", "other", "home", 100, 200, 60, 0.5, 1.0, 0.8, 0.0003, "FRINGE; transfer ratio separates coupling from common-source pickup", "lockstep"),
 ("SHADOW-SEARCH conditioned statistics + preferred frame", "other", "home", 0, 50, 60, 0.5, 1.0, 0.7, 0.0003, "FRINGE; sidereal AM-aware fit needs >= 1 yr or a turntable", "shadow_search, preferred_frame"),
 ("COIL-LOOP odd/even (spin vs heat)", "heat-cold", "home", 80, 200, 40, 0.5, 1.0, 0.6, 0.0005, "odd part = magnetic, even = Joule heat; modifier", "walker_drive"),
 ("ELECTRIC-KEY home E-reversal systematic check", "other", "home", 50, 150, 40, 0.02, 1.0, 0.7, 0.0005, "MDE 5-sigma E-odd B 16 fT (1e5 s); free-electron EDM is 7 orders above the bound: systematics only", "electric_key"),
 ("HEAT-CONTROL thermal diode/cloak (modifier)", "heat-cold", "home", 120, 270, 60, 0.5, 1.0, 0.5, 0.0005, "rectification MDE 1e-3", "heat_control"),
 ("thermoacoustic stack + Rijke (modifier)", "heat-cold", "home", 120, 350, 60, 0.5, 1.0, 0.5, 0.0005, "MDE 0.06 mK stat; known physics", "heat_control"),
 ("candle pair / Leidenfrost covered plate (modifier)", "heat-cold", "home", 50, 150, 40, 0.5, 0.9, 0.7, 0.0003, "known acoustic/draught forcing dominates", "heat_control"),
 ("BAO w0-wa reproduction (public)", "other", "data", 0, 0, 40, 0.02, 1.0, 0.5, 0.01, "BAO+approx CMB 2.1 sigma vs DESI 3.1 sigma (full CMB): cannot improve on the collaboration", "cosmic_bao"),
 ("BAO-ISOTROPY forecast (public tables)", "other", "data", 0, 0, 40, 0.05, 0.5, 0.6, 0.005, "direction test PENDING per-cap measurements; dipole MDE 2.2 percent", "celestial_lineup"),
 ("SPARC RAR fits (public)", "other", "data", 0, 0, 30, 0.1, 1.0, 0.5, 0.01, "cored/NFW fit better than MOND in chi2 (D,i priors); known debate", "sparc_rar"),
 ("PULSAR-LINK (NANOGrav)", "other", "data", 0, 0, 60, 0.02, 0.5, 0.6, 0.0003, "FRINGE; pair-correlation (Hellings-Downs) real-data test NOT done (needs raw TOAs + enterprise); free-spectrum fits of EPTA/IPTA/PPTA done separately", "noise_blind"),
 ("COSMIC-PUSH superposed epoch (GW/GRB/flares)", "other", "data", 0, 100, 120, 0.5, 0.9, 0.7, 0.0005, "real-data stack PENDING; ~0.5 bin-sigma per event MDE at N=90 (twin)", "cosmic_push"),
 ("DENT-SEESAW analog tank (dent as effective metric, quadrupole seesaw)", "gravity", "home", 150, 400, 60, 0.0, 0.8, 0.5, 0.0, "ANALOG, not quantum: educational; no emission without forcing; lab GW strain below any detector", "dent_seesaw"),
 ("DENT-SEESAW near-field Newtonian line (lab, ETH-style)", "gravity", "lab", 5000, 30000, 400, 0.3, 0.9, 0.5, 0.0005, "quadrupole GW strain 1e-43 to 1e-39 (15-20 orders below LIGO scale); only near-field Newtonian dynamic gravity is measurable", "dent_seesaw"),
 ("BAO-REWIND rewind/replay residual (public mocks; real BOSS PENDING)", "other", "data", 0, 0, 100, 0.05, 0.3, 0.6, 0.002, "injected +50 percent sphere NOT recovered (z 1.8 at the true centre); residual tails non-Gaussian; BOSS catalog+randoms staged, reconstruction PENDING", "bao_rewind"),
 ("SPIN-TIMING galaxy spin axes vs web/BAO (public catalogs)", "other", "data", 0, 0, 60, 0.1, 0.5, 0.7, 0.003, "real spin catalogs PENDING; handedness claims DISPUTED (Longo 2011; Shamir)", "spin_timing"),
 ("PULSAR Pdot sky dipole (ATNF, Shklovskii + Galactic corrected)", "other", "data", 0, 0, 40, 0.1, 0.9, 0.7, 0.0003, "FRINGE; non-GC millisecond dipole p 0.64, normal 0.15; with globular-cluster pulsars p 0.003 = systematic", "spin_timing"),
 ("SPARC outer slope / RAR vs environment (BIG-WAVE)", "other", "data", 0, 0, 50, 0.3, 0.88, 0.6, 0.003, "null: max-statistic global p 0.27 / 0.30; power ~88 percent at 0.05 dex per sigma", "spin_timing"),
 ("GOLDEN-RATIO numerology test (window-scan null)", "other", "data", 0, 0, 20, 0.1, 1.0, 0.8, 0.0001, "NUMEROLOGY TEST; global p 0.455 null; resonance caveat", "spin_timing"),
 ("SANDAGE-LOEB redshift drift (method only)", "other", "data", 0, 0, 10, 0.02, 0.0, 0.5, 0.0, "method only; ESPRESSO limit ~2 orders above the LCDM drift", "spin_timing"),
 ("WAVE-DM-RIDE soliton+NFW vs NFW/Burkert/MOND (SPARC)", "other", "data", 0, 0, 60, 0.3, 0.9, 0.5, 0.003, "simplified soliton prescription: dBIC +1.7e3 to +3.9e3 vs NFW (m22 grid), Burkert -9e2: not favoured; granule heating PENDING", "wave_dm_ride"),
 ("MINI-HALOSCOPE (COIL-LOOP field + cavity), demo/upper limit", "light", "home", 400, 1500, 80, 0.02, 1.0, 0.6, 0.005, "g 5-sigma ~1.4e-10 /GeV (1 week) ~ 4e4 x above the KSVZ line (memory relation); benchmark-class rig 0.14x: demo only", "wave_dm_ride"),
 ("EMERGENT-SPACE weak-lensing RAR (KiDS-1000, public)", "other", "data", 0, 0, 60, 0.3, 1.0, 0.7, 0.005, "EG vs MOND dBIC +10 (MOND favoured) with hot gas off, sign flips with hot gas: baryon-budget systematics dominate", "emergent_space"),
 ("CLOCK-ENTANGLE home fiber analog (polarisation tag, delay)", "light", "home", 100, 300, 40, 0.0, 1.0, 0.4, 0.0, "ANALOG, not quantum: classical optics gives the same visibility algebra", "clock_entangle"),
 ("CLOCK-ENTANGLE / GIE lab (method only)", "gravity", "lab", 500000, 5000000, 3000, 0.3, 0.5, 0.5, 0.005, "entangling phase 0.2-4 rad for chosen 1e-14 kg, 1 s; beyond demonstrated mesoscopic coherence", "clock_entangle"),
 ("QUANTUM-FISSION bench cross-spectrum + burst co-modulation (FRINGE)", "gravity", "home", 300, 1500, 150, 0.02, 1.0, 0.8, 0.0003, "FRINGE; home floor ~1e17 x the Planck PSD, Holometer ~1e7 x better; shared pickup is the false-positive risk", "quantum_fission"),
 ("QUANTUM-FISSION GRB energy-dependent timing/blur (public, photons PENDING)", "other", "data", 0, 0, 40, 0.1, 0.8, 0.6, 0.0005, "bound E_QG,1 > 1.2 E_Planck (Fermi 2009) already; real photon lists PENDING", "quantum_fission"),
 ("SAKHAROV-ANALOG oil tray", "other", "home", 80, 200, 60, 0.0, 1.0, 0.3, 0.0, "ANALOG only: educational/outreach, no new physics", "electric_key"),
 ("WALKER-DRIVE template", "other", "home", 200, 600, 120, 0.0, 0.0, 0.5, 0.0, "ANALOG template generator, not an emergent sim", "walker_drive"),
# --- late cosmology / magnetism modules (pass -H); S, R, p_prior, hours are JUDGEMENT; D from twins; data-only so cost 0 ---
 ("LIGHT-DRIVEN-DE / REACTION / DOWNHILL / BALANCE-RIPPLE DE kernels (public DESI+SNe+CMB)", "light", "data", 0, 0, 60, 0.6, 1.0, 0.5, 0.001, "HYPOTHESIS: best dBIC +5.35 vs LCDM (SFR-rate), all kernels disfavoured; shifted/shuffled null global p 0.22", "light_driven_de.json"),
 ("CCC tree-rings ring search (Planck SMICA)", "gravity", "data", 0, 0, 40, 0.6, 0.7, 0.4, 0.0005, "0 rings at z<-3 (sims 0.43); p_global 0.987; twin recovers 0.7 at f=0.5", "ccc_tree_rings.json"),
 ("BOUNCE low-l cutoff (CAMB, approx low-l likelihood)", "gravity", "data", 0, 0, 40, 0.6, 1.0, 0.7, 0.001, "dchi2 10.47, p_global ~0.001 fixed-amp (0.01 free-amp); approximate likelihood + known low-l deficit", "bounce_check.json"),
 ("GRB 090510 band lags (foam reverse)", "light", "data", 0, 0, 30, 0.02, 1.0, 0.7, 0.002, "E_QG,1 > 3.0e17 GeV (0.025 E_P) vs published 1.2 E_P; lag intrinsic", "foam_reverse.json"),
 ("NUCLEAR-HAND Th-229/Sr ratio drift (projection)", "other", "data", 0, 0, 20, 0.02, 1.0, 0.5, 0.003, "1-yr repeat ~700x weaker than Filzinger 2023", "cosmic_magnetism.json"),
 ("MAG-WEB seed-vs-primordial budget", "other", "data", 0, 0, 30, 0.5, 0.1, 0.5, 0.001, "prediction/budget only: jets fill 5-20% vs >=60% needed", "cosmic_magnetism.json"),
 ("JET-MAGNET alignments (catalogs PENDING)", "other", "data", 0, 0, 60, 0.3, 1.0, 0.6, 0.0005, "twin power 1.0 at N=1000, f=0.3; real data pending", "cosmic_magnetism.json"),
 ("INFLATION-PUMP + RECYCLE + BOUNCE helicity tests", "other", "data", 0, 0, 30, 0.1, 0.05, 0.5, 0.001, "EB hint degenerate; blazar Q unconfirmed; no BIC discrimination", "recycle_bounce.json"),
 ("WAVE-RIDE GRB periodicity + GW timing", "light", "data", 0, 0, 20, 0.02, 1.0, 0.6, 0.0003, "expected GR timing modulation ~1e-26 s: undetectable; periodicity scan is a systematics check", "wave_ride_pump.json"),
 ("DTC / NMR time-crystal analog", "other", "home", 0, 0, 20, 0.5, 1.0, 0.3, 0.0, "ANALOG: scores 0 for new physics by construction", "time_crystal_analog.json"),
 ("DARK-GEARS interacting DM-DE (energy + momentum transfer) + 4 hybrids", "gravity", "data", 0, 0, 60, 0.3, 1.0, 0.6, 0.002, "xi 95% [-0.02, 0.08] (approximation-driven); dark-scattering A at w=-0.9 upper ~0.5 (~10 b/GeV); no hybrid beats its parts", "dark_gears.json"),
 ("PUMP-ECHO peaked/broken primordial GW spectra vs NG15", "gravity", "data", 0, 0, 20, 0.1, 1.0, 0.6, 0.002, "free-slope SMBHB power law preferred by BIC; Afzal et al. 2023 did the full analysis", "pump_echo.json"),
 ("GW-PATCH NG15 anisotropy x 2MRS / CMB dipole", "gravity", "data", 0, 0, 10, 0.05, 1.0, 0.5, 0.001, "digitized maps; all p > 0.37; Sidak 0.94", "gw_patch.json"),
 ("SHADOW-GRAVITON bigravity oscillation vs sirens", "gravity", "data", 0, 0, 10, 0.02, 1.0, 0.5, 0.001, "mixing unconstrained by 2 summary sirens", "shadow_graviton.json"),
 ("GRAVITON-TRAP / SPLIT-TIMING bench twins (demo only)", "gravity", "home", 0, 0, 20, 0.0, 1.0, 0.5, 0.0, "DEMO ONLY: design/forecast, no hardware", "graviton_trap.json"),
 ("MIRROR-LIGHT LSW twin + MIRROR-STARS Gaia feasibility", "other", "data", 0, 0, 10, 0.0, 1.0, 0.4, 0.0, "LSW twin calibrated (floor + shape below 0.7 meV) to ALPS I Fig. 5; Gaia feasibility only; no hit", "mirror_light.json"),
 ("MINI-INFLATE ring-BEC twin (ANALOG)", "other", "home", 0, 0, 10, 0.0, 1.0, 0.3, 0.0, "ANALOG: scores 0 for new physics by construction", "mini_inflate.json"),
 ("CLACKER anti-phase DE/matter exchange", "gravity", "data", 0, 0, 30, 0.5, 1.0, 0.6, 0.0005, "anti vs in-phase vs none, BIC; see clacker_cosmo.json", "clacker_cosmo.json"),
 ("CLACKER Newton's cradle / FPUT analog", "other", "home", 0, 0, 10, 0.5, 1.0, 0.2, 0.0, "ANALOG: energy cycles, never grows; drive needed against damping", "clacker_bench.json"),
 ("FUEL-CYCLE BH energy ledger + rhythm check", "gravity", "data", 0, 0, 20, 0.3, 0.1, 0.5, 0.0005, "84-96% of accreted energy locked in BHs; rhythm vs BALANCE-RIPPLE p ~0.46", "fuel_cycle.json"),
 ("HILL-RESET cyclic/bounce scoring vs r, n_s (+ LiteBIRD forecast)", "gravity", "data", 0, 0, 10, 0.3, 0.1, 0.3, 0.002, "ekpyrotic/cyclic r negligible: LiteBIRD r > ~0.002 would rule out", "hill_reset.json"),
 ("HIDDEN-COUNT + WHEEL-RATIO + GHOST-PASS + RECIPROCAL-VIEW (mirror sector counts/ratios)", "other", "data", 0, 0, 60, 0.3, 0.1, 0.5, 0.0005, "prediction vs published Neff/BBN/cluster bounds; N=8/12 hidden bosons need T'/T < ~0.3-0.4", "hidden_suite.json"),
 ("LATTICE-CHECK (Auger cubic alignment; simulation-hypothesis test)", "other", "data", 0, 0, 30, 0.1, 1.0, 0.4, 0.0003, "FRINGE: p 0.35, f UL ~0.2; twin power 0.98 at f=0.3", "lattice_check.json"),
 ("LIMB-LOCK (limb beam; COSMIC-2 first look)", "light", "data", 0, 0, 40, 0.02, 0.1, 0.9, 0.0003, "GR signal 2.8e-9 rad, GNSS-RO noise ~1e-5: not usable; twin idealised", "limb_lock.json"),
 ("BOUNCE-BACK-GRAVITY (LLR EP/Yukawa context + twin)", "gravity", "data", 0, 0, 30, 0.02, 1.0, 0.5, 0.0003, "twin reproduces LLR EP order of magnitude after one calibration parameter", "bounce_steady.json"),
 ("STEADY-STREAM (GRACE-FO LRI lines; real data PENDING) + LISA forecast", "light", "data", 0, 0, 50, 0.5, 0.1, 0.6, 0.0003, "twin only; GRACE-FO L1B behind Earthdata login", "bounce_steady.json"),
 ("MOON-SONG (Apollo 12 + deep-moonquake periodicity)", "gravity", "data", 0, 0, 40, 0.3, 0.5, 0.7, 0.0003, "tidal peaks explained; line detector false-flags 3/8", "moon_song.json"),
]
foundation = [
 ("NOISE-AS-SIGNAL ledger (raw archive, PSD/Allan, variance lock-in, flag-never-delete)", "all", "home", 0, 0, 40, "MDE 0.41 percent variance modulation (60 d, ideal); deletion removes common-mode correlation, flagging keeps it"),
 ("BLIND-INJECTION (sealed key, hashed)", "all", "home", 0, 0, 30, "rehearsal: 0 false alarms / 356 background trials, efficiency 100 percent at >= 1x effective MDE"),
 ("KNOWN-FAINT reference + TIDE-CAL calibration injection", "gravity", "home", 100, 200, 60, "gate for every session"),
 ("Sagnac gyro Earth-rate demo", "light", "home", 100, 300, 40, "6600 sigma Earth-rate demo (calibration)")]
out = []
for r in rows:
    name, axis, tier, cl, ch, hrs, S, D, Rr, p, note, src = r
    DC = p * S * D * (1 - Rr); cost = (cl + ch) / 2 / 1000 + 0.05; per_usd = DC / cost; per_hr = DC / (hrs / 100.0); comb = DC / np.sqrt(cost * hrs / 100.0)
    out.append(dict(module=name, axis=axis, tier=tier, cost_usd_mid=(cl + ch) / 2, build_hours=hrs, S=S, D=D, R=Rr, p_prior=p, DC=DC, DC_per_kUSD=per_usd, DC_per_100h=per_hr, combined=comb, note=note, source=src))
order = {"gravity": 0, "light": 1, "heat-cold": 2, "other": 3}
# tie rule: within 20 percent of a neighbour, gravity/light first
out.sort(key=lambda r: -r["combined"]); i = 0
changed = True
while changed:
    changed = False
    for j in range(len(out) - 1):
        a, b = out[j], out[j + 1]
        if b["combined"] >= 0.8 * a["combined"] and order[b["axis"]] < order[a["axis"]]: out[j], out[j + 1] = b, a; changed = True
for k, r in enumerate(out): r["rank_combined"] = k + 1
by_usd = sorted(out, key=lambda r: -r["DC_per_kUSD"]); by_hr = sorted(out, key=lambda r: -r["DC_per_100h"])
for k, r in enumerate(by_usd): r["rank_per_usd"] = k + 1
for k, r in enumerate(by_hr): r["rank_per_hour"] = k + 1
home = [r for r in out if r["tier"] == "home" and r["DC"] > 0]
top5 = home[:5]
json.dump(dict(rows=out, foundation=foundation, formula=__doc__), open(os.path.join(HERE, "twin-results", "discovery_ranking.json"), "w"), indent=1, default=float)
with open(os.path.join(P, "discovery_ranking.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys)); w.writeheader; [w.writerow(r) for r in out]
# PNG
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
col = {"gravity": "#1f77b4", "light": "#ff7f0e", "heat-cold": "#d62728", "other": "#7f7f7f"}
sel = [r for r in out if r["DC"] > 0][:30]
fig, ax = plt.subplots(figsize=(11, 9)); ax.barh(range(len(sel)), [r["combined"] for r in sel][::1], color=[col[r["axis"]] for r in sel]); ax.set_yticks(range(len(sel))); ax.set_yticklabels([("%s [%s]" % (r["module"][:48], r["tier"])) for r in sel], fontsize=7); ax.invert_yaxis; ax.set_xscale("log")
ax.set_xlabel("combined index = DC / sqrt(cost_k$ x hours/100)  (relative weights, NOT probabilities of new physics)")
import matplotlib.patches as mp; ax.legend(handles=[mp.Patch(color=c, label=a) for a, c in col.items], loc="lower right"); ax.set_title("DISCOVERY-RANKING (): twin-validated, honest, ties favour gravity and light"); plt.tight_layout; plt.savefig(os.path.join(P, "DISCOVERY-RANKING.png"), dpi=130)
fm = lambda r: "| %d | %s | %s | %s | $%s | %d | %.2f | %.2f | %.2f | %.4f | %.2e | %.2e | %.2e | %s |" % (r["rank_combined"], r["module"], r["axis"], r["tier"], format(int(r["cost_usd_mid"]), ","), r["build_hours"], r["S"], r["D"], r["R"], r["p_prior"], r["DC"], r["DC_per_kUSD"], r["DC_per_100h"], r["note"])
md = ["# DISCOVERY-RANKING ()", "", "Credit: the project, with the AI assistant review (Project-tooling Bot). Twin/analysis scoring only. **No score is a probability of new physics**; they are relative weights built from stated, mostly judgement-based inputs (`p_prior`, `S`, `R`) and twin results (`D`). Partner-lab and Tier-4 rows are in the sealed PRIVATE-LAYER, not here.", "", "Formula: `DC = p_prior x S x D x (1 - R)`; per-$ index `DC / (cost/1000 + 0.05)`; per-hour index `DC / (hours/100)`; combined `DC / sqrt(cost_k x hours/100)`.", "",
      "Axis tags: **gravity**, **light** (strongest, project ), **heat-cold** = amplifier / noise-control modifier (no extra score), **other** (spin, EM, statistics, public-data analyses). Ties (within 20 percent of the combined index) go to gravity, then light.", "", "![ranking](DISCOVERY-RANKING.png)", "",
      "| rank | module | axis | tier | cost | hours | S | D | R | p_prior | DC | DC per k$ | DC per 100 h | basis |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"] + [fm(r) for r in out] + ["", "## Foundations (required for every build, not ranked as discoveries)", ""] + ["- **%s** (%s, %s, ~$%d-%d, ~%d h): %s" % (n, a, t, cl, ch, h, nt) for n, a, t, cl, ch, h, nt in foundation] + ["",
      "## Honest reading", "- Almost every score is tiny because the priors are small and many modules are far weaker than published bounds (S 0.02-0.1: ALP, alpha drift, LPI home, Sorkin home, BAO reproduction, SLICHTER proxy).", "- Rows with S = 0.5 are exploratory: no published bound exists, so a clean null is a new (if weak) bound, but the chance that it is more than a systematic is small.", "- Data-only modules (no hardware) rank high per $ and per hour simply because they cost nothing; several are nulls already (SLICHTER proxy, CELESTIAL-LINEUP, BAO-ISOTROPY pending).", "- ANALOG rows (SAKHAROV-ANALOG, WALKER-DRIVE) score 0 for new physics by construction.", "- FRINGE rows (DRIVE-RESPONSE, LOCKSTEP, SHADOW-SEARCH, PULSAR-LINK, COSMIC-PUSH pre-arrival window, gyro-weight) carry the lowest priors.", "- Inputs R and p_prior are judgement; D and many S come from the twin JSONs (cited in the csv `source` column). The ranking changes if you change them; see `discovery_ranking.csv`."]
open(os.path.join(P, "DISCOVERY-RANKING.md"), "w").write("\n".join(md) + "\n")
t5 = ["# TOP-5 home tests for the first bench build ()", "", "Selected from the DISCOVERY-RANKING by combined index among home-tier rows (gravity and light first in ties). The FOUNDATION items (noise ledger with raw archive, blind injection, KNOWN-FAINT + TIDE-CAL, Sagnac demo) are built first and are not counted.", ""]
for k, r in enumerate(top5): t5.append("%d. **%s** (%s): DC %.2e; $%s; ~%d h. Basis: %s." % (k + 1, r["module"], r["axis"], r["DC"], format(int(r["cost_usd_mid"]), ","), r["build_hours"], r["note"]))
t5 += ["", "Notes: heat-cold modules are modifiers (use them to reduce systematics on the five). Nothing here claims a discovery chance beyond the table; a null on any of the five is the expected outcome."]
open(os.path.join(P, "TOP-5-HOME-TESTS.md"), "w").write("\n".join(t5) + "\n")
print([r["module"] for r in top5]); print([(r["rank_combined"], r["module"][:30], r["axis"], "%.1e" % r["combined"]) for r in out[:12]])
json.dump(top5, open(os.path.join(HERE, "twin-results", "top5.json"), "w"), indent=1, default=float)
