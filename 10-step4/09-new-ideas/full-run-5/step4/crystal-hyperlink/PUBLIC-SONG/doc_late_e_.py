#!/usr/bin/env python3
"""EXTRA-FORCES + HEAT-CONTROL docs, WHAT-IFS, DETECTOR-BUILD, BUILD-ORDER, LEAK-LEDGER."""
import json
from pathlib import Path
P = Path(__file__).parent; TR = P/"digital-twins/twin-results"
ef = json.load(open(TR/"extra_forces.json")); hc = json.load(open(TR/"heat_control.json"))
vb = """
## EXTRA-FORCES (ALP spin coupling, scalar-DM alpha drift, sidereal/annual modulation, CSL heating) `digital-twins/extra_forces.py`
**1. ALP spin coupling / GNOME cross-check.** Afach et al. 2021 (Nat. Phys. 17, 1396) searched a month of GNOME data (optical magnetometers, ~100 fT/rtHz) for domain-wall (topological-defect) ALP signals and found nothing significant; CASPEr (Budker et al. 2014, PRX 4, 021030) proposes NMR of polarized nuclei at the Larmor frequency. Twin: a home fluxgate (assumed 10 pT/rtHz) carries 1e-4 of the information of one GNOME sensor and its 5-sigma-global narrowband threshold is 1.3 pT (1 h, 3.6e5 bins, local z 5.55), 0.29 pT (1 day), 0.058 pT (30 days), always 100x worse than a GNOME-class sensor. It cannot add to the network. Its role is the cross-check: a home pseudo-field excess must be checked against the public GNOME stations over the same UTC window; an ALP signal at amplitude seen at home would be many sigma there, so coincident silence there means local origin or a different coupling (electron spin in the sample vs the valence-proton nuclear spin GNOME senses). No coupling limit is claimed.
**2. Scalar DM / drifting alpha.** Kennedy et al. 2020 (PRL 125, 201302) compared a Sr lattice clock, a 124 K silicon cavity and a hydrogen maser (not Rb); the ratios have ~1e-16-class stability. A liquid-droplet WGM cavity has a fractional temperature sensitivity of 2.5e-4/K, so with a Rb reference the twin's oscillating delta-alpha/alpha MDE is ~7e-8 (1 mK control, 30 d) to 7e-10 (10 uK): many orders above the published limits. Use: a differential null against an optical cavity on the same bench, not an alpha measurement.
**3. Sidereal vs solar vs annual.** Sidereal day 23 h 56 m 4 s. KEY: the sidereal frequency (1 + 1/365.24 per day) is exactly the UPPER SIDEBAND of a solar-day term with an annual envelope. A fit without an envelope term makes a 30% seasonal envelope on a solar term 100x the noise into a FALSE sidereal amplitude of 15 sigma; an AM-aware fit (equal sidebands, locked phases) returns 0.03 at zero and recovers 0.3, 1.0, 3.0 as 0.301, 1.004, 3.001 over a year of hourly data, MDE 0.107 sigma_sample (1.41x the nuisance-free value). Below ~90 days, or sampling once a day at the same clock time, the sidereal term is not separable. Preferred: a turntable at a non-solar rate and demodulation at that rate (Herrmann et al. 2009, PRD 80, 105011). Annual-orbit term = flag only (seasonal environment).
**4. CSL collapse heating.** Vinante et al. 2016 (PRL 116, 090402): no excess heating of a mK cantilever, dT <= 2.5 mK (95%). Twin: coherent small-body upper-scale power P = (3/4) hbar^2 lambda M/(m0^2 rc^2): 0.5 mm drop 3.5e-24 W (standard lambda 2.2e-17/s, rc 100 nm) or 1.6e-15 W (Adler enhanced 1e-8); 30 um droplet 7e-28 / 3e-19 W; dT 2e-20 / 1e-11 K (drop) against 1 mK-1 uK thermometry: at least ~16 orders below at the standard rate and ~7-8 orders at Adler's rate. The bench can only log song-locked heating residuals, a leak (laser absorption, viscous dissipation, evaporation) until shown otherwise.

## HEAT-CONTROL (optical cooling, thermal diode and cloak, thermoacoustics, flames, Leidenfrost, nuclear spin temperature) `digital-twins/heat_control.py`
**1. Optical cooling (lab).** Laser Doppler cooling (Rb Doppler limit 146 uK): vacuum atoms, named only, not an oil analog. Anti-Stokes optical refrigeration (Epstein 1995; Seletskiy 2010, Yb:YLF to ~155 K): twin (Yb:YLF-like ASSUMED absorption) 1.4% net cooling per incident W at the best pump (1030 nm, 1 cm single pass), so a 1 mW heat spot needs ~0.07 W of class-4 pump: lab tier; scattered 1 um light heats the oil more.
**2. Thermal diode and cloak.** Chang et al. 2006: rectification 1.7-6.9% in the twin for opposite k(T) slopes of +-1 (assumed) at 10-40 K; home MDE ~1e-3 (two thermistors). Schittny et al. 2013 cloak: coated-cylinder solution gives zero external dipole at k_shell/k_matrix = (r2^2+r1^2)/(r2^2-r1^2) = 1.667 (numeric scan 1.646); a 10% shell error leaves 19% of the uncloaked distortion; steady conduction only (not an oil convection result).
**3. Thermoacoustics.** Rijke tube (L 0.5 m, 343 Hz open-open; heater in the lower half, best near L/4; Rayleigh criterion). Stack pumping: T1 = p1/(rho cp) = 0.83 mK/Pa: 1.7 mK at 100 dB, 0.17 K at 140 dB (stack max 0.33 K); statistical MDE 0.06 mK in 1 h with 0.5 mK thermistors; limit is systematics. Two-way lock-in: swap stack orientation/drive phase, require the sign to flip.
**4. Flames.** Tyndall sensitive flame (1867), coupled candles (Kitahata et al. 2009, J. Phys. Chem. A 113, 8164). Forced locking of a 10 Hz flicker: R = 0.02 / 0.38 / 0.99 at 0 / 0.2 / 0.5 rad/s at 0.05 Hz detuning; song/spin/light modulation is a candidate only if it survives sham, no-song and draught-shield controls (acoustic and draught forcing are KNOWN effects). Coupling parameters ASSUMED. Home: ONE small candle pair, supervised, on a separate stable table, no oil or solvent within ~1 m, extinguisher at hand, snuffed after; larger flames and oil combustion = lab tier in a hood.
**5. Leidenfrost.** Lubrication scaling (Biance 2003): vapor gap 60-72 um, lifetimes 11-18 s (1 mm) to ~40-60 s (2-3 mm) at 250-400 C (right order); ratchet self-propulsion (Linke et al. 2006, PRL 96, 154502) on a saw-tooth plate; A/B silent vs song, lifetime and speed vs plate-temperature drift. Home: water only on a covered hot plate with splash guard; OIL drops lab tier in a hood only (hazard), named only.
**6. Nuclear spin temperature (lab).** Purcell & Pound 1951 (negative spin temperature by field reversal, LiF). Proton P = 3.4e-6 at 1 T, 1.7e-10 at 50 uT; a 50 Hz rotation is equivalent to ~1.2 uT (P 4e-12): below any bench NMR floor; tied to SPIN-MAG as a partner-lab T1/spin-temperature test with and without rotation; named only.
"""
(P/"virtual-bench/VIRTUAL-BENCH.md").open("a").write(vb)
wi = """
## Fingerprints added at the end of the session (EXTRA-FORCES, HEAT-CONTROL)
- **Sidereal (23 h 56 m) residual that survives the AM-aware fit** (every channel) and **annual term differing between co-located channels**; kill: solar sideband, seasonal envelope, once-a-day sampling, single site.
- **Home-magnetometer narrowband excess** with GNOME public stations silent over the same UTC window: local artifact or a different coupling; with GNOME also showing it: the interesting case (no home weight).
- **Frequency-ratio modulation of the droplet cavity vs a Rb reference** beyond thermal/humidity/reference drift (differential null vs an optical cavity).
- **Song-locked excess heating of drop or carousel particle** beyond laser absorption, viscous dissipation, evaporation; any CSL reading is >=7-16 orders below the floor.
- **Song/spin/light-locked flicker synchronization** (candle pair; phase-locking R) beyond sham, no-song and draught controls; coupled-pair in/anti-phase transition shift at fixed distance.
- **Thermal rectification or cloak leakage that changes with the song** beyond temperature drift; **song-locked thermoacoustic temperature difference with sign flip on stack-orientation swap**.
- **Song-locked Leidenfrost lifetime or ratchet-speed shift** (A/B silent vs song) beyond plate-temperature drift; **spin-temperature relaxation change with rotation** (lab).
"""
(P/"WHAT-IFS.md").open("a").write(wi)
db = """
## Late add-ons IV (): EXTRA-FORCES and HEAT-CONTROL
| item | note | price |
|---|---|---|
| EXTRA-FORCES: 3-axis fluxgate (e.g. Bartington class) in mu-metal can + 24-bit logger + GPS-PPS | tier 2 | ~$300-1200 |
| turntable at a non-solar rate for the sidereal control (reuse SPIN turntable) | tier 1 | in SPIN |
| HEAT-CONTROL: two thermistor probes, 1 mK, + insulated bar pair for the thermal diode | tier 1 | ~$60-150 |
| thermal cloak: copper ring + PDMS/foam block, thermal camera (MLX90640) | tier 1 | ~$60-120 |
| thermoacoustic stack: acrylic resonator tube, ceramic stack, 2 speakers, hearing protection | tier 1-2 | ~$80-250 |
| Rijke tube: 0.5 m metal tube, stainless gauze heater (low-voltage, guarded) | tier 1-2 | ~$40-100 |
| candle pair on a separate stable table, photodiode, fire extinguisher, metal tray | tier 1 (supervised) | ~$40-80 |
| Leidenfrost: covered hot plate with splash guard, thermocouple, saw-tooth aluminum plate | tier 1-2 (water only) | ~$80-250 |
Tier 3-4 / lab only, named: laser Doppler cooling (vacuum, laser table), anti-Stokes optical refrigeration (Yb:YLF + class-4 laser), larger flames and oil combustion (hood, extinguisher, fire controls), oil Leidenfrost, nuclear spin temperature (partner NMR lab), GNOME-class optical magnetometer.
"""
(P/"DETECTOR-BUILD.md").open("a").write(db)
bo = """
## Late additions IV ()
- **TIER-1:** sidereal control = turntable demodulation (reuse SPIN), thermal diode (thermistor pair), thermal cloak (thermal camera), thermoacoustic stack with sign-flip, candle pair (supervised, away from oil), Leidenfrost with water on a covered plate.
- **TIER-2:** fluxgate in mu-metal + GNOME-window cross-check, Rijke tube, ratchet plate, droplet WGM vs Rb reference as a differential null.
- **TIER-3 / lab:** laser Doppler cooling, anti-Stokes optical refrigeration, larger flames and oil combustion (hood), oil Leidenfrost (hood), optical-magnetometer network station.
- **TIER-4 (partner lab, names only):** nuclear spin temperature (Purcell-Pound), CSL-sensitivity cantilever class (Vinante), atom-clock/cavity comparisons (Kennedy).
"""
(P.parent/"BUILD-ORDER.md").open("a").write(bo)
L = P/"digital-twins/LEAK-LEDGER.json"; D = json.load(open(L)); ck = {k: "not run" for k in D["checks"]}
def add(name, ch, model, note, status="PENDING-BENCH"):
    D["entries"].append(dict(name=name, channel=ch, known_model=model, known_value=None, unexplained_residual=None, uncertainty=None, z=None, above_threshold=False, status=status, note=note, checks=dict(ck)))
n0 = len(D["entries"])
add("sidereal amplitude after AM-aware fit; annual term", "every channel", "solar sidebands, seasonal envelope", "Naive fit gives a FALSE 15-sigma sidereal term from a 30% envelope; separate only after >=1 year or with a turntable at a non-solar rate; annual = flag only.")
add("home pseudo-magnetic-field excess vs GNOME public stations", "ALP spin coupling", "magnetic noise, mains, Schumann", "Home 100x worse than GNOME-class; cross-check role only; no coupling limit.")
add("frequency-ratio modulation droplet cavity vs Rb", "alpha drift", "thermo-optic 2.5e-4/K, humidity, reference drift", "MDE 7e-8 to 7e-10; differential null only.")
add("song-locked excess heating of drop/carousel particle", "CSL", "laser absorption, viscous dissipation, evaporation", "CSL prediction 7-16+ orders below floor; any residual is a leak first.")
add("candle-pair synchronization shift under song/spin/light", "flames", "acoustic/draught forcing, coupling d", "Needs sham, no-song and draught-shield controls; coupling parameters assumed.")
add("thermal rectification / cloak leakage change under song", "thermal diode/cloak", "k(T), drift", "Home MDE 1e-3 rectification; cloak steady conduction only.")
add("song-locked thermoacoustic temperature difference", "thermoacoustics", "speaker heating, convection, drift", "Sign must flip with stack-orientation swap; MDE 0.06 mK statistical.")
add("song-locked Leidenfrost lifetime/ratchet speed", "Leidenfrost", "plate-temperature drift, surface state", "A/B silent vs song randomized; water only at home; oil lab tier.")
add("spin-temperature relaxation with rotation", "nuclear spin temperature (lab)", "T1, field inhomogeneity", "Bench Barnett polarization 4e-12; partner-lab test only.", "PENDING-PARTNER")
json.dump(D, open(L, "w"), indent=1, default=float)
(P/"LEAK-LEDGER.md").open("a").write("\n## Late entries III ()\n" + "\n".join(f"- **{e['name']}** ({e['channel']}): {e['status']}. {e['note']}" for e in D["entries"][n0:]) + "\n")
print(len(D["entries"]))
