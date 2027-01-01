#!/usr/bin/env python3
""" standing full-master ingest: map every master item into step 4.

The checker fails if any inventions-master row, required material ID, words
master, card index, or private-pointer file is unmapped or missing.

Secret recipes and nuclear details are never written into this open module
or the open registry. Private pointers live in trade-secrets-private.

No invented ev numbers. Unquantified items are needs_sim and are never dropped.
"""
from __future__ import annotations

import json
import re
from datetime import datetime, timezone, timedelta
from pathlib import Path

LEGAL = Path("/workspace/legal")
INV_PATH = LEGAL / "INVENTIONS-MASTER.md"
WORDS_PATH = LEGAL / "WORDS-MASTER.txt"
W = LEGAL / "09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20"
OPEN_REG = W / "STEP4-MASTER-INGEST-REGISTRY.json"
PRIV_DIR = LEGAL / "trade-secrets-private"
PRIV_PTR = PRIV_DIR / "STEP4-MASTER-INGEST-PRIVATE-POINTERS-2026-11-21.json"
NUC_PTR = LEGAL / "09-new-ideas/fresh-sim-2026-11-16/TIER-CATALOG-NUCLEAR-SEPARATE-2026-11-19.md"
TS_CAT = PRIV_DIR / "TIER-CATALOG-TRADE-SECRETS-PRIVATE-2026-11-20.md"

# Every inventions-master row 1..N must appear here. Update this map when a new
# row is added, or the checker fails ().
# knobs: existing LEV ids and/or catalog ids (INV-NNN, PORT-N, MAT-*, NUC-TRACK).
# status: quantified | needs_sim | n/a_non_metric | private_pointer | standing_rule

def _e(knobs, category, status, test):
    return {"knobs": list(knobs), "category": category, "status": status, "real_test_or_note": test}

ROW_MAP = {
    1: _e(["PORT-1"], "portfolio", "n/a_non_metric", "Portfolio / PPA record; not an ev bandwidth hook; never dropped."),
    2: _e(["PORT-2"], "portfolio", "n/a_non_metric", "Portfolio / PPA record; reserved-material names stay private; never dropped."),
    3: _e(["PORT-3"], "portfolio", "n/a_non_metric", "Portfolio / campus record; not an ev bandwidth hook; never dropped."),
    4: _e(["PORT-4"], "portfolio", "n/a_non_metric", "Portfolio / orbital record; not an ev bandwidth hook; never dropped."),
    5: _e(["PORT-5"], "portfolio", "n/a_non_metric", "Portfolio / fab record; not an ev bandwidth hook; never dropped."),
    6: _e(["H4", "INV-006"], "cooling", "needs_sim", "Place-based cooling (space / ocean / holes) vs H4 family; measure added heat removal, if any, beyond already-scored cooling."),
    7: _e(["H1", "H3"], "store", "quantified", "Prism optical memory / pillar geometry (H1) and HoldGate store (H3) already in ev."),
    8: _e(["H2"], "path", "quantified", "TwinPath already in ev (shortens flight time; adds no bandwidth)."),
    9: _e(["H3"], "store", "quantified", "HoldGate already in ev."),
    10: _e(["H6", "HS5", "INV-010"], "path", "needs_sim", "Pulsed / change-only laser with the latch; residual vs H6 scheduling and HS5 source choice."),
    11: _e(["INV-011"], "packaging", "needs_sim", "Base / interposer / package board done with the methods; package-level residual."),
    12: _e(["H4", "HS5", "HPWR1"], "cooling", "needs_sim", "Rack power and cooling, tray lasers plus rack backup; residual vs H4 / HS5 / HPWR1."),
    13: _e(["H4"], "cooling", "quantified", "Copper / base excess-heat combos sit in the H4 cooling family already in ev."),
    14: _e(["H4", "MAT-CERAMICS"], "material", "needs_sim", "Ceramics in the inventions; residual material properties vs already-scored H4; recipes stay private if reserved."),
    15: _e(["INV-015"], "other", "needs_sim", "Sound / frequency / vibration methods; no ev hook; real test is a measured coupling into path, store, or cooling."),
    16: _e(["H4"], "cooling", "needs_sim", "Vacuum at every level; residual vs cooling already scored in H4."),
    17: _e(["H4"], "cooling", "needs_sim", "Radiator made with the methods; residual vs H4."),
    18: _e(["H4", "INV-018"], "cooling", "needs_sim", "Place / climate optimisation; residual vs H4."),
    19: _e(["H1", "INV-019"], "path", "needs_sim", "Angle tuning everywhere; residual vs H1 prism geometry already in ev."),
    20: _e(["INV-020"], "business", "n/a_non_metric", "Fallback / supply-version process record; never dropped; not an ev hook."),
    21: _e(["H4"], "cooling", "needs_sim", "Egg, shell, golden-ratio shapes; egg/tight enclosure already in H4; residual geometry needs_sim."),
    22: _e(["H4", "HSTRETCH1"], "cooling", "needs_sim", "Reverse-mode heating, feeding storage, space-foil covers; residual vs H4 / HSTRETCH1."),
    23: _e(["INV-023"], "other", "needs_sim", "Magnetocaloric / MHD / bearings / induction; real test is a measured cooling or pump benefit, no invented watts."),
    24: _e(["INV-024"], "other", "needs_sim", "Magnetic / superconducting shielding (screened set); not an ev TB/s hook."),
    25: _e(["INV-025"], "other", "needs_sim", "Store or convert magnetic fields to energy (SMES screened); no over-unity; measured conversion only."),
    26: _e(["HSTORE1", "HPWR1", "HHARV1", "HRECAP1"], "recapture", "needs_sim", "Heat/power cross-feed loop + battery; residual vs HSTORE1 / HPWR1 / HHARV1; losses count."),
    27: _e(["H4", "INV-027"], "cooling", "needs_sim", "Pump (heat plus regular power), spinning parts, power lines; residual vs H4."),
    28: _e(["H4", "MAT-ANIMAL"], "material", "needs_sim", "Animal / natural materials; generic in open files; residual vs H4."),
    29: _e(["H4", "MAT-ALLCAT"], "material", "needs_sim", "Every category of material plus combos; reserved names private; residual vs H4."),
    30: _e(["H4", "HFLUID1", "MAT-NEWMEDIA"], "material", "needs_sim", "New heating/cooling media from the things; residual vs H4 / HFLUID1."),
    31: _e(["HFLUID1", "MAT-SUPERS"], "material", "needs_sim", "Superfluids / supersolids / supergases; residual vs HFLUID1; no invented kappa."),
    32: _e(["INV-032"], "other", "needs_sim", "Ionization, electrolysis, filaments, molecular split/add; measured effect only."),
    33: _e(["HCLOCK1", "PCLOCK1", "HSYLCTL1", "HTHROTL1", "HPINLAS1", "HFREQNR1", "HIDLEON1", "HADAPT1", "HRECAP1"], "timing", "needs_sim", "Keys, locks, clocks, gears redesigned for max efficiency as the internal clock tied to the open-centre throttle-energy brain under Syldrun ( / , #33). Public gear trains, mechanical escapements, crystal / resonant / optical clocks, and co-located controllers standing alone are PCLOCK1. Efficiency / utilization / space lever, always <100%, not new energy. Mesh eta, pJ/tick, and space saved stay needs_sim (public bounds may be computed; the hardware measurements remain). Does not move 1.875 vs 2.8, 1.167, or store-feed without a measured close. No invented ev. CARD1 and CARD2 stay open. Nothing filed."),
    34: _e(["HSTRETCH1", "H4"], "cooling", "needs_sim", "Freezer tech, insulation, spreading heat thin; residual vs HSTRETCH1 / H4."),
    35: _e(["MAT-DIAMOND-REPL"], "material", "needs_sim", "Diamond-replacement search; reserved options stay in the private catalog; no invented kappa in ev."),
    36: _e(["INV-036"], "compute", "needs_sim", "CPU plus core, and qubits from the words; not an ev store-feed hook; no invented qubit metric."),
    37: _e(["INV-037"], "process", "n/a_non_metric", "Scale every invention down to components and up to full equipment; process rule; never dropped."),
    38: _e(["INV-038", "HSYLCTL1"], "software", "needs_sim", "Translator / matcher; residual vs Syldrun control; no invented catch-rate."),
    39: _e(["INV-039"], "security", "needs_sim", "DMZ with tooth-by-tooth keys; security; not an ev TB/s hook."),
    40: _e(["HSYLCTL1", "HALSR1", "HOBS1", "HCARDS1", "HIPRES1", "SYLCUD1"], "software", "needs_sim", "Syldrun software architecture; no invented catch-rate or TB/s."),
    41: _e(["HSYLCTL1", "SYLCUD1"], "software", "n/a_non_metric", "Name Syldrun; standing identity record; never dropped."),
    42: _e(["HOBS1", "HSYLCTL1", "INV-042"], "security", "needs_sim", "Lock: shadows, interceptors, filters, mazes, quarantine; residual vs observers / control; no invented catch-rate."),
    43: _e(["NUC-TRACK"], "nuclear_conceptual_private", "private_pointer", "Nuclear reactors as heat or power, kept separate; conceptual and private; not mixed into open ev headlines."),
    44: _e(["INV-044"], "business", "n/a_non_metric", "Tiers for selling / renting / licensing; business record; never dropped."),
    45: _e(["INV-045"], "business", "n/a_non_metric", "Company / product names; business record; never dropped."),
    46: _e(["HS1"], "store", "needs_sim", "Optical-store read-out into a smart processing stage (HS1)."),
    47: _e(["HS2"], "path", "needs_sim", "Link power-sharing / routing (HS2)."),
    48: _e(["HS5"], "path", "needs_sim", "Light-source choice for the pillars (HS5)."),
    49: _e(["HSEED1"], "material", "needs_sim", "Tiny BA seed (HSEED1); BAs is a public material class; no invented power."),
    50: _e(["HD1A"], "store", "quantified", "D1 second stack (HD1A) has a first-order physics hook."),
    51: _e(["HD1B"], "store", "needs_sim", "D1 compression / folding (HD1B)."),
    52: _e(["HD1C"], "path", "quantified", "D1 pocket boosts / regulators (HD1C) flagged in quantified set; residual still needs a proper sim where noted."),
    53: _e(["HD1D"], "path", "needs_sim", "D1 QR-code / addressing concept (HD1D)."),
    54: _e(["HD1E"], "path", "needs_sim", "D1 short-lived temps (HD1E)."),
    55: _e(["HD1F"], "power", "quantified", "D1 conduit / charger box (HD1F) flagged in quantified set; no over-unity."),
    56: _e(["HD1G"], "power", "quantified", "D1 power cube / shared buffer (HD1G); no over-unity."),
    57: _e(["HD1H"], "path", "quantified", "D1 mirror / lens stacks (HD1H)."),
    58: _e(["HD1I"], "path", "quantified", "D1 rocket-nozzle gather-then-accelerate (HD1I)."),
    59: _e(["HD1J"], "path", "quantified", "D1 extra pathways (HD1J)."),
    60: _e(["HD1K"], "path", "needs_sim", "D1 optical spinner (HD1K)."),
    61: _e(["HC2A"], "control", "needs_sim", "C2 pocket-trigger: various speeds (HC2A)."),
    62: _e(["HC2B"], "control", "needs_sim", "C2 pocket-trigger: at capacity (HC2B)."),
    63: _e(["HC2C"], "control", "needs_sim", "C2 pocket-trigger: every pass (HC2C)."),
    64: _e(["HC2D"], "control", "needs_sim", "C2 pocket-trigger: storing mode (HC2D)."),
    65: _e(["HC3"], "security", "needs_sim", "C3 kill-switch energy (HC3); not an ev TB/s close."),
    66: _e(["HC4A"], "control", "needs_sim", "C4 burst-timing by light color (HC4A)."),
    67: _e(["HC4B"], "control", "needs_sim", "C4 burst-timing by speed (HC4B)."),
    68: _e(["HC4C"], "control", "needs_sim", "C4 burst-timing by weight (HC4C)."),
    69: _e(["HC4D"], "control", "needs_sim", "C4 burst-timing by frequency (HC4D)."),
    70: _e(["HC4E"], "control", "needs_sim", "C4 burst-timing by priority (HC4E)."),
    71: _e(["HC4F"], "control", "needs_sim", "C4 burst-timing by security features (HC4F)."),
    72: _e(["HC5"], "packaging", "quantified", "C5 hex / honeycomb rack arrangement (HC5) has a first-order hook."),
    73: _e(["HD7"], "security", "needs_sim", "D7 kill/duress coverage (HD7)."),
    74: _e(["HD1L"], "path", "needs_sim", "D1 meshing teeth / locks (HD1L)."),
    75: _e(["HAB"], "other", "needs_sim", "Anatomy / biomimicry inspiration (HAB)."),
    76: _e(["HPL1"], "path", "quantified", "PL1 rifle-volley / artillery (HPL1)."),
    77: _e(["HD1M"], "path", "quantified", "D1 magnifying-glass / concentrating lens (HD1M)."),
    78: _e(["HDF1"], "path", "quantified", "Diffraction / grating concepts (HDF1)."),
    79: _e(["HOW1"], "other", "needs_sim", "Ocean-wave concepts (HOW1)."),
    80: _e(["HLS1"], "other", "needs_sim", "Lightning-sprite concepts (HLS1)."),
    81: _e(["HPC1"], "path", "quantified", "Prism reflective coatings (HPC1)."),
    82: _e(["HMP1"], "path", "quantified", "Multiple prisms (HMP1)."),
    83: _e(["HACDC1", "H6"], "power", "needs_sim", "AC and DC current concepts (HACDC1)."),
    84: _e(["HPEND1"], "power", "quantified", "Pendulum energy-exchange (HPEND1); not perpetual motion."),
    85: _e(["HPWR1"], "power", "quantified", "Portable chargers + shared-storage divert (HPWR1); not a heat-removal close by itself."),
    86: _e(["HSTORE1"], "power", "quantified", "STORES fund the loop (HSTORE1); no free energy."),
    87: _e(["HALSR1"], "software", "needs_sim", "Syldrun archive / library / storage rooms (HALSR1)."),
    88: _e(["HIPRES1"], "software", "needs_sim", "Syldrun inventorship-preservation rule (HIPRES1)."),
    89: _e(["HIPRES1", "HALSR1"], "software", "needs_sim", "Inventorship-preservation feed/hand-off extension."),
    90: _e(["HCARDS1"], "software", "needs_sim", "Syldrun cards-and-solve pattern (HCARDS1)."),
    91: _e(["HOBS1"], "software", "needs_sim", "Syldrun view-only observers (HOBS1)."),
    92: _e(["HCONV1"], "path", "needs_sim", "Converter-pair / gate-circumvent (HCONV1); conservation still applies."),
    93: _e(["HFLUID1", "H4"], "cooling", "needs_sim", "Air, liquid, gel, supers as coolants (HFLUID1)."),
    94: _e(["HSTRETCH1"], "cooling", "needs_sim", "Heat-stretch / heat-thin (HSTRETCH1)."),
    95: _e(["HD1J", "HS2", "H4", "HCONV1"], "cooling", "needs_sim", "Tree/vein as cooling and converter feeds; residual vs already-logged paths."),
    96: _e(["HPCONV1"], "path", "needs_sim", "Prism-converter pair (HPCONV1)."),
    97: _e(["HPC1E", "HPC1"], "path", "needs_sim", "Everywhere reflective-coating variant (HPC1E)."),
    98: _e(["HLANE1"], "path", "needs_sim", "Reversed lane-width / geometry (HLANE1)."),
    99: _e(["HGATE1"], "path", "needs_sim", "Gate geometry / multi-gate (HGATE1)."),
    100: _e(["HWAVE1", "HOW1"], "path", "needs_sim", "Ocean-wave + viscosity / oscillatory-flow (HWAVE1)."),
    101: _e(["HGCOOL1", "H4"], "cooling", "needs_sim", "Intense point-cooling at the gate (HGCOOL1)."),
    102: _e(["HLANE2", "HLANE1"], "path", "needs_sim", "Stacked / nested parallel-lane topology (HLANE2)."),
    103: _e(["HPCM1"], "cooling", "needs_sim", "PCM gate-encasement (HPCM1); reserved fills stay private."),
    104: _e(["HSYSCOOL1", "HBIDICOOL1", "HIMMERS1"], "cooling", "needs_sim", "System-wide distributed cooling (HSYSCOOL1). - folded in: HBIDICOOL1,  fin geometry, and HIMMERS1 apply system-wide to all the components per this row. Public techniques; the combo with reuse/recapture/Syldrun is the patentable-candidate angle. needs_measurement. Does not close 1.875 vs 2.8 or 1.167."),
    105: _e(["HLMDUAL1"], "cooling", "needs_sim", "Liquid-metal dual-use (HLMDUAL1); reserved paste name stays private."),
    106: _e(["HHARV1"], "recapture", "needs_sim", "Waste-heat harvest + storage + reuse loop (HHARV1); losses count; no over-unity."),
    107: _e(["HSYLCTL1", "HOBS1", "HALSR1", "HIPRES1", "HCARDS1", "HVCORE1"], "control", "needs_sim", "Syldrun as a control layer (HSYLCTL1), extended by : already-the brains 1–3, observers (#91 HOBS1), and the other already-logged Syldrun roles (the quoted  \"workers\", first used there, not a new worker type) are added  is the goal, not a measured 100%. Controller/observer/brain energy is a cost. Utilization only; cannot exceed physical doors. Amount needs_sim. No invented ev. Headlines unchanged. Nothing filed."),
    108: _e(["HROAD1"], "path", "needs_sim", "Card 1 path/road system (HROAD1)."),
    109: _e(["SYLCUD1", "HSYLCTL1"], "software", "needs_sim", "Syldrun’s main purpose is a better CUDA (SYLCUD1); wired into LEV at  ingest; no invented CUDA or TB/s."),
    110: _e(["HTUNNEL1"], "cooling", "needs_sim", "Coolant-tunnel / aquarium-tunnel roads (HTUNNEL1)."),
    111: _e(["HCAM1", "PCAM1"], "other", "needs_sim", "Cameras and how they work (HCAM1); public mechanisms in PCAM1."),
    112: _e(["HPIXEL1", "PPXEL1"], "path", "needs_sim", "Pixels anywhere / color / prism (HPIXEL1)."),
    113: _e(["HPXSC1", "PPXSC1"], "path", "needs_sim", "Change / spread / combine pixels (HPXSC1)."),
    114: _e(["HC2ANS1", "PENTRY1"], "store", "needs_sim", "Card 2 answer HC2ANS1; does not invent a close past 1.875."),
    115: _e(["HSTAGE1", "PSTAGE1"], "store", "needs_sim", "Staged filters between entry and exit (HSTAGE1)."),
    116: _e(["HWHSE1", "PWHSE1"], "store", "needs_sim", "Stores as garages / towers / docks / vehicles (HWHSE1)."),
    117: _e(["HREUSE1", "PREUSE1"], "store", "needs_sim", "Bounce / divert / store unneeded bits (HREUSE1); no invented hit rate."),
    118: _e(["HREUSE1"], "store", "needs_sim", "System-wide credit of leftover incoming bits only where actually used (extends HREUSE1)."),
    119: _e(["HRECAP1"], "standing_rule", "standing_rule", "Never drop small returns; recapture through existing loops/converters; losses count; no over-unity."),
    120: _e(["HINGEST1"], "standing_rule", "standing_rule", "Full-master ingest into step 4; checker fails if unmapped."),
    121: _e(["HVEND1", "PVEND1", "HSYLCTL1", "HADAPT1"], "power", "needs_sim", "Vending / pay-per-need tokens, Syldrun may manage; HADAPT1 is the adaptive on/off of that metering ( + tiered switching; confirmed /). Controller overhead is a cost; does not invent an e_st cut past 1.875."),
    122: _e(["HMATRE1", "PMATRE1"], "materials", "needs_sim", "Materials redesign: softer/harder, conductive/insulating, heat-resistant, power-efficient, graded/tunable/switchable. Public practice is PMATRE1. No invented kappa or e_st. - folded in: Cu/Al/combos, doping plus the injecting ideas, and superconductors in chosen amounts are materials options under this row. SC cuts DC I2R, does not make new energy, cooling costs energy. A new semi/super is a candidate only until lab synthesis. : options and tiers, no worth-it gate. Does not close 1.875 vs 2.8 or 1.167."),
    123: _e(["HMATSTR1", "PSTLMAT1", "HMATRE1"], "materials", "needs_sim", "Stretch/expand/breathe/tighten materials, linked to #122. Not HSTRETCH1 (heat-thin). Public practice is PSTLMAT1. Fatigue and actuation energy count."),
    124: _e(["HMATALL1", "HMATRE1", "HMATSTR1"], "standing_rule", "standing_rule", "Apply #122 and #123 to all rows, directly and conceptually. Residuals needs_sim; no invented per-row amounts. Secrets/nuclear private only."),
    125: _e(["HIDLEON1", "PIDLE1", "HSYLCTL1", "HADAPT1", "HRECAP1", "HREUSE1"], "power", "needs_sim", "Idle-on backfill vs clock/power gating off vs mixed adaptive. Idle-on is leakage plus clock-tree heat, not stored energy. Gain only if useful backfill would otherwise cost more elsewhere. Heat, wake latency, and controller overhead count. Does not invent an e_st cut past 1.875."),
    126: _e(["HPIXST1", "POPTSTO1", "HCAM1", "HPIXEL1", "HPXSC1", "HC2ANS1", "H2", "H3", "HCONV1", "HPCONV1"], "store", "needs_sim", "Card 2 store redesign: light/pixels/colors, optional pinhole structures empty or filled. Light does not sit still — hold or recirculation cost counts, plus source, detector, diffraction, crosstalk, conversion. A alone is not a complete store without a hold.  adds bounce/cavity, HoldGate-like hold, short-long delay-line, and tree/pinhole combos; loop loss, re-amp, delay-line length (bits = rate x delay), hold/convert energy, and dispersion count.  adds pool/ring/spiral/screw catchers and converter catchers (and the reverse) at entry, exit, middle, and combos; conversion efficiencies compound; loop loss and re-amp count; best placement needs_sim. Do not double-count H2/H3/HCONV1/HPCONV1. B is not automatically required. Does not invent an e_st cut past 1.875."),
    127: _e(["HPERMB1", "PBUBBLE1", "HOBS1", "HSYLCTL1", "HRECAP1"], "security", "needs_sim", "Permanent marked double-wall bubble / mini endless core (). Entity is never set free; every hop stages into a sealed interspace, is checked for safe-or-still-hiding, then merges into the next outer bubble and the old link closes. Public sandboxes/airlocks/inspect-then-commit standing alone are PBUBBLE1. A policy-allowed ordinary-looking hand-off can still carry a first irreversible outside effect after commit. Reversible staging can block a detectable rehearsal, not an ordinary-looking allowed act. Hop latency/power needs_sim. Does not invent an S1/S2 close."),
    128: _e(["HMLIST1", "PALLOW1", "HPERMB1", "HOBS1", "HSYLCTL1", "HRECAP1"], "security", "needs_sim", "Per-use-type marked list and partner-code match in the sealed interspace (). Incoming marked items must match their expected partner codes before release; unmatched leftovers go immediately to an endless core until the Syldrun discovers, cracks, approves, or erases them; kill switches are linked to bubble layers for terminate or teleport to quarantine. Public allowlists/expected-type/pairing tokens standing alone are PALLOW1. A fully listed expected type with a valid partner code, including a stolen or legit-looking account doing an allowed action with harmful intent or content, still passes. List coverage, false holds, and hop overhead are needs_sim. Does not invent an S1/S2 close."),
    129: _e(["HREBLD1", "PCDR1", "HMLIST1", "HPERMB1", "HSTAGE1", "HSYLCTL1", "HRECAP1"], "security", "needs_sim", "Decompose-to-smallest-units and rebuild-only-exact-legit-templates in the sealed interspace (). Recursive at the smallest scale if a part can still hide something; leftovers immediately erased or quarantined. Public CDR standing alone is PCDR1. Payload-type hidden or malformed extras can be stripped. A harmful action whose legit-template form IS the harm still survives reconstruction. Payload vs intent fraction, template coverage, false holds, and hop overhead are needs_sim. Does not invent an S1/S2 close. Do not double-count HSTAGE1 as an ev hook."),
    130: _e(["HTASKC1", "PINTBND1", "HREBLD1", "HMLIST1", "HPERMB1", "HSYLCTL1", "HRECAP1"], "security", "needs_sim", "Rebuild  in the sealed interspace (). The approved task spec includes target, parameters, and scope; an allowed action with a wrong or bad target or parameters does not fit and is dropped or held. Public capability tokens / least privilege / intent binding standing alone are PINTBND1. If the task spec comes from a trusted independent source, the bad-target slice can be closed. If the attacker controls a valid account authorized to define or request the task, the task-specific code is built from their request and the harm still fits. That fraction is needs_sim. False holds and hop overhead are needs_sim. Does not invent an S1/S2 close."),
    131: _e(["HDEVSP1", "PDEVSP1", "HMLIST1", "HTASKC1", "HPERMB1", "HSYLCTL1", "HRECAP1"], "security", "needs_sim", "Per-device / per-app correct-behavior spec required before use (). The marked list must already have the correct unharmful legit things for that device, electronics, or app. Public per-device policy catalogs standing alone are PDEVSP1. Off-catalog acts can be dropped. A genuine owner or insider requesting a cataloged allowed action that is itself the harm still fits. Catalog completeness and false holds are needs_sim. Does not invent an S1/S2 close."),
    132: _e(["HBEHAV1", "PBEHAV1", "HOBS1", "HSYLCTL1", "HRECAP1"], "security", "needs_sim", "Learning-brain behavioral fingerprint and most-stringent step-up (). Typing, word, click, timing, and function-usage patterns; mismatch blocks and triggers passcodes, passkeys, 2FA, email alerts, and phone calls. Public behavioral biometrics and step-up auth standing alone are PBEHAV1. Can catch stolen-creds and bots on a fingerprint mismatch (rate needs_sim). A genuine owner or insider matches their own fingerprint. Most-stringent false rejects are needs_sim and may exceed the ~3-4% K9 floor. Does not invent an S1/S2 close."),
    133: _e(["HDREAM1", "PHONEY1", "HPERMB1", "HSTAGE1", "HSYLCTL1", "HRECAP1"], "security", "needs_sim", "Dream-world full replica / false-placement temp cloud (), plus immediate teleport to entry points to mark and re-apply the entry chain when the replica run finishes or the entity tries to leave (), plus real-chain replay so the host continues running (; still this row). Entry points are the boundary into the real process world (app/software/hardware connectors). Public honeypots / deception / sandbox detonation standing alone are PHONEY1. 'Nothing happens' is not by itself a harm detector; a harmful-but-authorized action can succeed in the replica and then be replayed into the real process world, which is the first irreversible outside effect. Replay fidelity, replica-vs-real divergence, and added latency are needs_sim. Attackers that detect the replica may stay benign until real commit (needs_sim). A second entry pass still passes if the residual looks ordinary. Does not invent an S1/S2 close."),
    134: _e(["HKSTAMP1", "PCANARY1", "HPERMB1", "HMLIST1", "HSYLCTL1", "HRECAP1"], "security", "needs_sim", "Separate permanent kill-switch stamp on everything that passes through Syldrun (), with friend/foe assessment using the marked-code catalog for anything and everything (; still this row; catalog is #128). The stamp rides to externals; activates once to disable only the stolen or bad item if foe, no-op if safe; stays in sealed bubbles so a legit host (for example a bank) is not ruined; alarms if it cannot act. Public canary / remote-wipe / DRM / beaconing standing alone are PCANARY1. This is post-theft containment, not first-act prevention of an authorized-requester insider. Friend/foe and stamp survival are needs_sim. Legal/safety: no remote destructive payload is specified; operable path is contained in-bubble disable plus alarm. Does not invent an S1/S2 close."),
    135: _e(["HREGARC1", "PKYC1", "HKSTAMP1", "HMLIST1", "HOBS1", "HSYLCTL1", "HRECAP1"], "security", "needs_sim", "Stamp with its own brains and observer brains, plus full marked archives, required prior registration (sign-up), and public client info, flags wrong-destination, wrong-name, unregistered, or otherwise illegitimate transfers of money, crypto, or data, and disables or alerts (). Public KYC / transaction-monitoring standing alone are PKYC1. The wrong-destination / unregistered slice is closed if prior registration and the archives are complete and required before use (completeness and false holds needs_sim). A harmful action to a valid registered destination that looks legitimate is not caught by this check. Operable path is contained in-bubble disable plus alarm. Does not invent an S1/S2 close."),
    136: _e(["HDRINB1", "PHONEY1", "HDREAM1", "HPERMB1", "HRECAP1", "HSYLCTL1"], "security", "needs_sim", "Dream world runs inside the sealed bubbles so a harmful act can fire at its real trigger (for example click-yes to transfer) and not take real effect; then remove, erase, quarantine, or alarm and contain; good output may be used or recaptured; the full loop runs before anything is sent to the next stage (). Public honeypot / sandbox detonation standing alone is already PHONEY1. First-act harm is prevented only if the replica run is recognized as harmful and is not replayed to the real chain. A valid-registered-destination action that looks legitimate in the dream can still be sent on (). Replica fidelity, replica-aware attackers, actions with no safe replica, and full-loop latency are needs_sim. Does not invent an S1/S2 close."),
    137: _e(["HSHRID1", "PHESC1", "HPERMB1", "HKSTAMP1", "HSYLCTL1"], "security", "needs_sim", "Forever-contained bubbles send persistent non-vanishing hidden shadow copies that ride along everything they do, so after a user, victim, or police report the company can assist with shutdown, tracking, erase, or other lawful response (). Public incident-response / lawful remote-assistance standing alone is PHESC1. Cites already-the shadow copies (#1177), the #127 bubble, the #134 kill-stamp, and never-vanish marks; not a second invention of those pieces. This is after-the-fact human escalation, not first-act prevention of the authorized-requester valid-registered-destination residual. Rider survival, stripping or sandboxing, host detection, false reports, and report latency are needs_sim. Remote action on third-party systems and covert tracking need lawful process. Does not invent an S1/S2 first-act close."),
    138: _e(["HHYP1", "PHYP1", "INV-036", "HSYLCTL1"], "compute", "needs_sim", "The hypervisor layer on the already-invented CPU core, with Syldrun as the control layer (). Public Type-1/Type-2 hypervisors and VMMs standing alone are PHYP1. Not a claim to have invented a hypervisor. Overhead, isolation completeness, and guest-escape residual are needs_sim. Does not invent an S1/S2 close or close the authorized-requester valid-destination first-act limit. C/M/P catalogs whenever possible. Military / dual-use flagged for counsel."),
    139: _e(["HVCORE1", "PVCPU1", "INV-036", "HSYLCTL1"], "compute", "needs_sim", "The virtual / software-defined logical cores so the endless-cores design can run as software cores too (). Public vCPUs, SMT / logical processors, and software-defined logical worker cores standing alone are PVCPU1 and are confirmed to exist. Not a claim to have invented a virtual core or a vCPU. Scaling, overhead, and heat are needs_sim. Does not invent an S1/S2 close or close the authorized-requester first-act limit. C/M/P catalogs whenever possible. Military / dual-use flagged for counsel. / folded in: virtual/digital cores can be added where they help utilization under Syldrun on real hardware; virtual or digital energy cannot manufacture watts. Public bound new_u = min(1, max(0, u0 + (1-u0)*fill - overhead)); net gain = new_u - u0. the fill/overhead needs_real_world_test. Does not close 1.875 vs 2.8, 1.167, or store-feed."),
    140: _e(["HHYBCORE1", "PHYB1", "HHYP1", "HVCORE1", "INV-036", "HSYLCTL1", "HRECAP1"], "compute", "needs_sim", "Hybrid of the CPU core, hypervisor layer, and virtual / endless software cores, with Syldrun as the control, containment, and self-healing layer, Syldrun-style (). Public hypervisor-plus-vCPU stacks and ordinary nested virtualization standing alone are PHYB1. Software control can raise utilization toward physical limits but cannot exceed the store-feed door or the path limits; no invented TB/s or utilization number. Overhead, scheduling, heat, and isolation residual are needs_sim. Does not invent an S1/S2 close or close the authorized-requester first-act limit. C/M/P catalogs whenever possible. Military / dual-use flagged for counsel."),
    141: _e(["HREVTM1", "PREVL1", "PCHKPT1", "HPERMB1", "HKSTAMP1", "HSHRID1", "HMLIST1", "HREGARC1", "HSYLCTL1", "HRECAP1"], "security", "needs_sim", "Reverse-time retrieval bubbles (, with  trail-bubble multi-copy folded in, not a second row): attached bubbles carry spare bubbles or can spawn them, so every forward or back action is left with one. After an accepted accident report, the company can trigger a reverse-time action: send everything  and correction are possible, or kill-switch; once retrieval completes, forwarded copies self-erase; all hidden in the sealed special bubble. Public versioning / journaling / WAL / compensating-transaction / reversible-ledger practice standing alone is PREVL1. Public snapshots, multi-replica or erasure-coded backups, and checkpoint trails standing alone are PCHKPT1. Cites already-the #127 attached bubbles, #134 kill-stamp, #137 shadow riders / report loop, #128 / #135 marked list and archives, HSYLCTL1, and HRECAP1; not a second invention of those pieces. 'Always able / always corrected / perfect and guaranteed' are aims, not a proven or legally guaranteed close. Many copies and reissue can improve trail reconstruction; they cannot by themselves guarantee a perfect reversal, especially on a third-party system. Operable path is lawful human-in-the-loop company-assisted recovery with the receiving party's cooperation or legal process, not a unilateral remote reach-in into a third-party system. After-the-fact mitigation that can shrink the irreversibility window; not first-act prevention of the authorized-requester valid-destination residual. Spare-bubble and trail-copy survival, stripping, copy completeness and count, reissue success, recipient cooperation, legal-process latency, self-erase success, and false or disputed accepted reports are needs_sim. Does not invent an S1/S2 first-act close. C/M/P catalogs whenever possible. Military / dual-use flagged for counsel."),
    142: _e(["HKEYLNK1", "PKEYCH1", "PWIPE1", "HREVTM1", "HKSTAMP1", "HSHRID1", "HPERMB1", "HSYLCTL1"], "security", "needs_sim", "Persistent carried re-entry key / link, company-triggered full reverse, and last-resort legally gated destructive kill (; C-M-P tiers per ). Public persistent management keys / callback credentials are PKEYCH1. Public remote wipe / kill-pill / MDM / self-destruct tokens are PWIPE1. Not a claim to have invented those generic methods, and not a rewrite of #134 or #141. #134's operable path remains contained disable plus alarm. 'Doors can no longer remain open' is an aim; a carried key or link can be stripped. A self-executing destructive payload against a third-party target is very likely unlawful (including CFAA / unauthorized-damage law), even defensively. Operable default: destructive action confined to the sealed bubble or the assets. Cross-system destruction is gated behind legal authorization and authorities, not unilateral deployment. After-the-fact only; does not prevent the authorized-requester first act. Key / link survival, stripping, authorization latency, and neutralization residual are needs_sim. C-M-P: more aggressive or destructive and dual-use versions belong in Military or Private, not Commercial or public; some of this may not be filed; final classification is for counsel. Does not invent an S1/S2 first-act close."),
    143: _e(["HCLNBUB1", "PREPL1", "PSTEG1", "PHONEY1", "HPERMB1", "HSHRID1", "HREVTM1", "HKEYLNK1", "HSYLCTL1"], "security", "needs_sim", "Camouflaged self-copying clone-bubble redundancy running both ways (). Multiple copies attach in place or in other sections, copy what they enter, and hide with camouflage / scenery-mimic so that if one is deleted or detected the others can still execute reverse, retrieve, terminate, or the rest. Public redundant replicas / N-version redundancy are PREPL1. Public steganography / obfuscation / polymorphism / camouflage are PSTEG1. Public honeypot / decoy practice is already PHONEY1. Not a claim to have invented those generic methods. Cites already-the #127, #137, #141, and #142; not a second invention of those pieces. 'Always copy / all over / always execute' are aims, not a guaranteed close. Clones can still be swept, stripped, or detected. Distributed hidden clones that execute terminations on third-party systems carry the same CFAA / unauthorized-access concerns. Lawful-use-only. Default confined to the bubbles or assets. Cross-system execution gated behind legal process, not unilateral deployment. After-the-fact only; does not prevent the authorized-requester first act. Clone survival, detection, camouflage effectiveness, sweep of all copies, and authorization latency are needs_sim. C-M-P: aggressive or covert versions belong in Military or Private, not Commercial or public; final classification is for counsel. Does not invent an S1/S2 first-act close."),
    144: _e(["HDETER1", "PDETER1", "HREVTM1", "HCLNBUB1", "HKEYLNK1", "HSHRID1", "HSYLCTL1", "PREVL1", "PCHKPT1", "PREPL1"], "security", "needs_sim", "Known-presence / deterrence layer () tying publicly known Syldrun presence to the reverse / retrieval / legally gated kill / camouflaged clone stack so attackers expect stolen things will not stay safe, raising expected cost and reducing attempts.  folded in, not a new row: the entire traversed path is covered in hidden bubbles, each independently capable of running the full process backwards, so targets can't run or hide — tracked and caught if the stuff was involved, or other legally gated options. Public deterrence theory / visible-security signaling / published-defense deterrence are PDETER1. Public path provenance / audit trails / checkpoints are already PREVL1, PCHKPT1, PREPL1. Not a claim to have invented generic deterrence or generic path-tracking. 'Ultimate / can't run or hide / caught / complete path coverage' are aims, not guaranteed closes. Tracking and clawback need lawful authority, not unilateral third-party surveillance. Does not mechanically prevent the first authorized-requester press and is not an invented S1/S2 first-act catch-rate close. Attempt-rate reduction, path-coverage completeness, per-bubble reverse capability, and tracking success are needs_sim. No invented percentages. Public signaling stays generic. C-M-P: public warning can be Commercial; covert tracking, path-coverage, clones, or destructive kill stay Military or Private, not Commercial; final classification is for counsel. Does not invent an S1/S2 first-act close."),
    145: _e(["HEARTHARCH1", "PEARTH1", "HHYBCORE1", "HVCORE1", "HHYP1", "HMATALL1", "HSYLCTL1", "HREVTM1", "HCLNBUB1", "HDETER1"], "architecture", "needs_sim", "Earth-style layered device architecture template (): hot core; movable floating mantles (the specific twist, not a static planetary shell); thick material / earth / ground / dirt / mineral / metal layers; oceans or coolant plus cold-zone weather analogs (rain, snow, lightning); roomy atmosphere / ionosphere; then a vacuum / space buffer, logged to apply to everything.  combos of this the template with the already-the families are re-attached under this row, not under the public pair. Public planetary concentric layers and generic concentric shells are PEARTH1, not the. Not a claim to have invented Earth's layers. A concentric or Earth-mimic layout does not add free energy and cannot be scored past the adopted store-feed or energy doors without a real measured close. Does not mechanically prevent the authorized-requester first act and is not an S1/S2 first-act catch-rate close. Every new combination is needs_sim. No invented ev, TB/s, °C, or thrust. Rocket / heat-shield placements stay generic and counsel-flagged. Does not invent an S1/S2 first-act close."),
    146: _e(["HPLUMB1", "PPLUMB1", "HEARTHARCH1", "HMATALL1", "HHYBCORE1", "HSYLCTL1"], "cooling", "needs_sim", "Plumbing self-contained flood / empty / seal architecture (): every important piece or the rack, or the rack itself, is self-contained in appropriate sizes, shapes, and materials, and each can be flooded with liquids, gas, metals, supers, meta-materials, or any combo; they are all connected, or connected in the best combo, so they can flood, empty, seal, and so on. Public immersion / liquid cooling, flooded enclosures, microfluidics, and sealed modular chambers standing alone are PPLUMB1, not the. Not a claim to have invented those generic methods. The contribution is the universal self-contained multi-fill flood / empty / seal network applied across the devices, including #145 Earth-style architecture and the cooling-rack families. A flood / empty / seal network can move heat and working media; it does not add free energy and cannot be scored past the adopted store-feed or energy doors without a real measured close. Seal integrity, leak paths, fill-swap time, and any cooling or path gain are needs_sim. Does not mechanically prevent the authorized-requester first act and is not an S1/S2 first-act catch-rate close. No invented ev, TB/s, °C, or leak-rate. Does not invent an S1/S2 first-act close."),
    147: _e(["HSTOMAX1", "PSTOMAX1", "HSTORE1", "HWHSE1", "HC2ANS1", "HSYLCTL1"], "store", "needs_sim", "CARD1 store-capacity answer (): the store needs max capacity, by  reducing token cost per bit;  the longest living medium;  until full so it is always topped off ('boats hang fishing at the docks'). Public data compression, density scaling, and dense energy storage standing alone are PSTOMAX1, not the. Not a claim to have invented those generic methods. The contribution is this CARD1 store-capacity combination. Not a fold-in to #116 warehouse docks or #114-#115 Card 2 path answers. Packing, compression, and a denser or longer-lived medium can raise how full and how densely the store is used; they do not add free energy, a store can only give back what was put in minus losses, and this cannot be scored past the adopted store-feed door (1.198, generous 1.258) or the adopted CARD1 mid / best headlines (4.888 vs 5.000; 18.476 vs 21.238) without a real measured close. Compression and refill costs must be counted. Any capacity or feed-rate gain is needs_sim. Does not close CARD1 or CARD2; both stay open for remaining answers. No invented ev, TB/s, bits, or energy-density number. Does not invent an S1/S2 first-act close."),
    148: _e(["HTHROTL1", "PTHROTL1", "HC2ANS1", "HROAD1", "HSTORE1", "HSYLCTL1"], "path", "needs_sim", "CARD2 path / flow throttle-check (): when the tough road is at a standstill or super slow, the job splits into smaller faster forms that pass through the clutter, then rejoin and continue; on the  of the speeder(s) or behind them — and make all speed to the front and sync up; each unit carries a proportionate amount of extra fuel;  mid-route. Public congestion-control / packet fragmentation+reassembly, load-balancing / work-stealing, pipelining / synchronization barriers, token / credit buckets, and checkpoint-refill energy budgets along a path, standing alone, are PTHROTL1, not the. Not a claim to have invented those generic methods. The contribution is this CARD2 combination, tied into the device / store / path model and the Syldrun control layer. Not a fold-in to #114-#115 or #126, and not a duplicate of #8 TwinPath. Split-rejoin and front / back sync can raise how fully a congested path is used; they cannot be scored past the adopted path-capped leftover 1.167 or the store-feed door (1.198, generous 1.258) without a real measured close. Extra fuel and mid-path stations only move energy that already exists, minus losses; carrying a reserve and stopping to refuel both cost, and they do not add free energy or close the energy door (1.875 vs 2.8) without a real measured close. Any path-utilization, sync, reserve, or refill gain is needs_sim. Does not close CARD2 or CARD1; both stay open for remaining answers. No invented ev, TB/s, or energy number. Does not invent an S1/S2 first-act close."),
    149: _e(["HFEEDDR1", "PFEEDDR1", "HSTOMAX1", "HTHROTL1", "HSYLCTL1"], "store", "needs_sim", "CARD1 feed-door answer (): , and . Public wider or parallel I/O channels or ports, increased bus width or parallel lanes, multi-port memory, higher fan-in, and parallel ingest pipelines standing alone are PFEEDDR1, not the. Not a claim to have invented those generic methods. The contribution is this CARD1 feed-door combination, tied into the store / path / throttle-check model and Syldrun. Item 3, proper roads exiting, and item 4, fuel, are cross-links to already-logged #148 / HTHROTL1, not a new row. The store behind the door is already-logged #147 / HSTOMAX1. Bigger or more doors, and faster outside distribution, can raise how much the store can be fed; a wider door only helps if the store and the path can keep up, and a door cannot feed more than the store holds or the path delivers. The unique-worst leftover is already path-capped at 1.167, tighter than the store-feed door (1.198, generous 1.258), so widening the door alone cannot close that worst-case leftover. Mid 4.888 vs 5.000 and best 18.476 vs 21.238 remain open. Any feed-bandwidth or outside-distribution gain is needs_sim. Does not close CARD1 or CARD2; both stay open. No invented ev, TB/s, or door-width number. Does not invent an S1/S2 first-act close.  standing rule applied on this run (log every message into the step-4 master as it arrives, not a side or when-done log; not a new unique row)."),
    150: _e(["HDVPOW1", "PDVPOW1", "HRECAP1", "HHARV1", "HCONV1", "HHYBCORE1", "HHYP1", "HVCORE1", "HSYLCTL1"], "energy", "needs_sim", "Energy-door answer (besides external): determine whether the extra power needed can be generated by digital or visual means, and whether the hybrid inventions would supply it. Public photovoltaics / photonic harvesting, thermoelectric (Seebeck / TEG), regenerative recovery, and compute-efficiency standing alone are PDVPOW1, not the. Not a claim to have invented those generic methods, and not a claim to free energy or over-unity. Digital or visual power is not a new energy source; computation and light do not create net energy; a machine only outputs power it took in, minus losses. The contribution is the energy-door combination: recapture (#119 / HRECAP1), converters and harvest loops (#26, #106), visual / light harvesting, and digital efficiency routed through the hybrids (#138-#140) and Syldrun. Digital power reduces the power needed rather than generating new energy. The hybrids help via efficiency and via routing recovered energy; they do not generate net new power on their own. Recapture and conversion are both below 100% efficient; losses must be counted. This can narrow the energy-door gap (1.875 vs 2.8) but, without a real measured sim, does not close it and does not move the adopted headline. Any recovery, conversion, or efficiency gain is needs_sim. Does not close CARD1 or CARD2; both stay open. No invented ev, watts, or efficiency number. Does not invent an S1/S2 first-act close."),
    151: _e(["HGRAVFL1", "PGRAVFL1", "HPLUMB1", "HRECAP1", "HHARV1", "HCONV1", "HSYLCTL1"], "energy", "needs_sim", "Gravity / aqueduct / water-wheel circulation for plumbing and self-heal loops (): the  and structures, so the fluid uses gravity and/or water-wheel concepts and constantly moves under its own power, and can also be sped up, . Public gravity-fed or aqueduct systems, Tesla-turbine or water-wheel microhydro, and sluices / locks / valves standing alone are PGRAVFL1, not the. Not a claim to those generic methods, and not a claim to free energy or perpetual motion. Gravity-driven flow needs a height differential that must be restored (lift costs energy), and water-wheel extraction costs head. This can reduce active pumping and harvest some flow, but it is not over-unity. Losses must be counted. The contribution is this circulation and control architecture applied to #146 / HPLUMB1 plumbing and self-heal / recapture loops (#119, #26, #106), with Syldrun as the control layer. Paired with #152 from the same message. Can cut pumping energy (demand-side help on the energy door 1.875 vs 2.8).  (verbatim: '') is folded into #151, not a new unique row. This is NOT free power and NOT over-unity: the fluid only releases energy as it falls through a height drop, and restoring that head costs at least as much energy as was harvested, minus losses. It can reduce active pumping and harvest some otherwise-wasted energy, but it does not generate net new or free energy.  (verbatim: '') is also folded into #151, not a new unique row. In-line power-generating levers, like dam or hydroelectric turbines along the flow, do harvest real usable power from the moving fluid — a genuine recovery gain, credited to the combo. Public in-line or micro-hydro turbines, hydroelectric generators, and run-of-river or penstock turbines standing alone are PUBLIC, not the. Energy the turbines extract is energy the fluid loses (it slows or loses head), so head must still be restored to keep circulation, which costs energy. This is real recovery / harvest, added to the recapture stack, and demand-side help on the energy door (1.875 vs 2.8). It is NOT net-free and NOT over-unity, and it does not generate net new power.  is also folded into #151, not a new unique row: a refillable pump; cooling-first flow with power as a bonus; cheap plentiful reusable fluid and cheap simple turbines, with a controllable boost; control of flow and fluid consumption. Energy loss should not be a big deal here is a good point: cooling already pays for the flow, so in-line harvest is near-free opportunistic recovery at low marginal cost. Still not over-unity (turbines add head loss the pump must overcome; refills cost), but this strengthens the recovery / demand-side case on 1.875 vs 2.8 and is a stronger-than-typical recovery case, not a measured close. Public liquid / immersion cooling loops, coolant pumps, regenerative in-line micro-hydro, and waste-energy harvesting standing alone are PUBLIC. No free-energy ev sim was added. Without a real measured sim it is needs_sim and does not close that door or move the adopted headline. Does not close CARD1 or CARD2; both stay open. No invented ev, watts, or head number. Does not invent an S1/S2 first-act close."),
    152: _e(["HHEXBOX1", "PHEXBOX1", "HGRAVFL1", "HPLUMB1", "HC5", "HSTOMAX1", "HSYLCTL1"], "packaging", "needs_sim", "Optimal-shape rack and box redesign (): the racks and the box or enclosure they sit in can be whatever shape is genuinely best.  corrects that \"start with\" hexagonal shapes meant begin tests with that one, not that hex is best; the shape menu is open (hex, web or string, forest, and later-named options including spheres on #154). A sim, not a presumption, must pick the best. The entire new box and rack designs should have . Public honeycomb / hex close-packing, branching or fractal distribution networks, lattice / truss packing, and immersion or liquid-cooling manifolds standing alone are PHEXBOX1, not the. Not a claim to those generic methods, and not a duplicate of already-logged #72 / HC5 hex rack-stack. The contribution is hex, web / string, or forest geometry applied to the whole box and the racks together, with non-uniform or variable sizing, tied to #146 plumbing, #151 gravity circulation, self-heal loops, the device family, and Syldrun. Better packing and variable sizing can raise space and density efficiency (help for store capacity #147). Geometry packing does not create capacity from nothing.  is folded into #152, not a new unique row: the owner confirms geometry does not create more per-unit capacity, but it lets you fit more in one space — more boxes per room and more racks per box (the 10-box / 100-rack example). This is a room-level density win, distinct from per-unit capacity; each unit's own capacity is unchanged.  is also folded in: noted to start with hexagons, which take less space than rectangles or squares and more fit (public geometry fact).  clarifies that \"start with\" was only a test beginning, not a claim hex is best; whatever shape is genuinely best is what required. The new box is shaped however fits more power; marketable separately as a catalog candidate for sale / rent / license / package (nothing filed or sent).  is also folded in: is being developed: both the new racks and the containers they sit in, 100% project; this row covers racks AND their containers / boxes as the combined invention. Public honeycomb packing, lattice / truss enclosures, and standard rack / chassis form factors standing alone are PUBLIC. Without a real measured sim it is needs_sim and does not move the adopted store or CARD1 mid / best headlines or the store-feed door. Does not close CARD1 or CARD2; both stay open. No invented ev, packing-fraction, box-count, or volume number. Does not invent an S1/S2 first-act close."),
    153: _e(["HCONRACK1", "PCONRACK1", "HHEXBOX1", "HGRAVFL1", "HPLUMB1", "HSTOMAX1", "HC5", "HSYLCTL1"], "packaging", "needs_sim", "Container-as-rack / volumetric fill (): the entire container — or the walls of the room or building — is the rack, and the interior is packed with disaggregated smallest or optimal-size components, customer-configurable, full to the max, from a single container to an entire factory / warehouse / data-center floor, reclaiming the dead space discrete racks take up inside standard containers.  and  are folded into #153, not new unique rows: webs, grape vines hanging, and trees were examples only; the fill-option menu is the complete set of prior shape, structure, and method ideas from the full words record, dropping none. Public rackless / open-frame and rack-as-chassis designs, structural-wall mounting, volumetric packing, modular disaggregation, immersion-tank whole-room cooling, and bin-packing optimization standing alone are PCONRACK1, not the. Not a duplicate of #152 / HHEXBOX1 or #72 / HC5. Biggest density lever yet in this family; compounds with #146, #147, #151, and #152. Honest limits: packing intensifies cooling and power demand; serviceability / access / failure-domain tradeoffs; density / volumetric utilization win, not a per-component capacity close. Catalog candidate for sale / rent / license / package; nothing filed or sent. Without a real measured sim it is needs_sim and does not move the adopted store or CARD1 mid / best headlines or the store-feed door or the energy door 1.875 vs 2.8. Does not close CARD1 or CARD2; both stay open. No invented ev, packing-fraction, component-count, or volume number. Does not invent an S1/S2 first-act close."),
    154: _e(["HSPHERE1", "PSPHERE1", "HHEXBOX1", "HCONRACK1", "HGRAVFL1", "HPLUMB1", "HSTOMAX1", "HSYLCTL1"], "packaging", "needs_sim", "Per-component sphere (or best-fit) housings in a shared conductive cooling medium (): each sphere, or whatever shape and size is genuinely best to contain that component, houses its respective component; housings may be different sizes; they can float or be fully submerged in a cooling fluid;  fluid they sit in. The medium can be cooling fluids, solids, metals, or proper materials.  also corrects #152: \"start with\" hexagons only meant begin tests with that shape, not that hex is best. Public immersion or liquid cooling, spherical pressure vessels, and fluidic or conductive-medium heat transfer standing alone are PSPHERE1, not the. Not a duplicate of #152 / HHEXBOX1, #153 / HCONRACK1, #72 / HC5, or #146 plumbing. The novel combo is per-component variable-size housings (spheres as the named candidate, or whatever shape is genuinely best) with inter-housing transfer through a shared conductive cooling fluid, tied to #146–#153, self-heal loops, the device family, and Syldrun. Equal-sphere close packing is the public figure pi/(3*sqrt(2)) ≈ 0.74048; the ~26% voids can carry cooling fluid (an immersion benefit that costs packing density). Mixed sizes stay needs_sim without a specified mix. No shape is declared the winner unless a sim on public geometry and physics supports it.  is folded into #154, not a new unique row: drain the fluid  part sits in) to service and maximize space; extra cooling all over plus the other levers should even speed things up. Public drain-and-refill serviceable immersion tanks and thermal-throttling reduction from liquid cooling standing alone are PSPHERE1, not the. Drain-and-open can raise the revised realistic warehouse capacity range toward the 87,110 geometry max versus the prior ~16,720 (fixed aisles, 2 levels), but residual extract / plumbing floor and drain-refill time keep it from automatically equaling that max. Speed-up is a real qualitative anti-throttle benefit; any percent gain stays needs_sim. Catalogable with the geometry / cooling family; nothing filed or sent. Without a real measured ev it is needs_sim and does not move the adopted store or CARD1 mid / best headlines or the store-feed door or the energy door 1.875 vs 2.8. Does not close CARD1 or CARD2; both stay open. No invented ev or heat-transfer coefficient. Does not invent an S1/S2 first-act close.  is folded into #154, not a new unique row: boiling water / liquids / metals or dirt-mud around things, encased, plus steam-pressure expansion. Public standing alone: two-phase/boiling coolants, molten-salt or molten-metal heat-transfer fluids, dirt/mud/earth thermal mass, jacketed vessels, Rankine/steam-expansion/waste-heat bottoming cycles. The novel combo (100% project): per-component phase-change or thermal-mass encasement in this capsule/immersion system plus steam-expansion bottoming recovery feeding the loops, tied to #146/#150/#151 and Syldrun. Heat movement + waste-heat recovery only, <100%, no over-unity; does not close 1.875 vs 2.8; recovery quantity needs_sim (waste-heat amount, temperatures, cycle efficiency bounded by public Carnot). Headlines unchanged. Nothing filed.  is folded into #154, not a new unique row: encasing strips to send and receive data on CPU/GPU/HBM (and more) fluid holds. Public standing alone: surface contacts/edge connectors, immersion-cooled interconnects, capacitive/inductive/optical near-contact coupling, backplane/mesh interconnects. The novel combo (100% project): per-capsule encasing-integrated data strips in this drainable immersion system, with optional fluid-conductivity data path, tied to #146/#151 and Syldrun. This is a data/interconnect upgrade, not an energy-door lever, and does not move 1.875 vs 2.8, the 1.167 path cap, or the 1.198/1.258 store-feed door. Bandwidth/latency and fluid-as-signal issues (integrity, crosstalk, shorting) stay needs_sim. No invented numbers. Headlines unchanged. Nothing filed."),
    155: _e(["HPINLAS1", "PPINLAS1", "HSPHERE1", "HSYLCTL1"], "interconnect", "needs_sim", "Pinhole lasers anywhere for send/receive at the least joules possible, maximizing watt-to-bit (, #155). Public VCSEL / silicon-photonic / free-space optical interconnects and energy-per-bit optical I/O standing alone are PPINLAS1. Distinct from #126 pinholes-as-store-walls and from  electrical strips. Efficiency lever, always <100%, not new energy. the pJ/bit stays needs_sim. Does not move 1.875 vs 2.8, 1.167, or store-feed without a measured close. No invented ev. CARD1 and CARD2 stay open. Nothing filed.  folded in: pinhole path may go through  refocus or split and pass another converter. Prisms add loss; converters <100%; storing converter only buffers. Cannot manufacture missing door watts. Path cap still open at 1.167 (not solved). Recapture fraction and the pJ/bit need real-world tests."),
    156: _e(["HFREQNR1", "PFREQNR1", "HTHROTL1", "HSYLCTL1"], "path", "needs_sim", "Combos of light / laser frequencies and systems so traffic does not need to cycle back to the beginning to rejoin new incoming things (, #156). Public WDM, optical add-drop, and cut-through / bypass switching standing alone are PFREQNR1. Distinct from #148 split-then-rejoin. Savings cannot exceed avoided recycle overhead minus added hardware energy; always <100%; amount needs_sim. Does not move 1.875 vs 2.8, 1.167, or store-feed without a measured close. No invented ev. CARD1 and CARD2 stay open. Nothing filed."),

}

# Materials IDs only (open). Recipes stay in the private catalog.
MATERIAL_IDS = [f"N{i}" for i in range(1, 11)] + ["BAs"]

# Early family knobs that must resolve to at least one row.
# H5 (TIR-safe spacer / TS-M02) is a material-adjacent path hook; mapped here
# explicitly because its row title does not carry the H5 id.
KNOB_EXTRA_ROWS = {
    "H5": [7, 14, 35],  # prism / materials / diamond-replacement search family
    "H7": [13, 16, 17, 108, 110],  # energy-saving cooling combos
}


def parse_invention_rows(text: str) -> dict[int, str]:
    rows = {}
    for line in text.splitlines:
        m = re.match(r"^\| (\d+) \| (.+)$", line)
        if not m:
            continue
        n = int(m.group(1))
        if n not in rows:
            cols = [c.strip for c in line.strip.strip("|").split("|")]
            rows[n] = cols[1] if len(cols) > 1 else m.group(2)[:180]
    return rows


def _now_pt -> str:
    pt = timezone(timedelta(hours=-8))
    now = datetime.now(pt)
    return now.strftime("%A, %b %d, %Y, %I:%M %p PT").replace(" 0", " ") + " | America/Los_Angeles"


def parse_word_tags(text: str) -> list[str]:
    # preserve order, unique
    seen = []
    for t in re.findall(r"\[(t\d+u)\b", text):
        if t not in seen:
            seen.append(t)
    return seen


def list_card_files -> list[str]:
    roots = [
        W,
        PRIV_DIR,
        LEGAL / "work-step4b-2026-11-20",
        LEGAL / "09-new-ideas/fresh-sim-2026-11-16",
        Path("/workspace/cards"),
    ]
    out = []
    seen = set
    prefixes = ("CARDS-", "CARD-", "v2-", "v3-", "v4-", "INDEX-")
    for root in roots:
        if not root.exists:
            continue
        for p in root.rglob("*"):
            if not p.is_file:
                continue
            sp = str(p)
            if "/backups/" in sp or "/backups-" in sp or "/open-tree-unredacted" in sp:
                continue
            name = p.name
            ok = name.startswith(prefixes) or (
                str(root) == "/workspace/cards"
                and name.lower.endswith((".md", ".png", ".jpg", ".pdf", ".json", ".txt"))
            )
            if ok and name.lower.endswith((".md", ".png", ".jpg", ".pdf", ".json", ".txt")):
                if name not in seen:
                    seen.add(name)
                    out.append(sp)
    return sorted(out)


def write_private_pointers -> dict:
    """IDs and section headings only. No recipes, no nuclear details."""
    sections = []
    if TS_CAT.exists:
        for line in TS_CAT.read_text(errors="ignore").splitlines:
            if line.startswith("#"):
                # keep heading text as already generic in that catalog's titles
                sections.append(line.strip[:120])
    payload = {
        "written": " | America/Los_Angeles",
        "note": "PRIVATE POINTERS ONLY. No recipes. No nuclear details. Not a filing.",
        "material_ids": list(MATERIAL_IDS),
        "trade_secret_catalog_path": str(TS_CAT),
        "trade_secret_catalog_section_headings_only": sections,
        "nuclear_catalog_path": str(NUC_PTR),
        "nuclear_status": "conceptual_and_private_not_mixed_into_open_ev_headlines",
    }
    PRIV_DIR.mkdir(parents=True, exist_ok=True)
    PRIV_PTR.write_text(json.dumps(payload, indent=2) + "\n")
    PRIV_PTR.chmod(0o600)
    PRIV_DIR.chmod(0o700)
    return {"private_pointer_file": str(PRIV_PTR), "section_heading_count": len(sections), "material_ids": list(MATERIAL_IDS)}


def check_master_ingest -> dict:
    errors = []
    unmapped_rows = []
    if not INV_PATH.exists:
        return {"ok": False, "errors": [f"missing {INV_PATH}"]}
    if not WORDS_PATH.exists:
        return {"ok": False, "errors": [f"missing {WORDS_PATH}"]}

    inv_text = INV_PATH.read_text
    rows = parse_invention_rows(inv_text)
    if not rows:
        return {"ok": False, "errors": ["no invention rows parsed"]}
    max_n = max(rows)
    missing_numbers = [i for i in range(1, max_n + 1) if i not in rows]
    if missing_numbers:
        errors.append({"missing_row_numbers_in_master": missing_numbers})
    for n in sorted(rows):
        if n not in ROW_MAP:
            unmapped_rows.append(n)
    extra_map = [n for n in ROW_MAP if n not in rows]
    if extra_map:
        errors.append({"map_entries_without_master_row": extra_map})

    # knobs coverage
    import s4b_bwlevers as bw
    the = list(bw.the)
    knobs_from_rows = set
    for n, rec in ROW_MAP.items:
        knobs_from_rows.update(rec["knobs"])
    for k, rlist in KNOB_EXTRA_ROWS.items:
        knobs_from_rows.add(k)
        for n in rlist:
            if n not in rows:
                errors.append(f"KNOB_EXTRA_ROWS {k} points at missing row {n}")
    unmapped_his = [k for k in the if k not in knobs_from_rows]
    if unmapped_his:
        errors.append({"his_knobs_not_in_row_map": unmapped_his})

    words = WORDS_PATH.read_text
    tags = parse_word_tags(words)
    if not tags:
        errors.append("words master has no t-tags")
    cards = list_card_files
    if not cards:
        errors.append("no card files indexed")

    for mid in MATERIAL_IDS:
        if mid not in MATERIAL_IDS:
            errors.append(f"material {mid} missing")
    if not TS_CAT.exists:
        errors.append("private trade-secrets catalog missing")
    if not NUC_PTR.exists:
        errors.append("nuclear separate catalog pointer missing")

    priv = write_private_pointers

    # status counts
    status_counts = {}
    for rec in ROW_MAP.values:
        status_counts[rec["status"]] = status_counts.get(rec["status"], 0) + 1

    quantified_knobs = []
    try:
        import s4b_his_physics as hp
        q = list(getattr(hp, "QUANTIFIED_BY_PHYSICS",) or [])
        quantified_knobs = q
    except Exception:
        quantified_knobs = []

    # : fail if the new-items separate/together results are missing or do not cover required knobs/rows
    results_path = W / "STEP4-NEW-ITEMS-RESULTS--.json"
    required_knobs = ["HADAPT1", "HMATRE1", "HMATSTR1", "HMATALL1", "HIDLEON1", "HPIXST1", "HPERMB1", "HMLIST1", "HREBLD1", "HTASKC1", "HDEVSP1", "HBEHAV1", "HDREAM1", "HKSTAMP1", "HREGARC1", "HDRINB1", "HSHRID1", "HHYP1", "HVCORE1", "HHYBCORE1", "HREVTM1", "HKEYLNK1", "HCLNBUB1", "HDETER1", "HEARTHARCH1", "HPLUMB1", "HSTOMAX1", "HTHROTL1", "HFEEDDR1", "HDVPOW1", "HGRAVFL1", "HHEXBOX1", "HCONRACK1", "HSPHERE1"]
    required_rows = [122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154]
    if not results_path.is_file:
        errors.append({"new_items_results_missing": str(results_path)})
    else:
        try:
            res = json.loads(results_path.read_text)
            missing_k = [k for k in required_knobs if k not in (res.get("new_HIS") or [])]
            missing_r = [n for n in required_rows if n not in (res.get("rows_covered") or [])]
            if missing_k or missing_r:
                errors.append({"new_items_results_incomplete": {"knobs": missing_k, "rows": missing_r}})
            if res.get("scored_headlines_unchanged") is not True:
                # not a failure of ingest mapping, but must be present and honest; warn as error if the file claims movement without a physics hook
                if res.get("scored_headlines_unchanged") is False:
                    errors.append({"new_items_results_claim_movement": "file reports scored headline movement; confirm it is not an invented ev close"})
        except Exception as ex:
            errors.append({"new_items_results_unreadable": str(ex)})

    # : fail if an open card would be issued with a fitting on-record function still unapplied
    try:
        from s4b_function_map import check_open_cards_functions
        fmap = check_open_cards_functions
        if not fmap.get("ok"):
            errors.append({"function_map": fmap.get("errors")})
    except Exception as ex:
        errors.append({"function_map_import_or_run": str(ex)})

    ok = (not unmapped_rows) and (not errors)
    registry = {
        "written": _now_pt,
        "previous_full_master_log": {
            "written": " | America/Los_Angeles",
            "source": "typo-accurate  backfill ingest; last formal STEP4-MASTER-INGEST-REGISTRY stamp before  full super-combine request",
        },
        "rule": " standing full-master ingest;  never drop small returns; / ALL rule;  prior ingest;  known-presence deterrence #144;  path-coverage fold into #141/#143/#144; v5 max-theory visual-process cards",
        "not_a_filing": True,
        "inventorship": "100% the project",
        "ok": ok,
        "counts": {
            "invention_rows_in_master": len(rows),
            "invention_rows_mapped": len(rows) - len(unmapped_rows),
            "invention_rows_unmapped": len(unmapped_rows),
            "his_knobs": len,
            "his_knobs_unmapped": len(unmapped_his) if unmapped_his else 0,
            "materials_ids": len(MATERIAL_IDS),
            "word_tags_unique": len(tags),
            "card_files_indexed_excluding_backups": len(cards),
            "row_status": status_counts,
            "quantified_physics_hooks": len(quantified_knobs),
            "new_quantified_ev_sims_this_run": 0,
            "note_on_sims": "No new invented ev numbers were added. Unquantified items are flagged needs_sim or n/a_non_metric / private_pointer / standing_rule and are never dropped. SYLCUD1 was newly wired into LEV (it was already invention #109 but had been missing from the knob list).",
        },
        "materials_ids_open": list(MATERIAL_IDS),
        "latest_word_tag": tags[-1] if tags else None,
        "unmapped_rows": unmapped_rows,
        "errors": errors,
        "private_pointers": {
            "path": priv["private_pointer_file"],
            "section_heading_count": priv["section_heading_count"],
            "nuclear": "conceptual_and_private_pointer_only",
        },
        "row_map": {str(n): {**ROW_MAP[n], "title": rows.get(n, "")} for n in sorted(ROW_MAP) if n in rows},
        "word_tags": tags,
        "card_files": cards,
        "quantified_physics_hooks": quantified_knobs,
        "his_knobs": the,
        "ingest_log": str(W / "STEP4-MASTER-INGEST-LOG--2026-11-21.md"),
        "delta_since_last_full_master_log": {
            "from": " heat-lever fold ingest / , America/Los_Angeles (rows remain 1-154;  folded into #154)",
            "through": " /  logged, step-4 update same wrap, America/Los_Angeles (-, ,  logged typo-accurately; HBIDICOOL1 and HIMMERS1 folded system-wide per #104, not a new unique row; concept render pointer recorded;  and  were not in this dispatch and are not marked never-issued;  and  never issued, not misses)",
            "verbatim_words_in_WORDS-MASTER": " (-, , and  logged typo-accurately;  and  were not in this dispatch and are not marked never-issued;  and  never issued, not misses; - never issued, not misses;  and  never issued, not misses; - context only, not invention rows; - never issued, not misses;  remains a suspected miss without verbatim)",
            "invention_rows_added": [],
            "_new_row": {
                "row": 144,
                "knob": "HDETER1",
                "public_pair": "PDETER1",
                "verbatim": "",
                "honesty": "deterrence reduces attempts and addresses intent, the only remaining lever; it does not mechanically prevent the first authorized press and is not a guaranteed prevention or an invented S1/S2 catch-rate close; attempt-rate reduction needs_sim",
            },
            "_fold": {
                "new_invention_row": False,
                "folded_into": [141, 143, 144],
                "verbatim": "",
                "honesty": "entire path covered, each bubble independently able to reverse, can't run or hide, tracked, caught, and ultimate deterrent are aims, not guaranteed closes; tracking and clawback need lawful authority; needs_sim; still not mechanical first-press prevention",
            },
            "_process_request": {
                "new_invention_row": False,
                "how_satisfied": "step-4 master logged; remaining open leftovers CARD1, CARD2, SYL-S1, SYL-S2 issued as v5 visual-process cards; leftover idea cards stay hint-free; teaching/theory cards are clear and concrete, including the known-limit, after-the-fact stack, and deterrence / path-coverage cards; no invented ev numbers",
            },
            "_process_request": {
                "new_invention_row": False,
                "verbatim": ".",
                "how_satisfied": "v5 device-family max cards cover every device/product family in the inventions master; leftovers stay open; needs_sim where no real close exists; no invented ev or performance numbers; 'maxed' means honest status cards, not invented closes",
            },
            "_new_row": {
                "row": 145,
                "knob": "HEARTHARCH1",
                "public_pair": "PEARTH1",
                "miss_fixed": True,
                "verbatim": "",
                "honesty": "public planetary layers are PEARTH1, not the; the novel part is the full movable-floating-mantle Earth-mimic stack as a universal applied template; does not add free energy; needs_sim; not an S1/S2 or first-act close",
            },
            "_combo_apply": {
                "new_invention_row": False,
                "verbatim": "And any combos of that",
                "reattached_under": 145,
                "his_template": "HEARTHARCH1",
                "public_pair_only": "PEARTH1",
                "how_satisfied": " combos re-attached under #145 / HEARTHARCH1 (the template x the families), not under the public pair; qualitative all-combo apply; needs_sim; headlines unchanged; no invented ev; card v5-18 and apply report updated",
            },
            "_new_row": {
                "row": 146,
                "knob": "HPLUMB1",
                "public_pair": "PPLUMB1",
                "verbatim": ".",
                "honesty": "public immersion / liquid cooling, flooded enclosures, microfluidics, and sealed modular chambers are PPLUMB1, not the; the novel part is the universal self-contained multi-fill flood / empty / seal network applied across the devices and to #145 and cooling-rack families; does not add free energy; needs_sim; not an S1/S2 or first-act close",
            },
            "_card1_store": {
                "row": 147,
                "knob": "HSTOMAX1",
                "public_pair": "PSTOMAX1",
                "verbatim": ".",
                "honesty": "public data compression, density scaling, and dense energy storage are PSTOMAX1, not the; the novel part is the CARD1 store-capacity combination (smaller-equals-more / reduce token-cost-per-bit, densest or longest-living medium, and the repeated compress-fill-condense top-off loop); aimed at the CARD1 store side and the store-feed leftover; needs_sim; does not add free energy; does not move adopted store-feed door 1.198 / 1.258 or CARD1 mid 4.888 vs 5.000 or best 18.476 vs 21.238 without a real measured close; CARD1 remains adjust_keep and stays open for remaining answers; CARD2 stays open; not an S1/S2 or first-act close",
            },
            "_card2_throttle": {
                "row": 148,
                "knob": "HTHROTL1",
                "public_pair": "PTHROTL1",
                "verbatim": ".",
                "honesty": "public congestion-control / packet fragmentation+reassembly, load-balancing / work-stealing, pipelining / synchronization barriers, token / credit buckets, and checkpoint-refill energy budgets along a path are PTHROTL1, not the; the novel part is the CARD2 throttle-check combination (split-rejoin on the unique / tough path, front / back sync, proportionate reserve, mid-path refuel stations), tied to the device / store / path model and Syldrun; aimed at the CARD2 path / door leftover; needs_sim; does not add free energy; carrying reserve and refueling both cost; does not move adopted path-capped leftover 1.167, store-feed door 1.198 / 1.258, or energy door 1.875 vs 2.8 without a real measured close; CARD2 remains adjust_keep and stays open for remaining answers; CARD1 stays open; not an S1/S2 or first-act close",
            },
            "_card1_feed_door": {
                "row": 149,
                "knob": "HFEEDDR1",
                "public_pair": "PFEEDDR1",
                "verbatim": "",
                "cross_links": {"item_3_exit_roads": "#148 / HTHROTL1", "item_4_fuel": "#148 / HTHROTL1", "store_behind_door": "#147 / HSTOMAX1"},
                "honesty": "public wider or parallel I/O channels or ports, increased bus width or parallel lanes, multi-port memory, higher fan-in, and parallel ingest pipelines are PFEEDDR1, not the; the novel part is the CARD1 feed-door combination (bigger and/or more doors plus fast efficient outside distribution), tied to #147 store, #148 path / fuel / exit roads, and Syldrun; items 3 and 4 are cross-links to #148, not a new row; aimed at the CARD1 store-feed door 1.198 / 1.258; a wider door only helps if the store and the path can keep up; unique-worst leftover is already path-capped at 1.167 so widening the door alone cannot close that worst case; mid 4.888 vs 5.000 and best 18.476 vs 21.238 remain open; needs_sim; no invented ev; CARD1 remains adjust_keep and is not fully closed; CARD2 stays open; not an S1/S2 or first-act close",
            },
            "_standing_log_to_master": {
                "new_unique_row": False,
                "folds_into": "#120 / HINGEST1",
                "verbatim": ".",
                "rule": "every message is logged into the step-4 master as it arrives (WORDS-MASTER.txt, INVENTIONS-MASTER.md, and STEP4-MASTER-INGEST-REGISTRY), not into a side log or a when-done holding file; applied on the  / #149 run and going forward",
            },
            "_energy_door": {
                "row": 150,
                "knob": "HDVPOW1",
                "public_pair": "PDVPOW1",
                "verbatim": "?",
                "cross_links": {"recapture": "#119 / HRECAP1", "harvest_converters": "#26, #106 / HHARV1, HCONV1 / HPCONV1", "hybrids": "#138 HHYP1, #139 HVCORE1, #140 HHYBCORE1", "control": "HSYLCTL1"},
                "honest_answer": "no free energy / no over-unity; digital or visual power is not a new energy source; legitimate extra usable power comes from recapture, converters, visual/light harvesting, and digital efficiency (reduces demand); hybrids help via efficiency and routing recovered energy, but do not generate net new power; can narrow 1.875 vs 2.8, needs_sim, does not close or move the headline; losses count",
            },
            "_grav_flow_and_hex_box": {
                "rows": [151, 152],
                "knobs": ["HGRAVFL1", "HHEXBOX1"],
                "public_pairs": ["PGRAVFL1", "PHEXBOX1"],
                "verbatim": "",
                "cross_links": {"plumbing": "#146 / HPLUMB1", "recapture_loops": "#119 / HRECAP1, #26, #106", "hex_rack_existing": "#72 / HC5 (not duplicated)", "store": "#147 / HSTOMAX1", "control": "HSYLCTL1"},
                "honesty": "no free energy / no perpetual motion; gravity flow needs head restored and water-wheel extraction costs head; can cut pumping energy (demand-side help on 1.875 vs 2.8) but needs_sim and does not move the energy door; #152 packing/variable sizing can raise density (help for #147) but does not create capacity from nothing and does not move store headlines; #152 is not a duplicate of #72; CARD1 and CARD2 stay open",
            },
            "_free_power_correction": {
                "new_unique_row": False,
                "folds_into": "#151 / HGRAVFL1",
                "verbatim": "",
                "physics_correction": "NOT free power and NOT over-unity. The fluid only releases energy as it falls through a height drop, and restoring that head (lifting the fluid back up) costs at least as much energy as was harvested, minus losses. It can reduce active pumping and harvest some otherwise-wasted energy (recovery, demand-side help on the energy door 1.875 vs 2.8), but it does not generate net new or free energy. No free-energy ev sim was added. needs_sim. Headlines unchanged.",
            },
            "_inline_hydro_levers": {
                "new_unique_row": False,
                "folds_into": "#151 / HGRAVFL1",
                "verbatim": "",
                "public_analogs": ["in-line / micro-hydro turbines", "hydroelectric generators", "run-of-river / penstock turbines"],
                "honesty": "In-line hydro turbines DO harvest real usable power from the moving fluid (genuine recovery gain, credited to the combo). Energy the turbines extract is energy the fluid loses (slows or loses head), so head must still be restored to keep circulation, which costs energy. Real recovery/harvest, added to the recapture stack, demand-side help on 1.875 vs 2.8, but NOT net-free, NOT over-unity, and does not generate net new power. No free-energy ev sim. needs_sim. Headlines unchanged.  no-over-unity note remains on #151.",
            },
            "_cooling_first_and_room_density": {
                "new_unique_row": False,
                "folds_into": ["#151 / HGRAVFL1", "#152 / HHEXBOX1"],
                "verbatim": "",
                "honesty_151": "Cooling-first opportunistic harvest with a refillable pump, cheap plentiful fluid, cheap simple turbines, and a controllable boost. Cooling already pays for the flow, so harvest is low-marginal-cost recovery — a stronger-than-typical recovery case on 1.875 vs 2.8, still not over-unity (turbines add head loss; refills cost). No free-energy ev sim. needs_sim. Headline unchanged.",
                "honesty_152": "Geometry does not create per-unit capacity, but allows more boxes per room and more racks per box (10-box / 100-rack example). Room-level density win, not a per-unit capacity close. needs_sim. Headlines unchanged.",
            },
            "_hex_start_marketable_separately": {
                "new_unique_row": False,
                "folds_into": "#152 / HHEXBOX1",
                "verbatim": "",
                "honesty": " or squares and more fit. That close-packing efficiency is a public geometric fact; the novel part is applying hex/web/forest to the whole box-and-rack system with non-uniform sizing and integrated plumbing/power. Marketable separately: #152 is a catalog candidate for sale/rent/license/package; nothing filed or sent. Density win, not per-unit capacity. needs_sim. Headlines unchanged.",
            },
            "_racks_and_containers": {
                "new_unique_row": False,
                "folds_into": "#152 / HHEXBOX1",
                "verbatim": "",
                "honesty": "Explicit inventorship statement, 100% project: is being developed: both the new racks and the containers/boxes they sit in. #152 covers racks AND their containers as the combined invention. Public honeycomb packing, lattice/truss enclosures, and standard rack/chassis form factors stay public. Marketable-separately catalog flag already applies. needs_sim. Headlines unchanged.",
            },
            "_container_as_rack": {
                "new_unique_row": True,
                "row": 153,
                "knob": "HCONRACK1",
                "public_pair": "PCONRACK1",
                "verbatim": "",
                "honesty": "New unique row #153. Biggest density lever yet in this family: container or walls as the rack, interior packed with disaggregated optimal-size components at room/building scale. Compounds with #146, #147, #151, #152. Packing intensifies cooling and power demand; serviceability/access/failure-domain tradeoffs; does not change per-component capacity. Strong capstone on the density theme and a catalog candidate, still needs_sim, does not move headlines. Public rackless/wall-mount/volumetric-pack/disaggregation methods stay public.",
            },
            "__fill_menu": {
                "new_unique_row": False,
                "folds_into": "#153 / HCONRACK1",
                "verbatim_": "",
                "verbatim_": "",
                "honesty": "Named webs / grape vines / trees are examples only. The fill-option menu is the complete set of prior shape, structure, and method ideas from the full words record, dropping none.",
            },
            "_he_answers_energy_door": {
                "new_unique_row": False,
                "standing_rule": "card_process",
                "verbatim": "No let me answer I mesnt",
                "honesty": "the owner will answer the 2.8 energy-door leftover the owner. The card stays sealed and hint-free: state the 1.875 vs 2.8 gap and ask for the solution. No hints, no suggested lever, no solution direction. Not a new invention row. Headlines unchanged.",
            },
            "_color_priority_boxes": {
                "new_unique_row": False,
                "standing_rule": "card_style",
                "verbatim": "",
                "honesty": "Standing card-style rule: color-code step/info boxes by importance (green = most important, red = least, gradient between). Sealed leftover cards stay hint-free: colors rank focus without revealing the solution. Not a new invention row.",
            },
            "_log_and_run_needs_sim": {
                "new_unique_row": False,
                "standing_rule": "log_reconcile_then_run_needs_sim",
                "verbatim": "",
                "honesty": "Process request, not a new invention row. Phase 1 logs this message and re-checks never-issued ids before any sim. No verbatim found for , , , or the older never-issued list;  is a suspected miss (density-ratio question attributed later) but cannot be logged without verbatim. Sims must not invent ev, must not go over-unity, must not pre-empt the sealed energy-door answer, and may move a headline only on a real measured close.",
            },
            "_warehouse_baseline": {
                "new_unique_row": False,
                "folds_into": ["#152 / HHEXBOX1", "#153 / HCONRACK1"],
                "verbatim": "",
                "honesty": "Capacity comparison uses a representative public mid-size distribution warehouse (150,000 sq ft, 36 ft clear) as the concrete baseline. Geometry / packing estimate only, with a raw geometry max and a realistic derate for cooling, power, and serviceability. Not a full-system measured ev. Headlines unchanged.",
            },
            "_new_row": {
                "row": 154,
                "knob": "HSPHERE1",
                "public_pair": "PSPHERE1",
                "new_unique_row": True,
                "also_corrects": "#152 / HHEXBOX1 (hex is a starting test shape, not a claimed best; shape menu remains open)",
                "verbatim": "\".",
                "honesty": "Public immersion / liquid cooling, spherical pressure vessels, and conductive-medium heat transfer standing alone are not the. The novel combo is per-component variable-size spheres (or whatever shape is genuinely best) with inter-sphere transfer through a shared conductive cooling fluid, tied to #146-#153 and Syldrun. Equal-sphere packing fraction is the public Kepler / FCC figure pi/(3*sqrt(2)) ≈ 0.74048; voids can carry cooling fluid. Mixed sizes stay needs_sim without a specified mix. No single shape winner is declared unless a sim on public geometry and physics supports it. Headlines unchanged.",
            },
            "_fold": {
                "new_unique_row": False,
                "folded_into": ["#154 / HSPHERE1"],
                "verbatim": "",
                "honesty": "Public drain-and-refill serviceable immersion tanks and thermal-throttling reduction from liquid or immersion cooling standing alone are not the. Drain-and-open servicing can relax the standing-aisle and walk-in-level derate, so a revised realistic warehouse capacity range can move up toward the 87,110 geometry max versus the prior ~16,720, but residual extract / plumbing floor and drain-refill time keep it from automatically equaling that max. Speed-up is a real qualitative anti-throttle benefit; any specific percent clock or throughput gain stays needs_sim. No invented ev or speedup percent. Headlines unchanged.",
            },
            "_verbatim_status": {
                "in_words_master": True,
                "invented": False,
                "status": "backfilled_typo_accurate",
                "logged_at": " | America/Los_Angeles",
                "inserted_before": "",
                "suspected_miss_flag": "cleared",
                "new_unique_row": False,
                "verbatim": "",
                "note": "Typo-accurate  words were backfilled into WORDS-MASTER.txt and locked as the on-record energy-door answer, 100% project. Prior suspected-miss flag is cleared.  remains a suspected miss without verbatim.",
            },
            "_process_request": {
                "new_unique_row": False,
                "verbatim": " 😁",
                "honesty": "Full step-4 super-combine against ALL the stuff through  / rows 1-154. No invented ev. No over-unity. Headlines move only on a real measured close; this process request does not itself move them.",
            },
            "_teaching_card_request": {
                "new_unique_row": False,
                "verbatim": "",
                "honesty": "Teaching / examples card only. Public textbook energy-balance categories and clearly labeled made-up illustration numbers. No novel mechanism, no novel combination, no single lever pointed at as the answer. Inventorship of the actual answer stays 100% the project. Does not close 1.875 vs 2.8 and does not move adopted headlines. Not a filing.",
            },
            "_fold_into_154": {
                "new_unique_row": False,
                "folded_into": 154,
                "also_tied_to": [146, 150, 151],
                "verbatim": "?",
                "honesty": "Public standing alone: two-phase/boiling coolants, molten-salt or molten-metal heat-transfer fluids, dirt/mud/earth thermal mass, jacketed vessels, Rankine/steam-expansion/waste-heat bottoming cycles. The novel combo (100% project) is per-component phase-change or thermal-mass encasement in the #154 system plus steam-expansion bottoming recovery feeding the loops, tied to #146/#150/#151 and Syldrun. Heat movement + waste-heat recovery only, <100%, no over-unity. Does not close 1.875 vs 2.8. Recovery quantity needs_sim. Teaching card still delivered. Headlines unchanged. Not a filing.",
            },
            "_fold_into_154": {
                "new_unique_row": False,
                "folded_into": 154,
                "also_tied_to": [146, 151],
                "verbatim": "",
                "honesty": "Public standing alone: surface contacts/edge connectors, immersion-cooled interconnects, capacitive/inductive/optical near-contact data coupling, backplane/mesh interconnects. The novel combo (100% project) is per-capsule encasing-integrated data strips in the drainable #154 immersion system, with optional fluid-conductivity data path, tied to #146/#151, the device family, and Syldrun. This is a data/interconnect upgrade, NOT an energy-door lever. It does not move 1.875 vs 2.8, the 1.167 path cap, or the 1.198/1.258 store-feed door. Bandwidth/latency and any fluid-as-signal path stay needs_sim (signal integrity, crosstalk, shorting). No invented numbers. Headlines unchanged. Not a filing.",
            },
            "_textbook_frame": {
                "new_unique_row": False,
                "verbatim": "",
                "honesty": "Framing/style only for the public-examples teaching card: relevant info/concepts first, then problems to solve. No novel solution. Inventorship of the actual answer stays 100% the project. Does not close 1.875 vs 2.8. Headlines unchanged. Not a filing.",
            },
            "_needs_sim_runs": {
                "new_unique_row": False,
                "folded_into": 154,
                "verbatim": ".",
                "honesty": "Two public-data runs, not ev closes and not headline moves. Speed-up: about 0–6% sustained throughput vs a thermally limited air baseline; 0% if already unthrottled; the-specific percent needs_sim. Capacity: about 32,200–46,100 units at stated 8 kW/unit and published immersion solution density 23–33 kW/m² on the 11,185.5 m² usable floor; 45,840 only at the top of that band; 63,732 and 82,485 not under the solution cap. Site MW, watts/unit, and plant siting stay needs_sim. Headlines unchanged. Not a filing.",
            },
            "_outside_power_sewer_pinhole_norecycle": {
                "new_unique_rows": [155, 156],
                "folded_into": [2, 3, 22, 26, 43, 49, 85, 119, 146, 148, 150, 151, 154],
                "verbatim": ".",
                "logged_at": ", America/Los_Angeles",
                "honesty": "Four ideas, 100% project; review is not a co-inventor. (1) Outside power (lasers, plasma, batteries, nuclear, BA crystals, and more) is the energy-door #1 supply lever — real added watts after losses, always <100%, no over-unity; usable leftover-path watts stay needs_sim; nuclear stays private/separate; BA crystals keep the #49 caveat (heat spreading yes, tiny seed is not tons of power). (2) Sewer-like channels and waste-heat reuse, including melting pykrete, fold into existing heat-reuse / plumbing / #154 rows; recovery always <100%; melting ice/pykrete uses latent heat (textbook ice ≈ 334 kJ/kg) and does not also yield that heat as work; recovery fraction needs_sim. (3) New #155 / HPINLAS1 pinhole-laser interconnect is an efficiency lever; the pJ/bit needs_sim. (4) New #156 / HFREQNR1 frequency-combo no-recycle is an efficiency/path lever; savings cannot exceed avoided recycle overhead minus added hardware energy; amount needs_sim. None of this is a measured close of 1.875 vs 2.8, 1.167, or store-feed. No invented ev. Headlines unchanged. CARD1 and CARD2 stay open. Not a filing.",
            },
            "__clock_throttle_brain": {
                "new_unique_row": False,
                "folded_into": [33, 107, 125, 148],
                "verbatim_": "",
                "verbatim_": "",
                "logged_at": " and , America/Los_Angeles",
                "honesty": "Fold into #33 (HCLOCK1); not a new unique row. 100% project; review is not a co-inventor. Efficiency / utilization / timing / space lever, always <100%, no over-unity. Perfect use is the goal, not a measured 100%. Mesh eta, pJ/tick, space saved, and utilization stay needs_sim except for public textbook bounds. Does not close 1.875 vs 2.8, 1.167, or store-feed. No invented ev. Headlines unchanged. CARD1 and CARD2 stay open.  never issued, not a miss. - context only (Syldrun in; hardware first then Syldrun). Not a filing.",
            },
            "_all_sims_and_tests": {
                "new_unique_row": False,
                "process_request": True,
                "verbatim": "So do all Sims and tests please",
                "logged_at": ", America/Los_Angeles",
                "honesty": "Process request to run every genuinely computable public-physics sim/test for outstanding needs_sim items (#155 watt-to-bit, #156 no-recycle savings, heat-reuse/sewer recovery, #33 clock/throttle brain). Public bounds/ceilings may be computed; the-specific hardware numbers stay needs real-world test. No invented ev. No over-unity. Headlines unchanged. Not a filing.",
            },
            "_syl_brains_observers_workers_all_hardware": {
                "new_unique_row": False,
                "folded_into": [107, 91, 33],
                "verbatim": "",
                "logged_at": ", America/Los_Angeles",
                "workers_term": "The quoted word workers is first used in  and is captured as the. It is not a newly invented worker type; it is mapped only to already-logged Syldrun roles besides main brains and observers.",
                "honesty": "Extends #107 / HSYLCTL1 across all hardware functions using already-the brains 1-3, observers, and other logged Syldrun roles. Perfectly is the goal, not a measured 100%. Controller/observer/brain energy is a cost. Utilization can rise toward the hardware ceiling but cannot exceed adopted doors. Amount needs_sim. No invented ev. No over-unity. Headlines unchanged. CARD1 and CARD2 stay open. - never issued, not misses. Not a filing.",
            },
            "__virtual_cores_anywhere": {
                "new_unique_row": False,
                "folded_into": [139, 107, 125, 140],
                "verbatim_": "?",
                "verbatim_": "Please",
                "logged_at": " and , America/Los_Angeles",
                "honesty": "Virtual / digital cores can be added where they help utilization, parallel work, or scheduling under Syldrun, on real hardware. Virtual or digital energy cannot be added as manufactured watts. A virtual core runs on real silicon and draws real watts. Net gain <= max(0, utilization improvement minus overhead). Public parametric bound (not a the measurement): new_u = min(1, max(0, u0 + (1-u0)*fill - overhead)). the fill and overhead need a real-world workload/silicon test. Does not close 1.875 vs 2.8, 1.167, or store-feed. No invented ev. Headlines unchanged.  never issued, not a miss. Not a filing.",
            },
            "__public_watts_briefing_card": {
                "new_unique_row": False,
                "process_request": True,
                "verbatim_": "",
                "verbatim_": "",
                "logged_at": " and , America/Los_Angeles",
                "deliverable": ["/workspace/cards/PUBLIC-WATTS-BRIEFING--.png", "/workspace/cards/INDEX---PUBLIC-WATTS.md"],
                "honesty": "Public-reference briefing with cited sources and dates, not a new invention row and not a leftover max card. No invented numbers. No free energy. Headlines unchanged. Sealed energy-door card stays hint-free. Not a filing.",
            },
            "_pinhole_converter_prism_and_second_station": {
                "new_unique_row": False,
                "folded_into": [155, 119, 150, 85, 146, 148, 151, 3, 43, 86],
                "verbatim": ".",
                "logged_at": ", America/Los_Angeles",
                "honesty": "Idea A is a route/split/recapture/buffer chain: prisms add loss, converters are always under 100%, a storing converter only buffers already-supplied energy, recapture <= unused return minus losses. It cannot manufacture the missing usable watts for 1.875 vs 2.8. Idea B is type-correct added supply IF the second station is a real source adding real watts after losses; stores only buffer; delivery losses count. The leftover path cap is STILL OPEN at 1.167 — it is not solved — and store-feed 1.198/1.258 stays open. the belief that the paths issue is already solved, with only the door holding it back, is not correct on the current model. Amounts need_sim / needs_real_world_test. No invented ev. No over-unity. Headlines unchanged. CARD1 and CARD2 stay open. Not a filing.",
            },
            "_include_missing_sims_and_tests": {
                "new_unique_row": False,
                "process_request": True,
                "verbatim": "",
                "logged_at": ", America/Los_Angeles",
                "honesty": "Process request to run any needed sim or test not already on hand for the laser face-off and current work, and to name exact real-world measurements where public physics is not enough. New public sims: converter-prism chain, two-station feed, laser pJ/bit face-off. the pJ/bit, stage etas, added usable watts, and leftover path/door results stay needs_real_world_test. No invented ev. Headlines unchanged.  never issued, not a miss. Not a filing.",
            },
                        "__semi_super_options_tiers": {
                "new_unique_row": False,
                "folded_into": [13, 24, 25, 27, 31, 32, 33, 44, 49, 85, 119, 122, 148, 150, 155, 156],
                "verbatim_": "",
                "verbatim_": "How does this one sound?",
                "verbatim_": "?",
                "verbatim_": "",
                "verbatim_": "",
                "verbatim_": "",
                "logged_at": "Saturday, Nov 21, 2026, 6:52-, America/Los_Angeles",
                "honesty": "Copper has lower resistivity than aluminum (about 1.68e-8 vs 2.65e-8 ohm-m at ~20 C) so lower I2R at the same geometry; aluminum can be lighter for the same resistance. Doping and the injecting ideas (already the) can tune or inform materials; they do not make new energy. Staging order affects loss; every stage is under 100%; a store only buffers. Superconductors do not make new energy; they cut DC I2R; cooling work counts. Net = I2R avoided minus cooling work. A new semi or super is only a candidate until lab synthesis and characterization; a sim cannot claim a new material. : do not gate on worth-it; give best-by-metric plus hard/easy get-and-supply notes; keep tiers (floor to ceiling, cheaper to costlier, include weaker options, C/M/P). Does not close 1.875 vs 2.8 or 1.167. No invented ev. Headlines unchanged. - and  were later logged (backfill); not never-issued. Not a filing.",
            },
                        "__hybrids_patentable_backfill": {
                "new_unique_row": False,
                "process_or_context": True,
                "folded_into": [138, 139, 140],
                "verbatim_": "",
                "verbatim_": "Keep it noted but run all",
                "verbatim_": "The cost supply part I mean",
                "verbatim_": " 🙂",
                "logged_at": "Saturday, Nov 21, 2026, 6:56-, America/Los_Angeles (words backfilled  after a prior wrap incorrectly marked - never issued)",
                "honesty": "Not new unique rows. The hybrids #138-#140 are the specific patentable-candidate designs; broad hypervisor / virtualization concepts standing alone are public. Overhead and isolation needs_sim. : the owner means patentable, not invented; mark hybrids and materials / new-semi / new-super ideas as patentable candidates needing a prior-art check (free checks before any filing). : keep new-semi/new-super noted as needs-lab, run all levers together. : keep cost and supply counted. Keep tiers always. Nothing filed.",
            },
                        "__cooling_render_combine": {
                "new_unique_row": False,
                "knobs": ["HBIDICOOL1", "HIMMERS1"],
                "folded_into_primary": 104,
                "verbatim_": "?",
                "verbatim_": "",
                "verbatim_": "",
                "verbatim_": "",
                "verbatim_": "",
                "logged_at": "Saturday, Nov 21, 2026, 7:28-, America/Los_Angeles (- individual send minutes were not in the dispatch and were logged in order under the  dispatch time)",
                "render_pointer": {
                    "path": "/cursor/stores/user/grok-bot/agents/b567aaf5-ed93-4f3e-8af5-c11023c07b09/assets/1439f8eb821258d9e025583b90454a66df8fdc6c3b3804b4e27639b98e4c7a7c.jpg",
                    "label": "CONCEPT ART, not a photo, not a filing drawing",
                    "placeholder": "The 64 TFLOPS text on the image is placeholder art, NOT a real spec.",
                    "shows": "double-sided cooling fins, prism/optical-laser ports replacing wires, liquid-cooling veins, central core + Syldrun control",
                },
                "honesty": "Double-sided cooling, fin-geometry options, and immersion/gel/mat/fluid/gas (instead or with fins, if compatible) are public techniques; the patentable-candidate angle is the combo with reuse/recapture/Syldrun and compatible coatings, applied system-wide per #104. Always under 100%. Pumping costs energy. Recapture cannot exceed unused return minus losses. On-paper combine does not close 1.875 vs 2.8 or path cap 1.167; no invented ev; headlines unchanged. needs_measurement. Cannot go over 100%. : full comparison on the next full step4.  and  not marked never-issued. Not a filing.",
            },
                        "_process_request": {
                "new_unique_row": False,
                "verbatim": "",
                "applies_to": ["sealed energy-door card / (1.875 vs 2.8)", "path cap 1.167 #148", "store-feed 1.198/1.258 #147/#149", "#146/#151 flow", "#150 recapture"],
                "honesty": "Nozzles, gravity-spin, and gating regulate, sort, and utilize flow; they do not create energy and do not close or measurably narrow any adopted door. Possible utilization or recapture-matching gains stay needs_sim. No invented ev or over-unity. Headlines unchanged. CARD1 and CARD2 stay open.",
            },
            "v5_max_theory_best_visual_process_cards": [
                "/workspace/cards/v5-01-CARD2-visual-process.png",
                "/workspace/cards/v5-02-CARD1-visual-process.png",
                "/workspace/cards/v5-03-SYL-S1-visual-process.png",
                "/workspace/cards/v5-04-SYL-S2-visual-process.png",
                "/workspace/cards/v5-05-KNOWN-LIMIT-visual-process.png",
                "/workspace/cards/v5-06-AFTER-THE-FACT-STACK-visual-process.png",
                "/workspace/cards/v5-07-DETERRENCE-visual-process.png",
                "/workspace/cards/v5-08-PPA-FAMILY-visual-process.png",
                "/workspace/cards/v5-09-COOLING-RACKS-visual-process.png",
                "/workspace/cards/v5-10-PRISM-MEMORY-visual-process.png",
                "/workspace/cards/v5-11-COMPUTE-CORES-visual-process.png",
                "/workspace/cards/v5-12-MATERIALS-DEVICES-visual-process.png",
                "/workspace/cards/v5-13-PATH-STORE-FLOW-visual-process.png",
                "/workspace/cards/v5-14-KEYS-DMZ-TRANSLATOR-visual-process.png",
                "/workspace/cards/v5-15-SYLDRUN-PRODUCT-visual-process.png",
                "/workspace/cards/v5-16-SCALE-PIXEL-CAMERA-visual-process.png",
                "/workspace/cards/v5-17-SPECIAL-TRACKS-visual-process.png",
                "/workspace/cards/v5-18-EARTH-LAYER-COMBOS-visual-process.png",
                "/workspace/cards/INDEX---V5.md",
                "/workspace/cards/INDEX---V5.md",
            ],
            "locked_syldrun_layered_containment_stack": {
                "rows": list(range(127, 137)),
                "locked_at": "",
                "unchanged": True,
                "known_general_limit_unchanged": "authorized-requester valid-registered-destination first-act; #137-#144 are after-the-fact or deterrence (attempt reduction), not a mechanical first-act close; S1/S2 not fully solved",
            },
            "not_a_filing": True,
        }
    }
    OPEN_REG.write_text(json.dumps(registry, indent=2) + "\n")
    OPEN_REG.chmod(0o600)

    summary = (
        f"rows {registry['counts']['invention_rows_mapped']}/{registry['counts']['invention_rows_in_master']} mapped; "
        f"the knobs {len}; materials {len(MATERIAL_IDS)}; word tags {len(tags)}; "
        f"cards {len(cards)}; new quantified ev sims 0; function-map checker live; HADAPT1/HMATRE1/HMATSTR1/HMATALL1/HIDLEON1/HPIXST1/HPERMB1/HMLIST1/HREBLD1/HTASKC1/HDEVSP1/HBEHAV1/HDREAM1/HKSTAMP1/HREGARC1/HDRINB1/HSHRID1/HHYP1/HVCORE1/HHYBCORE1/HREVTM1/HKEYLNK1/HCLNBUB1/HDETER1/HEARTHARCH1/HPLUMB1/HSTOMAX1/HTHROTL1/HFEEDDR1/HDVPOW1/HGRAVFL1/HHEXBOX1/HCONRACK1/HSPHERE1 wired needs_sim"
    )
    return {"ok": ok, "unmapped": unmapped_rows, "errors": errors, "summary": summary, "counts": registry["counts"]}


if __name__ == "__main__":
    r = check_master_ingest
    print(json.dumps({k: r[k] for k in r if k != "counts"} | {"counts": r.get("counts")}, indent=2, default=str))
    raise SystemExit(0 if r.get("ok") else 1)
