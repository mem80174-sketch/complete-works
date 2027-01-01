#!/usr/bin/env python3
import json
R = json.load(open("/workspace/legal/09-new-ideas/cybertruck_construction_economics_dec18.json"))
S = R["sources"]; C = R["configs"]; V = R["factory_volume"]; PR = R["parts_reuse"]
def m(x):
    if x is None: return "n/a"
    x = float(x)
    return ("-$" if x < 0 else "$") + f"{abs(x):,.0f}"
def mm(x): return f"${x/1e6:,.1f}M" if x >= 0 else f"-${abs(x)/1e6:,.1f}M"
L = []
w = L.append
w("# Cybertruck Construction-Truck Fleet: Engineering, Competitor, and Profit-Margin Model")
w("")
w('Prepared Dec 18, 2026 (PT) for the project\'s "save the Cybertruck" plan (MYSTERIUM-BUNDLE-002 Part III, unfiled and private). Local analysis only. No patent packet was modified and nothing was sent or uploaded.')
w("")
w("Tags: **[PUBLISHED]** means the number comes from the linked public source. **[ASSUMED]** means it is a modeling assumption chosen for this study, not a published figure. All computed values come from `CYBERTRUCK-CONSTRUCTION-FLEET-ECONOMICS-DEC18.py` and are stored in `cybertruck_construction_economics_dec18.json`.")
w("")
w("## 0. Context that changes the plan")
w("")
w("- On Nov 6, 2026, Elon Musk said Tesla will wind down Cybertruck production at Giga Texas around mid-2027 to make room for Cybercab ([CNBC](" + S["cnbc_end"] + "), [Electrek](" + S["electrek_end"] + ")). On Nov 11, 2026 he extended production through the end of summer 2027 to work through the order backlog ([InsideEVs](" + S["insideevs_extend"] + ")).")
w("- On Nov 10, 2026, Unplugged Performance publicly offered to take over Cybertruck production with investor funding, and said it would also build a three-row CyberSUV and an unmanned CyberCargo hauler, with Tesla receiving a license fee plus FSD/Robotaxi revenue ([Electrek](" + S["electrek_up"] + ")).")
w("- Tesla's Q3 2026 update lists Giga Texas Cybertruck installed capacity at >125,000 units/yr and Texas 4680 capacity at >40 GWh/yr ([Tesla Q3 2026 deck](" + S["tesla_q3_2026"] + ")). Electrek estimates Q3 2026 Cybertruck deliveries at 7,000 to 8,000, a pace of about 28,000 to 32,000 a year, roughly a quarter of installed capacity ([Electrek](" + S["electrek_end"] + ")). Cox Automotive estimates US sales of 20,237 in 2025, down from 38,965 in 2024 ([CNBC](" + S["cnbc_end"] + ")).")
w("- So \"saving\" the Cybertruck now means giving the line and its parts (4680 packs, drive units, electronics) a second, commercial demand source before or after the wind-down, whether Tesla keeps it or a licensee such as Unplugged runs it.")
w("")
w("## 1. Short answers")
w("")
a_ct = PR["A"]["material_cost_share_normal_pct"]; b_ct = PR["B"]["material_cost_share_normal_pct"]; c_ct = PR["C"]["material_cost_share_normal_pct"]
w(f"1. **Cybertruck parts only? No.** The reusable Cybertruck parts are the 4680 battery packs, drive units, 48V/LV electronics, thermal loops, charging hardware, and compute/cameras. By an assumed cost partition, those are about {PR['base_pickup_cost_share_reusable_into_construction_trucks_pct']:.0f}% of what a base Cybertruck costs to build. The stainless exoskeleton, castings, suspension, steering knuckles, half-shafts, brakes, wheels, tires, and cab do not carry over to these heavy trucks (26,000 lb GVWR for the Class 6 up to roughly 150,000 lb gross weight for a loaded 40-ton hauler, the latter [ASSUMED]). In the construction truck itself, Cybertruck-origin parts are about {a_ct['cybertruck_origin']:.0f}% (Class 6) and {b_ct['cybertruck_origin']:.0f}% (Class 7-8) of material cost. The off-road hauler is about {c_ct['cybertruck_origin']:.0f}% Cybertruck plus {c_ct['semi_origin']:.0f}% Tesla Semi drive system. The heavy frame, axles, suspension, brakes, tires, and work body (about {a_ct['third_party']:.0f}% to {c_ct['third_party']:.0f}%) come from third-party heavy-truck suppliers.")
nA = C["A"]["tco"]["normal_closed_site_single_shift_diesel"]; nB = C["B"]["tco"]["normal_closed_site_single_shift_diesel"]; nC = C["C"]["tco"]["normal_closed_site_single_shift_diesel"]
w(f"2. **Better than the competition? Yes on closed sites, no on public roads with a safety driver.** Normal case, closed site, compared with a one-shift diesel truck on equal work: the autonomous truck saves about {m(nA['annual_saving_equal_work'])} (Class 6), {m(nB['annual_saving_equal_work'])} (Class 7-8), and {m(nC['annual_saving_equal_work'])} (off-road hauler) per truck per year. Manned electric competitors still pay a driver, so their 5-year cost is close to diesel. If a safety driver must stay on board for public-road work, the saving disappears or turns negative.")
gpn = {k: C[k]["bom"]["normal"]["gross_profit"] for k in "ABC"}; gpw = {k: C[k]["bom"]["worst"]["gross_profit"] for k in "ABC"}
w(f"3. **Does it make money? In the normal and best cases, yes. In the worst case, no.** Normal-case gross profit per truck after build cost, channel margin, and a license royalty: {m(gpn['A'])} (Class 6), {m(gpn['B'])} (Class 7-8), {m(gpn['C'])} (hauler). Worst case: {m(gpw['A'])}, {m(gpw['B'])}, {m(gpw['C'])}.")
vn = V["normal"]
w(f"4. **Factory volume.** With the assumed sales mix, each construction truck uses {vn['weighted_packs_per_truck']} Cybertruck battery packs on average. About {vn['construction_trucks_to_replace_current_cybertruck_pack_volume']:,.0f} construction trucks a year would use as many packs as today's Cybertruck pace (about 30,000 a year). About {vn['construction_trucks_for_60pct_of_125k_capacity']:,.0f} a year would load the pack and drive-unit lines to 60% of the 125,000 installed capacity. In the normal case, about {vn['construction_trucks_to_cover_line_with_current_consumer_volume']:,.0f} a year (consumer sales continue at today's pace) or {vn['construction_trucks_to_cover_line_with_zero_consumer_volume']:,.0f} a year (consumer sales stop) would earn enough gross profit to carry an assumed $1.0B yearly line fixed cost. These fixed-cost and margin figures are assumptions because Tesla does not publish them.")
w("")
w("## 2. Parts reuse reality check")
w("")
w("### 2.1 What carries over from one base Cybertruck")
w("")
w("| Base Cybertruck cost group | Share of base build cost | Reuse in construction trucks |")
w("|---|---|---|")
lab = {"PACK": "Yes, as ganged energy packs (needs new non-structural enclosure, mounts, HV junction)", "REUSE": "Yes, with heavy-duty mounting, cooling, and gearing changes", "PART": "Partly, in command pickups and spares", "NO": "No"}
for k, v in PR["base_partition"].items():
    w(f"| {k} | {v['share']*100:.0f}% [ASSUMED] | {lab[v['class']]} |")
w(f"| **Reusable total** | **{PR['base_pickup_cost_share_reusable_into_construction_trucks_pct']:.0f}%** | |")
w("")
w(f"Counting partial reuse of interior and cabin parts at an assumed {R['assumed_inputs']['salvage_share_of_base_pickup']['value']*100:.0f}% salvage, about {PR['effective_base_pickup_value_carried_pct_incl_salvage']:.1f}% of base pickup value carries forward. The battery share (24%) is anchored loosely to the published pack weight share of about 24% of Cybertruck AWD weight ([InsideEVs battery passport](" + S["insideevs_passport"] + ")); Tesla does not publish a cost breakdown, so every share in this table is [ASSUMED].")
w("")
w("### 2.2 Where each construction-truck part comes from")
w("")
w("| Subsystem | Class 6 site dump (A) | Class 7-8 tandem dump / mixer (B) | Class 8 off-road hauler (C) |")
w("|---|---|---|---|")
w(f"| Battery | 2 Cybertruck 123 kWh packs = 246 kWh (Cybertruck) | 3 packs = 369 kWh (Cybertruck) | 4 packs = 492 kWh (Cybertruck); Tesla Semi 548 kWh Standard Range pack is an alternative ([Electrek]({S['electrek_semi_batt']})) |")
w("| Traction drive | 2 Cybertruck drive units (Cybertruck) | 4 Cybertruck drive units (Cybertruck) | Tesla Semi tri-motor system, 800 kW ([Electrek](" + S["electrek_semi_batt"] + ")) |")
w("| Gearing | Heavy reduction axle needed (third party) | Heavy tandem reduction axles (third party) | Off-road axles with final drives (third party) |")
w("| Frame, suspension, brakes, tires | Heavy ladder frame, air brakes (third party) | Heavy ladder frame, tandem, air brakes (third party) | Articulated or rigid off-road frame (third party) |")
w("| Work body | Dump body + electric hoist (third party) | Dump body or mixer drum + electric drive (third party) | Hauler body + hoist (third party) |")
w("| Electronics, thermal, compute | Cybertruck 48V/LV, thermal loops, FSD compute, cameras | Same | Same, plus Semi high-power HV parts |")
w("| Steering/braking actuation | Cybertruck steer-by-wire hardware is sized for a pickup; heavy steer axle needs commercial steering gear with by-wire actuators (third party + controls) | Same | Same |")
w("")
w("| Normal case, share of material cost | A | B | C |")
w("|---|---|---|---|")
w(f"| Cybertruck-origin | {a_ct['cybertruck_origin']}% | {b_ct['cybertruck_origin']}% | {c_ct['cybertruck_origin']}% |")
w(f"| Tesla Semi-origin | {a_ct['semi_origin']}% | {b_ct['semi_origin']}% | {c_ct['semi_origin']}% |")
w(f"| Third-party heavy hardware and autonomy hardware | {a_ct['third_party']}% | {b_ct['third_party']}% | {c_ct['third_party']}% |")
w("")
w("Factory-volume view: each construction truck consumes 2 to 4 Cybertruck battery packs, so one construction truck keeps the 4680 pack line as busy as 2 to 4 pickups. It does not use the stainless exoskeleton, stamping, casting, paint, or pickup final-assembly stations, so those stations only stay busy if normal Cybertrucks and command pickups keep being built.")
w("")
w("### 2.3 Engineering limits (honest)")
w("")
w("- The Cybertruck 4680 pack is a structural pack ([InsideEVs](" + S["insideevs_passport"] + ")). In a ladder-frame truck it is no longer structure, so it needs a protective enclosure and mounts. Parallel packs need HV junction, fusing, and thermal plumbing engineering.")
w(f"- Cybertruck payload is at most 2,500 lb and towing at most 11,000 lb ([Wikipedia spec table]({S['wiki_ct']})). Its axles, suspension, brakes, and tires cannot carry Class 6-8 loads.")
w("- Pickup drive units are geared for road speed (single-speed 15:1, [Wikipedia](" + S["wiki_ct"] + ")). Loaded dump trucks and haulers climbing grades need extra reduction in the axles or a separate reduction gearbox [ASSUMED engineering judgment].")
w("- Cab-free trucks lose the cab as a sensor and cooling location; a sensor mast and sealed electronics bay are added.")
w("")
w("## 3. Published benchmarks used")
w("")
w("### 3.1 Cybertruck and Tesla Semi")
w("")
w("| Item | Value | Source |")
w("|---|---|---|")
rows = [
 ("Cybertruck battery", "123 kWh, 1,344 4680 cells, 816 V, 1,589.5 lb", "insideevs_passport"),
 ("Cybertruck DC charging", "up to 350 kW at 800 V; 48 V LV system; steer-by-wire", "wiki_ct"),
 ("Cybertruck curb weight", "6,660 lb AWD; 6,901 lb Cyberbeast", "wiki_ct"),
 ("Cyberbeast output", "845 hp tri-motor", "autopian_motors"),
 ("Cybertruck price", "dual motor from $74,990 (Aug 2026); Cyberbeast $110,000 (Nov 2026)", "insideevs_extend"),
 ("Giga Texas Cybertruck capacity", ">125,000 units/yr installed", "tesla_q3_2026"),
 ("Texas 4680 capacity", ">40 GWh/yr installed", "tesla_q3_2026"),
 ("Tesla Semi batteries", "548 kWh Standard Range; 822 kWh Long Range (CARB filing)", "electrek_semi_batt"),
 ("Tesla Semi drive / curb / ePTO", "800 kW tri-motor; SR curb under 20,000 lb, LR 23,000 lb; ePTO up to 25 kW", "electrek_semi_specs"),
 ("Tesla Semi price", "$290,000 Long Range quoted; about $260,000 Standard Range estimated", "electrek_semi_price"),
 ("Tesla automotive gross margin", "18.5% GAAP, latest quarter in Q3 2026 deck (company-wide, not Cybertruck)", "tesla_q3_2026"),
]
for a_, b_, s_ in rows:
    w(f"| {a_} | {b_} [PUBLISHED] | [link]({S[s_]}) |")
w("")
w("### 3.2 Diesel and electric competitors")
w("")
w("| Vehicle | Price or spec | Source |")
w("|---|---|---|")
rows = [
 ("New single-axle Class 6/7 dump", "$95,000-$135,000", "truckerwiki"),
 ("New tandem-axle Class 8 dump", "$185,000-$245,000", "truckerwiki"),
 ("Dump body upfit share of invoice", "$25,000-$65,000", "truckerwiki"),
 ("2024 Ford F750 4x2 dump (new)", "$93,000", "customtruck_dumps"),
 ("2026 Freightliner M2106 4x2 dump (new)", "$120,510", "customtruck_dumps"),
 ("2027 Freightliner M2106 6x4 dump (new)", "$190,851", "customtruck_dumps"),
 ("2025 Peterbilt 567 8x4 dump (new)", "$250,914", "customtruck_dumps"),
 ("2023 Battle Motors LNT electric dump", "$364,106", "customtruck_dumps"),
 ("2025 Peterbilt 567 tandem 9 yd mixer", "$185,000 sale price", "peterbilt567_mixer"),
 ("Mack MD Electric", "150 or 240 kWh, up to 230 mi, max payload 19,400 lb; MSRP $285,000 with 26 ft box (specs: Mack; price: CommercialEVs listing)", "mack_md_price"),
 ("Freightliner eM2", "194 / 291 kWh usable, 26,000-33,000 lb GVWR, 180 or 250 mi", "em2"),
 ("Freightliner eM2 base MSRP", "$250,000-$310,000 approx (secondary source)", "ae_em2"),
 ("Volvo VNR Electric", "565 kWh, up to 275 mi", "vnr"),
 ("Volvo VNR Electric base price", "about $350,000 (secondary source)", "ae_vnr"),
 ("Articulated dump trucks MSRP", "Volvo A40G $540,000; Cat 745 $680,000; Bell B30E $245,000", "adt"),
]
for a_, b_, s_ in rows:
    w(f"| {a_} | {b_} [PUBLISHED] | [link]({S[s_]}) |")
w("")
w("### 3.3 Operating costs, energy prices, driver cost")
w("")
w("| Item | Value | Source |")
w("|---|---|---|")
d = R["driver"]
rows = [
 ("Heavy and tractor-trailer truck driver median wage", "$58,640/yr (May 2025)", "bls_ooh"),
 ("Private industry wages share of total compensation", "70.0% (Sept 2026); benefits 30.0%", "bls_ecec"),
 ("ATRI 2025 repair and maintenance", "$0.215/mile", "atri"),
 ("ATRI 2025 tires", "$0.050/mile", "atri"),
 ("ATRI 2025 truck insurance premiums", "$0.106/mile", "atri"),
 ("US on-highway diesel, Dec 2026 average", "$5.150/gal (Dec 14, 2026: $5.015)", "diesel"),
 ("US electricity, Sept 2026", "14.27 cents/kWh commercial; 9.52 cents/kWh industrial", "eia_elec"),
 ("Large diesel dump fuel economy", "4-6 mpg budgeting range", "dump_mpg"),
 ("Class 8 vocational (dump, mixer) fuel economy", "3.5-5.5 mpg", "class_mpg"),
 ("Class 6 / Class 7 fuel economy", "8-13 mpg / 6-9 mpg (includes delivery trucks)", "class_mpg"),
 ("Li-ion battery pack price, 2025 average", "$108/kWh", "bnef"),
 ("US Class 4-7 retail sales, Dec 2025", "19,082 units", "tt_medium"),
]
for a_, b_, s_ in rows:
    w(f"| {a_} | {b_} [PUBLISHED] | [link]({S[s_]}) |")
w(f"| Fully loaded driver, one shift | {m(d['fully_loaded_single_shift_year'])}/yr = $58,640 / 0.70 (computed) | derived |")
w("")
w("### 3.4 Autonomy regulation")
w("")
w("- Public roads: FMCSA's rulemaking on ADS-equipped commercial motor vehicles is still at proposed-rule stage (RIN 2126-AC17; NPRM targeted for August 2026 in the agenda) ([reginfo.gov](" + S["fmcsa_ads"] + "), [Land Line](" + S["landline"] + ")). Public-road driverless operation therefore remains a regulatory and insurance hurdle, and many deployments keep a safety driver.")
w("- Closed sites: driverless haulage already runs commercially in quarries and mines. Heidelberg Materials passed two million autonomously hauled tons at its Lake Bridgeport quarry in Texas using Pronto's camera-based system on Cat and Komatsu trucks ([Pronto](" + S["pronto"] + ")). Komatsu reports commissioning 1,000 ultra-class autonomous haul trucks ([Komatsu](" + S["komatsu_ahs"] + ")). Closed quarries, mines, and fenced megaproject sites are the natural launch market.")
w("")
w("## 4. Unit BOM, price, and gross margin")
w("")
for k in "ABC":
    e = C[k]
    w(f"### 4.{'ABC'.index(k)+1} Config {k}: {e['name']}")
    w("")
    w("| BOM line (origin) | Worst | Normal | Best |")
    w("|---|---|---|---|")
    items = e["bom"]["normal"]["items"]
    for i, it in enumerate(items):
        w(f"| {it['item']} ({it['origin']}) | {m(e['bom']['worst']['items'][i]['cost'])} | {m(it['cost'])} | {m(e['bom']['best']['items'][i]['cost'])} |")
    for lab_, key in [("Material cost", "material_cost"), ("Integration labor and overhead", "integration_labor_overhead"), ("Build cost", "build_cost"), ("Target selling price", "selling_price"), ("Channel margin, warranty, delivery", "channel_margin_cost"), ("License royalty to Tesla", "license_royalty_cost"), ("Gross profit per truck", "gross_profit")]:
        w(f"| **{lab_}** | {m(e['bom']['worst'][key])} | {m(e['bom']['normal'][key])} | {m(e['bom']['best'][key])} |")
    w(f"| **Gross margin** | {e['bom']['worst']['gross_margin_pct']}% | {e['bom']['normal']['gross_margin_pct']}% | {e['bom']['best']['gross_margin_pct']}% |")
    w("")
    w(f"Battery {e['battery_kwh']} kWh ({e['battery_lb']:,.0f} lb). Estimated energy per shift {e['energy_per_shift_kwh']} kWh, so about {e['shifts_per_charge']} shifts per charge [ASSUMED duty cycle]. Estimated curb weight change versus a diesel equivalent: {e['payload_change_lb_vs_diesel']:+,.0f} lb of payload (positive means more payload), from assumed diesel tare {e['diesel_tare_lb_assumed']:,} lb [ASSUMED].")
    w("")
w("Config B battery note: 3 packs (369 kWh) give only about 1.14 shifts per charge under the assumed duty cycle, so two-shift days need a midday or opportunity charge from the command hub, or a 4th pack (492 kWh) at extra cost and weight.")
w("")
w("Price anchors: diesel references and electric competitor prices are listed in section 3.2. Target prices sit above diesel and below manned electric competitors, because the buyer's case rests on removing the driver cost on closed sites, not on beating diesel on sticker price.")
w("")
w("Sensitivity reading: the worst case combines high component costs, low selling price, a 5% license royalty, and a 15% channel cost, and every configuration loses money. The plan needs disciplined pricing (no deep discount against diesel), tight third-party frame and axle sourcing, and a royalty no higher than a few percent.")
w("")
w("## 5. Five-year TCO and competitor comparison")
w("")
w("Operating assumptions [ASSUMED]: 250 workdays, 8-hour shifts, one driver per manned shift. Miles per shift: Class 6 site dump 50, Class 7-8 dump 70, off-road hauler 45. Fuel economy used: 8.0, 4.5, 3.5 mpg. Electric use: 2.0, 3.2, 6.0 kWh/mile plus idle/PTO energy. Autonomous trucks run 1.5 / 1.8 / 2.0 shifts per day (worst / normal / best) times an uptime factor of 0.90 / 0.95 / 1.00, because they do not need breaks or shift changes. \"Equal-work\" saving compares cost per one-shift-equivalent of work, so extra autonomous hours count as extra work, not free savings.")
w("")
for k in "ABC":
    e = C[k]
    w(f"### 5.{'ABC'.index(k)+1} Config {k}: {e['name']}")
    w("")
    w("| Scenario | Diesel manned $/yr | project autonomous $/yr | Raw annual difference | Equal-work saving per one-shift-equivalent per year | 5-yr equal-work saving |")
    w("|---|---|---|---|---|---|")
    names = {"worst_closed_site_single_shift_diesel": "Worst, closed site, diesel 1 shift", "normal_closed_site_single_shift_diesel": "Normal, closed site, diesel 1 shift", "best_closed_site_single_shift_diesel": "Best, closed site, diesel 1 shift", "normal_closed_site_two_shift_diesel": "Normal, closed site, diesel 2 shifts vs autonomous 2 shifts", "best_closed_site_three_shift_diesel": "Best, closed site, diesel 3 shifts vs autonomous 3 shifts", "normal_public_road_safety_driver": "Normal, public road, safety driver kept, autonomous 1 shift (for C this is hypothetical; off-road haulers work on closed sites)"}
    for kk, t in e["tco"].items():
        w(f"| {names[kk]} | {m(t['diesel']['total_per_year'])} | {m(t['autonomous']['total_per_year'])} | {m(t['annual_saving_raw'])} | {m(t['annual_saving_equal_work'])} | {m(t['five_year_saving_equal_work'])} |")
    if "manned_ev_competitor_tco_normal" in e:
        me = e["manned_ev_competitor_tco_normal"]
        w("")
        w(f"Manned electric competitor (normal case, driver kept, midpoint price {m(me['ev_competitor_price_mid'])}): about {m(me['total_per_year'])}/yr versus diesel {m(me['diesel_manned_total_per_year'])}/yr, a difference of {m(me['saving_vs_diesel'])}/yr. Electrification alone does not beat diesel on 5-year cost at these vocational mileages; removing the driver does.")
    w("")
t = C["B"]["tco"]["normal_closed_site_single_shift_diesel"]
w("Normal-case annual cost breakdown, Config B, closed site, diesel one shift:")
w("")
w("| Cost line | Diesel manned | project autonomous |")
w("|---|---|---|")
dd = t["diesel"]; aa = t["autonomous"]
w(f"| Capital (price / 5 yr) | {m(dd['capital_per_year'])} | {m(aa['capital_per_year'])} |")
w(f"| Fuel or energy | {m(dd['fuel'])} | {m(aa['energy'])} |")
w(f"| Maintenance | {m(dd['maintenance'])} | {m(aa['maintenance'])} |")
w(f"| Tires | {m(dd['tires'])} | {m(aa['tires'])} |")
w(f"| Insurance | {m(dd['insurance'])} | {m(aa['insurance'])} |")
w(f"| Driver or remote supervision | {m(dd['driver'])} | {m(aa['remote_supervision'])} |")
w(f"| Autonomy software | $0 | {m(aa['autonomy_software'])} |")
w(f"| Site charging and command hub share | $0 | {m(aa['site_charging_hub_share'])} |")
w(f"| **Total** | **{m(dd['total_per_year'])}** | **{m(aa['total_per_year'])}** |")
w("")
w(f"The driver line ({m(dd['driver'])} fully loaded) is the largest single diesel cost. The autonomous truck replaces it with remote supervision of {m(aa['remote_supervision'])} per truck (one supervisor per 5 trucks, normal case).")
w("")
w("## 6. Factory-volume and \"save the Cybertruck\" math")
w("")
w("Sales mix [ASSUMED]: 40% Class 6, 40% Class 7-8, 20% off-road hauler. Command pickups follow Part III fleet ratios of 2 / 5 / 12 trucks per command pickup (worst / normal / best).")
w("")
for case in ["worst", "normal", "best"]:
    v = V[case]
    w(f"### 6.{['worst','normal','best'].index(case)+1} {case.capitalize()} case")
    w("")
    w(f"Weighted gross profit per construction truck: {m(v['weighted_gross_profit_per_truck'])}. Assumed line fixed cost {m(v['assumed_line_fixed_cost_musd']*1e6)}/yr [ASSUMED]; assumed Cybertruck gross margin {v['assumed_cybertruck_gross_margin']*100:.0f}% [ASSUMED].")
    w("")
    w("| Construction trucks/yr | Pack equivalents | + command pickups | Share of 125k capacity | 4680 GWh | Share of 40 GWh | Command pickups/yr | Construction gross profit |")
    w("|---|---|---|---|---|---|---|---|")
    for r in v["rows"]:
        w(f"| {r['construction_trucks_per_year']:,} | {r['cybertruck_pack_equivalents']:,.0f} | {r['pack_equivalents_incl_command_pickups']:,.0f} | {r['share_of_125k_capacity_pack_equiv_pct']}% | {r['gwh_4680']} | {r['share_of_texas_4680_40gwh_pct']}% | {r['command_pickups_per_year']:,.0f} | {mm(r['construction_gross_profit_musd']*1e6)} |")
    w("")
    cc1 = v["construction_trucks_to_cover_line_with_current_consumer_volume"]; cc2 = v["construction_trucks_to_cover_line_with_zero_consumer_volume"]
    w(f"- Construction trucks needed to match today's Cybertruck pack volume (about 30,000/yr): {v['construction_trucks_to_replace_current_cybertruck_pack_volume']:,.0f}/yr.")
    w(f"- Construction trucks needed to load pack/drive-unit lines to 60% of 125,000 capacity [ASSUMED threshold]: {v['construction_trucks_for_60pct_of_125k_capacity']:,.0f}/yr; to 100%: {v['construction_trucks_for_full_125k_capacity']:,.0f}/yr.")
    if cc1 is None:
        w("- Because gross profit per truck is negative in this case, no construction-truck volume covers the line.")
    else:
        w(f"- Construction trucks needed so that construction gross profit plus Cybertruck margin covers the assumed line fixed cost: {cc1:,.0f}/yr if consumer Cybertruck sales stay at today's pace; {cc2:,.0f}/yr if consumer sales stop.")
    w("")
w("Market-size check: US Class 4-7 retail sales were 19,082 in December 2025 alone ([TT](" + S["tt_medium"] + ")), and Class 8 vocational trucks add more. Volumes of 5,000 to 10,000 construction trucks a year are a small slice of the medium and heavy vocational market, but they require autonomy acceptance, service networks, and body-builder partnerships that do not exist yet for this product [ASSUMED judgment].")
w("")
w("Important limit: this math counts pack and drive-unit line loading. It does not prove the pickup body shop or final assembly stays busy; only continued normal Cybertruck and command-pickup sales do that.")
w("")
w("## 7. What makes it work, and where it fails")
w("")
w("**Where it fails**")
w("")
w("- Building Class 7-8 trucks on Cybertruck axles, suspension, or unibody: pickup hardware is rated for about 2,500 lb payload.")
w("- Selling mainly for public-road haulage that needs a safety driver: the driver saving disappears (see public-road rows in section 5).")
w("- Long highway runs with heavy batteries: more packs add weight and cost; keep battery size matched to site shifts and recharge between shifts from the command hub.")
w("- Worst-case costs plus low pricing plus a high royalty: gross profit turns negative.")
w("- Expecting construction trucks to keep the stainless-steel body line busy: they do not use it.")
w("")
w("**Where it beats competitors**")
w("")
w("- Closed quarries, mines, large construction sites, data-center and megaproject earthmoving, and municipal or contractor yards, where driverless haulage already operates.")
w("- Multi-shift sites: one autonomous truck can work more shifts than one driver, and each avoided driver shift saves a fully loaded driver cost.")
w("- Shared parts with the pickup line: no separate heavy-EV drivetrain development for packs, drive units, and electronics.")
w("- Mobile charging and command from the Cybertruck hub on sites without grid power.")
w("")
w("**Actionable tweaks**")
w("")
w("1. Launch with the Class 6-7 cab-free site dump and site-utility truck on closed sites; it has the lowest engineering risk and uses 2 Cybertruck packs each.")
w("2. For Class 8 on-road vocational trucks, consider Semi drive units and packs where loads and grades are high; for the off-road hauler, use the Semi tri-motor drive system with off-road final drives.")
w("3. Use electric PTO work bodies (electric hoist, electric mixer drum drive) so no diesel auxiliary engine is needed; the Semi already offers ePTO up to 25 kW.")
w("4. Sell as a fleet package: command pickup + autonomous trucks + charging, priced on 5-year TCO, with service contracts.")
w("5. Keep any Tesla license royalty low (the model uses 0% to 5%) and keep channel costs near 10% to 12%.")
w("6. Keep building normal Cybertrucks and command pickups so the body and final-assembly stations stay loaded.")
w("")
w("## 8. Caveats")
w("")
w("- Component costs for drive units, electronics, frames, axles, bodies, autonomy hardware, integration, channel, royalty, line fixed cost, and Cybertruck margin are [ASSUMED]; Tesla and suppliers do not publish them.")
w("- Secondary price sources (AutoEdgeView) are used only for electric competitor MSRP ranges and are labeled as secondary.")
w("- ATRI per-mile maintenance, tire, and insurance figures come mostly from tractor fleets; vocational site trucks differ.")
w("- TCO excludes financing cost, residual value, taxes, incentives, and downtime risk.")
w("- Autonomy performance, safety validation, and insurance terms for cab-free construction trucks are not demonstrated here.")
w("")
w("## 9. Files")
w("")
w("- Script: `/workspace/legal/09-new-ideas/CYBERTRUCK-CONSTRUCTION-FLEET-ECONOMICS-DEC18.py`")
w("- Results: `/workspace/legal/09-new-ideas/cybertruck_construction_economics_dec18.json`")
w("- Report: `/workspace/legal/09-new-ideas/CYBERTRUCK-CONSTRUCTION-FLEET-ECONOMICS-DEC18.md`")
w("- Downloaded source copies: `/workspace/legal/09-new-ideas/cyber-econ-src/`")
txt = "\n".join(L) + "\n"
open("/workspace/legal/09-new-ideas/CYBERTRUCK-CONSTRUCTION-FLEET-ECONOMICS-DEC18.md", "w").write(txt)
print(len(txt))
