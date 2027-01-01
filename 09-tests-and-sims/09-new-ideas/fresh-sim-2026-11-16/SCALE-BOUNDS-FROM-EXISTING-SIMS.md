# Scale and fanless bounds from existing sims (no new physics)

[Chat quote omitted]

**17 November 2026, America/Los_Angeles.** Private. Source job: `results/t2_small_stacks_screen.json` (seed 3203, 129 feasible families, 6,966 wall rows) and `results/t2_small_stacks_screen.md`. Headline rack figure unchanged in that screen. Campus and orbital numbers stay as already written in PPA-4 and PPA-5, not recast as chip ratings.

## Smallest already-modelled hook-ups (t2 small-stack screen, labelled assumptions)

Speed-max rows below are the stored `best` picks in that screen (60 W t5b assumption (A), fabric drop, 10% bursty gating, unless the stored row says otherwise). They are **not** preferred SKUs and are **not** imported into claims v8.

| Hook-up | Line | Fit? | Towers | Bits | Derated TB/s | Wall kW | G2 flag |
|---|---|---|---:|---:|---:|---:|---|
| USB PD SPR 100 W (20 V × 5 A) | C | yes | 1 | 1024 | 1.9 | 0.0855 | yes |
| USB PD SPR 100 W (20 V × 5 A) | M | yes | 1 | 1536 | 3.2 | 0.0944 | yes |
| USB PD SPR 100 W (20 V × 5 A) | P | no | — | — | — | — | no |
| 150 W laptop adapter cap (already used in §22.6) | C | yes | 4 | 1024 | 8.0 | 0.1299 | yes |
| 150 W laptop adapter cap (already used in §22.6) | M | yes | 1 | 4096 | 8.4 | 0.1343 | no |
| 150 W laptop adapter cap (already used in §22.6) | P | yes | 1 | 4608 | 10.1 | 0.1455 | no |
| USB PD 3.1 EPR 240 W max (48 V × 5 A) | C | yes | 1 | 8192 | 15.9 | 0.1908 | no |
| USB PD 3.1 EPR 240 W max (48 V × 5 A) | M | yes | 1 | 8704 | 17.9 | 0.2040 | no |
| USB PD 3.1 EPR 240 W max (48 V × 5 A) | P | yes | 1 | 9216 | 20.1 | 0.2193 | no |
| 120 V 15 A home/office, continuous 80% (NEMA 5-15) | C | yes | 1 | 46592 | 90.4 | 1.0657 | no |
| 120 V 15 A home/office, continuous 80% (NEMA 5-15) | M | yes | 1 | 47104 | 97.1 | 1.1060 | no |
| 120 V 15 A home/office, continuous 80% (NEMA 5-15) | P | yes | 1 | 47616 | 103.9 | 1.1489 | no |
| 120 V 20 A home/office, continuous 80% (NEMA 5-20) | C | yes | 2 | 35328 | 137.1 | 1.4118 | no |
| 120 V 20 A home/office, continuous 80% (NEMA 5-20) | M | yes | 2 | 35840 | 147.7 | 1.4751 | no |
| 120 V 20 A home/office, continuous 80% (NEMA 5-20) | P | yes | 4 | 18432 | 160.9 | 1.5695 | no |
| 240 V 15 A, continuous 80% | C | yes | 4 | 25088 | 194.7 | 1.8462 | no |
| 240 V 15 A, continuous 80% | M | yes | 4 | 25600 | 211.1 | 1.9551 | no |
| 240 V 15 A, continuous 80% | P | yes | 4 | 26112 | 227.9 | 2.0553 | no |
| 240 V 20 A, continuous 80% | C | yes | 2 | 35328 | 274.1 | 1.4118 | no |
| 240 V 20 A, continuous 80% | M | yes | 2 | 35840 | 295.5 | 1.4751 | no |
| 240 V 20 A, continuous 80% | P | yes | 4 | 18432 | 321.8 | 1.5695 | no |
| 240 V 30 A dryer outlet, continuous 80% (NEMA 14-30 / 10-30 class) | C | yes | 2 | 35328 | 411.2 | 1.4118 | no |
| 240 V 30 A dryer outlet, continuous 80% (NEMA 14-30 / 10-30 class) | M | yes | 2 | 35840 | 443.2 | 1.4751 | no |
| 240 V 30 A dryer outlet, continuous 80% (NEMA 14-30 / 10-30 class) | P | yes | 4 | 18432 | 482.8 | 1.5695 | no |

- Smallest stored wall among speed-max *fits*: **0.0855 kW**, USB PD SPR 100 W (20 V × 5 A), line C, 1 tower(s), 1024 bits (G2=yes).
- Largest stored derated TB/s among speed-max *fits*: **482.8 TB/s**, 240 V 30 A dryer outlet, continuous 80% (NEMA 14-30 / 10-30 class), line P, 4 tower(s), 18432 bits.
- Catalogue package-W range among stored feasible families: **77.8 W** (around=1, 1024 bits, line C, cap 100 W) to **2029.2 W** (around=4, 25600 bits, line P, cap 2000 W). These are model outputs, not claim floors or ceilings.

Hook-ups stored in that screen: USB PD SPR 100 W (20 V × 5 A) (0.1 kW cap, dc), 150 W laptop adapter cap (already used in §22.6) (0.15 kW cap, dc), USB PD 3.1 EPR 240 W max (48 V × 5 A) (0.24 kW cap, dc), 120 V 15 A home/office, continuous 80% (NEMA 5-15) (1.44 kW cap, ac), 120 V 20 A home/office, continuous 80% (NEMA 5-20) (1.92 kW cap, ac), 240 V 15 A, continuous 80% (2.88 kW cap, ac), 240 V 20 A, continuous 80% (3.84 kW cap, ac), 240 V 30 A dryer outlet, continuous 80% (NEMA 14-30 / 10-30 class) (5.76 kW cap, ac).
Family caps stored: [100, 150, 240, 600, 1440, 1920, 2000]. Tower counts stored (`around`): [1, 2, 4].

## Largest already-stated assemblies (not rerun)

- Headline commercial rack figure remains, as that screen stated, Gen-2 Best T4 Private **16.8×** (7 packages, vents on). That screen did not change T3/T4 cells.
- Rack sites already claimed: **12 to 24**. Towers per package already claimed: **1 to 48**, including 1 / 2 / 4 reduced-stack.
- Campus examples already written in PPA-4 (about 50 MW IT / about 350 racks per block; example campus IT load 1 GW; generators in 25–50 MW units) stay in provisional 2. They are not imported as chip-package ratings.
- Orbital / space-facing cooling is already described as a radiator in a vacuum or space-facing enclosure (claim 81, PPA-5). No air fan is required in vacuum. No new orbital heat number was computed.

## Fanless question 

Existing pump, taller-loop, package / base / tray / CDU, hollow-core micro-assist, flood-gate, and space-radiator models already describe cooling paths that do not rely on an air fan as the claimed mechanism. No new thermal run was required, and no “watts saved by removing a fan” figure was invented. Small-end heat and power limits remain the stored t2 hook-up fits (100 W has no fit at width ≥ 2,048 bits in that screen; 150 W and 240 W have labelled fits). Large-end cooling remains the already-described rack CDU, campus loop, or space radiator.

Work-copy `base_v6.py` was not edited. Nothing was filed.

*Sources:* stored t2 screen (the 3:43– 17 Nov 2026 ideas, results labelled as model-accepted not SKUs); claims 58–62, 81, 159–168, 189, 196; PPA-4 and PPA-5 as already written.
