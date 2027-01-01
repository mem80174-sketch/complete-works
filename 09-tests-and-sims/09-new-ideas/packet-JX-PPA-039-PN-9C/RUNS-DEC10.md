# PN-9C (JX-PPA-039) RUNS, Dec 10, 2026

Run (America/Los_Angeles). Scripts:../released-four-dec10/runs_dec10_four.py and tiers_dec10_four.py. Full numbers:../released-four-dec10/RUNS-RESULTS.json and TIERS-RESULTS.json. Data files: NIST-JANAF H-064, NIST water saturation table, USGS Mineral Commodity Summaries 2026 (2025 estimates). Labels: PUBLIC, DERIVED, SIM (assumed inputs swept worst / mid / best). Nothing was built.

## Walks from where the owner started
- **Heat share of recharge (PUBLIC, JANAF):** 10.7188 % at 523.15 K, 12.5638 % at 600 K, 14.3402 % at 673.15 K, 14.9899 % at 700 K, 17.4267 % at 800 K, 19.2114 % at 873.15 K, 19.8645 % at 900 K, 22.2979 % at 1000 K. Reproduces v1 (10.7 / 14.3 / 19.2) to four places.
- **"combos" walked to graded zones (DERIVED):** share of useful duct length where cells conduct, exhaust 250 to 950 C in 50 C steps. Below 400 C nothing conducts (P lane off, heat to M). 400-600 C: proton cells only, graded equal (0.2099 at 600 C). Above 600 C graded wins: 650 C 0.2409 (best single 0.2016); 700 C 0.2675 (0.1945); 800 C 0.3108 (0.183); 900 C 0.3449 (0.174); 950 C 0.3594 (0.1892).
- **Buffer (combo with #383):** cell area 1/r of peak sizing: 0.5, 0.3333, 0.2, 0.1 at r = 2, 3, 5, 10.

## Cross-combinations that helped PN-9C
| Combo | The words linking them | Result | Into the packet |
|---|---|---|---|
| PN-9C x #384 | "cooling plus the heat" ; "stored to use accordingly" (Nov 21) | 0.246 / 0.4488 / 0.6088 kW of later latent cooling per kW of host heat (SIM; regenerator efficiency assumed 0.5 / 0.7 / 0.85) | claim 10, section 6.5 |
| PN-9C x #383 | "applied to ... all my battery energy engines stuff" ; "one stores more and one releases faster"  | cell area 0.5 / 0.3333 / 0.2 / 0.1 of peak sizing at r = 2 / 3 / 5 / 10 | claim 11, section 6.5 |
| PN-9C x PPA-17 store | "stored to use accordingly" | hold time = stored heat above threshold / loss rate; not computed (no store or insulation datasheet) | claim 5 as structure; number is a leftover |
| PN-9C x PPA-4 data-center loop | "larger things will likely benefit the most" | M tier and desiccant loop fed by the warm-water loop; no new number | host 9456 |
| PN-9C x #382 | none direct for the cell | not computed | not added |

## Six tiers (the Dec 6 tiers), 18 configurations
Performance = duct share where cells conduct at 700 C exhaust + thermoelectric share 0.124 (spec mid). Cost and speed are ASSUMED index weights, not dollars or days.
| Tier | Pick | Performance | Cost index | Custom parts | Max import reliance |
|---|---|---|---|---|---|
| 1 cheapest-best | graded zones; aluminized carbon steel jacket; bismuth telluride skin | 0.3915 | 7 | 3 | 100 % |
| 2 cheapest-fastest | oxide-ion cells only; aluminized carbon steel; no skin | 0.073 | 4 | 2 | 100 % |
| 3 cheapest-fastest-best | proton cells only; aluminized carbon steel; bismuth telluride skin | 0.3185 | 6 | 2 | 100 % |
| 4-6 U.S. supply | same picks as 1-3 | same | same | same | 100 % |
| Ceiling | graded zones; aluminized carbon steel; bismuth telluride skin | 0.3915 | | | |

**U.S. weak points (USGS MCS 2026, 2025e net import reliance):** yttrium 100 % (yttria in zirconia and in BZCYYb), rare-earth compounds and metals 67 % (ceria, ytterbia), chromium 79 % (ferritic stainless interconnects), bismuth 92 % (skin), nickel 41 %. Zirconium ores are <25 %. Because every cell type here uses yttrium or rare earths, the U.S.-supply tiers pick the same rows. Possible substitute to test: calcia-stabilized zirconia (lime: U.S. net exporter; zirconium <25 %), which conducts less and would sit higher in the first zone. Not computed.

## Leftovers to watch (exact gaps)
- Heat-store hold time: needs a real store medium and insulation datasheet.
- Exact zone limits per cell type: set by test; the run uses the spec windows 400-600 C and 600-1000 C.
- Regenerator efficiency in the desiccant combo is ASSUMED (0.5 / 0.7 / 0.85); heat of dilution not included.
- Calcia-stabilized zirconia substitute: not computed.
- Spider-family and space hosts, and the ion-trapping extension (the  words), are held for counsel and were not run.


## v3 (Dec 10, 2026, 5:22-): host examples and ties
- the words: ""  and "".
- Published exhaust ranges read from S1 to S9 (src/sources-v3/SOURCES-V3.md); no figure rounded; Fahrenheit-only values converted to two decimals and marked DERIVED.
- Own filed hosts taken from the filed texts of 16 non-sealed families (section 6.12); ties to the unfiled released applications described in words (6.13), not incorporated.
- Not found in an openable source, so not claimed: vehicle ranges beyond S3, marine range upstream of the turbocharger, microturbine exhaust, SOFC exhaust.
- Leftovers to watch: the warm-loop-only hosts (racks, cooled devices, computing campus loop) sit inside the word "host" but cannot hold a cell; claims 17-19 cover only hosts that can. Spider-family hosts, which the brief named, were left out because HELD-FOR-COUNSEL.md holds them.

## v4 (Dec 10, 2026, 5:40-): spider, work unit, hive and aerial hosts
- project approved claims 1-24 of v3 as written. At: only space (and military) stay held; the air crane is included.
- Sources for the wording: filed text of 64/209,179 (PPA-19) [0007], [0009], [0022], [0061], [0064], [0069], [0070], [0074], [0075], [0092], [0112]; 64/209,236 (PPA-20D); 64/209,246 (PN-7) definitions; the words of Nov 26, Nov 29 and Dec 10, 2026.
- Arm or leg count of the air crane: the notes give "" (Nov 26) and "6 arms or however many" (Dec 10). No single fixed count is stated, so the spec gives four, six, or another number or shape.
- Leftovers to watch: no exhaust temperature is published or filed for the spider, work, hive or aerial units, so the fit is by mapping on the unit.

## Support text 
Spec-only edit to section 6.13 (ties 1 to 4) for the cross-run proposals: peak-to-average ratio and pulse-threshold selector, condenser and tank for the driven-out water, crossing-lamella locking of the interlocking layers (MODELED lock values), and the shaper with smooth and notched zones moving relative to the lane wall. Claims 1-26 and the abstract (150 words) are unchanged; the specification is still 24 pages, 12 drawing sheets, 36 in total, $65. Backup before the edit: backups/pre-v4d-support-20261210-181054/.
