# JX-PPA-040 (#386 lanes) RUNS, Dec 10, 2026

Run on (America/Los_Angeles). Script: runs-dec10/runs_dec10.py. Full numbers: runs-dec10/RUNS-DEC10-RESULTS.json. USGS data files: runs-dec10/usgs/ (Mineral Commodity Summaries 2026, 2025 estimates).
Labels: PUBLIC = public physics or USGS data; DERIVED = arithmetic on public relations; SIM = model with ASSUMED inputs, swept worst / mid / best. Nothing was built or bench-tested. These numbers are not in the claims.
Worst / mid / best fill time constant (ASSUMED, same as the Dec 2 runs): 0.5 / 0.2 / 0.05 of one turn.

## T0. Gaps named in the gap ledger, and what happened to each
| Gap | Before | Now |
|---|---|---|
| Cross-check sim stopped at a time limit (walk not computed) | pointer only | G1 computed: in the filed text of 64/205,061 and 64/205,358 the words shaper, notch, comb, smooth zone, scraper or screed, rebuilt or reshaped lane, and self-filling lane each occur 0 times. 64/205,061 has wider 5, shoulder 4, squeeze 4, refill 3; 64/205,358 has refill 4. This matches the residual stated in the spec Background. |
| PARTIAL: tilts for gel, superfluid, plasma | physics open | Yield-stress gel now computed (G2, below). Superfluid (G3) and plasma (G4) now have public first-order numbers, but forming lanes in them by a moving shaper is still not modelled. Both stay PARTIAL and are leftovers to watch. |
| PARTIAL: all-media grid (8,640 cells physics-open) | physics open | Yield-stress gels are now closed by G2. Field-formed lanes keep the Dec 2 public bound: about 2,042 T^2/m for plain quartz, 0.032 T^2/m for iron-bearing powder. Superfluid, plasma and in-service reshaping of set solids are still open, and stay PARTIAL as leftovers to watch. |
| The messages not used in any sim:, | not referenced | ("Add it all to full run") is an instruction with no input; this run includes every #386 option. (eyes, tongues, nose) belongs to rows INV387-INV389 and gives no input to the lanes. |

**G2, yield-stress (Bingham) gel in a slot.** Public Buckingham-Reiner slot relation. Wide/thin flow ratio at the same pressure, gap ratio 2, with the thin-lane plug fraction walked 0 to 1.2: 0 -> 8.0; 0.1 -> 8.7014; 0.3 -> 11.0266; 0.5 -> 16.2; 0.7 -> 32.6872; 0.9 -> 204.4483; 1.0 and above -> the thin lane does not flow while the wide lane flows. The gap-ratio 1.25 and 3 rows are in the JSON. Reading: in a yield-stress gel the thin setting can hold the gel still while the wide setting flows. This supports claim 51 and is stronger than the Newtonian cube law.
**G3, superfluid helium-4.** Public Feynman critical velocity v_c = (hbar/(m d)) ln(d/a0): 0.146137 m/s at d = 1 um; 0.018267 m/s at 10 um; 0.002192 m/s at 100 um; 0.000256 m/s at 1 mm. This is an order-of-magnitude relation only. A thin lane allows faster dissipation-free flow.
**G4, plasma.** Public Debye length: from 2.351e-6 m (1 eV, 1e19 m^-3) up to 7.43394e-4 m (10 eV, 1e15 m^-3). Lanes of 1 mm and wider are several to hundreds of Debye lengths wide. Wall loss goes about as 1/width.

## T1. Walks from where the owner started, up to the best
- **W1, number of bars** (the owner started at "+x", one extra bar, "or more"). Completed rebuilds per turn are listed for k = 1 to 64 bars.
  - Two bars give 1.2449 / 1.5546 / 1.9866 times one bar (worst / mid / best).
  - Ceiling 1/tau: 2.0 / 5.0 / 20.0.
  - The first bar count where one more bar adds under 1 % is k = 8 / 12 / 23, giving 1.88 / 4.5135 / 16.2194. At k = 64 the values are 1.9845 / 4.9036 / 18.5158.
  - Best = more bars, up to the stop rule; the gain per bar keeps falling.
- **W2, pin levels** (the owner started at fixed teeth, which have 2 states). Mean width error, in thin-lane widths: 2 -> 0.49998; 3 -> 0.24999; 4 -> 0.16666; 8 -> 0.07143; 16 -> 0.03333; 32 -> 0.01613; 48 -> 0.01064; 64 -> 0.00794. The error first falls below 0.01 at 64 levels.
- **W3, prisms** (noted "1-4 or more"). With mid aspect 1 and 30 degrees:
  - 1 prism covers 0.4226 of the lane floor.
  - 2 opposed prisms cover 0.8453 for a straight lane.
  - A plus needs 4 prisms and a plus with an X needs 8 to reach 0.8453.
  - Prisms beyond 2 per lane direction add only redundancy.
- **W4, half arms added to a plus of 4 full arms** (each value is relative to the 4 full arms alone):
  - 2 half arms give 1.0202 / 1.0472 / 1.1141.
  - 8 half arms give 1.0426 / 1.1082 / 1.3625.
  - For comparison, 8 full arms give 1.1244 / 1.3027 / 1.8483. Full arms gain more per arm, and half arms stay a selectable option for zones.
- **W5, tilt, granular** (friction angle 30 degrees). The drag factor rises steadily: 1.0 at 0 degrees; 1.4534 at 10; 1.7321 at 15; 3.0 at 30; 6.4641 at 45; 19.7974 at 55. At 60 degrees tilt plus friction angle reaches 90 degrees and the wedge model diverges (992.391 at the 89.9 degree clamp), so the walk ends there. For a granular bed the best tilt is the lowest tilt that still cuts.
- **W6, dimples.** Stray light caught = packing x (1 - cos a)/2:
  - 45 degrees: 0.01464 / 0.04393 / 0.07322 / 0.10251 / 0.1318 at packing 0.1 / 0.3 / 0.5 / 0.7 / 0.9.
  - The maximum in the walk is 0.4108, at 85 degrees and packing 0.9.
  - Drag and clogging limit dimples in liquids and powders.
- **W7, self-fill vs groove depth.** Values are (deep groove, thin line) fill per cell vs flat ground, at repose 35 / 32 / 30 degrees:
  - The Dec 2 base, depth 8, reproduces: 1.6865 / 1.7791 / 1.8564 (thin line 1.2205 / 1.2674 / 1.3024).
  - Depth 2: 1.035 / 1.0442 / 1.0505.
  - Depth 4: 1.1632 / 1.1886 / 1.2086.
  - Depth 11: 2.4019 / 2.6302 / 2.8041.
  - Depth 14: 3.6262 / 4.0853 / 4.4328.
  - Deeper wide lanes self-fill more, with no peak inside this walk.
- **W8, coolant gap ratio.** Flow ratio at the same pressure = r^3: 1.25 -> 1.9531; 2 -> 8; 3 -> 27; 4 -> 64; 5 -> 125. The heat-transfer coefficient ratio is 1/r. There is no peak inside the walk; the ratio is limited by bed and seal geometry.

## T2. Six tiers (the Dec 6, 2026 tiers)
- **Grid.** 288 configurations from the options: bars 1, 2, 3, 4, 6 or 8; fixed teeth, or pins with 4, 8 or 16 levels; no sensing, silicon photodiodes or LEDs on the tips; shaper of carbon steel, stainless steel, aluminum or UHMW-PE.
- **Scores.**
  - Performance = completed rebuilds per turn x width match. The credit for sensing is an ASSUMED half credit.
  - Cost index = made parts x weight + bought parts. The made-part weight is ASSUMED: 3 / 2 / 1 for worst / mid / best.
  - Speed index = number of custom (made) parts.
  - These are ranking indexes, not dollars or days.
- **Supply-chain factor** = 1 + the highest USGS net import reliance among the materials used (2025 estimates, MCS 2026):
  - iron and steel 13 %; aluminum 60 %; chromium 79 % (stainless); nickel 41 %; gallium 100 % (LEDs); silicon metal >50 %; tungsten >50 %; rare-earth compounds and metals 67 % (NdFeB magnets); copper 57 %; titanium sponge 100 %.
  - Iron ore: the U.S. is a net exporter.
  - UHMW-PE has no USGS figure and is counted as U.S.-made.

| Tier | Worst | Mid | Best |
|---|---|---|---|
| 1 cheapest-best | 1 bar, fixed teeth, carbon steel (0.9482) | 2 bars (plus or X), fixed teeth, carbon steel (2.1405) | 4 bars, fixed teeth, carbon steel (5.5076) |
| 2 cheapest-fastest | 1 bar, fixed teeth, carbon steel | same | same |
| 3 cheapest-fastest-best | 1 bar, fixed teeth, carbon steel | same | same |
| 4 cheapest-best, U.S. supply | 1 bar, UHMW-PE | 2 bars, UHMW-PE | 4 bars, UHMW-PE |
| 5 cheapest-fastest, U.S. supply | 1 bar, UHMW-PE | same | same |
| 6 cheapest-fastest-best, U.S. supply | 1 bar, UHMW-PE | same | same |
| Ceiling of the grid (performance only) | 8 bars, 16-level pins, Si photodiodes (2.3109) | same (5.2782) | same (14.0321) |

- **How to read the tiers.**
  - The cheap tiers land on the single bar or on fixed-teeth plus forms with no sensing.
  - The top tier is 8 bars, 16-level pins and tip photodiodes.
  - In the U.S.-supply tiers the shaper moves from carbon steel to UHMW-PE (or carbon steel, at 13 %).
- **Weak points for U.S. supply.**
  - LEDs depend on gallium (100 % import reliant). Use silicon photodiodes or no sensing.
  - Stainless steel depends on chromium (79 %). Use carbon steel or UHMW-PE.
  - NdFeB magnets for the field zone depend on rare earths (67 %). Use ferrite magnets from iron ore (the U.S. is a net exporter), at a lower field.
- **Limits of the tier ranking.**
  - The ranking depends on the ASSUMED weights. It is a sorting of the options, not a price quote.
  - Every configuration stays selectable, per design rule to keep lesser versions.
- **Version B (spider units).** Version B changes who makes the frame, bed and brackets, not the physics. No speed figure was computed for spider-built parts: the spider-unit build rates in the filed applications are not given for parts of this kind. That is a leftover to watch.

## Check against the spec and claims
- The run reproduces every first-order figure already in the spec:
  - two bars 1.25 / 1.55 / 2.0 (now 1.2449 / 1.5546 / 1.9866);
  - pins 0.17 / 0.07 / 0.03 (now 0.16666 / 0.07143 / 0.03333);
  - half arms 1.02 / 1.05 / 1.11 (now 1.0202 / 1.0472 / 1.1141);
  - self-fill 1.69 to 1.86 (now 1.6865 to 1.8564);
  - dimples 0.044 / 0.073 / 0.103 (now 0.04393 / 0.07322 / 0.10251).
- No result contradicts a claim. Claims 1 to 66 are unchanged.
- **Leftovers to watch** (exact gaps):
  - superfluid lane forming: only v_c is computed;
  - plasma lane forming: only Debye lengths are computed;
  - in-service reshaping of set solids;
  - spider-unit build rates;
  - real costs in dollars;
  - the ASSUMED sensing credit and made-part weight in T2.


## v6 revision : quote fix
- **New specification:** JX-PPA-040-specification-v6-dec10.pdf, **25 pages, 80 claims**, from src/PPA-386-spec-v6-dec10.md. v5 is kept beside it.
- Per the rule, every verbatim quote of the informal notes in the specification (Summary, 6.10, 6.11 twice, 6.12 twice, 6.14) was replaced by a plain technical paraphrase with the same meaning, and the message ids were removed. No new matter; claims 1-80 and the abstract are unchanged (checked against v5).
- Drawings unchanged: JX-PPA-040-drawings-v5-dec10.pdf, 18 sheets. Total 43 sheets; fee $65 micro (code 3005).
- Review copy: JX-PPA-040-REVIEW-COMBINED-v6-dec10.pdf (claim review + v6 spec + v5 drawings, 61 pages).
- Backup before the edit: backups/pre-dec10-v6-quotefix-20261210-175750/.
- Scans: 0 long dashes; abstract 146 words; 7-word overlap against 175 sealed, private, trade-secret and nuclear roots (2,041 files): 5 hits, all from two phrases already in v5 (half-pipe lanes on a slight decline; a downed unit is carted off by another unit), which also appear in the private catalog files that list filed items.

## v7 : support text
Spec-only. New paragraphs: coolant mode on an exhaust warm-side loop with a desiccant regenerator (water driven out 14.506 / 26.4665 / 35.9032 kg per hour at a 40 kW host heat load, SIM, regenerator efficiency ASSUMED); local energy store of a computing rack; layered lane bed locked by crossing lamellae (MODELED lock values 0.0, 1.0, 1.7320508075688772, 2.414213562373095 weakest direction). Claims and abstract unchanged. Backup: backups/pre-dec10-v7-support-20261210-181054/.
