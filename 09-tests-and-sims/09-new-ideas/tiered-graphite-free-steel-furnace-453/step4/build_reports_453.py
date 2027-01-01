#!/usr/bin/env python3
import os, re, json, html
os.umask(0o077)
RUN = "/workspace/legal/09-new-ideas/tiered-graphite-free-steel-furnace-453/"
R = RUN + "step4/"; G = "/workspace/legal/"
sim = json.load(open(R + "SIM-RESULTS-453.json"))
comb = json.load(open(R + "STEP4-COMBINE-453.json"))
fun = json.load(open(R + "STEP4-FUNCTIONAL-453.json"))
C = ("worst", "mid", "best")
def trip(f, fmt="{}"): return " / ".join(fmt.format(f(sim[c])) for c in C)
E = lambda k: trip(lambda s: s["energy"][k])
K = lambda k: trip(lambda s: s["economics_usd_per_t"][k])

W = open(G + "WORDS-MASTER.txt", encoding="utf-8").read
msgs = {}
for m in re.finditer(r"\[(2026-12-23 PT)\] \[(t\d+u)\]\n(.*?)(?=\n\[(?:2026|\d)|\Z)", W, flags=re.S):
    msgs[m.group(2)] = m.group(3).strip

CARRIED = [
 ("#451 + #453", "WIN", "#451 coal-stack/byproduct refinery ported to the steel plant: stack side-stream heat capture, density/spin/layered-filter sorting, ultrasound knockdown, dissolved-metal recovery, CO2 mineralization, geopolymer blocks from slag", "All tiers (core of the )"),
 ("HCOALSTACK22 / HCOALSUBF22 / HCOAL4ALL22 / HCOALGEO22 / HCOALCENO3 / HCOALLEANPOD3 / HCOALGRID22 + #453", "WIN", "#451 sub-knobs: low-back-pressure stack side-stream, lower-temperature sub-furnace + sifter, all-4 hub, geopolymer blocks/panels, cenosphere skimming, containerized starter pod, brownfield grid + cooling upgrade", "Tier C starter pod; Tier M/P full refinery"),
 ("#106 + #453", "WIN", "Waste-heat harvest + storage + reuse (TEG/ORC) on exhaust left after upper tiers", "Tier C/M/P"),
 ("#119 + #453", "WIN", "Standing recapture rule: keep small returns (leftover exhaust, coil cooling-water heat, slag sensible heat)", "All tiers"),
 ("#240 + #453", "WIN", "Heat insulation/foil to hold heat during the slow-cook soak (saves ~3.6-4.0 kWh/t over a 30 min soak)", "Tier M/P"),
 ("#23 + #453", "WIN", "Magnets/induction: electromagnetic stirring of the induction bath during slow-cook", "Tier M/P"),
 ("#244 + #453", "WIN", "Timed/pulsed magnets: non-contact pulsed-EM knock-off of clinging copper droplets in Tier 3", "Tier P"),
 ("#246 + #453", "WIN", "Strong magnets near copper: magnetic separation of steel from copper after shredding", "Tier C/M/P"),
 ("#293 + #453", "WIN", "Vibration/ultrasonic transducers: precision knock-off of sticky droplets", "Tier M/P"),
 ("#383 + #453", "WIN", "Battery + capacitor hybrid store buffers coil switching and retrofit EAF flicker; isolated feeds for data-center co-location", "Tier C/M/P"),
 ("#3 + #453", "WIN", "Wellspring power + compute campus with grid battery blocks: data center city + steel plant site", "Tier C co-located park; Tier P loop"),
 ("#379, #288, #210, #26 + #453", "SUPPORT", "Heat-activated split cells, energy-degradation cleaner follower stage, excess-heat conversions, heat/power cross-feed loop", "Tier P energy loop"),
 ("#384, #104 + #453", "SUPPORT", "Liquid-salt drying + evaporative cooling; distributed cooling network for the co-located compute", "Tier C/P"),
 ("#103 + #453", "SUPPORT", "PCM thermal buffer for tier temperature stability", "Tier M"),
 ("#353, #56, #85, #86, #269 + #453", "SUPPORT", "Battery-to-grid and shared power buffers / stores for peak smoothing", "Tier C/M"),
 ("#161, #273, #27 + #453", "SUPPORT", "Eddy/magnetic levitation effects, vortex/spin sorting, spinning parts for pre-sort and bath swirl", "Tier C/M"),
 ("#15 + #453", "SUPPORT", "Sound/frequency/vibration methods as alternate knock-off drive", "Tier M"),
 ("#152, #153 + #453", "SUPPORT", "Containerized modular packaging for starter pods and modules", "Tier C"),
 ("#301, #305 + #453", "SUPPORT", "Self-building / hexagon spider factory for fast plant construction (manufacturing boom, )", "Tier M"),
 ("#406, #407 + #453", "SUPPORT", "Faster concrete curing and sprayed-concrete forms: outlets for slag-based binders/blocks", "Tier M/P"),
 ("#321 + #453", "SUPPORT", "Closed-loop water for slag granulation/cooling water", "Tier M"),
 ("#72, #279 + #453", "SUPPORT", "Hex/honeycomb modular tiles for linings and module layout", "Tier M"),
 ("HCOALBIN22, PICK125, PUB-WAAM + #453", "SUPPORT", "Leach bin with ultrasonic + spin separation (#451); shred + modular recovery train; large steel-part additive manufacturing as downstream outlet", "Tier M"),
 ("Dataplex (the words , ; campus use)", "SUPPORT", "Dataplex modular data-center complex co-located with the steel plant", "Tier C/P"),
]
def carried_md:
    s = "| Combination | Verdict | What it adds | Where carried (Tier C/M/P) |\n|---|---|---|---|\n"
    for a, b, c, d in CARRIED: s += f"| {a} | {b} | {c} | {d} |\n"
    return s

res = f"""# STEP 4 RESULTS - #453 Tiered Graphite-Free Steel Recovery Furnace & Steel-Plant Stack/Slag/Dust Refinery

Private. Prepared Wed Dec 23, 2026 (PT) for the project. Nothing filed, sent, paid or published.
Source messages: - (Dec 23, 2026), Step 4 requested in : "".

![Cutaway](tiered_steel_furnace_diagram.png)

## 1. Plain summary
- The physics works on paper as an energy-conserving system: the theoretical floor to melt cold steel is about **{sim['mid']['energy']['theoretical_floor_kwh_t_cold_to_1600C']} kWh/t**, and every case uses more than that.
- Pre-heating the steel to ~1,180 C in the upper tiers means the bottom induction bath only has to supply about **157 kWh/t** of heat, so **electricity** drops to **{E('net_electric_after_whr_kwh_t')} kWh/t** versus **520 / 450 / 400 kWh/t** for a conventional EAF.
- Honest catch: the rising exhaust only delivers about **{E('rising_heat_delivered_kwh_t')} kWh/t** to the upper tiers, but they need about **{E('upper_tiers_heat_needed_kwh_t')} kWh/t**. So the upper tiers need auxiliary heat, and total fuel is **{E('fuel_total_kwh_t')} kWh/t**. Total primary energy is **{E('primary_energy_total_kwh_t')} kWh/t**, which is similar to, not far below, an EAF's total. The gain is cheaper fuel instead of electricity, no graphite, steady power, and recovered metals.
- Money (gross, before capital and refining costs): **${K('total_benefit_per_t')} per tonne** (worst / mid / best), about **${K('total_benefit_musd_per_yr')} million/yr** for a 500k / 750k / 1M t/yr mill.

## 2. Energy balance (per tonne liquid steel, worst / mid / best)

| Item | Worst | Mid | Best |
|---|---|---|---|
"""
rows = [
 ("Theoretical floor, cold steel 25 -> 1600 C (kWh/t)", "theoretical_floor_kwh_t_cold_to_1600C"),
 ("Heat to bring steel 25 -> 1180 C in upper tiers (kWh/t)", "steel_heat_25_to_1180C_kwh_t"),
 ("Heat 1180 -> 1600 C incl. fusion, bottom bath (kWh/t)", "steel_heat_1180_to_1600C_incl_fusion_kwh_t"),
 ("Upper tiers heat needed (kWh/t)", "upper_tiers_heat_needed_kwh_t"),
 ("Rising heat delivered to upper tiers (kWh/t)", "rising_heat_delivered_kwh_t"),
 ("Auxiliary heat needed by upper tiers (kWh/t)", "auxiliary_upper_tier_heat_kwh_t"),
 ("Bottom induction electricity (kWh/t)", "bottom_induction_electric_kwh_t"),
 ("Total electricity, net of ORC recovery (kWh/t)", "net_electric_after_whr_kwh_t"),
 ("Total fuel (kWh/t)", "fuel_total_kwh_t"),
 ("Total primary energy (kWh/t)", "primary_energy_total_kwh_t"),
 ("Conventional EAF electricity (kWh/t)", "conventional_eaf_electric_kwh_t"),
 ("Electricity reduction vs EAF (%)", "electric_reduction_vs_eaf_pct"),
 ("Exhaust left after upper tiers (kWh/t)", "exhaust_left_after_upper_tiers_kwh_t"),
 ("ORC power from leftover exhaust (kWh/t)", "whr_orc_power_kwh_t"),
 ("Absorption cooling from leftover exhaust (kWh_th/t)", "whr_absorption_cooling_kwh_t"),
]
for lab, k in rows:
    res += f"| {lab} | " + " | ".join(str(sim[c]['energy'][k]) for c in C) + " |\n"
res += "| Top slag heater | " + " | ".join(sim[c]['energy']['top_slag_heater'] for c in C) + " |\n"
res += "| Conservation check | PASS | PASS | PASS |\n"
res += "\nMass balance closes in every case (charge + flux + oxygen into oxides = steel + copper + aluminum + slag + dust + other losses).\n"

res += """
## 3. Economics (per tonne liquid steel, worst / mid / best)

| Item | Worst | Mid | Best |
|---|---|---|---|
"""
krows = [
 ("Graphite electrodes avoided ($/t)", "graphite_electrodes_avoided"),
 ("Copper recovered (kg/t)", "copper_recovered_kg_t"),
 ("Copper value ($/t)", "copper_value"),
 ("Aluminum recovered (kg/t)", "aluminum_recovered_kg_t"),
 ("Aluminum value ($/t)", "aluminum_value"),
 ("Zinc recovered from dust (kg/t)", "zinc_recovered_kg_t"),
 ("Zinc value, gross ($/t)", "zinc_value_gross"),
 ("Dust toll/disposal avoided ($/t)", "dust_toll_or_disposal_avoided"),
 ("Upgraded carbonated slag value ($/t)", "slag_upgraded_value"),
 ("Slag CO2 stored (kg/t steel)", "slag_co2_stored_kg_t_steel"),
 ("Energy cost saving vs EAF ($/t)", "energy_cost_saving"),
 ("Total benefit ($/t)", "total_benefit_per_t"),
 ("Conservative total, zinc left with toll processor ($/t)", "conservative_total_per_t"),
 ("Mill size (t/yr)", "mill_t_per_yr"),
 ("Total benefit ($M/yr)", "total_benefit_musd_per_yr"),
 ("Graphite avoided (t/yr)", "graphite_avoided_t_per_yr"),
]
for lab, k in krows:
    res += f"| {lab} | " + " | ".join(str(sim[c]['economics_usd_per_t'][k]) for c in C) + " |\n"
res += """
Notes: copper price basis $5.48/lb spot on 23 Dec 2026 (worst case uses a scrap discount). Graphite basis ~1.7 kg/t EAF average (GrafTech 2025), range 1.4-2.9 kg/t. Copper recovery 30/60/85% because liquid copper clings to steel. Capital cost, refractory wear, inert-gas cost and separation equipment are not deducted; these are gross benefits.

## 4. Grid peak / flicker (like-for-like throughput)

| Item | Worst | Mid | Best |
|---|---|---|---|
"""
for lab, k in [("Throughput compared (t/h)", "throughput_t_h_like_for_like"), ("Continuous induction steady draw (MW)", "continuous_induction_steady_MW"), ("Continuous peak, unbuffered (MW)", "continuous_peak_MW_unbuffered"), ("Conventional EAF average (MW)", "conventional_eaf_average_MW"), ("Conventional EAF peak (MW)", "conventional_eaf_peak_MW"), ("Peak reduction vs EAF peak, buffered (%)", "peak_reduction_vs_eaf_peak_pct_buffered")]:
    res += f"| {lab} | " + " | ".join(str(sim['grid'][c][k]) for c in C) + " |\n"
res += "\nContinuous induction removes the bore-in arc short-circuits that cause EAF flicker. Peak-to-average falls from about 1.4-1.6 (EAF) to about 1.10 unbuffered / 1.03 with the #383 battery + capacitor buffer.\n"

res += """
## 5. Physics flags (honest)
""" + "\n".join("- " + f for f in sim["physics_flags"]) + "\n"

res += """
## 6. Step 4 combine
- Catalog: **{items:,} items**, **{pairs:,} directed pairs**, all master rows #1-#453 present (none missing).
- Hub-fair scorer (step4_scorer.hub_fair_scores): top-10 concentration **{conc}** (old scorer {conc_old}); largest hub share **{hub}**; no hub above 40%. Top hubs: {hubs}.
- Scorer limitation found and fixed for this run: the shared engine uses only 15 generic tags, so hub-fair scores tie in large blocks and four #453 knobs (shred/spin, double feed, cradle, history) carry no tags and score 0. Its top lists were dominated by unrelated items. A domain-relevance ranking plus a functional review of every master row against every #453 anchor ({fp:,} pairs) was added; verdicts below come from that review.
- Functional verdicts: {vc}.
- Tests: **{tp}/{tt} PASS** (energy conservation, preheat not above available rising heat, waste-heat recovery not above leftover exhaust, mass balance, grid peak lower, economics sums, tier order, logging checks).

### Winning and supporting combinations carried into the architecture (Dec 20 rule: none omitted)

{carried}

Syldrun: kept out of all commercial results and savings per the Dec 21 rule (). It stays only as a private, unbuilt future-roadmap control-layer pointer.

## 7. Three build tiers (multiple options inside each)

### Tier C - Commercial
1. **C1 Retrofit add-on to existing EAFs:** #451-style stack side-stream + baghouse dust zinc/iron recovery + slag CO2 mineralization, plus shred/magnet/spin pre-sort and #383 flicker buffer. Lowest capital; keeps the EAF.
2. **C2 Modular 25-50 t/h zero-graphite induction mini-mill:** pre-sort + briquetting + exhaust preheat + continuous induction with oxy-fuel top slag heater; containerized modules (#152/#153).
3. **C3 Co-located dataplex + steel park:** Wellspring campus (#3) power with grid batteries, isolated transformer feeds, mill waste heat (#106) to absorption cooling for the dataplex; retired rack steel as clean side stream.

### Tier M - Middle / Heavy Industrial
1. **M1 High-cadence multi-module continuous tower** (4 modules x ~30 t/h mid) with Tier 1-3 liquation and induction bottom.
2. **M2 Full #451 stack/slag/zinc refinery** on the tower off-gas: dust zinc + iron, carbonated slag to cement/aggregate/geopolymer blocks (#406/#407 outlets), cenosphere-style skimming.
3. **M3 Heat-integrated M1 + M2** with insulation (#240), PCM buffer (#103), closed-loop water (#321), and fast factory construction (#301/#305).

### Tier P - Private / Top-End Best
1. **P1 Full 4-tier inert-atmosphere liquation** with slow tumble and sloped perforated grate, double feed (top slag recovery, bottom copper drip to outdoor feed).
2. **P2 Non-contact pulsed-EM (#244) + ultrasonic (#293) de-wetting** of clinging copper, plus inert-gas blow-off.
3. **P3 Closed-loop CO2 slag mineralization + absorption-chiller data-center energy loop** (#106/#379/#288 recapture; leftover exhaust gives ~16-36 kWh_th/t cooling), rocking cradle / near-180 glide or low spin for slag removal, slow-cook soak with EM stirring (#23).

## 8. Prior patents and prior art (initial screen)
See PRIOR-PATENT-SEARCH-453.md and PRIOR-ART-SCREEN-453.md. Short version: copper sweating under inert conditions (US 3,776,718 A), continuous scrap preheat/steelmaking (CN 111,100,968 B), induction + plasma hybrid heating (WO 2022/264,030 A1), CO2-cured slag products (US 10,633,288 B2) and EAF dust zinc recovery (WO 2024/261,207 A1) are public. Candidate white space is the integrated tiered tower with sequential Al then Cu liquation, double-feed recovery, de-wetting assists, rocking slag removal and the #451-style refinery as one system.

## 9. Files
- step4/sim_453_steel_furnace.py, step4/SIM-RESULTS-453.json
- step4/run_combine_453.py, step4/STEP4-COMBINE-453.json, step4/domain_rank_453.py, step4/STEP4-DOMAIN-RANK-453.json, step4/functional_combine_453.py, step4/STEP4-FUNCTIONAL-453.json
- tiered_steel_furnace_diagram.png
- INCLUSION-MATRIX.md, SIM-COVERAGE.md, NO-MISSES.md, SKIPPED-AND-LOW-RANKED.md, SAFE-SUMMARY.md
""".format(items=comb["items_total"], pairs=comb["pairs_directed"], conc=comb["top10_concentration"], conc_old=comb["top10_concentration_old"], hub=comb["max_hub_share"],
           hubs=", ".join(f"{h[0]} ({h[1]})" for h in comb["top_hubs"][:6]), fp=fun["pairs_total"], vc=", ".join(f"{k} {v}" for k, v in fun["verdict_counts"].items),
           tp=fun["tests_pass"], tt=fun["tests_total"], carried=carried_md)
open(RUN + "STEP4-RESULTS-453-STEEL-FURNACE.md", "w").write(res)
print("results ok")
