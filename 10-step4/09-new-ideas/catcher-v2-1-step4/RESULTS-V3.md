# Catcher v2.1 (#452) - Trip-1 Regolith Builders + Customer Tier Split - Step 4 Update Results

- **Date:** Tuesday, December 22, 2026 (PT)
- **Sole Inventor:** the project (private, unfiled). Nothing filed, sent, paid, or published.
- **Builds on:** Catcher v2 run (Moon + Mars, solar tanker, mini-lander).
- **New messages:** -, logged verbatim.
- **Combine:** 3,115 items, 9,700,110 directed pairs, 0 skipped. Hub-fair top10 concentration 0.1347; max hub share 24.27% (0 hubs > 40%).
- **No-misses:** 7,535 messages checked, 0 missed; new v2/v2.1 messages found: 12 (-).
- **Unit tests:** 26/26 PASS.
- **Syldrun:** excluded from commercial/filing headlines per (internal pointer score 1.786).

## Attribution note on the 6 v2 engineering improvements
The 6 improvements (angled augers + tie cables, catch-lip bumpers, snap-on hexpad kit, tanker array margin + sunshield, hydrolox lunar mini-lander, Phobos/Deimos depot) are optional-originated and stay in sealed/OPTIONAL-DESIGN-SUGGESTIONS-452-V2.md. None of the verbatim messages - names or picks them (approves the lunar hop mini-lander). They are carried into the tier manifests below as OPTIONS, not as project-locked baseline, until the owner explicitly picks them.

## the new inputs (verbatim)
-: 
-: 
-: 
-: 
-: "Hit this with a step4 rq please"

## 1. Trip-1 spare-bay regolith 3D-printing builders (P-Now vs P-Full)

Model: hemispherical regolith dome shell. Worst = 300 m^3 interior, 1.5 m wall; mid = 200 m^3, 1.0 m; best = 100 m^3, 0.5 m. Sintering energy 14 / 8 / 4 MJ/kg. Solar 5 / 10 / 15 kW. Spare payload margin after Catcher v2: 44 / 70 / 98 t. P-Full gets only a modest utilization credit (0.70-0.90 vs 0.55-0.80) because the spiders are not built; no invented spider performance.

| Case | Shell mass (t) | Sinter energy (MWh) | Mars sols P-Now | Mars sols P-Full | Sintered t in 760 sols (Now / Full) | Array kW needed for 760 sols (Now / Full) | Moon 14-day sunlit windows (Now / Full) |
|---|---|---|---|---|---|---|---|
| worst | 610.3 | 2373.4 | 116,659 (NO) | 91,661 (NO) | 4.0 / 5.1 | 767.5 / 603.0 | 2853.98 / 2242.42 |
| mid | 275.5 | 612.3 | 9,335 (NO) | 7,969 (NO) | 22.4 / 26.3 | 122.8 / 104.8 | 274.04 / 233.93 |
| best | 75.7 | 84.1 | 632 (fits) | 561 (fits) | 91.1 / 102.5 | 12.5 / 11.1 | 20.86 / 18.54 |

Builder kits fit the spare margin in every case (kits ~5-9.5 t plus ~1.6-3 t of options leave 31.5-91.9 t spare).

**Honest flag:** At 5-15 kW, fully sintered radiation-shield shells finish inside the 760-sol Mars window ONLY in the best case (small 100 m^3 dome, 0.5 m wall, low-energy sintering): 631.6 sols P-Now, 561.4 sols P-Full. In the mid case the builders sinter only ~22.4-26.3 t in 760 sols versus a 275.5 t shell, and would need ~104.8-122.8 kW of array. On the Moon, one 14-day sunlit window is never enough for a sintered shell (18.54-2853.98 windows).

**Honest alternative (optional suggestion, sealed):** cover a landed pressure shell with loose or bagged regolith instead of sintering the whole shield. Excavation energy is ~0.05 MWh (mid) versus 612.3 MWh to sinter, so the energy limit drops to well under the window; the real limit then becomes excavator/handling throughput, which is not yet measured (needs_sim). Sintered material is kept for pads, paths, landing surfaces and structural blocks.

## 2. Customer tier split  with carried options

| Tier | Builders | Surface options (t) | Mars manifest (t) | Moon manifest (t) | Mars leftover spare (worst / mid / best, t) | Fits spare margin |
|---|---|---|---|---|---|---|
| Tier C - NASA | existing rovers + gantry/arm sintering head | +1.0 | 31.3 | 23.4 | 37.0 / 63.0 / 91.0 | YES |
| Tier M - Military | ruggedized existing rovers/gantry + hardened mount | +5.0 | 38.5 | 30.0 | 32.0 / 58.0 / 86.0 | YES |
| Tier P-Now - SpaceX (today's built bots) | Optimus + wheeled/tracked rovers + gantry/arm sinter heads (today's built bots) | +5.0 | 36.3 | 28.4 | 32.0 / 58.0 / 86.0 | YES |
| Tier P-Full - SpaceX (the spiders #250/#365/#370) | project #250/#365/#370 spider/climber builders (once built) | +5.0 | 35.3 | 27.4 | 33.0 / 59.0 / 87.0 | YES |

- **Tier C - NASA:** civil Moon/Mars baseline, 2-half or 3-third split arch Catcher v2, existing rovers + gantry sintering head, options O1 angled augers and O2 lip bumpers.
- **Tier M - Military:** hardened high-cycle return-launch mount with optional snap-on hexpad (O3), Solar ZBO orbital depot (O4 array margin + sunshield), MOR return loop, ruggedized propellant shuttle (O5 hydrolox lunar mini-lander).
- **Tier P-Now - SpaceX:** best available today: Catcher v2 + Optimus + wheeled/tracked rovers + gantry/arm microwave or solar sintering heads, zero new robot R&D.
- **Tier P-Full - SpaceX:** Catcher v2 + the #250/#365/#370 spider/climber builders for vertical/dome regolith printing and pad maintenance, plus Phobos/Deimos depot option (O6). Needs the spiders to be built.

## 3. New engineering flags
1. Sintered-shell energy wall at 5-15 kW (above). Builders still fit by mass; power, not mass, is the limit.
2. Loose/bagged regolith cover is the energy-cheap shielding route (optional suggestion, sealed choice 7).
3. Lunar night: solar-only builders stop during the ~14-day night unless stored power or another source is carried.
4. P-Full spider throughput is unmeasured until built; only a utilization credit is modeled.
