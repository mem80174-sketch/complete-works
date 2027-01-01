# Tests and math — improvement / tiers / generations pass

**America/Los_Angeles, 17 Nov 2026.** After content and the organization of already-run sims. No new physics.

## 1. Claim-fee arithmetic (live draft still v8 until claims-last)

USPTO schedule already sourced in `FINANCIALS.md` / `CLAIMS-NOTES` (effective 19 Jan 2025, last revised 1 Nov 2026): basic micro-entity electronic utility $400 + $120 per independent over 3 + $40 per total claim over 20.

Live draft `claims/CLAIMS-DRAFT-v8.md` remains 14 independent / 199 total.

- Excess independents: 14 − 3 = 11; 11 × $120 = $1,320.
- Excess total claims: 199 − 20 = 179; 179 × $40 = $7,160.
- Total: $400 + $1,320 + $7,160 = **$8,880**.
- If claims 96, 99, and 100 are counted as independents: 17 independent / 199 total → excess independents 14 × $120 = $1,680; total **$9,240**.

Increment versus v7 (14/183 = $8,240, or $8,600 if 17) is 16 dependents × $40 = $640, already recorded. This pass added no new numbered claims in the content step. If claims-last leaves v8 unchanged, these fees stay current. If a v9 is created with no new numbered claims, the fee is the same. `MIN-SELL-PATHWAY.md` still quoted the older 14/174 fee ($7,880 / $8,240) in one sentence; that sentence is updated in this math pass to the live $8,880 / $9,240 figures. The three cost piles (A $65–$1,465; B $48,610–$92,420; C $130,111–$318,418) are unchanged, because utility claim fees already sit inside B and C and those envelopes were built with a range, not a single live count.

## 2. Throughput order and model checks

At the Gen-2, 16,384-bit, 48-tower, T2 600 W class point, package TB/s is Commercial 1,572.864 < Military 1,671.168 < Private 1,769.472. The order C < M < P holds. 1,080 ev calls and 945 ok still sum: 135+135+135+180+180+180 = 945; 180×6 = 1,080.

Gen-1, 1 tower, Private, 60 W GPU: margin −11.6 % at 8,192 bits and −123.1 % at 16,384 bits, matching the report. 1-bit package 60.01 W and 16,384-bit 1-tower package 371.33 W match that report.

## 3. Five-generation choice (no new numbers)

Five selling generations (Gen-1, Gen-2, Gen-2.5, Gen-3, Gen-4) are already on file. Gen-5 has no knob set; no Gen-5 throughput, wattage, or date was invented. Gen-2.5 / Gen-3 / Gen-4 projection figures already in the product ladder were not recalculated.

## 4. Safe typo / stale-fee fix in this pass

`MIN-SELL-PATHWAY.md` line stating live fees for a 14/174 set is retargeted to the live 14/199 figures, with a short history note that 14/174 was v6. Claim text is not edited in this step.

No test failed.
