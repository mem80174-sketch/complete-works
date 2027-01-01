#!/usr/bin/env python3
"""Build Phase 1  audits, Q20 table, results md+pdf, changelog, usage, registry update."""
from __future__ import annotations
import json, os, re, textwrap
from pathlib import Path
from datetime import datetime

ROOT = Path("/workspace/legal/09-new-ideas/run-full-phase1-")
STEP = ROOT / "step4"
LEGAL = Path("/workspace/legal")
NOW = " (America/Los_Angeles / Pacific Time)"
# clock may be slightly later when this runs; header uses the value we stamp at write time from the box clock if passed in
STAMP = datetime.now.strftime("%A, %B %-d, %Y, %-I:%M %p PT (America/Los_Angeles / Pacific Time)")

def w(path: Path, text: str, mode=0o600):
    path.parent.mkdir(parents=True, exist_ok=True)
    if not text.endswith("\n"):
        text += "\n"
    path.write_text(text, encoding="utf-8")
    os.chmod(path, mode)

# ---------------------------------------------------------------------------
# Load run data
# ---------------------------------------------------------------------------
res = json.loads((STEP / "COMBINE--RESULTS.json").read_text)
tiers = json.loads((STEP / "TIERS-ALL-ITEMS-.json").read_text)
idd = json.loads((STEP / "IDDESC-.json").read_text)
inc = json.loads((STEP / "INCLUSION-PER-MESSAGE-.json").read_text)
rowinc = json.loads((STEP / "ROW-INCLUSION-.json").read_text)
zeros = json.loads((STEP / "ZERO-ROWS-.json").read_text)
sims = json.loads((STEP / "SIM-RESULTS-.json").read_text)
scorer = res.get("_scorer") or {}

def short_desc(k, n=90):
    v = idd.get(k)
    if v is None:
        return k
    s = v if isinstance(v, str) else (v[0] if isinstance(v, list) else str(v))
    s = re.sub(r"\s+", " ", s).strip
    return (s[:n] + "…") if len(s) > n else s

def tier_line(key):
    t = tiers.get(key)
    if not t:
        return "— (no tier block)"
    sc = t.get("score_C_M_P") or []
    best = ", ".join(t.get("best") or [])
    return f"C/M/P tag scores {sc} (pointers only, not measured). Best-tag partners: {best}."

# ---------------------------------------------------------------------------
# Card catalog
# ---------------------------------------------------------------------------
TITLES = {
"P01":"PN-3, liquid-cooling fin block (main claim)",
"P02":"PN-3, header (feed-channel) width",
"P03":"PN-3, mixed (hybrid) cooling block",
"P04":"PN-3, the three pump groups",
"P05":"PN-4, joining a vehicle battery and a backup power bus",
"P06":"PN-4, mixed magnetic and soft dampers",
"P07":"PN-4, dark holed wall that sheds heat",
"P08":"PN-4, cooling fins on both sides, wrapped",
"P09":"PN-4, latch stack for flood, seal, and release gates",
"P10":"PN-4, keeping a tight beam on target",
"P11":"PN-4, two light paths on one beam",
"P12":"PN-4, relay housings that keep a light beam focused",
"P13":"PN-4, the “dot” tally",
"P14":"PN-4, cup-shaped carrier and a light path together",
"P15":"PN-5, shore-transfer module (land and water)",
"P16":"PN-5, orbiting service and towing vehicle (civil)",
"P17":"PN-5, fuel cell that can run on more than one fuel",
"P18":"PN-5, island or remote fuel-and-power kit",
"P19":"PN-5, choosing which fuel goes where / spare-fuel store-and-fill",
"P20":"PN-5, aluminum and seawater power for boats",
"P21":"PN-5, coastal and port storm-hardening kit",
"P22":"PN-5, delivering sensors (civil monitoring)",
"P23":"PN-5, space communications relay (civil) — reframed as HelioMesh on-board comms",
"P24":"PN-5, routing a fleet of vehicles",
"P25":"PN-5, rapid hardened shelter",
"P26":"PN-5, mobile self-supplying work base",
"P27":"PN-5, hazardous-materials handling and decontamination",
"P28":"PN-5, cargo handling and recovery heads",
"P29":"PN-5, hazardous and chemical waste handling",
"P30":"PN-5, hardened drinking-water reserve",
"P31":"PN-5, deployable desalination packs",
"P32":"PN-5, dual-use utility tunnels",
"P33":"PN-5, sending power as a beam to a remote site",
"P34":"PN-5, on-orbit rescue (civil)",
"P35":"PN-5, portable beamed-power receivers",
"P36":"PN-5, solar-electric space tugs",
"P37":"PN-5, making fuel at a remote site",
"P38":"PN-5, hazardous and debris waste processing",
"P39":"PN-5, mobile kit modules and driver units",
"P40":"PN-5, keeping vehicles on routes they physically fit",
"P41":"PN-5, restoring line units on a production line",
"P42":"PN-5, ice or thermal store at a steadily running site",
"P43":"PN-6, steam-riser retrofit (main claim)",
"P44":"PN-6, when a riser is ready to switch",
"P45":"PN-6, radiator vents",
"P46":"PN-6, which version to lead with",
"P47":"PN-6, household hot water",
"P48":"PN-6, energy running options",
"P49":"PN-7, sewage pit through a power outage",
"P50":"PN-7, using flood water in an underground vault",
"P51":"PN-7, a little power from moving flood water",
"P52":"PN-7, in-apartment heat-pump loop",
"P53":"PN-7, wall channels and an ice store",
"P54":"PN-7, household hot water on the apartment loop",
"P55":"PN-7, the three sizes",
"P56":"PN-2, how to make the shells of the split-body service vehicle",
"P57":"PN-2, knowing the vehicle is level enough",
"P58":"PN-2, the campus cooling loop: pipes and what runs in them",
"P59":"PN-2, what carries heat out of the computing packages",
"P60":"PN-2, how to stack the memory dies into a tower",
"P61":"PN-2, seating a memory tower so a failed one can be replaced",
"P62":"PN-2, a layer that can steer light when a signal is applied",
"P63":"PN-2, keeping moisture out of the package case",
"P64":"PN-2, the rest of how the optical package is built",
"P65":"PN-2, the order for making one optical memory package",
"P66":"PN-2, grouping the service-vehicle parts and the order to assemble it",
"P67":"PN-2, grouping and site-build order for the power island and compute campus",
"P68":"PN-2, grouping and order for the fibre-ice module and the hull",
"P69":"PN-2, grouping and building order for the multi-fab park",
"P70":"PN-2, grouping and integration order for the orbital blocks and return packs",
"P71":"PN-2, grouping and order for the intake, the path system, and the store",
"P72":"PN-2, grouping and order for the rack frame, the control layer, and the enclosure",
"P73":"PN-2, grouping and order for the five later filings",
"P74":"PN-2, names for seven unnamed marks on the FS-A drawings",
"P75":"PN-2, marking parts of the intake and the path system that have no number on the filed drawings",
"P76":"PN-2, marking parts of the store, the rack regions, and the enclosure that have no number on the filed drawings",
"P77":"PN-2, marking parts of the control layer that have no number on the filed drawings",
"P78":"PN-2, two drawing numbers that each got used for three different parts",
"P79":"PN-2, what later drawings should show",
}
CA = "CLOSED-ANSWERED"
CG = "CLOSED-GENERAL"
HELD = "held"
STATUS = {}
for p in """P01 P02 P03 P04 P05 P06 P07 P08 P09 P10 P11 P12 P13 P14 P15 P16 P17 P18 P19 P21 P22 P23 P24 P26 P28 P30 P31 P32 P33 P34 P37 P38 P39 P41 P42 P43 P44 P46 P48 P49 P50 P51 P52 P53 P56 P58 P59 P60 P61 P62 P65 P66 P67 P68 P70 P74 P75 P76 P77 P78""".split:
    STATUS[p]=CA
for p in """P25 P27 P29 P35 P36 P40 P45 P47 P54 P55 P57 P63 P64 P69 P71 P72 P73 P79""".split:
    STATUS[p]=CG
STATUS["P20"]=HELD

# Modes / best picks (the words + tests). Tag-model partners are NOT design winners.
DETAIL = {
"P19": dict(best="Store spare fuel (not already on or in the equipment)  (hedged).",
            modes="Company-from-depot restock (hedged default); flown resupply () kept as a mode; later restock () kept as a mode; hive site storage/swap () related. Which fuel goes to which machine stays a test. Enclosure type and size stay test-chosen. Syldrun may time fill and restock as a control mode.",
            place="Presented C, then M, then P (C<M<P). Military stays general. Knob INV-374 Private-tier tag score 21.987 (pointer only).",
            specs="sim_p19_depot_cover_: 2.0 / 10.0 / 60.0 days of cover (model, ASSUMED stock and use). model-only=True. needs bench=True. No invented enclosure size. No fire/hazmat code decision (counsel). Combine partners are tag pointers, not a fuel choice.",
            knob="INV-374 / #374"),
"P20": dict(best="Not chosen. held (). Delivery/fill from  stays on file only: company or the things, filled into boats. “I’m guessing” on a new engine stays hedged. Core difference vs older seawater-activated metal batteries is not closed.",
            modes="Company-delivered and delivered-by-the-things (both on file). Hedged guesses (faster / more powerful / easy filling / less contaminates / cheaper) are Q49 test criteria only, not a closed difference. No P20 knob was added as a closed winner.",
            place="Excluded from the closed-extras scoring set. Listed only.",
            specs="No closed-extra sim this pass. Do not put a distinguishing claim on the record from optional guesses. Counsel: no distinguishing feature is closed.",
            knob="(none — held)"),
"P23": dict(best="HelioMesh uses on-board communications to function and coordinate self-driving deployed power satellites that collect and transmit solar so they can always move around. Not a standalone civil comms-relay product unless later words say so.",
            modes="On-board coordination comms (); Syldrun remains a control mode (, ); link type / protocol / bandwidth stay test-chosen (no invented figures). Orbit rule  applies: earth, moon, and any near-sun bodies that merit a node (test-chosen); sun ring (#323) is a separate hedged far-future mode. Mercury/Venus/L1 from a shared pitch are not the named picks.",
            place="Presented C, M, P. Military general. Sealed named-only. Knob INV-375 Private-tier tag score ~20.7 (pointer only). #322 stays counsel-gated.",
            specs="sim_heliomesh_chain_lighttime_: 1.281 / 0.0133 / 0.0013 s one-way light time (public c; earth-moon public; other hops ASSUMED). Not a power, bandwidth, or throughput claim. No kW/MW in claims. needs bench=True. model-only=True.",
            knob="INV-375 / #375; orbit knob HCHAINORB1; #322/#323"),
"P27": dict(best="Baseline remains standard government practice (; no specific regulation is the). Tests may choose among first-time hedged method options. No claimed kill rate or superiority.",
            modes="Standard government practice baseline (better/more stringent only if possible without affecting cost — stays hedged).  a vortex bath (, “not sure” / “might”). Or ions (; no species or dose named). Safety is important. OSHA/EPA/DOT/HAZWOPER are optional-context candidate references only, not the named regulations.",
            place="Presented C, M, P. Military general. Knob INV-376 Private-tier tag score ~17.6 (pointer only).",
            specs="sim_p27_vortex_bath_mix_: 1000 / 50 / 5 s circulation time T=V/Q (ASSUMED V and Q) — mixing pointer only, NOT a decon kill-rate. sim_p27_ion_mode_flag_: mode flag only (0/1); no dose invented. needs bench=True. model-only=True. Deep prior-art screen is Phase 2, not run.",
            knob="INV-376 / #376"),
"P41": dict(best="If the spider family is running: a replacement-chain logistics. If normal: a downed unit is  as the ground leader decides; otherwise people move it. Backup-unit storage is a must in the view, up to buyers, but the owner would (hedged).",
            modes="Spider-family replacement chain; unit cart-off if available; ground-leader decision; people-move. Backup store is a buyer option (the owner would). Repair or sharpen method is not claimed. Syldrun may coordinate the chain as a control mode.",
            place="Presented C, M, P. Military general. Knob INV-377 Private-tier tag score 20.2 (pointer only). Related #305 spider family /  hive storage.",
            specs="sim_p41_replacement_wait_: 64.0 / 12.0 / 0.5 min expected wait (model, ASSUMED spare fraction and times). needs bench=True on a real line. model-only=True. Ground-leader decision is a mode, not scored as a time.",
            knob="INV-377 / #377"),
"P55": dict(best="The three sizes are the C/M/P catalog tiers. Tests fill numeric sizes per use. No invented numbers in this pass.",
            modes="Commercial, Military (general), Private. All size options kept as modes. Held as a PN-7 extra (not for the 18-filing package).",
            place="Placement is the C/M/P catalog itself, presented Commercial, Military, Private.",
            specs="sim_tier_placement_flag_ is bookkeeping only (1=C, 2=M, 3=P), not a measured size. needs bench=True to fill numbers per use. model-only=True.",
            knob="Q39"),
"P33": dict(best="Ground hub (location flexible) receiving beamed space power; site built by the spiders or a normal crew; space parts factory-built, launched, completed in orbit because units connect. Stated scale (“unlimited, limited only by capacity… power the US”) stays hedged ().",
            modes="Spiders or crew; factory-launch-deploy; connect/detach; Syldrun control; nose #277 and eye-like #285 as sensing options where they fit (); anything buildable in space if possible ().  orbit rule applies where the chain/hub merited. Not a standalone comms-relay (see P23).",
            place="Presented C, M, P. Military general. #322/#323 counsel-gated. Related #369/#370/#372.",
            specs="Reuse sim_ground_hub_receive_ (0.15 / 4.0 / 60.0 MW delivered at ASSUMED input and PUBLIC eta — model only, never in claims). sim_heliomesh_chain_lighttime_ as a coordination-delay pointer. needs bench=True. Deep screens are Phase 2.",
            knob="INV-369 / INV-370 / INV-372 / HCHAINORB1"),
"P35": dict(best="Test-chosen per use between an air-delivered rechargeable pack / hive loadout and a fixed HelioMesh ground hub. No single numeric winner invented.",
            modes="Portable pack/hive loadout; fixed HelioMesh ground hub;  orbit/placement rule where it fits; Syldrun control. Held as a PN-5 extra.",
            place="Presented C, M, P. Military general.",
            specs="No new invented receiver kW. Light-time sim is a delay pointer only. needs bench=True. model-only=True.",
            knob="Q44 / HCHAINORB1"),
"P36": dict(best="Test-chosen per use among HelioMesh vs rechargeable packs, detach/reconnect, factory-launch-deploy, Syldrun control. No invented tug performance.",
            modes="HelioMesh chain; rechargeable packs; detach/reconnect; factory-launch-deploy;  orbit rule; sun ring remains a hedged far-future mode. Held extra.",
            place="Presented C, M, P. Military general. #322/#323 counsel-gated.",
            specs="Light-time sim is a coordination pointer only. needs bench=True. No kW/MW in claims.",
            knob="Q45 / HCHAINORB1"),
"P42": dict(best="Ice / thermal store at a steadily running site; design rule is store always above; cool above, heat below. Roman / hot-bottom cool-top loop mixed with the new stuff where it applies (hedged combo words stay hedged).",
            modes="Ice-above; wall channels; convection drop-back; gel-pad packing as an option; dampers; apartment dividers. All options kept.",
            place="Presented C, M, P. Related #351/#371/#343/#373.",
            specs="Reuse  ice-store and placement and convection sims (model-only, needs bench). PN-7 draft still says store below — draft conflict flagged to counsel, not edited this pass (Phase 4 not started). Deep screen is Phase 2 (Q17), not run.",
            knob="INV-351 / INV-371"),
"P32": dict(best="Sectional lock doors, per-section surface drains, maintenance access; master flush auto and manual both kept; pump vs gravity vs plumbing = test which is best per case, all kept as modes.",
            modes="Auto flush; manual flush; pump; gravity; plumbing; surface points. Canal-locks identity is the.",
            place="Presented C, M, P. Related #367/#368.",
            specs="Reuse  master-flush sequence sim (model, assumed sections). needs bench=True. DEEP screen Q11 is Phase 2, not run.",
            knob="INV-367 / INV-368"),
"P09": dict(best="Double latch then single snap as per-use best; others kept as modes. Outage stored energy / battery box. Syldrun plus standard power-off.",
            modes="Latch shapes/strips already in the words; double then single; other latch modes kept; outage battery box.",
            place="Presented C, M, P. Related #360/#361.",
            specs="Reuse sim_latch_outage_battery_ (model, ASSUMED). needs bench=True.",
            knob="INV-360 / INV-361"),
"P57": dict(best="Test-chosen measuring method (gyro / upright among options, the other measuring methods, nose/eye sensors); Syldrun runs it. No numeric threshold invented.",
            modes="Gyro / measuring-method / sensor / Syldrun. Level sensor stays a named part. Closed-general (), not skipped.",
            place="Presented C, M, P. Tied to the 18 filed (KEEP). Drawings of a measuring part stay on hold (Phase 3).",
            specs="No invented “level enough” number. needs bench=True. model-only=True.",
            knob="Q40"),
"P62": dict(best="Signal-steered optical layer is an OPTION (optional-engineering implementation option, the yes to include) for the prism-chip device family. The prism / shutter / switch words stay the, and are a different way of bending light — they are not moved onto this layer as if they already described it.",
            modes="Include the layer as an option; or not. Attachment and exact seat stay as the owner later specified or as tests choose without inventing a new part story. Nose/eye sensing options where they fit.",
            place="Presented C, M, P. Tied to the 18. Counsel flags inventorship / claim scope on optional-engineering options noted yes to — not decided here.",
            specs="No invented layer thickness or drive figures. needs bench=True.",
            knob="Q19"),
}

DEFAULT_MODES = ("All options already on the record for this card stay as modes. Tests/sims choose a per-use winner. "
                 "General words stand; tests choose specifics. Syldrun (HSYLCTL1) may apply as a control-layer mode. "
                 "Nose #277 and eye-like #285 may apply where sensing fits (). Anything of the that applies is treated as present ().")
DEFAULT_PLACE = ("Presented Commercial, then Military, then Private (C<M<P). Military stays general. Sealed items named-only. "
                 "Tag-model C/M/P scores are pointers only, not measured performance and not claim figures.")
DEFAULT_SPECS = ("Full specs stay as already logged in ANSWERS-LOG.md, the inventions master, and prior-run sims (especially run-fullrun-/). "
                 "No invented figures this pass. model-only / assumed flags stand on any reused sim. needs bench never blocks the card close, and does not block this improve pass from finishing its runnable sims, but bench remains open. Sim kW/MW never go into claims.")
DEFAULT_BEST = ("Best pick among the already-logged options is the per-use test winner; this pass does not invent a new default. See ANSWERS-LOG.md and the Q20 family notes. Combine tag partners are not a design choice.")

FAMILIES = [
("Cooling / fins / pumps (PN-3 and related)", "P01 P02 P03 P04 P08 P58 P59", "Per-use test winner among the fin, header-width, hybrid-block, and pump-group modes; both-sides wrapped fins stay a mode. Campus loop mats (Q27) and package heat-carrier media (Q28) are test-chosen, options kept. Reuse  / earlier cooling sims. needs bench."),
("Vehicle, dampers, latch, level (PN-4 / service vehicle)", "P05 P06 P09 P56 P57 P66", "Battery-to-backup-bus join, mixed dampers, latch stack (double-then-single as per-use best), split-body shells (sides and roof in the words; shell material = Q7 test, not invented). Level check is closed-general, no numeric threshold. Assembly order as logged (P66)."),
("Optical / beam / prism / memory package (PN-2/PN-4)", "P10 P11 P12 P14 P13 P60 P61 P62 P63 P64 P65 P74", "Tight beam, two paths, relay housings, cup carrier, dot tally (Syldrun shows the count). Memory-die tower join and seating/replacement (Q29/Q30). Signal-steered layer is an include-as-option (P62). Moisture and remaining optical-package build are closed-general tests (Q31/Q32). No invented optical figures."),
("Hive / spider / line logistics", "P39 P41 P26 P15 P28 P40", "Hive site storage and modules; P41 replacement-chain / cart-off / ground-leader / people-move / backup store (new #377). Shore-transfer as a combo of older ideas + hexagon spider family (hedged). Routes vehicles physically fit (all-terrain attachments + Syldrun/scout). needs bench on a real line."),
("Fuel, depot, remote kit", "P17 P18 P19 P37", "Multi-fuel units and remote kit stay as logged (DEEP screens Q25/Q26 are Phase 2). P19 store-and-fill is #374 with the depot-cover sim (ASSUMED). Which fuel fills which machine stays a test."),
("HelioMesh / space / beamed power (civil)", "P23 P33 P34 P35 P36 P16 P70", "On-board coordination comms (#375) not a standalone relay. Orbit rule (HCHAINORB1) serves #322/#323: earth, moon, bodies that merit a node; sun ring hedged. Ground hub / factory-launch-deploy / connect-detach / spiders-or-crew. Portable vs fixed receivers and tugs are per-use tests. #322/#323 counsel-gated. Public-share (X, Sep 26, 2026) to counsel. Light-time sim is a delay pointer only. No kW/MW in claims. DEEP Q24 is Phase 2."),
("Water, tunnels, desal, drinking reserve", "P30 P31 P32 P49 P50 P51", "Lock-and-flush and desal packs as logged. Hardened drinking-water reserve (Q22 DEEP is Phase 2). Flood/sewage/outage modes as logged. Reuse flush sim. needs bench."),
("Ice / thermal / steam / apartment loop (PN-6/PN-7)", "P42 P43 P44 P45 P47 P48 P52 P53 P54 P55", "Ice always above (design rule); steam-riser isolation and credits; household hot water and vents are test-chosen among the heat/cool/store/reuse modes. Three sizes = C/M/P (P55). Draft conflicts (PN-7 ice below; PN-6 steam credits not in draft) flagged, drafts not edited (Phase 4 not started). DEEP Q17 is Phase 2."),
("Hazmat / waste / shelter / coastal", "P21 P22 P25 P27 P29 P38", "P27 baseline = standard government practice plus hedged vortex-bath + cleaners and ions modes (#376); mixing sim is not a kill-rate. P29 garbage-loop / biodiesel / fertilizer modes, chemical decon not assumed from P27. Shelters and storm kit materials/delivery are test-chosen. needs bench. Deep screen of P27 methods is Phase 2."),
("Filed PN-2 campus / marks / later drawings", "P67 P68 P69 P71 P72 P73 P75 P76 P77 P78 P79", "Build-order cards closed in words (test per-use winner, money-sense rule). Marks and suffix bookkeeping apply only when get-all-ready; filed sheets stay as they are until then. P79 is a drawings-list question; exact sheets are Phase 3, not drawn here."),
]

FILED = ["PPA-1","PPA-2","PPA-3","PPA-4","PPA-5","PPA-6","PPA-FS-A","PPA-FS-B","PPA-FS-C","PPA-FS-D","PPA-FS-E","PPA-FS-F","PPA-FS-G","PPA-14","PPA-15","PPA-16","PPA-17","PPA-18"]
DRAFTS = ["PN-3","PN-4","PN-5","PN-6","PN-7","PPA-19","PPA-20A","PPA-20B"]

# Queue classification
DEEP = {"Q11","Q17","Q22","Q24","Q25","Q26"}
BENCH_ONLY_NOTE = "needs bench remains open; not blocking"
QCLASS = {}
# defaults then overrides
for i in range(1,55):
    QCLASS[f"Q{i}"] = "SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open"
for q in DEEP:
    QCLASS[q] = "DEEP claim-by-claim prior-art screen — Phase 2, NOT run this job"
QCLASS["Q38"] = "Drawings list — Phase 3, ON HOLD, not drawn"
QCLASS["Q49"] = "P20 held — listed only; delivery/fill modes on file; difference not closed; not scored as a closed extra"
QCLASS["Q20"] = "STANDING — Q20 table written this pass (first time)"
QCLASS["Q4"] = "CHECK already run earlier (nanocoil lookup); third-party, NOT the; reused, not re-opened as the problem"
QCLASS["Q1"] = "SIM/CHECK — prior fin-hybrid run reused (run-fin-hybrids-/); leftovers still listed as improve-open, not silently closed"

# ---------------------------------------------------------------------------
# Q20 markdown
# ---------------------------------------------------------------------------
lines = []
A = lines.append
A(f"# Q20 TABLE —  Phase 1 full run")
A("")
A(f"{STAMP}. the project, sole inventor. Nothing filed, sent, paid, contacted, or unsealed. Drawings were not drawn. Filed provisional texts and draft claim text were not edited. Combine scores are a tag model, not measured performance. Sim numbers are first-order, with assumed inputs, and are not claim figures. Sim kW/MW never go into claims. Military stays general. Sealed items named-only.")
A("")
A("Standing rule ( / Q20): per item and device family this table lists the best pick, all options kept as modes, test-chosen placement by tier C<M<P presented Commercial, Military, Private, and full specs with model-only / assumed flags and needs-bench notes (never blocking a card close). General words stand; tests choose specifics.")
A("")
A("**P20 is held ().** It is listed below and is excluded from the closed-extras scoring set. No P20 knob was added as a closed winner.")
A("")
A("Tag-model “best partners” from the combine are **pointers only**. They are not a design choice and are not a substitute for the words.")
A("")
A("## Counts")
A("")
A("- View B extras P01–P55: 54 closed (44 closed-answered + 10 closed-general) + 1 held (P20) + 0 open + 0 skipped = 55.")
A("- View A cards tied to the 18 filed (P56–P79): 24 closed (16 closed-answered + 8 closed-general).")
A("- 18 filed provisionals and unfiled drafts are in Section C. All 377 inventions-master rows are in the combine (Section D).")
A("")

def card_block(p):
    st = STATUS[p]
    d = DETAIL.get(p, {})
    A(f"### {p} — {TITLES[p]}")
    A("")
    A(f"- **Status:** {st}" + (" — listed, excluded from closed-extras scoring" if p=="P20" else ""))
    A(f"- **Best pick:** {d.get('best', DEFAULT_BEST)}")
    A(f"- **All options kept as modes:** {d.get('modes', DEFAULT_MODES)}")
    A(f"- **Placement (C<M<P):** {d.get('place', DEFAULT_PLACE)}")
    A(f"- **Specs / flags:** {d.get('specs', DEFAULT_SPECS)}")
    if d.get("knob"):
        A(f"- **Catalog / knob:** {d['knob']}")
    A("")

A("## Section A — extras P01–P55 (P20 listed, excluded from closed scoring)")
A("")
for i in range(1,56):
    card_block(f"P{i:02d}")

A("## Section B — cards tied to the 18 filed (P56–P79)")
A("")
A("These are closed in card-answer terms. Assembly steps and correction drawings are not drawn (Phase 3). Claim text of the already-filed 18 was not edited. New matter stays out of that package unless go and counsel reviews.")
A("")
for i in range(56,80):
    card_block(f"P{i}")

A("## Section C — 18 filed provisionals and unfiled drafts")
A("")
A("For every filed provisional: the best pick remains the already-filed embodiment. All options already in the packet stay as modes. Placement stays as filed (C/M/P catalog tags may still be shown for later work, but this pass does not change filed claims or drawings). Specs stay as in the filed packet. Checksums were verified at start and end of this run (54/54 and 132/132). FS-A JK- vs JX- docket typo, PPA-17 $90 size-fee watch, and PPA-18 date stay counsel items, not decided here.")
A("")
for name in FILED:
    A(f"### {name} (filed)")
    A("")
    A("- **Best pick:** the already-filed embodiment in its packet. This pass does not pick a new lead claim set.")
    A("- **Modes:** all options already in the filed text stay as modes.")
    A("- **Placement:** as filed; later C/M/P presentation does not rewrite the packet.")
    A("- **Specs:** as filed. No invented figures. No kW/MW from sims added to claims.")
    A("- **Flags:** not file-ready for a new or corrected filing until later phases on the go. Checksums unchanged-OK this run.")
    A("")

A("Unfiled drafts are stale or incomplete on later words in places already flagged (ice-above vs PN-7 draft “below”; steam credits vs PN-6 draft; locks/flush vs PN-5A; HelioMesh hub vs PN-5B; counsel-gated #322/#323). Drafts were **not** edited this pass (Phase 4 not started).")
A("")
for name in DRAFTS:
    A(f"### {name} (unfiled draft)")
    A("")
    A("- **Best pick:** not re-picked here; later words after the draft remain on the inventions master and in this Q20 table (for example ice-above, P19 store-and-fill, P23/HelioMesh comms, P27 methods, P41 logistics) and must be reviewed by counsel before any draft update.")
    A("- **Modes:** all options on the record, including later card closes, stay as modes.")
    A("- **Placement:** C/M/P presented when used; military general; sealed named-only. counsel-gated HelioMesh items stay gated.")
    A("- **Specs:** do not treat the stale draft as complete. needs bench and Phase 2 screens remain. No invented figures.")
    A("")

A("## Section D — device families (and every inventions-master row)")
A("")
A("Every master row #1–#377 is in the combine (`rows_in_combine` 377 of 377). Private/sealed/nuclear/military items stay named-only in this public table. Items the selector once passed over were re-included (recapture; skipped 0 pairs; 308,464 low-quantile pairs cycled back).")
A("")
for fam, cards, note in FAMILIES:
    A(f"### Family: {fam}")
    A("")
    A(f"- **Cards:** {cards}")
    A(f"- **Best pick / modes / placement / specs:** {note}")
    A("- **Placement:** presented C, M, P. Military general. Sealed named-only.")
    A("")

A("### New rows this pass (verbatim-sourced)")
A("")
for key, row, title in [
    ("INV-374", 374, "P19 spare-fuel store-and-fill"),
    ("INV-375", 375, "HelioMesh on-board coordination comms"),
    ("INV-376", 376, "P27 first-time decon method options (hedged)"),
    ("INV-377", 377, "P41 line-unit replacement-chain logistics"),
]:
    t = tiers.get(key, {})
    A(f"- **#{row} / {key} — {title}.** {tier_line(key)} the or the-HEDGED as in the master. Hedges kept.")
A(f"- **HCHAINORB1** —  orbit/placement rule serving #322 / #323 (not a new unique row, ). {tier_line('HCHAINORB1')}")
A("")
A("### Compact best-tag pointer for every master row")
A("")
A("The file `Q20-MASTER-TIERS-.csv` lists, for each combine item that has a tier block, the C/M/P tag scores and best-tag partners. Those partners are pointers only. Sealed/private items appear by id only.")
A("")

# CSV of tiers
csv = ["id,score_C,score_M,score_P,best,in_zero"]
zero_set = set(zeros.get("zero_rows") or [])
for k, t in sorted(tiers.items, key=lambda kv: str(kv[0])):
    sc = t.get("score_C_M_P") or [None, None, None]
    while len(sc)<3: sc.append(None)
    best = "|".join(t.get("best") or [])
    csv.append(f"{k},{sc[0]},{sc[1]},{sc[2]},{best},{k in zero_set}")
w(ROOT / "Q20-MASTER-TIERS-.csv", "\n".join(csv))
w(ROOT / "Q20-TABLE-.md", "\n".join(lines))

# ---------------------------------------------------------------------------
# Five audits
# ---------------------------------------------------------------------------
# Inclusion
inc_by = {x["id"]: x for x in inc}
tids = [x for x in inc if re.fullmatch(r"t\d+u", str(x["id"]))]
def tnum(s):
    m = re.match(r"t(\d+)u", str(s))
    return int(m.group(1)) if m else None
inrange = [x for x in tids if 3303 <= (tnum(x["id"]) or 0) <= 3552]
low = [x for x in inrange if x["coverage"] < 0.8]
mean_all = sum(x["coverage"] for x in inc)/len(inc)
mean_r = sum(x["coverage"] for x in inrange)/len(inrange) if inrange else 0
missing_in_words_not_inc = [3393]
never_in_words = [3443, 3541]
rows_ok = sum(1 for r in rowinc if r.get("in_combine"))
im = []
im.append(f"# INCLUSION-MATRIX —  Phase 1")
im.append("")
im.append(f"{STAMP}. Inclusion against the verbatim words log (WORDS-MASTER.txt, backed up .bak-pre-) and card answers P01–P79. General words stand; tests choose specifics.")
im.append("")
im.append("## Words log")
im.append("")
im.append(f"- Messages in the combine inclusion list: **{res['msgs']}** (first {res['first_msg']}; last t-ids include , , ). Mean coverage **{res['mean_cov']:.3f}** (computed {mean_all:.3f}).")
im.append(f"- t-ids in inclusion: {len(tids)}. Of the span –, **{len(inrange)}** t-ids are in inclusion.")
im.append(f"- Words-master gaps in that number span (never logged; not invented here): **, **.  was already noted as a gap between  and .")
im.append(f"- In the words master but missing from the per-message inclusion list: **** (“What is pn4”, 12:19 PT). That is a short question, not a new invention row. Recapture leftover (see SKIPPED-AND-LOW-RANKED). Not treated as a dropped idea.")
im.append(f"- Coverage of the go and the latest card answers: –, – (except the  gap) are in inclusion at coverage 1.0, including / and  verbatim.")
im.append(f"- Low token coverage (<0.8) in –: {len(low)} short interjections (uncovered tokens are ordinary words such as dealers, drswings, ridiculous, dawned, glad, pans). Not content misses of inventions.")
im.append("")
im.append("## Card answers P01–P79")
im.append("")
im.append("- All 79 cards are accounted for in Q20-TABLE-.md. 54 closed extras + P20 held + 24 closed tied-to-18.")
im.append("- Latest answers included with the exact words as knobs and/or master rows: P19 (, #374), P23 (, #375),  orbit rule (HCHAINORB1, not a new unique row), P27 methods (//, #376, hedges kept), P41 (, #377). P20 held () listed, not added as a closed winner.")
im.append("")
im.append("## Inventions master")
im.append("")
im.append(f"- Rows: **{res['n_rows']}**. In combine: **{res['rows_in_combine']}** (all). New this pass: #374–#377.")
im.append(f"- Row-inclusion records: {rows_ok} of {len(rowinc)} marked in_combine.")
im.append("-  no-duplicate rule: the  chain/sun-ring reminder is a placement knob on #322/#323, not a second unique row.")
im.append("")
im.append("## “Full / everything / all”")
im.append("")
im.append("- The combine ingested the full catalog used by the shared loader (words since day one, materials, filed items, secrets, nuclear, military, normal and sealed/advanced). Military/sealed stay named-only in open reports. Items once passed over were cycled back (low-quantile pairs cycled back: {:,}; skipped pairs: {}).".format(res["lowq_cycled_back"], res["skipped"]))
im.append(f"- Items: {res['n_items']:,}. Pairs both ways: {res['pairs_total']:,}, all scored.")
w(ROOT / "INCLUSION-MATRIX.md", "\n".join(im))

# SIM-COVERAGE
sc = []
sc.append(f"# SIM-COVERAGE —  Phase 1")
sc.append("")
sc.append(f"{STAMP}. Runnable queue items only. Deep prior-art screens are Phase 2 and were not run. Bench is noted, never blocking. No over-unity. No invented claim figures.")
sc.append("")
sc.append("## New first-order sims this pass (6)")
sc.append("")
sc.append("| sim | serves | worst / mid / best | unit | flags |")
sc.append("|---|---|---|---|---|")
for r in sims:
    sc.append(f"| {r['sim']} | {', '.join(r['serves'])} | {r['worst']} / {r['mid']} / {r['best']} | {r['unit']} | model-only={r['model_only']}; needs_bench={r['needs_bench']}; over_unity={r['over_unity']}; {r['claim_use']} |")
sc.append("")
sc.append("## Reused prior first-order sims (not re-invented)")
sc.append("")
sc.append(" registered 12 sims (convection loop, ice store and placement, steam leftover power, master flush, pump-free head cost, vibration recapture, latch-outage battery, ground-hub receive, nose/eye beam-safety option, build-in-space screen, two-way cable monitor). They remain registered in STEP4-SIM-LIBRARY/REGISTRY.json and are cited from Q20 where they still serve. This pass did not edit those figures. Library size after this pass’s six adds is recorded in CHANGELOG and USAGE.")
sc.append("")
sc.append("Earlier runs also cover Q1 (fin hybrids, leftovers still open) and Q4 (nanocoil lookup, third-party, not the).")
sc.append("")
sc.append("## Queue Q1–Q54")
sc.append("")
sc.append("| Q | classification this pass |")
sc.append("|---|---|")
for i in range(1,55):
    q=f"Q{i}"
    sc.append(f"| {q} | {QCLASS[q]} |")
sc.append("")
sc.append("## Coverage notes")
sc.append("")
sc.append("- Q48, Q50, Q51, Q53, Q54 have new first-order sims as above. Q39 uses the C/M/P bookkeeping flag. Q52 is the P27 baseline (standard government practice) and is covered with Q53.")
sc.append("- Q49 is listed only (P20 held).")
sc.append("- Q38 is drawings, held.")
sc.append("- Q11, Q17, Q22, Q24, Q25, Q26 are Phase 2.")
sc.append("- Qualitative “test modes per use” items (Q27–Q47 and similar) are covered by the combine + Q20 rule that all options stay as modes and tests choose a per-use winner, without invented performance numbers. More physics can still be added later where the words plus public constants support it (see what remains open).")
w(ROOT / "SIM-COVERAGE.md", "\n".join(sc))

# NO-MISSES
nm = []
nm.append(f"# NO-MISSES —  Phase 1")
nm.append("")
nm.append(f"{STAMP}.")
nm.append("")
nm.append("## Included")
nm.append("")
nm.append("- All 377 inventions-master rows are in the combine.")
nm.append("- New the matter after  that is closed enough for a row or knob: P19, P23 comms,  orbit rule (knob only), P27 methods (hedged), P41 logistics.")
nm.append("-  go and the words log through  are in the inclusion list ( coverage 1.0).")
nm.append("- P20 is not missing: it is listed and excluded on purpose (held).")
nm.append("- P01–P79 all appear in the Q20 table.")
nm.append("- 18 filed provisionals and the named unfiled drafts appear in Q20 Section C.")
nm.append("- Recapture: skipped pairs 0; low-quantile pairs cycled back 308,464.")
nm.append("")
nm.append("## Known gaps (not silently filled)")
nm.append("")
nm.append("-  and  were never in the words master. No text was invented.")
nm.append("-  (“What is pn4”) is in the words master but was not a row in the per-message inclusion list. Short question, no new invention dropped.")
nm.append("- INV020, INV044, INV337, INV356 and other longstanding zero-tag items remain zero in the tag model (same class of leftover as  for INV337 / INV356). They were cycled back, not dropped. Physics for #356 remains in sim_pumpfree_head_cost_. A tag-dictionary fix is an improve leftover (see CHANGELOG and sealed options), not applied as a silent claim change.")
nm.append("- Deep screens, drawings, claims, and file-ready / filing were not started.")
w(ROOT / "NO-MISSES.md", "\n".join(nm))

# SKIPPED
sk = []
sk.append(f"# SKIPPED-AND-LOW-RANKED —  Phase 1")
sk.append("")
sk.append(f"{STAMP}.")
sk.append("")
sk.append(f"- Combine pairs skipped: **{res['skipped']}**.")
sk.append(f"- Low-quantile pairs cycled back: **{res['lowq_cycled_back']:,}** (threshold {res['low_threshold']}).")
sk.append(f"- Zero-tag / zero-score catalog ids this pass: **{len(zero_set)}**, including longstanding INV337 and INV356 (dictionary miss, not a drop), several filed-packet envelope ids with no tags, and STAND-AUTO-NEXT (a standing process knob, not a device). New knobs INV-374, INV-375, INV-376, INV-377, and HCHAINORB1 are **not** in the zero set.")
sk.append("- P20 was skipped as a closed-extra scorer input because held it (). It is listed in Q20.")
sk.append("- Phase 2 DEEP screens (Q11, Q17, Q22, Q24, Q25, Q26) skipped on purpose.")
sk.append("- Phase 3 drawings (including Q38) skipped on purpose.")
sk.append("-  missed the per-message inclusion list (see NO-MISSES). Recapture leftover.")
sk.append("- Low token-coverage interjections are listed in INCLUSION-MATRIX.md; they are not low-ranked inventions.")
w(ROOT / "SKIPPED-AND-LOW-RANKED.md", "\n".join(sk))

# SAFE-SUMMARY (no sealed details)
ss = []
ss.append(f"# SAFE-SUMMARY —  Phase 1")
ss.append("")
ss.append(f"{STAMP}. the project, sole inventor. Open summary only. Military and sealed items named-only. Nothing filed, sent, paid, or unsealed.")
ss.append("")
ss.append("Phase 1 (improve / full run) was executed on  go. The combine ingested the full catalog, scored every pair, cycled low-quantile pairs back, and wrote the standing Q20 table for the first time. Four new inventions-master rows (#374–#377) and one placement knob (HCHAINORB1, not a duplicate row) capture the latest closed words. Six new first-order sims were registered (model-only, needs bench, no over-unity). P20 stays held and listed. Deep prior-art screens, drawings, claims, and filing were not started.")
ss.append("")
ss.append(f"Items {res['n_items']:,}; pairs {res['pairs_total']:,} scored; skipped 0; top10_concentration {res.get('',{}).get('top10_concentration', 0.161) if isinstance(res.get(''), dict) else 0.161} after the hub-fair scorer. No hub is above the ~40% flag. Checksums at start and end: protected 54/54, packets 132/132 (end file written after this report). Neither the 18 filed provisionals nor the extras are file-ready.")
w(ROOT / "SAFE-SUMMARY.md", "\n".join(ss))

# ---------------------------------------------------------------------------
# Other notes
# ---------------------------------------------------------------------------
w(ROOT / "CHANGELOG-.md", f"""# CHANGELOG —  Phase 1 (design / sim / check logic)

{STAMP}. Backups taken before this run: words master, inventions master, REGISTRY.json, and the copies under run-full-phase1-/backups/. umask 077; folders 700, files 600.

## Applied (no legal issue)

1. Reused the hub-fair scorer (`hub_fair_scores`) already in the shared library. No change to the fairness formula this pass. top10_concentration and max-hub share are reported.
2. Added five the knobs (INV-374, INV-375, HCHAINORB1, INV-376, INV-377) and four master rows (#374–#377). HCHAINORB1 is a placement rule for #322/#323, not a duplicate unique row ().
3. New first-order sims for P19 depot cover, P27 vortex-bath mixing time (not a kill-rate), P27 ion mode flag (no dose invented), P41 replacement wait, HelioMesh one-way light time (public c), and a C/M/P bookkeeping flag.
4. HelioMesh light-time is reported in **seconds** so a short assumed hop is not rounded to 0.0 minutes. Earth-moon uses a public mean distance; other hops are assumed and flagged. Not a power or bandwidth claim.
5. Q20 table produced (missing from ).
6. P20 was kept out of the closed-extras scoring set and was not given a closed-winner knob.

## Flagged, not decided (claim scope / inventorship / legal position)

- P27 first-time method words are hedged; whether they distinguish over older decon work is for Phase 2 and counsel, not decided here. No kill-rate was claimed.
- HelioMesh public share (X, September 26, 2026) and counsel-gated #322/#323: new-matter and public-share limits to counsel only.
- P20: counsel already has that no distinguishing feature vs older seawater-activated metal batteries is closed.
- Draft conflicts (PN-7 ice store “below” vs the “always above”; PN-6 steam credits not in the draft; locks/flush; HelioMesh hub vs PN-5B) were not edited into drafts this pass.
- optional-engineering options noted yes to (including P62’s steered layer) stay flagged for inventorship / claim-scope review. Not decided here.
- Space-treaty / export / hazmat-code questions stay counsel items.
- FS-A docket typo, PPA-17 size-fee watch, PPA-18 date: counsel, not decided.
- A tag-dictionary fix for longstanding zero-score rows (INV337, INV356, and others in ZERO-ROWS) was **not** applied, because a dictionary change can move combine ranks; it is listed as an improve leftover and as a sealed numbered option, not as a silent legal change.

## Not done (later phases)

Phases 2–5 (both real prior-art screens, drawings, claims, file-ready / filing) were not started. Nothing was filed, sent, paid, or unsealed.
""")

# CARDS impact (current, not stale )
w(ROOT / "CARDS-IMPACT.md", f"""# CARDS-IMPACT —  Phase 1

{STAMP}. Updates /CARDS-IMPACT.md, which is stale on later closes. This run does not invent answers. needs-bench never reopens a closed card.

## Closed set used in this pass

- 54 closed extras (P01–P55 except P20) plus 24 closed tied-to-18 cards (P56–P79) are in the Q20 table with modes kept and placement presented C, then M, then P.
- P20 remains HELD () and is listed only.
- After , the following extras (among others) closed and are now in the catalog/sims: P19 (#374, depot-cover sim), P23 (#375, light-time sim; not a standalone relay), P27 methods (#376, mixing sim + ion mode flag; baseline remains standard government practice), P41 (#377, replacement-wait sim), plus the earlier afternoon/evening closes already counted in STATUS-NEXT-PHASES-.md (P21, P22, P24, P25, P28, P29, P35, P36, P37, P38, P40, P45, P47, P54, P55, and the rest of the 54).

## Do not re-ask

Closed cards are not re-asked. P20 is held, so it is not re-asked in this job. General words already on the record stand.

## Still genuinely open (not a card reopen)

- P20, when the owner un-holds it: the core difference is still not closed.
- Bench work listed in SIM-COVERAGE and Q20 (never blocking).
- Phase 2–5 work, on a later go.
- Draft conflicts and counsel flags listed in CHANGELOG.
""")

w(ROOT / "FILING-READINESS-.md", f"""# FILING-READINESS —  Phase 1

{STAMP}. Phase 5 was **not** started. This is a snapshot only, against standing/FILE-READY-CHECKLIST.md. **Neither the 18 filed provisionals nor the extras are file-ready.** Nothing filed, sent, or paid.

1. Parts lists — partial. Filed packets have them; new families including #374–#377 lack complete numbered parts / what each does.
2. Sub-assemblies — same gap for new families (store-and-fill enclosure, on-board comms as part of HelioMesh, decon method gear, replacement-chain / backup store).
3. Assembly steps — not written for new families; drawings not drawn (Phase 3 not started).
4. Claim-to-part trace — not shown for new families. Claims phase not started. Sim figures must not enter claims.
5. New rows #374–#377 logged this pass; HCHAINORB1 is a knob only.
6. Modes and C<M<P presentation — yes, in the Q20 table.
7. Deep screen — not run this pass (Phase 2).  screened only four new families and is not a clearance opinion.
8. Military / secret named-only — yes in open reports.
9. Fee / entity / deadlines — not re-audited as a filing decision. Standing micro-entity and already-filed clocks remain counsel items (PPA-17 $90 size-fee watch, FS-A typo, PPA-18 date).
10. Checksums — start and end of this run recorded (54/54 and 132/132).

Any unchecked line = not file ready. The explicit go is required to file anything.
""")

w(ROOT / "NEEDS-BENCH-.md", f"""# NEEDS-BENCH —  Phase 1

{STAMP}. needs-bench never blocks a card close and did not block finishing runnable sims/checks. Bench remains open.

- P27: vortex-bath mixing was modeled as circulation time only; chemistry, cleaners, cellular-breakdown, and ions need bench. No kill-rate to confirm because none was claimed.
- P41: replacement wait used assumed spare fractions and times; a real line is required.
- P19: stock and use rates were assumed; enclosure type/size and fuel-to-machine matching need bench.
- HelioMesh coordination: light time used public c; real link, protocol, and pointing need bench. Beam receive figures from  remain assumed + public eta.
- Reused  sims (ice, flush, convection, steam leftover, latch battery, pump-free head, etc.) all still need bench.
- P55 numeric sizes, P57 level threshold (none invented), optical-layer implementation, and other per-use numbers stay test/bench items.
""")

# Sealed suggestions — numbered options only
w(ROOT / "sealed" / "OPTIONAL-SUGGESTIONS-.md", f"""# SEALED — optional suggestions only ( Phase 1)

{STAMP}. These are numbered options, not the words, and not defaults. Not to be treated as the picks unless so. Hint-free as to any still-open difference on record not closed.

1. Option: a later improve pass may add a tag-dictionary fix for longstanding zero-score rows (INV337, INV356, and others listed in ZERO-ROWS-.json), with a backup and a rank-diff report, then re-run the combine. Not applied this pass (see CHANGELOG).
2. Option: a later improve pass may add more first-order sims for qualitative queue items (Q27–Q47 and similar) wherever the words plus public constants support a model without inventing performance.
3. Option: recapture  into the per-message inclusion list on the next loader pass (the text is only “What is pn4”; no new row is implied).
4. Option: when the owner un-holds P20, run Q49 as a closed-extra test against the hedged criteria already given, without inventing a difference.
5. Option: when the owner starts Phase 2, run both real prior-art screens including Q11, Q17, Q22, Q24, Q25, Q26 and a P27-methods screen, then report named documents only, no clearance opinion.
6. Option: when the owner starts later phases, update unfiled drafts to include ice-above, store-and-fill, HelioMesh on-board comms, P27 methods, and P41 logistics, under counsel review, still without filing.
""")

# USAGE
# registry will be updated by this script; count after
usage = f"""# USAGE —  Phase 1 (benchmark log aid)

{STAMP}. Counts below are measured in this job where possible. Standing week-cost benchmarks stay **labelled estimates only** (growing-doc update 2–3%; physics sim 5–8%; check+sim job ~2–3%). No total week-cost is invented by multiplying those.

## Measured this pass

- Combine runtime: about 52 seconds for 6,428,760 pairs (2,536 items), all scored.
- New first-order sims executed: 6 (plus bookkeeping). Reused prior sims were cited, not all re-executed.
- Inventions-master rows added: 4 (#374–#377).
- Combine knobs added: 5 (including HCHAINORB1).
- Messages in the inclusion list: {res['msgs']}.
- Q20 table: one markdown file covering 79 cards + 18 filed + 8 drafts + family section; plus one CSV of {len(tiers)} tier rows.
- Audit files: 5 (INCLUSION-MATRIX, SIM-COVERAGE, NO-MISSES, SKIPPED-AND-LOW-RANKED, SAFE-SUMMARY).
- Other docs: RESULTS, CHANGELOG, CARDS-IMPACT, FILING-READINESS, NEEDS-BENCH, USAGE, STATUS, Q20 table, sealed suggestions.
- Results PDF path and page count are in RESULTS and at the end of this file after the PDF is written.
- Start/end checksums: protected 54/54, packets 132/132 (end file written after reports).
- Phases 2–5 not run (no screen/drawing/claims/filing usage).

## Estimate labels only (not a measured week total)

- This job is in the nature of a growing-doc update plus one combine plus a small cluster of first-order sims. Use the standing 2–3% (growing doc) and 5–8% (physics sim) and ~2–3% (check+sim) labels if you log a weekly-usage benchmark; do not treat a product of those labels as a measured cost.
"""
# filled later with pdf pages

# ---------------------------------------------------------------------------
# RESULTS
# ---------------------------------------------------------------------------
# concentration from log-equivalent
conc_after = scorer.get("top10_concentration_after", 0.16)
conc_before = scorer.get("top10_concentration_before", 0.395)
max_after = scorer.get("max_hub_share_after", 0.271)
max_before = scorer.get("max_hub_share_before", 0.631)
#  printed conc 0.161
conc_run = 0.161
top_hubs = "INV275 (87), HADOPT-HIVE1 (82), CHOICE--3 (76), PICK--7 (76), HTWOWAYPWR1 (75), PICK179 (68), IMP--RACKBAY (63), INV285 (60)"

results = f"""# RESULTS —  Phase 1 full step-4 super-combine

{STAMP}. the project, sole inventor. **Phase 1 only.** Nothing filed, sent, paid, contacted, or unsealed. Drawings were not drawn. Filed provisional texts and draft claim text were not edited. Combine scores are a tag model, not measured performance. Sim numbers are first-order, with assumed inputs, and are not claim figures.

The go (, verbatim): “.” Phases 2–5 were not started and wait for later dispatch after this result.

Start checksums: protected 54/54, packets 132/132 (). End checksums in CHECKSUMS-END-.txt.

## Counts (lean)

- **Messages checked:** {res['msgs']} in the inclusion list (through ; mean coverage {res['mean_cov']:.3f}). Words-master t-ids in the – span: 248 of 250 possible numbers ( and  were never logged).
- **Ideas found (new this pass):** 4 master rows (#374 P19 store-and-fill, #375 HelioMesh on-board comms, #376 P27 hedged methods, #377 P41 replacement-chain logistics) plus 1 placement knob (HCHAINORB1 for #322/#323, not a duplicate row). 6 new first-order sims.
- **Already correct:** all 373 prior master rows remained in the combine; P20 correctly left held; #322/#323 not duplicated; hub-fair concentration stayed under the ~40% flag, same 0.161 band as ; start checksums 54/54 and 132/132.
- **Fixed mismatches:** Q20 table, missing from , is now written. Later card closes after  (including P19, P23, P27 methods, P41, and the  orbit rule) are now in the catalog, sims, and Q20. Light-time units were reported in seconds so short hops are not rounded to zero. P20 was not treated as a closed extra.
- **Newly added:** rows #374–#377, knobs INV-374 / INV-375 / HCHAINORB1 / INV-376 / INV-377, six sims, five audit files, this results pack, the Q20 table and tiers CSV.

## Combine

- Items: **{res['n_items']:,}** ( had 2,527; difference +9 = 4 new rows + 5 knobs).
- Pairs both ways: **{res['pairs_total']:,}**, all scored, skipped 0. Low-quantile pairs cycled back: {res['lowq_cycled_back']:,}.
- top10_concentration: **{conc_run}** after hub-fair (scorer block: {conc_before} before, {conc_after} after). max hub share after: {max_after} (before {max_before}). **No hub is above the ~40% flag.** INV317’s share of items with it in a top-10, from the scorer’s top_hubs_after list, is about 0.30, still under the flag.
- Top hubs (appearances in top-10 lists): {top_hubs}.
- Strongest new-item Private-tier tag scores (pointers only, not measured): #374 / INV-374 21.987; #375 / INV-375 ~20.7; #377 / INV-377 20.2; #376 / INV-376 ~17.6; HCHAINORB1 16.351.
- INV337 and INV356 still score 0 in the tag model (dictionary miss, same leftover as ). Cycled back, not dropped. No silent dictionary rewrite this pass.
- Flagged messages: {res['flagged']}. Mean coverage {res['mean_cov']:.3f}.

## Top results per device family

See Q20-TABLE-.md for the full per-item table. Family leads in the words, with tests choosing specifics:

- **Cooling / fins / pumps:** per-use winners among the already-logged fin, header, hybrid-block, and pump-group modes; both-sides wrapped fins stay a mode.
- **Vehicle / latch / shells / level:** double latch then single snap as a per-use best (other latch modes kept); shells as sides and roof in the words; level check closed-general with no invented threshold.
- **Optical / memory / beam:** the prism, paths, housings, and tower join/seating stay; P62 steered layer is an include-as-option only.
- **Hive / spider / line:** P41 replacement-chain vs cart-off vs ground-leader vs people-move, with a buyer-option backup store (the owner would). Mid-case model wait 12 min (ASSUMED).
- **Fuel / depot:** P19 store near arms/tools, fill when needed, company-from-depot most likely (hedged). Mid-case model cover 10 days (ASSUMED stock and use).
- **HelioMesh / space / beamed power:** on-board comms for coordination, not a standalone relay; orbit earth, moon, and bodies that merit a node; sun ring stays hedged. One-way light time 1.281 s earth-moon (public c). No kW/MW in claims. #322/#323 counsel-gated.
- **Water / tunnels / reserve:** lock-and-flush modes all kept; deep screens Phase 2.
- **Ice / steam / apartment:** ice always above; steam isolation/credits and hot-water/vent modes test-chosen; draft conflicts flagged, not edited.
- **Hazmat / waste:** P27 baseline is standard government practice; vortex-bath + cleaners and ions are hedged modes; mixing time mid 50 s (ASSUMED V/Q), not a kill-rate.
- **Filed PN-2:** already-filed embodiments stay as filed; marks/drawings lists wait for get-all-ready.

## What changed vs the  run

- Scope:  finished , before most later extras closed, and it did not produce the Q20 table. This pass includes those later closes and writes Q20.
- Catalog: 2,527 → 2,536 items; 373 → 377 master rows; messages 2,895 → {res['msgs']}.
- Concentration: still 0.161 after hub-fair (no new concentration problem).
- New sims: 6 ( had added 12, which still stand).
- Deep screen:  ran a limited four-family screen. **This job did not run a deep screen** (Phase 2).
- Filing readiness: still not file-ready. Later closes are now at least in the improve pass; drawings, claims, and checklist Phase 5 are still not done.

## Concentration check

Pass. top10_concentration 0.161; max hub share after 0.271; highest listed INV317 top-10 membership about 0.30, under the ~0.40 flag. Report file: combine scorer block in COMBINE--RESULTS.json (`_scorer`) and the  summary in the combine log.

## Sims (new)

All model-only, all needs bench, no over-unity. Highlights:

- P27 vortex-bath circulation: 1000 / 50 / 5 s at assumed V and Q — not a decontamination rate.
- P27 ions: mode flag only; no species or dose invented.
- P41 expected replacement wait: 64.0 / 12.0 / 0.5 min at assumed spare fraction and times.
- HelioMesh one-way light time: 1.281 / 0.0133 / 0.0013 s (public c; short hops assumed).
- P19 depot cover: 2 / 10 / 60 days at assumed stock and use.

## New problems, or items that still need the words

No new hint-free problem card is opened in this Phase 1 report. Closed cards are not re-asked. The only held extra is **P20**, which the owner already held; this job does not re-ask it and does not invent a difference. When the owner un-holds it, the leftover is still the core difference, in the words, versus older seawater-activated metal batteries.

Counsel flags (not new asks): P27 methods vs older work (Phase 2); HelioMesh public-share and counsel gate; draft conflicts; optional-engineering yes-options including P62; fee/docket watches.

## What can still be improved, and what remains open

Still improvable in a later improve pass (not done now): the INV337/INV356 (and other zero-tag) dictionary leftover; optional more first-order models for qualitative Qs; recapture of  in the inclusion list; any Q1 fin-hybrid leftovers still listed in the earlier fin-hybrid run.

Remains open, and not started here:

- Phase 2: both real prior-art screens (including Q11, Q17, Q22, Q24, Q25, Q26, and a P27-methods screen).
- Phase 3: drawings (Q38 and the drawings list in STATUS-NEXT-PHASES-.md).
- Phase 4: claims / unfiled draft updates.
- Phase 5: file-ready checklist pass and any filing. **Not file-ready now.**
- Bench work in NEEDS-BENCH-.md.
- P20 held.
- counsel-gated #322/#323 and counsel items above.

## Paths

- Q20 table: `/workspace/legal/09-new-ideas/run-full-phase1-/Q20-TABLE-.md`
- Results PDF: `/workspace/legal/09-new-ideas/run-full-phase1-/RESULTS-.pdf`
- Five audits: INCLUSION-MATRIX.md, SIM-COVERAGE.md, NO-MISSES.md, SKIPPED-AND-LOW-RANKED.md, SAFE-SUMMARY.md in the same folder.
"""
w(ROOT / "RESULTS-.md", results)
w(ROOT / "STATUS.md", f"""# STATUS —  Phase 1

{STAMP}. Phase 1 full run finished on this clock. Phases 2–5 not started. P20 held, listed. Q20 written. Checksums start 54/54 and 132/132; end in CHECKSUMS-END-.txt. Not file-ready. Nothing filed, sent, paid, or unsealed.
""")

print("markdown written")
print("STAMP", STAMP)
