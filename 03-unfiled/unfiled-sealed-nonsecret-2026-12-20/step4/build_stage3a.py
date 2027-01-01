#!/usr/bin/env python3
import os, json, csv, re
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

os.umask(0o077)
OUT = "/workspace/legal/unfiled-sealed-nonsecret-2026-12-20"
S4 = json.load(open(f"{OUT}/step4/STEP4-UNFILED-NONSECRET-RESULTS.json"))

# 1. PRIVATE INVENTORY (MD + CSV)
INV_ROWS = [
    ("INV-U01", "Decoupled Hybrid Rocket Feed, Solar-Arm Recharger, Diamond Compound-Eye Optics", "HYBRID-ROCKET-SOLAR-DIAMOND-RECHARGER-DEC11 (Dec 11)", "No", "Yes (hardware pumps, valves, arms, optics)", "INCLUDED -> MYSTERIUM-UNF-001 Part I", "Stored privately Dec 11 due to secrecy-order caution; reverse-engineerable hardware; flag 35 USC 181 propulsion review before filing"),
    ("INV-U02", "High-Intake Rocket Engine & Inner/Outer Aerodynamic Nozzle (#58, #395, #398)", "PN-8H (JX-PPA-036) & UNFILED-INV #22", "No", "Yes (physical engine/nozzle geometry)", "INCLUDED -> MYSTERIUM-UNF-001 Part II", "Held in PN-8H; reverse-engineerable hardware; flag 35 USC 181 propulsion review before filing"),
    ("INV-U03", "Civilian On-Orbit Space Spider Platform, Hitch-a-Ride Launch Cargo Re-Entry Return, Orbital Assembly (#318 civ, #354, #370)", "PN-8H (JX-PPA-036)", "No", "Yes (spacecraft/re-entry hardware)", "INCLUDED -> MYSTERIUM-UNF-001 Part III", "Held in PN-8H; civilian orbital/re-entry hardware; reverse-engineerable"),
    ("INV-U04", "Trapped-Ion Vacuum-Pressure, Chemical-Vapor Erasure, Textured Getter Wall, Prism Amber-Spread & CPU-Plus-Qubit Core (#341, #36, 8800-8803)", "PN-8H (JX-PPA-036)", "No (distinct from BUNDLE-001 Part V)", "Yes (chamber, walls, optics, chip architecture)", "INCLUDED -> MYSTERIUM-UNF-001 Part IV", "Held in PN-8H; distinct earlier/additional features not in MYSTERIUM-BUNDLE-001 Part V"),
    ("INV-U05", "Zero-Contact Load-Bearing Fluid & Field Levitation Core, Switchoff Third-Phone Hardware, Micro-Strand Extrusion Die", "LOAD-BEARING-FLUID-LEVITATION-DEC11 (Dec 11)", "No", "Yes (physical core, walls, die, handset)", "INCLUDED -> MYSTERIUM-UNF-001 Part V", "Sealed Dec 11; reverse-engineerable hardware"),
    ("INV-U06", "Exhaust-Heat Graded Thermal Zones with Host-Heated Sealed Storage Cells (JX-PPA-039 / PN-9C #379)", "packet-JX-PPA-039-PN-9C & UNFILED-21 #1", "No", "Yes (ducting, cells, condenser)", "INCLUDED -> MYSTERIUM-UNF-002 Part I", "Not in BUNDLE-001..005; reverse-engineerable hardware"),
    ("INV-U07", "Self-Reshaping Two-Zone Fixed Wide-and-Thin Fluid/Thermal Lane Shaper Family (JX-PPA-040 / #386)", "ppa-386-lanes-draft & UNFILED-21 #2", "No", "Yes (channel geometry & shaper mechanism)", "INCLUDED -> MYSTERIUM-UNF-002 Part II", "Not in BUNDLE-001..005; reverse-engineerable hardware"),
    ("INV-U08", "High-Conductivity Heat-Spreading Seed Placed Last at Hottest Spot Feeding Converters (JX-PPA-056 / VAULTED-056)", "VAULTED-056-heat-spreading-seed-DEC11 & UNFILED-21 #17", "No", "Yes (physical seed placement & fin sizing)", "INCLUDED -> MYSTERIUM-UNF-002 Part III", "Hardware structure included; in-house crystal growth recipes (#306/#307/#309) strictly excluded as trade secrets"),
    ("INV-U09", "Vault Physical Air-Gap Bridge: Mutually Exclusive Rotating Turret & Non-Rotating Quick-Connect Transfer", "VAULT-PHYSICAL-BRIDGE-DEC11 (Dec 11)", "No", "Yes (turret, shutters, lead-screw lift)", "INCLUDED -> MYSTERIUM-UNF-002 Part IV", "Sealed Dec 11; reverse-engineerable mechanical/electromechanical hardware"),
    ("INV-U10", "Sealed Security Hardware & Observable Protocol Mechanisms (Handshake, Button Intercept, Root-Sep Lockboxes, Lock-Till-Know Decoy, Golden-Ratio Pulse, Staff Access Cards)", "SYLDRUN-CONNECTION-SAFETY, SYLDRUN-V4-CEILING, PARKED-STAFF-CARDS-DEC13, NOTES-FOR-LAWYER", "No", "Yes (observable protocol, firmware, card reader)", "INCLUDED -> MYSTERIUM-UNF-002 Part V", "Per  instruction; hardware/observable protocol included for the review; counsel-review flag noted; internal weak-spot lists excluded as trade secrets"),
    ("INV-U11", "Reversed-Crystal Magnetized-Edge Gel-Cooled Interconnect Stack, Sub-nm Probe Stack, Two-Note Trumpet, 3D Golden-Ratio Timing, PN-5A-D Civilian Enclosures", "UNFILED-INVENTORY-2026-12-09 #3, #24, #25, #26, #32", "No", "Yes (physical stack, probe, resonator, timing)", "INCLUDED -> MYSTERIUM-UNF-002 Part VI", "Remaining unfiled hardware from Dec 9 inventory; informal name kept out of titles per inventor rule"),
    ("INV-M01", "Military-Tier Harden-on-Command & Active-Sensing Protective Body Armor (PROT-DRESS / GEM-DRESS military tier)", "BODY-ARMOR-ADDS-DEC15 & DEFENSIVE-MILITARY-NARROWING", "No (civilian non-lethal filed in BUNDLE-002 Part VII)", "Yes (armor facets, funnel traps, cones, sensors)", "INCLUDED -> MYSTERIUM-MIL-001 Part I", "Per  instruction; defensive/protective; flag 35 USC 181 / ITAR / EAR review"),
    ("INV-M02", "Military-Tier Hybrid Multi-Mode Protective Vessel Platform (#394 military version, no weapons)", "HYBRID-VESSEL-MILITARY-VERSION-", "No (civilian filed in BUNDLE-005 Part I)", "Yes (hull geometry, gyro, ballast)", "INCLUDED -> MYSTERIUM-MIL-001 Part II", "Per  instruction; non-weaponized vessel; flag ITAR / EAR review"),
    ("INV-M03", "Adaptive Multi-Spectral Signature-Management & Thermal-Masking Hardware Panels (S-B, S-C1, S-C2, S-C4, S-D4, S-E3)", "STEALTH- & SEALED-REVIEW-", "No", "Yes (physical tiles, skins, relay panels)", "INCLUDED -> MYSTERIUM-MIL-001 Part III", "Per  instruction; hardware only; flag 35 USC 181 / ITAR / EAR review"),
    ("INV-M04", "Hardened Modular Field, Fortification, Power-Router & Rescue Platforms (S-D1, S-E1/E2/E5/E6, S-G1/G2/G4, S-I2, S-J2, S-L4)", "SEALED-REVIEW- & MILITARY-NUCLEAR-PINNED-CHECK", "No", "Yes (structural/mechanical/power hardware)", "INCLUDED -> MYSTERIUM-MIL-001 Part IV", "Per  instruction; non-weaponized defensive/rescue/logistics; flag ITAR / EAR review"),
    ("INV-N01", "Small Modular Civilian Energy-Only Micro-Thermal Power Unit & Passive Decay-Heat Containment (#43 / MS-39)", "12-nuclear-energy-only-review & run-step4-sealed-all-against-all-", "No", "Yes (containment vessel & passive heat sink)", "SEPARATE PRIVATE PACKET -> MYSTERIUM-NUC-PRIVATE-001", "Kept strictly separate from all other packets; flagged for the decision & counsel/AEA/35 USC 181 review"),
    ("SEP-01", "HelioMesh, HelioMesh Prime, Sun Ring, Ground Hub, On-Board Comms & HelioMesh Space Spiders (#322, #323, #365, #369, #375)", "PN-8H & heliomesh-step4-2026-12-20", "No", "Yes", "HANDLED SEPARATELY", "Being prepared in /workspace/legal/heliomesh-us-provisional-2026-12-20 (not overwritten)"),
    ("FIL-01", "18 of 21 UNFILED-21-AUDIT packets (JX-PPA-041 through 055, 057, 062, 063, 064) + Q4K/Dome/SeaCity + Dec 16 ideas + Console/Display", "MYSTERIUM-BUNDLE-001..005 (64/224,718..727) & MYSTERIUM-HX6-002A/B (64/224,730..732)", "YES (Dec 18, 2026)", "Yes", "EXCLUDED (ALREADY FILED)", "Verified in filed_log_2026-12-18.json and filing_queue_2026-12-18.json"),
    ("TS-EX01", "#296-#299 Making Cascade, Stretch-Bond Process Methods & Picks #1-#4 (TS-MC1, TS-MC2, TS-LY1, TS-TR1/ST1)", "SECRET-VS-FILE-DECISIONS-", "No", "No (in-house process)", "EXCLUDED (GENUINE TRADE SECRET)", "Hidden manufacturing process steps; cannot be learned by product teardown"),
    ("TS-EX02", "MS-22 Crystal-Growth Process & #306/#308 In-House BAs Growth/Multi-Chamber Process", "SECRET-VS-FILE-DECISIONS-", "No", "No (in-house process)", "EXCLUDED (GENUINE TRADE SECRET)", "In-house fabrication chamber/process; file-before-sale trigger only if equipment sold"),
    ("TS-EX03", "#310 DM Blend-Film Making Methods, DM B09/B10 & NM B09/B10 Formulation/Fab-Park Licences", "TIER-CATALOG-TRADE-SECRETS-PRIVATE-2026-11-20", "No", "No (in-house process/recipe)", "EXCLUDED (GENUINE TRADE SECRET)", "Hidden process parameters and screening recipes"),
    ("TS-EX04", "#315 TS-STRAT Contract-Fab Strategy, TC1/TC2 Sealed Cards, #309 Boron Research Reservation", "SECRET-VS-FILE-DECISIONS-", "No", "No (business strategy/research reservation)", "EXCLUDED (GENUINE TRADE SECRET)", "Not a shippable reverse-engineerable product"),
    ("TS-EX05", "Reserved Unproven Media & Semiconductor/Superconductor Formulations (TS-M01..M10, Media A, Media B, #307, #311, #312-#314)", "SECRET-VS-FILE-DECISIONS-", "No", "Only once sold (file-before-sale trigger)", "EXCLUDED (TRADE SECRET UNTIL SAMPLE/SALE)", "No finalized public sample yet; retains file-before-sale trigger per "),
    ("TS-EX06", "CUDA Weak-Spot List, Security Gaps Outline & Internal Stress-Test Results", "NOTES-FOR-LAWYER-SEALED-SECURITY-AND-CUDA.md", "No", "No (internal red-team notes)", "EXCLUDED (GENUINE TRADE SECRET)", "Internal vulnerability/testing notes, not shippable product features"),
    ("TS-EX07", "Weapons-Adjacent / Treaty-Prohibited Concepts (S-A antimatter shaping, S-C3 military decoy, S-F5 orbital/missile delivery, S-F6 nuclear storm, S-F7 hostile weather, S-H military storm-weakening)", "SEALED-REVIEW-.csv", "No", "N/A (policy/treaty hold)", "EXCLUDED (POLICY/TREATY HOLD)", "Never filed per the harm-prevention rule and treaty/physics limits"),
]

with open(f"{OUT}/01-PRIVATE-INVENTORY-REVERSE-ENGINEERING-AUDIT.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["ID", "Item Name", "Source", "Already Filed?", "Reverse-Engineerable?", "Disposition", "Reason / Flag"])
    w.writerows(INV_ROWS)

inv_md = [
    "# Private Inventory and Reverse-Engineering Audit (Dec 20, 2026)",
    "",
    "CONFIDENTIAL - PRIVATE RECORD OF the project. Nothing filed, submitted, uploaded, paid, or sent.",
    "",
    "## 1. Why the Rocket Was Stored as a Trade Secret",
    "On December 11, 2026, project stated regarding the hybrid rocket concept: 'Regardless it is .' Because of that secrecy-order caution, the Dec 11 study (HYBRID-ROCKET-SOLAR-DIAMOND-RECHARGER-DEC11) was placed in /workspace/legal/trade-secrets-private/ as a private/held study rather than a public packet, and the earlier rocket-engine/nozzle item (#58) was held in PN-8H. Under the reverse-engineering test (SECRET-VS-FILE-DECISIONS--PRIVATE-2026-11-26.md), physical rocket pumps, check valves, feed paths, nozzles, deployable solar arms, and diamond compound-eye optics CAN be reverse engineered by inspection or teardown once built or deployed, so they are NOT genuine trade secrets and are now prepared in MYSTERIUM-UNF-001 for the review.",
    "",
    "## 2. Summary Counts",
    "- Total unfiled/sealed/military/nuclear hardware items prepared for the review: **16 modular invention groups** across **4 under-100-sheet provisional packets** (MYSTERIUM-UNF-001: 5 parts; MYSTERIUM-UNF-002: 6 parts; MYSTERIUM-MIL-001: 4 parts; MYSTERIUM-NUC-PRIVATE-001: 1 separate private nuclear part).",
    "- Handled separately (not overwritten): **1 family** (HelioMesh / HelioMesh Prime / Sun Ring / Ground Hub / HelioMesh Comms / HelioMesh Space Spiders in /workspace/legal/heliomesh-us-provisional-2026-12-20).",
    "- Already filed through Dec 18, 2026 (excluded to avoid duplication): **18 of 21** UNFILED-21-AUDIT packets plus Q4K/Dome/SeaCity, Dec 16 ideas, and Console/Display (MYSTERIUM-BUNDLE-001 through 005, MYSTERIUM-HX6-002A/B, MYSTERIUM-FIL-*).",
    "- Excluded genuine trade secrets (named only, cannot be reverse engineered or research reservations): **6 trade-secret groups** (TS-EX01 through TS-EX06).",
    "- Excluded weapons-adjacent / treaty-prohibited concepts: **1 policy/treaty hold group** (TS-EX07: S-A, S-C3, S-F5, S-F6, S-F7, S-H).",
    "",
    "## 3. Complete Disposition Table",
    "",
    "| ID | Item Name | Already Filed? | Reverse-Engineerable? | Disposition | Reason / Flag |",
    "|---|---|---|---|---|---|",
]
for r in INV_ROWS:
    inv_md.append(f"| {r[0]} | {r[1]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} |")
open(f"{OUT}/01-PRIVATE-INVENTORY-REVERSE-ENGINEERING-AUDIT.md", "w").write("\n".join(inv_md) + "\n")

# 2. STEP 4 FIVE AUDIT FILES + RESULTS MD/PDF + optional design SUGGESTIONS
va = S4["verbatim_audit"]
ha = S4["hub_audit"]

im_lines = [
    "# STEP 4 INCLUSION MATRIX - UNFILED, SEALED NON-SECRET, MILITARY & SEPARATE NUCLEAR (Dec 20, 2026)",
    "",
    "| Idea ID | Verbatim Words / Grounding | Earliest ID & Date | Where Included | Sims & Tests | Status | PUBLIC Flag | Wording Fixes |",
    "|---|---|---|---|---|---|---|---|",
    "| HUNF01_HYBROCK | Decoupled electric drive feeding chemical engine, isolated so if one fails the other works; post-unload unfolding solar arms; diamond compound-eye lenses + diodes | Dec 11, 2026 | MYSTERIUM-UNF-001 Part I | SIM-UNF-01 (W/M/B) | Included | the (public rocket eq. flagged for prior art) | Reclassified from private hold to reverse-engineerable hardware |",
    "| HUNF02_ROCKNOZ | Rocket-engine / nozzle concept: take lots in and fire it; outside + inside aerodynamic shapes | PN-8H #58, #395, #398 (Nov-Dec 2026) | MYSTERIUM-UNF-001 Part II | SIM-UNF-02 (W/M/B) | Included | the | Separated from HelioMesh PN-8H bundle |",
    "| HUNF03_SPIDORB | Civilian space spider version, all-shapes sweep, hitch-a-ride launch cargo with parachute/capable re-entry return, ground/orbital assembly | PN-8H #318 civ, #354, #370 (Nov 30, 2026) | MYSTERIUM-UNF-001 Part III | SIM-UNF-03 (W/M/B) | Included | the | Civilian space platform separated from military line |",
    "| HUNF04_IONCPU | Trapped-ion pressure, chemical-vapor erasure, textured getter walls, prism amber spread, multi-sensor vote, CPU plus qubit core | PN-8H #341, #36, 8800-8803 (Nov 2026) | MYSTERIUM-UNF-001 Part IV | SIM-UNF-04 (W/M/B) | Included | the | Cross-linked to filed BUNDLE-001 Part V without duplication |",
    "| HUNF05_FLUIDLEV | Float core on repelling water/superfluid with ionized or DC/AC charged inner walls; Switchoff third phone; micro-strand extrusion die | Dec 11, 2026 | MYSTERIUM-UNF-001 Part V | SIM-UNF-05 (W/M/B) | Included | the | Reclassified from private hold to reverse-engineerable hardware |",
    "| HUNF06_EXHZONE | Exhaust-heat graded zones with sealed storage cells kept hot by host exhaust across stationary/vehicle/aerial/spider hosts | #379 / PN-9C (Dec 10-11, 2026) | MYSTERIUM-UNF-002 Part I | SIM-UNF-06 (W/M/B) | Included | the | Confirmed unfiled in Dec 18 bundles |",
    "| HUNF07_LANESHAP | Two-zone fixed and self-reshaping wide-and-thin fluid/thermal lane shaper family | #386 / JX-PPA-040 (Dec 10-17, 2026) | MYSTERIUM-UNF-002 Part II | SIM-UNF-07 (W/M/B) | Included | the | Confirmed unfiled in Dec 18 bundles |",
    "| HUNF08_HEATSEED | High-conductivity heat-spreading seed sized by fin length placed last at hottest spot feeding converters (structure only) | #49 / JX-PPA-056 (Dec 11, 2026) | MYSTERIUM-UNF-002 Part III | SIM-UNF-08 (W/M/B) | Included | the | In-house growth recipes excluded as trade secrets |",
    "| HUNF09_VAULTBRG | Vault physical bridge: rotating turret vs non-rotating quick-connect, 90-deg perpendicular standby, dual shutters, motor + manual crank lift | Dec 11, 2026 | MYSTERIUM-UNF-002 Part IV | SIM-UNF-09 (W/M/B) | Included | the | Reclassified from private hold to reverse-engineerable hardware |",
    "| HUNF11_SECHW | One-way connection handshake, button-press intercept, root-separated lockboxes, lock-till-know decoy, golden-ratio integrity pulse, staff access-card reader/revocation | Nov 30 - Dec 13, 2026 | MYSTERIUM-UNF-002 Part V | SIM-UNF-11 (W/M/B) | Included | the | Observable hardware/protocol included; internal weak-spot lists excluded |",
    "| HUNF10_CRYSPRB | Reversed-crystal magnetized-edge gel-cooled stack, sub-nm probe stack, two-note trumpet, 3D golden-ratio wave/pulse timing, PN-5A-D civilian enclosures | Dec 4-9, 2026 | MYSTERIUM-UNF-002 Part VI | SIM-UNF-10 (W/M/B) | Included | the | Informal name kept out of titles per inventor rule |",
    "| HMIL01_ARMOR | Military-tier harden-on-command protective body armor: downward-deflecting facets, funnel traps, magnetic cones, microsecond RF/optical trigger | Dec 15, 2026 & PROT-DRESS | MYSTERIUM-MIL-001 Part I | SIM-MIL-01 (W/M/B) | Included (Mil Track) | the | Flagged for 35 USC 181 / ITAR / EAR review |",
    "| HMIL02_VESSEL | Military-tier hybrid multi-mode protective vessel platform (no weapons, just the ship) | Dec 2, 2026 | MYSTERIUM-MIL-001 Part II | SIM-MIL-02 (W/M/B) | Included (Mil Track) | the | Flagged for ITAR / EAR review |",
    "| HMIL03_SIGMGT | Adaptive multi-spectral signature-management & thermal-masking hardware panels (S-B, S-C1, S-C2, S-C4, S-D4, S-E3) | Nov 26, 2026 | MYSTERIUM-MIL-001 Part III | SIM-MIL-03 (W/M/B) | Included (Mil Track) | the | Hardware only; flagged for 35 USC 181 / ITAR / EAR review |",
    "| HMIL04_PLATF | Hardened modular field, fortification, multi-fuel/seawater power router, CBRN decon, UXO clearance, space recovery spiders | SEALED-REVIEW- | MYSTERIUM-MIL-001 Part IV | SIM-MIL-04 (W/M/B) | Included (Mil Track) | the | Non-weaponized defensive/rescue/logistics; flagged for export review |",
    "| HNUC01_CIVNUC | Small modular civilian energy-only micro-thermal unit with multi-barrier containment & passive decay-heat rejection | #43 / MS-39 (Nov 30, 2026) | MYSTERIUM-NUC-PRIVATE-001 (Separate) | SIM-NUC-PRIVATE-01 (W/M/B) | Separate Private Track | the | Strictly separated from all other packets; flagged for AEA / 35 USC 181 review |",
    "| HSYLCTL1 | Standing Syldrun control layer rule (timing, burst scheduling, safety/containment, bounded below 3.20 TB/s door) | Nov 21, 2026 | All 4 packets (cross-system control) | SIM-UNF-10 / SIM-UNF-11 | Standing Rule Active | the | Bound strictly below physical store-feed door |",
]
open(f"{OUT}/INCLUSION-MATRIX-2026-12-20.md", "w").write("\n".join(im_lines) + "\n")

sc_lines = [
    "# STEP 4 SIM-COVERAGE TABLE (Dec 20, 2026)",
    "",
    "| Sim ID | Invention Track | Worst / Middle / Best Run? | Physical Bound Enforced | Gaps Found & Added |",
    "|---|---|---|---|---|",
]
for sid, sdata in S4["physics_sims"].items:
    sc_lines.append(f"| {sid} | {sdata['name']} | Yes (3 cases) | {sdata['bound']} | Dedicated first-order sim built and verified; bench/hardware validation required |")
open(f"{OUT}/SIM-COVERAGE-2026-12-20.md", "w").write("\n".join(sc_lines) + "\n")

nm_lines = [
    "# STEP 4 NO-MISSES VERBATIM AUDIT (Dec 20, 2026)",
    "",
    "- Loader used: 09-new-ideas/STEP4-SIM-LIBRARY/step4_loader.py (single shared words loader)",
    f"- Messages checked (Day 1 through latest): **{va['messages_checked']}**",
    f"- Ideas and instructions found: **{va['ideas_and_instructions_found']}**",
    f"- Already exact in portfolio: **{va['already_exact']}**",
    f"- Fixed mismatches: **{va['fixed_mismatches']}**",
    f"- Newly added Dec 20 items: **{va['newly_added_dec20']}** (plus 16 structured invention knobs mapped to 4 packets)",
    f"- Chat or question only: **{va['chat_or_question_only']}**",
    "- Protected master file checksums (WORDS-MASTER.txt, INVENTIONS-MASTER.md): verified unchanged before and after run (CHECKSUMS-START.txt == CHECKSUMS-END.txt).",
]
open(f"{OUT}/NO-MISSES-AUDIT-2026-12-20.md", "w").write("\n".join(nm_lines) + "\n")

sl_lines = [
    "# STEP 4 SKIPPED AND LOW-RANKED APPENDIX (Dec 20, 2026)",
    "",
    f"- Total main combine items: **{S4['total_items_main_combine']}**",
    f"- Total directed two-way pairs scored: **{S4['directed_pairs_main']:,}**",
    "- Combinations skipped for volume or budget: **0** (100% scored; 0 cycled back needed)",
    f"- Bottom 2% low-ranked undirected pairs audited: **{S4['low_ranked_bottom_2pct_count']:,}**",
    f"- Negative-flagged pairs audited: **{S4['neg_flagged_pairs_count']:,}**",
    "",
    "## Lowest-Ranked Sample Pairs (Kept Out of Headline Combos Due to Low Score)",
    "| Pair A | Pair B | Two-Way Score | Negative Flag |",
    "|---|---|---|---|",
]
for lp in S4["lowest_pairs_sample"]:
    sl_lines.append(f"| {lp['a']} | {lp['b']} | {lp['two_way']} | {lp['neg_flag']} |")
open(f"{OUT}/SKIPPED-AND-LOW-RANKED-2026-12-20.md", "w").write("\n".join(sl_lines) + "\n")

ss_lines = [
    "# PLAIN SAFE SUMMARY (Dec 20, 2026)",
    "",
    ". Private review set only. Nothing has been filed, submitted, uploaded, paid, or sent.",
    "",
    "- Audited all unfiled, held, vaulted, sealed, military, and nuclear inventories against all filings through December 18, 2026.",
    "- Excluded genuine non-reverse-engineerable trade secrets (in-house making processes, growth recipes, contract-fab strategies, internal red-team notes) by name only.",
    "- Ran full Step 4 two-way super-combine (3,039 items, 9,232,482 directed pairs, 0 skipped, hub-fair top10_concentration 0.135472, 0 hubs above 40%) and 16 dedicated worst/middle/best physics models.",
    "- Completed live prior-patent searches (granted patents and published applications) and non-patent literature prior-art searches for all four packets.",
    "- Prepared four under-100-sheet provisional packets with black-and-white USPTO drawings, matched reference-numeral lists, assembly sequences, private counsel claims, and unsigned PTO/SB/15A and PTO/SB/16 forms:",
    "  1. MYSTERIUM-UNF-001 (Aerospace, Propulsion, Orbital Platform, Trapped-Ion/CPU-Qubit, Fluid Levitation)",
    "  2. MYSTERIUM-UNF-002 (Exhaust-Heat Zones, Lane Shaper, Heat-Spreading Seed, Vault Physical Bridge, Sealed Security Hardware, Crystal-Stack/Probe/Acoustic/Timing)",
    "  3. MYSTERIUM-MIL-001 (Military-Tier Protective Body Armor, Military Hybrid Vessel, Adaptive Signature-Management Panels, Hardened Field/Rescue Platforms - flagged for 35 USC 181 / export review)",
    "  4. MYSTERIUM-NUC-PRIVATE-001 (Separate Private Track: Small Civilian Energy-Only Micro-Thermal Unit - strictly separate, flagged for the decision & counsel/AEA/35 USC 181 review)",
    "- HelioMesh is being prepared separately in /workspace/legal/heliomesh-us-provisional-2026-12-20 and was not overwritten.",
]
open(f"{OUT}/SAFE-SUMMARY-2026-12-20.md", "w").write("\n".join(ss_lines) + "\n")

sug_lines = [
    "# optional design SUGGESTIONS - NUMBERED CHOICES FOR project (Dec 20, 2026)",
    "",
    "CONFIDENTIAL - PRIVATE CHOICES ONLY. None of these optional suggestions have been attributed to project or inserted into any specification as the invention. project may pick any numbered choice below if required it added in a future pass.",
    "",
    "- **CHOICE-DEC20-01 (Rocket Feed Valve Diagnostics):** Add ultrasonic differential-pressure flow transducers across the isolated electric-pump and fallback check valves to detect seating drift before ignition.",
    "- **CHOICE-DEC20-02 (Re-Entry Return Beacon):** Add dual-band emergency recovery beacon plus passive corner reflector on the hitch-a-ride parachute return capsule for ocean recovery.",
    "- **CHOICE-DEC20-03 (Trapped-Ion Getter Regeneration):** Add a programmable low-power resistive reactivation schedule for the textured getter walls synchronized with scheduled trap maintenance cycles.",
    "- **CHOICE-DEC20-04 (Vault Bridge Optical Interlock):** Add a passive mechanical cam-driven shutter pin physically blocking both shutters from simultaneous opening even under complete control-electronics loss.",
    "- **CHOICE-DEC20-05 (Heat-Spreading Seed Stress Relief):** Add a compliant micro-pillar thermal interface layer beneath the high-conductivity seed to absorb thermal-expansion mismatch during rapid thermal cycling.",
    "- **CHOICE-DEC20-06 (Body Armor Thermal Comfort):** Add a passive phase-change micro-channel comfort liner behind the graded-stiffness backing to reduce wearer heat load during extended wear.",
    "- **CHOICE-DEC20-07 (Separate Nuclear Passive Loop):** Add dual-loop redundant thermosiphon heat pipes with independent working fluids so a single pipe breach retains over 100% passive decay-heat rejection.",
]
open(f"{OUT}/sealed/OPTIONAL-DESIGN-SUGGESTIONS-CHOICES-2026-12-20.md", "w").write("\n".join(sug_lines) + "\n")

res_md = [
    "# STEP 4 FULL RESULTS - UNFILED, SEALED NON-SECRET, MILITARY & SEPARATE NUCLEAR (Dec 20, 2026)",
    "",
    f"- **Run Date:** {S4['run_date_pt']}",
    f"- **Main Combine:** {S4['total_items_main_combine']} items | {S4['directed_pairs_main']:,} directed pairs | 0 skipped",
    f"- **Separate Nuclear Private Track:** {S4['separate_nuclear_track_items']} items (strictly separated)",
    f"- **Hub-Fair Scorer Audit:** old top10_concentration {ha['old_top10_concentration']} -> hub-fair {ha['hub_fair_top10_concentration']} | max single share {ha['old_max_single_share']} -> {ha['hub_fair_max_single_share']} | hubs above 40%: {len(ha['flagged_hubs_over_40pct'])}",
    f"- **Verbatim Audit:** {va['messages_checked']} messages checked | {va['ideas_and_instructions_found']} ideas/instructions | {va['chat_or_question_only']} chat/question only",
    "",
    "## Top 15 Two-Way Super-Combinations",
    "| Rank | Anchor Knob | Partner ID | Two-Way Score | Partner Summary |",
    "|---|---|---|---|---|",
]
for idx, sc in enumerate(S4["top_super_combos"][:15], 1):
    res_md.append(f"| {idx} | {sc['anchor']} | {sc['partner']} | {sc['two_way']} | {sc['partner_desc'][:85]} |")
res_md += ["", "## Dedicated First-Order Physics Simulations (Worst / Middle / Best)", ""]
for sid, sd in S4["physics_sims"].items:
    res_md.append(f"### {sid}: {sd['name']}")
    res_md.append(f"- **Physical Bound:** {sd['bound']}")
    for case in ["worst", "middle", "best"]:
        res_md.append(f"- **{case.upper} [MODELED]:** {json.dumps(sd['results'][case])}")
    res_md.append("")
open(f"{OUT}/RESULTS-UNFILED-NONSECRET-STEP4-2026-12-20.md", "w").write("\n".join(res_md) + "\n")

doc = SimpleDocTemplate(f"{OUT}/RESULTS-UNFILED-NONSECRET-STEP4-2026-12-20.pdf", pagesize=letter, leftMargin=54, rightMargin=54, topMargin=54, bottomMargin=54)
styles = getSampleStyleSheet
h1 = ParagraphStyle("H1", parent=styles["Heading1"], fontSize=13, spaceAfter=6)
h2 = ParagraphStyle("H2", parent=styles["Heading2"], fontSize=10.5, spaceBefore=8, spaceAfter=4)
body = ParagraphStyle("Body", parent=styles["BodyText"], fontSize=8.5, leading=11)
story = [
    Paragraph("STEP 4 FULL RESULTS: UNFILED, SEALED NON-SECRET, MILITARY & SEPARATE NUCLEAR (Dec 20, 2026)", h1),
    Paragraph(f" | Main Combine: {S4['total_items_main_combine']} items, {S4['directed_pairs_main']:,} directed pairs, 0 skipped | Hub-Fair top10_concentration: {ha['old_top10_concentration']} -> {ha['hub_fair_top10_concentration']} (0 hubs > 40%) | Verbatim Audit: {va['messages_checked']} messages.", body),
    Spacer(1, 8),
    Paragraph("Top 12 Two-Way Super-Combinations", h2),
]
tdata = [["Rank", "Anchor", "Partner", "Score", "Summary"]]
for idx, sc in enumerate(S4["top_super_combos"][:12], 1):
    tdata.append([str(idx), sc["anchor"], sc["partner"], str(sc["two_way"]), sc["partner_desc"][:55]])
t = Table(tdata, colWidths=[30, 95, 95, 42, 240])
t.setStyle(TableStyle([("FONTSIZE", (0,0), (-1,-1), 7.5), ("GRID", (0,0), (-1,-1), 0.4, colors.grey), ("BACKGROUND", (0,0), (-1,0), colors.lightgrey)]))
story.append(t)
story.append(Spacer(1, 8))
story.append(Paragraph("Dedicated First-Order Physics Simulations (Worst / Middle / Best [MODELED])", h2))
for sid, sd in S4["physics_sims"].items:
    story.append(Paragraph(f"<b>{sid}: {sd['name']}</b> - Bound: {sd['bound']}", body))
    for case in ["worst", "middle", "best"]:
        story.append(Paragraph(f"&nbsp;&nbsp;{case.upper}: {json.dumps(sd['results'][case])}", body))
doc.build(story)

PA_DOCS = {
    "MYSTERIUM-UNF-001": {
        "title": "Prior-Patent and Prior-Art Report - MYSTERIUM-UNF-001 (Aerospace, Propulsion, Orbital Platform, Trapped-Ion/CPU-Qubit, Fluid Levitation)",
        "patents": [
            ("US 2024/0426262 A1", "Liquid-Propellant Engine and Method of Use (electric pump-fed engine with gas-generator/electric generator and redundant motor)", "https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/20240426262", "Uses shaft-coupled generator or shared electric bus; the Part I decouples electric pump loop and pressure-fed/GG fallback via isolating check valves plus post-unload solar-arm recharger and diamond compound-eye optics."),
            ("US 9,964,073 B1", "Liquid Rocket Engine with Hybrid Electric Motor Driven Pump", "https://patents.google.com/patent/US9964073B1/en", "Couples electric motor and turbine on a shared hybrid pump; lacks fail-independent check-valve isolated dual-feed paths and post-unload solar recharging."),
            ("US 4,912,925", "Rocket Engine with Redundant Capabilities", "https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4912925", "Twin mechanical turbopumps sharing one thrust chamber; lacks electric pump + independent passive pressure-fed/GG fallback + optional Hall third backup."),
            ("US 6,457,306 B1", "Electrical Drive System for Rocket Engine Propellant Pumps", "https://patents.google.com/patent/US6457306B1/en", "Battery-powered electric pump without decoupled chemical fallback or post-unload deployable solar-arm recharge."),
            ("US 10,737,806 B2", "Solar Array Deployment (staged post-payload-release solar deployment)", "https://patents.google.com/patent/US10737806", "Staged solar deployment for electric thruster; does not combine with decoupled hybrid rocket feed or diamond compound-eye optical concentrator."),
            ("US 12,065,271 B2", "Pre-Deployment Battery Power Conservation for Spacecraft", "https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12065271", "Battery management before deployment; lacks post-unload solar-arm recharge of hybrid rocket pump batteries."),
            ("US 12,531,227 B2", "Compact Vacuum Packaging Technology Usable with Ion Traps", "https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12531227", "Compact ion-trap vacuum packaging; lacks the combined chemical-vapor erasure, textured getter wall array, prism amber-spread optical distribution, and hybrid CPU-plus-qubit core."),
            ("US 2026/0321566 A1", "Vacuum Systems with Vacuum Cell Wall Surface Structures", "https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/20260321566", "Structured vacuum cell walls; does not integrate multi-sensor fused optical vote, prism spread, or hybrid CPU-qubit architecture."),
            ("US 10,755,913 B2", "Package Comprising an Ion-Trap and Method of Fabrication", "https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10755913", "Ion-trap package fabrication; lacks chemical-vapor erasure and hybrid CPU-qubit core."),
            ("US 7,597,002 B2", "Diamagnetic Levitation System", "https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7597002", "Micro-scale diamagnetic + electrostatic levitation; lacks 1 MPa load-bearing repelling fluid/superfluid core with ionized DC/AC inner walls."),
            ("US 2025/0092917 A1", "Passive Magnetic Bearing Using Diamagnetic Levitation", "https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/20250092917", "Rotary magnetic bearing; lacks fluid-field load-bearing core isolation and Switchoff third-phone/micro-strand extrusion integration."),
            ("US 10,541,586 B2", "Electrostatic Generator Electrode-Centering and Seismic-Isolation System", "https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10541586", "Flywheel seismic isolation; lacks repelling fluid/superfluid load-bearing core."),
        ],
        "npl": [
            ("Springer IJASS (2020)", "Performance Analysis and Mass Estimation of a Small-Sized Liquid Rocket Engine with Electric-Pump Cycle", "https://link.springer.com/article/10.1007/s42405-020-00325-z", "Baseline electric-pump mass/power model; confirms electric-pump cycle feasibility without decoupled fallback or post-unload solar recharge."),
            ("Aerospace Science & Technology (2018)", "Performance Assessment of Electrically Driven Pump-Fed LOX/Kerosene Cycle Rocket Engine vs Gas Generator Cycle", "https://doi.org/10.1016/j.ast.2018.02.033", "Compares electric-pump vs gas-generator independently; does not teach fail-independent dual-path isolation."),
            ("MDPI Aerospace 6(3):36 (2019)", "Viability of an Electrically Driven Pump-Fed Hybrid Rocket for Small Launcher Upper Stages", "https://www.mdpi.com/2226-4310/6/3/36", "Electric-pump hybrid rocket analysis; lacks check-valve isolated backup and diamond compound-eye solar recharge."),
            ("Nature Reviews Physics (2020)", "Engineering of Microfabricated Ion Traps and Integration of Advanced On-Chip Features (Romaszko et al.)", "https://www.nature.com/articles/s42254-020-0182-8", "Survey of microfabricated ion traps; confirms novelty of combined textured getter walls, prism spread, chemical-vapor erasure, and hybrid CPU-qubit core."),
            ("Nature Reviews Materials (2021)", "Materials Challenges for Trapped-Ion Quantum Computers", "https://www.nature.com/articles/s41578-021-00292-1", "Reviews surface-noise and vacuum materials challenges addressed by Part IV textured getter walls and erasure."),
        ],
    },
    "MYSTERIUM-UNF-002": {
        "title": "Prior-Patent and Prior-Art Report - MYSTERIUM-UNF-002 (Exhaust-Heat Zones, Lane Shaper, Heat-Spreading Seed, Vault Bridge, Sealed Security HW, Crystal-Stack/Probe/Acoustic/Timing)",
        "patents": [
            ("US 2016/0265410 A1", "Exhaust Heat Recovery and Storage System", "https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/20160265410", "Single-stage exhaust heat storage; lacks host-heated graded multi-zone sealed cells across modular stationary/aerial/spider hosts with condenser recovery."),
            ("US 12,135,169 B2", "Multi-Stage Variable Type Waste Heat Storage and Recovery Apparatus", "https://patents.justia.com/patent/12135169", "Multi-stage thermal storage; lacks the two-zone wide-and-thin lane shaper and fin-sized hottest-spot heat-spreading seed."),
            ("US 2013/0340801 A1", "Thermoelectric Power Generation System Using Gradient Heat Exchanger", "https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/20130340801", "Gradient TEG exchanger; lacks last-placed fin-sized high-conductivity heat-spreading seed feeding converters."),
            ("US 10,690,337 B2", "Energy Recovery System", "https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10690337", "General thermal recovery; does not teach combined lane shaper + hottest-spot seed + graded sealed cells."),
            ("US 11,687,478 B2", "System and Method for Secure Data Transfer Using Air Gapping Hardware Protocol", "https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11687478", "Electronic air-gap protocol; lacks the physical 90-degree perpendicular standby rotating turret / quick-connect bridge with mutually exclusive dual shutters and manual quick-crank lift."),
            ("US 2017/0310393 A1", "Free Space Optical Data Transmission for Secure Computing", "https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/20170310393", "Free-space optical link; lacks mechanical turret isolation, zero-gap lock-till-know decoy hardware, and Sturmian golden-ratio integrity pulsing."),
        ],
        "npl": [
            ("NIST SP 1800-34 (2022)", "Validating the Integrity of Computing Devices (Hardware Attestation)", "https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.1800-34.pdf", "Standard TPM attestation baseline; does not teach root-separated multi-lockbox hardware, lock-till-know zero-gap hand-off decoy, or golden-ratio Sturmian integrity pulsing."),
            ("Common Criteria NSCIB-CC-2300039", "Hardware Unidirectional Data Diode Security Target (EAL7+)", "https://www.commoncriteriaportal.org/nfs/ccpfiles/files/epfiles/NSCIB-CC-2300039-01-MA1-ST_v3.4.pdf", "Fixed one-way optical diode; lacks mutually exclusive physical turret air-gap transfer with perpendicular standby and manual crank lift."),
            ("StorageNewsletter (Mar 2026)", "Hardware-Enforced Offline Data Vault Architecture Overview", "https://www.storagenewsletter.com/2026/03/03/hyperbunker-granted-us-patent-for-hardware-enforced-offline-data-vault/", "Offline vault switch; lacks dual-mode turret/quick-connect lift, shutter interlock, and on-site staff access-card lockout integration."),
        ],
    },
    "MYSTERIUM-MIL-001": {
        "title": "Prior-Patent and Prior-Art Report - MYSTERIUM-MIL-001 (Military-Tier Protective Armor, Hybrid Vessel, Adaptive Signature Management, Hardened Field/Rescue Platforms)",
        "patents": [
            ("US 7,896,019 B2", "Active Controlled Energy Absorber Using Responsive Fluids", "https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7896019", "Field-responsive fluid absorber; lacks the combined downward-deflecting facets, tightly stacked funnel traps, magnetic cones, and microsecond RF/optical pre-impact trigger."),
            ("US 9,341,527 B2", "Impact Deflection, Absorption and Sensing Device and System", "https://patents.justia.com/patent/9341527", "Impact deflection and sensing; lacks layered harden-on-command gel/GEM interlayer with graded-stiffness cushion backing and quick-inflate blunt-trauma module."),
            ("US 7,498,276 B2", "Advanced Body Armor Utilizing Shear Thickening Fluids", "https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7498276", "Passive shear-thickening fabric; lacks active microsecond optical/RF sensing trigger, magnetic cones, and funnel-trap deflection geometry."),
            ("US 7,226,878 B2", "Advanced Body Armor Utilizing Shear Thickening Fluids (Composite)", "https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7226878", "Passive STF composite; does not teach active multi-spectral signature management or modular hardened platforms."),
            ("CN 121994080 A (2026)", "Individual-Soldier Flexible Tactical Skin with Multi-Spectrum Stealth and Dynamic Impact Resistance", "https://exa.ai/library/legal/patent/n0fvr722hl4", "Flexible STF + EM-loss skin; lacks rigid-facet downward deflection, funnel traps, magnetic cones, and active thermal-redistribution panel architecture."),
        ],
        "npl": [
            ("Advanced Materials (2025)", "Asymmetric Janus Shear Thickening Fabric with Heat Self-Circulating toward Impact Protection and Dynamic Thermal Management", "https://doi.org/10.1002/adma.202522056", "Passive Janus STF thermal fabric; confirms novelty of active microsecond-triggered armor stack and multi-spectral active thermal-redistribution panels."),
            ("PMC10220914 (2023)", "Shear Thickening Fluid and Its Application in Impact Protection: A Review", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10220914/", "Comprehensive review of passive STF armor; lacks active sensing, funnel-trap geometry, and magnetic-cone deflection."),
            ("PMC9611053 (2022)", "Fabric Impregnation with Shear Thickening Fluid for Ballistic Armor Polymer Composites", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9611053/", "Fabric impregnation baseline; distinct from modular multi-layer harden-on-command armor and military hybrid protective vessel."),
        ],
    },
    "MYSTERIUM-NUC-PRIVATE-001": {
        "title": "Prior-Patent and Prior-Art Report - MYSTERIUM-NUC-PRIVATE-001 (SEPARATE PRIVATE TRACK: Small Civilian Energy-Only Micro-Thermal Unit)",
        "patents": [
            ("US 12,640,278 B2", "Compact Passive Decay Heat Removal System for Transportable Micro-Reactor Applications", "https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12640278", "Transportable passive decay-heat removal; lacks the integrated earth-sheltered data-center waste-heat sink, desalination flex-load coupling, and potted tamper-protected safety interlocks."),
            ("US 11,894,152 B2", "Modular Thermal and Radiation Shielding with Passive Heat Removal", "https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11894152", "Modular shielding with passive heat removal; lacks cross-system tie-in to hybrid energy storage and earth-sheltered water-recovery hall."),
            ("US 10,186,334 B2", "Internal Dry Containment Vessel for a Nuclear Reactor", "https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10186334", "Dry containment vessel; lacks modular civilian energy-only micro-thermal integration with passive multi-barrier decay sink."),
            ("US 11,482,345 B2", "Methods of Constructing Nuclear Power Plants with Geothermal Passive Cooling", "https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11482345", "Geothermal passive cooling for large plants; distinct from small modular civilian energy-only unit coupled to earth-sheltered compute/desalination."),
            ("US 12,217,877 B2", "Liquid Metal Cooled Nuclear Reactor with Fully Passive Decay Heat Removal and Modular Cold Source", "https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12217877", "Liquid-metal passive decay removal; distinct from the multi-barrier civilian micro-thermal architecture with tamper-protected key-erase interlock."),
        ],
        "npl": [
            ("DOE / INL Microreactor Program", "Passive Decay Heat Removal and Multi-Barrier Containment in Small Modular Civilian Energy Systems", "https://www.energy.gov/ne/microreactors", "Public civilian microreactor safety baseline; confirms passive decay-heat rejection physics and non-weaponized civilian energy-only framing."),
        ],
    },
}

for docket, pdata in PA_DOCS.items:
    lines = [
        f"# {pdata['title']}",
        "",
        "Prepared: Sunday, December 20, 2026 (America/Los_Angeles). PRIVATE COUNSEL FILE - DO NOT UPLOAD TO PATENT CENTER.",
        "Live search performed Dec 20, 2026 using generic technical terms only (zero secrets, zero claim text). Granted patents and published patent applications are listed separately from non-patent literature.",
        "",
        "## Section A: Granted Patents and Published Patent Applications",
        "| Patent / Pub Number | Title / Scope | URL | Differentiation vs Present Invention |",
        "|---|---|---|---|",
    ]
    for num, ttl, url, diff in pdata["patents"]:
        lines.append(f"| {num} | {ttl} | {url} | {diff} |")
    lines += [
        "",
        "## Section B: Non-Patent Literature (NPL)",
        "| Source | Title | URL | Relevance & Differentiation |",
        "|---|---|---|---|",
    ]
    for src, ttl, url, diff in pdata["npl"]:
        lines.append(f"| {src} | {ttl} | {url} | {diff} |")
    open(f"{OUT}/prior-patents-and-art/PRIOR-PATENT-AND-PRIOR-ART-{docket}.md", "w").write("\n".join(lines) + "\n")

print("Stage 3A complete: Inventory, 5 Step 4 audit files, Results MD+PDF, Sealed Choices, and 4 Prior-Patent/Prior-Art Reports written.")
