CONFIDENTIAL - TRADE SECRET OF the project

# NUCLEAR (PRIVATE, EXPORT-SENSITIVE) - STEP 4b RESULTS, 20 Nov 2026

Kept apart from every other file by design rule ("nuclear separate ofc"). **Site-level, balance-of-plant and non-safety-side items only; no reactor core, fuel, enrichment, weapons, reprocessing or plant-control detail is included or should ever be added.** Conceptual first-order models (A); the inventions appear only as enablers on public concepts; every public element is marked PUBLIC. Worst / middle / best = case parameters of each model. Nothing here is a safety analysis or a design basis.

Comparability: this step-4b model (s4n_nuclear.py) is a new, more physical model than the 19 Nov nuclear race, so baselines and units differ from those earlier tables and the two sets of numbers must not be compared line by line; the old baseline settings come out net-negative here in several items.

Improvement loop: grid refinement rounds with a plateau check; final round 5, last-round mean change 0.002% (max 0.03% on one metric hitting a constraint edge), plateau = True. Evaluations: N1 2,737,728, N2 153,664, N3 426,888, N4 1,538,656, N5 705, N6 39,204 (middle case).

## N1. Site steam extraction driving absorption cooling (net MWe-equivalent gained)

| Case | The baseline | Best public (no enablers) | Best with the enablers | Gain of enablers over public | Best enabler alone |
|---|---|---|---|---|---|
| worst | -0.062 | 0.963 (double-effect) | 1.134 | 18% | materials + coated tree / vein channels (1.030) |
| mid | -0.004 | 0.463 (triple-effect (public concept)) | 0.796 | 72% | heat to power on the reject heat (0.602) |
| best | -0.025 | 0.081 (double-effect) | 0.524 | 551% | heat to power on the reject heat (0.273) |

Enablers in the winner: materials + coated tree / vein channels, staged canal-and-lock levels, heat to power on the reject heat, pulsing + conduit pumps, Syldrun / sensing control. PUBLIC: absorption chillers (single/double/triple effect) and steam extraction are public practice; the gain is the combination (heat-to-power on the reject heat, staged levels, coated channels, pulsed pumps, Syldrun control). Heat-to-power on reject heat is the strongest single enabler. the baseline setting is net-negative in all three cases (infeasible as set), so the table compares against the best public configuration. The best case's public figure is small (0.08), which is why the percentage there is huge.

## N2. Ice / thermal store buffering data-centre cooling peaks (MWh-electric saved per day)

| Case | Baseline (MWh/day, per 1000 m3) | Best public: MWh/day, per 1000 m3 | Best with the: MWh/day, per 1000 m3 | Gain over public (per volume) | Best absolute saving (large volume) |
|---|---|---|---|---|---|
| worst | -2.20, -3.46 | 0.38, 0.49 (paraffin-class PCM (pu) | 0.53, 0.86 | 78% | 4.00 MWh/day in 25862 m3 |
| mid | -0.37, -0.59 | 1.01, 1.58 (paraffin-class PCM (pu) | 2.46, 2.35 | 49% | 6.08 MWh/day in 25862 m3 |
| best | 0.63, 0.99 | 1.32, 2.14 (paraffin-class PCM (pu) | 1.89, 3.05 | 43% | 6.93 MWh/day in 25862 m3 |

PUBLIC: ice and PCM thermal storage. The part: vacuum covers / materials (low heat gain) and pulsing pumps. Per-volume saving is the honest figure; the absolute best uses very large chilled-water volume.

## N3. Fibre sensing with hold-until-change reporting (non-safety, advisory; net $M per year, modeled)

| Case | Baseline | Best public | Best with the | Gain over public |
|---|---|---|---|---|
| worst | -6.54 | 1.54 | 1.60 | 3.9% |
| mid | -4.39 | 3.58 | 3.65 | 1.9% |
| best | -2.29 | 5.67 | 5.74 | 1.2% |

PUBLIC: distributed fibre sensing and report-on-change. The enablers (prism/optical link, pulsed change-only) add only a few percent over a good public design; most of the gain over the old baseline is simply a better operating point.

## N4. Heat-to-power cycles on site heat (efficiency and specific mass)

| Case | Public best eta (cycle) | The best eta | eta gain (pts) | Public lightest kg/kWe | The lightest kg/kWe | Mass gain |
|---|---|---|---|---|---|---|
| worst | 0.447 (supercritical CO2 Brayton (rec) | 0.447 | 0.00 | 6.3 | 5.9 | 5.6% |
| mid | 0.496 (supercritical CO2 Brayton (rec) | 0.508 | 1.13 | 5.3 | 4.3 | 19.8% |
| best | 0.521 (supercritical CO2 Brayton (rec) | 0.545 | 2.34 | 4.9 | 3.3 | 33.8% |

All cycles stay below Carnot (asserted). PUBLIC: supercritical CO2 Brayton, helium Brayton, organic Rankine. The enablers help mass (coated channels cut heat-exchanger mass, radiative film) more than efficiency.

## N5. Shielding mass trades (areal mass for the stated attenuation factors; generic materials)

| Case | Target | Public best (areal kg/m2, thickness) | With the materials | The saving |
|---|---|---|---|---|
| worst | gamma DF 100 + neutron DF 100 | 455 kg/m2, 46 cm | 455 kg/m2, 46 cm | 0.0% |
| worst | gamma DF 1000 + neutron DF 1000 | 683 kg/m2, 68 cm | 683 kg/m2, 68 cm | 0.0% |
| worst | gamma DF 10000 + neutron DF 1000 | 910 kg/m2, 91 cm | 910 kg/m2, 91 cm | 0.0% |
| mid | gamma DF 100 + neutron DF 100 | 535 kg/m2, 54 cm | 535 kg/m2, 54 cm | 0.0% |
| mid | gamma DF 1000 + neutron DF 1000 | 803 kg/m2, 80 cm | 803 kg/m2, 80 cm | 0.0% |
| mid | gamma DF 10000 + neutron DF 1000 | 1071 kg/m2, 107 cm | 1071 kg/m2, 107 cm | 0.0% |
| best | gamma DF 100 + neutron DF 100 | 589 kg/m2, 59 cm | 589 kg/m2, 59 cm | 0.0% |
| best | gamma DF 1000 + neutron DF 1000 | 884 kg/m2, 88 cm | 884 kg/m2, 88 cm | 0.0% |
| best | gamma DF 10000 + neutron DF 1000 | 1178 kg/m2, 118 cm | 1178 kg/m2, 118 cm | 0.0% |

The materials give little or no saving in this model (public layered shielding already wins). BAs is NOT credited: boron-10 burns up and swells under neutrons and arsenic activates (open test, no credit).

## N6. Plasma-facing wall heat-flux margin (conceptual, MW/m2)

| Case | Baseline | Public best | The best | Gain over public | Irradiated (60% conductivity): public / the |
|---|---|---|---|---|---|
| worst | 8.24 | 14.09 | 14.26 | 1.2% | 8.92 / 8.98 |
| mid | 10.41 | 17.87 | 18.51 | 3.6% | 11.40 / 11.66 |
| best | 12.77 | 22.00 | 23.47 | 6.7% | 14.14 / 14.73 |

The coated tree + helix channel adds 1-4% over a public swirl-tape tube. Flags: BAs not used (neutron sensitivity); Cu-diamond is also neutron-sensitive (copper transmutation, diamond amorphisation): open tests, no credit.

## Summary and honest limits

- Clear winners on this model: N1 (the enablers add about +18% / +72% / +551% net over the best public configuration in worst / middle / best, mostly heat-to-power on the reject heat) and N2 per volume (+78% / +49% / +43%). N3, N4, N5 and N6 are small edges (a few percent) or ties; N5 shows no saving.
- All values are first-order conceptual figures at site/balance-of-plant level; they are pointers for prior-art and licensing discussions, not engineering proof. Export-control review is needed before any of this leaves the private folder. Not mixed into any other catalog.

