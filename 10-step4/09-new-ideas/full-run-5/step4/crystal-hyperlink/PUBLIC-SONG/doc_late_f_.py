#!/usr/bin/env python3
"""Docs for the COSMIC-SONG ... COSMIC-PUSH modules + captain's ranking. VIRTUAL-BENCH, WHAT-IFS, DETECTOR-BUILD, BUILD-ORDER, LEAK-LEDGER, WHAT-CHANGED, REFEREE-REPORT, BENCH-CHALLENGE, PREPRINT-OUTLINE. Twins/analysis only."""
import json
from pathlib import Path
P = Path(__file__).parent
vb = """
## LATE MODULES V (): twins and public-data analyses. Twins cannot prove physics; fringe is labeled; analog is "analog, not quantum".
**TIDE-CAL / SUN-DISTANCE / LPI-ANNUAL / CLOCK-MOVE / Sagnac / TUG-OF-WAR / COLD-CAROUSEL** (`tide_cal.py`, `lpi_clock.py`, `cold_carousel.py`, `tug_global_blob.py`). Exact tidal redshift: lunar 3.9e-17, solar 1.8e-17 (ratio 2.18, factor 1+k-h ~0.7 for a crust-fixed clock): at the 1e-17 floor of lab optical clocks, invisible to a home rig; TUG-OF-WAR is a calibration target (K1/O1 phases). SUN-DISTANCE flux 1/r^2 (+-3.3 percent perihelion to aphelion) needs >= 1 yr. LPI-ANNUAL home beta MDE ~115, lab 3e-7 projection. Sagnac Earth-rate demo is a calibration. COLD-CAROUSEL is a heat-cold modifier (noise control).
**SLICHTER-SEARCH** (`slichter_search.json`; public IU seismometer + pressure proxy, not IGETS). Triplet search in 4.6-6.0 h, surrogate nulls, inverse-noise-power weighted stack. Null (splitting-law p 0.77; per-line detectability ~0.2 nm/s2 in the proxy). Injection-recovery works after weighting. Not a limit on the inner core.
**COSMIC-SONG: BAO / SPARC** (`cosmic_bao.py`, `sparc_rar.py`, public DESI DR1/DR2 and BOSS DR12 tables, SPARC). BAO fundamental (sound horizon ~150 Mpc, Eisenstein 2005) shifted 64 octaves to 320.3 Hz as a public stem. Fit with rd formula (Aubourg 2015) and an approximate compressed CMB prior: DR2 BAO+CMB approx prefers w0-wa at 2.1 sigma (DESI's own is 3.1 sigma with full CMB; ours is an APPROXIMATION and is not a replication). SPARC RAR: cored/NFW halo fits beat MOND in chi2/BIC with free D, i, Upsilon (known debate; not a MOND refutation). AGN-jet feedback and DM-halo seeding are CONTEXT ONLY.
**BAO-ISOTROPY** (`celestial_lineup.py`). AP-ratio dipole Fisher forecast (dipole MDE 2.2 percent); per-cap measurements PENDING (needs NGC/SGC and sky-patch tables).
**CELESTIAL-LINEUP** (`celestial_lineup.py`). Earth orientation (IERS EOP: precession ~25,772 yr, 18.6-yr nutation, FCN ~430 d, Chandler ~433 d) and USGS quakes vs the tidal model: best local p 0.0042 over 42 trials, global ~0.18 (null). LOD semi-annual line is a known tide. The electron EDM has nothing to do with Earth's axial tilt (honesty note). LLSVP/Theia/polar wander are context.
**ELECTRIC-KEY** (`electric_key.py`). Public eEDM context (ACME 2018, Roussy 2023 4.1e-30 e cm) cited; a free electron at 2 kV/cm turns 1 fT E-odd B into ~3e-23 e cm (7 orders above the bound), so the home tier does only E-reversal systematics. Lab tier: spin + E-field + laser.
**SAKHAROV-ANALOG** (analog, not quantum). Hung, Gurarie & Chin 2013 Sakharov oscillations in a BEC; oil/Faraday tray ripple spacing under E-field or heat quench is an ANALOG demo only.
**BLIND-INJECTION** (`noise_blind.py`). Sealed key, published SHA-256, efficiency and false alarms measured before unblinding: 0 false alarms / 356 background trials; efficiency rises from 45 percent to 100 percent between 0.5x and 1x effective MDE. Big Dog (GW100916) is the precedent.
**NOISE-AS-SIGNAL / PULSAR-LINK** (`noise_blind.py`). Raw archive, PSD/Allan, variance lock-in (MDE 0.41 percent), Hellings-Downs template; veto-deletion destroys common-mode SNR (72 to 9.8), flagging keeps it (29). PULSAR-LINK real NANOGrav pair-correlation test PENDING (FRINGE; standard SMBH-binary background; ER=EPR unproven; no-signaling stated).
**DRIVE-RESPONSE / SHADOW-SEARCH / preferred-frame** (`noise_blind.py`, `shadow_search.py`, `preferred_frame.py`). FRINGE "hidden coupling". Sealed random schedule; lag scan; shielded/no-drive and swapped-role controls. A 1 kHz zero-lag response cannot be told from pickup (10 ns light time). No-signaling theorem stated; Sorkin triple-slit home floor ~6e-3 (detector nonlinearity). Preferred-frame sidereal test needs the AM-aware fit (naive fit gave a false 15 sigma); Tolman 1917 and Valentini cited as context.
**WALKER-DRIVE** (`walker_drive.py`). ANALOG template generator (assumed linear-response fingerprints, not an emergent walker sim: the nonlinear toy was unstable and was discarded). Coupled-template response z 17 at d = 3.0 (node-free); the lag estimate is ambiguous because the template oscillates; uncoupled and swapped controls are within ~2 sigma. Papatryfonos static Bell test is Phys. Rev. Fluids 9, 084001 (2024), numerical.
**LOCKSTEP** (`lockstep.py`). PLV alone cannot separate coupling from a common source (PLV 0.28 without transfer); the kick-to-phase transfer ratio does.
**COIL-LOOP** (generic coil loop, DC and AC; `walker_drive.py`). Joule heating vs Lorentz/MHD spin separated by odd-vs-even-in-current fits (odd 0.099, even 0.102 in the twin; null within 0.002); matched-power heater control required.
**GLOBAL-NET / BLOB-MAP** (`tug_global_blob.py`). 4 independent networks at 1 alarm/day, 60 s: ~5e-7 false coincidences/yr, but real networks share drivers (floor only). Schumann 7.83 Hz cavity mode is an ANALOG of a resonator, no energy-transfer claim. DUNE 1300 km dips ~33 km and T2HK 295 km ~1.7 km: accelerator beams cannot map LLSVPs (needs ~1.06e4 km baseline).
**COSMIC-PUSH** (`cosmic_push.py`). GW/GRB/flare event times as blind drive A; post-arrival lag scan 0 to +1 h (Dailey et al., Nat. Astron. 5, 150, 2021); PRE-arrival window is FRINGE; anchor GW170817 (GPS 1187008882.4, 40 Mpc ~130 Mly) and GRB 170817A ~1.74 s later. Look-elsewhere: 20 channels x 120 lag bins x 2 windows = 4800 (local z 5.0 for 3 sigma global, 6.4 for 5 sigma). Twin MDE at N=90 events: 0.53 bin-sigma per event (3 sigma global). **Real-data stack PENDING** (the box cannot reach GWOSC; GWTC-1 alone has 11 events).
**DISCOVERY-RANKING, TOP-5, LOOK-ELSEWHERE, PREREG-FREEZE (DRAFT, NOT posted)**: see `DISCOVERY-RANKING.md`, `TOP-5-HOME-TESTS.md`, `LOOK-ELSEWHERE.md` (11,013 trials excluding the ALP family; 5 sigma global needs local z 6.6), `PREREG-FREEZE-DRAFT.md`.
"""
(P/"virtual-bench/VIRTUAL-BENCH.md").open("a").write(vb)
wi = """
## Fingerprints added in the final pass (COSMIC-SONG ... COSMIC-PUSH)
- **BAO sound-horizon note**: 320.3 Hz stem with baryon-loaded odd harmonics, public context only.
- **Slichter triplet line** at the splitting-law frequencies beyond the surrogate null (proxy data): none seen.
- **Walker fingerprint templates F1-F7 (ANALOG)**: F1 zero-lag common-mode, F2 delayed oscillatory response at a lag set by distance, F3 odd-in-drive sign flip, F4 variance (not mean) modulation, F5 lockstep with transfer ratio ~1, F6 response that survives shielding, F7 response that tracks sidereal time. Each has a twin amplitude (assumed) and a pickup-mimic.
- **COSMIC-PUSH**: post-arrival stack excess at a fixed lag across several channels (FRINGE if the lag scales with distance); PRE-arrival excess (FRINGE, almost certainly selection or time-of-day systematics).
- **Hidden-coupling lag signature** (DRIVE-RESPONSE): response that appears at a lag consistent with a finite speed and disappears under shielding; zero-lag response is pickup until the light-time resolution is better than the baseline.
- **Odd-vs-even in coil current**: odd part magnetic (spin), even part Joule heat; any song-locked change in the even part beyond the matched-power heater is a leak first.
"""
(P/"WHAT-IFS.md").open("a").write(wi)
db = """
## Late add-ons V (): COSMIC-SONG ... COSMIC-PUSH
| item | note | price |
|---|---|---|
| two oscillators or two fiber arms for DRIVE-RESPONSE / LOCKSTEP, random-schedule driver, GPS-PPS | tier 1-2 | ~$100-250 |
| triple-slit mask, laser pointer, photodiode with linearity check (Sorkin) | tier 1 | ~$100-250 |
| generic coil loop, bench supply, matched-power non-inductive heater control | tier 1 | ~$80-200 |
| E-reversal electrodes (low-voltage) + electrometer for the systematics check | tier 1-2 | ~$50-150 |
| oil/Faraday tray for SAKHAROV-ANALOG (analog) | tier 1 | ~$80-200 |
| public-data modules (BAO, SPARC, SLICHTER, CELESTIAL, COSMIC-PUSH) | data only | $0 |
Lab / partner (names only): optical lattice clock pair, NV pair, atomic-magnetometer network station, eEDM-class experiments.
"""
(P/"DETECTOR-BUILD.md").open("a").write(db)
bo = """
## Late additions V (): TOP-5 first build
- **Foundations first**: raw archive + noise ledger, BLIND-INJECTION with sealed hashed key, KNOWN-FAINT + TIDE-CAL, Sagnac demo.
- **TOP-5 home tests** (see TOP-5-HOME-TESTS.md): ORIENTATION-FLIP, TIDE-CAL residual, oil laser lever, dark port, Sorkin triple-slit; gravity and light first; heat-cold = modifiers.
- **TIER-1/2**: DRIVE-RESPONSE, LOCKSTEP, COIL-LOOP, E-reversal systematics; **data-only**: SLICHTER, CELESTIAL, BAO, SPARC, COSMIC-PUSH (real data pending).
"""
(P/"../BUILD-ORDER.md").resolve().open("a").write(bo)
L = P/"digital-twins/LEAK-LEDGER.json"; D = json.load(open(L)); ck = {k: "not run" for k in D["checks"]}
def add(name, ch, model, note, status="PENDING-BENCH"):
    D["entries"].append(dict(name=name, channel=ch, known_model=model, known_value=None, unexplained_residual=None, uncertainty=None, z=None, above_threshold=False, status=status, note=note, checks=dict(ck)))
n0 = len(D["entries"])
add("Slichter triplet lines beyond surrogate null", "SLICHTER-SEARCH (public proxy)", "seismometer noise, tides, pressure", "Null on proxy (p 0.77); not an IGETS result.", "PUBLIC-DATA-NULL")
add("quake syzygy excess vs tidal stress", "CELESTIAL-LINEUP", "tidal triggering (Ide et al. 2016)", "Best local p 0.0042 over 42 trials, global ~0.18.", "PUBLIC-DATA-NULL")
add("BAO w0-wa preference", "COSMIC-SONG", "LCDM, DESI collaboration fits", "Approx compressed CMB gives 2.1 sigma vs DESI 3.1 sigma: approximation, not replication.", "PUBLIC-DATA-CONTEXT")
add("RAR halo vs MOND chi2", "SPARC", "NFW/cored/MOND with D,i,Upsilon nuisance", "Halo fits beat MOND here; known debate.", "PUBLIC-DATA-CONTEXT")
add("BAO scale dipole / redshift evolution", "BAO-ISOTROPY", "LCDM isotropy, AP ratio", "Forecast only; per-cap measurements pending.", "PENDING-DATA")
add("E-odd magnetic field in spin channels", "ELECTRIC-KEY", "leakage current, charging", "1 fT E-odd B = 3e-23 e cm for a free electron.")
add("oil/Faraday tray ripple spacing under E-field/heat quench", "SAKHAROV-ANALOG", "Faraday instability", "ANALOG, not quantum.")
add("noise-variance modulation locked to schedule", "NOISE-AS-SIGNAL", "thermal/1/f noise, drive pickup", "MDE 0.41 percent; flag-not-delete.")
add("excess cross-channel correlation beyond HD / zero-lag common mode", "PULSAR-LINK", "SMBH-binary background, common clock noise", "FRINGE; real NANOGrav test PENDING.", "PENDING-DATA")
add("response of B at lag after sealed drive of A", "DRIVE-RESPONSE hidden coupling", "EM/acoustic pickup, shared supply", "FRINGE; zero-lag not separable from pickup at 1 kHz.")
add("conditioned statistics under drive / Sorkin parameter", "SHADOW-SEARCH", "detector nonlinearity", "FRINGE; home floor ~6e-3.")
add("sidereal vs solar vs annual modulation of a drive response", "preferred-frame", "solar sidebands, seasonal envelope", "FRINGE; AM-aware fit needed.")
add("phase-lock beyond twin/noise model, transfer ratio", "LOCKSTEP", "shared bath, common source", "FRINGE; PLV alone insufficient.")
add("walker B trajectory vs lag after nudging A", "WALKER-DRIVE", "bath waves, boundary effects", "ANALOG, not quantum; template generator.")
add("odd-in-current vs even-in-current response", "COIL-LOOP", "Lorentz/MHD stirring, Joule heating", "Matched-power heater control required.")
add("GW/GRB/flare superposed-epoch stack, post-arrival and PRE-arrival", "COSMIC-PUSH", "selection, diurnal structure, trigger leakage", "FRINGE precursor window; real stack PENDING; flares are positive controls.", "PENDING-DATA")
add("tidal redshift Sun/Moon ratio 2.18, phases", "TUG-OF-WAR", "exact tidal potential, 1+k-h", "Clock at 1e-17 floor needed: lab/partner only.", "PENDING-PARTNER")
add("cross-network coincidence beyond independence", "GLOBAL-NET", "shared lightning/solar/quake drivers", "Floor ~5e-7 per year for 4 networks, not independent.", "PENDING-DATA")
json.dump(D, open(L, "w"), indent=1, default=float)
(P/"LEAK-LEDGER.md").open("a").write("\n## Late entries IV ()\n" + "\n".join(f"- **{e['name']}** ({e['channel']}): {e['status']}. {e['note']}" for e in D["entries"][n0:]) + "\n")
pc = P/"digital-twins/twin-results/pipeline_check.json"; pcd = json.load(open(pc))
pcd["_final_failures"] = dict(label="Honest failure/weak list after the final pass (every module twinned; failures listed, none hidden)", failing_or_weak=[
 "edge_amplifier: no amplification beyond the claimed bound",
 "prism_grid: 4-sigma blind salt MISSED (detects 75 percent at 5 sigma)",
 "sidereal fit without envelope term: false 15 sigma (naive fit fails; AM-aware fit passes)",
 "prediction-only (no estimator in the twin): twisted_light, sensor_band, water_cherenkov, feedback_cool, gold_layer, casimir, neutron Tier 4",
 "walker/Sakharov: ANALOG template, not an emergent simulation (nonlinear walker toy was unstable and was discarded)",
 "walker template lag estimate ambiguous (oscillating kernel)",
 "DRIVE-RESPONSE: zero-lag response cannot be separated from EM pickup at 1 kHz",
 "LOCKSTEP: PLV alone cannot discriminate; transfer ratio needed",
 "SORKIN home floor ~6e-3 is above the 2e-3 and 3e-5 published bounds",
 "BAO: approximate compressed CMB does not reproduce DESI 3.1 sigma (2.1 sigma)",
 "SLICHTER: proxy data only, null",
 "COSMIC-PUSH, PULSAR-LINK, BAO-ISOTROPY direction test: real-data legs PENDING (network access/data tables)",
 "first unweighted Slichter stack had no injection sensitivity (fixed by noise weighting)"])
json.dump(pcd, open(pc, "w"), indent=1, default=float)
add2 = lambda f, t: (P/f).open("a").write(t)
add2("WHAT-CHANGED.md", "\n##  final additions\nCOSMIC-SONG (BAO, SPARC), BAO-ISOTROPY, CELESTIAL-LINEUP, ELECTRIC-KEY, SAKHAROV-ANALOG, BLIND-INJECTION, NOISE-AS-SIGNAL, PULSAR-LINK, DRIVE-RESPONSE, SHADOW-SEARCH, preferred-frame, WALKER-DRIVE, LOCKSTEP, COIL-LOOP, COSMIC-PUSH, TUG-OF-WAR, GLOBAL-NET, BLOB-MAP twins; DISCOVERY-RANKING, TOP-5, LOOK-ELSEWHERE, PREREG-FREEZE draft; generic scrub of a leaked term in 8 older public files (text only, sha256 sets still verify); citation corrections (Papatryfonos 2024; Hung title; 'Perrin 2017' not verified).\n")
add2("REFEREE-REPORT.md", "\n##  final pass: referee view\n- All results are twins or public-data analyses; none is a discovery. Real-data legs pending: NANOGrav pairs, GW/GRB/flare stacks, BAO NGC/SGC.\n- BAO fit is approximate (2.1 vs 3.1 sigma); SPARC comparison depends on nuisance priors; SLICHTER is a proxy; ranking inputs p_prior and R are judgement.\n- Look-elsewhere: 11,013 trials (ex-ALP) so 5 sigma global needs local z 6.6.\n- Fringe modules are labeled; analog modules are 'analog, not quantum'.\n")
add2("BENCH-CHALLENGE.md", "\n##  final pass: challenge\nBuild the foundations, then the TOP-5; run the sealed-key BLIND-INJECTION rehearsal on real streams first; a result counts only after the global threshold in LOOK-ELSEWHERE and the replication-B rig.\n")
add2("PREPRINT-OUTLINE.md", "\n##  final pass: outline additions\nSection: DISCOVERY-RANKING method (DC formula, inputs, caveats); look-elsewhere across all modules; BLIND-INJECTION rehearsal; NOISE-AS-SIGNAL (flag-not-delete result); public-data nulls (Slichter proxy, celestial lineup); FRINGE appendix (hidden coupling, lockstep, COSMIC-PUSH).\n")
print(len(D["entries"]))
