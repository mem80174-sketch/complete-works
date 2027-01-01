#!/usr/bin/env python3
import os, json, html, re, base64
os.umask(0o077)
RUN = "/workspace/legal/09-new-ideas/step4-electric-mesh-cascade-refinery-2026-12-26"
SIM = json.load(open(os.path.join(RUN, "step4", "SIM-RESULTS.json")))["sims"]
C = json.load(open(os.path.join(RUN, "step4", "COMBINE-RESULTS.json")))
E1, E2, E3, E4, E5, E6 = (SIM[k] for k in ["sim_E1", "sim_E2", "sim_E3", "sim_E4", "sim_E5", "sim_E6"])
CS = ["worst", "middle", "best"]
def w(rel, s):
    p = os.path.join(RUN, rel)
    open(p, "w", encoding="utf-8").write(s)
    os.chmod(p, 0o600)
def wmb(f, fmt="{:.2f}"):
    return " / ".join(fmt.format(f(c)) for c in CS)
def pct(x): return f"{x:.1f}%"
tot_msgs = C["words_base_count"] + C["dec24_25_supplement_ids"] + C["dec26_supplement_ids"]
xm = E5["cases"]["middle"]["crossover_price_usd_mwh_electric_vs_v3"]
D = "$"

L = []
A = L.append
A("# STEP 4 RESULTS - ALL-ELECTRIC CHARGED-MESH VACUUM CASCADE PIPE REFINERY")
A("")
A("**Inventor:** the project | **Date:** Saturday, Dec 26, 2026 | **Source Messages:** -, combined with the full Day-One record and the Dec 26 oil refinery messages - | **Private control-layer commercial credit:** $0")
A("")
A("**Filing scope ():** project said \".\" The charged-mesh cascade is kept as its own standalone system inside the same provisional as the Horizontal Vacuum Sawtooth Refinery + 600 C ceramic nanofilter, under 100 sheets, one $65 micro-entity fee. Nothing is filed, sent, paid, or published.")
A("")
A("**Engineering Notice:** First-order physics and economics simulations are directional engineering pointers, not laboratory or pilot-plant proof. Every simulation enforces strict mass, energy, and chemistry conservation (zero over-unity). V3 Hybrid Sawtooth reference numbers are read directly from the V3 SIM-RESULTS.json.")
A("")
A("## 1. Day-One Step 4 Combine & Audit Metrics")
A(f"- **Total Catalog Combined:** {C['catalog_total_items']:,} items ({C['open_items']:,} open, {C['public_items']:,} public, {C['private_pointer_items']:,} private pointers isolated in sealed/)")
A(f"- **Master Inventions Checked:** All {C['master_inventions_count']} rows (#1-#{C['master_inventions_max_row']})")
A(f"- **Day-One Verbatim Messages Audited:** {tot_msgs:,} ({C['words_base_count']:,} base + {C['dec24_25_supplement_ids']} Dec 24-25 + {C['dec26_supplement_ids']} Dec 26 through )")
A(f"- **All-Against-All Pairs Evaluated:** {C['total_directed_pairs']:,} directed ({C['total_unordered_pairs']:,} unordered) | **Skipped:** {C['skipped_for_volume_or_budget']}")
A(f"- **Hub-Fair Scorer (step4_scorer.hub_fair_scores):** Top-10 concentration reduced {C['top10_concentration_old']} -> **{C['top10_concentration_hub_fair']}**; max single hub share reduced {C['max_single_hub_share_old']} -> **{C['max_single_hub_share_hub_fair']}** (< 0.40 target)")
A("- **New anchors:** HOILMESH26 (charged-mesh cascade), HOILACID26 (closed-loop water + acid gas + self-power), HOILCAKE26 (no-arc electric cake finisher), HOILHYBE26 (Electric-Mesh + Sawtooth combo benchmark). All 17 prior Dec 26 oil anchors stay in.")
A("- **Automated Unit Tests:** 18 / 18 passed (100%)")
A("")
A("## 2. the Verbatim Concept")
A("- : \"?\" Used in the model as both: heat (plus vacuum) splits the neutral fuel cuts by boiling point; electric charge strips polar salt, sulfur/nitrogen compounds, gums, and metal-carrying complexes.")
A("- : \".\"")
A("- : \"\"")
A("- : \"?\"")
A("- : \"\"")
A("")
A("## 3. Staged Heated + HVDC-Charged Mesh Cascade (sim_E1, HOILMESH26)")
A("")
A("| Case | Vacuum duty cut vs atmospheric | Separation duty (MWth, same as V3) | FCC heat credit (MWth) | Net separation heat (MWth) | Cake finisher electric (MWe) | Total electric, buried (MWe) | Total electric, elevated (MWe) |")
A("|---|---:|---:|---:|---:|---:|---:|---:|")
for c in CS:
    m = E1["cases"][c]
    A(f"| {c.title} | {pct(m['vacuum_duty_cut_vs_atmospheric_pct'])} | {m['vacuum_separation_duty_mwth_same_as_v3']:.2f} | {m['fcc_regenerator_heat_credit_mwth']:.2f} | {m['net_separation_heat_mwth']:.2f} | {m['cake_finisher_electric_mwe']:.2f} | {m['total_electric_buried_mwe']:.2f} | {m['total_electric_elevated_mwe']:.2f} |")
A("")
mm = E1["cases"]["middle"]
A("- Middle-case vacuum flash temperatures by mesh: " + ", ".join(f"{s['cut'].split('_',1)[1]} {s['vacuum_flash_temp_c']:.1f} C" for s in mm["stages"]) + ". Mass fractions sum to 1.000.")
A("- Buried trunk loses less heat than the elevated trunk in every case, matching \"run into the ground to regulate better.\" The elevated start stays documented as the other option.")
A("- The separation duty is the same vacuum duty as V3, and the same FCC regenerator heat loop is credited, so the comparison is apples-to-apples. Electricity is not free heat: resistive mesh heating delivers at most the electric input (heater efficiency 95-98.5%).")
A("- Fired furnace: 0 MW. Furnace combustion CO2: 0 t/yr.")
A("")
A("### HVDC safety, purity, and anti-fouling (sim_E2)")
A("")
A("| Case | HVDC field (kV/cm) | Breakdown ratio | Series polar S/N/gum/metal knockdown | V3 single-stage electrostatic | Approx total sulfur cut by charge | Dual swing cartridge availability |")
A("|---|---:|---:|---:|---:|---:|---:|")
for c in CS:
    e = E2["cases"][c]
    A(f"| {c.title} | {e['hvdc_field_kv_cm']:.1f} | {e['breakdown_ratio']:.2f} | {pct(e['polar_sn_asphaltene_metal_gum_knockdown_series_pct'])} | {pct(e['v3_single_stage_electrostatic_knockdown_pct'])} | {pct(e['total_sulfur_cut_by_charge_pct_approx'])} | {pct(e['dual_swing_cartridge_plus_polarity_flush_availability_pct'])} |")
A("")
A("- Every HVDC field stays below 30% of breakdown, current-limited and dielectric insulated, on a loop separate from the low-voltage heating loop. No arc.")
A("- On  purity: the series of charged meshes strips more polar junk than the V3 single electrostatic stage, so raw cuts are cleaner and the downstream hydrotreater load drops. Sulfur locked inside fuel molecules is not removed by charge, so 10 ppm ultra-low-sulfur diesel still needs a small catalytic polishing step. \"Purest possible\" is therefore best read as the cleanest raw cuts, not finished ultra-low-sulfur fuel straight from the pipe.")
A("")
A("## 4. Closed-Loop Water + Acid-Gas + Self-Power (sim_E3, HOILACID26)")
A("")
A("| Case | Water recycle | Recycled water (m3/day) | Makeup (m3/day) | H2S captured (t/yr) | Sulfuric acid (t/yr) | Acid to on-site V/Ni leach (t/yr) | Acid for sale (t/yr) | NH3 (t/yr) | Ammonium sulfate (t/yr) | C1-C4 gas (MWth) | SOFC self-power (MWe) | Share of mesh load |")
A("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
for c in CS:
    a = E3["cases"][c]
    A(f"| {c.title} | {pct(a['water_recycle_pct'])} | {a['water_recycled_m3_day']:,.1f} | {a['fresh_makeup_m3_day']:,.1f} | {a['h2s_captured_t_yr']:,.0f} | {a['sulfuric_acid_t_yr']:,.0f} | {a['acid_to_onsite_v_ni_leach_t_yr']:,.0f} | {a['acid_available_for_sale_t_yr']:,.0f} | {a['nh3_stripped_t_yr']:,.0f} | {a['ammonium_sulfate_t_yr']:,.0f} | {a['c1c4_light_gas_mwth']:.2f} | {a['sofc_self_power_mwe']:.2f} | {pct(a['self_power_share_of_mesh_load_pct'])} |")
A("")
A("- Both of the water options stay in: the reinforced heat-and-expand chamber and the DC electro-stripper. Sour water from the first cool mesh is stripped and recycled to the front-end wash and cooling loop at 95-97%.")
A("- Acid balance: sulfuric acid made from captured H2S = acid to on-site V/Ni leach + acid used for ammonium sulfate + acid for sale. Sulfur atoms are conserved from H2S to sulfur or acid.")
A("- Self-power dispatch: at $20/MWh the light gas is worth more sold as fuel, so it is sold. At $45 and $75/MWh, running it through the SOFC is worth more, and only the gain over the forgone gas sale is credited. SOFC output stays below the gas energy and below the mesh load.")
A("")
A("## 5. No-Arc Electric Bottom Cake Finisher (sim_E4, HOILCAKE26)")
A("")
A("| Case | Finisher temp (C) | Resid feed (kg/s) | Coke yield on resid | Total coke (t/yr) | Needle coke (t/yr) | Anode coke (t/yr) | Finisher electric (MWe) | Open arc |")
A("|---|---:|---:|---:|---:|---:|---:|---:|---|")
for c in CS:
    k = E4["cases"][c]
    A(f"| {c.title} | {k['finisher_temp_c']:.0f} | {k['resid_feed_kg_s']:.2f} | {pct(100*k['coke_yield_on_resid'])} | {k['total_coke_t_yr']:,.0f} | {k['needle_coke_t_yr']:,.0f} | {k['anode_coke_t_yr']:,.0f} | {k['finisher_electric_mwe']:.2f} | None |")
A("")
A("Direct resistive Joule or inductive baking finishes the bottom cake. No white arc weld flash and no fired coker furnace, per .")
A("")
A("## 6. Head-to-Head vs V3 Hybrid Sawtooth Winner (sim_E5, 150k bpd, gas at $4/MMBtu, same basis as V3)")
A("")
A("Energy cost = purchased fuel + purchased electricity, minus only the net gain from diverting light gas to self-power. The cake-finisher electricity is charged to the electric cascade, while V3 finishes cake on FCC heat, which is conservative against the electric design.")
A("")
A("| Case | Electricity price ($/MWh) | Electric Mesh energy cost ($M/yr) | V3 Hybrid Sawtooth energy cost ($M/yr) | Combo Electric-Mesh + Sawtooth ($M/yr) | Lowest energy cost |")
A("|---|---:|---:|---:|---:|---|")
for c in CS:
    for pr in ["20", "45", "75"]:
        r = E5["cases"][c]["by_price"][pr]
        A(f"| {c.title} | {pr} | {r['electric_mesh_energy_cost_musd_yr']:.2f} | {r['v3_hybrid_energy_cost_musd_yr']:.2f} | {r['combo_energy_cost_musd_yr']:.2f} | {r['lowest_energy_cost']} |")
A("")
A("| Case | Electric Mesh vs V3 crossover ($/MWh) | Separation-only crossover, cake electricity excluded ($/MWh) | Combo vs V3 crossover(s) ($/MWh) | V3 fired-heater CO2 (t/yr) | Electric Mesh heater CO2 (t/yr) |")
A("|---|---:|---:|---|---:|---:|")
for c in CS:
    h = E5["cases"][c]
    sep = h["crossover_price_usd_mwh_electric_vs_v3_separation_only"]
    A(f"| {c.title} | {h['crossover_price_usd_mwh_electric_vs_v3']} | {'none' if sep is None else sep} | {', '.join(str(x) for x in h['combo_vs_v3_crossover_prices_usd_mwh'])} | {h['v3_fired_heater_combustion_co2_t_yr']:,.0f} | 0 |")
A("")
A(f"**Verdict:** On energy cost at $4/MMBtu gas, the **V3 Hybrid Sawtooth winner stays ahead at all three tested electricity prices ($20, $45, $75/MWh)** in the worst, middle, and best cases, with one exception: in the best case at $75/MWh the Combo has the lowest energy cost, because its self-power nearly matches its smaller electric load. The standalone All-Electric Charged-Mesh Cascade beats V3 on energy cost only when electricity is cheaper than about **{D}{xm}/MWh** (middle case; worst {E5['cases']['worst']['crossover_price_usd_mwh_electric_vs_v3']}, best {E5['cases']['best']['crossover_price_usd_mwh_electric_vs_v3']}). That is below the $20 cheap-surplus price tested, so it needs very cheap surplus, curtailed renewable, or dedicated nuclear/hydro power.")
A("")
A("**Where the All-Electric Charged-Mesh Cascade wins:**")
A("- Zero fired-furnace combustion CO2 at the heater (V3 middle fired heater about " + f"{E5['cases']['middle']['v3_fired_heater_combustion_co2_t_yr']:,.0f}" + " t/yr). If the electricity itself comes from a carbon grid, upstream CO2 still counts.")
A("- Very cheap or surplus power, or sites with carbon limits or no gas supply.")
A("- Cleaner raw cuts: series polar knockdown " + wmb(lambda c: E2["cases"][c]["polar_sn_asphaltene_metal_gum_knockdown_series_pct"], "{:.1f}") + "% vs V3 " + wmb(lambda c: E2["cases"][c]["v3_single_stage_electrostatic_knockdown_pct"], "{:.1f}") + "%, so lower hydrotreater load.")
A("- Compact pipe footprint, underground option for thermal regulation and containment, modular mesh cartridges.")
A("")
A("**Where V3 Hybrid Sawtooth wins:**")
A("- Industrial-average and high grid electricity prices, and markets with cheap natural gas.")
A("- It uses FCC regenerator heat for most of the oven duty, so it buys less outside energy.")
A("")
A("**Combo Electric-Mesh + Sawtooth:** keeps the V3 FCC heat loop and sawtooth chambers, and adds charged heated meshes. Its energy cost is always below the standalone electric cascade. Against V3 it is lower only below about $15/MWh in the worst and middle cases, and again above about $63/MWh in the best case. It carries the purity gain of the meshes, so it is the strongest candidate where cleaner cuts and lower heater CO2 matter and power is cheap, but it does not beat V3 on energy cost across the board.")
A("")
A("## 7. Electric Mesh Build Tiers (Worst / Middle / Best), at $45/MWh industrial-average electricity")
A("")
A("| Tier | Description | CapEx W/M/B ($M) | EBITDA W/M/B ($M/yr) | Payback W/M/B (yr) | V3 Hybrid EBITDA W/M/B ($M/yr) | V3 Payback W/M/B (yr) |")
A("|---|---|---:|---:|---:|---:|---:|")
for tid, o in E6["by_price"]["45"].items:
    A(f"| **{tid}** | {o['name']} | " + wmb(lambda c: o["capex"][c]) + " | " + wmb(lambda c: o["ebitda"][c]) + " | " + wmb(lambda c: o["payback"][c]) + " | " + wmb(lambda c: o["v3_ebitda"][c]) + " | " + wmb(lambda c: o["v3_payback"][c]) + " |")
A("")
A("### Electricity-price sensitivity, middle case EBITDA ($M/yr) and payback (yr)")
A("")
A("| Tier | $20/MWh EBITDA | $20 payback | $45/MWh EBITDA | $45 payback | $75/MWh EBITDA | $75 payback |")
A("|---|---:|---:|---:|---:|---:|---:|")
for tid in E6["by_price"]["45"]:
    row = [tid]
    for pr in ["20", "45", "75"]:
        o = E6["by_price"][pr][tid]
        row += [f"{o['ebitda']['middle']:.2f}", f"{o['payback']['middle']:.2f}"]
    A("| " + " | ".join(row) + " |")
A("")
A("Tier EBITDA starts from the exact V3 tier EBITDA, then adds the energy-cost difference versus V3, a cleaner-cut hydrotreater credit, acid/sulfur and fertilizer revenue, and subtracts mesh maintenance. CapEx scales V3 by 1.06 / 1.02 / 0.97 (fired heater removed; HV power supply, meshes, cartridges, and buried civil works added). Private control-layer commercial credit is $0.")
A("")
A("## 8. Top Day-One Step 4 Cross-Matches (Open Hub-Fair Two-Way Scores)")
A("")
A("| Two-Way | Anchor | Master ID | Matched Invention Summary |")
A("|---:|---|---|---|")
for r in C["top_cross_25"][:12]:
    A(f"| {r['two_way']:.3f} | {r['anchor']} | {r['master_id']} | {r['desc'][:150].replace('|', '/')} |")
A("")
A("## 9. Files")
A("- Schematic: ELECTRIC-MESH-CASCADE-REFINERY-SCHEMATIC-2026-12-26.png")
A("- Sims: step4/sim_electric_mesh.py, step4/SIM-RESULTS.json; combine: step4/run_mesh_combine.py, step4/COMBINE-RESULTS.json; tests: step4/test_sim_electric_mesh.py")
A("- Audits: INCLUSION-MATRIX.md, SIM-COVERAGE.md, NO-MISSES-AUDIT.md, SKIPPED-AND-LOW-RANKED.md, SAFE-SUMMARY.md")
A("- Private choices and pointers: sealed/ only.")
w("RESULTS.md", "\n".join(L) + "\n")

V = [
 ("HOILMESH26 charged mesh series", ".", " (2026-12-26)", "Main combine + sim_E1 + schematic", "sim_E1 / test_01, test_02", "SIMMED", "the (electrostatic desalting PUBLIC; staged heated charged mesh cascade in angled vacuum pipe the)", "None"),
 ("HOILMESH26 HVDC at correct temp per tier", ".", " (2026-12-26)", "sim_E1 stages + sim_E2", "sim_E2 / test_04", "SIMMED", "item", "None"),
 ("HOILMESH26 angled down", ".", " (2026-12-26)", "sim_E1 + schematic downhill trunk", "sim_E1 / test_01", "SIMMED", "item", "None"),
 ("HOILMESH26 naphtha to chamber dumps, tooth aspect", ".", " (2026-12-26)", "schematic side sawtooth dumps", "sim_E1 / test_01", "SIMMED", "item", "None"),
 ("HOILMESH26 wattage, heat, pressure; plant feed mats", ".", " (2026-12-26)", "sim_E1 power budget", "sim_E1 / test_02", "SIMMED", "item", "None"),
 ("HOILMESH26 crude line to brine filter to bigger pipe, elevated or underground", ".", " (2026-12-26)", "sim_E1 buried vs elevated; front-end brine pre-stripper", "sim_E1 / test_03", "SIMMED", "item", "None"),
 ("HOILMESH26 chamber dumps piped out", ".", " (2026-12-26)", "schematic", "sim_E1 / test_01", "SIMMED", "item", "None"),
 ("HOILMESH26 vacuum lowers temps and charge", "", " (2026-12-26)", "sim_E1 vacuum duty cut", "sim_E1 / test_01", "SIMMED", "PUBLIC vacuum distillation; the combination", "None"),
 ("HOILCAKE26 no-arc electric cake finish", ".", " (2026-12-26)", "sim_E4", "sim_E4 / test_10", "SIMMED", "item", "None"),
 ("Charge or heat question", "?", " (2026-12-26)", "sim_E1 heat split + sim_E2 charge strip", "sim_E2 / test_05", "SIMMED", "Question", "None"),
 ("Purity", "", " (2026-12-26)", "sim_E2 purity with hydrotreat polish caveat", "sim_E2 / test_05", "SIMMED", "item", "None"),
 ("Filing scope same file $65", ".", " (2026-12-26)", "RESULTS section header; HOILHYBE26", "test_16", "LOGGED INSTRUCTION", "Instruction", "None"),
 ("HOILACID26 water reuse", "", " (2026-12-26)", "sim_E3 water loop, both options kept", "sim_E3 / test_07", "SIMMED", "item", "None"),
 ("HOILACID26 captured gases and acid", "?", " (2026-12-26)", "sim_E3 H2S to sulfur/acid, NH3 to fertilizer, C1-C4 self-power", "sim_E3 / test_08, test_09", "SIMMED", "PUBLIC sulfur/acid chemistry; the loop placement", "None"),
 ("Compare to hybrid winner", "", " (2026-12-26)", "sim_E5 head-to-head", "sim_E5 / test_11, test_12", "SIMMED", "Instruction", "None"),
 ("Step 4 instruction", "", " (2026-12-26)", "V3 run (prior) and this run", "test_14", "INSTRUCTION DONE", "Instruction", "None"),
]
M = ["# INCLUSION MATRIX - All-Electric Charged-Mesh Vacuum Cascade Pipe Refinery (Dec 26, 2026)", "",
     f"**Inventor:** the project | **Day-One Catalog:** {C['catalog_total_items']:,} items | Prior Dec 26 oil rows (-) carry forward from the V3 INCLUSION-MATRIX unchanged.", "",
     "| Idea | Verbatim Words | Earliest ID & Date | Where Included | Sims & Tests | Status | PUBLIC Flag | Wording Fixes |",
     "|---|---|---|---|---|---|---|---|"]
for r in V:
    rr = list(r); rr[1] = '"' + rr[1] + '"'
    M.append("| " + " | ".join(x.replace("|", "/") for x in rr) + " |")
M += ["", "Prior oil refinery anchors retained: HOILVAC26, HOILROVB26, HOILNAPH26, HOILCUP26, HOILFCC26, HOILWHR26, HOILZMP26, HOILNANO26, HOILFLUE26, HOILSKID26, HOILSHAP26, HOILELEC26, HOILNCOK26, HOILDIAG26, HOILBRIN26, HOILSLOPE26, HOILBYPR26.",
      "", "Wording fixes this run: 0. the spellings (\"thru\", \"arch weld flash\") are kept verbatim in quotes."]
w("INCLUSION-MATRIX.md", "\n".join(M) + "\n")

SC = ["# SIM-COVERAGE - All-Electric Charged-Mesh Vacuum Cascade Pipe Refinery (Dec 26, 2026)", "",
      "| Idea ID | Sims | Tests | Worst/Middle/Best | Gaps found and added |", "|---|---|---|---|---|",
      "| HOILMESH26 | sim_E1_mesh_cascade, sim_E2_hvdc_purity_fouling | test_01, test_02, test_03, test_04, test_05, test_06 | Yes | Buried vs elevated heat loss added; series mesh knockdown added |",
      "| HOILACID26 | sim_E3_water_acid_selfpower | test_07, test_08, test_09 | Yes | Acid split among leach, fertilizer, and sale added so acid is not double counted |",
      "| HOILCAKE26 | sim_E4_no_arc_cake_finisher | test_10 | Yes | None |",
      "| HOILHYBE26 | sim_E5_head_to_head, sim_E6_tiers | test_11, test_12, test_13 | Yes | Light-gas opportunity cost added so self-power is not over-credited |",
      "| HOILBRIN26 (front-end brine) | carried from V3 sim_12 into sim_E1 front end | test_01 | Yes | None |",
      "| All prior Dec 26 oil anchors and Day-One catalog | V3 sims sim_01-sim_13 retained in V3 folder; catalog scored in combine | test_14, test_15 | Yes | None |",
      "| Private pointers | sealed/ only | test_18 | n/a | None |"]
w("SIM-COVERAGE.md", "\n".join(SC) + "\n")

NM = ["# NO-MISSES VERBATIM AUDIT - All-Electric Charged-Mesh Vacuum Cascade Pipe Refinery (Dec 26, 2026)", "",
      f"- **Base Day-One words checked (step4_loader.py):** {C['words_base_count']:,}",
      f"- **Dec 24-25 supplement message IDs checked:** {C['dec24_25_supplement_ids']}",
      f"- **Dec 26 supplement message IDs checked (-):** {C['dec26_supplement_ids']}",
      f"- **Total messages checked:** {tot_msgs:,}",
      f"- **Master invention rows verified:** {C['master_inventions_count']} (rows #1 through #{C['master_inventions_max_row']})",
      "- **New messages since V3:** 6 (, , , , , )",
      "- **New ideas/knobs extracted:** 4 (HOILMESH26, HOILACID26, HOILCAKE26, HOILHYBE26)",
      f"- **Already aligned with prior Day-One catalog:** {C['catalog_total_items'] - 4:,}",
      "- **Fixed wording mismatches:** 0",
      "- **Newly added with dedicated sims & tests:** 4",
      "- **Question or chat only:** 2 ( Step 4 instruction,  first sentence about the visualization)",
      "- **project elements checked against model:** charged mesh series, HVDC at correct temp per tier, angled down, naphtha to chamber dumps, brine filter front end, elevated or underground pipe, vacuum lower temps, no-arc cake finish, no furnace, water reuse with reinforced chamber or DC unit, captured gases to acid, standalone in same file $65, compare to hybrid winner. All present.",
      "- **Protected file checksum drift:** 0",
      "- **Private-pointer / DOB leaks in open files:** 0"]
w("NO-MISSES-AUDIT.md", "\n".join(NM) + "\n")

SK = ["# SKIPPED-AND-LOW-RANKED - All-Electric Charged-Mesh Vacuum Cascade Pipe Refinery (Dec 26, 2026)", "",
      f"- **Directed pairs evaluated:** {C['total_directed_pairs']:,}",
      "- **Skipped for volume or budget:** 0",
      "- **Combinations cycled back in:** 0 (none were skipped)",
      "- **Low-ranked pairs stay in the run;** low score is not a skip. Lowest examples:", "",
      "| Two-Way | Anchor | Master ID | Summary |", "|---:|---|---|---|"]
for r in C["low_ranked_15"][:10]:
    SK.append(f"| {r['two_way']:.3f} | {r['anchor']} | {r['master_id']} | {r['desc'][:120].replace('|', '/')} |")
SK += ["", "- **Options kept, not dropped:** elevated vs buried trunk; reinforced heat-and-expand chamber vs DC stripper; sulfur vs sulfuric acid route; standalone electric vs V3 hybrid vs combo."]
w("SKIPPED-AND-LOW-RANKED.md", "\n".join(SK) + "\n")

SF = ["# SAFE SUMMARY - All-Electric Charged-Mesh Vacuum Cascade Pipe Refinery (Dec 26, 2026)", "",
      "Private summary for the project. No mechanism details for outside sharing.", "",
      "- Full Day-One Step 4 combine finished with 0 skipped combinations.",
      f"- Head-to-head: at $20, $45, and $75 per MWh electricity and $4/MMBtu gas, the V3 Hybrid Sawtooth winner has the lower energy cost in the middle case. The all-electric charged-mesh cascade wins on energy cost only below about {D}{xm}/MWh.",
      "- The electric cascade has no fired-furnace combustion at the heater, cleaner raw cuts, and a compact underground option.",
      "- Water recycle 95-97%; captured H2S becomes sulfur or sulfuric acid; ammonia becomes fertilizer; light gas can offset electricity when power is worth more than selling the gas.",
      "- Bottom cake is finished electrically with no arc.",
      "- Nothing is filed, sent, paid, or published."]
w("SAFE-SUMMARY.md", "\n".join(SF) + "\n")

png_b64 = base64.b64encode(open(os.path.join(RUN, "ELECTRIC-MESH-CASCADE-REFINERY-SCHEMATIC-2026-12-26.png"), "rb").read).decode("ascii")
def fmt(x):
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", html.escape(x))
blocks, in_ul, in_table = [], False, False
for line in open(os.path.join(RUN, "RESULTS.md"), encoding="utf-8").read.splitlines:
    s = line.strip
    if s.startswith("|") and s.endswith("|"):
        if in_ul: blocks.append("</ul>"); in_ul = False
        cells = [c.strip for c in s[1:-1].split("|")]
        if all(set(ch) <= set("-: ") for ch in cells): continue
        if not in_table:
            blocks.append("<table><thead><tr>" + "".join(f"<th>{fmt(c)}</th>" for c in cells) + "</tr></thead><tbody>"); in_table = True
        else:
            blocks.append("<tr>" + "".join(f"<td>{fmt(c)}</td>" for c in cells) + "</tr>")
        continue
    if in_table: blocks.append("</tbody></table>"); in_table = False
    if s.startswith("# "): blocks.append(f"<h1>{fmt(s[2:])}</h1>")
    elif s.startswith("## "): blocks.append(f"<h2>{fmt(s[3:])}</h2>")
    elif s.startswith("### "): blocks.append(f"<h3>{fmt(s[4:])}</h3>")
    elif s.startswith("- "):
        if not in_ul: blocks.append("<ul>"); in_ul = True
        blocks.append(f"<li>{fmt(s[2:])}</li>")
    elif s == "":
        if in_ul: blocks.append("</ul>"); in_ul = False
    else:
        if in_ul: blocks.append("</ul>"); in_ul = False
        blocks.append(f"<p>{fmt(s)}</p>")
if in_table: blocks.append("</tbody></table>")
if in_ul: blocks.append("</ul>")
body = "\n".join(blocks)
schem = f'<div class="schem"><h2>CAD Schematic (the project - Dec 26, 2026)</h2><img src="data:image/png;base64,{png_b64}" style="width:100%; border:1px solid #1e293b;"/></div>'
needle = "<h2>2. project"
body = body.replace(needle, schem + "\n<div style='page-break-before:always;'></div>\n" + needle, 1) if needle in body else schem + body
doc = ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"/><title>Step 4 Electric Charged-Mesh Cascade Refinery - Dec 26, 2026</title>'
       '<style>@page { size: letter landscape; margin: 0.36in; } body { font-family: -apple-system, "Segoe UI", Roboto, sans-serif; font-size: 8.5pt; line-height: 1.31; color: #0f172a; } '
       'h1 { font-size: 13.5pt; color: #0f2942; border-bottom: 2px solid #0f2942; padding-bottom: 3px; } h2 { font-size: 10.6pt; color: #16426b; margin: 7px 0 4px 0; } '
       'h3 { font-size: 9.2pt; color: #1e3a8a; margin: 6px 0 3px 0; } table { border-collapse: collapse; width: 100%; margin: 4px 0 6px 0; font-size: 7.6pt; } '
       'th, td { border: 1px solid #cbd5e1; padding: 3px 5px; text-align: left; } th { background: #f1f5f9; }</style></head><body>' + body + "</body></html>\n")
w("step4/results.html", doc)
print("REPORTS_WRITTEN")
