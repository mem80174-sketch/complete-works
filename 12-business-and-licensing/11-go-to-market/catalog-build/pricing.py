#!/usr/bin/env python3
""" per-item planning prices and market reach.

Planning estimates only, not quotes. Royalty bands are from already-cited
sources (LES 2021; PatentAuditor 5 Mar 2026). Dollar illustrations use
category-scaled licensee-sales assumptions, not a copied $10M default.
Unit comparables are public product-class ranges, or OPEN with a reason.
Market size (TAM) is OPEN unless a source is attached. Floor is $0 until a deal.
"""
from __future__ import annotations

from copy import deepcopy

# --- sourced royalty bands ---
LES_NOTE = (
    "LES USA & Canada High Tech Royalty Survey 2021 "
    "(average 4.82%, median 4.75%; patents-only combined-survey average about 3.77%)"
)
AUDITOR_NOTE = (
    "PatentAuditor industry compilation (5 Mar 2026): telecom often 1–3%, "
    "aerospace/defense often 3–7%, medical often 3–8%"
)
PLAN_NONEX = (0.5, 2.0, 5.0)  # worst / mid / best % for non-exclusive planning
PLAN_EXCL = (3.0, 5.0, 8.0)
FIELD_TELECOM = (1.0, 2.0, 3.0)
FIELD_AERO = (3.0, 5.0, 7.0)
FIELD_MED = (3.0, 5.0, 8.0)
FEATURE_GOV = (1.0, 3.0, 5.0)  # feature-only government-field


def money(n: float) -> str:
    if n is None:
        return "OPEN"
    if n < 0:
        return "OPEN"
    if n == 0:
        return "$0"
    if n >= 1_000_000:
        v = n / 1_000_000
        return f"${v:.1f}M" if abs(v - round(v)) > 0.05 else f"${int(round(v))}M"
    if n >= 10_000:
        return f"${n/1000:.0f}k"
    if n >= 1000:
        return f"${n:,.0f}"
    return f"${n:.0f}"


# Category table. sales_w/m/b are planning illustrations of one licensee's
# later annual net sales of products that practice the item, in USD.
# They are NOT a TAM. unit_range is a public comparable class, or None.
CATEGORIES = {
    "service_vehicle": {
        "label": "vocational / emergency / fleet-service vehicles",
        "field": "aerospace/defense (specialty-vehicle / government-adjacent) and medical-adjacent care bodies",
        "rates_platform": FIELD_AERO,
        "rate_src": "PatentAuditor 5 Mar 2026 aerospace/defense 3–7%; care-bay variants may also sit in the medical 3–8% band",
        "sales": (5_000_000, 25_000_000, 100_000_000),
        "sales_why": "planning illustration for one mid vocational-upfit line: roughly 20 / 100 / 400 vehicles at a mid public bid around $250k",
        "unit": "public US municipal ambulance / vocational-upfit bids commonly span about $150,000–$400,000 per body; fire / rescue apparatus often about $400,000–$1,500,000 (planning range from public procurement listings, not a quote)",
        "unit_mid": 250_000,
        "reach": "US + allied export",
        "buyers_out": "Canada, UK, Australia, and EU vocational / ambulance builders (commercial). Militarized or government-program versions: US-only or US + allied, EAR/ITAR counsel flag.",
        "suppliers_out": "Canada and Mexico chassis and components; EU specialty bodies; Japan / Korea commodity vehicle parts for commercial variants.",
        "export": "EAR/ITAR counsel flag on militarized or government variants",
    },
    "marine_platform": {
        "label": "marine modules, pontoons, and hull structures",
        "field": "aerospace/defense / marine industrial",
        "rates_platform": FIELD_AERO,
        "rate_src": "PatentAuditor 5 Mar 2026 aerospace/defense 3–7%",
        "sales": (8_000_000, 40_000_000, 150_000_000),
        "sales_why": "planning illustration for one yard program: a few mid-size modules up to a small series of hull sections",
        "unit": "unit price OPEN until a module or hull size is specified; public workboat / pontoon / hull-section work spans roughly mid-five figures (small modular pontoons) to several million dollars (large hull sections)",
        "unit_mid": None,
        "reach": "US + allied export",
        "buyers_out": "Allied yards (for example Italy, Australia, Netherlands, UK, Japan, Korea) for commercial or allied-government work, after counsel. US Navy / foreign-military sales: US + allied only, EAR/ITAR.",
        "suppliers_out": "EU, Japan, Korea composites, marine fittings, and yard suppliers; world commodity fibers and cementitious products for commercial variants only.",
        "export": "EAR/ITAR counsel flag on naval or foreign-military variants",
    },
    "datacenter_campus": {
        "label": "power-island / modular compute campus",
        "field": "high-tech industrial (LES overall; no campus-specific published band in the sourced set)",
        "rates_platform": PLAN_EXCL,
        "rate_src": LES_NOTE + "; exclusive or tightly limited core planning band 3–8%",
        "sales": (20_000_000, 100_000_000, 500_000_000),
        "sales_why": "planning illustration for one licensed campus or a small multi-site roll-out of practicing power-and-hall equipment (a full hyperscale campus is often larger; this is not a TAM)",
        "unit": "public prefabricated / modular data-hall and power-skid packages commonly span mid-six to eight figures per hall or block; a full campus capex is often much larger and is OPEN as a unit price",
        "unit_mid": None,
        "reach": "global",
        "buyers_out": "Global hyperscalers and colocation operators (EU, UK, Japan, Korea, Australia, Singapore, India, and others). China and other restricted destinations: counsel and export review first.",
        "suppliers_out": "EU, Japan, Korea, and Taiwan power, cooling, and IT vendors; a China-free / allied-only bill of materials is already a logged option (#20).",
        "export": "Some power-control and high-performance compute items can be EAR-controlled; counsel on destination",
    },
    "space_systems": {
        "label": "orbital compute / space power and space-site options",
        "field": "aerospace/defense",
        "rates_platform": FIELD_AERO,
        "rate_src": "PatentAuditor 5 Mar 2026 aerospace/defense 3–7%",
        "sales": (10_000_000, 50_000_000, 200_000_000),
        "sales_why": "planning illustration for one smallsat or space-hardware program through a small constellation increment, not a full mega-constellation TAM",
        "unit": "public smallsat platform prices often span roughly $0.5M–$10M+; larger buses and payloads are much higher and stay OPEN until a class is chosen",
        "unit_mid": None,
        "reach": "US + allied export",
        "buyers_out": "Allied space agencies and allied commercial satellite operators, after counsel. Not a first pitch to foreign militaries.",
        "suppliers_out": "EU, Japan, and other allied space-component vendors. World commodity parts for non-controlled commercial subsystems only.",
        "export": "ITAR / EAR counsel flag; often US-only or US + allied",
    },
    "fab_industrial": {
        "label": "multi-fab park / fab-shell and shared utilities",
        "field": "high-tech industrial / semiconductor tools and facilities (LES overall; no fab-specific published band in the sourced set)",
        "rates_platform": PLAN_NONEX,
        "rate_src": LES_NOTE + "; non-exclusive planning band 0.5–5%",
        "sales": (15_000_000, 75_000_000, 300_000_000),
        "sales_why": "planning illustration for licensed fab-shell or shared-utility packages at one park, not a leading-edge fab TAM (those capex figures are often many billions and are not used as a royalty base here)",
        "unit": "public semiconductor tool list prices often span about $1M–$100M+ per tool; a fab-shell / cleanroom kit unit price is OPEN until a scope exists",
        "unit_mid": None,
        "reach": "global",
        "buyers_out": "Taiwan, Korea, Japan, EU, Israel, Singapore, and other foundry / IDM / OSAT buyers. China and other restricted destinations: EAR counsel first (many tools are controlled).",
        "suppliers_out": "Netherlands, Japan, Korea, Taiwan, and EU tool and facilities vendors; US tools where required.",
        "export": "EAR (and sometimes ITAR) counsel flag on semiconductor manufacturing equipment and tech",
    },
    "optical_core": {
        "label": "optical memory, hold-until-change, and light-path core",
        "field": "high-tech / photonics core (LES exclusive-core planning band; telecom 1–3% may apply if sold only as a link feature)",
        "rates_platform": PLAN_EXCL,
        "rate_src": LES_NOTE + "; exclusive or tightly limited core 3–8%. If licensed only as a telecom/link feature, PatentAuditor telecom 1–3% may be the better fit",
        "sales": (8_000_000, 40_000_000, 200_000_000),
        "sales_why": "planning illustration for one optics / CPO / memory-link product line at a mid-size licensee",
        "unit": "public 400G/800G optical transceiver street prices often span roughly $400–$8,000+ per module depending on generation and reach (planning range from public distributor listings, not a quote); a memory-stack or path-core component unit price is OPEN until a SKU exists",
        "unit_mid": 2000,
        "reach": "global",
        "buyers_out": "Taiwan, Korea, Japan, EU, and UK systems, foundry, and optics buyers. Defense imaging or secure-link versions: US + allied, EAR/ITAR.",
        "suppliers_out": "Taiwan, Japan, EU, Korea, and UK photonics, fiber, and packaging vendors; China-free option available.",
        "export": "EAR counsel flag on some photonics and any defense variant",
    },
    "path_interconnect": {
        "label": "paths, lanes, cables, intake, and interconnect add-ons",
        "field": "telecom / interconnect or high-tech hardware",
        "rates_platform": FIELD_TELECOM,
        "rate_src": "PatentAuditor 5 Mar 2026 telecom often 1–3%; non-exclusive LES planning band 0.5–5% if sold as general hardware rather than a telecom feature",
        "sales": (2_000_000, 15_000_000, 80_000_000),
        "sales_why": "planning illustration for one cable, lane, or interconnect add-on line",
        "unit": "public high-speed copper / AOC / DAC and structured-cable lots often span about $10–$500+ per drop, with specialty or integrated 'super' cables much higher and OPEN until a SKU exists",
        "unit_mid": 150,
        "reach": "global",
        "buyers_out": "Global server, switch, and cable OEMs (Taiwan, EU, Japan, Korea). Defense or radiation-hard variants: US + allied.",
        "suppliers_out": "Taiwan, China (commercial commodity only, counsel on supply-chain policy), EU, Japan, Korea connector and cable houses.",
        "export": "Some high-speed / encryption-capable links can be EAR-controlled",
    },
    "thermal_cooling": {
        "label": "thermal, cooling, radiators, ventilation, and heat-export",
        "field": "high-tech industrial / thermal hardware (LES overall)",
        "rates_platform": PLAN_NONEX,
        "rate_src": LES_NOTE + "; non-exclusive planning band 0.5–5%",
        "sales": (3_000_000, 20_000_000, 80_000_000),
        "sales_why": "planning illustration for one cooling / CDU / heat-export product line or a mid retrofit program",
        "unit": "public data-center CDU and in-rack cooling equipment often spans about $20,000–$500,000+ per skid; cold plates and TIM hardware are often hundreds to a few thousand dollars; immersion or flood enclosures are mid-four to six figures (planning ranges from public vendor lists / project reporting, not a quote)",
        "unit_mid": 75000,
        "reach": "global",
        "buyers_out": "Global data-center operators and cooling OEMs in the EU, UK, Japan, Korea, Singapore, Australia, and the Middle East. Military / space thermal: US + allied.",
        "suppliers_out": "EU, Japan, Korea, and Taiwan cooling-equipment vendors; world commodity metals and fluids for commercial variants. Reserved media stay sealed and are not quoted here.",
        "export": "Ordinary commercial cooling is typically global; space or military thermal may be EAR/ITAR",
    },
    "racks_enclosures": {
        "label": "racks, containers, enclosures, and integrated superunits",
        "field": "high-tech infrastructure hardware (LES overall)",
        "rates_platform": PLAN_NONEX,
        "rate_src": LES_NOTE + "; exclusive integrated-unit licenses may use the 3–8% core band",
        "sales": (4_000_000, 25_000_000, 120_000_000),
        "sales_why": "planning illustration for one enclosure / integrated-unit / rack-board line",
        "unit": "public 42U racks often about $500–$3,000 street; prefabricated micro-data-center or integrated racks often about $10,000–$100,000+; a containerized hall or 'superunit' is typically mid-six to seven figures and stays OPEN until a SKU exists",
        "unit_mid": 25000,
        "reach": "global",
        "buyers_out": "Global colocation, hyperscale, and rack OEMs (EU, UK, Japan, Taiwan, Korea, Australia, Singapore). Rugged / expeditionary variants: US + allied, counsel flag.",
        "suppliers_out": "EU, Asia, and world container and sheet-metal houses for commercial variants; allied vendors for rugged sets.",
        "export": "Rugged or TEMPEST-class / military enclosures may be EAR/ITAR",
    },
    "energy_storage": {
        "label": "batteries, stores, buffers, and recycle / recapture",
        "field": "high-tech energy storage (LES overall; no storage-specific published band in the sourced set)",
        "rates_platform": PLAN_NONEX,
        "rate_src": LES_NOTE + "; non-exclusive planning band 0.5–5%",
        "sales": (5_000_000, 30_000_000, 150_000_000),
        "sales_why": "planning illustration for one licensed pack, buffer, or recapture product line — not a global battery TAM",
        "unit": "public lithium-ion pack price commentary in recent years has often been on the order of about $100–$150/kWh at volume (industry reports; year and exact figure OPEN to later confirmation). UPS and site-battery systems span about $1,000 (small) to mid-six figures (data-hall). Recapture hardware unit price is OPEN until a SKU exists. Sealed chemistries are named only and are not priced.",
        "unit_mid": None,
        "reach": "global",
        "buyers_out": "Global UPS, EV, grid-storage, and device OEMs (Korea, Japan, EU, UK, Taiwan, Australia). Defense energy stores: US + allied. Some destinations restricted.",
        "suppliers_out": "Korea, Japan, China (commodity commercial cells only, supply-chain policy and counsel), EU, and US cell and BMS vendors. Sealed classes named only.",
        "export": "Some high-energy and military storage items can be EAR-controlled",
    },
    "power_conversion": {
        "label": "power conversion, own-power units, compression, and spark / ignition as a converter",
        "field": "high-tech power electronics (LES overall)",
        "rates_platform": PLAN_NONEX,
        "rate_src": LES_NOTE + "; exclusive core converters may use 3–8%",
        "sales": (3_000_000, 20_000_000, 100_000_000),
        "sales_why": "planning illustration for one converter, UPS-style own-power, or power-electronics line",
        "unit": "public small UPS / PDU products often about $200–$5,000; larger three-phase UPS and converter skids mid-four to six figures; a rack-scale converter body unit price is OPEN until a SKU exists",
        "unit_mid": 8000,
        "reach": "global",
        "buyers_out": "Global power-electronics, UPS, and systems OEMs (EU, Japan, Korea, Taiwan, UK). Defense power: US + allied.",
        "suppliers_out": "EU, Japan, Korea, Taiwan magnetics, semiconductor, and UPS vendors.",
        "export": "Some high-power and military power-conversion items can be EAR-controlled",
    },
    "control_software": {
        "label": "control-layer / orchestration software (working name Syldrun)",
        "field": "high-tech software (LES overall; often sold as subscription plus a royalty or a license fee)",
        "rates_platform": PLAN_NONEX,
        "rate_src": LES_NOTE + "; non-exclusive 0.5–5%, or exclusive 3–8% if the control layer is core to the product. Subscription pricing is OPEN until a rate card exists",
        "sales": (1_000_000, 8_000_000, 40_000_000),
        "sales_why": "planning illustration for one licensee's annual licensed software / control-layer revenue (subscription or running royalty base)",
        "unit": "public enterprise DCIM / orchestration licenses often span mid-four to mid-six figures per year, or a per-node / per-rack subscription; exact rate card OPEN because no product SKU exists",
        "unit_mid": None,
        "reach": "global",
        "buyers_out": "Global operators and OEMs (EU, UK, Japan, Korea, Taiwan, Australia, Singapore, India). Government / defense control: US + allied, counsel flag. China and similar destinations: counsel first.",
        "suppliers_out": "Mostly US and allied software and cloud tooling; no reserved recipes.",
        "export": "Defense or encryption-adjacent builds may be EAR-controlled; commercial scheduling standing alone is PUBLIC",
    },
    "security_restricted": {
        "label": "security, containment, deception, and kill-switch options",
        "field": "high-tech security / defense (LES exclusive-core and PatentAuditor aerospace/defense may both be relevant)",
        "rates_platform": PLAN_EXCL,
        "rate_src": LES_NOTE + "; exclusive or tightly limited 3–8%. Government / defense programs may also sit in PatentAuditor aerospace/defense 3–7%",
        "sales": (2_000_000, 12_000_000, 50_000_000),
        "sales_why": "planning illustration for one security-product or government-program license line; many of these deals are contracts or paid pilots first, not a running royalty alone",
        "unit": "unit price OPEN — security and government items are usually priced as a program, a subscription, or a contract, not a public catalog SKU",
        "unit_mid": None,
        "reach": "US + allied export",
        "buyers_out": "Allied government and defense-prime programs only, after counsel. Commercial/civil variants, if any, may be wider but still counsel-gated. Do not approach foreign militaries first.",
        "suppliers_out": "Allied security and systems vendors only for controlled builds.",
        "export": "EAR/ITAR and often US-only or US + allied; sealed internals stay named-only and out of buyer-facing files",
    },
    "sensors_sensing": {
        "label": "sensors: echo-ranging, eye-like, heat pits, inspection",
        "field": "high-tech sensors; telecom 1–3% if sold only as a comms feature; aerospace/defense 3–7% for defense sensing",
        "rates_platform": PLAN_NONEX,
        "rate_src": LES_NOTE + "; commercial sensor hardware 0.5–5%. Defense sensing: PatentAuditor aerospace/defense 3–7%",
        "sales": (1_500_000, 10_000_000, 50_000_000),
        "sales_why": "planning illustration for one industrial or inspection-sensor line (defense EO/IR is often a program sale and may be larger or contract-priced; that base is OPEN)",
        "unit": "public industrial ultrasonic / radar / camera modules often about $50–$5,000; machine-vision and polarization cameras often mid-hundreds to mid-thousands; defense EO/IR unit prices are OPEN and often ITAR",
        "unit_mid": 800,
        "reach": "global",
        "buyers_out": "Global industrial-automation and inspection buyers (EU, Japan, Korea, Taiwan, UK). Defense radar / sonar / EO/IR: US + allied, EAR/ITAR.",
        "suppliers_out": "EU, Japan, Korea, and Taiwan sensor and optics vendors; world commodity imagers for commercial variants.",
        "export": "Defense radar, sonar, and EO/IR are commonly EAR/ITAR; commercial inspection sensors are typically global",
    },
    "materials_classes": {
        "label": "material classes, foams, ceramics, and placed media (no reserved recipes)",
        "field": "materials / high-tech industrial (LES overall)",
        "rates_platform": PLAN_NONEX,
        "rate_src": LES_NOTE + "; non-exclusive planning band 0.5–5%. Specialty materials sometimes run higher in industry commentary, but that higher band is not in the sourced set here, so it is not used",
        "sales": (2_000_000, 12_000_000, 60_000_000),
        "sales_why": "planning illustration for one specialty-materials or placed-media product line, classes only",
        "unit": "commodity foams and metals are often dollars to tens of dollars per functional unit; specialty ceramics, thermal materials, and engineered foams are widely variable — unit price OPEN until a class and form are specified. Reserved mixes are sealed and not priced.",
        "unit_mid": None,
        "reach": "global",
        "buyers_out": "Global materials, thermal, and components buyers (EU, Japan, Korea, Taiwan, UK). Defense or space grades: US + allied.",
        "suppliers_out": "EU, Japan, Korea, and world commodity vendors for commercial classes; reserved recipes are not sourced from catalogs and stay sealed.",
        "export": "Some specialty, space, or defense grades can be EAR-controlled; reserved recipes never leave sealed files",
    },
    "manufacturing_methods": {
        "label": "making and manufacturing methods (secret details sealed)",
        "field": "process / know-how plus any later issued claims (LES overall)",
        "rates_platform": PLAN_EXCL,
        "rate_src": LES_NOTE + "; process and know-how licenses often combine an upfront fee (OPEN until a scope exists) with a running royalty, here planned at the exclusive-core 3–8% band when the method is core to making the licensed product",
        "sales": (3_000_000, 20_000_000, 80_000_000),
        "sales_why": "planning illustration for products made under a method license at one mid manufacturer; the know-how fee itself is OPEN",
        "unit": "upfront know-how / build-package fee is OPEN until a scope and NDA exist; no per-unit catalog price is quoted for a method",
        "unit_mid": None,
        "reach": "US + allied export",
        "buyers_out": "Allied manufacturers and partners under NDA, after counsel. Secret making details stay sealed and are not exported as documentation. Commercial, non-secret method claims in filed text may support a wider license, counsel to confirm.",
        "suppliers_out": "Allied process-equipment vendors. Sealed steps are not listed.",
        "export": "Know-how export and EAR/ITAR counsel flag; sealed details stay in sealed files only",
    },
    "comms_wireless": {
        "label": "wireless, wave-links, messages-plus-power, and hotspots",
        "field": "telecom",
        "rates_platform": FIELD_TELECOM,
        "rate_src": "PatentAuditor 5 Mar 2026 telecom often 1–3%",
        "sales": (3_000_000, 20_000_000, 100_000_000),
        "sales_why": "planning illustration for one wireless / in-building / backhaul or messages-plus-power product line, not a carrier-network TAM",
        "unit": "public enterprise Wi-Fi / small-cell / repeater hardware often about $200–$5,000 per node; satellite or defense radios are OPEN and often export-controlled",
        "unit_mid": 1200,
        "reach": "global",
        "buyers_out": "Global telecom, enterprise-WLAN, and building-network buyers (EU, UK, Japan, Korea, Taiwan, India, Australia). Satellite and defense radios: US + allied, EAR/ITAR.",
        "suppliers_out": "EU, Taiwan, Japan, Korea, and other radio / antenna vendors; world commodity RF parts for commercial variants.",
        "export": "Radios, encryption, and satellite terminals can be EAR/ITAR; ordinary commercial WLAN is typically global",
    },
    "mechanical_latch": {
        "label": "latches, levers, keys, gears, and self-moving mechanicals",
        "field": "high-tech hardware / components (LES overall)",
        "rates_platform": PLAN_NONEX,
        "rate_src": LES_NOTE + "; exclusive core latch/path licenses may use 3–8%",
        "sales": (1_000_000, 8_000_000, 40_000_000),
        "sales_why": "planning illustration for one latch, lever, or mechanical-option component line, often sold as a T7 add-on to a path family",
        "unit": "public industrial latch / actuator / specialty-mechanism prices vary from tens of dollars to several thousand; a system-level latch unit price is OPEN until a SKU exists",
        "unit_mid": 200,
        "reach": "global",
        "buyers_out": "Global hardware and systems OEMs (EU, Japan, Korea, Taiwan, UK). Defense or secure-lock variants: US + allied.",
        "suppliers_out": "EU, Japan, and world precision-mechanism vendors.",
        "export": "Ordinary mechanicals are typically global; secure or defense locks may be controlled",
    },

    "compute_core": {
        "label": "processor / core / qubit / converter-body compute",
        "field": "high-tech semiconductors and processors (LES overall; telecom 1–3% if sold only as a link feature)",
        "rates_platform": (3.0, 5.0, 8.0),
        "rate_src": "LES USA & Canada High Tech Royalty Survey 2021; exclusive or tightly limited core planning band 3–8% when the item is a processor or converter core",
        "sales": (10_000_000, 50_000_000, 250_000_000),
        "sales_why": "planning illustration for one processor, core, or converter-body product line at a mid licensee, not a global semiconductor TAM",
        "unit": "public accelerator / CPU / high-end module street prices often span hundreds to tens of thousands of dollars per chip or board; a custom core or converter-body unit price is OPEN until a SKU exists",
        "unit_mid": None,
        "reach": "global",
        "buyers_out": "Taiwan, Korea, Japan, EU, and UK foundry, CPU, GPU, and systems buyers. Defense compute: US + allied, EAR.",
        "suppliers_out": "Taiwan, Korea, Japan, EU, and Netherlands tool and packaging vendors; China-free option available.",
        "export": "High-performance compute and some encryption-capable designs can be EAR-controlled",
    },
    "not_a_product": {
        "label": "not a product (name, governance, or deal-structure row)",
        "field": "n/a",
        "rates_platform": None,
        "rate_src": "n/a",
        "sales": None,
        "sales_why": "not a licensable product row",
        "unit": "n/a — not offered as a priced item",
        "unit_mid": None,
        "reach": "n/a",
        "buyers_out": "n/a",
        "suppliers_out": "n/a",
        "export": "n/a",
    },
    "sealed_named_only": {
        "label": "sealed or nuclear / reserved item (named only)",
        "field": "not offered in catalogs",
        "rates_platform": None,
        "rate_src": "no buyer-facing price; not for filing PDFs, catalogs that leave the private estate, or marketing",
        "sales": None,
        "sales_why": "not priced for sale in this catalog",
        "unit": "not priced; named only",
        "unit_mid": None,
        "reach": "US-only / restricted",
        "buyers_out": "None. Not offered outside sealed US-only files. No overseas buyers or suppliers are listed.",
        "suppliers_out": "None listed.",
        "export": "US-only / restricted; do not export descriptions or know-how",
    },
}

# Rows forced to a category / role / cmp / flags
SEALED_ROWS = {30, 43, 128, 134, 141, 142, 143, 144}
# 30 trade-secret reserved media; 43 nuclear/separate energy pointer; 128+ sealed security
NOT_PRODUCT_ROWS = {41, 44, 45, 88, 90, 119, 120, 124}
# 119 is a standing product rule — treat as not a standalone priced SKU

SPECIAL = {
    1: ("service_vehicle", "platform", "M"),
    2: ("marine_platform", "platform", "M"),
    3: ("datacenter_campus", "platform", "P"),
    4: ("space_systems", "platform", "M"),
    5: ("fab_industrial", "platform", "C"),
    6: ("thermal_cooling", "addon", "C"),
    7: ("optical_core", "platform", "P"),
    8: ("optical_core", "platform", "P"),
    9: ("optical_core", "platform", "P"),
    10: ("optical_core", "platform", "P"),
    11: ("path_interconnect", "platform", "P"),
    12: ("racks_enclosures", "platform", "P"),
    13: ("thermal_cooling", "addon", "C"),
    17: ("thermal_cooling", "addon", "C"),
    18: ("space_systems", "addon", "C"),  # place options include space; commercial also ground/water
    20: ("materials_classes", "addon", "C"),
    40: ("control_software", "platform", "P"),
    107: ("control_software", "platform", "P"),
    152: ("racks_enclosures", "platform", "C"),
    153: ("racks_enclosures", "platform", "C"),
    154: ("racks_enclosures", "addon", "C"),
    264: ("path_interconnect", "platform", "P"),
    265: ("racks_enclosures", "platform", "P"),
    266: ("path_interconnect", "platform", "P"),
    267: ("power_conversion", "addon", "C"),
    268: ("power_conversion", "addon", "C"),
    269: ("energy_storage", "platform", "C"),
    270: ("mechanical_latch", "platform", "P"),
    271: ("thermal_cooling", "addon", "C"),
    272: ("materials_classes", "addon", "C"),
    273: ("thermal_cooling", "addon", "C"),
    274: ("materials_classes", "addon", "P"),
    275: ("security_restricted", "platform", "P"),
    276: ("thermal_cooling", "addon", "C"),
    277: ("sensors_sensing", "addon", "C"),
    278: ("comms_wireless", "addon", "C"),
    279: ("power_conversion", "platform", "P"),
    280: ("power_conversion", "platform", "P"),
    281: ("materials_classes", "addon", "C"),
    282: ("manufacturing_methods", "platform", "P"),
    283: ("sensors_sensing", "addon", "C"),
    284: ("comms_wireless", "platform", "C"),
    285: ("sensors_sensing", "platform", "C"),
    16: ("thermal_cooling", "addon", "C"),
    18: ("thermal_cooling", "addon", "C"),
    21: ("materials_classes", "addon", "C"),
    22: ("thermal_cooling", "addon", "C"),
    27: ("power_conversion", "addon", "C"),
    32: ("power_conversion", "addon", "C"),
    33: ("mechanical_latch", "addon", "C"),
    34: ("thermal_cooling", "addon", "C"),
    36: ("compute_core", "platform", "P"),
    37: ("manufacturing_methods", "addon", "C"),
    38: ("comms_wireless", "addon", "C"),
    39: ("security_restricted", "addon", "P"),
    42: ("security_restricted", "addon", "P"),
    46: ("optical_core", "addon", "P"),
    47: ("optical_core", "addon", "P"),
    48: ("optical_core", "addon", "C"),
    49: ("power_conversion", "addon", "C"),
    57: ("optical_core", "addon", "C"),
    58: ("power_conversion", "addon", "C"),
    60: ("optical_core", "addon", "C"),
    65: ("security_restricted", "addon", "M"),
    73: ("security_restricted", "addon", "M"),
    75: ("sensors_sensing", "addon", "C"),
    76: ("security_restricted", "platform", "M"),
    77: ("optical_core", "addon", "C"),
    78: ("optical_core", "addon", "C"),
    79: ("comms_wireless", "addon", "C"),
    80: ("power_conversion", "addon", "P"),
    83: ("power_conversion", "addon", "C"),
    84: ("mechanical_latch", "addon", "C"),
    85: ("energy_storage", "addon", "C"),
    86: ("energy_storage", "addon", "C"),
    89: ("not_a_product", "na", "—"),
    93: ("thermal_cooling", "addon", "C"),
    97: ("optical_core", "addon", "C"),
    229: ("power_conversion", "addon", "C"),
    230: ("power_conversion", "addon", "C"),
    231: ("service_vehicle", "addon", "M"),
    232: ("comms_wireless", "addon", "C"),
    237: ("comms_wireless", "addon", "C"),
    240: ("thermal_cooling", "addon", "C"),
    243: ("comms_wireless", "addon", "C"),
    250: ("comms_wireless", "addon", "C"),
    252: ("compute_core", "platform", "P"),
}

# Keyword rules: (regex, category, default_role)
import re
KW = [
    (r"kill[- ]switch|duress|malicious|containment|deception|bait|quarantine|shadows, interceptors|stamp control|re-entry control|deterrence", "security_restricted", "addon"),
    (r"nuclear|separate energy-source|separate energy source", "sealed_named_only", "sealed"),
    (r"trade[- ]secret|reserved (heating|cooling|media|mix)", "sealed_named_only", "sealed"),
    (r"Syldrun|control layer|orchestrat|CUDA|self-contained areas|OBSERVERS|Switchoff", "control_software", "addon"),
    (r"satellite|orbital|space offload|dawn-dusk|energy-return pack|Sunreach", "space_systems", "addon"),
    (r"wireless|hotspot|telecom|messages? and communications|wave(?:s)? for messages|through-material wave|free-space|direct-to-cell|radio waves used for", "comms_wireless", "addon"),
    (r"echo-rang|sonar|radar|eye-like|compound eye|polarization|tapetum|IR pit|fovea|inspection|sensor", "sensors_sensing", "addon"),
    (r"optical memory|hold-until-change|light-path|light-based bits|prism|photonic|colour-decode|color-decode|converter Z|Core A", "optical_core", "addon"),
    (r"transceiver|fiber-optic|optical medium|silicon photonics|laser power|pinhole laser|mirrors and/or lenses|magnifying", "optical_core", "addon"),
    (r"super cable|RACKLINK|rack board|interposer|package board|intake cone|inner door|multi-lane|path carrier|stacked-cup|stripped path|hose/snake|pocket-hose", "path_interconnect", "addon"),
    (r"\bcable\b|interconnect|lane|branching|loss-map|indexing release", "path_interconnect", "addon"),
    (r"SUPERUNIT|rack|container-as-rack|enclosure|housing|flood / empty|wall, or floor used as the rack|hexagons or honeycomb", "racks_enclosures", "addon"),
    (r"battery|batteries|energy.storage|store-feed|front buffer|local recycle|recapture|SMES|supercap", "energy_storage", "addon"),
    (r"own power|plug-in source|converter|conversion core|UPS|power cube|energy compression|polarity|spark source|ioniz|electrolysis|fuel cell|thermoelectric|regen brak", "power_conversion", "addon"),
    (r"cooling|radiator|heat-export|heat export|ventilat|sweating|thermosiphon|vortex|CDU|cold-plate|freezer|magnetocaloric|site-cooling", "thermal_cooling", "addon"),
    (r"foam|ceramic|material class|animal / natural|every category of material|diamond replacement|superfluid|supersolid|breathable|skins|periodic table|new structures", "materials_classes", "addon"),
    (r"making methods|manufactur|fab-shell|Swiftforge|multi-fab", "manufacturing_methods", "addon"),
    (r"latch|lever|keys, locks|gears|meshing teeth|swivel", "mechanical_latch", "addon"),
    (r"Starhitch|Lifehaven|service and care vehicle|ambulance|work bay", "service_vehicle", "addon"),
    (r"ice module|pontoon|lightweight hull|Pykrete|marine", "marine_platform", "addon"),
    (r"Wellspring|power island|compute campus", "datacenter_campus", "addon"),
    (r"sound / frequency|vibration|magnetic shield|magnet", "materials_classes", "addon"),
]



# Option packs: several rows are variants of one parent feature. They are priced as a T7
# add-on pack (smaller planning sales), not as six copies of a platform license.
TIMING_PACK = set(range(61, 65)) | set(range(66, 72))  # C2 pocket-trigger + C4 burst-timing
D1_OPTION_PACK = set(range(50, 61)) | {74, 77}  # D1 architecture options
CAPSULE_PACK = {53, 224, 253, 254, 257, 259}  # codes, capsules, dots, bubbles

def classify(n: int, title: str, cmp_in: str, ownership: str) -> tuple[str, str, str]:
    if n in SEALED_ROWS or "trade secret" in (ownership or "").lower():
        if n == 30 or "trade secret" in (ownership or "").lower():
            return "sealed_named_only", "sealed", "P"
        return "sealed_named_only", "sealed", "P"
    if n in NOT_PRODUCT_ROWS or "NOT A PRODUCT" in (ownership or "").upper() or "governance" in (ownership or "").lower():
        return "not_a_product", "na", "—"
    if n in SPECIAL:
        return SPECIAL[n]
    blob = title or ""
    for pat, cat, role in KW:
        if re.search(pat, blob, re.I):
            cmp = cmp_in if cmp_in in ("C", "M", "P") else "C"
            # security keywords stay restricted
            if cat == "security_restricted" and cmp == "C":
                cmp = "M"
            return cat, role, cmp
    cmp = cmp_in if cmp_in in ("C", "M", "P") else "C"
    # Remaining titled options that clearly sit with a parent family, not a generic cable default
    low = (title or "").lower()
    if any(k in low for k in ("qubit", "cpu plus core", "semiconductor", "semi core", "converter body", "hybrid core")):
        return "compute_core", "addon", "P" if cmp=="C" else cmp
    if any(k in low for k in ("capsule", "dots", "bubble and marking")):
        return "materials_classes", "addon", cmp
    if any(k in low for k in ("coolant", "insulation", "heat", "thermal", "foil", "ventilat", "vacuum", "suction")):
        return "thermal_cooling", "addon", cmp
    if any(k in low for k in ("charge", "power", "current", "voltage", "igniter", "spark", "pump")):
        return "power_conversion", "addon", cmp
    if any(k in low for k in ("store", "buffer", "battery", "recycle")):
        return "energy_storage", "addon", cmp
    if any(k in low for k in ("coating", "material", "foam", "ceramic", "mat", "shell")):
        return "materials_classes", "addon", cmp
    if any(k in low for k in ("light", "laser", "optical", "prism", "beam", "photon", "mirror", "lens", "diffraction", "holdgate")):
        return "optical_core", "addon", cmp
    if any(k in low for k in ("burst-timing", "pocket-trigger", "c2 pocket", "c4 burst")):
        return "optical_core", "addon", cmp
    if any(k in low for k in ("path", "lane", "pathway", "stack", "conduit")):
        return "path_interconnect", "addon", cmp
    return "materials_classes", "addon", cmp  # generic supporting option, classes only, not a copied cable default



def rates_for(cat: str, role: str, cmp: str) -> tuple[tuple[float, float, float] | None, str]:
    meta = CATEGORIES[cat]
    if meta["rates_platform"] is None:
        return None, meta["rate_src"]
    if cat == "sealed_named_only" or cat == "not_a_product":
        return None, meta["rate_src"]
    # Start from category field band, then adjust by C/M/P and role
    if cmp == "M" and cat not in ("comms_wireless",):
        # military items: aerospace/defense band unless already aero
        rates = FIELD_AERO
        src = "PatentAuditor 5 Mar 2026 aerospace/defense 3–7%"
        if role == "addon":
            rates = FEATURE_GOV
            src = "feature-only government-field planning 1–5% (estate note; still within / under the aerospace/defense band)"
        return rates, src
    if cmp == "P":
        rates = PLAN_EXCL
        src = meta["rate_src"] + " — priced here on the exclusive / tightly limited 3–8% core band because this row is tagged P"
        return rates, src
    # C
    rates = meta["rates_platform"]
    src = meta["rate_src"]
    if role == "addon" and rates == FIELD_TELECOM:
        return rates, src
    if role == "addon" and rates == PLAN_EXCL:
        return PLAN_NONEX, src + " — add-on sold on the non-exclusive 0.5–5% band"
    return rates, src


def sales_for(meta: dict, role: str) -> tuple[tuple[int, int, int] | None, str]:
    if not meta["sales"]:
        return None, meta["sales_why"]
    s = meta["sales"]
    if role == "addon":
        s = (max(500_000, int(s[0] * 0.35)), max(1_000_000, int(s[1] * 0.35)), max(5_000_000, int(s[2] * 0.35)))
        why = meta["sales_why"] + " — scaled down because this row is priced as a T7 add-on / feature, not a standalone platform license"
        return s, why
    return s, meta["sales_why"]


def pack_sales(n, sales, why):
    if not sales:
        return sales, why
    if n in TIMING_PACK:
        s = tuple(max(400_000, int(x * 0.4)) for x in sales)
        return s, why + " — this is one dimension in the C2/C4 timing / trigger option pack, priced as a share of that add-on pack, not a standalone platform license"
    if n in D1_OPTION_PACK:
        s = tuple(max(600_000, int(x * 0.55)) for x in sales)
        return s, why + " — this is one option in the D1 path-architecture pack, priced as a share of that pack"
    if n in CAPSULE_PACK:
        s = tuple(max(500_000, int(x * 0.5)) for x in sales)
        return s, why + " — this is one option in the capsule / dot / marking pack, priced as a share of that pack"
    return sales, why


def reach_adjust(meta: dict, cmp: str, cat: str, role: str) -> tuple[str, str, str, str]:
    reach, buyers, suppliers, export = meta["reach"], meta["buyers_out"], meta["suppliers_out"], meta["export"]
    if cat in ("sealed_named_only", "not_a_product"):
        return reach, buyers, suppliers, export
    if cmp == "M":
        if reach == "global":
            reach = "US + allied export"
        export = (export + "; military version US-only or US + allied, EAR/ITAR counsel flag").strip("; ")
        buyers = buyers + " Military / government version: US + allied only, counsel first."
    return reach, buyers, suppliers, export


def price_row(n: int, title: str, cmp_in: str, ownership: str, filed: str, score, partner: str) -> dict:
    cat, role, cmp = classify(n, title, cmp_in, ownership)
    # keep incoming C/M/P when it is a real tier and not overwritten by sealed/not-product
    if cmp_in in ("C", "M", "P") and cat not in ("sealed_named_only", "not_a_product") and n not in SPECIAL:
        # SPECIAL may force cmp; keyword path keeps cmp_in already. If SPECIAL not used, prefer existing cmp.
        cmp = cmp_in
    if n in SPECIAL:
        cat, role, cmp = SPECIAL[n]
        # still honor sealed
        if n in SEALED_ROWS:
            cat, role, cmp = "sealed_named_only", "sealed", "P"
    if n in NOT_PRODUCT_ROWS:
        cat, role, cmp = "not_a_product", "na", "—"
    if n in SEALED_ROWS:
        cat, role, cmp = "sealed_named_only", "sealed", "P"

    meta = CATEGORIES[cat]
    rates, rate_src = rates_for(cat, role, cmp)
    sales, sales_why = sales_for(meta, role)
    sales, sales_why = pack_sales(n, sales, sales_why)
    reach, buyers, suppliers, export = reach_adjust(meta, cmp, cat, role)

    out = {
        "n": n,
        "title": title,
        "cmp": cmp,
        "category_id": cat,
        "category": meta["label"],
        "role": role,
        "ownership": ownership,
        "filed": filed,
        "score": score,
        "partner": partner,
        "reach": reach,
        "buyers_out": buyers,
        "suppliers_out": suppliers,
        "export": export,
        "unit": meta["unit"],
        "unit_mid": meta["unit_mid"],
        "rate_src": rate_src,
        "sales_why": sales_why,
        "open_reason": None,
        "roy_w": None, "roy_m": None, "roy_b": None,
        "sales_w": None, "sales_m": None, "sales_b": None,
        "pct_w": None, "pct_m": None, "pct_b": None,
        "unit_roy_w": None, "unit_roy_m": None, "unit_roy_b": None,
    }
    if rates is None or sales is None:
        if cat == "not_a_product":
            out["open_reason"] = "Not a product row (name, governance, or standing rule). No planning price."
        elif cat == "sealed_named_only":
            out["open_reason"] = "Named only. Sealed or nuclear / reserved item. Not priced for sale. US-only / restricted. Details stay in sealed files."
        else:
            out["open_reason"] = "No sourced basis for a dollar illustration in this category."
        return out

    pw, pm, pb = rates
    sw, sm, sb = sales
    out.update({
        "pct_w": pw, "pct_m": pm, "pct_b": pb,
        "sales_w": sw, "sales_m": sm, "sales_b": sb,
        "roy_w": sw * pw / 100.0,
        "roy_m": sm * pm / 100.0,
        "roy_b": sb * pb / 100.0,
    })
    if meta["unit_mid"]:
        out["unit_roy_w"] = meta["unit_mid"] * pw / 100.0
        out["unit_roy_m"] = meta["unit_mid"] * pm / 100.0
        out["unit_roy_b"] = meta["unit_mid"] * pb / 100.0
    return out


def planning_text(r: dict, short: bool = False) -> str:
    if r["open_reason"]:
        return f"OPEN — {r['open_reason']} Floor $0. Not a quote."
    mid = (
        f"Planning mid: {r['pct_m']:g}% of {money(r['sales_m'])} practicing net sales "
        f"= {money(r['roy_m'])}/yr before costs"
    )
    band = f"{r['pct_w']:g}–{r['pct_b']:g}% (mid {r['pct_m']:g}%)"
    wmb = f"{money(r['roy_w'])} / {money(r['roy_m'])} / {money(r['roy_b'])}"
    sales = f"{money(r['sales_w'])} / {money(r['sales_m'])} / {money(r['sales_b'])}"
    unit_bit = ""
    if r["unit_roy_m"] is not None:
        unit_bit = (
            f" Per-unit royalty illustration on a mid comparable of {money(r['unit_mid'])}: "
            f"about {money(r['unit_roy_w'])} / {money(r['unit_roy_m'])} / {money(r['unit_roy_b'])} per licensed unit "
            f"(worst/mid/best rate). "
        )
    if short:
        return (
            f"ESTIMATE, not a quote. Field: {r['category']}. Running royalty {band}. "
            f"If one licensee later sells {sales} of practicing product (worst/mid/best planning assumption, not a TAM): "
            f"{wmb} that year before costs. {mid}. Floor $0."
        )
    return (
        f"ESTIMATE only, not a quote or a forecast. Category: {r['category']}. "
        f"Royalty basis: running % of net sales of products that practice this item"
        f"{' (or a per-unit fee)' if r['unit_roy_m'] is not None else ''}. "
        f"Band: {band}. Source: {r['rate_src']}. "
        f"Planning illustration if one licensee later sells {sales} of practicing product "
        f"(worst / mid / best; {r['sales_why']}): royalty about {wmb} that year before costs. "
        f"{unit_bit}"
        f"Comparable public unit range: {r['unit']}. "
        f"Cited market size (TAM): OPEN (no sourced TAM attached to this row; do not treat the illustration as a market size). "
        f"Honest floor until a real deal exists: $0."
    )


def reach_text(r: dict) -> str:
    if r["category_id"] == "not_a_product":
        return "n/a — not a product row."
    if r["category_id"] == "sealed_named_only":
        return (
            "US-only / restricted. Named only. No overseas buyers or suppliers. "
            "Not for filing PDFs, buyer-safe catalogs, teasers, or marketing."
        )
    return (
        f"{r['reach']}. "
        f"Buyers outside the US: {r['buyers_out']} "
        f"Suppliers outside the US: {r['suppliers_out']} "
        f"Export-control: {r['export']}."
    )


def mid_label(r: dict) -> str:
    if r["open_reason"]:
        return "OPEN"
    return money(r["roy_m"])
