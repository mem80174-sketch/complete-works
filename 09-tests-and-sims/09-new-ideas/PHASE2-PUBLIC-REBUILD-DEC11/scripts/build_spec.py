# -*- coding: utf-8 -*-
# Combined follow-on provisional: spec, claims review file, cover sheet data, PDFs.
import os, sys, re
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE); os.chdir(HERE)
__file__ = os.path.join(HERE, "content.py")
exec(open(os.path.join(HERE, "content.py")).read())
exec(open(os.path.join(HERE, "families.py")).read())
import drawings
FAMS = FAMILIES()
if MISSING: raise SystemExit("MISSING figures: %r" % MISSING)
OUT = os.path.join(ROOT, "COMBINED-FOLLOWON-PROVISIONAL"); os.makedirs(OUT, exist_ok=True)
TITLE = ("Staged one-way optical gate, cargo-hull drag and stability stack, staged canal-lock ballast, duty-assigned wall textures, "
         "skyhook eddy-current and pad mounts, and keyed multi-channel sensor admission")
N = drawings.NUM
def d(n): return dict(sum(N.values(), []))[n]
S = []; P = [0]
def para(t):
    P[0] += 1; S.append("[%04d] %s" % (P[0], t)); S.append("")
def h(t): S.append("## " + t); S.append("")
S += ["# " + TITLE.upper(), "", "Combined follow-on provisional application. .", ""]
h("FIELD")
para("The disclosure relates to fluid transport and marine hulls, optical stray-light control, structural sandwich panels and vibration mounts, and the admission of sensor readings into controllers.")
h("BACKGROUND")
para("Riblets that reduce turbulent skin friction are known " + cite("C01","C02","C03") + ". Axe and wave-piercing bows are known " + cite("C04","C05") + ". Steel sandwich plates are known " + cite("C06","C07","C08") + ". Ship resistance can be estimated by a statistical method " + cite("C09") + ". Electromagnetic flow measurement is known " + cite("C10") + ".")
para("Faraday optical isolators " + cite("C11") + ", moth-eye antireflection " + cite("C12") + ", nonimaging concentrators " + cite("C13") + " and carbon-nanotube black coatings " + cite("C14") + " are known, as are multi-stage letdown trims " + cite("C15") + ", pressure exchangers " + cite("C16") + ", hydrostatic bearings " + cite("C17") + ", vortex tubes " + cite("C18","C19") + ", skyhook control " + cite("C20") + ", eddy-current damping " + cite("C21") + ", dimpled heat-transfer walls " + cite("C22","C23") + ", sensor challenge-response authentication " + cite("C24") + " and dust shields " + cite("C25") + ".")
para("These sources each address one mechanism. None arranges them into the staged combinations below, and none assigns wall textures by flow duty across a whole system. Published figures appear in this disclosure only as boundaries of the combinations.")
h("SUMMARY")
para("A one-way optical gate passes light through staged lock chambers separated by optical diode gates and blade gates, lined with stepped hexagonal tree tiles in carbon-nanotube black, ending in a sunken black-lined parabola well with a diode window, with a grounded bleed rod held outside the beam.")
para("A cargo hull stack combines a sleek bow whose stem nose is deliberately rounded, a foul-release film carrying rounded-tip micro-riblets, a retractable baffled waterline collar, hexcomb sandwich panels used only where local bending governs, and a self-powered magnet-electrode and piezo fouling and cavitation sensor.")
para("A staged ballast system floods compartments at depth through a valved intake and a staggered-tooth Venturi, exchanges pressure between flooding and draining compartments, and harvests the head that would otherwise be throttled.")
para("A three-way surface rule puts rounded-tip riblets on turbulent transport walls, concave dimples on heat-transfer walls and smooth walls in laminar microchannels. A mount combines a hydrostatic pad, an air-vessel gas spring, an eddy-current rod and a skyhook voice coil on a tuned mass. A keyed admission room releases sensor readings only after five unequal, individually gated channels pass consistency, challenge, hold and trend checks.")
h("BRIEF DESCRIPTION OF THE DRAWINGS")
for i in range(1, 7):
    para("FIG. %d is a schematic view of the %s." % (i, drawings.TITLES[i]))
h("DETAILED DESCRIPTION")
para(MODEL_NOTE)
def refs(i): return "; ".join("%s %d" % (desc, n) for n, desc in N[i])
# FIG 1
para("Referring to FIG. 1, the parts are: " + refs(1) + ".")
para("Light enters the housing 100 through the entrance aperture 102, passes the optical diode gate 104, and crosses the first lock chamber 106 and the second lock chamber 108, which the mechanical blade gate 110 separates so that only one chamber is open to the next at a time. Light rejected by the diode gate 104 is sent to the photodiode catcher 126 so that it is measured and absorbed instead of scattered. The walls carry the stepped hexagonal tree tiles 112. Stray light reaching the floor falls into the sunken parabola well 114, where the pinpoint absorber 116 sits at the focus under the diode window 118. The cooled wall 128 lowers wall glow. Signal leaves through the single-mode fiber receiver 124. The bleed rod 120 drains charge through the bleed resistor 122 so dust is not drawn onto the optics.")
para("Modeled results: the build chain moves from " + F("W3","126.054") + " dB (paint, isolators) through " + F("W3","178.051") + " dB (fiber receiver) to " + F("W3","181.99") + " dB (tree tiles, three chambers, cold walls) against a shared-box baseline of " + F("W3","77.0774") + " dB. Tree tiles alone add " + F("W3","64.3453") + " dB. With diode gates the chain reads " + F("DD","108.072") + ", " + F("DD","149.131") + ", " + F("DD","177.888") + " and " + F("DD","181.586") + " dB. The well lined with tree tiles returns " + F("AS","9.096441926537449e-06") + " of diffuse stray. The bleed rod drops charge decay to " + F("SD","2e-06") + " s from " + F("SD","20000") + " s. Honest limit: diode gates do not stop stray already running forward; that path stays " + F("AS","9.059260140168874") + " dB under the one-photon line of " + F("AS","158.923") + " dB.")
# FIG 2
para("Referring to FIG. 2, the parts are: " + refs(2) + ".")
para("The cargo hull 200 has a sleek slightly rounded bow 202 whose stem nose radius 204 lies between 0.05 m and 0.15 m. The thickness and radius of the bow stem nose 204 are selected for the vessel's operating climate and sea state: a thinner sleek rounded stem nose, for example with a radius of 0.05 m to 0.15 m, for open-water routes to limit wave-making drag, and a thicker reinforced rounded stem nose for heavy-sea, cold-water or ice-bearing routes. The wetted hull carries the rounded-tip micro-riblet film 206; the detail 208 shows the riblet spacing s and the rounded riblet tip 210 with r_tip/s between 0.02 and 0.05, on the foul-release coating layer 232. The retractable waterline collar 212 with baffled hexcomb cells is deployed by the retraction actuator 214 at low speed or station keeping and stowed when running. Hexcomb sandwich panels are used in the deck panel 216, the hatch cover 218 and the bulkhead 220, where local bending governs. In the sea-chest sampling channel 222 the electrode pair 224 sits across the field of the permanent magnet 226, and the piezo sensing rod 228 listens for cavitation; the sacrificial anode 230 protects the steel.")
para("Modeled results: combined resistance saving " + F("CG","0.144465") + " (100 m feeder, " + F("CG","358.54") + " t/yr fuel), " + F("CG","0.13116") + " (200 m, " + F("CG","2142.99") + " t/yr) and " + F("CG","0.107107") + " (300 m, " + F("CG","4603.3") + " t/yr), with fuel cost saved " + F("CG","215124") + ", " + F("CG","1.28579e+06") + " and " + F("CG","2.76198e+06") + " USD/yr at 600 USD/t [ASSUMED]. Rounding a razor stem to 0.05 m cuts edge stress " + F("CG","36.0939") + " % and debris contact pressure " + F("CG","66.1246") + " %. Riblet spacing at s+ 15 is " + F("CG","62.1463") + " to " + F("CG","107.389") + " um. The magnet-electrode sensor gives " + F("SD","0.429583") + " V at 0.5 T [ASSUMED] and reads a 1 % speed change at " + F("SD","72.6609") + " dB. Honest limit: a hexcomb main hull is heavier than a stiffened steel hull on the hull-girder basis (" + F("CG","-41.3573") + " t at 100 m, " + F("CG","-290.449") + " t at 200 m), so no net hull-girder steel saving is asserted.")
# FIG 3
para("Referring to FIG. 3, the parts are: " + refs(3) + ".")
para("In the pressure hull or tunnel module 300, seawater enters the valved seawater intake 302 through the spring check valve 304, which opens on its own when ambient pressure exceeds compartment pressure by the crack pressure. The motive nozzle 306 drives flow past the staggered angled teeth 308, which split the drop into stages, through the throat 310 and diffuser 312 into the first ballast compartment 314. The second and third ballast compartments 316 and 318 follow behind the interlocking lock gates 320. The isobaric pressure exchanger 322 trades pressure between a flooding and a draining compartment, with the booster pump 324 supplying only the loss. The one-atmosphere gas bag 326 holds the suction side, the recovery turbine 328 catches head that would be throttled, and water leaves through the discharge to sea 330.")
para("Modeled results: gauge head " + F("the owner","1.00518e+06") + " Pa and jet speed " + F("the owner","42.9583") + " m/s at 100 m; the cavitation number rises from " + F("the owner","0.105331") + " with one stage to " + F("the owner","1.26397") + " with twelve teeth. Expelling 1 m3 while another compartment floods costs " + F("the owner","287195") + " J at exchanger efficiency 0.80 [ASSUMED] down to " + F("the owner","28719.5") + " J at 0.98 [ASSUMED]. Honest limit: staging and exchange move energy between compartments and never create it; expelling unmatched volume still costs the full head.")
# FIG 4
para("Referring to FIG. 4, the parts are: " + refs(4) + ".")
para("The turbulent transport duct wall 400 carries the rounded-tip micro-riblets 402 aligned with the flow direction 420. The heat-transfer wall 404 carries the concave dimples 406. The laminar cold-plate microchannel 408 keeps the smooth microchannel wall 410. The turbulent coolant supply manifold 412 and return manifold 414, the water lane pipe 416 and the hydraulic-ram drive pipe 418 carry riblets. The riblet detail 422 shows spacing s set at s+ 15 and tip radius r_tip.")
para("Modeled results: riblet spacing " + F("CG","541.752") + " um in an air transport duct, " + F("CG","126.193") + " um in a 0.2 m water pipe (head loss " + F("CG","28433.4") + " to " + F("CG","26386.2") + " Pa), " + F("CG","155.742") + " um in a 40 mm supply manifold and " + F("CG","103.112") + " um in a 25 mm return manifold. Dimples score " + F("HD","1.63988","DERIVED") + " to " + F("HD","1.77625","DERIVED") + " on heat walls where riblets score " + F("CG","0.988313") + "; riblets in laminar channels add up to " + F("CG","41.4214") + " % friction, so those stay smooth.")
# FIG 5
para("Referring to FIG. 5, the parts are: " + refs(5) + ".")
para("The supported core or payload mass 500 rests on the base 502 through the hydrostatic pad 518 fed through the mid restrictor 520 for horizontal float, and on the air-vessel gas spring 522 for vertical support. The tuned mass 504 hangs from the core. The voice-coil actuator 506 reacts against the base and is driven by the skyhook amplifier controller 510 from the inertial velocity sensor 508. The eddy-current damper rod 512 moves inside the conductive tube 514 past the permanent magnet array 516. The shorted or regenerative coil load 524 feeds the energy store 526 when stroke is large enough.")
para("Modeled results: the skyhook coil cuts the resonance peak from " + F("CL","4.3404695548557894") + " to " + F("AS","1.0525536445110497") + "; a shorted coil lifts the damping ratio to " + F("SD","0.0624413") + " and the eddy rod to " + F("SD","0.115387") + "; the pad floats 100 kg on " + F("VX","1.41281") + " W; the air-vessel mount reaches " + F("VX","-73.7432") + " dB at 1 Hz; harvest at 1 mm to 5 mm and 50 Hz is " + F("SD","0.131595") + " to " + F("SD","3.28987") + " W.")
# FIG 6
para("Referring to FIG. 6, the parts are: " + refs(6) + ".")
para("Readings from the input field 600 enter the canal-lock admission room 602 through the entry gate 604 and split into the first through fifth channels 608, 610, 612, 614 and 616, which have unequal time constants and equal apertures. Each channel has a per-channel iris 618 driven by the keyed chaotic schedule generator 620 from a key held in the per-block key store 622. With the entry gate 604 closed, the cross-channel consistency check 624, the keyed challenge injector 626, the closed-hold step check 628 and the constrained hold-trend check 630 run; the signed outside reference input 632 is compared with the admitted value. Only when all pass does the release controller 634 open the exit gate 606.")
para("Modeled results: mean catch " + F("AS","0.9704") + " across sensor-side shift, step, ramp, replay and shaped-step attacks, with false reject " + F("AS","0.0135") + "; the signed reference cuts the miss of a real upstream change from " + F("AS","0.986") + " to " + F("AS","0.03600000000000003") + ".")
h("FAMILY EMBODIMENTS")
for f in FAMS:
    para("%s, %s. %s" % (f["docket"], f["title"], " ".join(f["ceilings"])))
    para("Build chain for %s: Stage 1 (today, off-the-shelf): %s Stage 2 (upgrades and retrofits): %s Stage 3 (advanced integrated build): %s" % (f["docket"], f["chain"][0], f["chain"][1], f["chain"][2]))
h("ELECTRONICS AND SAFETY")
para("Every powered embodiment includes: firmware with a signed image and fixed boot order; calibration at assembly and on a schedule against a reference standard; a single-point ground, shielded sensor leads and a bleed path to earth for EMI control; a safe state into which any failed admission check, out-of-range reading or lost heartbeat drives actuators, valves and contactors; diagnostics that log each check and self-test at power-up; and keyed, latched connectors on vibration-rated mounts.")
h("CITED REFERENCES")
for k in sorted(CIT):
    S.append("- [%s] %s %s" % (k, CIT[k][0], CIT[k][1]))
S.append("")
h("ABSTRACT")
S.append("A set of combined improvements: a one-way optical gate with staged lock chambers, diode gates, stepped hexagonal black tiles, a sunken black-lined parabola well and a grounded bleed rod; a cargo hull stack with a slightly rounded sleek bow, rounded-tip riblet film, retractable baffled waterline collar, local-bending hexcomb panels and a magnet-electrode fouling sensor; staged canal-lock ballast with a staggered-tooth Venturi and pressure exchange; a duty-assigned surface rule; a pad, gas-spring, eddy-rod and skyhook mount; and a keyed five-channel sensor admission room."); S.append("")
open(os.path.join(OUT, "COMBINED-FOLLOWON-PROVISIONAL-SPEC.md"), "w").write("\n".join(S))

# ---------------- claims
C = ["# Final Claims for the Review (combined follow-on provisional)", "",
     ". Prepared Dec 11, 2026 (America/Los_Angeles). For review all at once before filing. Nothing was filed. "
     "Reference numerals refer to COMBINED-PROVISIONAL-DRAWINGS.pdf. Published mechanisms appear only as parts of the combinations.", ""]
cl = []
def c(t): cl.append(t)
c("An optical gate comprising: a housing (100) with an entrance aperture (102); a first lock chamber (106) and a second lock chamber (108) in series; an optical diode gate (104) ahead of the lock chambers whose reject port leads to a photodiode catcher (126); a gate (110) that keeps only one chamber open to the next at a time; stepped hexagonal tree tiles (112) in a black absorbing coating lining the chambers; a sunken parabola well (114) with a pinpoint absorber (116) under a diode window (118); and a bleed rod (120) grounded through a bleed resistor (122) and held outside the beam path.")
c("The optical gate of claim 1, further comprising a cooled wall (128) and a single-mode fiber receiver (124).")
c("The optical gate of claim 1, wherein the entrance aperture (102) has a graded-index face.")
c("The optical gate of claim 1, wherein the well (114) is lined with the stepped hexagonal tree tiles.")
c("The optical gate of claim 1, comprising three lock chambers, at least one separated by a mechanical blade gate.")
c("A cargo hull stack comprising: a hull (200) with a sleek bow (202) having a rounded stem nose (204); a foul-release coating layer (232) carrying streamwise micro-riblets (206) with rounded tips (210); a retractable waterline collar (212) with baffled hexcomb cells and a retraction actuator (214); and a fouling sensor in a hull-flush sampling channel (222) comprising an electrode pair (224) across the field of a permanent magnet (226).")
c("The stack of claim 6, wherein the stem nose radius (204) is between 0.05 m and 0.15 m and the rounded tips (210) have a tip radius of 0.02 to 0.05 of the riblet spacing.")
c("The stack of claim 6, wherein the thickness and radius of the rounded stem nose (204) are selected for the vessel's operating climate and sea state, using a thinner sleek stem nose for open-water routes and a thicker reinforced stem nose for cold-water or ice-bearing routes.")
c("The stack of claim 6, wherein hexcomb sandwich panels are placed in at least one of a deck panel (216), a hatch cover (218) and a bulkhead (220), and the shell plating keeps longitudinal stiffening.")
c("The stack of claim 6, further comprising a piezo sensing rod (228) that detects cavitation and a sacrificial anode (230) bonded to the electrode circuit.")
c("The stack of claim 6, wherein the riblet spacing is sized for the ship's service speed at s+ about 15, including 62.1463 um to 107.389 um for commercial cargo speeds.")
c("The stack of claim 6, wherein the collar (212) is deployed at low speed or station keeping and stowed when running.")
c("A staged ballast system comprising: a pressure hull or module (300); a valved seawater intake (302) with a spring check valve (304); a motive nozzle (306); staggered angled teeth (308) forming partial baffles that divide the pressure drop into stages ahead of a throat (310) and diffuser (312); at least three ballast compartments (314, 316, 318) separated by interlocking lock gates (320); and an isobaric pressure exchanger (322) trading pressure between a flooding compartment and a draining compartment.")
c("The system of claim 13, further comprising a booster pump (324) sized only for the exchanger loss, a one-atmosphere gas bag (326) and a recovery turbine (328).")
c("The system of claim 13, wherein the number of teeth is chosen so that the cavitation number at the last gap exceeds 1.")
c("The system of claim 13, wherein the throat (310) is smooth and the teeth are angled about 30 degrees to the flow.")
c("A fluid system whose walls are textured by duty, comprising: turbulent transport walls (400, 412, 414, 416, 418) carrying rounded-tip micro-riblets (402) aligned with the flow (420); heat-transfer walls (404) carrying concave dimples (406); and laminar microchannels (408) with smooth walls (410).")
c("The fluid system of claim 17, wherein the riblet spacing on each wall is set at s+ 15 for that wall's own Reynolds number, as shown in the riblet detail (422).")
c("The fluid system of claim 17, applied to a liquid-cooled computing module, wherein the cold-plate microchannels are smooth and the supply and return manifolds carry riblets.")
c("The fluid system of claim 17, applied to a waste-heat duct, wherein transport legs carry riblets and exchange legs carry dimples and feed sealed storage cells.")
c("A mount comprising: a hydrostatic pad (518) fed through a mid restrictor (520) for horizontal float; an air-vessel gas spring (522) for vertical support; a tuned mass (504) on the supported mass (500); a voice-coil actuator (506) reacting against the base (502) and driven by a skyhook amplifier controller (510) from an inertial velocity sensor (508); and an eddy-current damper rod (512) moving in a conductive tube (514) past a permanent magnet array (516).")
c("The mount of claim 21, further comprising a shorted or regenerative coil load (524) feeding an energy store (526).")
c("The mount of claim 21, used under a watercraft gyro stabilizer or under a gravity-mover pod.")
c("A sensor admission system comprising: an admission room (602) with an entry gate (604) and an exit gate (606); five channels (608, 610, 612, 614, 616) with unequal time constants and equal apertures; a per-channel iris (618) on each channel driven by a keyed chaotic schedule generator (620) from a per-block key store (622); a cross-channel consistency check (624), a keyed challenge injector (626), a closed-hold step check (628) and a constrained hold-trend check (630); and a release controller (634) that opens the exit gate only when all checks pass.")
c("The system of claim 24, further comprising a signed outside reference input (632) compared with the admitted value before release.")
c("The system of claim 24, placed in front of a vision change-gate controller.")
c("The system of claim 24, placed in front of a hybrid battery and capacitor selector, a duct zone controller or a detector network node.")
c("The system of claim 24, wherein the schedule generator (620) uses a logistic map seeded by the per-block key.")
C.append("## Claims"); C.append("")
for i, t in enumerate(cl, 1): C.append("%d. %s" % (i, t)); C.append("")
C += ["## Review notes for project", "",
      "- Independent claims: 1 (optical gate), 6 (cargo hull stack), 13 (staged ballast), 17 (duty-assigned textures), 21 (mount), 24 (sensor admission).",
      "- Claim 9 keeps hexcomb to decks, hatch covers and bulkheads, matching the honest cargo result.",
      "- Claim 6 is now broad (rounded stem nose, rounded-tip riblets, no dimensions). The bow and riblet ranges from the Dec 11 cargo run moved to new dependent claim 7.\n- Claim 8 (new) selects the stem nose thickness and radius for the operating climate and sea state: thinner sleek nose for open-water routes, thicker reinforced nose for cold-water or ice-bearing routes.\n- Claim 11 gives the s+ about 15 sizing with the modeled cargo spacing range 62.1463 um to 107.389 um (paper simulation values, to be checked by tank testing).",
      "- Placeholder claims inside each packet are rough outlines only; this file is the unified set.", ""]
open(os.path.join(OUT, "FINAL-CLAIMS-FOR-project-REVIEW.md"), "w").write("\n".join(C))

# ---------------- cover sheet data
CV = ["# Provisional Cover Sheet Data (for PTO/SB/16 style entry in Patent Center)", "",
      "Prepared Dec 11, 2026 (America/Los_Angeles). Nothing filed or paid.", "",
      "| Field | Value |", "|---|---|",
      "| Title | " + TITLE + " |",
      "| Inventor | the project (sole inventor) |",
      "| Inventor residence (city, state, country) | [FILL AT FILING FROM VAULT] |",
      "| Inventor mailing address | [FILL AT FILING FROM VAULT] |",
      "| Correspondence | Customer Number REDACTED_CUSTOMER_NUMBER |",
      "| Entity status | Micro entity (certification form PTO/SB/15A to be signed at filing) |",
      "| Filing fee | 65 USD provisional filing fee at micro-entity rate [confirm on the current USPTO fee schedule on the filing day] |",
      "| Government interest | None |",
      "| Specification | COMBINED-FOLLOWON-PROVISIONAL-SPEC.pdf |",
      "| Drawings | COMBINED-PROVISIONAL-DRAWINGS.pdf (6 sheets) |",
      "| Related applications to name | None (standalone provisional) |",
      "| Signature | [signed by project at filing] |", "",
      "Private details (street address, phone) stay out of the specification and are typed into the form only at filing.", ""]
open(os.path.join(OUT, "PROVISIONAL-COVER-SHEET-DATA.md"), "w").write("\n".join(CV))

# append claims to the spec (project -)
SP = os.path.join(OUT, "COMBINED-FOLLOWON-PROVISIONAL-SPEC.md")
txt = open(SP).read()
if "\n## CLAIMS\n" not in txt:
    k = txt.index("\n## ABSTRACT\n")
    claims_txt = "\n## CLAIMS\n\n" + "\n".join("%d. %s\n" % (i, t) for i, t in enumerate(cl, 1))
    txt = txt[:k] + claims_txt + txt[k:]
    open(SP, "w").write(txt)
# ---------------- PDF
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from xml.sax.saxutils import escape
def md_pdf(md, pdf, title):
    body = ParagraphStyle("b", fontName="Times-Roman", fontSize=12, leading=18, spaceAfter=6)
    h1 = ParagraphStyle("h1", fontName="Times-Bold", fontSize=13, leading=18, alignment=1, spaceAfter=10)
    h2 = ParagraphStyle("h2", fontName="Times-Bold", fontSize=12, leading=18, spaceBefore=8, spaceAfter=6)
    cell = ParagraphStyle("c", fontName="Times-Roman", fontSize=8, leading=10)
    story = []; rows = []
    def flush():
        if rows:
            t = Table([[Paragraph(escape(x), cell) for x in r] for r in rows], repeatRows=1)
            t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.4, colors.black), ("VALIGN", (0, 0), (-1, -1), "TOP")]))
            story.append(t); story.append(Spacer(1, 6)); rows.clear()
    for line in open(md).read().split("\n"):
        if line.startswith("|"):
            if re.match(r"^\|[-| ]+\|$", line): continue
            rows.append([x.strip() for x in line.strip().strip("|").split("|")]); continue
        flush()
        if not line.strip(): continue
        if line.startswith("# "): story.append(Paragraph(escape(line[2:]), h1))
        elif line.startswith("## "): story.append(Paragraph(escape(line[3:]), h2))
        elif line.startswith("- "): story.append(Paragraph(escape(line[2:]), body, bulletText="-"))
        else: story.append(Paragraph(escape(line), body))
    flush()
    def foot(cv, doc):
        cv.setFont("Times-Roman", 10); cv.drawCentredString(letter[0] / 2, 0.5 * inch, "%d" % doc.page)
    doc = SimpleDocTemplate(pdf, pagesize=letter, leftMargin=inch, rightMargin=inch, topMargin=inch, bottomMargin=inch, title=title, author="the project", creator="Phase 2 public rebuild", invariant=1)
    doc.build(story, onFirstPage=foot, onLaterPages=foot)
md_pdf(os.path.join(OUT, "COMBINED-FOLLOWON-PROVISIONAL-SPEC.md"), os.path.join(OUT, "COMBINED-FOLLOWON-PROVISIONAL-SPEC.pdf"), TITLE)
import shutil
drawings.render_all(os.path.join(ROOT, "drawings"))
shutil.copy(os.path.join(ROOT, "drawings", "COMBINED-PROVISIONAL-DRAWINGS.pdf"), os.path.join(OUT, "COMBINED-PROVISIONAL-DRAWINGS.pdf"))
import csv
lp = os.path.join(ROOT, "FIGURE-LEDGER.csv")
old = [tuple(r) for r in list(csv.reader(open(lp)))[1:]]
allr = sorted(set(old) | set(tuple(x) for x in LEDGER))
with open(lp, "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["value", "tag", "key", "json", "json_path", "report"]); [w.writerow(x) for x in allr]
print("spec paragraphs", P[0], "claims", len(cl))
