# Scale-extremes sim report — 17 Nov 2026, after 

[Chat quote omitted]

**America/Los_Angeles.** Private. Not a filing. Script: `sims/scale_extremes_2026_11_17.py`. Machine JSON: `results/scale_extremes_2026_11_17.json`. Seed 3203. Method: `ev` and `family` on work-merged ceiling-v4 knobs from the Gen-1 / Gen-2 Value T2 Best cells, with `around` set to 1, 2, 4, 24, or 48 and widths from 1 bit through 16,384 bits. Wall math matches `t2_small_stacks_screen.py`. Radiator area uses the existing `radiator_screen.py` `q2` (Stefan-Boltzmann, ENV = 150 W/m² assumption (A), e = 0.9, two-sided). 1,080 `ev` calls, 945 thermally feasible; 90 `family` calls.

*Source:* “update all Sims”; 2:42 PM scale range; 2:47–2:48 PM fanless / all-techniques / quantum-rack use.

## How to read the numbers

- **Model results, not SKUs.** Hook-up fits use already-named connection *kinds*. Watt caps stay labelled as in the t2 screen.
- **`family` has a helper floor above 1,536 bits.** That is a model-family tool limit, not a claim floor. Independents 1–14 stay floorless. Single-lane / 1-bit points were run with `ev` directly.
- **Uncapped `family` can climb past the claimed 16,384-bit top** (Gen-2, 1 tower, no cap: 47,616 bits, 107.1 TB/s, 959 W package with the 60 W t5b GPU assumption). Those rows are recorded only to show the model’s uncapped behaviour. They are **not** a claimed width and should not be written into claims.
- **The 60 W GPU is a t5b assumption (A).** At 1 bit, almost all of the package watts are that GPU term. The optical stack itself adds about 0.012 W. `laser_W` is stored as a rounded whole watt, so it shows as 0 at 1 bit. Pitch at 1 bit is a model artefact (very large) and is not a product dimension.
- **Gen-1 is not thermally feasible at 8,192 bits or above** in this model (1-tower Private, 60 W GPU: margin −11.6 % at 8,192 bits, −123.1 % at 16,384 bits). The huge-end claimed point (16,384 bits, up to 48 towers) is reported from **Gen-2**, where every 16,384-bit `ev` call was thermally ok (45 of 45).
- **Cooling has no air-fan term** in the wall formula (pump fraction, store_loss, and, in vacuum, a radiator). Fanless package walls are the same model walls. No “watts saved by removing a fan” figure was invented.
- **Quantum-rack use** is a place of use of the same package. No qubit, error-correction, or fridge physics was modelled.

## Tiny end (single lane / single-element model point, 1-tower, wearable or phone hook-ups)

Gen-2, 1 tower, 60 W t5b GPU assumption (A), Private line unless noted. Laptop accounting (no 0.3 kW tray CPU). 10 % bursty gating, fabric drop, unless noted.

| Point | TB/s (raw) | Package W | Laptop wall kW (drop, 10 % bursty) | Fits 100 / 150 / 240 W? |
|---|---:|---:|---:|---|
| 1 bit, 1 tower (single-lane / single-element model point) | 0.0022 | 60.01 (almost all GPU) | 0.0707 | Yes / yes / yes |
| Named 1,080 bits, 1 tower | 2.43 | 80.17 | 0.0883 | Yes / yes / yes |
| 1,024 bits, 1 tower (G2 flagged) | 2.304 | 78.63 | 0.0874 | Yes / yes / yes |
| 16,384 bits, 1 tower | 36.864 | 371.33 | 0.3358 | No / no / no |

`family` at a 100 W *package* cap, Gen-2, 1 tower, 60 W GPU: Private 4.6 TB/s at 2,048 bits, 99 W package. That *package* fits the cap, but the laptop *wall* (PDN, pump, store_loss) is above 100 W, so it still does **not** fit a 100 W USB hook-up. That matches the earlier t2 screen: no 100 W hook-up fit at width ≥ 2,048 bits. 1,024-bit and 1,080-bit 1-tower points do fit 100 W under the labelled assumptions above.

Wearable / phone takeaway: a 1-tower package at 1 bit through 1,080 bits *can* fit the already-named USB and 150 W hook-ups in this model, but the 60 W GPU assumption (A) is doing almost all of the work at the very small widths. A true phone-class package would still need a lower GPU or no-GPU pick, which remains an open product choice and was not invented here.

## Huge end (16,384 bits, 48 towers, 12–24 site trays, racks)

Gen-2, 16,384 bits, Private, thermally ok. 10 % bursty gating, fabric drop, rack accounting (includes the 0.3 kW tray CPU).

| Point | Towers | TB/s (raw) | Package W | Wall kW / package | 12-site tray kW | 24-site tray kW | T3 227 kW rack pkgs | T4 1 MW rack pkgs | Radiator m² / package at 80 °C (A) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 16,384 bits, 1 tower, 60 W GPU (A) | 1 | 36.864 | 371 | 0.646 | 7.76 | 15.51 | 318 | 1,402 | 0.45 |
| 16,384 bits, 24 towers, T2 600 W class | 24 | 884.7 | 7,917 | 7.192 | 86.3 | 172.6 | 28 | 126 | 5.00 |
| 16,384 bits, 48 towers, 60 W GPU (A) | 48 | 1,769.5 | 15,004 | 13.095 | 157.1 | 314.3 | 15 | 69 | 9.11 |
| 16,384 bits, 48 towers, T2 600 W class | 48 | 1,769.5 | 15,389 | 13.549 | 162.6 | 325.2 | 15 | 66 | 9.43 |

A 12-site or 24-site tray of the 48-tower, 16,384-bit T2 package is 163 kW or 325 kW in this model — a 24-site tray of that package does not fit a 227 kW T3 rack by itself, and a T3 rack packs 15 such packages (under the 12–24 *site* claim, that package is a large-rack, not a 24-site, citizen). A T4 1 MW-class rack packs 66 of them (used about 894 kW of the 1,000 kW budget), derated box throughput about 113,282 TB/s per rack — a model figure, not a product rating.

## Campus and orbital (arithmetic on already-written counts + this model)

PPA-4 already writes a factory-built compute block at about 50 MW IT and about 350 racks, and an example campus IT load of 1 GW. Those examples are **not** replaced.

If every rack were this model’s T4 1 MW *budget* rack filled with the 48-tower, 16,384-bit T2 package (66 packages, about 894 kW used):

- 350 racks × 0.894 MW used ≈ **313 MW** used (or 350 MW if the full 1 MW budget is counted).
- A 1 GW IT example ÷ 1 MW budget ≈ **1,000 racks**, or ÷ 0.894 MW used ≈ **1,119 racks**.

This is arithmetic, not a new plant model.

Orbital / vacuum: radiator area for one 48-tower, 16,384-bit T2 package is about **9.4 m² at 80 °C** or **20.6 m² at 25 °C** under the existing `q2` assumptions (A). A T4 rack of 66 such packages would need on the order of 620 m² at 80 °C. That is a sizing screen, not a spacecraft design.

## Fanless CPU package v2, and quantum-rack use

The existing wall formula has no air-fan kilowatt term. Fanless package numbers are the same walls already in the tables. In vacuum, use the radiator column.

Quantum-rack use is the same package used as control, memory, timing, and cooling electronics. No qubit, error-correction method, or fridge was modelled. If the package sits next to a cryogenic system, CONCEPT §11.4 already applies, with the honest limits already written there.

## What this does *not* change

- Work-copy `base_v6.py` was not edited.
- Claims are not edited in this step (project, : “Claims last”). Uncapped `family` widths above 16,384 bits stay out of the claims.
- Headline commercial rack figure from the earlier t2 / T4 screen (16.8×) was not rerun as a full Best-in-slot recount; this pass adds the new scale-extreme points beside it.
- No new GPU, no new fan-savings number, and no new campus or orbital mechanism was invented.

Nothing was filed or sent.
