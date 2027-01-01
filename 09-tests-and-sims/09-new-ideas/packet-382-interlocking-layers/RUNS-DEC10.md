# #382 interlocking lamella layers RUNS, Dec 10, 2026

Run (America/Los_Angeles). Scripts and numbers:../released-four-dec10/runs_dec10_four.py, tiers_dec10_four.py, RUNS-RESULTS.json, TIERS-RESULTS.json.

## Walks from where the owner started
The owner started at the meteorite pattern and "try all shapes and possibilities".
- **Orientation sets 1 to 6 (DERIVED):** worst / best sliding resistance 0, 0.7071, 0.866, 0.9239, 0.9511, 0.9659. Gains fall after 4 sets; 4 matches the meteorite's four plane families.
- **Shapes (PUBLIC geometry), wall per cell at equal area, perimeter / root area:** triangle 4.559, square 4.0, hexagon 3.7224.
- **In-plane stiffness over solid (PUBLIC relations, Fleck et al. 2010), triangulated / hex comb ratio:** relative density 0.01: 2222.2222; 0.02: 555.5556; 0.05: 88.8889; 0.1: 22.2222; 0.2: 5.5556; 0.3: 2.4691.
- Old item sim of Dec 4 (thin coat 0.9999 vs encase 0.99005 transmission; insulated heat leak 0.3 vs 10.0) came from Nov 22 words on coatings and is not used in this packet.

## Cross-combinations
| Combo | The linking words | Result | In the packet |
|---|---|---|---|
| #382 x #383 | "in the layers could contain ... batteries or anything"  | hex grid fill 0.9069 vs square 0.785398 (+15.4701 %) | 6.4, claim 9 |
| #382 x #384 | "flush water ... filter to drink"  | triangular cells +13.975 % wall vs square, hexagonal -6.94 % | 6.4, claim 10 |
| #382 x ship family #391-#394 (unfiled) | "Hexagon shaped flood compartments or hexcomb"  | same shape numbers; no hull load run | 6.4, claim 8 |
| #382 x frame / engine | "... the engine"  | no load case in the words; not computed | 6.5, claim 11 as structure |
| #382 x PPA-17 power-cube walls | the filed honeycomb nesting | packing as above | 6.5 |
| **#382 x #386 (report only, #386 not edited)** | #386 plus and plus-with-X arms; this item's orientation sets | a 6-arm shaper at 60 degrees (3 directions) gives worst / best coverage 0.866, between the plus (4 arms, 0.7071) and plus with X (8 arms, 0.9239) | for the #386 worker |
| #382 x PN-9C | none direct | not computed | not added |

## Six tiers, 16 configurations
Performance = worst-direction in-plane stiffness over solid at relative density 0.1. Cost and speed are ASSUMED index weights.
| Tier | Pick | Performance | Cost | Custom | Max import reliance |
|---|---|---|---|---|---|
| 1 cheapest-best | 3 sets at 60 degrees; carbon steel | 0.0333 | 3 | 2 | 13 % |
| 2 cheapest-fastest | hex comb; carbon steel | 0.0015 | 2 | 1 | 13 % |
| 3 cheapest-fastest-best | 3 sets at 60 degrees; carbon steel | 0.0333 | 3 | 2 | 13 % |
| 4 cheapest-best, U.S. supply | 3 sets at 60 degrees; printed polymer | 0.0333 | 3 | 2 | 0 |
| 5 cheapest-fastest, U.S. supply | hex comb; printed polymer | 0.0015 | 2 | 1 | 0 |
| 6 cheapest-fastest-best, U.S. supply | 3 sets at 60 degrees; printed polymer | 0.0333 | 3 | 2 | 0 |
| Ceiling | 3 or 4 sets, tie on stiffness; 4 sets add sliding isotropy 0.9239 | 0.0333 | | | |

**U.S. weak points:** titanium 100 %, aluminum 60 %. Carbon steel (13 %) and polymers avoid them.

## Leftovers to watch (exact gaps)
- Square grid off-axis stiffness taken as the same order as a hex comb (ASSUMED); not exact.
- Sliding model is geometric (sum of sines); no friction, tab height or pull-out load run.
- Trapped-ion tie-in : held for counsel, not run.
- Frame and engine load cases: no inputs in the words.

## v2 (Dec 10, 2026, after): material version added, no new simulation
project approved adding the material version.
- No new run. Every number in 6.8 is a published value with its source in 6.11; none is derived, assumed or measured here.
- Leftovers to watch (exact gaps): (1) the natural cooling rates (about 100 to 10,000 degrees C per million years, S1) cannot be matched by a furnace, so a furnace-made iron-nickel pattern is finer; plate widths for such a pattern are not given in the sources found. (2) The cooling-rate window for plates in titanium differs between sources (S8: above 410 degrees C per second martensite; S12: 10^3 to 10^5 K/s with a 740 degrees C preheat still gave basket-weave); the preheat explains it in S12 but this was not tested. (3) No source found for plate spacing in steel by cooling rate; S7 gives grain sizes (30, 55, 100 um) and fractions only. (4) Hybrid of microstructure and lamella set angles (claim 17) has no sim; it is a geometric statement only. (5) Possible benefits are directions to test, not results.
- Trade-secret guard: sealed, private and trade-secret folders were read to learn what stays out; nothing from them was copied. 7-word overlap check of the v2 text against those folders: 0 hits.

## v3 (Dec 10, 2026, after): leftovers reviewed and partly fixed
Backup of v2: backups/pre-v3-20261210-174536/
- Claim 20: re-checked S8 abstract (OSTI record): above 410 degrees C per second fully martensitic; massive transformation between 410 and 20 degrees C per second, gradually replaced by Widmanstatten alpha with decreasing rate. Claim 20 narrowed to below 20 degrees C per second. Claim 19 now excludes martensite or massive structure.
- Sim for claim 17: runs-v3/sim_claim17.py and sim_claim17_coupled.py, results in the JSON files beside them. Analytic model, assumptions ASSUMED (see spec 6.9.1). Nothing built or measured.
- Steel spacing: one more search found S13 (Fong and Glover 1984), which measured sideplate spacings at 721, 731, 741 and 752 degrees C, but no spacing value was readable. No steel spacing number added.

### Leftovers to watch after v3 (earlier leftovers kept; exact gaps)
- v1 leftovers (kept): square grid off-axis stiffness assumed; sliding model geometric; trapped-ion tie-in held for counsel; frame and engine load cases.
- v2 (1) Fe-Ni furnace plates finer than natural: kept. Gap: no published plate width for a furnace-made iron-nickel pattern found; spec now says finer, without a width. Buddhue 1948 and Goldstein 1970/1983 plate widths not in the records read.
- v2 (2) titanium cooling-rate window differs between sources: partly fixed. Gap kept: S9 calls about 100 degrees C per second martensite, while S8 calls 410 to 20 massive; neither reports a rate between 10 and 20; S12 (Ren 2026) reports basket-weave at a quoted 10^3 to 10^5 K/s with a 740 degrees C preheat, which the furnace window does not cover. Claim 20 stays below 20 degrees C per second, inside the range both S8 and S9 support.
- v2 (3) steel plate spacing by cooling rate: kept. Gap: no readable published spacing value; S13 gives only the temperatures 721, 731, 741 and 752 degrees C. Run plan added to spec 6.8.3.
- v2 (4) claim 17 angles: sim run. Gap kept: the model shows matched angles give fewer plate crossings for cracks along the lamellae (three sets 1.732051 matched vs 2.000000 at 30 degree offset; four sets 2.414214 vs 2.613126 at 22.5 degree offset), so offset angles may be better for that crack path. Not verified; assumptions unverified. Claim 17 kept as a geometric option.
- v2 (5) benefits are directions to test: kept.

## v4 (Dec 10, 2026, after): specific dependent claims and modeled gap ranges
Backup of v3: backups/pre-v4-20261210-175159/. Scripts: runs-v3/model_v4.py, runs-v3/model_v4_holds.py; outputs in model_v4_results.json and model_v4_holds.json beside them. All model outputs are MODELED or ASSUMED, nothing built or measured.
- New claims 23 to 32 (offset angles; titanium 0.1 to 10 degrees C per second; Ti-6Al-4V 1065 degrees C for 1 hour; additive preheat above 700 degrees C; electron-beam 740 degrees C with alpha laths about 1.9 um; steel grain size above 30 um (assembly and method); iron-nickel 5 to 18 percent and 27.7 percent nickel; near-beta casting 1620 degrees F with 100 to 500 degrees F per hour). Every one depends on claim 1 (through claim 13) or on claim 19 (which presses the layers to lock), per the rule that public settings are limits of the combination only.
- Model outputs (exact) are in spec 6.8.6: Fe-Ni full width at 56 degrees C per million years 1.2997425 mm and at 338 degrees C per million years 0.5290454 mm; at furnace rates 0.0134114 um (1 degree C per minute) down to 0.0001731 um (100 degrees C per second); steel thickness at 1 degree C per second 7.972092 um (window A) and 27.30302 um (window B).

### Leftovers to watch after v4 (all earlier leftovers above are kept; exact gaps and near-misses)
- Near-miss, Fe-Ni model: the meteorite-rate widths (1.2997425 and 0.5290454 mm) land inside the published classes of S2 (0.5-1.3 and 0.2-0.5 mm), but the diffusivity is iron self-diffusion extrapolated from 900-1100 degrees C to 450-700 degrees C (ASSUMED), a plus or minus 5 percent change of Q moves the 56 degrees C per million years half width from 0.2640427 to 1.6012924 mm, and no published pairing of rate and class was read. Gap: the Goldstein 1965 Fe-Ni interdiffusion values (S15 says measured data follow them) were not read.
- Gap, Fe-Ni furnace: model gives plates of nanometres (0.0017314 um full width at 1 degree C per second; 42.94431 nm after 1000 hours at 600 degrees C). So an engineered meteorite-type pattern at furnace rates is not supported by this model; claims 14, 30, 31 name only the phase, sets and nickel content, not a width. Open: faster-diffusing routes (phosphorus-bearing alloys, 3 to 10 fold per the NASA abstract), hot working, or different alloys not modeled.
- Gap, steel spacing: no published spacing-by-rate value; S13 values not readable; S16 gives only one 3-D sideplate size at 7 degrees C per second. The modeled thickness brackets S16 (3.013168 um window A, 10.31957 um window B versus 6.15 and 7.05 um published heights) but the window is assumed. Spacing = twice thickness is assumed.
- Gap, steel grain size: the growth model cannot reproduce the grain-size effect of S7 (17 of 18 cases reach half the grain). Needs a nucleation model.
- Near-miss, titanium window: claim 24 uses the tested end points about 0.1 and about 10 degrees C per second; no published rate between 10 and 20 degrees C per second, and S9 names about 100 martensite while S8 names 410 to 20 massive.
- Near-miss, additive preheat: claim 26 (above 700 degrees C) rests on a background statement in S12 cited from another paper; the tested value is 740 degrees C only. The 10^3 to 10^5 K/s in S12 is also cited there from another source.
- Near-miss, nickel basis: S2 and S5 write percent without a basis; weight basis assumed in claims 30 and 31. 27.7 percent is above the natural octahedrite range of S2.
- Claim 23: model says offset angles give more crossings for cracks along lamellae (3 sets: 1.732051 matched, 2.000000 at 30 degrees; 4 sets: 2.414214 vs 2.613126 at 22.5 degrees); unverified.
- Spec still contains short verbatim quotes of the notes from v1/v2 (sections 4, 6.4, 6.5 and 6.8 intro). None were added in v3 or v4. Left in place; parent to decide.

## Quote fix 
Per the rule (no verbatim quotes of the informal notes in specifications), every verbatim quote of the notes in the specification was replaced by a plain technical paraphrase with the same meaning. No new matter was added and no claim text changed. Backup before the edit: backups/pre-quotefix-20261210-175750. Quotes of filed applications and of published source titles were kept.

## Support text and exact figures 
Spec-only edit for the cross-run proposals in CROSS-RUN-BATCH1-DEC10.md. No claim or abstract text changed. Backup before the edit: backups/pre-v4b-support-20261210-181054. Exact figures replace the rounded cell-wall and fill figures in 6.4 (13.975352847738897, 6.939514089790033, 0.9068996821171089, 0.7853981633974483). New support text in 6.4 (pulse sharing in battery and capacitor layers, cooled contactor layers, recovered water in flood compartments) and 6.5 (heat-making host jacket). Spec pages 19 (unchanged), claims 32 and abstract (148 words) unchanged. Nothing built or measured; modeled values are labelled MODELED, SIM or ASSUMED in the text.
