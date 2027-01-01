# -*- coding: utf-8 -*-
# Phase 2 builder: packets, prior-art file, combined spec, claims review, cover data, ledger, PDFs.
import os, sys, csv, re, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE); os.chdir(HERE)
__file__ = os.path.join(HERE, "content.py")
exec(open(os.path.join(HERE, "content.py")).read())
exec(open(os.path.join(HERE, "families.py")).read())
import drawings
FAMS = FAMILIES()
if MISSING: raise SystemExit("MISSING figures: %r" % MISSING)
NUMD = {n: d for k, v in drawings.NUM.items() for n, d in v}
FIGOF = {n: k for k, v in drawings.NUM.items() for n, d in v}
def expand(spec):
    out = []
    for part in spec.split(","):
        part = part.strip()
        if "-" in part:
            a, b = [int(x) for x in part.split("-")]; out += [n for n in sorted(NUMD) if a <= n <= b]
        else: out.append(int(part))
    return out
HDR = (". Prepared Friday, Dec 11, 2026 (America/Los_Angeles). Public-safe text only. "
       "Nothing in this file was filed, signed, paid, sent or posted.")
ELEC = ("Electronics and safety block (applies to every powered embodiment): firmware with a signed image and a fixed boot order; "
        "calibration at assembly and on a schedule against a reference standard, with the calibration record stored next to the per-block key; "
        "EMI and grounding by a single-point ground, shielded sensor leads and the bleed path to earth; fault and safe state, in which any failed "
        "admission check, out-of-range reading or lost heartbeat drives actuators, valves and contactors to their safe position; diagnostics that "
        "log every check result and self-test at power-up; connectors and mounting with keyed, latched connectors and vibration-rated mounts.")
def packet_md(f):
    L = []
    L.append("# %s Public Packet - Phase 2 Clean Rebuild" % f["docket"]); L.append(""); L.append(HDR); L.append("")
    L.append(MODEL_NOTE); L.append("")
    L.append("## 1. Title"); L.append(""); L.append(f["title"]); L.append("")
    L.append("## 2. Technical Field"); L.append(""); L.append(f["field"]); L.append("")
    L.append("## 3. Background and Verified Prior Art Distinction"); L.append(""); L.append(f["background"]); L.append(""); L.append("Distinction: " + f["distinction"]); L.append("")
    used = sorted(set(re.findall(r"\[(C\d\d)\]", f["background"] + " ".join(f["ceilings"]))))
    for c in used: L.append("- [%s] %s %s" % (c, CIT[c][0], CIT[c][1]))
    L.append(""); L.append("Full verification notes: PRIOR-ART-VERIFICATION.md."); L.append("")
    L.append("## 4. Summary and Verified Performance Ceilings"); L.append("")
    L.append("Each figure carries its tag; the source JSON and report for every figure are listed in section 11.")
    L.append("")
    for c in f["ceilings"]: L.append("- " + c)
    L.append("")
    L.append("## 5. Parts List (BOM)"); L.append(""); L.append("| Item | Part | Specification |"); L.append("|---|---|---|")
    for i, (p, s) in enumerate(f["bom"], 1): L.append("| %d | %s | %s |" % (i, p, s))
    L.append("")
    L.append("## 6. Assembly Steps"); L.append("")
    for i, s in enumerate(f["assembly"], 1): L.append("%d. %s" % (i, s))
    L.append("")
    L.append("## 7. Full Staged Build Chain"); L.append("")
    for name, s in zip(["Stage 1 - today, off-the-shelf existing equipment", "Stage 2 - intermediate upgrades and retrofits", "Stage 3 - advanced integrated build"], f["chain"]):
        L.append("- %s: %s" % (name, s))
    L.append("")
    L.append("## 8. Drawing Reference Callouts"); L.append("")
    L.append("Figures are in drawings/ and in COMBINED-FOLLOWON-PROVISIONAL/COMBINED-PROVISIONAL-DRAWINGS.pdf.")
    for fig, spec in f["figs"]:
        nums = expand(spec)
        L.append("- %s: " % fig + "; ".join("%d %s" % (n, NUMD[n]) for n in nums))
    L.append("")
    L.append("## 9. Electronics and Safety Block"); L.append(""); L.append(ELEC); L.append("")
    L.append("## 10. Rough Placeholder Claim Outline"); L.append("")
    L.append("Placeholder only. Final claims are in COMBINED-FOLLOWON-PROVISIONAL/FINAL-CLAIMS-FOR-project-REVIEW.md for review all at once before filing.")
    for i, c in enumerate(f["claims"], 1): L.append("%d. %s" % (i, c))
    L.append("")
    return L
packet_ledgers = {}
os.makedirs(os.path.join(ROOT, "packets"), exist_ok=True)
for f in FAMS:
    start = len(LEDGER)
    # re-run lever text already evaluated at FAMILIES() time; collect ledger by scanning values in text
    L = packet_md(f)
    text = "\n".join(L)
    rows = []
    seen = set()
    for (v, t, k, js, p, rp) in LEDGER:
        tok = "%s [%s]" % (v, t)
        if tok in text and (v, k) not in seen:
            seen.add((v, k)); rows.append((v, t, k, js, p, rp))
    L.append("## 11. Figure Ledger (exact values and sources)"); L.append("")
    L.append("| Value | Tag | Source JSON (under /workspace/legal/09-new-ideas/) | JSON path | Report |"); L.append("|---|---|---|---|---|")
    for (v, t, k, js, p, rp) in rows: L.append("| %s | %s | %s | %s | %s |" % (v, t, js, p, rp))
    L.append("")
    packet_ledgers[f["id"]] = rows
    open(os.path.join(ROOT, "packets", "%s-PUBLIC-PACKET.md" % f["docket"]), "w").write("\n".join(L))
# ledger csv
with open(os.path.join(ROOT, "FIGURE-LEDGER.csv"), "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["value", "tag", "key", "json", "json_path", "report"])
    for r in sorted(set(LEDGER)): w.writerow(r)
# prior art file
P = ["# Prior-Art Verification (Phase 2)", "", HDR, "",
     "Method: each citation below was located by a live web search on Dec 11, 2026 and the bibliographic record or patent page was matched to the authors, year and venue shown. "
     "Full texts were not all opened; where only the abstract or catalogue record was read, the entry says so. Published material is background and a boundary for the combinations; it is never claimed on its own.", "",
     "| Key | Citation | Verified URL | What it shows | How the packets differ |", "|---|---|---|---|---|"]
WHAT = {
 "C01":("Riblet drag reduction measured with adjustable geometry; optimum near s+ 15 to 17.","Riblets are applied by duty inside one system and paired with foul-release film, fouling sensing and the surface rule."),
 "C02":("Riblet mechanism and breakdown; spacing in wall units.","Used only as the spacing basis; the rounded-tip retention and cross-family rule are the combination."),
 "C03":("Early riblet viscous drag reduction.","Background only."),
 "C04":("Axe-bow style bow shape improves seakeeping of fast monohulls (catalogue record read).","Here: a sleek bow with a deliberately rounded 0.05 to 0.15 m stem nose on displacement cargo ships, combined with riblets and collar."),
 "C05":("X-bow and wave-piercing added resistance comparison in head waves (abstract read).","Background for head-sea added resistance; not the rounded-stem cargo stack."),
 "C06":("Steel-elastomer-steel structural laminate (SPS).","Hexcomb used only where local bending governs (decks, hatch covers, bulkheads), with no net hull-girder saving asserted."),
 "C07":("Composite steel and plastic sandwich plate systems.","Same as C06."),
 "C08":("Laser-welded steel sandwich panels in ships.","Same as C06."),
 "C09":("Statistical resistance prediction method used by the cargo model.","Method only."),
 "C10":("Theory of electromagnetic flow measurement (V = B v d).","Here: the magnet-electrode pair is self-powered, sits in a sea chest or pipe and reads fouling and cavitation together with a piezo rod."),
 "C11":("Faraday-effect optical isolator.","Here: isolators sit between canal-lock chambers and their reject ports feed resonance traps with photodiode catchers."),
 "C12":("Moth-eye graded-index antireflection.","Entrance face only; part of the staged gate."),
 "C13":("Nonimaging concentrators (CPC) and etendue limits.","Here: a sunken black-lined parabola well; the win is the lining, not concentration."),
 "C14":("Vertically aligned carbon nanotube black coating qualification (record read).","Here: stepped hexagonal tree tiles in CNT black inside lock chambers."),
 "C15":("Multi-stage tortuous-path high energy loss valve trim.","Here: staggered angled teeth in a seawater Venturi letdown for ballast compartments with pressure exchange."),
 "C16":("Rotary pressure exchanger for liquids.","Here: exchange between flooding and draining ballast compartments at depth."),
 "C17":("Hydrostatic bearing design.","Here: pad with mid restrictor combined with air-vessel mount and skyhook tuned mass."),
 "C18":("Vortex tube patent.","Here: hot stream routed to desiccant regeneration; honest limits stated."),
 "C19":("Vortex tube cooling paper.","Same as C18."),
 "C20":("Skyhook semi-active vibration control.","Here: skyhook voice coil on a tuned-mass bypass inside a two-stage mount with eddy-current rod."),
 "C21":("Eddy-current damping review.","Here: eddy rod in parallel with shorted or regenerative coil in a gyro stack."),
 "C22":("Concave dimples raise internal channel heat transfer with low pressure loss (abstract read).","Here: dimples only on heat walls as one arm of the three-way rule."),
 "C23":("Comparison of heat transfer augmentation techniques (abstract read).","Same as C22."),
 "C24":("Physical challenge-response authentication for active sensors.","Here: five unequal channels with per-block keyed chaotic iris schedules, hold-trend check and signed outside reference."),
 "C25":("Electrodynamic dust shield on the lunar surface.","Here: a passive grounded bleed rod out of the beam path inside an optical gate."),
}
for k in sorted(CIT):
    P.append("| %s | %s | %s | %s | %s |" % (k, CIT[k][0], CIT[k][1], WHAT[k][0], WHAT[k][1]))
P += ["", "Count: %d citations, each matched to a live search result." % len(CIT), ""]
open(os.path.join(ROOT, "PRIOR-ART-VERIFICATION.md"), "w").write("\n".join(P))
print("packets", len(FAMS), "ledger", len(set(LEDGER)))
