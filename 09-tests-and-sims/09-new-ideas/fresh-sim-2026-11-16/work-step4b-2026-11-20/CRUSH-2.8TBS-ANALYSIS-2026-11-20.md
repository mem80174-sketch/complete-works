# How to crush the 2.8 : optical lanes needed to beat HBM4 per-stack bandwidth
20 Nov 2026, PT. Mode 600. Companion to BETTER-MATERIALS-PHYSICS-CHECK-2026-11-20.md. Model values (A); PUBLIC baselines marked PUBLIC. No claim text, no recipe.

## Plain answer

- **Can it be beaten?** On paper, yes. Bandwidth = lanes x rate per lane x wavelengths. TwinPath and HoldGate do not add bandwidth (TwinPath only shortens flight time), so the win must come from more, faster optical lanes than HBM4's 2048 electrical pins.
- **Mid (beat by 25%, 3.5 TB/s):** about 747 wavelength-lanes at 64 Gb/s each, 16 wavelengths per waveguide, so about 47 waveguides (498 lanes for reads alone).
- **Best (double it, 5.6 TB/s):** about 568 lanes at 128 Gb/s, 32 wavelengths per waveguide, about 18 waveguides.
- **Worst (today's shipping-class optical I/O, 32 Gb/s x 8 wavelengths, just beat by 10%):** about 1438 lanes and 180 fibres/waveguides. That is not practical.
- **Plausible?** The per-lane rates and wavelength counts are within PUBLIC demonstrations and roadmaps (32 Gb/s x 16 wavelengths is shown in 2025; 64-128 Gb/s x 16-32 is on public roadmaps). The optical link budget closes in all three cases. The hard parts are edge space, power, heat tuning, and the memory itself.
- **Buildable or testable by the owner?** Paper-only and software-sim-only for now (class T0 + T3). It needs a silicon-photonics foundry, microring modulators, germanium detectors, laser sources, and sub-micron fibre alignment. A home tabletop demo can only show the idea qualitatively (a prism splitting laser colours = WDM in spirit), not data rates.

## Lane table (worst / mid / best)

| Quantity | worst | mid | best |
|---|---|---|---|
| target TB/s (vs PUBLIC 2.8) | 3.08 | 3.5 | 5.6 |
| read-direction Tb/s needed (incl. coding overhead + heat derate) | 30.7 | 31.8 | 48.5 |
| write-direction Tb/s (50% of read) | 15.3 | 15.9 | 24.2 |
| Gb/s per wavelength-lane | 32 | 64 | 128 |
| WDM wavelengths per waveguide | 8 | 16 | 32 |
| total wavelength-lanes | 1438 | 747 | 568 |
| read lanes | 959 | 498 | 379 |
| waveguides / fibres | 180 | 47 | 18 |
| edge length needed, read side (mm) | 34.1 | 21.2 | 16.2 |
| link loss (dB) | 16.0 | 12.5 | 9.0 |
| received power (dBm, +10 dBm per lane launched) | -6.0 | -2.5 | 1.0 |
| detector sensitivity (dBm) | -10.0 | -9.0 | -7.0 |
| link margin (dB) | 4.0 | 6.5 | 8.0 |
| link energy (pJ/bit) | 5.0 | 2.0 | 0.6 |
| ring heater tuning (W) | 7.19 | 1.49 | 0.57 |
| total link power (W) | 237.2 | 97.0 | 44.2 |

## Main blockers (honest)

1. **Memory core, not the link, is the first wall.** The optical store (HoldGate) must actually source 3.5-5.6 TB/s. DRAM gets there with massive internal parallelism; an optical memory array at that rate is unproven. A safer route is optical links to standard memory dies, which is a PUBLIC research direction, so only the specific combination would be the.
2. **Edge space (shoreline).** Mid needs ~21.2 mm of edge for reads alone vs ~10-12 mm per HBM-class die edge. That means two or more edges, or vertical/through-the-stack optical coupling (the prism/pillar geometry is the relevant lever here). PUBLIC roadmap density: ~1.5 Tb/s/mm/direction.
3. **Power.** Link power alone is ~237.2 / 97.0 / 44.2 W (worst/mid/best). A memory stack's whole budget is in the tens of watts, so to really crush 2.8 the link must reach below ~1 pJ/bit (best case 0.6). PUBLIC optical I/O today is ~5 pJ/bit; the roadmap target is ~3.
4. **Heat tuning.** Silicon microrings drift ~0.07-0.1 nm per K (PUBLIC), so every ring needs a heater and a control loop. Next to an 85 C GPU/HBM this costs watts and fights the cooling. BAs or enriched c-BN under the photonics helps keep temperatures even, but does not carry bits.
5. **Optical alignment and insertion loss.** Hundreds of lanes into tens of waveguides need sub-micron coupling; each coupler costs 1-2 dB. The link closes in the model (margin 4 / 6.5 / 8 dB), but drops fast at 128 Gb/s, where detectors need more light.
6. **Modulator/detector speed.** 64-128 Gb/s per wavelength is demonstrated in labs and roadmaps (PUBLIC), but not yet at hundreds of lanes per package at low energy.
7. **Moving target.** The next HBM generations are planned to raise per-stack bandwidth further (PUBLIC roadmaps), so aim for the best case (~2x), not 1.1x.

## Testability (classes)

- **T0 (free, on the box, private):** link-budget, lane-count, power and thermal-drift sims like this one, plus a timing sim of HoldGate feeding the lanes.
- **T1 (home, qualitative only):** a glass prism splitting several laser-pointer colours shows the WDM idea; it proves nothing about Gb/s. Class 2 pointers only, never at eyes.
- **T3 (facility):** any real data-rate test (photonics foundry shuttle, lab bench with high-speed scope). Paper-only for the owner now; nothing is bought or submitted without the OK.

## PUBLIC references

- PUBLIC_HBM4: 2.8 TB/s = 22.4 Tb/s per stack, 2048 pins x >11 Gb/s (Micron)
- PUBLIC_Intel_OCI_gen1: 8 fibre pairs x 8 lambdas x 32 Gb/s NRZ = 2 Tb/s per direction, ~5 pJ/b (2024)
- PUBLIC_Ayar_TeraPHY_gen3: 8 ports x 16 lambdas x 32 Gb/s = 4 Tb/s per direction (OFC / Hot Chips 2025)
- PUBLIC_Intel_roadmap: 8 fibres x 16 lambdas x 128 Gb/s, ~1.5 Tb/s/mm/direction, 3 pJ/b target
- PUBLIC_silicon_ring_drift: ~0.07-0.1 nm/K resonance drift -> active heater tuning per ring

## No-misses audit (this add-on)

| Id | The words (verbatim, from master) | Where included |
|---|---|---|
| | "How to crush the 2.8?" | this file, all sections |
| |  | not in scope for this file (kill-switch design); routed back to the parent, nothing dropped |

Counts: 2 asks checked, 1 included here, 1 routed (kill-switch track), 0 wording mismatches.

## Max step-4 integration note 

This sizing is now part of the max step-4 run: CRUSH-2.8TBS-MAX-STEP4-SWEEP-2026-11-20.md sweeps every lane rate, WDM count, coupling geometry (incl. the pillar shapes) and die size, and adds the link power budget and the memory feed. Result: the mid lane plan above is buildable on paper but costs ~97 W, so inside a realistic budget mid does not beat 2.8 (1.75 TB/s); best does (5.0 TB/s with the store, feed-limited). Both files: model/pointer, not proof.
