#!/usr/bin/env python3
"""Build ADDITIONS-.md, newk_.py, and append rows #328+ to inventions master (backup already exists)."""
import json, re, textwrap
from pathlib import Path
from datetime import datetime

ROOT = Path("/workspace/legal/09-new-ideas/run-fullrun-")
Q = json.loads((ROOT/"scratch/quotes-.json").read_text)

def q(tid, fallback=""):
    v = Q.get(tid, {})
    s = (v.get("quote") or "").strip
    if not s:
        s = fallback
    # collapse whitespace for table cells
    return re.sub(r"\s+", " ", s).strip

# Hardcoded fallbacks for failed extracts (verbatim from the words log, already confirmed)
FB = {
    "": "",
}

def qq(tid):
    return q(tid, FB.get(tid, ""))

# Rows: (num, short_name, kind, tids, quote_tid, extends, notes, tags, sealed)
# kind: the | the-ADDENDUM | the-STANDING | HEDGED
rows = []

def add(num, name, kind, tids, quote_tid, extends, notes, tags, sealed=False):
    rows.append(dict(num=num, name=name, kind=kind, tids=tids, quote_tid=quote_tid,
                     extends=extends, notes=notes, tags=tags, sealed=sealed,
                     line=Q.get(quote_tid, {}).get("line"), quote=qq(quote_tid)))

# 62 gap messages grouped into unique rows; every message is cited.
add(328, "Syldrun space-unit retrieve, trajectory reroute, or toss-to-deep-space options (named only; military details general / sealed)", "item", ["","",""], "", "#318 / Syldrun",
    "Application of existing space units + Syldrun. Intercept/reroute of a nuke or similar is named only; no mechanisms detailed in the open file. Sealed pointer only for sensitive track.",
    "syldrun space retrieve reroute toss safety shield", True)

add(329, "Creature-form combos (armor + pill bug + mole / best diggers) with missile- or cannonball-style fast deployment", "item", [""], "", "creature-forms family",
    "New combo and deploy mode. Keep all creature options as modes. Military launch modes named only where needed.",
    "creature armor pillbug mole digger deploy missile cannonball", False)

add(330, "Break or add to bonds in List-B materials so they can fuel or become better mats for the spider family", "item", [""], "", "#318/#305",
    "Hedge: maybe. Keep as a mode. Needs bench / needs_sim.",
    "spider fuel materials bonds convert mats", False)

add(331, "Spider-family cleanup reused as biodiesel, fertilizer, or broken-down compounds and gases", "item", [""], "", "#305/#318",
    "Hedge: maybe. Cleanup + rebuild already in spider family; the reuse-as-fuel/fertilizer path is the new piece.",
    "spider cleanup biodiesel fertilizer compounds gases rebuild", False)

add(332, "Multilayered home oxygen kits for clean-air bursts or constant flow, connectable with the C2/C3 kits", "item", [""], "", "",
    "The gel-pad wall packing in the same message is already in the unfiled PN-7 draft (part 1688) and is also listed under #351 notes; the oxygen-kit half had no master row.",
    "oxygen kit home air burst wall connect C2 C3", False)

add(333, "Precision unbond / decouple of materials with the light/thinning methods so parts are reusable", "item", [""], "", "thinning/shrinking methods",
    "Needs bench. Keep as a reuse mode.",
    "unbond decouple reusable light thinning precision", False)

add(334, "Solar cells in night-vision goggles, cams, or systems, with a prism or reverse-prism converter to recreate daylight vision", "item", [""], "", "prism family",
    "Hedge: may be. Needs bench. Prism/reverse-prism is the existing family applied here.",
    "solar cell night vision goggles camera prism reverse daylight", False)

add(335, ", for electrical-signal handling and other uses", "item", [""], "", "",
    "Exploratory. Hedge: if possible, and not taken, maybe. Counsel/prior-art screen required. Needs_sim. No invented performance numbers.",
    "synthetic brain matter electrical signals", False)

add(336, "Noise-dampening things run in reverse, to force or use those effects", "item", [""], "", "",
    "Hedge: could be a use. Needs bench. Related later to / vibration reuse (#345).",
    "noise dampening reverse force vibration", False)

add(337, "Better or new screens and lenses, including useful or improved folding like foldable screens", "item", [""], "", "",
    "Hedge: maybe. Needs_sim / needs bench.",
    "screen lens foldable folding display", False)

add(338, "Smaller spider-family units burrow under oceans to connect and use geothermal at the source, or vent volcanoes / supervolcanoes", "item", [""], "", "#318/#305",
    "Hedge: perhaps. Civil use. Needs_sim. No invented energy numbers.",
    "spider burrow ocean geothermal volcano vent", False)

add(339, "Syldrun or its offshoots fully replace third-party software/protections inside the stuff so no other companies are inside", "item", ["",""], "", "Syldrun",
    "Standing security direction applied to Syldrun. No invented catch rates.",
    "syldrun replace offshoot security no other companies inside", False)

add(340, "Compress,  the path stuff from the devices family", "item", [""], "", "devices family / paths",
    "Hedge: I wonder / maybe. Needs bench. No invented energy densities.",
    "battery fuel cell denser shrink compress path", False)

add(341, "Trapped-ion first try, plus pressure, chemical-vapor erasure, and flipping electrons on/off while trapped; try both and hybrids", "item", [""], "", "qubits / cores",
    "Hedge: I think / maybe. All options and hybrids kept as modes. Needs_sim.",
    "trapped ion pressure chemical vapor erasure electron flip qubit hybrid", False)

add(342, "Pack more number into a single space to increase range without losing tiny pieces; safety nets to catch, collect, and predict drop-off", "item", [""], "", "",
    "Needs_sim / needs bench.",
    "pack density range safety net catch collect predict drop fall", False)

add(343, "Use steam from a disconnected riser to generate or store power; give it as tenant or owner credit, or power tools/hydraulics; keep A/B/C; optional worker warmth; tenant vote if the saving is small", "item", ["","","","",""], "", "PN-6 steam-riser (P43)",
    " hedge: I'd imagine.  keeps all 3 options to best suit each case. Not in the unfiled PN-6 draft (draft predates these words). Needs bench.  typo-accurate: Hydraulic.",
    "steam riser generate store power credit tenant owner tools hydraulic hydronic warm workers", False)

add(344, "Castle-style absorbing outer layer (eastern siege walls) that absorbs and bounces off shot, hard outer mats / stone / mortar concept applied to the things", "item", [""], "", "P06 / materials",
    "Applied as a difference concept. Needs bench. Public castle walls standing alone are PUBLIC.",
    "castle absorb bounce shot outer layer mats stone mortar", False)

add(345, "Shock dampening (rubber, springs/coils, vibration canceling or smoothing) and, instead of only dampening, use the noise/vibration energy for power or tools after it first goes to the dampeners", "item", ["",""], "", "#171 springs/coils; recapture rule",
    "Hedge: perhaps / maybe / if not that's fine. Recapture cannot exceed the unused return. Needs bench.",
    "shock dampening rubber springs coils vibration reuse power tools", False)

add(346, "Simple color coding, or frequency, the tongue thing, traffic-light thing, prisms, or waves to identify which path or point is in use, with ", "item", ["","",""], "", "tongue device / prism",
    "All ID modes kept. Needs bench.",
    "color coding frequency tongue traffic light prism waves identify blue green light", False)

add(347, "Dimples and diodes along the way to help a beam, catch and use waste, or other methods; ", "item", [""], "", "diodes / beam paths",
    "Needs bench. Keep as modes.",
    "dimples diodes beam waste catch reflecting points coated mat", False)

add(348, "Backup tapped into the grid itself, double-connected, to handle  that knocks out generators or the grid", "item", ["",""], "", "",
    "noted a rapid-charge idea had already been shot down as done; this is the blowback/outage solution. Needs bench. Public grid protections standing alone are PUBLIC.",
    "grid outage surge blowback backup tapped double connect generators", False)

add(349, "Draw heat by ions and polarization or reverse polarization, or trapping,  a waterproof casing and the water", "item", [""], "", "P50",
    "Hedge: could possibly / maybe. Needs bench.",
    "heat ions polarization reverse trapping push pull casing water cool", False)

add(350, "Non-conducting (or barely conducting) dividers in the walls so each apartment is boxed in and separated; each can heat, cool, store, and reuse", "item", [""], "", "wall packing / stores",
    "Needs bench. Ties to wall channels and ice/gel stores.",
    "wall dividers nonconducting apartment boxed separated heat cool store reuse", False)

add(351, "Ice stores always above the heat channels so the channels pass through and cool while ; tests find optimal placement", "item", ["",""], "", "P53 / P42; Pykrete-X #2",
    "Conflicts with unfiled PN-7 draft part 1668 (store in basement / crawl / under slab). Draft must not be silently changed; flag for counsel / filing update when go. needs bench.",
    "ice store above channels heat pass thru cool warming floor ceiling regulate temps cool above heat below", False)

add(352, "Splitbay detail: each tire has its own independent drive shaft; engine, battery and whatnot on the sides, not front-lateral, so it can split open, drop a garage-style lift, and the car can go on and in; robotic arms and optional Optimus helpers",
    "the-ADDENDUM", ["",""], "", "#1 / PPA-1 Splitbay (no duplicate invention; )",
    "Additional build detail on an already-filed family. Keep as addendum, not a second invention of Splitbay.",
    "splitbay independent drive shaft side engine battery garage lift arms Optimus", False)

add(353, "Battery-to-grid tied ; cooling and heat reuse go where the hottest things are; install the grid battery feeder first, then the DC unit once the power supply is ready", "item", ["",""], "", "",
    "Install sequence + placement of cooling/reuse. Needs bench.",
    "battery grid DC unit fill cooling heat reuse hottest install sequence", False)

add(354, "Factory-built unit hitches a ride or rents launch cargo, deploys, then either returns on its own (parachute or capable return) or follows the other option named in the same message", "item", [""], "", "space units / #318",
    "Needs_sim. Return modes kept as options.",
    "factory launch cargo deploy return parachute space", False)

add(355, "Oil  in general so oil only where it makes sense; the new double layer", "item", [""], "", "fin / cooling fluids",
    "Based on tests and sims already run (). Water preferred; oil as a mode for tall/thin. Double layer kept. needs bench for new placements.",
    "oil water tall thin structures double layer coolant", False)

add(356, "For fully pump-free operation, try a multi-loop and compression chambers", "item", [""], "", "#151 / #276 thermosiphon-style loops",
    "All modes kept (pump, gravity, multi-loop, compression chambers). Needs bench. No over-unity: compression and lift cost energy.",
    "pump free multi loop compression chambers gravity", False)

add(357, "Everything above tier C should be backwards compatible so C or M can step up; having it both ways could be good so  extras",
    "the-STANDING", [""], "", "tier rule C<M<P",
    "Hedge: I think / could be. Standing product rule, not a new device. Tiers presented C, M, P (Commercial, Military, Private).",
    "backwards compatible tier C M P discount options", False)

add(358, "Two-way cable or cord for energy transmission and monitoring; not always carrying energy both ways, so the unused direction can be used to better control / monitor", "item", ["",""], "", "cables / two-way power",
    "Use the best cables for the particular thing. Needs bench.",
    "two way cable cord energy transmission monitoring control", False)

add(359, "Diode joining  for electrical noise and vibrations (many options); ", "item", [""], "", "P13 related / diodes / fins",
    "Keep lesser options as modes. Cheap-tier add-on fins noted as possibly the weaker ones. Needs bench.",
    "diode joining efficiency dampeners electrical noise vibrations cheap tier fins", False)

add(360, "The new latch designs, shapes, strips and combos; the owner says the latch method is not used on things today (the stated difference)", "item", ["","",""], "", "P09 latch stack (filed single latch in PPA-17; later answers keep double and single as modes)",
    "Later : double latch was best, keep lesser options for licensing, use unique double latches in best shapes/placements tests say. : single snap is best here now, keep others as options. Per-use test winners go in tiers; all modes kept. Honest flag: 'isn't used on things today' is unverified until the deep screen.",
    "latch designs shapes strips combos double single snap", False)

add(361, "Stored energy or a small battery box so that when power goes out the latches can be set closed, open, or mixed, or worked by hand, with enough battery for several charges or the best amount; Syldrun handles it when present, plus standard power-off", "item", ["","","",""], "", "P09 / Syldrun / #360",
    " hedge: I'd pick / could be used. Modes kept. Needs bench.",
    "latch outage stored energy battery box closed open mixed hand charges syldrun", False)

add(362, "Syldrun software runs the count, using whichever of the measuring methods fits, in conjunction with Syldrun for better count and efficiency; prism techs and HoldGate (and maybe diodes) do the tally; Syldrun shows the count on the computer", "item", ["",""], "", "P13 dot ledger / prism / HoldGate / Syldrun",
    " hedge: I think maybe / I forget. Does not invent a check method beyond what named. needs bench.",
    "syldrun count measuring prism holdgate diodes computer screen tally", False)

add(363, "The big spider / hive unit can be air-delivered by a ship-like airship, and ", "item", [""], "", "#305 / #324 carrier",
    "Transform-into-sections is the new piece. Needs_sim.",
    "spider hive airship air delivered transform sections drive individually", False)

add(364, "Storage for arms, hands, and tools, plus site storage that arrives with the big hive part, so units carry only the best long equip before the job and swap from on-site storage", "item", ["",""], "", "#305 / #324",
    "Hedge: maybe / tests would decide. New fuel and battery may help (). Needs bench.",
    "storage arms hands tools site hive swap fuel battery", False)

add(365, "Space spider units can remain up there, especially with HelioMesh or rechargeable packs, which could be used for them; a large on-orbit presence", "item", [""], "", "#318 / #322 HelioMesh",
    "Application of existing families. Needs_sim. Civil use.",
    "space spider remain orbit HelioMesh rechargeable packs", False)

add(366, "The carrier flies a deployable pack out using the new engines or batteries, the short-distance ones, like 1200 km or 1260 or whatever it was, to get to destinations faster", "item", [""], "", "#324 carrier / #319 fuel / P31",
    "HEDGE: '' — range was previously attributed in results to the #59/#61 craft ( new-fuel results) and later corrected per  words; do not treat the number as a confirmed pack range without the source table. needs bench.",
    "carrier fly pack engines batteries short distance range deploy", False)

add(367, "Canal-lock-style doors that close off each water-tunnel section, each section having surface drains so pressure is better handled, with access for people or bots for maintenance", "item", [""], "", "#167 canals; #321 water tunnel; P32",
    "New application of the canal-lock idea to the water tunnel. Not in the unfiled PN-5A draft. Public tunnel flood gates standing alone are PUBLIC. Needs bench.",
    "canal lock doors section surface drains pressure water tunnel maintenance bots", False)

add(368, "Master flush, auto and manual (both kept), that fast-seals everything in proper order; pumps, gravity, or plumbing, whichever tests show is best, all kept as modes; may also use the surface points", "item", ["",""], "", "#367 / P32 / #146 plumbing",
    " typo-accurate: Manuel, etrxa. Sealing order left for the owner or the tests. Needs bench. Public emergency flood-sealing standing alone is PUBLIC.",
    "master flush auto manual seal order pumps gravity plumbing surface points", False)

add(369, "Main or extra ground hub on Earth that catches power beamed from HelioMesh; can be wherever (Texas was only because Elon's facilities are there)", "item", ["",""], "", "#322 HelioMesh; P33",
    " was hedged ('I think') as the Texas station link;  corrects it to a locatable main/extra ground hub. Unfiled PN-5B draft has only the small portable TW-21 receiver, not this hub. Needs bench. Public SBSP ground receivers standing alone are PUBLIC.",
    "ground hub HelioMesh catch power Earth Texas location flexible receive beam", False)

add(370, "Ground site built by the spiders or a normal crew; space parts factory-built and assembled on Earth, launched, then completed in orbit because units connect, detach, and move, all under Syldrun; include anything that can be built in space if possible", "item", ["",""], "", "#318/#111 coupler / #322 / Syldrun; P33",
    " is a standing include-if-possible rule: list supported items only; sealed and military stay named-only; space rescue stays civil only. Public orbital assembly standing alone is PUBLIC. Needs bench.",
    "spiders crew construct factory launch orbit connect detach move Syldrun build in space", False)

add(371, " the new stuff: hot at the bottom, ; plus the cooling-on-top that warms the ceiling/floor above (see also #351 and filed #276 / )", "item", ["","","",""], "", "#276 filed PPA-17 claims 133-138; ; #351; #2; #151;  gel pads; P42",
    " names the combo.  names the method.  is the earlier equivalent already filed.  is Roman + managed natural flow (in unfiled PN-7 draft as optional 'hypocaust' wording — do not treat 'hypocaust' or 'thermosiphon' as the words). Needs bench. Public Roman/hypocaust standing alone is PUBLIC; difference is the mix with the items plus #351 placement.",
    "Roman heating cooling buildings hot bottom cools top drops back natural flow ice gel channels", False)

add(372, "Stated difference for the ground hub: energy from space to power the US, unlimited only by capacity",
    "HEDGED", [""], "", "#369 / P33",
    "HEDGE / honesty: this is a goal and scale statement, not a build difference by itself. Space solar power to ground receivers is decades-old public art. 'Unlimited' is not a verifiable figure; the owner already qualified it as limited by capacity. Keep logged as the stated difference; patent difference still needs how the hub is built (see #369/#370).",
    "space energy capacity power US difference goal", False)

add(373, "Combo of old and new thought no places use; iirc fewer parts and maybe fewer moving parts; quick setups",
    "HEDGED", [""], "", "#371 / P42",
    "HEDGED: iirc, maybe. 'No places use this combo' is unverified until the deep screen. Part-count vs a standard ice store is needs bench / not yet measured.",
    "combo old new fewer parts moving parts quick setups", False)

# Standing application knobs (not new invention rows, but must be in the combine)
standing = [
    dict(key="STAND-NOSE-EYE", tids=["",""], title="Nose #277 and eye-like #285 sensors apply as options wherever sensing fits (all answered and later cards)",
         quote="", tags="nose eye sensor sensing safety beam"),
    dict(key="STAND-SPACE-BUILD", tids=[""], title="Include  it is possible (supported items only; sealed/military named-only)",
         quote=qq(""), tags="build in space possible options"),
    dict(key="STAND-ALL-MINE-ON-CARDS", tids=[""], title="Anything of the that applies to a card is always treated as present; it comes from describing, building, and creating the things",
         quote=".",
         tags="cards apply all the items"),
    dict(key="STAND-AUTO-NEXT", tids=[""], title="If the analysis agrees a card is finished, it may auto-advance to the next card",
         quote="", tags="card process"),
]

# Write markdown
lines = []
lines.append("# ADDITIONS- — new inventions-master rows #328–#373 and standing adds")
lines.append("")
lines.append("PRIVATE. the project, sole inventor, 100% the. Sunday, November 29, 2026, America/Los_Angeles.")
lines.append("Source:  full step-4 run, after the / full check. Nothing filed, sent, paid, or unsealed.")
lines.append("Backup of the inventions master taken first: `/workspace/legal/INVENTIONS-MASTER.md.bak-pre-`.")
lines.append("These rows are also appended to the inventions master after #327. optional ideas are not in this file. Hedges (iirc, I think, maybe, I'd imagine, I'd say) are kept as hedges, not confirmed facts.")
lines.append("The 62 gap messages from FULLCHECK-.md are all cited (60 listed plus  and ). Related earlier words (, , , ) are cited as extends, not re-invented.")
lines.append("")
lines.append("## Standing adds (not new invention rows)")
lines.append("")
for s in standing:
    lines.append(f"- **{s['key']}** ({', '.join(s['tids'])}): {s['title']}")
    lines.append(f"  Verbatim: “{s['quote']}”")
lines.append("")
lines.append("Also applied in this run, already on the record: Syldrun as control layer (/); recapture of unused leftover only (); ALL since day one (/); C < M < P presented Commercial, Military, Private; all options kept as modes; per-use test winners go in tiers; secrets/nuclear/military named-only in sealed files; no invented figures; needs bench never blocks a card or a combine.")
lines.append("")
lines.append("## New rows")
lines.append("")
lines.append("| # | Invention / part | Label | The words (verbatim) | Source |")
lines.append("|---|---|---|---|---|")

def cell(s, n=400):
    s = s.replace("|", "/").replace("\n", " ")
    return s if len(s) <= n else s[:n-1] + "…"

for r in rows:
    src = ", ".join(r["tids"])
    if r["line"]:
        src += f"; words-log line {r['line']}"
    if r["extends"]:
        src += f"; extends {r['extends']}"
    label = r["kind"]
    if r["sealed"]:
        label += " (named only / sealed details)"
    lines.append(f"| {r['num']} | {cell(r['name'], 280)} | {label} | \"{cell(r['quote'], 500)}\" | {src} |")

lines.append("")
lines.append("## Notes per row")
lines.append("")
for r in rows:
    lines.append(f"### #{r['num']} — {r['name']}")
    lines.append(f"- T-ids: {', '.join(r['tids'])}")
    lines.append(f"- Note: {r['notes']}")
    lines.append("")

lines.append("## Count")
lines.append(f"- New numbered rows: {len(rows)} (#328–#{rows[-1]['num']})")
lines.append(f"- Of these, HEDGED-only difference statements: {sum(1 for r in rows if r['kind']=='HEDGED')} (#372, #373)")
lines.append(f"- Addendum to an already-filed family (no duplicate invention): {sum(1 for r in rows if r['kind']=='the-ADDENDUM')}")
lines.append(f"- Standing product rule (not a device): {sum(1 for r in rows if r['kind']=='the-STANDING')}")
lines.append(f"- Named-only / sealed-track: {sum(1 for r in rows if r['sealed'])}")
lines.append("")

(ROOT/"ADDITIONS-.md").write_text("\n".join(lines) + "\n")
(ROOT/"ADDITIONS-.md").chmod(0o600)

# machine readable
(ROOT/"scratch/additions-rows.json").write_text(json.dumps({"rows":rows,"standing":standing}, indent=2, ensure_ascii=False))
(ROOT/"scratch/additions-rows.json").chmod(0o600)

# newk file for combine
nk = []
for r in rows:
    key = f"INV-{r['num']:03d}"
    desc = r["name"] + " | the " + " ".join(r["tids"]) + " " + r["tags"] + " " + r["quote"][:200]
    origin = r["tids"][0]
    nk.append((key, desc, origin))
for s in standing:
    nk.append((s["key"], s["title"]+" | the "+" ".join(s["tids"])+" "+s["tags"]+" "+s["quote"][:200], s["tids"][0]))

nk_py = Path("/workspace/legal/09-new-ideas/run-fullrun-/step4/newk_.py")
nk_py.write_text("NEWK_ = " + json.dumps(nk, indent=2, ensure_ascii=False) + "\n")
nk_py.chmod(0o600)

print("rows", len(rows), "standing", len(standing), "newk", len(nk))
print("wrote additions md", (ROOT/"ADDITIONS-.md").stat.st_size)
