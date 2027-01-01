#!/usr/bin/env python3
"""
Step 4 Full-Portfolio Simulation, Licensing Menu, Town/Farm/City Heat-Reuse,
5 Multi-Use Scopes, and Automated Audit Suite:
Group 2 DataPlex Campus Builders + Cerebras Systems (Both Sides)


Date: December 21, 2026 (America/Los_Angeles)
PRIVATE for project and counsel. First-order engineering-economics model.
All Step 4 figures are modeled engineering estimates, never contractor quotes.

Hard exclusions enforced (0 exceptions, verified by automated audit):
- NO Syldrun anywhere (excluded per  until built).
- NO trade secrets, NO unfiled/sealed ideas, NO nuclear/defense tracks (Bundles 5 & 6).
- Mapped strictly to the 51 already-filed non-secret civilian U.S. provisionals.
"""
import json, os, re

os.umask(0o077)
OUT_DIR = "/workspace/legal/outreach/group2-dataplex-cerebras"
os.makedirs(OUT_DIR, exist_ok=True)
os.chmod(OUT_DIR, 0o700)

TIERS = ["worst", "mid", "best"]
TIER_LABELS = {
    "worst": "Tier C (Commercial / Worst)",
    "mid": "Tier M (Middle / Ruggedized Civilian / Mid)",
    "best": "Tier P (Private / Top-End Best)",
}
TIER_SHORT = {"worst": "Tier C", "mid": "Tier M", "best": "Tier P"}
YEARS = 10

# ================= EXACT GROUP 1 STEP 4 CONSTANTS =================
CONV_MONTHS = 21.0
CONV_MONTHS_ENV = (18.0, 30.0)
CAPEX_PER_MW = 17_600_000.0        # C&W 2026 all-in benchmark [PUBLIC PROXY]
CAPEX_PER_MW_LOW = 11_300_000.0    # JLL 2026 shell+core [PUBLIC PROXY]
CAPEX_PER_MW_HIGH = 42_600_000.0   # C&W all-in + JLL AI fit-out $25M/MW [PUBLIC PROXY]
CARRY_RATE_YR = 0.08               # ASSUMED discount / carry rate
ELEC_RATE_KWH = 0.0896             # EIA industrial, rolling 12 mo ending Sep 2026 [PUBLISHED]
WATER_RATE_M3 = 15.66 / 1000.0 * 264.172052  # 50-city commercial water+sewer avg [PUBLISHED]
HOURS_YR = 8760.0
HUT8_NOI_PER_MW_MONTH = 454_000_000.0 / 245.0 / 12.0  # Hut 8 River Bend $454M/yr on 245 MW [PUBLISHED PROXY]

TIME_CUT = {"worst": 0.20, "mid": 0.36, "best": 0.50}      # PUBLIC PROXY modular schedule cut
CAPEX_CUT = {"worst": 0.00, "mid": 0.08, "best": 0.20}     # PUBLIC PROXY modular capex cut
DATAPLEX_PUE = {"worst": 1.23726, "mid": 1.10043, "best": 1.04355}  # project FILED MODEL (JX-PPA-050)
CAPTURED_M3_PER_MW_YR = {"worst": 2601.72, "mid": 5763.20, "best": 5763.20}  # project FILED MODEL
WATER_CAPTURE = {"worst": 0.165, "mid": 0.3655, "best": 0.3655}     # project FILED MODEL

CONCRETE_M3_PER_100MW = 12_500.0
STEEL_TONNES_PER_100MW = 750.0
WASTE_CUT_MODULAR = {"worst": 0.20, "mid": 0.35, "best": 0.50}
HEX_PACKING_FILL = 0.90689968
SQUARE_PACKING_FILL = 0.78539816
BESS_FOOTPRINT_CUT = 1.0 - (SQUARE_PACKING_FILL / HEX_PACKING_FILL)

DIESEL_BASE_L_PER_MW_YR = 18_750.0
DIESEL_USD_PER_L = 1.05
DIESEL_DISPLACE_SHARE = {"worst": 0.10, "mid": 0.25, "best": 0.40}

# ================= LICENSING MENU & DEAL FLOORS =================
RATE_C = {"worst": 0.03, "mid": 0.07, "best": 0.12}   # Full-package net-value royalty share
RATE_B = {t: 1.25 * RATE_C[t] for t in TIERS}         # Pillar-bundle step-up (1.25x Option C)
A_RATE_CAMPUS_MULT = 1.5                               # A-la-carte step-up (1.5x Option C)
A_MIN_MW = 50.0
B_MIN_MW = 100.0
C_MIN_MW = 100.0
A_PILOT_FEE = {"worst": 250_000.0, "mid": 500_000.0, "best": 1_000_000.0}
B_PILOT_FEE = {"worst": 500_000.0, "mid": 1_000_000.0, "best": 2_000_000.0}
C_UPFRONT_SPLIT = 0.30
C_RUNNING_SPLIT = 0.70
EXCL_PREMIUM = (0.25, 0.50)

# On-file hardware / semiconductor benchmarks (Kemmerer & Lu 2010 on file)
SEMI_RATE = {"worst": 0.010, "mid": 0.015, "best": 0.020}      # 1.0% - 2.0% semiconductor/chip net sales
HW_SYS_RATE = {"worst": 0.035, "mid": 0.040, "best": 0.045}    # 3.5% - 4.5% hardware/system net sales

# Cerebras Side A Component / Hardware Per-Unit Reference Model (MODELED REFERENCE — unit ASP & shipments NOT publicly disclosed)
CEREBRAS_SIDE_A_REF = {
    "pricing_rule": "Per-unit royalty on every unit manufactured, sold, or deployed internally (blocks hyperscaler/cloud internal-use loopholes), priced for full value at first sale.",
    "contract_controls": [
        "Upfront license fee (Tier C $500k / Tier M $1.5M / Tier P $3.0M modeled reference)",
        "Annual minimum royalty floor (Tier C $350k/yr / Tier M $1.0M/yr / Tier P $2.5M/yr modeled reference)",
        "Quarterly reporting + independent CPA audit rights (with cost-shift if >5% under-reporting)",
        "Internal-deployment deemed-sale valuation clause (no zero-dollar internal cloud transfer loophole)",
        "Non-exclusive by default; optional exclusivity add-on only (+25% to +50% premium / 4.5%-5.0% band)",
    ],
    "unpublished_metrics_flagged": [
        "Cerebras CS-4 and CS-5 unit ASP is NOT publicly disclosed.",
        "Annual CS-4 / CS-5 wafer-scale system shipment counts are NOT publicly disclosed.",
        "Exact rack-level cooling BOM per CS-4/CS-5 system is NOT publicly disclosed.",
    ],
    "ref_system_asp_usd": 2_000_000.0,  # MODELED REFERENCE placeholder per wafer-scale rack system ($2M) for sensitivity illustration ONLY
    "ref_units_per_yr": 500,            # MODELED REFERENCE volume (500 systems/yr = $1.0B annual gross hardware/deployment value)
    "upfront_fee": {"worst": 500_000.0, "mid": 1_500_000.0, "best": 3_000_000.0},
    "annual_min_floor": {"worst": 350_000.0, "mid": 1_000_000.0, "best": 2_500_000.0},
}

# the Attorney-Funding Options (pre-counsel deals, Dec 21 2026)
ATTORNEY_FUNDING_OPTIONS = [
    {
        "option": "Option 1: Non-Refundable Option / Due-Diligence Deposit",
        "range": "$15,000 - $50,000 (credited toward upfront license fee at closing)",
        "mechanism": "Paid upon term-sheet / LOI execution so project can immediately retain outside IP licensing counsel without out-of-pocket cash.",
    },
    {
        "option": "Option 2: Capped Buyer Legal-Fee Reimbursement",
        "range": "$10,000 - $25,000 cap",
        "mechanism": "Buyer directly reimburses the outside IP licensing counsel for drafting and closing the definitive NDA/license agreement.",
    },
    {
        "option": "Option 3: Deferred-Fee IP Licensing Counsel",
        "range": "Paid at closing directly out of the upfront license wire",
        "mechanism": "Once a signed term sheet or LOI is in hand, retain boutique IP licensing counsel on deferred/closing-wire payment terms.",
    },
]

# ================= HEAT-REUSE & WTE CONSTANTS (EXACT GROUP 1) =================
HEAT_EXPORT_SHARE = {"worst": 0.15, "mid": 0.30, "best": 0.50}  # Distinct Tier C 15% / Tier M 30% / Tier P 50%
ODENSE_MWH_YR = 100_000.0
ODENSE_HOMES = 6_900.0
MWH_PER_HOME = ODENSE_MWH_YR / ODENSE_HOMES
GH_KWH_M2 = {"worst": 430.0, "mid": 250.0, "best": 95.5}
M2_PER_ACRE = 4046.8564224
GAS_USD_MCF = 10.92
MMBTU_PER_MCF = 1.036
KWH_PER_MMBTU = 293.07107
GAS_EFF = 0.80
HEAT_USD_MWH = (GAS_USD_MCF / (MMBTU_PER_MCF * KWH_PER_MMBTU)) * 1000.0 / GAS_EFF
WTE_ELEC = {"worst": 236.21, "mid": 528.01, "best": 942.63}
WTE_HEAT = {"worst": 81.13, "mid": 185.45, "best": 310.46}
TIP_USD_TONNE = 62.28 / 0.90718474
WTE_REF_TONNES = {"low": 10_000.0, "mid": 50_000.0, "high": 100_000.0}
PEOPLE_PER_TONNE_YR = 1000.0 / (4.9 * 365.0 * 0.45359237)

# ================= PORTFOLIO INVENTORY (51 FILED CIVILIAN PROVISIONALS) =================
PORTFOLIO_SUMMARY = {
    "total_filed_uspto_provisionals": 51,
    "earlier_filed_nov23_to_dec18": 47,
    "civilian_bundles_filed_dec20_21": 4,
    "hard_exclusions": [
        "ZERO unfiled defense/dual-use Bundle 5",
        "ZERO unfiled civilian nuclear Bundle 6",
        "ZERO trade secrets, sealed files, or unfiled ideas",
        "ZERO excluded AI control/coordination software layers (excluded everywhere until built)",
    ],
}

PILLARS = {
    "P1": "Campus / Structure & Fast-Build",
    "P2": "Cooling / Water / Thermal",
    "P3": "Power / Energy / Fuel / Grid",
    "P4": "Compute / Chips / Interconnects / Security",
    "P5": "Construction Robotics / Logistics",
}

FAMILIES = [
    ("P1", "B004 Part I (64/224,725) Earth-sheltered DataPlex campus (Farm, Mound City, Regular buried variants)", "campus"),
    ("P1", "PPA-4 (64/204,991) & PPA-6 (64/205,021) Wellspring co-located power-compute & SwiftForge prefab rapid-build", "campus"),
    ("P1", "B002-VI (64/224,720) & B005-III (64/224,727) Acoustic noise-reshaping walls & interlocking structural panels", "campus"),
    ("P2", "B004 Part I & II (64/224,725) Cooling-water capture + waste-heat-regenerated salt-liquid desiccant cooling", "campus"),
    ("P2", "PN-3 (64/209,221) Pumped thin-fin direct-to-chip liquid cooling block & headers", "hardware"),
    ("P2", "PPA-2 (64/204,951), PN-6/7 (64/209,228/246) Cold-core thermal storage & vapor-zone heat-pump retrofits", "campus"),
    ("P3", "B004 Part III (64/224,725) Hybrid battery + supercapacitor AI spike absorption & hex-packed BESS", "campus"),
    ("P3", "PPA-16 (64/205,103) & B002-II (64/224,720) Chambered super-cables & modular power distribution", "campus"),
    ("P3", "B004 Part IV (64/224,725) Waste-to-energy hubs & fuel/microgrid power generation", "campus"),
    ("P4", "PPA-FS-A..F (64/205,038-084) Optical memory package, rack/cooling, loss-map path branching & rack frame", "hardware"),
    ("P4", "PPA-17/18 (64/206,028/175) & PN-9A/9B (64/210,233/235) Light-decoded hybrid core, equal-length superlinks & stacked towers", "hardware"),
    ("P4", "B002-I/VIII (64/224,720), B003 (64/224,723) & Bundle 3 UNF-002 (64/225,565) Dielectric gel hosts & air-gap security", "hardware"),
    ("P5", "PPA-19/20D (64/209,179/236) Road-legal split-section self-building factory & aerial carrier", "campus"),
    ("P5", "B002-III/X/XII (64/224,720) & Bundle 3 PN-5D (64/225,565) Electric utility command vehicle & automated site logistics", "campus"),
]

# ================= 5 MULTI-USE SCOPES =================
MULTIUSE_SCOPES = [
    {
        "id": "farms",
        "name": "Farms",
        "families": [
            ("B004 Part I", "64/224,725", "Farm version 10701: halls buried under fields, farm surface level with adjoining fields, cropland stays active"),
            ("B004 Part I", "64/224,725", "Cooling-water capture to pool; selectable uses include crops and greenhouses"),
            ("B004 Part IV", "64/224,725", "Waste-to-energy hubs and mobile units; standalone farm/town waste-to-energy bin"),
            ("B001 Part III", "64/224,718", "Farm version of earth-sheltered computing hall cluster with greenhouse terraces"),
            ("PPA-4", "64/204,991", "Co-located power-compute campus with warm-water loop exported to greenhouse heat networks"),
        ],
        "benefits": ["Farmland stays in production above halls", "Recovered cooling water to crops/greenhouses", "Exported waste heat (15%/30%/50% Tier C/M/P)", "Farm & town waste-to-energy"],
        "quant": "reuse",
    },
    {
        "id": "shelters",
        "name": "Shelters",
        "families": [
            ("B004 Part I", "64/224,725", "Sealed public shelter use 10708: halls, tunnels and shelter rooms, wholly underground for severe weather/emergencies (civilian only)"),
            ("B004 Part V & VI", "64/224,725", "Buried pipe anode-pin corrosion protection and earth-sensing structural/moisture nodes"),
            ("B005 Part III", "64/224,727", "Interlocking layered structural panels (ICC 500 / FEMA P-361 cover >= 12 in horizontal, >= 36 in vertical)"),
        ],
        "benefits": ["Severe-weather tornado/hurricane civilian protection across AL/LA/WV", "Shared concrete/earthwork reduces standalone shelter cost", "Structural health & moisture telemetry"],
        "quant": "shared_campus",
    },
    {
        "id": "underground_existing",
        "name": "Underground Infrastructure for Existing Cities",
        "families": [
            ("B004 Part I", "64/224,725", "Regular no-city buried/bermed halls & urban utility tunnel tie-ins (vibration drop 6.15 - 13.34 dB at 5-20 m)"),
            ("B002 Part VI", "64/224,720", "Acoustic noise-reshaping walls & cavities for urban/suburban noise compliance (crucial for Fairfield/Birmingham)"),
            ("PN-6 & PN-7", "64/209,228/246", "Vapor-zone heat-pump & water-side building retrofits for existing municipal districts"),
        ],
        "benefits": ["Solves suburban noise & aesthetic opposition", "District heating tie-in to existing downtown/industrial loops", "Excavation spoil reuse (15.7% / 36.5% / 52.1% fill share)"],
        "quant": "shared_campus",
    },
    {
        "id": "new_land_city",
        "name": "New Land-Based City-Scale Builds",
        "families": [
            ("B004 Part I", "64/224,725", "Mound City variant: multi-hall compute core under planned civic/residential/commercial terraces"),
            ("PPA-6 & PPA-19", "64/205,021 / 209,179", "SwiftForge prefab fab-park & self-building factory for rapid phased district construction"),
            ("B004 Part I (6.7)", "64/224,725", "64-town resilient mesh network topology (full-mesh 100% survival after 6 link losses)"),
        ],
        "benefits": ["Co-locates power, compute, heat, water, and housing/commercial zones", "Cut modular construction waste 20% / 35% / 50%", "Turns mega-sites (Red Clay 1.5 GW, LM Core WV) into economic anchors"],
        "quant": "shared_campus",
    },
    {
        "id": "marine_city",
        "name": "Marine City-Scale Builds",
        "families": [
            ("B005 Parts I/II/IV/V", "64/224,727", "Modular marine structures, floating/coastal compute platforms and interlocking marine structural panels"),
            ("B004 Part I & II", "64/224,725", "Seawater/water-side thermal exchange & humid-climate salt-liquid desiccant dehumidification"),
            ("PPA-16 & Bundle 3 PN-5D", "64/205,103 / 225,565", "Chambered subsea/coastal super-cables & automated marine/coastal cargo logistics"),
        ],
        "benefits": ["Bypass inland land/water constraints for Gulf/coastal expansion", "Modular floating expansion pods", "High-humidity desiccant & water-side cooling synergy"],
        "quant": "shared_campus",
    },
]

# ================= THE 7 GROUP 2 + CEREBRAS COMPANIES =================
COMPANIES = [
    {
        "id": "applied_digital",
        "name": "Applied Digital (Delta Forge 1 LA + Delta Forge 2 AL)",
        "short": "Applied Digital",
        "role_type": "AI Factory Campus Builder (Hyperscale Lease Developer)",
        "site": "Rapides Parish, LA (Delta Forge 1: 430 MW) & Brookwood, AL (Delta Forge 2: 210 MW)",
        "executives": "Wes Cummins (Chairman & CEO), Mark Chavez (CCO & GC), Todd Gale (CDO)",
        "contact_route": "Web form (applieddigital.com/contact) / outside IR (apld@gateway-grp.com) ONLY — HELD for warm counsel intro",
        "email_direct": None,
        "outreach_status": "HOLD (Warm Counsel Intro)",
        "mw_published": 640.0,
        "invest_usd": 6_800_000_000.0,
        "public_scale": "640 MW combined (Delta Forge 1: 430 MW / $3.6B, 300 MW Meta lease, $1.49B notes for 150 MW Bldg 1; Delta Forge 2: 210 MW / $3.2B, 1.26M sq ft)",
        "public_timeline": "Delta Forge 1 Bldg 1 mid-2027; Delta Forge 2 H1 2028",
        "pue_ref": 1.54,
        "pue_ref_label": "1.54 industry average proxy (campus-specific PUE not publicly disclosed)",
        "water_factor": 1.0,
        "water_note": "Exact campus cooling water draw not publicly disclosed; evaporative baseline proxy used until NDA",
        "pillars": ["P1", "P2", "P3", "P5"],
        "unpublished_flags": [
            "Campus-specific target PUE not publicly disclosed (uses 1.54 proxy).",
            "Annual cooling-water draw (m3/yr) not publicly disclosed (uses evaporative proxy).",
            "Per-MW lease NOI not publicly disclosed (uses Hut 8 $154.4k/MW-mo proxy).",
        ],
        "reuse_tie_in": "Both Rapides Parish, LA and Brookwood, AL sit in humid Southern timber/farm corridors where waste-heat greenhouse export, water-use minimization (explicitly raised by Rapides Parish officials in Nov 2026), and severe-weather shelter/noise walls directly ease local permitting.",
        "goals": [
            "Deliver 150 MW Delta Forge 1 Bldg 1 by mid-2027 and 210 MW Delta Forge 2 by H1 2028 on tight hyperscaler lease deadlines.",
            "Lower construction capex and interest carry on $1.49B+ project-level debt facilities.",
            "Address local LA/AL water and utility scrutiny during rapid AI factory scaling.",
        ],
    },
    {
        "id": "cloverleaf",
        "name": "Cloverleaf Infrastructure (Project Red Clay, AL)",
        "short": "Cloverleaf",
        "role_type": "Utility-Scale Powered-Site Developer (1.5 GW)",
        "site": "Lowndes County, Alabama (Project Red Clay; anchor tenant Lambda)",
        "executives": "David (Dave) Berry (Co-Founder & CEO), Houston Morgan (optional general Counsel)",
        "contact_route": "info@cloverleafinfra.com (Verified direct company email)",
        "email_direct": "info@cloverleafinfra.com",
        "outreach_status": "READY (Direct Email Drafted)",
        "mw_published": 1500.0,
        "invest_usd": None,
        "public_scale": "1,500 MW (1.5 GW) approved campus; anchor tenant Lambda announced >$33B total state investment (campus + IT)",
        "public_timeline": "Construction start proposed Q1 2027; first ops Q4 2028; 1,000 MW Q4 2029; full 1,500 MW buildout",
        "pue_ref": 1.54,
        "pue_ref_label": "1.54 industry average proxy (campus PUE not publicly disclosed)",
        "water_factor": 1.0,
        "water_note": "Project Red Clay cooling-water volume not publicly disclosed; evaporative baseline proxy used",
        "pillars": ["P1", "P2", "P3", "P5"],
        "unpublished_flags": [
            "Developer-only site capex (separate from Lambda's >$33B total investment) not publicly disclosed.",
            "Campus target PUE and annual water draw not publicly disclosed.",
        ],
        "reuse_tie_in": "Lowndes County is a rural Black Belt agricultural county with active community scrutiny around the Oct 2026 tax-incentive vote. Pairing Project Red Clay with farm greenhouse heat export, recovered-water irrigation, and rural severe-weather shelters creates tangible county-wide benefits.",
        "goals": [
            "Hit aggressive Q1 2027 groundbreaking -> Q4 2028 first ops -> Q4 2029 1,000 MW delivery milestones.",
            "Deliver powered, liquid-cooling-ready, grid-resilient pads for Lambda's 4-building AI campus.",
            "Strengthen Lowndes County community alignment with visible local heat/water/resilience benefits.",
        ],
    },
    {
        "id": "dc_blox",
        "name": "DC BLOX (Birmingham, Huntsville, Montgomery, AL)",
        "short": "DC BLOX",
        "role_type": "Regional Colocation & Hyperscale Edge-Node Builder",
        "site": "Birmingham (~5 MW expansion), Montgomery (5 MW design / $30M initial), Huntsville (edge node), AL",
        "executives": "Jeff Uphues (CEO), Alan Poole (General Counsel), Mark Masi (Chief Development Officer)",
        "contact_route": "Web form only (dcblox.com/contact-us/) — HELD for warm counsel intro",
        "email_direct": None,
        "outreach_status": "HOLD (Warm Counsel Intro)",
        "mw_published": 15.0,
        "invest_usd": 30_000_000.0,
        "public_scale": "15 MW modeled active AL edge-node baseline (5 MW Birmingham expansion + 5 MW Montgomery design + 5 MW Huntsville proxy); 15 Southeast campuses total",
        "public_timeline": "Birmingham rezoning hearing Nov 2026; Montgomery 1.25 MW live scaling to 5 MW; phased Southeast rollouts",
        "pue_ref": 1.54,
        "pue_ref_label": "1.54 industry average proxy (DC BLOX PUE not publicly disclosed)",
        "water_factor": 1.0,
        "water_note": "Cooling water draw not publicly disclosed; evaporative baseline proxy used",
        "pillars": ["P1", "P2", "P3", "P5"],
        "unpublished_flags": [
            "Huntsville AL site MW not publicly disclosed (5 MW conservative proxy used alongside Birmingham 5 MW + Montgomery 5 MW).",
            "Total combined Alabama capex beyond Montgomery's $30M initial investment not publicly disclosed.",
            "Facility PUE and cooling-water volume not publicly disclosed.",
            "NOTE: At 15 MW AL-only scale, 50 MW / 100 MW deal floors bind — best licensed across DC BLOX's multi-campus Southeast build-to-suit pipeline.",
        ],
        "reuse_tie_in": "DC BLOX faces urban rezoning review in Birmingham (Nov 2026) and emphasizes 'Serve Locally' community outreach. Acoustic noise-reshaping walls (B002-VI), underground/enclosed compact footprints, and municipal/shelter tie-ins directly de-risk urban permitting.",
        "goals": [
            "Clear Birmingham urban rezoning and speed modular 5-40 MW edge-node deployments across Alabama and the Southeast.",
            "Standardize rapid-build repeatable shells across its 15-campus Southeast footprint.",
            "Minimize community noise, visual footprint, and water draw in metro sites.",
        ],
    },
    {
        "id": "patmos",
        "name": "Patmos (Fairfield / Birmingham, AL)",
        "short": "Patmos",
        "role_type": "Adaptive-Reuse High-Density AI Data-Center Builder",
        "site": "Fairfield (Birmingham metro), Alabama — 50 MW former Walmart Supercenter conversion",
        "executives": "John Johnson (CEO)",
        "contact_route": "info@patmos.tech (Verified direct company email)",
        "email_direct": "info@patmos.tech",
        "outreach_status": "READY (Direct Email Drafted)",
        "mw_published": 50.0,
        "invest_usd": 150_000_000.0,
        "public_scale": "50 MW high-density AI conversion; $150M announced investment (~50 permanent jobs)",
        "public_timeline": "Site purchase advanced Nov 2026; exact commissioning date not publicly disclosed",
        "pue_ref": 1.54,
        "pue_ref_label": "1.54 industry average proxy (Fairfield PUE not publicly disclosed)",
        "water_factor": 1.0,
        "water_note": "Fairfield cooling water draw not publicly disclosed; evaporative baseline proxy used",
        "pillars": ["P1", "P2", "P3", "P5"],
        "unpublished_flags": [
            "Exact construction completion / go-live date not publicly disclosed.",
            "Target PUE and cooling-water volume not publicly disclosed.",
        ],
        "reuse_tie_in": "Fairfield residents packed town halls (Aug 2026) and filed suit (Dec 2026) over noise, power, and neighborhood impact. Acoustic noise-reshaping walls (B002-VI), vapor-zone building retrofits (PN-6/7), closed-loop desiccant cooling, and local heat/shelter benefits directly address resident objections.",
        "goals": [
            "Rapidly convert an existing big-box shell into a 50 MW high-density AI facility within a $150M capex envelope.",
            "Eliminate neighborhood noise and water-strain objections in Fairfield.",
            "Deploy modular high-density cooling and power retrofits without ground-up civil delays.",
        ],
    },
    {
        "id": "digi_power_x",
        "name": "Digi Power X (Columbiana, AL)",
        "short": "Digi Power X",
        "role_type": "AI Campus Landlord & Power Infrastructure Developer",
        "site": "Columbiana, Alabama — 40 MW AI Campus (Phase 1: 15 MW Cerebras live access; Phase 2: 25 MW building)",
        "executives": "Michel Amar (Chairman & CEO), Alec Amar (President), Jagan Jeyapal (CTO)",
        "contact_route": "ir@digipowerx.com (Verified direct company email)",
        "email_direct": "ir@digipowerx.com",
        "outreach_status": "READY (Direct Email Drafted)",
        "mw_published": 40.0,
        "invest_usd": 200_000_000.0,
        "public_scale": "40 MW total (Phase 1: 15 MW early access to Cerebras Dec 15, 2026; Phase 2: 25 MW under construction, $200M project financing pending)",
        "public_timeline": "Phase 1 Jan 2027 ops (~6-wk ramp); Phase 2 targeting March 2027",
        "pue_ref": 1.54,
        "pue_ref_label": "1.54 industry average proxy (Columbiana PUE not publicly disclosed)",
        "water_factor": 1.0,
        "water_note": "Columbiana cooling water draw not publicly disclosed; evaporative baseline proxy used",
        "pillars": ["P1", "P2", "P3", "P5"],
        "unpublished_flags": [
            "Campus PUE and cooling-water volume not publicly disclosed.",
            "Phase 1 standalone capex not separately disclosed ($200M pending financing covers Phase 2/campus buildout).",
            "NOTE: At 40 MW single-site scale, 50 MW / 100 MW deal floors bind — ideal as a multi-site portfolio license or co-packaged with tenant Cerebras.",
        ],
        "reuse_tie_in": "Columbiana (Shelby County, AL) sits near rural farms and timberland. Modular heat export to greenhouses, water recovery, and power-smoothing BESS strengthen Digi Power X's pitch to both Cerebras and local Alabama stakeholders.",
        "goals": [
            "Deliver Phase 2 (25 MW) by March 2027 on schedule while closing $200M in project financing.",
            "Support Cerebras's ultra-high-density liquid-cooled CS-4/CS-5 racks reliably in humid Alabama.",
            "Replicate the Columbiana blueprint across future AI colocation sites with lower capex/MW.",
        ],
    },
    {
        "id": "lm_core",
        "name": "LM Core Energy Services (Boone County, WV)",
        "short": "LM Core",
        "role_type": "Power-First Data-Center Campus & Microgrid Developer",
        "site": "Boone County, West Virginia (former Hobet Mining Complex / Project Country Roads)",
        "executives": "Jarrette Lewis (CEO)",
        "contact_route": "info@lmcoreenergy.com (Verified direct company email)",
        "email_direct": "info@lmcoreenergy.com",
        "outreach_status": "READY (Direct Email Drafted)",
        "mw_published": None,
        "invest_usd": 9_650_000_000.0,
        "public_scale": "$9.65B WV-certified Phase 1 campus + onsite power/storage/microgrid (derived 227 / 548 / 854 MW); long-term MOU vision up to 10 GW through 2034",
        "public_timeline": "WV certified Nov 2026; exact Phase 1 start/COD not publicly disclosed; 10 GW vision through 2034",
        "pue_ref": 1.54,
        "pue_ref_label": "1.54 industry average proxy (Boone County PUE not publicly disclosed)",
        "water_factor": 1.0,
        "water_note": "Cooling water draw not publicly disclosed; evaporative baseline proxy used",
        "pillars": ["P1", "P2", "P3", "P5"],
        "unpublished_flags": [
            "Exact Phase 1 MW not publicly disclosed — derived from $9.65B certified investment (227 MW low / 548 MW mid / 854 MW high).",
            "Exact construction start and Phase 1 completion date not publicly disclosed.",
            "Target PUE and cooling-water volume not publicly disclosed.",
            "10 GW through 2034 vision is noted separately as unmodeled roadmap upside (not double-counted).",
        ],
        "reuse_tie_in": "Reclaiming the former Hobet strip-mine complex in Boone County, WV is a natural fit for earth-sheltered DataPlex halls (using mine overburden/spoil), onsite microgrid + hybrid BESS/supercap smoothing, municipal waste-to-energy, and district heat/greenhouses for Appalachian economic renewal.",
        "goals": [
            "Turn reclaimed Hobet mine land into a self-powered, microgrid-backed multi-hundred-MW AI campus.",
            "Minimize civil grading costs and accelerate phased delivery on a $9.65B Phase 1 budget.",
            "Answer Boone County resident questions (Dec 2026 community meeting) with local jobs, heat, and resilient infrastructure.",
        ],
    },
    {
        "id": "cerebras",
        "name": "Cerebras Systems (NASDAQ: CBRS) — BOTH SIDES",
        "short": "Cerebras (Both Sides)",
        "role_type": "Vertically Integrated AI Wafer-Scale Hardware & Hyperscale Inference Capacity Operator (Side A + Side B)",
        "site": "Sunnyvale, CA HQ | Columbiana, AL Phase 1 (15 MW live ramp) & Phase 2 (25 MW) + 750 MW OpenAI Inference Buildout (+1.25 GW Option)",
        "executives": "Andrew Feldman (CEO & Co-Founder), Shirley Li (General Counsel), Julie Shin Choi (Chief Ecosystem Officer)",
        "contact_route": "info@cerebras.ai (Verified direct company email — Dual-Side Hardware + Campus Draft)",
        "email_direct": "info@cerebras.ai",
        "outreach_status": "READY (Dual-Side Email Drafted)",
        "mw_published": 775.0,
        "invest_usd": 24_600_000_000.0,
        "public_scale": "Side A: CS-4 shipping (Q1 2027 crossover), WSE-5/CS-5 ramping early summer 2027, DOE Genesis Mission MOU. Side B: 775 MW active (25 MW Columbiana Ph 2 + 750 MW OpenAI 3-4 yr buildout; 700 gross MW contracted by end-2027; $24.6B S-1 backlog) + 1.25 GW OpenAI option (2.0 GW potential by 2030)",
        "public_timeline": "Columbiana Ph 1 Jan 2027 ops; Ph 2 March 2027; CS-5 early summer 2027; 700 gross MW by end-2027; 750 MW OpenAI over 3-4 yrs",
        "pue_ref": 1.54,
        "pue_ref_label": "1.54 industry average proxy (Cerebras fleet PUE not publicly disclosed)",
        "water_factor": 1.0,
        "water_note": "Cerebras campus cooling water draw not publicly disclosed; evaporative baseline proxy used",
        "pillars": ["P1", "P2", "P3", "P4", "P5"],
        "unpublished_flags": [
            "Side A: CS-4 / CS-5 unit ASP, annual unit shipment counts, and rack cooling BOM are NOT publicly disclosed (modeled reference sensitivity shown separately).",
            "Side B: Cerebras fleet PUE and cooling-water volume are NOT publicly disclosed (uses 1.54 / evaporative proxy).",
            "Side B: OpenAI's optional +1.25 GW (to 2.0 GW by 2030) is shown separately as upside, not added to the 775 MW active baseline.",
        ],
        "reuse_tie_in": "Cerebras's 750 MW OpenAI inference buildout (plus Columbiana, AL) runs ultra-dense liquid-cooled wafer-scale racks that produce high-grade, steady warm-water loops — ideal for district heat export (15%/30%/50% Tier C/M/P) and greenhouse/town reuse while speeding local site approvals.",
        "goals": [
            "Side A: Push wafer-scale power delivery, direct-to-chip liquid cooling, memory/IO interconnects, and packaging for CS-4, CS-5, and the DOE Genesis Mission MOU.",
            "Side B: Eliminate data-center construction delays (flagged at UBS Tech Conf Dec 2026) to deliver 700 gross MW by end-2027 and 750 MW for OpenAI.",
            "Compress Columbiana Phase 2 and multi-site inference campus timelines while lowering cooling/power overhead.",
        ],
    },
]

# ================= CORE STEP 4 CALCULATIONS =================
def calc_per_mw(tier, pue_ref, water_factor):
    tc = TIME_CUT[tier]
    cc = CAPEX_CUT[tier]
    dp_months = CONV_MONTHS * (1.0 - tc)
    months_saved = CONV_MONTHS - dp_months
    capex_saved = CAPEX_PER_MW * cc
    carry_saved = CAPEX_PER_MW * CARRY_RATE_YR * (months_saved / 12.0)
    dp_pue = DATAPLEX_PUE[tier]
    pue_delta = max(0.0, pue_ref - dp_pue)
    mwh_saved_yr = pue_delta * HOURS_YR
    power_usd_yr = mwh_saved_yr * 1000.0 * ELEC_RATE_KWH
    water_m3_yr = CAPTURED_M3_PER_MW_YR[tier] * water_factor
    water_usd_yr = water_m3_yr * WATER_RATE_M3
    diesel_l_yr = DIESEL_BASE_L_PER_MW_YR * DIESEL_DISPLACE_SHARE[tier]
    diesel_usd_yr = diesel_l_yr * DIESEL_USD_PER_L
    early_rev = HUT8_NOI_PER_MW_MONTH * months_saved
    base_10yr = capex_saved + carry_saved + YEARS * (power_usd_yr + water_usd_yr) + early_rev
    full_10yr = base_10yr + YEARS * diesel_usd_yr
    r_pct = RATE_C[tier]
    royalty_10yr = full_10yr * r_pct
    return {
        "tier": tier, "tier_label": TIER_LABELS[tier],
        "conv_months": CONV_MONTHS, "dataplex_months": dp_months, "months_saved": months_saved,
        "dataplex_pue": dp_pue, "pue_delta": pue_delta,
        "capex_saved_usd": capex_saved, "carry_saved_usd": carry_saved,
        "mwh_saved_yr": mwh_saved_yr, "power_usd_yr": power_usd_yr,
        "water_m3_yr": water_m3_yr, "water_usd_yr": water_usd_yr,
        "diesel_l_yr": diesel_l_yr, "diesel_usd_yr": diesel_usd_yr,
        "early_rev_usd": early_rev,
        "base_dataplex_10yr_usd": base_10yr, "total_10yr_usd": full_10yr,
        "royalty_share_pct": r_pct, "royalty_10yr_usd": royalty_10yr,
        "royalty_upfront_usd": royalty_10yr * C_UPFRONT_SPLIT,
        "royalty_running_yr_usd": (royalty_10yr * C_RUNNING_SPLIT) / YEARS,
        "royalty_avg_yr_usd": royalty_10yr / YEARS,
        "concrete_base_m3": CONCRETE_M3_PER_100MW / 100.0,
        "steel_base_t": STEEL_TONNES_PER_100MW / 100.0,
        "modular_waste_cut_pct": WASTE_CUT_MODULAR[tier],
        "bess_footprint_cut_pct": BESS_FOOTPRINT_CUT,
    }

def scale_metrics(pmw, mw):
    out = dict(pmw)
    out["mw"] = mw
    for k in [
        "capex_saved_usd", "carry_saved_usd", "mwh_saved_yr", "power_usd_yr",
        "water_m3_yr", "water_usd_yr", "diesel_l_yr", "diesel_usd_yr",
        "early_rev_usd", "base_dataplex_10yr_usd", "total_10yr_usd",
        "royalty_10yr_usd", "royalty_upfront_usd", "royalty_running_yr_usd",
        "royalty_avg_yr_usd", "concrete_base_m3", "steel_base_t",
    ]:
        out[k] = pmw[k] * mw
    return out

def a_rate(t, kind):
    if kind == "campus":
        return A_RATE_CAMPUS_MULT * RATE_C[t]
    return HW_SYS_RATE[t]

def calc_cerebras_side_a:
    ref_rev_yr = CEREBRAS_SIDE_A_REF["ref_system_asp_usd"] * CEREBRAS_SIDE_A_REF["ref_units_per_yr"]
    tiers_out = {}
    for t in TIERS:
        semi_yr = max(CEREBRAS_SIDE_A_REF["annual_min_floor"][t], ref_rev_yr * SEMI_RATE[t])
        hw_yr = max(CEREBRAS_SIDE_A_REF["annual_min_floor"][t], ref_rev_yr * HW_SYS_RATE[t])
        upfront = CEREBRAS_SIDE_A_REF["upfront_fee"][t]
        tiers_out[t] = {
            "tier_label": TIER_LABELS[t],
            "semi_rate": SEMI_RATE[t],
            "hw_system_rate": HW_SYS_RATE[t],
            "upfront_fee_usd": upfront,
            "annual_min_floor_usd": CEREBRAS_SIDE_A_REF["annual_min_floor"][t],
            "ref_annual_gross_value_usd": ref_rev_yr,
            "ref_semi_running_yr_usd": semi_yr,
            "ref_semi_10yr_total_usd": upfront + YEARS * semi_yr,
            "ref_hw_running_yr_usd": hw_yr,
            "ref_hw_10yr_total_usd": upfront + YEARS * hw_yr,
            "per_unit_semi_usd": CEREBRAS_SIDE_A_REF["ref_system_asp_usd"] * SEMI_RATE[t],
            "per_unit_hw_usd": CEREBRAS_SIDE_A_REF["ref_system_asp_usd"] * HW_SYS_RATE[t],
        }
    return {
        "pricing_rule": CEREBRAS_SIDE_A_REF["pricing_rule"],
        "contract_controls": CEREBRAS_SIDE_A_REF["contract_controls"],
        "unpublished_metrics_flagged": CEREBRAS_SIDE_A_REF["unpublished_metrics_flagged"],
        "ref_system_asp_usd": CEREBRAS_SIDE_A_REF["ref_system_asp_usd"],
        "ref_units_per_yr": CEREBRAS_SIDE_A_REF["ref_units_per_yr"],
        "tiers": tiers_out,
    }

def build_all:
    per_100mw_ref = {t: scale_metrics(calc_per_mw(t, 1.54, 1.0), 100.0) for t in TIERS}
    companies_full = []
    licensing_out = []
    multiuse_companies = []

    for c in COMPANIES:
        derived = None
        if c["mw_published"] is not None:
            mw_mid = c["mw_published"]
            mw_basis = "published"
        else:
            derived = {
                "low": c["invest_usd"] / CAPEX_PER_MW_HIGH,
                "mid": c["invest_usd"] / CAPEX_PER_MW,
                "high": c["invest_usd"] / CAPEX_PER_MW_LOW,
            }
            mw_mid = derived["mid"]
            mw_basis = "derived_from_investment"

        cases = {}
        for t in TIERS:
            pmw = calc_per_mw(t, c["pue_ref"], c["water_factor"])
            p100 = scale_metrics(pmw, 100.0)
            camp_mid = scale_metrics(pmw, mw_mid)
            camp_derived = None
            if derived is not None:
                camp_derived = {k: scale_metrics(pmw, v) for k, v in derived.items}
            cases[t] = {"per_mw": pmw, "per_100mw": p100, "campus_mid": camp_mid, "campus_derived": camp_derived}

        # Cerebras Side B 2.0 GW option sensitivity
        option_2gw = None
        if c["id"] == "cerebras":
            option_2gw = {t: scale_metrics(calc_per_mw(t, c["pue_ref"], c["water_factor"]), 2000.0) for t in TIERS}

        comp_entry = {
            **c,
            "mw_mid": mw_mid,
            "mw_basis": mw_basis,
            "mw_derived": derived,
            "cases": cases,
            "option_2gw_sensitivity": option_2gw,
        }
        companies_full.append(comp_entry)

        # Licensing Menu + Heat Reuse
        pill = c["pillars"]
        npil = len(pill)
        fam_counts = {p: sum(1 for f in FAMILIES if f[0] == p) for p in PILLARS}
        menu = {}
        reuse = {}
        mu_tiers = {}

        for t in TIERS:
            pmw = cases[t]["per_mw"]
            vm = pmw["total_10yr_usd"]

            # Option C Full Package
            c_calc = RATE_C[t] * vm * mw_mid
            c_floor = RATE_C[t] * vm * C_MIN_MW
            c_effective = max(c_floor, c_calc)

            # Option A A-la-Carte
            a_items = []
            for (p, fam, kind) in FAMILIES:
                if p not in pill:
                    continue
                r = a_rate(t, kind)
                base_mw = (vm / npil) / fam_counts[p]
                floor = RATE_C[t] * vm * A_MIN_MW
                running = A_PILOT_FEE[t] + r * base_mw * mw_mid
                total = max(floor, running)
                a_items.append({
                    "pillar": p, "family": fam, "kind": kind, "rate": r,
                    "floor_10yr": floor, "running_10yr": running,
                    "campus_total_10yr": total, "floor_binds": floor > running,
                })
            a_floor = RATE_C[t] * vm * A_MIN_MW

            # Option B Pillar Bundles
            b_items = []
            for p in pill:
                floor = B_PILOT_FEE[t] + RATE_B[t] * (vm / npil) * B_MIN_MW
                running = B_PILOT_FEE[t] + RATE_B[t] * (vm / npil) * mw_mid
                total = max(floor, running)
                b_items.append({
                    "pillar": p, "name": PILLARS[p], "rate": RATE_B[t],
                    "floor_10yr": floor, "campus_total_10yr": total,
                    "floor_binds": floor > running,
                })
            b_floor = B_PILOT_FEE[t] + RATE_B[t] * (vm / npil) * B_MIN_MW

            menu[t] = {
                "value_per_mw_10yr": vm,
                "A": {"floor_one_family_10yr": a_floor, "three_families_floor_10yr": 3 * a_floor, "pilot_fee": A_PILOT_FEE[t], "min_mw": A_MIN_MW, "items": a_items},
                "B": {"floor_one_pillar_10yr": b_floor, "pilot_fee": B_PILOT_FEE[t], "min_mw": B_MIN_MW, "items": b_items, "all_pillars_separately_10yr": sum(x["campus_total_10yr"] for x in b_items)},
                "C": {
                    "rate": RATE_C[t], "floor_10yr": c_floor, "campus_calc_10yr": c_calc,
                    "effective_total_10yr": c_effective, "floor_binds": c_floor > c_calc,
                    "upfront": C_UPFRONT_SPLIT * c_effective,
                    "running_yr": (C_RUNNING_SPLIT * c_effective) / YEARS,
                    "min_mw": C_MIN_MW,
                },
                "exclusivity_addon": {"low": EXCL_PREMIUM[0] * c_effective, "high": EXCL_PREMIUM[1] * c_effective},
            }

            # Heat / Water / WTE Reuse
            heat_mwh = HEAT_EXPORT_SHARE[t] * HOURS_YR * mw_mid
            heat_mwth = HEAT_EXPORT_SHARE[t] * mw_mid
            homes = heat_mwh / MWH_PER_HOME
            gh_acres = heat_mwh * 1000.0 / GH_KWH_M2[t] / M2_PER_ACRE
            heat_usd = heat_mwh * HEAT_USD_MWH
            water_m3 = pmw["water_m3_yr"] * mw_mid
            water_usd = water_m3 * WATER_RATE_M3
            reuse_10yr = YEARS * (heat_usd + water_usd)
            inc_roy_10yr = RATE_C[t] * reuse_10yr

            wte = {}
            for k, tons in WTE_REF_TONNES.items:
                e = tons * WTE_ELEC[t]
                h = tons * WTE_HEAT[t]
                val = e * ELEC_RATE_KWH + (h / 1000.0) * HEAT_USD_MWH + tons * TIP_USD_TONNE
                wte[k] = {
                    "tonnes_yr": tons, "people_equiv": tons * PEOPLE_PER_TONNE_YR,
                    "elec_mwh_yr": e / 1000.0, "heat_mwh_yr": h / 1000.0,
                    "tipping_avoided_usd_yr": tons * TIP_USD_TONNE, "value_usd_yr": val,
                }

            reuse[t] = {
                "heat_export_share": HEAT_EXPORT_SHARE[t],
                "heat_mwth": heat_mwth, "heat_mwh_yr": heat_mwh,
                "homes_equiv": homes, "greenhouse_acres_equiv": gh_acres,
                "heat_value_usd_yr": heat_usd,
                "water_reuse_m3_yr": water_m3, "water_reuse_usd_yr": water_usd,
                "wte": wte,
                "reuse_value_10yr_usd": reuse_10yr,
                "incremental_royalty_10yr_usd": inc_roy_10yr,
                "incremental_royalty_avg_yr_usd": inc_roy_10yr / YEARS,
            }

            cm = cases[t]["campus_mid"]
            mu_tiers[t] = {
                "campus_value_10yr_usd": cm["total_10yr_usd"],
                "farm_reuse_value_10yr_usd": reuse_10yr,
                "combined_campus_plus_farm_10yr_usd": cm["total_10yr_usd"] + reuse_10yr,
                "C_effective_campus_10yr": c_effective,
                "farm_incremental_C_10yr": inc_roy_10yr,
                "C_plus_farm_10yr": c_effective + inc_roy_10yr,
                "homes_equiv": homes,
                "gh_acres": gh_acres,
            }

        licensing_out.append({
            "id": c["id"], "short": c["short"], "name": c["name"], "role_type": c["role_type"],
            "mw_mid": mw_mid, "pillars": pill, "menu": menu, "reuse": reuse, "tie_in": c["reuse_tie_in"],
        })
        multiuse_companies.append({
            "id": c["id"], "short": c["short"], "name": c["name"], "mw_mid": mw_mid, "tiers": mu_tiers,
        })

    per_100mw_reuse = {}
    for t in TIERS:
        heat = HEAT_EXPORT_SHARE[t] * HOURS_YR * 100.0
        per_100mw_reuse[t] = {
            "heat_export_share": HEAT_EXPORT_SHARE[t],
            "heat_mwth": HEAT_EXPORT_SHARE[t] * 100.0,
            "heat_mwh_yr": heat,
            "homes": heat / MWH_PER_HOME,
            "gh_acres": heat * 1000.0 / GH_KWH_M2[t] / M2_PER_ACRE,
            "heat_usd_yr": heat * HEAT_USD_MWH,
        }

    cerebras_side_a = calc_cerebras_side_a

    res_full = {
        "meta": {
            "date": "2026-12-21",
            "inventor": "the project (USPTO Customer Number REDACTED_CUSTOMER_NUMBER)",
            "private": True,
            "modeled_disclaimer": "All Step 4 figures are modeled engineering estimates, never contractor quotes.",
            "portfolio": PORTFOLIO_SUMMARY,
            "attorney_funding_options": ATTORNEY_FUNDING_OPTIONS,
        },
        "per_100mw_ref": per_100mw_ref,
        "companies": companies_full,
        "cerebras_side_a": cerebras_side_a,
    }
    res_lic = {
        "meta": {
            "date": "2026-12-21", "private": True,
            "rates": {"C": RATE_C, "B": RATE_B, "A_campus": {t: a_rate(t, "campus") for t in TIERS}, "A_hardware": HW_SYS_RATE, "semi": SEMI_RATE},
            "floors": {"A_min_mw": A_MIN_MW, "B_min_mw": B_MIN_MW, "C_min_mw": C_MIN_MW, "A_pilot_fee": A_PILOT_FEE, "B_pilot_fee": B_PILOT_FEE},
            "heat_export_share": HEAT_EXPORT_SHARE,
            "attorney_funding_options": ATTORNEY_FUNDING_OPTIONS,
        },
        "per_100mw_reuse": per_100mw_reuse,
        "cerebras_side_a": cerebras_side_a,
        "companies": licensing_out,
    }
    res_mu = {
        "meta": {
            "date": "2026-12-21", "private": True,
            "note": "All 5 multi-use scopes (farms, shelters, underground existing cities, new land-based cities, marine cities). Farms carry quantified heat/water reuse; other scopes share campus model with zero double-counting.",
        },
        "scopes": MULTIUSE_SCOPES,
        "companies": multiuse_companies,
    }
    return res_full, res_lic, res_mu

def fm(v):
    if abs(v) >= 1e9: return "$%.2fB" % (v / 1e9)
    if abs(v) >= 1e6: return "$%.1fM" % (v / 1e6)
    return "$%.0fk" % (v / 1e3)

def write_markdowns(res_full, res_lic, res_mu):
    # 1. NDA-Safe Emails (01)
    emails_md = [
        "# Group 2 DataPlex + Cerebras (Both Sides) — NDA-Safe Outreach Emails",
        "",
        "> **Safety Rule:** Broad already-filed civilian product categories ONLY. Zero confidential mechanisms, zero filing numbers, zero commercial pricing terms, and zero restricted tracks. All technical briefings strictly behind a signed mutual NDA. Drafts only — nothing sent here.",
        "",
        "## Outreach Routing Summary",
        "| Company | Status | Verified Email / Route | Attn |",
        "|---|---|---|---|",
    ]
    for c in COMPANIES:
        emails_md.append("| %s | %s | %s | %s |" % (c["short"], c["outreach_status"], c["contact_route"], c["executives"]))
    emails_md.append("")

    email_bodies = {
        "cerebras": (
            "info@cerebras.ai",
            "U.S. patent-pending AI hardware, high-density cooling & rapid-build campus IP - licensing inquiry",
            "Attn: Shirley Li, General Counsel, or Julie Shin Choi, Chief Ecosystem Officer",
            """Hello,

I'm the project, an independent inventor in California with 51 U.S. patent-pending civilian filings spanning both sides of Cerebras's current growth: (1) processor, memory, interconnect, and direct-to-chip high-density liquid cooling hardware, and (2) modular rapid-build data-center campus construction, shelter and structural resilience, water-efficient closed-loop cooling, and power and solar infrastructure.

As Cerebras commissions Columbiana Phase 1, scales CS-4 and CS-5 systems, and builds out Columbiana Phase 2 and multi-hundred-megawatt inference capacity, I would welcome a licensing conversation covering either or both tracks — or broader modular infrastructure for farms, shelters, underground infrastructure for existing cities, and new land-based or marine city-scale builds. Under a mutual NDA, I can share tiered package options so your team can choose the exact scope that fits your roadmap.

All technical disclosures, briefings, and patent-pending details are shared strictly behind a signed mutual NDA. I have a one-page mutual NDA ready to send on reply, and I am available for consulting if useful.

More about me: [site-redacted]

Best regards,
the project
Independent Inventor
[site-redacted]
[email-redacted]""",
        ),
        "cloverleaf": (
            "info@cloverleafinfra.com",
            "U.S. patent-pending rapid-build AI campus, cooling & power infrastructure - licensing inquiry",
            "Attn: David Berry, Co-Founder & CEO, or Houston Morgan, optional general Counsel",
            """Hello,

I'm the project, an independent inventor in California with U.S. patent-pending civilian filings in modular rapid-build campus construction, shelter and structural resilience, water-efficient closed-loop cooling, power and solar infrastructure, and marine structures.

As Cloverleaf Infrastructure readies large powered AI campuses such as Project Red Clay in Lowndes County, Alabama, I would welcome a licensing or partnership discussion — whether for core data-center campus delivery or broader modular infrastructure for farms, shelters, underground infrastructure for existing cities, and new land-based or marine city-scale builds. Under a mutual NDA, I would share the full set of tiered package options so your team can choose the exact scope that fits your build.

All technical disclosures, briefings, and patent-pending details are shared strictly behind a signed mutual NDA. I have a one-page mutual NDA ready to send on reply.

More about me: [site-redacted]

Best regards,
the project
Independent Inventor
[site-redacted]
[email-redacted]""",
        ),
        "patmos": (
            "info@patmos.tech",
            "U.S. patent-pending high-density AI conversion, acoustic resilience & cooling IP - licensing inquiry",
            "Attn: John Johnson, CEO",
            """Hello,

I'm the project, an independent inventor in California with U.S. patent-pending civilian filings in modular rapid-build construction, shelter and structural resilience, water-efficient closed-loop cooling, power and solar infrastructure, compute and data-center hardware, and marine structures.

As Patmos converts existing buildings into high-density AI facilities such as its Fairfield, Alabama technology campus, I would welcome a licensing conversation — whether for high-density retrofit, acoustic/resilience and cooling scope, or broader modular infrastructure for farms, shelters, underground infrastructure for existing cities, and new land-based or marine city-scale builds. Under a mutual NDA, I would share the full set of tiered package options so your team can choose the exact scope that fits your build.

All technical disclosures, briefings, and patent-pending details are shared strictly behind a signed mutual NDA. I have a one-page mutual NDA ready to send on reply.

More about me: [site-redacted]

Best regards,
the project
Independent Inventor
[site-redacted]
[email-redacted]""",
        ),
        "digi_power_x": (
            "ir@digipowerx.com",
            "U.S. patent-pending AI campus, power & high-density cooling infrastructure - licensing inquiry",
            "Attn: Michel Amar, Chairman & CEO, or Alec Amar, President",
            """Hello,

I'm the project, an independent inventor in California with U.S. patent-pending civilian filings in power and solar infrastructure, modular rapid-build campus construction, shelter and structural resilience, water-efficient closed-loop cooling, and marine structures.

As Digi Power X scales its Columbiana, Alabama AI data-center campus from Phase 1 into Phase 2 and future powered AI sites, I would welcome a licensing or partnership discussion — whether for core powered-campus infrastructure or broader modular infrastructure for farms, shelters, underground infrastructure for existing cities, and new land-based or marine city-scale builds. Under a mutual NDA, I would share the full set of tiered package options so your team can choose the exact scope that fits your build.

All technical disclosures, briefings, and patent-pending details are shared strictly behind a signed mutual NDA. I have a one-page mutual NDA ready to send on reply.

More about me: [site-redacted]

Best regards,
the project
Independent Inventor
[site-redacted]
[email-redacted]""",
        ),
        "lm_core": (
            "info@lmcoreenergy.com",
            "U.S. patent-pending power, microgrid & rapid-build AI campus infrastructure - licensing inquiry",
            "Attn: Jarrette Lewis, CEO",
            """Hello,

I'm the project, an independent inventor in California with U.S. patent-pending civilian filings in power and solar infrastructure, modular rapid-build campus construction, shelter and structural resilience, water-efficient closed-loop cooling, and marine structures.

As LM Core Energy Services advances its Boone County, West Virginia data-center campus and microgrid development, I would welcome a partnership or licensing discussion — whether for powered campus and microgrid delivery or broader modular infrastructure for farms, shelters, underground infrastructure for existing cities, and new land-based or marine city-scale builds. Under a mutual NDA, I would share the full set of tiered package options so your team can choose the exact scope that fits your build.

All technical disclosures, briefings, and patent-pending details are shared strictly behind a signed mutual NDA. I have a one-page mutual NDA ready to send on reply.

More about me: [site-redacted]

Best regards,
the project
Independent Inventor
[site-redacted]
[email-redacted]""",
        ),
        "applied_digital": (
            "HOLD — Web form (applieddigital.com/contact) / outside IR only; recommend warm counsel intro",
            "U.S. patent-pending AI factory campus, cooling & power infrastructure - licensing inquiry",
            "Attn: Mark Chavez, CCO & General Counsel, or Todd Gale, Chief Development Officer",
            """Hello,

I'm the project, an independent inventor in California with U.S. patent-pending civilian filings in modular rapid-build campus construction, shelter and structural resilience, water-efficient closed-loop cooling, power and solar infrastructure, and marine structures.

As Applied Digital builds liquid-cooled AI factory campuses in Louisiana and Alabama, I would welcome a licensing discussion — whether for rapid-build campus delivery or broader modular infrastructure for farms, shelters, underground infrastructure for existing cities, and new land-based or marine city-scale builds. Under a mutual NDA, I would share the full set of tiered package options so your team can choose the exact scope that fits your build.

All technical disclosures, briefings, and patent-pending details are shared strictly behind a signed mutual NDA.

More about me: [site-redacted]

Best regards,
the project
Independent Inventor
[site-redacted]
[email-redacted]""",
        ),
        "dc_blox": (
            "HOLD — Web form only (dcblox.com/contact-us/); recommend warm counsel intro",
            "U.S. patent-pending data-center construction, resilience & cooling infrastructure - licensing inquiry",
            "Attn: Alan Poole, General Counsel, or Mark Masi, Chief Development Officer",
            """Hello,

I'm the project, an independent inventor in California with U.S. patent-pending civilian filings in modular rapid-build campus construction, shelter and structural resilience, water-efficient closed-loop cooling, power and solar infrastructure, and marine structures.

As DC BLOX expands its Alabama data centers and build-to-suit campuses across the Southeast, I would welcome a licensing conversation — whether for rapid-build campus and urban-resilience scope or broader modular infrastructure for farms, shelters, underground infrastructure for existing cities, and new land-based or marine city-scale builds. Under a mutual NDA, I would share the full set of tiered package options so your team can choose the exact scope that fits your build.

All technical disclosures, briefings, and patent-pending details are shared strictly behind a signed mutual NDA.

More about me: [site-redacted]

Best regards,
the project
Independent Inventor
[site-redacted]
[email-redacted]""",
        ),
    }

    for c in COMPANIES:
        to_addr, subj, attn, body = email_bodies[c["id"]]
        emails_md.extend([
            "---",
            "## %s (%s)" % (c["name"], c["outreach_status"]),
            "- **To:** %s" % to_addr,
            "- **Subject:** %s" % subj,
            "- **%s**" % attn,
            "",
            body,
            "",
        ])

    with open(os.path.join(OUT_DIR, "01-GROUP2-NDA-SAFE-EMAILS.md"), "w") as f:
        f.write("\n".join(emails_md))
    os.chmod(os.path.join(OUT_DIR, "01-GROUP2-NDA-SAFE-EMAILS.md"), 0o600)

    # 2. NDA-Safe Short Teasers (02)
    teasers_md = [
        "# Group 2 DataPlex + Cerebras (Both Sides) — Short NDA-Safe Executive Teasers",
        "",
        "> Broad already-filed civilian categories only. Zero confidential details, zero filing numbers, zero commercial pricing terms. Disclosure strictly behind signed mutual NDA.",
        "",
    ]
    short_teasers = {
        "cerebras": "Independent inventor with U.S. patent-pending filings across BOTH wafer-scale compute/memory/direct-to-chip liquid cooling hardware AND rapid-build data-center campuses, power, and water-efficient cooling. Happy to brief Cerebras's hardware and infrastructure teams under mutual NDA. [site-redacted]",
        "cloverleaf": "Independent inventor with U.S. patent-pending filings in modular rapid-build data-center campuses, water-efficient closed-loop cooling, and power/solar infrastructure — built for GW-scale powered sites like Project Red Clay. Happy to brief under mutual NDA. [site-redacted]",
        "patmos": "Independent inventor with U.S. patent-pending filings in modular rapid-build retrofits, structural/acoustic resilience, water-efficient cooling, and power infrastructure for high-density AI conversions like Fairfield, AL. Happy to brief under mutual NDA. [site-redacted]",
        "digi_power_x": "Independent inventor with U.S. patent-pending filings in power/solar infrastructure, rapid-build AI campuses, and water-efficient cooling — aligned with Columbiana Phase 2 and future AI sites. Happy to brief under mutual NDA. [site-redacted]",
        "lm_core": "Independent inventor with U.S. patent-pending filings in onsite power/microgrid infrastructure, modular rapid-build campuses, and water-efficient cooling — built for large-scale energy-backed campuses like Boone County, WV. Happy to brief under mutual NDA. [site-redacted]",
        "applied_digital": "[HOLD FOR WARM COUNSEL INTRO] Independent inventor with U.S. patent-pending filings in modular rapid-build AI factory campuses, water-efficient closed-loop cooling, and power infrastructure for Delta Forge 1 & 2. Mutual NDA required. [site-redacted]",
        "dc_blox": "[HOLD FOR WARM COUNSEL INTRO] Independent inventor with U.S. patent-pending filings in modular rapid-build data-center construction, urban structural/acoustic resilience, and water-efficient cooling for Southeast build-to-suit campuses. Mutual NDA required. [site-redacted]",
    }
    for c in COMPANIES:
        teasers_md.extend(["### %s" % c["name"], short_teasers[c["id"]], ""])
    with open(os.path.join(OUT_DIR, "02-GROUP2-NDA-SAFE-TEASERS.md"), "w") as f:
        f.write("\n".join(teasers_md))
    os.chmod(os.path.join(OUT_DIR, "02-GROUP2-NDA-SAFE-TEASERS.md"), 0o600)

    # 3. Executive Breakdown (00)
    exec_md = [
        "# Group 2 DataPlex + Cerebras (Both Sides) — Step 4 Modeled Breakdown & Full-Portfolio Fit",
        "",
        "> **PRIVATE (project & Counsel).** . Date: Dec 21, 2026 (PT).",
        "> **Disclaimer:** All Step 4 figures are modeled engineering estimates, never contractor quotes. Mapped strictly to 51 already-filed non-secret civilian U.S. provisionals. ZERO unfiled defense/nuclear items, ZERO trade secrets, ZERO excluded AI-control software.",
        "",
        "## Headline Modeled Ranges (10-Year Campus Value & Effective Option C Royalties)",
        "| Company | Modeled MW | 10-Yr Buyer Value (Tier C / M / P) | Option C 10-Yr Royalty w/ 100 MW Floor (C / M / P) | Outreach Status |",
        "|---|---:|---|---|---|",
    ]
    for c, lic in zip(res_full["companies"], res_lic["companies"]):
        vc = c["cases"]["worst"]["campus_mid"]["total_10yr_usd"]
        vm = c["cases"]["mid"]["campus_mid"]["total_10yr_usd"]
        vp = c["cases"]["best"]["campus_mid"]["total_10yr_usd"]
        rc = lic["menu"]["worst"]["C"]["effective_total_10yr"]
        rm = lic["menu"]["mid"]["C"]["effective_total_10yr"]
        rp = lic["menu"]["best"]["C"]["effective_total_10yr"]
        fb = " (100 MW floor binds)" if lic["menu"]["mid"]["C"]["floor_binds"] else ""
        exec_md.append("| %s | %.0f MW (%s) | %s / %s / %s | %s / %s / %s%s | %s |" % (
            c["short"], c["mw_mid"], c["mw_basis"],
            fm(vc), fm(vm), fm(vp), fm(rc), fm(rm), fm(rp), fb, c["outreach_status"]
        ))

    exec_md.extend([
        "",
        "## Cerebras Systems (NASDAQ: CBRS) — Dual-Side Breakdown",
        "### Side A — Compute / Wafer-Scale Hardware / Packaging / High-Density Cooling",
        "- **Live Status:** Installing/commissioning racks at Columbiana Phase 1 (15 MW, Dec 15, 2026 early access); shipping CS-4 (Q1 2027 crossover); WSE-5 / CS-5 back from fab ahead of schedule (ramping early summer 2027); DOE Genesis Mission MOU (Dec 18, 2025) on AI+HPC power, packaging, cooling, memory, and IO.",
        "- **Component Licensing Rule:** Per-unit royalty on every unit manufactured, sold, or deployed internally (blocking hyperscaler/cloud internal-use loopholes), priced for full value at first sale, with upfront fee, annual minimum floor, CPA audit rights, and Tier C / M / P rates.",
        "- **On-File Royalty Bands:** Semiconductor/chip IP **1.0% / 1.5% / 2.0%** (Tier C/M/P); Hardware/cooling/rack/interconnect systems **3.5% / 4.0% / 4.5%** (Tier C/M/P).",
        "- **Modeled Reference Sensitivity (500 systems/yr @ $2M ref ASP = $1.0B/yr gross value; ASP & unit counts NOT publicly disclosed):**",
    ])
    for t in TIERS:
        sa = res_full["cerebras_side_a"]["tiers"][t]
        exec_md.append("  - **%s:** Upfront %s | Min Floor %s/yr | Chip 10-yr ref %s (%s/unit) | System/Cooling 10-yr ref %s (%s/unit)" % (
            TIER_SHORT[t], fm(sa["upfront_fee_usd"]), fm(sa["annual_min_floor_usd"]),
            fm(sa["ref_semi_10yr_total_usd"]), fm(sa["per_unit_semi_usd"]),
            fm(sa["ref_hw_10yr_total_usd"]), fm(sa["per_unit_hw_usd"]),
        ))
    c_cb = [c for c in res_full["companies"] if c["id"] == "cerebras"][0]
    exec_md.extend([
        "",
        "### Side B — Campus / Rapid-Build / Power / Thermal Infrastructure",
        "- **Active Modeled Footprint (775 MW):** Columbiana Phase 2 (25 MW, March 2027 target) + OpenAI 750 MW multi-year take-or-pay inference capacity (700 gross MW contracted by end-2027; $24.6B S-1 backlog).",
        "- **Active 775 MW 10-Yr Buyer Value:** %s (Tier C) / %s (Tier M) / %s (Tier P)." % (
            fm(c_cb["cases"]["worst"]["campus_mid"]["total_10yr_usd"]),
            fm(c_cb["cases"]["mid"]["campus_mid"]["total_10yr_usd"]),
            fm(c_cb["cases"]["best"]["campus_mid"]["total_10yr_usd"]),
        ),
        "- **2.0 GW OpenAI Option Upside (+1.25 GW by 2030, shown separately):** 10-Yr Buyer Value %s / %s / %s; Option C 10-Yr Royalty %s / %s / %s." % (
            fm(c_cb["option_2gw_sensitivity"]["worst"]["total_10yr_usd"]),
            fm(c_cb["option_2gw_sensitivity"]["mid"]["total_10yr_usd"]),
            fm(c_cb["option_2gw_sensitivity"]["best"]["total_10yr_usd"]),
            fm(c_cb["option_2gw_sensitivity"]["worst"]["royalty_10yr_usd"]),
            fm(c_cb["option_2gw_sensitivity"]["mid"]["royalty_10yr_usd"]),
            fm(c_cb["option_2gw_sensitivity"]["best"]["royalty_10yr_usd"]),
        ),
        "",
        "## Flagged Unpublished Public Metrics (Transparently Marked)",
    ])
    for c in COMPANIES:
        exec_md.append("### %s" % c["short"])
        for fl in c["unpublished_flags"]:
            exec_md.append("- %s" % fl)
    with open(os.path.join(OUT_DIR, "00-GROUP2-CEREBRAS-EXECUTIVE-BREAKDOWN.md"), "w") as f:
        f.write("\n".join(exec_md))
    os.chmod(os.path.join(OUT_DIR, "00-GROUP2-CEREBRAS-EXECUTIVE-BREAKDOWN.md"), 0o600)

    # 4. Licensing Menu & Town/Farm/City Reuse (04)
    lic_md = [
        "# Group 2 + Cerebras — 3-Option Licensing Menu, Attorney-Funding & Town/Farm/City Heat Reuse",
        "",
        "## Standard Non-Exclusive 3-Option Menu (With Real Deal Floors)",
        "- **Option A (Individual A-la-Carte Invention):** 1.5x campus rate (4.5% / 10.5% / 18.0% Tier C/M/P) or 3.5%/4.0%/4.5% hardware; **$250k/$500k/$1M** pilot fee; **50 MW minimum floor**.",
        "- **Option B (Pillar Bundle):** 1.25x Option C (3.75% / 8.75% / 15.0% Tier C/M/P); **$500k/$1M/$2M** pilot fee; **100 MW minimum floor**.",
        "- **Option C (Full Package):** 3.0% / 7.0% / 12.0% of 10-yr net buyer value (30% upfront / 70% running); **100 MW minimum floor**. Non-exclusive by default; optional exclusivity add-on +25% to +50%.",
        "",
        "## Pre-Counsel Attorney-Funding Options (Include in Term Sheet)",
    ]
    for opt in ATTORNEY_FUNDING_OPTIONS:
        lic_md.append("- **%s (%s):** %s" % (opt["option"], opt["range"], opt["mechanism"]))
    lic_md.extend([
        "",
        "## Town / Farm / City Heat-Reuse (Distinct Tier C 15% / Tier M 30% / Tier P 50%)",
        "| Company | Mid MW | 10-Yr Heat+Water Reuse Value (C / M / P) | Homes Equiv. (C / M / P) | Greenhouse Acres (C / M / P) | Incremental Option C Royalty 10-Yr (C / M / P) |",
        "|---|---:|---|---|---|---|",
    ])
    for lic in res_lic["companies"]:
        rc, rm, rp = lic["reuse"]["worst"], lic["reuse"]["mid"], lic["reuse"]["best"]
        lic_md.append("| %s | %.0f | %s / %s / %s | %.0f / %.0f / %.0f | %.0f / %.0f / %.0f | %s / %s / %s |" % (
            lic["short"], lic["mw_mid"],
            fm(rc["reuse_value_10yr_usd"]), fm(rm["reuse_value_10yr_usd"]), fm(rp["reuse_value_10yr_usd"]),
            rc["homes_equiv"], rm["homes_equiv"], rp["homes_equiv"],
            rc["greenhouse_acres_equiv"], rm["greenhouse_acres_equiv"], rp["greenhouse_acres_equiv"],
            fm(rc["incremental_royalty_10yr_usd"]), fm(rm["incremental_royalty_10yr_usd"]), fm(rp["incremental_royalty_10yr_usd"]),
        ))
    with open(os.path.join(OUT_DIR, "04-GROUP2-LICENSING-MENU-AND-TOWN-FARM-CITY-REUSE.md"), "w") as f:
        f.write("\n".join(lic_md))
    os.chmod(os.path.join(OUT_DIR, "04-GROUP2-LICENSING-MENU-AND-TOWN-FARM-CITY-REUSE.md"), 0o600)

    # 5. Multi-Use Scopes (05)
    mu_md = [
        "# Group 2 + Cerebras — 5 Multi-Use Scopes Breakdown",
        "",
        "Covers all 5 multi-use scopes mapped strictly to already-filed civilian provisionals: **Farms**, **Shelters**, **Underground Infrastructure for Existing Cities**, **New Land-Based City-Scale Builds**, and **Marine City-Scale Builds**.",
        "",
    ]
    for s in MULTIUSE_SCOPES:
        mu_md.append("## %s" % s["name"])
        for app, num, desc in s["families"]:
            mu_md.append("- **%s (%s):** %s" % (app, num, desc))
        mu_md.append("- **Key Benefits:** %s" % "; ".join(s["benefits"]))
        mu_md.append("")
    mu_md.extend([
        "## Combined 10-Yr Campus + Farm Reuse Value & Option C Royalty (Tier C / M / P)",
        "| Company | Mid MW | Combined Campus + Farm 10-Yr (C / M / P) | Effective Option C + Farm Royalty 10-Yr (C / M / P) |",
        "|---|---:|---|---|",
    ])
    for mc in res_mu["companies"]:
        tc, tm, tp = mc["tiers"]["worst"], mc["tiers"]["mid"], mc["tiers"]["best"]
        mu_md.append("| %s | %.0f | %s / %s / %s | %s / %s / %s |" % (
            mc["short"], mc["mw_mid"],
            fm(tc["combined_campus_plus_farm_10yr_usd"]), fm(tm["combined_campus_plus_farm_10yr_usd"]), fm(tp["combined_campus_plus_farm_10yr_usd"]),
            fm(tc["C_plus_farm_10yr"]), fm(tm["C_plus_farm_10yr"]), fm(tp["C_plus_farm_10yr"]),
        ))
    with open(os.path.join(OUT_DIR, "05-GROUP2-MULTIUSE-SCOPES-BREAKDOWN.md"), "w") as f:
        f.write("\n".join(mu_md))
    os.chmod(os.path.join(OUT_DIR, "05-GROUP2-MULTIUSE-SCOPES-BREAKDOWN.md"), 0o600)

# ================= AUTOMATED TEST & SAFETY AUDIT SUITE =================
def run_audit(res_full, res_lic, res_mu):
    tests = []
    def ck(name, cond, detail=""):
        tests.append({"name": name, "passed": bool(cond), "detail": detail})

    # 1. Company coverage & Cerebras both sides
    ck("seven_companies_modeled", len(res_full["companies"]) == 7)
    ids = [c["id"] for c in res_full["companies"]]
    ck("all_target_ids_present", ids == ["applied_digital", "cloverleaf", "dc_blox", "patmos", "digi_power_x", "lm_core", "cerebras"])
    ck("cerebras_has_side_a_and_b", "cerebras_side_a" in res_full and res_full["companies"][-1]["option_2gw_sensitivity"] is not None)
    ck("cerebras_side_a_internal_use_clause", "deployed internally" in res_full["cerebras_side_a"]["pricing_rule"])

    # 2. Group 1 per-100MW parity check
    g1_path = "/workspace/legal/outreach/group1-dataplex/04-GROUP1-FULL-PORTFOLIO-RESULTS.json"
    if os.path.exists(g1_path):
        g1 = json.load(open(g1_path))
        for t in TIERS:
            g1_v = g1["per_100mw_ref"][t]["total_10yr_usd"]
            g2_v = res_full["per_100mw_ref"][t]["total_10yr_usd"]
            ck("group1_100mw_parity_" + t, abs(g1_v - g2_v) < 1e-2, "g1=%.2f g2=%.2f" % (g1_v, g2_v))

    # 3. Tier monotonicity & distinct heat-reuse shares (15% / 30% / 50%)
    ck("distinct_heat_export_shares", HEAT_EXPORT_SHARE == {"worst": 0.15, "mid": 0.30, "best": 0.50})
    for c in res_full["companies"]:
        vw = c["cases"]["worst"]["campus_mid"]["total_10yr_usd"]
        vm = c["cases"]["mid"]["campus_mid"]["total_10yr_usd"]
        vb = c["cases"]["best"]["campus_mid"]["total_10yr_usd"]
        ck("tier_monotonic_" + c["id"], 0 < vw < vm < vb)

    # 4. Deal floors bind properly for sub-100MW campuses (DC BLOX 15, Digi Power X 40, Patmos 50)
    lic_by_id = {x["id"]: x for x in res_lic["companies"]}
    for sub_id in ["dc_blox", "digi_power_x", "patmos"]:
        ck("floor_binds_100mw_" + sub_id, lic_by_id[sub_id]["menu"]["mid"]["C"]["floor_binds"] is True)
    for big_id in ["applied_digital", "cloverleaf", "lm_core", "cerebras"]:
        ck("above_floor_100mw_" + big_id, lic_by_id[big_id]["menu"]["mid"]["C"]["floor_binds"] is False)

    # 5. All 5 multi-use scopes & 3 attorney-funding options
    ck("five_multiuse_scopes", [s["id"] for s in res_mu["scopes"]] == ["farms", "shelters", "underground_existing", "new_land_city", "marine_city"])
    ck("three_attorney_funding_options", len(ATTORNEY_FUNDING_OPTIONS) == 3)

    # 6. Hard safety exclusions across ALL output files
    out_files = [
        "00-GROUP2-CEREBRAS-EXECUTIVE-BREAKDOWN.md",
        "01-GROUP2-NDA-SAFE-EMAILS.md",
        "02-GROUP2-NDA-SAFE-TEASERS.md",
        "03-GROUP2-STEP4-FULL-PORTFOLIO-RESULTS.json",
        "04-GROUP2-LICENSING-COMMUNITY-RESULTS.json",
        "04-GROUP2-LICENSING-MENU-AND-TOWN-FARM-CITY-REUSE.md",
        "05-GROUP2-MULTIUSE-SCOPES-RESULTS.json",
        "05-GROUP2-MULTIUSE-SCOPES-BREAKDOWN.md",
    ]
    for fn in out_files:
        txt = open(os.path.join(OUT_DIR, fn)).read
        ck("zero_syldrun_" + fn, not re.search(r"syldrun", txt, re.I))
    for fn in ["01-GROUP2-NDA-SAFE-EMAILS.md", "02-GROUP2-NDA-SAFE-TEASERS.md"]:
        txt = open(os.path.join(OUT_DIR, fn)).read
        ck("nda_no_serials_" + fn, not re.search(r"64/\d{3},\d{3}", txt))
        ck("nda_no_royalty_" + fn, not re.search(r"royalt", txt, re.I))
        ck("nda_no_nuclear_" + fn, not re.search(r"nuclear", txt, re.I))
        ck("nda_no_defense_" + fn, not re.search(r"\bdefense\b", txt, re.I))

    # 7. Exact hex packing math
    ck("hex_packing_exact", abs(BESS_FOOTPRINT_CUT - 0.133974596) < 1e-5)

    passed = sum(1 for t in tests if t["passed"])
    return {"passed": passed, "total": len(tests), "all_passed": passed == len(tests), "tests": tests}

if __name__ == "__main__":
    res_full, res_lic, res_mu = build_all
    for fname, obj in [
        ("03-GROUP2-STEP4-FULL-PORTFOLIO-RESULTS.json", res_full),
        ("04-GROUP2-LICENSING-COMMUNITY-RESULTS.json", res_lic),
        ("05-GROUP2-MULTIUSE-SCOPES-RESULTS.json", res_mu),
    ]:
        fp = os.path.join(OUT_DIR, fname)
        with open(fp, "w") as f:
            json.dump(obj, f, indent=2)
        os.chmod(fp, 0o600)

    write_markdowns(res_full, res_lic, res_mu)
    audit = run_audit(res_full, res_lic, res_mu)
    audit_fp = os.path.join(OUT_DIR, "06-GROUP2-AUDIT.json")
    with open(audit_fp, "w") as f:
        json.dump(audit, f, indent=2)
    os.chmod(audit_fp, 0o600)

    print("AUDIT: %d/%d PASSED (all_passed=%s)" % (audit["passed"], audit["total"], audit["all_passed"]))
    for t in audit["tests"]:
        if not t["passed"]:
            print("  FAIL:", t)
    print("\n=== HEADLINE SUMMARY ===")
    for c, lic in zip(res_full["companies"], res_lic["companies"]):
        vc = c["cases"]["worst"]["campus_mid"]["total_10yr_usd"]
        vm = c["cases"]["mid"]["campus_mid"]["total_10yr_usd"]
        vp = c["cases"]["best"]["campus_mid"]["total_10yr_usd"]
        rc = lic["menu"]["worst"]["C"]["effective_total_10yr"]
        rm = lic["menu"]["mid"]["C"]["effective_total_10yr"]
        rp = lic["menu"]["best"]["C"]["effective_total_10yr"]
        print("%-20s | %4.0f MW | 10yr Val: %7s / %7s / %7s | Opt C Eff Roy: %6s / %6s / %6s | Floor=%s" % (
            c["short"], c["mw_mid"], fm(vc), fm(vm), fm(vp), fm(rc), fm(rm), fm(rp), lic["menu"]["mid"]["C"]["floor_binds"]
        ))
    print("\n=== CEREBRAS SIDE A REF (500 sys/yr @ $2M ref ASP) ===")
    for t in TIERS:
        sa = res_full["cerebras_side_a"]["tiers"][t]
        print("  %s | Chip 10yr: %s | Sys/Cool 10yr: %s | Upfront: %s | MinFloor: %s/yr" % (
            TIER_SHORT[t], fm(sa["ref_semi_10yr_total_usd"]), fm(sa["ref_hw_10yr_total_usd"]),
            fm(sa["upfront_fee_usd"]), fm(sa["annual_min_floor_usd"])
        ))
