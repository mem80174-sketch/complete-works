# public-physics sims and tests

**Run:**, America/Los_Angeles
**Request (verbatim):** "So do all Sims and tests please"
**Credit:** Novel combos 100% the project; review is not a co-inventor. Public textbook numbers are public.
**Honesty:** no invented ev; no over-unity; headlines unchanged; public bounds/ceilings only. the-specific hardware numbers are named as real-world tests, not invented.
**Self-tests:** PASS (13/13).

ev mid-edge remains 1.609 / 1.609. HCLOCK1, HPINLAS1, and HFREQNR1 are needs_sim only and do not bump ev.

## #155 / HPINLAS1 pinhole-laser watt-to-bit

**Lever:** efficiency (energy per useful bit); not a supply lever

**Computed public bound / ceiling:**

- On-record mid model (20 Nov 2026 writeup, not a the pinhole measurement): 35.0 W budget, assumed 2.0 pJ/bit (64G); **0.965 pJ/bit** would be needed in *that* model to beat 2.8.
- Public baselines named there: Intel OCI ~5.0 pJ/bit, roadmap ~3.0 pJ/bit.
- Landauer floor at 300 K: about 2.871e-09 pJ/bit (kT ln2). This is a physical floor, not a practical close of 2.8.
- Any real link is always <100% wall-plug to useful bits, and its energy per bit is at or above the Landauer floor. Lowering pJ/bit raises bits per joule; it does not create energy.

**Still needs a real-world test:**

- the actual pinhole-laser energy per bit on the design, in pJ/bit (or J/bit), under the coding, launch, coupling, alignment, and detection.
- Why not computed here: Public baselines and the on-record mid model are not measurements of the pinhole apertures, placement, or receivers.

**Moves 1.875 vs 2.8?** No. Headlines unchanged.

## #156 / HFREQNR1 frequency-combo no-recycle savings

**Lever:** efficiency / path (avoid round-trip overhead); not a supply lever

**Computed public bound / ceiling:**

- savings_joules <= max(0, E_avoided_recycle - E_added_mux_or_laser); savings cannot exceed the trip you would otherwise have paid, minus added hardware energy. Always <100%. Not new energy.
- If cycling back to the beginning costs as much as the useful one-way path (r=1), the ceiling is 50% of old path energy before mux cost. After a mux that itself costs 10% of the useful one-way energy, the ceiling is 45% of old path energy. These are ceilings, not the measurements.
- Selected ceilings (public arithmetic, not the):

| Recycle path as multiple of useful one-way | Mux cost as fraction of useful one-way | Max savings as % of old path energy |
|---:|---:|---:|
| 0.25 | 0.00 | 20.0% |
| 0.25 | 0.10 | 12.0% |
| 0.50 | 0.00 | 33.3% |
| 0.50 | 0.10 | 26.7% |
| 1.00 | 0.00 | 50.0% |
| 1.00 | 0.10 | 45.0% |
| 2.00 | 0.00 | 66.7% |
| 2.00 | 0.10 | 63.3% |


**Still needs a real-world test:**

- Measured energy (and latency) of the recycle-to-the-beginning path in the architecture, plus the added energy of the frequency-combo / mux / laser hardware that avoids that path.
- Why not computed here: The recycle fraction r and the mux cost in the system were not measured. Only the algebraic ceiling is computable.

**Moves 1.875 vs 2.8?** No. Headlines unchanged.

## Heat-reuse / sewer recovery fraction (#2 / #22 / #26 / #119 / #150 / #154)

**Lever:** efficiency / waste-heat recovery (bottoming) and heat-removal path; not a supply lever

**Computed public bound / ceiling:**

- Carnot ceiling 100 °C vs 25 °C: **20.1%** (formula 1 - 298.15/373.15). Already on record; recomputed and confirmed.
- Carnot ceilings vs a 25 °C sink (hard upper bound; a real cycle is lower):

| Source T (°C) | Carnot ceiling |
|---:|---:|
| 40 | 4.79% |
| 50 | 7.74% |
| 60 | 10.51% |
| 70 | 13.11% |
| 80 | 15.57% |
| 90 | 17.9% |
| 100 | 20.1% |
| 120 | 24.16% |
| 150 | 29.54% |

- A real Rankine or ORC is below the Carnot ceiling (second-law efficiency typically well under 1). No invented the recovery fraction is assigned. Dirt/mud is a thermal-mass buffer, not itself a steam source (already on record).
- recovered_work <= Q_waste * eta_cycle < Q_waste. Recapture cannot exceed unused return minus conversion and storage losses . Over-unity forbidden.
- Pykrete / ice melt: textbook ice latent heat **333.55 kJ/kg**. Melting pykrete / ice uses waste heat as latent heat. That heat is not also available as work. A pykrete-specific latent heat (ice plus sawdust) is the same order; the exact mix value needs measurement if used as a figure.

**Still needs a real-world test:**

- Measured waste-heat power (watts or Q) leaving the sewer / #154 housings, the actual source and sink temperatures, and the measured cycle efficiency (work or useful reused heat out / heat in) of the recovery path. If pykrete melt is used as the reuse, measure mass melted and the mix's latent heat; do not also count that heat as work.
- Why not computed here: Carnot is a temperature-pair ceiling only. The geometry, flow, and temperatures were not measured.

**Moves 1.875 vs 2.8?** No. Headlines unchanged.

## #33 / HCLOCK1 redesigned internal clock + throttle-energy brain

**Lever:** efficiency / utilization / timing / space; not a supply lever

**Computed public bound / ceiling:**

- eta_total = eta_stage ** n_stages; always < 1 if eta_stage < 1. Handbook-order per-stage values (0.95 / 0.98 / 0.99) are public illustrations for well-lubricated involute gears, not a measured the sun/radiating/open-centre mesh. Fewer stages (the sun + radiating layout vs a long grandfather train) is a real direction for lower compound loss.
- Selected compound totals (public illustrations, not the):

| η per stage | Stages | η total | Loss fraction |
|---:|---:|---:|---:|
| 0.98 | 1 | 0.9800 | 0.0200 |
| 0.98 | 2 | 0.9604 | 0.0396 |
| 0.98 | 3 | 0.9412 | 0.0588 |
| 0.98 | 6 | 0.8858 | 0.1142 |
| 0.99 | 1 | 0.9900 | 0.0100 |
| 0.99 | 2 | 0.9801 | 0.0199 |
| 0.99 | 3 | 0.9703 | 0.0297 |
| 0.99 | 6 | 0.9415 | 0.0585 |

- A public Swiss-lever / mechanical-escapement timing reference wastes a large share of input energy in impulse and friction (always far below 100%). Replacing it as the internal timing reference with a lower-loss method is a real efficiency direction. the pJ/tick stays unmeasured.
- dynamic_power_saved_fraction <= (clock_share_of_dynamic) * (fractional_cut_in_clock_energy); always < 100% of dynamic, and even smaller as a share of total energy once leakage and controller overhead are counted. Public clock-distribution share is design-dependent. These rows are ceilings for assumed shares and cuts, not the results.
- useful_energy / input_energy is always < 100% after friction, conversion, residual clock/controller energy, leakage, and alignment losses. The throttle brain / Syldrun can raise utilization toward the hardware ceiling; they cannot exceed that ceiling or the adopted doors. Controller energy is a cost.
- Space: Open centre, sun/radiating gears, overlapping keys, and co-locating the brain in the open centre are a real compactness direction vs a long linear train plus a separate controller. A percent or m³ cannot be computed without a measured layout and stays a real-world measurement.
- Recapture: Leftover mechanical / timing energy recovered <= unused return minus conversion and storage losses .

**Still needs a real-world test:**

- Measured mesh / bearing efficiency of the sun + radiating + overlapping-key train (eta_stage and stage count, or end-to-end mechanical eta).
- Measured internal-clock energy per tick or per bit (pJ/tick or pJ/bit) of the optical / pinhole timing reference, including Syldrun / throttle-brain controller energy.
- Measured space (volume or footprint) of the integrated open-centre clock-plus-brain package vs the prior separate layout.
- Measured utilization or recapture after losses (useful work or reused energy out / energy in) under the throttle brain.
- Why not computed here: Public compound-gear and parametric clock-share arithmetic need the measured eta, pJ/tick, layout, and utilization to become a the result.

**Moves 1.875 vs 2.8?** No. Headlines unchanged.

## Overall

Public bounds and ceilings were computed for all four outstanding items. None is a measured the close. None moves 1.875 vs 2.8, the path cap, or store-feed. Remaining the-specific amounts need the real-world measurements named under each item.

Nothing filed.
