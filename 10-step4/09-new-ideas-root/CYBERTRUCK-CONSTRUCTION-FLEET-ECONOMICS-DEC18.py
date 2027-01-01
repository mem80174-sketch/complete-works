#!/usr/bin/env python3
"""
Cybertruck construction-truck fleet economics model (Dec 18, 2026).
the project "save the Cybertruck" plan, MYSTERIUM-BUNDLE-002 Part III.
Local analysis only. Every input is tagged PUBLISHED (with source key) or ASSUMED.
Outputs: /workspace/legal/09-new-ideas/cybertruck_construction_economics_dec18.json
"""
import json, math

OUT = "/workspace/legal/09-new-ideas/cybertruck_construction_economics_dec18.json"

# ---------------------------------------------------------------- sources
SOURCES = {
    "electrek_end": "https://electrek.co/2026/11/06/tesla-ending-cybertruck-production-sales-10-percent-plan/",
    "cnbc_end": "https://www.cnbc.com/2026/11/06/tesla-cybertruck-texas-musk.html",
    "insideevs_extend": "https://insideevs.com/news/815183/tesla-extends-cybertruck-production-summer-2",
    "electrek_up": "https://electrek.co/2026/11/10/unplugged-performance-offers-take-over-tesla-cybertruck-production/",
    "tesla_q3_2026": "https://static.seekingalpha.com/uploads/sa_presentations/641/136641/original.pdf",
    "wiki_ct": "https://en.wikipedia.org/wiki/Tesla_Cybertruck",
    "insideevs_passport": "https://insideevs.com/news/724981/tesla-cybertruck-battery-passport-4680cell/",
    "autopian_motors": "https://www.theautopian.com/heres-what-manufacturing-experts-found-when-they-tore-into-the-tesla-cybertrucks-motors/",
    "electrek_semi_batt": "https://electrek.co/2026/05/08/tesla-semi-battery-size-822-kwh-548-kwh-carb-official/",
    "electrek_semi_specs": "https://electrek.co/2026/02/09/tesla-reveals-final-semi-specs-with-two-trims-ahead-of-customer-deliveries/",
    "electrek_semi_price": "https://electrek.co/2026/02/10/tesla-quoting-price-500-miles-electric-semi-truck/",
    "truckerwiki": "https://www.truckerwiki.com/dump-truck-loan-calculator/",
    "customtruck_dumps": "https://www.customtruck.com/new-used/dump-trucks/dump-truck/2023-battle-motors-lnt-4x2-10'-load-king-dump-truck/P1000253",
    "nexttruck": "https://www.nexttruckonline.com/listings/2025-volvo-vhd64b300-5053683",
    "peterbilt567_mixer": "https://www.sunriseequipment.com/product/2025-peterbilt-567-contech-9yd-concrete-mixer-truck-for-sale",
    "mack_md": "https://www.macktrucks.com/trucks/md-electric/",
    "mack_md_price": "https://www.commercialevs.com/product/new-2024-mack-md-electric-morgan-gvsd10326-26-box-trucks-102041",
    "em2": "https://www.freightliner.com/trucks/em2/specifications/",
    "ae_em2": "https://autoedgeview.com/ev-reviews/freightliner-electric-truck-ecascadia-em2-costs",
    "vnr": "https://www.volvotrucks.us/trucks/vnr-electric/",
    "ae_vnr": "https://autoedgeview.com/ev-reviews/volvo-vnr-electric-range-cost-ownership",
    "adt": "https://www.equipmentcapitalindex.com/equipment/heavy-construction/articulated-dump-trucks",
    "bls_ooh": "https://www.bls.gov/ooh/transportation-and-material-moving/heavy-and-tractor-trailer-truck-drivers.htm",
    "bls_ecec": "https://www.bls.gov/news.release/ecec.nr0.htm",
    "atri": "https://truckingresearch.org/wp-content/uploads/2026/09/ATRI-Operational-Costs-of-Trucking-07-2026.pdf",
    "diesel": "https://weeklydiesel.com/history/2026/december/",
    "eia_elec": "https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_6_a",
    "dump_mpg": "https://truckingresource.com/how-many-mpg-does-a-dump-truck-get-real-fuel-costs/",
    "class_mpg": "https://heavyvehicleinspection.com/blog/post/fuel-efficiency-benchmarks-vehicle-class-2026",
    "bnef": "https://about.bnef.com/insights/clean-transport/new-record-lows-for-battery-prices/",
    "icct": "https://theicct.org/wp-content/uploads/2022/01/Final-Report-eTruck-Virtual-Teardown-Public-Version.pdf",
    "fmcsa_ads": "https://www.reginfo.gov/public/do/eAgendaViewRule?RIN=2126-AC17&pubId=202510",
    "landline": "https://landline.media/running-empty-fmcsa-to-issue-proposal-for-driverless-trucks/",
    "pronto": "https://pronto.ai/pronto-announces-industry-milestone-north-americas-first-fully-autonomous-mixed-fleet-quarry-surpasses-two-million-tons-hauled/",
    "komatsu_ahs": "https://www.komatsu.com/en-us/newsroom/2026/komatsu-becomes-first-oem-to-commission-1000-ultra-class-autonomous-haul-trucks",
    "tt_medium": "https://www.ttnews.com/articles/medium-truck-sales-dec-2025",
    "teslanorth_4680": "https://teslanorth.com/2026/11/10/tesla-giga-texas-4680-largest-cell-plant/",
}

def P(v, src, note=""):
    return {"value": v, "tag": "PUBLISHED", "source": SOURCES[src], "note": note}

def A(v, note=""):
    return {"value": v, "tag": "ASSUMED", "source": None, "note": note}

# ---------------------------------------------------------------- published inputs
PUB = {
    "ct_pack_kwh": P(123, "insideevs_passport", "Cybertruck structural pack, 1,344 4680 cells, NCM"),
    "ct_pack_lb": P(1589.5, "insideevs_passport", "pack weight 721 kg"),
    "ct_pack_voltage": P(816, "wiki_ct", "816 V, 150 Ah"),
    "ct_dc_charge_kw_800v": P(350, "wiki_ct", "DC charging up to 350 kW at 800 V"),
    "ct_curb_lb_awd": P(6660, "wiki_ct"),
    "ct_curb_lb_beast": P(6901, "wiki_ct"),
    "ct_payload_lb_max": P(2500, "wiki_ct", "AWD all-terrain tires"),
    "ct_towing_lb_max": P(11000, "wiki_ct"),
    "ct_beast_hp": P(845, "autopian_motors", "tri-motor total output"),
    "ct_capacity_units": P(125000, "tesla_q3_2026", "Giga Texas Cybertruck installed annual capacity >125,000"),
    "ct_plan_units": P(250000, "electrek_end", "original plan"),
    "ct_pace_low": P(28000, "electrek_end", "Q3 2026 est. 7,000-8,000 Cybertrucks x4"),
    "ct_pace_high": P(32000, "electrek_end"),
    "ct_us_2025_cox": P(20237, "cnbc_end", "Cox Automotive US estimate 2025"),
    "ct_us_2024_cox": P(38965, "cnbc_end"),
    "ct_dual_price": P(74990, "electrek_end", "dual-motor start price after Aug 2026 +$5,000"),
    "ct_beast_price_nov2026": P(110000, "insideevs_extend", "Cyberbeast only trim available after cancellation news"),
    "other_models_q3_2026_prod": P(7004, "tesla_q3_2026", "Other models production Q3 2026 (S/X ended, incl. Cybertruck, Semi)"),
    "texas_4680_gwh": P(40, "tesla_q3_2026", "Texas 4680 installed annual capacity >40 GWh"),
    "semi_capacity": P(25000, "tesla_q3_2026", "Nevada Semi installed annual capacity"),
    "semi_sr_kwh": P(548, "electrek_semi_batt"),
    "semi_lr_kwh": P(822, "electrek_semi_batt"),
    "semi_power_kw": P(800, "electrek_semi_batt", "tri-motor, 525 kW sustained"),
    "semi_lr_price": P(290000, "electrek_semi_price"),
    "semi_sr_price_est": P(260000, "electrek_semi_batt", "estimated by Electrek"),
    "semi_sr_curb_lb_under": P(20000, "electrek_semi_specs"),
    "semi_lr_curb_lb": P(23000, "electrek_semi_specs"),
    "semi_kwh_per_mile": P(1.7, "electrek_semi_specs"),
    "semi_epto_kw": P(25, "electrek_semi_specs"),
    "auto_gm_gaap_q3_2026": P(0.185, "tesla_q3_2026", "Tesla automotive GAAP gross margin, latest quarter in Q3 2026 deck"),
    "dump_single_low": P(95000, "truckerwiki", "new single-axle Class 6/7 dump w/ FET"),
    "dump_single_high": P(135000, "truckerwiki"),
    "dump_tandem_low": P(185000, "truckerwiki", "new tandem Class 8 6x4 dump"),
    "dump_tandem_high": P(245000, "truckerwiki"),
    "dump_body_low": P(25000, "truckerwiki", "dump body upfit share of invoice"),
    "dump_body_high": P(65000, "truckerwiki"),
    "ford_f750_dump": P(93000, "customtruck_dumps", "new 2024 Ford F750 4x2 10 ft dump"),
    "m2106_4x2_dump": P(120510, "customtruck_dumps", "new 2026 Freightliner M2106 4x2 dump"),
    "m2106_6x4_dump": P(190851, "customtruck_dumps", "new 2027 Freightliner M2106 6x4 dump"),
    "peterbilt567_dump": P(250914, "customtruck_dumps", "new 2025 Peterbilt 567 8x4 dump"),
    "battle_electric_dump": P(364106, "customtruck_dumps", "2023 Battle Motors LNT 4x2 electric dump"),
    "mixer_peterbilt567": P(185000, "peterbilt567_mixer", "2025 Peterbilt 567 tandem 9 yd mixer sale price"),
    "mack_md_msrp": P(285000, "mack_md_price", "2024 Mack MD Electric 26 ft box, 240 kWh"),
    "mack_md_kwh": P([150, 240], "mack_md"),
    "mack_md_payload_lb": P(19400, "mack_md", "max payload; listing with box shows 11,000 lb"),
    "em2_kwh": P([194, 291], "em2", "usable, Class 6 / Class 7"),
    "em2_price_low": P(250000, "ae_em2", "secondary source, base MSRP approx"),
    "em2_price_high": P(310000, "ae_em2", "secondary source"),
    "vnr_kwh": P(565, "vnr"),
    "vnr_price": P(350000, "ae_vnr", "secondary source, base approx"),
    "adt_cat_745": P(680000, "adt", "MSRP listed"),
    "adt_volvo_a40g": P(540000, "adt", "MSRP listed"),
    "adt_bell_b30e": P(245000, "adt", "MSRP listed"),
    "driver_median_wage": P(58640, "bls_ooh", "May 2025 median annual wage, heavy and tractor-trailer truck drivers"),
    "ecec_wage_share": P(0.700, "bls_ecec", "private industry wages share of compensation, Sept 2026"),
    "diesel_dec_2026": P(5.150, "diesel", "avg of EIA weekly US on-highway diesel, Dec 7 and Dec 14, 2026"),
    "diesel_dec14_2026": P(5.015, "diesel"),
    "elec_commercial": P(0.1427, "eia_elec", "US commercial average, Sept 2026"),
    "elec_industrial": P(0.0952, "eia_elec", "US industrial average, Sept 2026"),
    "dump_mpg_low": P(4.0, "dump_mpg", "large diesel dump local hauling budgeting range 4-6 mpg"),
    "dump_mpg_high": P(6.0, "dump_mpg"),
    "class8_voc_mpg_low": P(3.5, "class_mpg"),
    "class8_voc_mpg_high": P(5.5, "class_mpg"),
    "class6_mpg_low": P(8.0, "class_mpg", "Class 6 general range, includes delivery"),
    "class7_mpg_low": P(6.0, "class_mpg"),
    "bnef_avg_pack": P(108, "bnef", "2025 volume-weighted average Li-ion pack price, all segments, $/kWh"),
    "icct_indirect_low": P(0.31, "icct", "indirect cost multiplier incl. overhead, R&D, SG&A, margin"),
    "icct_indirect_high": P(0.37, "icct"),
    "atri_rm": P(0.215, "atri", "repair and maintenance $/mile, 2025, mostly tractor fleets"),
    "atri_tires": P(0.050, "atri", "tires $/mile, 2025"),
    "atri_ins": P(0.106, "atri", "truck insurance premiums $/mile, 2025"),
    "icct_assembly_share": P(0.09, "icct", "assembly labor and manufacturing = 9% of direct cost"),
    "md_dec2025_units": P(19082, "tt_medium", "US Class 4-7 retail sales, Dec 2025"),
}

# ---------------------------------------------------------------- assumed inputs (worst, normal, best from builder view)
ASM = {
    # factory cost of Cybertruck-origin modules (internal transfer cost, not retail)
    "pack_cost_per_kwh": A({"worst": 140, "normal": 110, "best": 90}, "internal pack cost; BNEF 2025 avg pack price $108/kWh anchor"),
    "drive_unit_cost": A({"worst": 4000, "normal": 3000, "best": 2200}, "one Cybertruck motor+inverter+gearbox incl. mounts"),
    "electronics_thermal_cost": A({"worst": 6000, "normal": 4500, "best": 3500}, "48V harness, LV controllers, thermal loops, HV junction reused"),
    "semi_drive_system_cost": A({"worst": 30000, "normal": 24000, "best": 19000}, "Semi-derived tri-motor 800 kW drive system for hauler, incl. heavy reduction"),
    # third-party heavy hardware
    "autonomy_hw_cost": A({"worst": 20000, "normal": 14000, "best": 9000}, "compute, cameras, radar/ultrasonics if added, safety controller, e-stop, lighting, mesh radio"),
    "integration_labor_overhead": A({"worst": 0.15, "normal": 0.12, "best": 0.10}, "fraction of material cost for heavy assembly line labor, tooling amortization, scrap"),
    "channel_margin": A({"worst": 0.15, "normal": 0.12, "best": 0.10}, "fraction of price for body builder/dealer/upfit channel, warranty reserve, delivery"),
    "license_royalty": A({"worst": 0.05, "normal": 0.03, "best": 0.00}, "fraction of price paid to Tesla if built by a licensee; amount not public"),
    # operations
    "workdays": A(250, "operating days per year"),
    "hours_per_shift": A(8, "paid hours per shift"),
    "diesel_idle_gal_per_h": A({"C6": 0.8, "C78": 1.2, "ADT": 1.5}, "engine running while loading/unloading/waiting, plus PTO"),
    "ev_idle_kwh_per_h": A({"C6": 3.0, "C78": 5.0, "ADT": 6.0}, "auxiliary + work-body energy during non-driving time [ASSUMED]"),
    "charge_loss": A(0.10, "charging losses"),
    "ev_maint_ratio": A({"worst": 0.80, "normal": 0.65, "best": 0.50}, "EV maintenance vs diesel, fraction"),
    "tire_mult_site": A(1.5, "site/quarry tire wear vs highway ATRI tire cost"),
    "insurance_mult_ev": A(1.25, "EV physical damage insurance vs diesel"),
    "autonomy_sw_per_truck_year": A(8000, "autonomy software, maps, connectivity per autonomous truck per year"),
    "remote_op_loaded": A(90000, "fully loaded remote supervisor cost per year"),
    "infra_share_per_truck_year": A({"worst": 12000, "normal": 8000, "best": 5000}, "site charging + command pickup hub amortized per truck per year"),
    "autonomy_uptime_factor": A({"worst": 0.90, "normal": 0.95, "best": 1.00}, "autonomous productive hours vs manned hours"),
    "fleet_ratio": A({"worst": 2, "normal": 5, "best": 12}, "autonomous trucks per command pickup, Part III [0034]"),
    "hours_per_year_basis": A(2080, "paid hours per driver-year"),
    "truck_life_years": A(5, "TCO horizon"),
    "maint_miles_share": A(0.80, "share of diesel maintenance that scales with miles; rest is fixed per truck-year"),
    # factory volume
    "ct_gross_margin": A({"worst": 0.00, "normal": 0.08, "best": 0.15}, "Cybertruck gross margin; not disclosed by Tesla"),
    "line_fixed_cost_musd": A({"worst": 1500, "normal": 1000, "best": 600}, "annual fixed cost of Cybertruck line + dedicated tooling/staff, $M; not disclosed"),
    "breakeven_util": A(0.60, "utilization of installed capacity treated as healthy loading [ASSUMED]"),
    "sales_mix": A({"A": 0.40, "B": 0.40, "C": 0.20}, "construction truck sales mix"),
    "salvage_share_of_base_pickup": A(0.15, "share of base-pickup cost recovered by reusing closures, glass, lighting, seats, HVAC parts in command pickups and spares [ASSUMED]"),
}

# Base pickup teardown partition, share of base Cybertruck manufacturing cost [ASSUMED throughout]
BASE_PARTITION = {
    "4680 structural battery pack": (0.24, "PACK"),
    "Drive units (motors, inverters, gearboxes)": (0.08, "REUSE"),
    "HV electronics, 48V LV, thermal loops, charging hardware": (0.05, "REUSE"),
    "Compute, cameras, autonomy sensors": (0.03, "REUSE"),
    "Stainless exoskeleton, castings, closures, glass": (0.22, "NO"),
    "Interior, seats, HVAC cabin, displays": (0.08, "PART"),
    "Suspension, steering knuckles, half-shafts, brakes, wheels, tires": (0.14, "NO"),
    "Assembly labor, paint/finish, other": (0.16, "NO"),
}
ASM["base_partition"] = A({k: v[0] for k, v in BASE_PARTITION.items()}, "base Cybertruck cost partition")

def a(k, case=None):
    v = ASM[k]["value"]
    return v[case] if case is not None and isinstance(v, dict) else v

def p(k):
    return PUB[k]["value"]

CASES = ["worst", "normal", "best"]

# ---------------------------------------------------------------- configurations
# origin: CT = Cybertruck line part, SEMI = Tesla Semi part, TP = third-party heavy hardware
CONFIGS = {
    "A": {
        "name": "Class 6 cab-free site dump / site-utility (26,000 lb GVWR)",
        "packs": 2, "ct_drive_units": 2, "semi_drive": False, "duty": "C6",
        "gvwr_lb": 26000,
        "diesel_ref_price": (93000, 120510),
        "diesel_ref": "new Ford F750 4x2 dump $93,000 and Freightliner M2106 4x2 dump $120,510",
        "ev_ref_price": (250000, 310000),
        "ev_ref": "Freightliner eM2 base MSRP approx $250,000-$310,000 (secondary source); Mack MD Electric box $285,000",
        "tp": {  # (worst, normal, best) third-party costs
            "Heavy ladder frame": (9000, 7500, 6500),
            "Steer axle + air suspension + air brakes": (8000, 6500, 5500),
            "Drive axle with heavy reduction + suspension + brakes": (12000, 10000, 8500),
            "Wheels and commercial tires": (4500, 3800, 3200),
            "Dump body + electric hoist (ePTO)": (28000, 24000, 20000),
            "Cooling, HV cabling, guarding, sensor mast": (6000, 4500, 3500),
        },
        "price": {"worst": 190000, "normal": 215000, "best": 240000},
        "base_curb_lb": 12500,  # diesel/EV chassis-cab + body tare excl. battery, derived below note
        "mpg": 8.0,
        "miles_per_shift": 50,
        "kwh_per_mile": 2.0,
        "manned_shifts": 1.0,
        "auto_shifts": {"worst": 1.5, "normal": 1.8, "best": 2.0},
    },
    "B": {
        "name": "Class 7-8 cab-free tandem dump / mixer (52,000-66,000 lb GVWR)",
        "packs": 3, "ct_drive_units": 4, "semi_drive": False, "duty": "C78",
        "gvwr_lb": 60000,
        "diesel_ref_price": (185000, 250914),
        "diesel_ref": "new tandem Class 8 dump $185,000-$245,000; Peterbilt 567 dump $250,914; mixer $185,000",
        "ev_ref_price": (350000, 364106),
        "ev_ref": "Volvo VNR Electric approx $350,000 (secondary); Battle Motors LNT electric dump $364,106",
        "tp": {
            "Heavy ladder frame": (16000, 13500, 11500),
            "Steer axle + suspension + air brakes": (11000, 9000, 7500),
            "Tandem drive axles + heavy reduction + suspension + brakes": (28000, 24000, 20000),
            "Wheels and commercial tires": (9000, 7500, 6500),
            "Dump body + electric hoist (mixer drum + electric drive alt.)": (45000, 38000, 32000),
            "Cooling, HV cabling, guarding, sensor mast": (9000, 7000, 5500),
        },
        "price": {"worst": 280000, "normal": 320000, "best": 345000},
        "base_curb_lb": 24000,
        "mpg": 4.5,
        "miles_per_shift": 70,
        "kwh_per_mile": 3.2,
        "manned_shifts": 1.0,
        "auto_shifts": {"worst": 1.5, "normal": 1.8, "best": 2.0},
    },
    "C": {
        "name": "Class 8 off-road site hauler, cab-free (articulated or rigid, ~40 ton class)",
        "packs": 4, "ct_drive_units": 0, "semi_drive": True, "duty": "ADT",
        "gvwr_lb": 150000,
        "diesel_ref_price": (540000, 680000),
        "diesel_ref": "articulated dump truck MSRP: Volvo A40G $540,000; Cat 745 $680,000",
        "ev_ref_price": None,
        "ev_ref": "no published battery-electric 40-ton ADT price found",
        "tp": {
            "Articulated/rigid off-road frame + hitch": (60000, 50000, 42000),
            "Heavy off-road axles, final drives, suspension, brakes": (90000, 75000, 62000),
            "Off-road wheels and tires": (30000, 25000, 21000),
            "Hauler body + electric hoist": (45000, 38000, 32000),
            "Cooling, HV cabling, guarding, sensor mast": (14000, 11000, 9000),
        },
        "price": {"worst": 480000, "normal": 560000, "best": 620000},
        "base_curb_lb": 66000,
        "mpg": 3.5,
        "miles_per_shift": 45,
        "kwh_per_mile": 6.0,
        "manned_shifts": 1.0,
        "auto_shifts": {"worst": 1.5, "normal": 1.8, "best": 2.0},
    },
}

results = {"sources": SOURCES, "published_inputs": PUB, "assumed_inputs": ASM, "configs": {}}

# ---------------------------------------------------------------- driver cost
wage = p("driver_median_wage")
loaded_driver = wage / p("ecec_wage_share")
results["driver"] = {
    "median_wage": wage,
    "fully_loaded_single_shift_year": round(loaded_driver, 0),
    "fully_loaded_per_hour": round(loaded_driver / a("hours_per_year_basis"), 2),
}

# ---------------------------------------------------------------- BOM and margin
def bom(cfg_key, case):
    c = CONFIGS[cfg_key]
    items = []
    pack_cost = c["packs"] * p("ct_pack_kwh") * a("pack_cost_per_kwh", case)
    items.append(("Cybertruck 4680 battery packs x%d" % c["packs"], pack_cost, "CT"))
    if c["ct_drive_units"]:
        items.append(("Cybertruck drive units x%d" % c["ct_drive_units"], c["ct_drive_units"] * a("drive_unit_cost", case), "CT"))
    if c["semi_drive"]:
        items.append(("Tesla Semi tri-motor drive system", a("semi_drive_system_cost", case), "SEMI"))
    items.append(("Cybertruck 48V/LV electronics, thermal loops, HV junction", a("electronics_thermal_cost", case), "CT"))
    items.append(("Autonomy and safety hardware", a("autonomy_hw_cost", case), "TP"))
    idx = CASES.index(case)
    for name, vals in c["tp"].items():
        items.append((name, vals[idx], "TP"))
    material = sum(x[1] for x in items)
    integ = material * a("integration_labor_overhead", case)
    build = material + integ
    price = c["price"][case]
    channel = price * a("channel_margin", case)
    royalty = price * a("license_royalty", case)
    gp = price - build - channel - royalty
    by_origin = {"CT": 0.0, "SEMI": 0.0, "TP": 0.0}
    for _, v, o in items:
        by_origin[o] += v
    return {
        "items": [{"item": n, "cost": round(v, 0), "origin": o} for n, v, o in items],
        "material_cost": round(material, 0),
        "integration_labor_overhead": round(integ, 0),
        "build_cost": round(build, 0),
        "selling_price": price,
        "channel_margin_cost": round(channel, 0),
        "license_royalty_cost": round(royalty, 0),
        "gross_profit": round(gp, 0),
        "gross_margin_pct": round(100 * gp / price, 1),
        "cybertruck_origin_share_of_material_pct": round(100 * by_origin["CT"] / material, 1),
        "semi_origin_share_of_material_pct": round(100 * by_origin["SEMI"] / material, 1),
        "third_party_share_of_material_pct": round(100 * by_origin["TP"] / material, 1),
    }

# ---------------------------------------------------------------- battery, weight, payload
def energy(cfg_key):
    c = CONFIGS[cfg_key]
    kwh = c["packs"] * p("ct_pack_kwh")
    usable = 0.90 * kwh
    drive_kwh = c["miles_per_shift"] * c["kwh_per_mile"]
    idle_kwh = a("ev_idle_kwh_per_h")[c["duty"]] * a("hours_per_shift")
    per_shift = (drive_kwh + idle_kwh) * (1 + a("charge_loss"))
    batt_lb = c["packs"] * p("ct_pack_lb")
    return kwh, usable, per_shift, batt_lb

DIESEL_POWERTRAIN_LB = {"A": A(3000, "diesel engine + transmission + fuel + DEF + exhaust aftertreatment, Class 6/7"),
                        "B": A(4500, "diesel engine + transmission + fuel + DEF + aftertreatment, Class 8 vocational"),
                        "C": A(9000, "diesel engine + transmission + axles/hydraulics share for 40-ton ADT")}
CAB_SAVED_LB = {"A": A(1500, "cab, interior, driver seat mass removed"),
                "B": A(1800, "cab mass removed"),
                "C": A(2500, "cab + ROPS cab mass removed")}
results["assumed_inputs"]["diesel_powertrain_lb"] = DIESEL_POWERTRAIN_LB
results["assumed_inputs"]["cab_saved_lb"] = CAB_SAVED_LB

for k, c in CONFIGS.items():
    kwh, usable, per_shift, batt_lb = energy(k)
    diesel_tare = c["base_curb_lb"]
    ev_tare = diesel_tare - DIESEL_POWERTRAIN_LB[k]["value"] - CAB_SAVED_LB[k]["value"] + batt_lb
    entry = {
        "name": c["name"],
        "packs": c["packs"], "battery_kwh": kwh, "battery_lb": round(batt_lb, 0),
        "usable_kwh": round(usable, 1),
        "energy_per_shift_kwh": round(per_shift, 1),
        "shifts_per_charge": round(usable / per_shift, 2),
        "diesel_tare_lb_assumed": diesel_tare,
        "ev_tare_lb_est": round(ev_tare, 0),
        "payload_change_lb_vs_diesel": round(diesel_tare - ev_tare, 0),
        "bom": {case: bom(k, case) for case in CASES},
    }
    results["configs"][k] = entry

# ---------------------------------------------------------------- TCO
def tco_rows(k, case, manned_shifts=1.0, auto_shifts=None, public_road_safety_driver=False, label=""):
    c = CONFIGS[k]
    days = a("workdays"); h = a("hours_per_shift")
    ash = auto_shifts if auto_shifts is not None else c["auto_shifts"][case]
    life = a("truck_life_years")
    dsl = p("diesel_dec_2026")
    duty = c["duty"]
    # diesel annual
    d_hours_shift = manned_shifts
    d_miles = c["miles_per_shift"] * manned_shifts * days
    d_fuel_gal = d_miles / c["mpg"] + a("diesel_idle_gal_per_h")[duty] * h * manned_shifts * days
    d_fuel = d_fuel_gal * dsl
    rm_pm = p("atri_rm"); tire_pm = p("atri_tires"); ins_pm = p("atri_ins")  # ATRI 2025 per-mile [PUBLISHED]
    base_miles = c["miles_per_shift"] * days
    fixed_share = 1 - a("maint_miles_share")
    d_maint = rm_pm * (a("maint_miles_share") * d_miles + fixed_share * base_miles * manned_shifts)
    tmult = a("tire_mult_site") if k == "C" else 1.0
    d_tires = tire_pm * tmult * d_miles
    d_ins = ins_pm * base_miles
    d_driver = loaded_driver * manned_shifts
    d_cap = c["diesel_ref_price"][1] / life if k != "A" else c["diesel_ref_price"][1] / life
    if k == "B":
        d_cap = ((c["diesel_ref_price"][0] + c["diesel_ref_price"][1]) / 2) / life
    if k == "A":
        d_cap = ((c["diesel_ref_price"][0] + c["diesel_ref_price"][1]) / 2) / life
    diesel = {"capital_per_year": d_cap, "fuel": d_fuel, "maintenance": d_maint, "tires": d_tires,
              "insurance": d_ins, "driver": d_driver}
    diesel["total_per_year"] = sum(diesel.values())
    # manned EV competitor: same duty as diesel but electric, driver kept
    rows = {"diesel_manned": diesel}
    # autonomous project truck
    up = a("autonomy_uptime_factor", case)
    e_shifts = ash
    e_miles = c["miles_per_shift"] * e_shifts * days * up
    _, _, per_shift, _ = energy(k)
    e_kwh = per_shift * e_shifts * days * up
    price_kwh = {"worst": p("elec_commercial"), "normal": (p("elec_commercial") + p("elec_industrial")) / 2, "best": p("elec_industrial")}[case]
    e_energy = e_kwh * price_kwh
    e_maint = d_maint * (e_shifts * up / manned_shifts) * a("ev_maint_ratio", case)
    e_tires = tire_pm * tmult * e_miles
    e_ins = d_ins * a("insurance_mult_ev")
    ratio = a("fleet_ratio", case)
    supervision = a("remote_op_loaded") / ratio
    if public_road_safety_driver:
        supervision += loaded_driver * manned_shifts
    infra = a("infra_share_per_truck_year", case)
    sw = a("autonomy_sw_per_truck_year")
    e_cap = c["price"][case] / life
    auto = {"capital_per_year": e_cap, "energy": e_energy, "maintenance": e_maint, "tires": e_tires,
            "insurance": e_ins, "remote_supervision": supervision, "autonomy_software": sw, "site_charging_hub_share": infra}
    auto["total_per_year"] = sum(auto.values())
    # equal-work normalization: cost per shift-equivalent of work
    d_work = manned_shifts
    e_work = e_shifts * up
    diesel_per_work = diesel["total_per_year"] / d_work
    auto_per_work = auto["total_per_year"] / e_work
    return {
        "label": label, "case": case,
        "manned_shifts": manned_shifts, "auto_shifts": e_shifts, "uptime_factor": up,
        "diesel": {kk: round(v, 0) for kk, v in diesel.items()},
        "autonomous": {kk: round(v, 0) for kk, v in auto.items()},
        "annual_saving_raw": round(diesel["total_per_year"] - auto["total_per_year"], 0),
        "annual_saving_equal_work": round(diesel_per_work - auto_per_work, 0) ,
        "equal_work_note": "diesel cost per one-shift-equivalent of work minus autonomous cost per one-shift-equivalent",
        "five_year_saving_equal_work": round(5 * (diesel_per_work - auto_per_work), 0),
        "price_premium_vs_diesel_ref": round(c["price"][case] - (sum(c["diesel_ref_price"]) / 2), 0),
    }

for k in CONFIGS:
    t = {}
    for case in CASES:
        t[case + "_closed_site_single_shift_diesel"] = tco_rows(k, case, 1.0, label="closed site, diesel 1 shift")
    # two-shift diesel baseline, normal case
    t["normal_closed_site_two_shift_diesel"] = tco_rows(k, "normal", 2.0, auto_shifts=2.0, label="closed site, diesel 2 shifts")
    # three-shift 24/7 baseline, best
    t["best_closed_site_three_shift_diesel"] = tco_rows(k, "best", 3.0, auto_shifts=3.0, label="closed site, diesel 3 shifts")
    # public road: safety driver retained
    t["normal_public_road_safety_driver"] = tco_rows(k, "normal", 1.0, auto_shifts=1.0, public_road_safety_driver=True, label="public road, safety driver kept")
    results["configs"][k]["tco"] = t

# manned EV competitor TCO (driver kept) for A and B, normal
def manned_ev(k):
    c = CONFIGS[k]
    base = tco_rows(k, "normal", 1.0, auto_shifts=1.0)
    life = a("truck_life_years")
    ev_price = sum(c["ev_ref_price"]) / 2
    days = a("workdays")
    d = base["diesel"]
    _, _, per_shift, _ = energy(k)
    e_kwh = per_shift * days
    price_kwh = (p("elec_commercial") + p("elec_industrial")) / 2
    maint = d["maintenance"] * a("ev_maint_ratio", "normal")
    total = ev_price / life + e_kwh * price_kwh + maint + d["tires"] + d["insurance"] * a("insurance_mult_ev") + loaded_driver
    return {"ev_competitor_price_mid": ev_price, "total_per_year": round(total, 0),
            "diesel_manned_total_per_year": d["total_per_year"],
            "saving_vs_diesel": round(d["total_per_year"] - total, 0)}

for k in ["A", "B"]:
    results["configs"][k]["manned_ev_competitor_tco_normal"] = manned_ev(k)

# ---------------------------------------------------------------- factory volume math
mix = a("sales_mix")
packs_ct = p("ct_pack_kwh")
vol = {}
ct_packs_equiv_current = (p("ct_pace_low") + p("ct_pace_high")) / 2
for case in CASES:
    gp_w = sum(mix[k] * results["configs"][k]["bom"][case]["gross_profit"] for k in mix)
    packs_w = sum(mix[k] * CONFIGS[k]["packs"] for k in mix)
    du_w = sum(mix[k] * CONFIGS[k]["ct_drive_units"] for k in mix)
    rows = []
    for N in [2500, 5000, 10000, 20000, 35000]:
        packs = N * packs_w
        gwh = packs * packs_ct / 1e6
        cmd = N / a("fleet_ratio", case)
        rows.append({
            "construction_trucks_per_year": N,
            "cybertruck_pack_equivalents": round(packs, 0),
            "pack_equivalents_incl_command_pickups": round(packs + cmd, 0),
            "share_of_125k_capacity_pack_equiv_pct": round(100 * (packs + cmd) / p("ct_capacity_units"), 1),
            "cybertruck_drive_units_used": round(N * du_w, 0),
            "gwh_4680": round(gwh, 2),
            "share_of_texas_4680_40gwh_pct": round(100 * gwh / p("texas_4680_gwh"), 1),
            "command_pickups_per_year": round(cmd, 0),
            "construction_gross_profit_musd": round(N * gp_w / 1e6, 1),
        })
    # thresholds
    cap = p("ct_capacity_units")
    healthy = a("breakeven_util") * cap
    need_replace_current = ct_packs_equiv_current / packs_w
    need_healthy = healthy / packs_w
    need_full = cap / packs_w
    fixed = a("line_fixed_cost_musd", case) * 1e6
    gm = a("ct_gross_margin", case)
    asp = p("ct_dual_price")
    # consumer Cybertruck line profit at current pace (approx 30k) and at healthy volume
    ct_profit_current = ct_packs_equiv_current * asp * gm
    gap_current = fixed - ct_profit_current
    # consumer + command pickups; find N where construction GP + (consumer + command) margin >= fixed
    def gap(N, consumer):
        cmd = N / a("fleet_ratio", case)
        return fixed - (consumer + cmd) * asp * gm - N * gp_w
    def solve(consumer):
        if gp_w <= 0:
            return None
        if gap(0, consumer) <= 0:
            return 0
        lo, hi = 0, 1e6
        for _ in range(100):
            mid = (lo + hi) / 2
            if gap(mid, consumer) > 0:
                lo = mid
            else:
                hi = mid
        return hi
    vol[case] = {
        "weighted_gross_profit_per_truck": round(gp_w, 0),
        "weighted_packs_per_truck": round(packs_w, 2),
        "weighted_ct_drive_units_per_truck": round(du_w, 2),
        "rows": rows,
        "construction_trucks_to_replace_current_cybertruck_pack_volume": round(need_replace_current, 0),
        "construction_trucks_for_60pct_of_125k_capacity": round(need_healthy, 0),
        "construction_trucks_for_full_125k_capacity": round(need_full, 0),
        "assumed_line_fixed_cost_musd": a("line_fixed_cost_musd", case),
        "assumed_cybertruck_gross_margin": gm,
        "cybertruck_gross_profit_at_current_pace_musd": round(ct_profit_current / 1e6, 1),
        "line_gap_at_current_pace_musd": round(gap_current / 1e6, 1),
        "construction_trucks_to_cover_line_with_current_consumer_volume": (lambda x: None if x is None else round(x, 0))(solve(ct_packs_equiv_current)),
        "construction_trucks_to_cover_line_with_zero_consumer_volume": (lambda x: None if x is None else round(x, 0))(solve(0)),
    }
results["factory_volume"] = vol

# pack-only share check: structural pack cannot be reused as structure in a ladder frame truck
reuse = {"base_partition": {k: {"share": v[0], "class": v[1]} for k, v in BASE_PARTITION.items()}}
salv = a("salvage_share_of_base_pickup")
part_share = sum(v[0] for v in BASE_PARTITION.values() if v[1] == "PART")
reuse["base_pickup_cost_share_reusable_into_construction_trucks_pct"] = round(100 * sum(v[0] for v in BASE_PARTITION.values() if v[1] in ("PACK", "REUSE")), 1)
reuse["base_pickup_cost_share_partially_reusable_pct"] = round(100 * part_share, 1)
reuse["base_pickup_cost_share_not_reusable_pct"] = round(100 * sum(v[0] for v in BASE_PARTITION.values() if v[1] == "NO"), 1)
reuse["effective_base_pickup_value_carried_pct_incl_salvage"] = round(100 * (sum(v[0] for v in BASE_PARTITION.values() if v[1] in ("PACK", "REUSE")) + salv * part_share), 1)
for k, c in CONFIGS.items():
    pk = c["packs"]
    reuse[k] = {
        "cybertruck_equivalents_of_packs": pk,
        "cybertruck_equivalents_of_drive_units": round(c["ct_drive_units"] / 2.0, 2),
        "semi_drive_systems": 1 if c["semi_drive"] else 0,
        "material_cost_share_normal_pct": {
            "cybertruck_origin": results["configs"][k]["bom"]["normal"]["cybertruck_origin_share_of_material_pct"],
            "semi_origin": results["configs"][k]["bom"]["normal"]["semi_origin_share_of_material_pct"],
            "third_party": results["configs"][k]["bom"]["normal"]["third_party_share_of_material_pct"],
        },
    }
results["parts_reuse"] = reuse

results["notes"] = {
    "current_cybertruck_pace_mid": ct_packs_equiv_current,
}

with open(OUT, "w") as f:
    json.dump(results, f, indent=2)

# ---------------------------------------------------------------- console summary
print("Loaded driver $/yr:", round(loaded_driver))
for k in CONFIGS:
    e = results["configs"][k]
    print("\n==", k, e["name"])
    print(" battery kWh", e["battery_kwh"], "lb", e["battery_lb"], "shifts/charge", e["shifts_per_charge"], "payload change lb", e["payload_change_lb_vs_diesel"])
    for case in CASES:
        b = e["bom"][case]
        print("  ", case, "build", b["build_cost"], "price", b["selling_price"], "GP", b["gross_profit"], "GM%", b["gross_margin_pct"],
              "CT%", b["cybertruck_origin_share_of_material_pct"], "SEMI%", b["semi_origin_share_of_material_pct"], "TP%", b["third_party_share_of_material_pct"])
    for kk, r in e["tco"].items():
        print("   TCO", kk, "diesel/yr", r["diesel"]["total_per_year"], "auto/yr", r["autonomous"]["total_per_year"],
              "raw saving", r["annual_saving_raw"], "equal-work saving", r["annual_saving_equal_work"])
    if "manned_ev_competitor_tco_normal" in e:
        print("   manned EV competitor", e["manned_ev_competitor_tco_normal"])
for case in CASES:
    v = vol[case]
    print("\n== VOL", case, {kk: vv for kk, vv in v.items() if kk != "rows"})
    for r in v["rows"]:
        print("   ", r)
