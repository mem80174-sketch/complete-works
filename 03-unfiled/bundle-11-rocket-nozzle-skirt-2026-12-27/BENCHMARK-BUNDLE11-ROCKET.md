# BENCHMARK — Bundle 11 rocket hull-nozzle and lampshade skirt

**Status:** First-order modeled only. Not wind-tunnel tested. Not hot-fire tested. Not a filing draft.
**Date:** Sunday, Dec 27, 2026 PT
**Script:** `sim_bundle11_rocket.py`
**Data:** `BENCHMARK-BUNDLE11-ROCKET.json`

the words used:,. Sketch proportions are the caveat ("proportions are off and lines not right").

## What was compared

- **Baseline:** Starship-class 9 m ship aft, 3 sea-level + 3 vacuum bells, flat base between bells.
- **Invention:** compact cluster of high-pressure methalox combustors (3 / 4 / 6) with individual throats, feeding a hull-integrated staged converging-diverging aft expansion. Moderate waist. Slide-down lampshade skirt, twist-layered outer shell of the same flap material, overlapping seal, and positive-pressure purge.
- Chamber pressure basis: 300 bar inside the **compact** combustors, not inside a 9 m hull chamber.

The gas model was calibrated so the baseline sea-level nozzle lands near published Raptor sea-level Isp order (~326 s modeled vs ~327–330 s published) and a vacuum expansion ratio of 80 lands near ~360 s modeled. Those published figures are reference anchors, not measurements of the design.

## Expansion ratio and Isp (worst / middle / best)

| Case | Combustors | Exit dia. | Full expansion ratio | Staged SL effective ratio | Invention SL Isp (s) | Invention vacuum Isp (s) |
|---|---:|---:|---:|---:|---:|---:|
| Worst | 3 | 6.5 m | 283 | 28 | 311.3 | 360.2 |
| Middle | 4 | 8.0 m | 322 | 34 | 317.5 | 369.0 |
| Best | 6 | 9.0 m | 272 | 40 | 319.7 | 371.3 |

Baseline modeled: sea-level SL nozzle **325.8 s**; vacuum Raptor-class nozzle at expansion ratio 80 **359.6 s**; mixed 3 SL + 3 vacuum in vacuum **353.5 s**.

**Read:**
- Sea-level Isp of the staged hull nozzle is **slightly below** the baseline sea-level nozzle in this model (about 6–15 s lower), because the staged contour is given an efficiency penalty and the worst case uses a smaller inner expansion ratio.
- Vacuum Isp is **about equal to +12 s** versus the baseline vacuum nozzle: worst +0.6 s, middle +9.4 s, best +11.7 s. The large geometric expansion ratio does **not** produce a huge Isp jump, because ideal Isp saturates at high expansion.
- Full expansion ratios of ~270–320 are geometric consequences of several Raptor-scale throats exhausting into a multi-meter exit. They are not a promise of proportional performance.

## Base drag

Modeled at a max-Q ambient-pressure order of 25 kPa.

| Case | Dead-base area, baseline | Dead-base area, invention | Modeled dead-base drag reduction |
|---|---:|---:|---:|
| Worst | 46.1 m² | 30.4 m² | 34% |
| Middle | 46.1 m² | 13.4 m² | 71% |
| Best | 46.1 m² | 0 m² if exit fills 9 m | dead-base area removed; drag not literally zero |

## Hoop stress

Thin-wall estimate, allowable 150 MPa, density 8900 kg/m³, 300 bar:

- Compact chamber radius 0.22 m: wall ~44 mm, one chamber wall ~244 kg.
- Naive 9 m hull as the chamber, radius 4.5 m: wall ~900 mm, wall mass ~102,000 kg.
- Ratio about **418×** for one compact chamber versus the naive wide chamber.

This is why the cluster feed matters. The shared expansion wall is modeled downstream of individual throats, at much lower pressure. If the shared converging section stayed at chamber pressure and stayed wide, the hoop-stress penalty would return.

## Mass budget (kg, modeled)

| Item | Worst | Middle | Best |
|---|---:|---:|---:|
| Shared expansion wall | 4,711 | 5,156 | 5,441 |
| Lampshade skirt | 2,913 | 1,873 | 1,249 |
| Twist-layered outer shell | 1,249 | 832 | 520 |
| Overlap seal | 226 | 226 | 226 |
| Slide tracks | 180 | 120 | 80 |
| Purge gas, 12 min, open-gap model | 5,394 | 1,896 | 883 |
| Purge tankage | 1,888 | 664 | 309 |
| **Net dry-mass delta vs baseline six-engine aft** | **+8,970** | **+4,077** | **+3,818** |

**Honest result:** this first-order mass budget does **not** show "less mats." The skirt, outer shell, seal, tracks, purge gas, and tankage add mass. Propulsion hardware alone is lighter than six full engines in the worst and middle cases, but the reentry hardware and purge erase that saving. A lighter skirt material could change this; no recipe is assumed.

## Purge for a ~12-minute reentry

Open-gap model (circumferential gap, choked nitrogen-like purge):

| Case | Gap | Flow | Purge gas |
|---|---:|---:|---:|
| Worst | 5 mm | 7.49 kg/s | 5,394 kg |
| Middle | 2 mm | 2.63 kg/s | 1,896 kg |
| Best | 1 mm | 1.23 kg/s | 883 kg |

Sealed overlap with residual leak:

| Case | Residual gap | Flow | Purge gas | Tankage |
|---|---:|---:|---:|---:|
| Worst | 1.0 mm | 1.32 kg/s | 948 kg | 332 kg |
| Middle | 0.4 mm | 0.50 kg/s | 360 kg | 126 kg |
| Best | 0.15 mm | 0.18 kg/s | 130 kg | 46 kg |

Purge is useful as a backup if the overlap leaks. It is not free. project said purge is needed in case of anything.

## Tiers

**Tier C — commercial**
- C1: 3 compact methalox combustors, fixed moderate waist, single slide-down sacrificial lampshade, passive overlap lip, nitrogen purge.
- C2: 4 combustors, staged inflection, retractable skirt for reuse, ceramic-rope overlap seal plus purge.
- C3: 4 combustors with differential-throttle landing, cheap flap-material skirt, twist-chevron outer shell, purge while the skirt is deployed.

**Tier M — middle / industrial**
- M1: 4–6 combustors, cooled shared expansion wall using the cooling tech as a thermal path.
- M2: rounded heat-spreader overhang, flush on ascent, lowered or flared for belly entry.
- M3: twist-layered cone or rounded shell over the lampshade, overlapping lip, purge sized for gap growth.

**Tier P — private / top-end**
- P1: 6 compact combustors, free-form twist-layered outer shell, rounded belly profile after skirt deployment.
- P2: skirt jettison or retract before the landing burn; differential throttle for landing vector.
- P3: the new materials as cheap skirt/shell stock. Recipes stay private and are not written here.

## Limits

- Sketch proportions are not used as dimensions.
- No claim that cargo increases or material decreases.
- Syldrun is not given a performance number and is not placed in civilian output. says "." That phrase is ambiguous between a standalone Syldrun piece and the overlapping seal. It is logged verbatim and not resolved by inventing a mechanism.
