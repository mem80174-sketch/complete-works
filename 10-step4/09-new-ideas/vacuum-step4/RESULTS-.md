# Step-4 run: suction, hard-vacuum and ionized-air zones in the cables and units

PRIVATE.. Sole inventor the project. Nothing filed, sent or paid. Secrets and nuclear: named only.

The words (verbatim, opening): "..." (the full text is in the all-words master).

## Plain summary

- **Worth it, if each zone is placed by job.** The three zone types do different things and cannot all sit in the same place:
  1. **Suction** (partial vacuum) moves air, coolant and carriers. Bulk flow, bursts and cooling go here.
  2. **Hard vacuum** has no air, so it cannot be ionized or cool by moving air. It is the best thermal insulator, so it keeps stores hot or cold. It also gives clean, dry, scatter-free light paths.
  3. **Ionized air** (ionic wind) moves air with no moving parts. It needs normal pressure, and ozone and arcing must be controlled.
- **Speed:**
  - For moving matter (coolant, carriers), pressure drops give 41 / 129 / 289 m/s. Flow is capped near the speed of sound when choked, so the "massive burst" is real for matter.
  - For light, a vacuum saves only about 0.03% of delay. The gain there is clean paths, not speed.
- **Energy:** pumping and ionizing cost energy (Z3: 1,667 / 200 / 14 W per 0.01 m³/s). The savings come from:
  - running bursts from a reservoir at low duty through the pocket-trigger modes;
  - zero-hold latch valves ;
  - ion wind replacing fans in dead spots;
  - vacuum insulation cutting store losses;
  - capped reuse of pump and ionizer heat.
  - There is no over-unity.
- **The control layer** runs the zone map with calculators whose rules are proved in Lean:
  - no high voltage in low-pressure zones (Paschen rule);
  - ozone limits;
  - the energy ledger.

## No-misses counts

- Messages checked: 2274 (through).
- Messages on vacuum, suction, ionizing, plasma, pneumatic or pressure topics: 17 (in the JSON).
- New knobs: 8. Pairs: 2512 (8 knobs × 270 rows, plus the 44 earlier knobs and core A, converter Z and the energy routes). Skipped: 0.
- Physics flags: 48 (the same 6 old rows that sound like free energy, × 8 knobs).

## Knobs

| Knob | What | Source |
|---|---|---|
| HVACSUCT | suction (partial vacuum) at one end or many points pulls air, coolant or carriers | "vacuum cleaners(" |
| HVACHARD | hard (space-type) vacuum zones: thermal isolation, clean light paths, no scatter or moisture | "space vacuums in others" |
| HVACZONE | zone map: placed suction, hard-vacuum and ionized zones along the chambers and paths | "proper places" |
| HVACION | ionized air (ionic wind / EHD, corona) moves air with no moving parts |  |
| HVACBURST | push-pull bursts and sustained flow (reservoir + valves/latches) | "massive burst or sustained travel" |
| HVACCOOL | cooling by suction-drawn and ion-driven airflow through chambers | "even cooling" |
| HVACREUSE | pump and ionizer heat and exhaust flow fed to the reuse methods (capped) | "reuse of excess methods" |
| HVACCTRL | control layer runs every zone with Lean-checked calculators (pressure, Paschen, ozone, energy ledger) | ; HSYLCTL1 |

## All materials in this run

- Gases: air, nitrogen, helium (light and highly conductive), and the electrolysis hydrogen. Hydrogen in suction zones is handled as an explosion risk, and the spark sources must be fenced off from it.
- Getters and seals: titanium, zirconium alloys, metal and ceramic seals.
- Electrodes: tungsten, silver-conditioned emitters, MnO₂ catalyst collectors.
- Linings: the heat spreaders and coatings.
- The sealed media and the nuclear class: named only.

## Sims (worst / mid / best; (A) = bracket, not data)

| Sim | Worst / mid / best | The counter |
|---|---|---|
| Z1 cooling in a hard vacuum: radiation only, 80 °C surface to 25 °C, ε 0.1/0.5/0.9 (W/m²) | 43 / 217 / 390 | use hard vacuum to HOLD heat (stores, light paths), not to cool |
| Z2 forced-air cooling for comparison, h 25/100/250 W/m²K (A), ΔT 55 K (W/m²) | 1375 / 5500 / 13750 | — |
| Z3 suction pump power P=QΔp/η, Q=0.01 m³/s, Δp 50/10/1 kPa, η 0.3/0.5/0.7 (A) (W) | 1667 / 200 / 14 | run bursts from a reservoir at low duty (pocket-trigger), latch valves hold with zero power |
| Z4 flow speed from pressure drop v=√(2Δp/ρ), Δp 1/10/50 kPa (m/s; above ~100 m/s compressible, capped near sound speed 343 m/s when choked) | 40.8 / 129.1 / 288.7 | speed matters for carriers/coolant, not light |
| Z5 light delay saved by a vacuum path vs air (n_air ≈ 1.00029) per metre | ~0.97 ps (0.029%) / same / same: negligible for speed; gain is clean, dry, scatter-free paths | — |
| Z6 ionic wind speed (public typical range, A) | ~1 m/s / ~2–3 m/s / ~5 m/s; electrical-to-flow efficiency low (≈1% class, A) | ion wind for fanless trickle and dead-spot flow; suction for bulk |
| Z7 air breakdown and arcing | ~3 MV/m at 1 atm (public) / partial vacuum lowers breakdown toward the Paschen minimum (~330 V in air) / risk: never run high voltage in partial-vacuum zones; ionize only at ~1 atm | zone map keeps HV out of low-pressure zones |
| Z8 ozone from corona | above limits without control (OSHA PEL 0.1 ppm) / MnO₂ / carbon catalyst, positive corona, pulsed voltage (public) / the converter-Z catalytic body as the ozone destroyer | converter Z catalyst |
| Z9 ledger | useful flow work ≤ pump + ionizer input / recovered heat ≤ unused remainder / no over-unity (Lean) | — |

**Reading the cooling numbers.** Z1 vs Z2: in a hard vacuum a surface sheds only 43–390 W/m², against 1,375–13,750 W/m² for forced air. Cooling must use suction or ion-driven air, or liquid; hard vacuum is for holding heat.

## Lean

- `Vacuum.lean` has 18 theorems, all clean. New ones:
  - flow work ≤ pump + ionizer input;
  - no gas means no convection;
  - the zone rule: low pressure means high voltage is off;
  - a burst never exceeds the reservoir charge.

## Best combinations (curated by judgment)

1. **Zoned super cable (#264 / #265):**
   - hard-vacuum light chambers (clean paths, insulation);
   - a suction coolant chamber with suction at several points;
   - ion-wind trickle flow in dead spots at normal pressure;
   - zero-hold latch valves between zones.
2. **Burst carriers:** a reservoir charged slowly by the pump, then released in pocket-trigger bursts through latch valves to push carriers, coolant slugs or cleaning pigs. Ledger capped.
3. **Vacuum-insulated stores:** battery packs (#269), thermal stores (media B, sealed) and own-power cubes (#267) held at temperature with less loss.
4. **Ozone destroyed in converter Z's catalytic body;** pump and ionizer heat feed the reuse cascade (capped).
5. **Spark (#268) and latches (#270):** spark measuring in a vacuum zone (cleaner spectra), and a thermal snap latch that releases a vacuum burst. No high voltage or spark in hydrogen or low-pressure zones.

## Prior art (generic search terms only)

| Area | References | Overlap |
|---|---|---|
| Ionic wind cooling for electronics | US 12,660,119 (Ventiva PCB ionic air mover); US 2023/0010514 | HIGH |
| Ozone control in ion wind | US 2002/0195951 (MnO₂ collectors); US 6,897,617 (pulsed voltage); silver-conditioned emitters (TREA grant) | HIGH |
| Suction moving fibres or cables through ducts | US 6,614,962; US 18/205,332 (vacuum reservoir); US 5,781,685; US 2002/0122654 | HIGH |
| Evacuated tube transport | US 5,950,543 (also mentions communication cables and vacuum insulation) | HIGH |
| Zoned suction, hard vacuum and ion wind inside one multi-chamber computing cable or unit, with Paschen-safe placement, latch valves, pocket-trigger bursts and capped reuse | none found | not found (counsel should search deeper) |


## add-on: foams of every kind and the foaming-soap-pump principle (applied to all)

The words (verbatim): ""

| Knob | What | Source |
|---|---|---|
| HFOAMSOLID | solid foams: closed- and open-cell polymer, open-cell metal (Cu, Al), ceramic and carbon foams, aerogel-like foams; clear, translucent or opaque; layered or graded mixes | "clear or not or combos" |
| HFOAMPUMP | the foaming-soap-pump principle: metered air plus liquid pushed through mesh screens makes bubble cells on demand; surfactant make-ups | "foaming hand soap concepts... principles n make ups n mats" |
| HFOAMLIQ | liquid foams for sealing, cleaning, damping, fire suppression and light diffusion in ~1 atm zones | |
| HFOAMLINE | foams lined or filled with the pieces (spreaders, coatings, the sealed media named only) | lining + |

| Sim | Worst / mid / best | The counter |
|---|---|---|
| Fm1 insulation k, public typical (W/m·K): polymer closed-cell / aerogel / vacuum panel with foam or silica core | 0.04 / 0.015 / 0.005 | foam-core panels in hard-vacuum zones (claim 97) |
| Fm2 open-cell metal foam with coolant: relative density 3–12% (public, US 2023/0025921) | gain OPEN for the parts | in suction zones with coolant (claim 98) |
| Fm3 foaming pump: expansion (air:liquid) 5 / 10 / 20 (A) → liquid per foam volume | 20% / 10% / 5% | less liquid for sealing, cleaning and fire suppression (Lean foam_liquid_le) |
| Fm4 liquid foam in hard vacuum | bubbles burst | collapse | rule: liquid foams only at ~1 atm (Lean liquid_foam_zone) |
| Fm5 wet foam near ionizer | arcing / tracking risk | keep apart | zone map |
| Fm6 foam as coolant itself | low k (mostly gas) → poor | — | use foam to insulate, seal, damp and diffuse; cool with metal foam plus liquid |

- **Findings:** foams are worth adding everywhere for insulation, sealing, damping, light diffusion and less liquid used.
  - Liquid foams themselves are poor coolants. Cooling foams are open-cell metal foams with liquid flowing through them.
  - Clear or translucent aerogel-like foams diffuse the spark or test light evenly. They are not used in signal paths, because they scatter.
- **Prior art:** metal-foam cold plates and heat exchangers (US 6,397,450; US 2023/0025921; WO 2020/168012); foaming pumps with air, liquid and mesh (US 9,962,723; US 10,537,905). All HIGH alone. What is the is the placement by zone in the cables and units, with the zone rules.
- **Lean:** now 20 theorems, all clean.

## Sealed
- Bracket values (Q, Δp, η, h, ion-wind speeds) are optional choices C10–C11 in SEALED-OPTIONAL-CHOICES-.md.

