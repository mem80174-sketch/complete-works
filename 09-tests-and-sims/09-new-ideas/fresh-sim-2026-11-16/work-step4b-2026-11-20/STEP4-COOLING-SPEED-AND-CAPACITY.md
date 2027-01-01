# needs_sim runs: cooling-driven speed-up, and capacity / cooling-power model

Written: and following, America/Los_Angeles. PRIVATE. For project only. NOT A FILING.

Verbatim: "."

These are density / performance side numbers. They do **not** move the energy door (1.875 vs 2.8), the path-capped leftover 1.167, or the store-feed door (1.198, generous 1.258). No invented ev. No over-unity. Not new energy. Claim files not touched. Nothing filed.

Public methods standing alone are not the. The #154 capsule / immersion / drain-and-open / phase-change combo remains 100% the project.

---

## 1. Cooling-driven speed-up (thermal throttling)

**Question.** Does all-over immersion / phase-change cooling (the #154 capsules, with  steam / phase-change / thermal-mass) reduce thermal throttling enough to raise sustained clocks or throughput, and by how much?

**Grounded public range: about 0% to about 6% sustained performance / throughput versus a thermally limited air-cooled baseline.**

That range is not an ev number, not a guaranteed clock raise for the parts, and not new energy. It is utilization of thermal headroom: lower junction temperature and more stable fluid temperatures can keep a part from slowing itself down. If the air-cooled baseline already holds its rated or boost clocks, the clock/throughput uplift is about **0%**.

### Public assumptions (every one stated)

- Representative public silicon, for context only: high-end server CPUs in the **350–400 W** TDP class; NVIDIA **H100 SXM 700 W** and **H100 PCIe 350 W** TDP.
- NVIDIA H100 PCIe Product Brief PB-11133-001_v02 (Nov 2022), Table 5: thermal qualification **TAVG = 87 °C**; hardware **50% clock slowdown at TLIMIT = −2 °C**; shutdown at TLIMIT = −5 °C. TLIMIT is a margin to the software slowdown event.
- StorageReview / Hypertec / Submer evaluation (13 Nov 2025): under sustained load in a Submer immersion tank, the GPU peaked around **58 °C**, well below that qualification / slowdown region. This shows immersion can hold a large thermal margin on a public H100; it does not by itself prove a percent throughput gain.
- **NTU 2025** two-phase immersion vs air (CPU and GPU together): up to **6%** higher performance on some benchmarks; some tests the same or slightly lower; parts about **5–20 °C** cooler depending on condenser-fluid temperature.
- **ASME Journal of Electronic Packaging, 13 Nov 2024** (doi:10.1115/1.4067136): direct liquid cooling vs air on a Microsoft G50 GPU server for AI/ML: up to **6.22%** shorter execution, **20 °C** lower chip temperature, about 12% lower power. This is cold-plate DLC, not immersion; it is cited only as a public same-order liquid-cooling throughput result.
- Unicom Engineering immersion-native white paper: optimized H100/H200 at about 700 W showed **no thermal-slowdown events** and held operational boost; unoptimized immersion hardware can still throttle. “No throttling” means holding rated boost, not a measured double-digit clock raise.

The steam / phase-change idea, standing alone, is public two-phase / boiling cooling. The published two-phase throughput result above is still in the **single-digit percent** band, not tens of percent.

### What still stays needs_sim, and why

- The actual throttle and boost curve of the silicon in the capsules (CPU, GPU, HBM, and others) was not given.
- The workload — how often the air-cooled baseline would have been thermally limited — was not given.
- Board, encasing, and fluid design (single-phase vs two-phase, fluid temperature, contact resistance of the #154 housings) was not given.

Without those, a the-specific percent cannot be closed tighter than the public **0% to ~6%** order. A larger invented uplift is not used.

---

## 2. Capacity / cooling-power model (tighten 45,840–82,485)

**Question.** The drain-and-open geometry range 45,840–82,485 (3 to 5 levels, extract lanes) was not yet gated by a cooling and power-delivery model. What heat-rejection and power-delivery density would that packing require, and how far do public immersion figures allow it to go?

Warehouse on record (/): usable rack floor **11,185.5 m²**, usable volume **112,508.5 m³**, unit footprint **0.642 m²**, unit volume **1.284 m³**, geometry max **87,110**, prior aisle/2-level realistic **16,720**.

### Public assumptions (every one stated)

IT power per 42U-equivalent unit (public industry rack figures, not a measured takeoff of the capsules):

- **8 kW** — Uptime Institute Global Survey 2024 average of typical rack densities (7.1 kW if >50 kW outliers are dropped). 4–6 kW remained the most common bin.
- **12.8 kW** — JLL 2024 average across all data-center racks (hyperscale average 36.1 kW), as reported by Data Center Dynamics, 25 July 2024.
- **35 kW** — lower end of DataBank’s 35–45 kW high-density band (updated 18 Mar 2025), used as a dense-GPU case.

Public density caps:

- Typical / conventional data-hall: **2.5–4.0 kW/m²** of net hall (RICS, 10 July 2024: 2,500–4,000 W/m²). Hyperscale halls 200–400 W/ft² ≈ 2.15–4.31 kW/m² (CSE, 4 June 2024). This is **not** an immersion maximum; it shows why air-hall infrastructure cannot support this packing.
- Published immersion **solution footprint** (rack + CDU + required service on the hall floor): **23–33 kW/m² at 32 °C** (Asperitas AIC24 public figures, ASHRAE W3). This is the primary cap used below.
- Published immersion **compute** density on the rack footprint only: **43–66 kW/m² at 32 °C** (same Asperitas source). Using this as a hall-wide cap is optimistic, because it assumes CDU / electrical / heat-rejection sit off the IT floor.
- ASHRAE has discussed immersion as an option past about **200 kW/rack**. That is a per-rack capability, not a hall kW/m², and is not used as a packing cap here.
- If plant must live in the building, RICS puts net data-hall (white) space at generally **40–50%** of gross internal area. On this 13,935 m² plan that is **5,574–6,968 m²**, not 11,186 m². The original 10% warehouse MEP deduction is not a data-center plant sizing. External yards (RICS: often 30%+ of GIA) may take heat rejection and generators off the floor; whether this site has that yard stays needs_sim.

### Required density at the drain-and-open counts (on 11,185.5 m²)

| Geometry count | Levels | At 8 kW/unit | At 12.8 kW/unit | At 35 kW/unit |
|---|---:|---:|---:|---:|
| 45,840 conservative | 3 | 366.7 MW, **32.8 kW/m²**, 3.26 kW/m³ | 586.8 MW, **52.5 kW/m²** | 1604.4 MW, **143.4 kW/m²** |
| 63,732 mid | 4 | 509.9 MW, **45.6 kW/m²**, 4.53 kW/m³ | 815.8 MW, **72.9 kW/m²** | 2230.6 MW, **199.4 kW/m²** |
| 82,485 upper | 5 | 659.9 MW, **59.0 kW/m²**, 5.87 kW/m³ | 1055.8 MW, **94.4 kW/m²** | 2887.0 MW, **258.1 kW/m²** |

### How far public immersion density allows the packing to go

On the **11,185.5 m²** usable rack floor, maximum units = (density × floor) / kW per unit:

| Public cap | At 8 kW/unit | At 12.8 kW/unit | At 35 kW/unit |
|---|---:|---:|---:|
| Solution 23–33 kW/m² (primary) | **32,158–46,140** | **20,099–28,838** | up to 10,546 at 33 kW/m² |
| Compute-only 43–66 kW/m² (optimistic, plant off-floor) | 60,122–87,110 (hi is capped at geometry max 87,110) | 37,576–57,675 | 13,742–21,093 |
| If plant must fit in the building (RICS 40–50% white space) and 23–33 kW/m² | **16,026–28,742** | — | — |

### Tightened, cooling-and-power-grounded figure

**Primary grounded band (stated assumptions: 8 kW/unit, published immersion solution footprint 23–33 kW/m² @ 32 °C, applied to the 11,185.5 m² usable rack floor): about 32,200–46,100 units.**

What that does to the old 45,840–82,485 geometry range:

- **45,840** (conservative 3-level drain-and-open) is only in reach at the **top** of the 23–33 kW/m² solution band, at ~8 kW/unit, and only if that usable floor can be treated as the solution floor. It is no longer a free lower bound.
- **63,732** and **82,485** are **not** reachable under that published solution-footprint cap at 8 kW/unit (they need about 45.6 and 59.0 kW/m²). They would require the optimistic compute-only 43–66 kW/m² band and plant off the IT floor, which stays needs_sim for this warehouse and is not adopted as the grounded figure.
- If units are **12.8 kW**, the solution cap supports only about **20,100–28,800** units — below 45,840.
- If units are **35 kW** high-density cabinets, the cap supports only about **10,500** units at 33 kW/m².
- If electrical and mechanical plant must occupy the building at a public 40–50% white-space fraction, the same 23–33 kW/m² cap at 8 kW/unit supports only about **16,026–28,742** units.

The prior aisle-and-2-level realistic **16,720** remains a valid lower serviceability reference if drain-and-open is not used. Geometry max **87,110** remains a no-aisle, no-plant geometry ceiling, not a cooling-grounded count.

### What still stays needs_sim, and why

- The actual watts of each packed unit in the design (the 8 / 12.8 / 35 kW cases are public rack figures, not a capsule takeoff).
- Whether CDU, transformers, switchgear, and heat-rejection plant can sit in the 10% MEP and/or outside yards, or must consume IT floor.
- The site’s electrical service in MW. Hundreds of megawatts are not automatic on a 150,000 sq ft warehouse feed.
- Fire, egress, and floor loading at these MW and tank masses.
- A measured plumbing / CDU volume for the #146 / #151 drain-and-open loops.

---

Headlines unchanged. CARD1 and CARD2 stay open. Nothing filed, sent, or paid.
