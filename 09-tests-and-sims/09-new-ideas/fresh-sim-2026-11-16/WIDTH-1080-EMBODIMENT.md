# 1,080-bit width embodiment (specification support)

**17 Nov 2026 PT (America/Los_Angeles).** PRIVATE. Added because project directed a 1,080-bit floor (9:28 AM). **Nothing was filed.** This is written-description support, not a new physics claim and not a full-package resimulation. Work-copy `base_v6.py` was not edited.

## Status of the number

- **1,080 bits** does not already appear as a modelled width in the saved sims or the report.
- **1,024 bits does.** Gen-1 today, 2 × 1,024-bit towers: **4.61 TB/s**; Gen-2-near, 2 × 1,024: **6.4 TB/s** (`PRODUCT-LADDER.md` item 19; report §6). A 150 W Commercial small-stack row also uses a 4-tower, 1,024-bit package (`t2_small_stacks_screen.md`).
- **FLAG:** 1,024 is 44 bits *below* 1,080. If an independent claim uses a 1,080-bit *floor*, those already-modelled 1,024-bit parts sit outside the claim. A floorless tower claim (claim 13 as drafted) still covers them. This note does not change the 1,080 decision; it records the gap.

## Worked example (same method as audit check 1)

Audit check 1: a 3,000-bit base at 8 Gb/s is 3,000 × 8 / 8 = 3,000 Gb/s = **3.00 TB/s**. The same arithmetic for **1,080 bits**:

| Width (bits) | 8 Gb/s | 18 Gb/s | 25 Gb/s | 32 Gb/s |
|---:|---:|---:|---:|---:|
| 1,024 (already modelled, for reference) | 1.024 TB/s | 2.304 TB/s | 3.200 TB/s | 4.096 TB/s |
| **1,080 (this embodiment)** | **1.080 TB/s** | **2.430 TB/s** | **3.375 TB/s** | **4.320 TB/s** |
| 2,000 (the commercial family) | 2.000 TB/s | 4.500 TB/s | 6.250 TB/s | 8.000 TB/s |
| 3,000 (the base width) | 3.000 TB/s | 6.750 TB/s | 9.375 TB/s | 12.000 TB/s |

These figures are **interface throughput** (bits × lane rate), not a 1 MW rack × and not a package wall-power resimulation.

## Proportional scale of the already-modelled 1,024-bit tower rows

1,080 / 1,024 = 1.0546875. If the same rate, tower count, and architecture are kept, a 1,080-bit version of those rows would carry about 5.47 % more interface width:

| Already-modelled row | Modelled TB/s at 1,024 | Proportional TB/s at 1,080 (estimate) |
|---|---:|---:|
| Gen-1 today, 2 towers | 4.61 | 4.86 |
| Gen-2-near, 2 towers | 6.4 | 6.75 |

**Estimates only.** Not a new climb, not a lab measurement.

## Range language for the specification

Embodiments of a memory tower include a data width of **1,080 bits**, and a range from **1,080 bits to 16,384 bits**, inclusive. the commercial family of 2,000 / 2,250 / 2,500 / 2,750 / 3,000 bits, and the 4,096 / 8,192 / 12,288 / 16,384 families, sit inside that range. A 1,024-bit embodiment is also described in the existing models; it is narrower than 1,080 bits.

Machine-readable: `results/width_1080_embodiment.json`.
