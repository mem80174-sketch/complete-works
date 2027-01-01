# MAX STEP 4: all the things applied  -- prism home test, P2 thermal max, pocket store-up / speed-burst, and all AI / applicable things
20 Nov 2026, PT. Mode 600. Embedded in STEP4B-FULL-WRITEUP. Model values (A), worst/mid/best; PUBLIC marked. Model / pointer, not proof. optional-engineering options appear only as codes (C1-C5); their wording is in the sealed file and the neutral card menu.
**Reading note (fixed after - were logged):** 'P2' is the ~2500 W/m-K better-boron thermal-conductivity target (''; : 'Take P2 to max'). Section B1 (chip thermal stack with the 2500 target slot) is the INTENDED P2 result. Section B2 (PPA-2 Pykrete-X cold store) is kept only as a labelled secondary note, not the P2 answer.

## A. Prism home test (free ray-optics sim: Snell, Fresnel, Cauchy dispersion; 1440 setups per case)

- BK7 glass prism (PUBLIC): n = 1.5167, critical angle to air 41.25 deg, to water 61.51 deg.
- acrylic prism (PUBLIC): n = 1.493, critical angle to air 42.05 deg, to water 63.23 deg.
- water in a clear thin-wall box (the liquid-core idea as a prism): n = 1.3336, critical angle to air 48.58 deg, to water 88.23 deg.
- **worst:** best overall: BK7 glass prism (PUBLIC), right 45-90-45 (TIR face), back face water, red + green pointers, enclosure C1 (sealed), screen 0.5 m (TIR + colour split both shown: True). Best colour split: acrylic prism (PUBLIC), equilateral 60 (the triangle), phone white LED + slit at 2.0 m (34.88 mm spread vs 7.0 mm blur). Best all-free (no purchase): water in a clear thin-wall box (the liquid-core idea as a prism), equilateral 60 (the triangle), red + green pointers (2.43 mm spread).
- **mid:** best overall: BK7 glass prism (PUBLIC), right 45-90-45 (TIR face), back face water, red + green pointers, enclosure C1 (sealed), screen 0.5 m (TIR + colour split both shown: True). Best colour split: acrylic prism (PUBLIC), equilateral 60 (the triangle), phone white LED + slit at 2.0 m (34.88 mm spread vs 7.0 mm blur). Best all-free (no purchase): water in a clear thin-wall box (the liquid-core idea as a prism), equilateral 60 (the triangle), red + green pointers (2.43 mm spread).
- **best:** best overall: BK7 glass prism (PUBLIC), right 45-90-45 (TIR face), back face water, red + green pointers, enclosure none, screen 0.5 m (TIR + colour split both shown: True). Best colour split: acrylic prism (PUBLIC), equilateral 60 (the triangle), phone white LED + slit at 2.0 m (34.88 mm spread vs 7.0 mm blur). Best all-free (no purchase): water in a clear thin-wall box (the liquid-core idea as a prism), equilateral 60 (the triangle), red + green pointers (2.43 mm spread).
- **Plain read:** the TIR demo is strongest with a 45-90-45 glass or acrylic prism: air behind the back face bounces the beam (total internal reflection); a drop of water or the TS-M01 paste behind it lets the beam escape. A water-filled prism cannot show the bounce against water (critical angle ~88 deg). The colour split is clearest with a 60-deg prism and a phone white light through a slit at ~2 m. All free sim; the real demo is home-scale (class-2 pointers only, never at eyes). It shows the ideas, not data rates.

## B1. P2 (INTENDED): the ~2500 W/m-K target taken to max in the full chip thermal stack, every spreader x TIM x cooling x enclosure (240 combos per invention per case)

| Invention | Case | Baseline (Cu + paste + loop + box) C | Best closed-loop pick C | Pick | Best incl. open-loop flash C | Incl. UNPROVEN 2500 target C |
|---|---|---|---|---|---|---|
| HBM / prism optical-memory stack (TwinPath, HoldGate) hot spot | worst | 72.8 | 52.3 | enriched c-BN (PUBLIC, small crystals) / indium foil (PUBLIC) / the direct holes + aimable full-sphere nozzles / the egg / tight shell | 50.0 | 50.0 |
| HBM / prism optical-memory stack (TwinPath, HoldGate) hot spot | mid | 59.8 | 46.5 | CVD diamond (PUBLIC) / indium foil (PUBLIC) / the direct holes + aimable full-sphere nozzles / the egg / tight shell | 45.3 | 45.3 |
| HBM / prism optical-memory stack (TwinPath, HoldGate) hot spot | best | 55.3 | 43.3 | CVD diamond (PUBLIC) / liquid metal (PUBLIC) / the direct holes + aimable full-sphere nozzles / the egg / tight shell | 42.7 | 42.4 |
| CPU / core die | worst | 77.5 | 51.2 | enriched c-BN (PUBLIC, small crystals) / indium foil (PUBLIC) / the direct holes + aimable full-sphere nozzles / the egg / tight shell | 47.8 | 47.8 |
| CPU / core die | mid | 66.5 | 44.1 | CVD diamond (PUBLIC) / indium foil (PUBLIC) / the direct holes + aimable full-sphere nozzles / the egg / tight shell | 42.2 | 42.2 |
| CPU / core die | best | 62.2 | 40.7 | CVD diamond (PUBLIC) / the TS-M01 aligned paste / the direct holes + aimable full-sphere nozzles / the egg / tight shell | 39.7 | 39.3 |
| GPU die | worst | 86.9 | 55.2 | enriched c-BN (PUBLIC, small crystals) / indium foil (PUBLIC) / the direct holes + aimable full-sphere nozzles / the egg / tight shell | 50.9 | 50.9 |
| GPU die | mid | 75.0 | 46.4 | CVD diamond (PUBLIC) / indium foil (PUBLIC) / the direct holes + aimable full-sphere nozzles / the egg / tight shell | 44.1 | 44.1 |
| GPU die | best | 70.2 | 42.4 | CVD diamond (PUBLIC) / liquid metal (PUBLIC) / the direct holes + aimable full-sphere nozzles / the egg / tight shell | 41.2 | 40.6 |
| base / package board tray | worst | 71.6 | 48.1 | enriched c-BN (PUBLIC, small crystals) / indium foil (PUBLIC) / the direct holes + aimable full-sphere nozzles / the egg / tight shell | 46.5 | 46.5 |
| base / package board tray | mid | 66.8 | 42.8 | CVD diamond (PUBLIC) / indium foil (PUBLIC) / the direct holes + aimable full-sphere nozzles / the egg / tight shell | 42.0 | 42.0 |
| base / package board tray | best | 65.0 | 40.6 | CVD diamond (PUBLIC) / the TS-M01 aligned paste / the direct holes + aimable full-sphere nozzles / the egg / tight shell | 40.2 | 39.6 |
| power electronics hot spot (vehicle / Lifehaven / rocket avionics, GaN-class) | worst | 105.1 | 66.0 | copper (PUBLIC) / indium foil (PUBLIC) / the direct holes + aimable full-sphere nozzles / the egg / tight shell | 63.9 | 63.9 |
| power electronics hot spot (vehicle / Lifehaven / rocket avionics, GaN-class) | mid | 76.8 | 57.1 | CVD diamond (PUBLIC) / indium foil (PUBLIC) / the direct holes + aimable full-sphere nozzles / the egg / tight shell | 55.9 | 55.9 |
| power electronics hot spot (vehicle / Lifehaven / rocket avionics, GaN-class) | best | 67.9 | 50.4 | CVD diamond (PUBLIC) / indium foil (PUBLIC) / the direct holes + aimable full-sphere nozzles / the egg / tight shell | 49.8 | 49.5 |

**Plain read (P2 answer):** with the stack taken to max, the 2500 target is picked only in the best case and buys just 0.3-0.6 C over the best proven pick; in worst and mid it adds nothing over diamond / enriched c-BN. The die temperature is set by the TIM and the cooling, not the spreader: the direct holes + aimable nozzles with indium or liquid-metal TIM and a diamond (PUBLIC) spreader cut 13-29 C mid. So 'crushing' P2 in a chip means the cooling + TIM stack, and the 2500 crystal stays an unproven, low-leverage extra here (it may matter more in large-area or very high heat-flux uses not modelled here). Open-loop flash adds ~1-4 C more but spends coolant mass.

## B2. SECONDARY NOTE (not the intended P2): PPA-2 Pykrete-X cold store max (50 L module, every store x cover)

- **worst:** longest hold: plain ice (PUBLIC) + vacuum insulation panel 2.5 cm (PUBLIC): ~108.5 h; most cooling per kg: dry ice (PUBLIC; sublimation, vented) (571 kJ/kg, needs venting).
- **mid:** longest hold: plain ice (PUBLIC) + vacuum insulation panel 2.5 cm (PUBLIC): ~274.4 h; most cooling per kg: dry ice (PUBLIC; sublimation, vented) (571 kJ/kg, needs venting).
- **best:** longest hold: plain ice (PUBLIC) + vacuum insulation panel 2.5 cm (PUBLIC): ~886.2 h; most cooling per kg: dry ice (PUBLIC; sublimation, vented) (571 kJ/kg, needs venting).
- **Plain read:** plain or the fibre-ice (TS-M06) with the best cover holds longest (fibre-ice trades ~5-14% stored cold for strength); dry ice stores the most per kg but leaks faster because it is so much colder. Thermal bridges (lid, seams) dominate once the cover is good.

## C. Pocket store-up / speed-burst (the concept) on the optical link + store

- **worst:** sustained 1.235 TB/s. Best burst: 2.396 TB/s for ~6.7 s (5 g paraffin pocket (PUBLIC PCM, 200 kJ/kg), x3.0 power), then ~66.8 s recharge; cycle average 1.116 TB/s.
- **mid:** sustained 5.0 TB/s. Best burst: 7.5 TB/s for ~167.1 s (40 g pocket option C2 (sealed), x1.5 power), then ~208.9 s recharge; cycle average 5.0 TB/s.
- **best:** sustained 19.988 TB/s. Best burst: 19.988 TB/s for ~115.5 s (40 g pocket option C2 (sealed), x1.5 power), then ~96.2 s recharge; cycle average 14.537 TB/s.
- **Plain read:** pockets let the link run above its sustained power for seconds to minutes (mid: about 7.5 TB/s for ~2.8 minutes with a 40 g pocket), which beats 2.8 and even 5.6 **in burst only**. The average over a burst + recharge cycle cannot exceed what the cooling removes, so the sustained figure does not rise. Best case gains nothing from bursts because the store's bank count is its cap there.

## D. Apply to all AI and anything applicable (worst / mid / best)

| System | Case | Result | The things used |
|---|---|---|---|
| LLM inference accelerator, memory-bound decoding (tokens/s ~ bandwidth / bytes per token, PUBLIC roofline) | worst | x0.44 tokens/s vs HBM4-class | the optical store + pillar light-in + public optical levers |
| LLM inference accelerator, memory-bound decoding (tokens/s ~ bandwidth / bytes per token, PUBLIC roofline) | mid | x1.79 tokens/s vs HBM4-class | the optical store + pillar light-in + public optical levers |
| LLM inference accelerator, memory-bound decoding (tokens/s ~ bandwidth / bytes per token, PUBLIC roofline) | best | x3.00 tokens/s vs HBM4-class | the optical store + pillar light-in + public optical levers |
| AI GPU / training node outside-energy (earlier step-4 combine, AI16 GPU line) | worst | -32.7% outside energy (model) | the DC distribution, slow-down recovery, boost-only-when-worth-it, pendulum exchange |
| AI GPU / training node outside-energy (earlier step-4 combine, AI16 GPU line) | mid | -52.8% outside energy (model) | the DC distribution, slow-down recovery, boost-only-when-worth-it, pendulum exchange |
| AI GPU / training node outside-energy (earlier step-4 combine, AI16 GPU line) | best | -65.9% outside energy (model) | the DC distribution, slow-down recovery, boost-only-when-worth-it, pendulum exchange |
| AI datacenter rack / GPU board thermal (from B1, GPU die, closed-loop picks) | worst | die 31.7 C cooler (86.9 -> 55.2 C) | the direct holes + aimable nozzles, egg/tight enclosure; PUBLIC diamond spreader + indium TIM |
| AI datacenter rack / GPU board thermal (from B1, GPU die, closed-loop picks) | mid | die 28.6 C cooler (75.0 -> 46.4 C) | the direct holes + aimable nozzles, egg/tight enclosure; PUBLIC diamond spreader + indium TIM |
| AI datacenter rack / GPU board thermal (from B1, GPU die, closed-loop picks) | best | die 27.8 C cooler (70.2 -> 42.4 C) | the direct holes + aimable nozzles, egg/tight enclosure; PUBLIC diamond spreader + indium TIM |
| phone / edge AI burst (pocket store-up / speed-burst, 4 W SoC) | worst | 1.3x speed for ~562 s per 5 g pocket, then recharge | the pockets + TS-M05 scaffold |
| phone / edge AI burst (pocket store-up / speed-burst, 4 W SoC) | mid | 1.6x speed for ~562 s per 10 g pocket, then recharge | the pockets + TS-M05 scaffold |
| phone / edge AI burst (pocket store-up / speed-burst, 4 W SoC) | best | 2.0x speed for ~675 s per 20 g pocket, then recharge | the pockets + TS-M05 scaffold |
| robot / vehicle onboard AI (Optimus-class, Lifehaven): sustained compute in a sealed hot body | worst | +0% sustained compute availability (ASSUMED share, not derived) | the cooling family, pockets, energy scheduling |
| robot / vehicle onboard AI (Optimus-class, Lifehaven): sustained compute in a sealed hot body | mid | +5% sustained compute availability (ASSUMED share, not derived) | the cooling family, pockets, energy scheduling |
| robot / vehicle onboard AI (Optimus-class, Lifehaven): sustained compute in a sealed hot body | best | +12% sustained compute availability (ASSUMED share, not derived) | the cooling family, pockets, energy scheduling |
| AI safety / containment (Syldrun and all the AI) | worst | design only | the kill switch, dead-man, duress codes 1/4/7, Syldrun stack |
| AI safety / containment (Syldrun and all the AI) | mid | kill + dead-man + duress across all AI (designed) | the kill switch, dead-man, duress codes 1/4/7, Syldrun stack |
| AI safety / containment (Syldrun and all the AI) | best | same + C3 (sealed) | the kill switch, dead-man, duress codes 1/4/7, Syldrun stack |
| network switches / HPC (co-packaged optics class; OVERLAP flag B4) | worst | x1.0 optical I/O per watt (ASSUMED from the bandwidth study energy ratio, not derived) | the pillar light-in + public CPO directions |
| network switches / HPC (co-packaged optics class; OVERLAP flag B4) | mid | x1.3 optical I/O per watt (ASSUMED from the bandwidth study energy ratio, not derived) | the pillar light-in + public CPO directions |
| network switches / HPC (co-packaged optics class; OVERLAP flag B4) | best | x2 optical I/O per watt (ASSUMED from the bandwidth study energy ratio, not derived) | the pillar light-in + public CPO directions |
| power electronics (EV / vehicle / rocket avionics), from B1 | worst | hot spot 39.1 C cooler (105.1 -> 66.0 C) | the direct holes / nozzles + PUBLIC spreaders and TIM |
| power electronics (EV / vehicle / rocket avionics), from B1 | mid | hot spot 19.7 C cooler (76.8 -> 57.1 C) | the direct holes / nozzles + PUBLIC spreaders and TIM |
| power electronics (EV / vehicle / rocket avionics), from B1 | best | hot spot 17.5 C cooler (67.9 -> 50.4 C) | the direct holes / nozzles + PUBLIC spreaders and TIM |

Tokens/s uses the PUBLIC memory-bound roofline (decode speed ~ bandwidth / bytes per token), capped by compute headroom. Energy rows reuse the earlier step-4 combine (model). Rows marked ASSUMED are placeholders, not derived. PUBLIC parts: spreaders (diamond, c-BN, BAs), TIMs, PCM, roofline, co-packaged optics; the: the combinations, pockets/burst, cooling family, optical store, pillar light-in, scheduling, kill/dead-man/duress.

## Tests

Free sim/maths, all run: Snell critical angles, Fresnel reflectance, Cauchy dispersion ray trace (4320 setups), spreading-resistance thermal stack (all combos x 5 inventions x 3 cases), cold-store latent/leak balance, burst/recharge energy balance (cycle average checked against sustained), roofline. Home-scale (qualitative): the prism demo. Lab-only (flagged, not run): real Tj with any TIM/spreader stack, nozzle h on real hardware, PCM pocket cycling life, store and link burst behaviour on silicon, cold-store hold in a real module. Self-tests 9/9 pass.
