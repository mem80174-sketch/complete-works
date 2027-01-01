#!/usr/bin/env python3
"""Appends WATER-CHERENKOV, TWISTED-LIGHT, SENSOR-BAND, HYDRAULIC-MAGNIFIER, VETO and Tier 4 (names only) to docs, and adds ledger entries (new modules + bug-fix oddities)."""
import json
from pathlib import Path
P = Path(__file__).parent; TR = P/"digital-twins/twin-results"; J = lambda n: json.load(open(TR/n))
W, TL, SB, HM = J("water_cherenkov.json"), J("twisted_light.json"), J("sensor_band.json"), J("hydraulic_magnifier.json")
d = list(W["detectors"].values()); co = list(W["coincidence"].values())
vb = f"""
## WATER-CHERENKOV (cosmic-muon channel next to CosmicWatch) `digital-twins/water_cherenkov.py`
Frank-Tamm: d2N/dx dlambda = 2 pi alpha z^2/lambda^2 (1 - 1/(beta^2 n^2)); cos(theta_c) = 1/(beta n) gives **{W['cone_angle_deg']:.1f} deg** in water (n = 1.333). Yield {W['photons_per_cm_300_600nm_beta1']:.0f} photons/cm (300-600 nm), {W['photons_per_cm_350_550nm']:.0f}/cm (350-550 nm) for beta = 1. Muon threshold beta > 1/n = 0.75: kinetic energy {W['thresholds']['muon_KE_MeV']:.0f} MeV (p = {W['thresholds']['muon_p_MeV_c']:.0f} MeV/c), electron {W['thresholds']['electron_KE_MeV']:.2f} MeV (so K-40 gamma Compton electrons are a background). A 30 cm cube tank: mean chord {W['mean_chord_cm']:.1f} cm, ~{W['mean_photons_per_muon']:.0f} photons per muon, {W['muon_rate_through_top_per_s']:.0f} muons/s through the top. With a diffuse (Tyvek-like) liner a single 6 mm SiPM sees ~{d[0]['mean_pe_per_muon']:.1f} pe per muon (marginal: {d[0]['muon_efficiency']*100:.0f}% at >= 4 pe); 4 SiPM summed ~{d[1]['mean_pe_per_muon']:.0f} pe ({d[1]['muon_efficiency']*100:.0f}% at >= 5 pe, but {d[1]['accidental_rate_per_s']:.2f}/s dark accidentals); a 2 inch PMT ~{d[2]['mean_pe_per_muon']:.0f} pe ({d[2]['muon_efficiency']*100:.0f}% at >= 3 pe, negligible accidentals; ~1 kV, tier 2, enclosed). Coincidence with a 25 cm2 CosmicWatch paddle 8 cm under the tank (geometric fraction {W['paddle_geometry_fraction']*100:.1f}%): {co[1]['true_coincidence_per_hour']:.0f} true/h (4 SiPM), {co[2]['true_coincidence_per_hour']:.0f}/h (PMT) with ~{co[1]['accidental_per_hour']:.3f} accidental/h, versus {co[1]['single_channel_noise_per_hour']:.0f}/h of single-channel dark noise: the coincidence removes the SiPM noise (this is the REVEAL rule, accidental = 2 rA rB W). Use: muon clock, veto/tag for rig triggers, calibration. Water must be pure; liner is not ring-imaging.

## TWISTED-LIGHT (optical vortex A/B) `digital-twins/twisted_light.py`
Spiral phase plate (step lambda/(n-1) = {TL['optics']['spiral_phase_plate_step_um_per_l']:.2f} um per unit l at 532 nm), q-plate (q = 1/2 gives l = +-2 for circular polarization) or printed fork hologram (first-order efficiency ~10% binary amplitude, ~34% binary phase, ideal blazed ~100%). LG ring: l = 1 ring radius {TL['beam_rows'][1]['ring_radius_mm']:.2f} mm, dark core {TL['beam_rows'][1]['dark_core_radius_mm_1pct']*1e3:.0f} um, peak irradiance {TL['beam_rows'][1]['peak_irradiance_W_m2']:.0f} W/m2 vs {TL['beam_rows'][0]['peak_irradiance_W_m2']:.0f} for the same-power Gaussian (1 mW, 1 mm waist). A/B/C design: plain, +l, -l with identical optics, power and ring irradiance; B minus C isolates OAM sign at identical heating (a sign-odd residual is the candidate); B minus A also contains the known intensity-profile thermal difference. OAM torque on an absorbing 50 um particle at 1 mW: l hbar per photon = {TL['torque_on_absorbing_particle'][0]['torque_Nm_1mW_fully_absorbed']:.1e} N m per unit l (spin ~1e-4 rad/s), comparable to Brownian rotation: ~{TL['torque_on_absorbing_particle'][0]['time_for_5sigma_s']/3600:.1f} h per 5 sigma at l = 1, ~{TL['torque_on_absorbing_particle'][2]['time_for_5sigma_s']/60:.0f} min at l = 5. Expect a null; a hit means optics asymmetry or polarization first (swap and flip the plate; flip q-plate handedness). Refs: Allen 1992; He 1995; Marrucci 2006. **Particle analog:** electron vortex beams (Uchida & Tonomura, Nature 464, 737 (2010); Verbeeck, Tian & Schattschneider, Nature 467, 301 (2010)).

## SENSOR-BAND note `digital-twins/sensor_band.py`
Cutoff wavelength = 1239.84 nm eV / E_g: Si (1.12 eV) ~{SB['table']['Si photodiode']['cutoff_nm']:.0f} nm (response collapses above ~1000 nm), InGaAs (0.74 eV) ~{SB['table']['InGaAs (standard)']['cutoff_nm']:.0f} nm (extended ~{SB['table']['InGaAs (extended, x=0.82)']['cutoff_nm']:.0f} nm), Ge ~{SB['table']['Ge photodiode']['cutoff_nm']:.0f} nm. In the HEAT-LAYER light sweep use Si up to ~1000 nm and **InGaAs or a thermopile for the 1064-1550 nm bins** (Si is blind at 1450 nm). UV only at hobby/eye-safe power: UV-A LED (365-395 nm), interlocked enclosure, UV-blocking eyewear, no UV lasers; keep eye-plane exposure within published guidelines (ICNIRP UV-A; verify).

## HYDRAULIC-MAGNIFIER (Pascal area-ratio displacement amplifier) `digital-twins/hydraulic_magnifier.py`
Pressure is equal and the volumes are equal, so displacement ratio G = A1/A2. Twin (20 cm2 input, 50 mL of 20 cSt oil, 10 cm capillary, assumed wall compliance and 1 mm3 of trapped air, 2 um readout floor): viscous resistance R = 8 mu L/(pi r^4) grows as G^2, so the RC corner falls as 1/G^2; fluid inertia adds a Helmholtz resonance. Best input-referred noise at 72 Hz is at G ~ {HM['best_gain_72Hz']}, which partly relies on the resonant boost (Q of a few); at the 34 s lock-in period G ~ {HM['best_gain_lockin']} is usable until the thermal-expansion floor (beta (V/A1) dT, independent of G: 12 nm per 0.5 mK for a 2.5 cm effective column). Trapped air compliance rivals the oil's compressibility: degas and fill under vacuum. A thin low-V/A1 layer and a temperature-stabilized reservoir are the real limits, not the gain. See `hydraulic_magnifier.png`.

## Tier 4 (partner licensed lab): tests named only
Cf-252 decay-constancy under the song lock-in; NEUTRON-TRANSMISSION through a sealed oil tray with the song on/off; NEUTRON-INTERFEROMETRY (COW 1975 precedent) with tilt-and-subtract, orientation flip and a test-mass swap A/B. Precedents: COW 1975; Werner et al. 1979 (Earth rotation); chameleon limits Lemmel et al. 2015, Li et al. 2016; atom-interferometer alternative Hamilton et al. 2015; short-range Jenke et al. 2014. These would run only at an NRC-licensed facility (for example a university reactor laboratory or a national laboratory) under its own safety case. Public files carry no source, flux, dose, shielding or handling numbers and no acquisition guidance; twin numbers are sealed. The home rig stays KCl-only (consumer-safe).
"""
(P/"virtual-bench/VIRTUAL-BENCH.md").open("a").write(vb)
(P/"WHAT-IFS.md").open("a").write("""
- **Muon-linked excess** (WATER-CHERENKOV): rig events that track the muon tag (tank x paddle coincidence) within the pair window; kill: tag-independent, or tracks tank temperature or SiPM dark rate.
- **OAM-sign-odd response** (TWISTED-LIGHT): B minus C (+l vs -l, same intensity) differs; kill: tracks plate swap, flip, or q-plate handedness, or polarization.
- **Hydraulic-gain artifact** (HYDRAULIC-MAGNIFIER): any apparent signal that scales with G faster than the readout/G law or follows reservoir temperature is expansion, bubbles or wall creep.
- **Tier 4 (partner lab, names only):** decay-rate or transmission modulation under the song lock-in; gravity-phase residual after tilt-and-subtract; composition-dependent (test-mass swap) phase. Existing limits: decay constancy ~1e-3-1e-4, chameleon and short-range neutron/atom-interferometer bounds. A twin predicts far weaker sensitivity; a hit means a systematic until replicated at a second facility.
""")
(P/"DETECTOR-BUILD.md").open("a").write("""
## Late add-ons II ()
| item | note | price |
|---|---|---|
| WATER-CHERENKOV: 30 cm tank, pure water, diffuse liner, 4 SiPM 6x6 mm + amplifier + 30 V bias | tier 1 (low voltage) | ~$150-250 |
| 2 inch PMT + ~1 kV supply, enclosed and interlocked | tier 2 | ~$300-600 |
| TWISTED-LIGHT: spiral phase plate or printed fork hologram or q-plate; 532 nm green laser (class 2/3R, eyewear) | tier 1-2 | ~$30-300 |
| SENSOR-BAND: InGaAs photodiode (1 mm) or thermopile for IR bins | tier 1 | ~$15-60 |
| HYDRAULIC-MAGNIFIER: bellows/diaphragm 20 cm2, glass capillary, degassed oil, reservoir | tier 1 | ~$40-80 |
Tier 4 (partner licensed lab): no home hardware and no sources; public files name the tests only.
""")
(P.parent/"BUILD-ORDER.md").open("a").write("""
## Late additions II ()
- **TIER-1:** SENSOR-BAND (InGaAs or thermopile for IR bins; UV-A hobby power only), WATER-CHERENKOV with SiPM array + CosmicWatch coincidence (REVEAL), HYDRAULIC-MAGNIFIER (degassed, thermally stabilized), TWISTED-LIGHT A/B/C with a printed plate or spiral phase plate.
- **TIER-2:** PMT tank (~1 kV, enclosed), q-plate, laser-lever at hydraulic gain.
- **TIER-3 (lab only):** electron-vortex-style analogs (describe), ring-imaging Cherenkov.
- **TIER-4 (partner licensed lab, tests named only):** Cf-252 decay-constancy under the song lock-in; NEUTRON-TRANSMISSION through a sealed oil tray with song on/off; NEUTRON-INTERFEROMETRY (COW 1975 precedent) with tilt-and-subtract, orientation flip, test-mass swap A/B, an atom-interferometer partner as an alternative (Hamilton 2015). Run only by an NRC-licensed facility under its own safety case. No source, flux, dose, shielding or handling numbers appear in public files. The home rig stays KCl-only.
""")
# ledger
L = P/"digital-twins/LEAK-LEDGER.json"; D = json.load(open(L)); ck = {k: "not run" for k in D["checks"]}
def add(name, ch, model, status, note, val=None):
    D["entries"].append(dict(name=name, channel=ch, known_model=model, known_value=val, unexplained_residual=None if status.startswith("PENDING") else 0.0, uncertainty=None, z=None, above_threshold=False, status=status, note=note, checks=dict(ck)))
add("inverted-oil tables identical (vbh1)", "virtual-bench inverted layer", "viscosity argument and g were not applied by the first solver", "EXPLAINED", "Root cause: the first solver ignored viscosity in the damping term and used the same g; the exact-step solver (vbh2/vbh3) gives different tables and a Kapitza-like g scaling. Kept as a lesson: assert tables differ when parameters differ.")
add("echo-box TR contrast non-monotonic", "virtual-bench echo box", "heavy-tailed single-seed peak/sidelobe ratio", "EXPLAINED", "Single-seed contrast is heavy-tailed; reported as mean +- sd over >= 20 seeds with a robust (median) contrast.")
add("still-point = pressure null, not velocity null", "HEAT-LAYER twin", "antiphase pair nulls p; particle velocity is ~2x a single source", "EXPLAINED", "Use the in-phase pair for a velocity null (flows) and antiphase for a pressure null (droplet trapping).")
add("moonlight shutter artifact template", "LUNAR", "heating >> radiation pressure by ~1e5", "PENDING-BENCH", "Anything tracking the shutter is thermal/light.")
add("heat-spot excess motion", "HEAT-LAYER", "Marangoni 1.5 mm/s, plume 2.3 mm/s, photophoresis ~4 um/s per mW", "PENDING-BENCH", "Excess over the sum of known terms only.")
add("excess sidebands at mode overlap", "MULTI-ECHO", "thermo-optic dominant coupling", "PENDING-BENCH", "Detune a mode: a real coupling disappears.")
add("decay-rate fractional change", "DECAY-CONSTANCY", "Poisson 1.2%/6 h, 0.23%/week at 30 cps", "PENDING-BENCH", "Dummy counter, radon, temperature controls.")
add("accidental/echo pairs", "REVEAL + VETO", "2 rA rB W; 20% glitch echoes", "PENDING-BENCH", "Fixed-gap pair rule plus aux veto; test veto channels for signal safety.")
add("environmental glitch list", "VETO-CHANNELS", "seismic/mains/light/pressure/magnetic couplings", "PENDING-BENCH", "Log aux channels on every run (LIGO-style).")
add("muon-tagged rig events", "WATER-CHERENKOV x CosmicWatch", "muon rate ~1/cm2/min; coincidence by geometry", "PENDING-BENCH", "Events that track the muon tag are cosmic; remove or study separately.")
add("OAM sign-odd response (+l vs -l)", "TWISTED-LIGHT", "same intensity and heating for +-l", "PENDING-BENCH", "Check plate swap, flip, handedness, polarization.")
add("hydraulic gain-dependent drift", "HYDRAULIC-MAGNIFIER", "beta (V/A1) dT independent of G; trapped-air compliance", "PENDING-BENCH", "Degas; log reservoir temperature.")
add("Si photodiode blind above 1100 nm", "SENSOR-BAND", "E_g = 1.12 eV", "EXPLAINED", "A zero response at 1450 nm is the band edge, not a null result; use InGaAs or thermopile.")
D["entries"].append(dict(name="Tier 4 licensed-lab tests", channel="partner lab", known_model="named only; numbers sealed", known_value=None, unexplained_residual=None, uncertainty=None, z=None, above_threshold=False, status="PENDING-PARTNER", note="Residuals from any partner-lab run enter this ledger with the same checks.", checks=dict(ck)))
json.dump(D, open(L, "w"), indent=1, default=float)
M = P/"LEAK-LEDGER.md"; M.open("a").write("\n## Late entries ()\n" + "\n".join(f"- **{e['name']}** ({e['channel']}): {e['status']}. {e['note']}" for e in D["entries"][17:]) + "\n")
print(len(D["entries"]))
