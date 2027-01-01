#!/usr/bin/env python3
"""Provisional specification and claims for MYSTERIUM-BUNDLE-11. Civilian rocket architecture."""
import os
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, ListFlowable, ListItem, PageBreak, Preformatted
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT

os.umask(0o077)
OUT = "/workspace/legal/bundle-11-rocket-nozzle-skirt-2026-12-27/04-SPECIFICATION-BUNDLE-11.pdf"

def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.drawString(0.85*inch, 10.55*inch, "Docket No.: MYSTERIUM-BUNDLE-11")
    canvas.drawRightString(7.7*inch, 10.55*inch, "PROVISIONAL PATENT APPLICATION")
    canvas.drawCentredString(4.25*inch, 0.45*inch, f"Page {doc.page}")
    canvas.restoreState()

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="T", fontName="Times-Bold", fontSize=13, leading=16, alignment=TA_CENTER, spaceAfter=8))
styles.add(ParagraphStyle(name="H", fontName="Times-Bold", fontSize=12, leading=15, spaceBefore=10, spaceAfter=4))
styles.add(ParagraphStyle(name="B", fontName="Times-Roman", fontSize=10.5, leading=13.4, alignment=TA_JUSTIFY, spaceAfter=6))
styles.add(ParagraphStyle(name="C", fontName="Times-Roman", fontSize=10.5, leading=13.4, alignment=TA_LEFT, leftIndent=14, spaceAfter=5))
styles.add(ParagraphStyle(name="S", fontName="Times-Roman", fontSize=9, leading=11.5, alignment=TA_CENTER, spaceAfter=6))

story = []
def h(t):
    story.append(Paragraph(t, styles["H"]))
def p(t):
    story.append(Paragraph(t, styles["B"]))
def c(t):
    story.append(Paragraph(t, styles["C"]))

story.append(Paragraph("CLUSTER-FED HULL-INTEGRATED STAGED CONVERGING-DIVERGING NOZZLE WITH SLIDE-DOWN LAMPSHADE REENTRY SKIRT, TWIST-LAYERED OUTER SHELL, OVERLAPPING LIP, POSITIVE-PRESSURE PURGE, AND DIFFERENTIAL-THROTTLE LANDING CLEARANCE", styles["T"]))
story.append(Paragraph("<br/>Docket No.: MYSTERIUM-BUNDLE-11", styles["S"]))

h("1. CROSS-REFERENCE AND FIELD")
p("This provisional application describes a civilian launch and reentry vehicle architecture. The vehicle aft body itself forms a staged converging-diverging expansion nozzle fed by a compact internal cluster of high-pressure combustors. A slide-down lampshade skirt, a twist-layered outer shell, an overlapping lip, and a positive-pressure purge protect the moderate waist during belly reentry. The skirt is cleared before the landing burn, and the cluster is differentially throttled for steering and landing.")
p("the owner previously filed rocket-engine subject matter in U.S. Provisional Application No. 64/225,563 (MYSTERIUM-BUNDLE-02), including a high-intake rocket engine with a shaped inner expansion nozzle profile, an outer aerodynamic shroud, regenerative cooling channels, and selectable sea-level, dual-bell, and shrouded nozzle modes. That earlier filing is directed to the engine and its nozzle profiles. The present disclosure does not restate those engine claims as new. It is directed to the vehicle-level integration of a cluster-fed hull nozzle, a moderate waist, a deployable reentry skirt, a twist-layered outer shell, an overlapping lip, purge gas, and landing clearance.")

h("2. BACKGROUND")
p("Clustered bell nozzles leave flat base area between bells. That dead base area contributes base drag during atmospheric ascent. A single large vacuum bell can raise vacuum specific impulse, but a fixed high expansion ratio can separate at sea level. Dual-bell and other altitude-compensating nozzles address part of that problem by changing the effective expansion with altitude.")
p("Belly reentry favors rounded windward shapes. A vehicle whose aft body converges and then expands can have a thinner waist. A deep pinch can be structurally less stable. A deployable cover can add bulk over the thinner region for reentry and then be removed so the nozzle exit is clear for landing.")
p("Using the wide hull itself as one high-pressure combustion chamber is unattractive because hoop stress and wall thickness grow with radius. The present architecture keeps high chamber pressure inside compact combustors, each with its own throat, and uses the aft hull as a shared expansion surface downstream of those throats.")

h("3. SUMMARY")
p("A vehicle (100) has a nose (102), an optional rounded heat-spreader overhang (104), a wide main hull (106), and a moderate waist (108). The aft body continues as a staged converging section (110), an inflection region (112), an expanding bell (114), and an exit plane (116). A combustor cluster (200) of compact combustors (202), each having an individual throat (204), feeds a shared expansion region (206). A staged inflection (208) lets the effective expansion change between sea-level and vacuum operation. The shared expansion wall (210) is the aft hull. Differential throttles (212) vary thrust among combustors so the exhaust (214) can be vectored.")
p("A lampshade skirt (300) is stowed at a stow station (302) around the widest hull during ascent, travels on a slide track (304), and becomes a deployed skirt (306) covering the moderate waist during reentry. A release or retract mechanism (308) clears the skirt before the landing burn.")
p("An overlapping lip (400) covers the upper seam of the skirt. A seal (402), which may be a ceramic rope or another physical seal, limits hot-gas entry. A purge manifold (404) feeds a purge plenum (406) and purge outlets (408) so positive-pressure gas can oppose ingestion if the seam leaks. A track interface (410) is the sliding joint between the skirt and the hull.")
p("An outer shell (500) of flap-type thermal material lies over the skirt or hull. Layer orientations include chevron or corrugated twist layers (502), conical twist layers (504), rounded belly layers (506), and free-form layers (508), over a structural hull (510).")
p("Build options are grouped as an architecture (600) with Tier C (602), Tier M (604), and Tier P (606). An optional cooling path (608) and an optional material path (610) are ship and engine upgrades only. They are not separate payload systems.")

h("4. BRIEF DESCRIPTION OF THE DRAWINGS")
p("FIG. 1 is a side elevation of the vehicle, showing the nose, heat-spreader overhang, wide hull, moderate waist, staged converging-diverging aft nozzle, and internal combustor cluster.")
p("FIG. 2 is a cross-section of the aft cluster-fed nozzle, showing compact combustors, individual throats, the shared expansion region, the staged inflection, the expansion wall, differential throttling, and vectoring.")
p("FIG. 3 shows ascent, reentry, and landing states of the slide-down lampshade skirt.")
p("FIG. 4 is a close-up of the overlapping lip, slide track, seal, and positive-pressure purge manifold, plenum, and outlet.")
p("FIG. 5 shows twist-layered outer-shell variants: chevron, conical, rounded belly, and free-form.")
p("FIG. 6 is a first-order architecture schematic of Tier C, Tier M, and Tier P, with optional cooling and material paths for the ship or engines.")
p("FIG. 7 shows a modular splittable ship made of cylindrical sections that serve as interchangeable quick-drop pods, including crew or extra-safety, fuel, cargo, and construction pods, as a full disk section or a partial disk section, with an interior that uses the whole volume as one room or as more than one room.")
p("FIG. 8 shows a push-and-twist interlock ring, comparing 90-degree T teeth, caret chevron teeth, and rounded or flat block-bulb lugs, with a secondary latch, a latch-only release, and an overlapping seam lip, seal, and purge.")

h("5. DETAILED DESCRIPTION")
h("5.1 Vehicle and hull nozzle")
p("Referring to FIG. 1, the vehicle (100) is a launch and reentry vehicle. The nose (102) may be rounded. The heat-spreader overhang (104) is an outward lip at or near the top. It may be fixed, fitted lower on the hull, blended into the hull for ascent, or deployed for reentry. Either placement is a heat spreader. A lower placement can allow the vehicle to sit closer to the ground. Because belly entry favors rounded shapes, the overhang and the deployed skirt are rounded or blended rather than sharply stepped.")
p("The wide main hull (106) carries cargo and propellant. the design intent is cargo comparable to or greater than a Starship-class vehicle, and possibly less material. Those intents are design goals, not demonstrated results. The moderate waist (108) tapers inward, but not into a deep pinch. The owner stated that a deep pinch may be unstable and risks breaking, and that the taper should go lower but not too low. Downstream of the waist, the staged converging section (110) and inflection region (112) lead to the expanding bell (114) and exit plane (116). The aft half of the ship is the nozzle.")

h("5.2 Cluster feed and differential throttle")
p("Referring to FIG. 2, the combustor cluster (200) contains three to six compact combustors (202), and may contain more. The owner confirmed a group cluster to feed the aft nozzle and to allow vector steering, noting landing with about four engines. Each combustor (202) is a high-pressure methalox combustor, modeled here at about 300 bar chamber pressure. Each combustor has an individual throat (204). Exhaust leaves those throats into the shared expansion region (206) at a pressure below chamber pressure.")
p("The staged inflection (208) is a contour change between an inner expansion and an outer expansion, in the manner of a staged or dual-bell inflection. At low altitude the flow can separate at the inflection so the effective expansion stays nearer a sea-level value. At higher altitude the flow can remain attached through the outer expansion. Bleed or injected gas at the inflection is an optional aid, not a requirement.")
p("The shared expansion wall (210) is the vehicle aft hull. Differential throttles (212) change the thrust of individual combustors. Unequal thrust produces a lateral component in the exhaust (214), which steers the vehicle in ascent and landing without requiring every combustor to gimbal. Gimbaling remains an optional addition.")
p("Hoop-stress estimate, first-order modeled: for a thin wall, thickness scales with pressure times radius. At 300 bar and an allowable stress of 150 MPa, a compact chamber of radius 0.22 m has a modeled wall near 44 mm, while a naive 9 m hull used as the chamber, radius 4.5 m, has a modeled wall near 900 mm and a pressure-wall mass on the order of 100 tonnes. The cluster-fed arrangement avoids that naive wide-chamber penalty by keeping high pressure in the compact combustors. This estimate is not a hot-fire measurement.")

h("5.3 Slide-down lampshade skirt")
p("Referring to FIG. 3, the lampshade skirt (300) is a cheap deployable cover. On ascent it is stowed flush around the widest hull at the stow station (302), so it does not add a large external lip at maximum dynamic pressure. Before reentry it slides down on the slide track (304) from the widest part, far enough to cover the moderate waist and the thinner aft section. The deployed skirt (306) adds bulk over the thinner places and bridges the waist into a smoother rounded belly profile, so reentry plasma is less able to sit in the waist.")
p("After reentry, and while subsonic before the landing burn, the release or retract mechanism (308) retracts the skirt or releases it as a throw-away cover. Clearing the skirt opens the exit plane (116) for the landing burn. The owner described slide-down throw-away covers, cheap, so that reentry gets .")

h("5.4 Overlapping lip, seal, and purge")
p("Referring to FIG. 4, the overlapping lip (400) covers the top seam where the skirt meets the hull. The seal (402) sits at the sliding joint and may be a ceramic rope seal or another physical high-temperature seal. The slide track (304) and track interface (410) guide the skirt.")
p("The purge manifold (404) supplies purge gas to the purge plenum (406). Purge outlets (408) discharge the gas into the seam so the seam pressure stays above the local external pressure. The owner stated that purge and the seal are part of the arrangement, and that purge is needed in case of anything. Purge is therefore a backup if the overlap or seal leaks, and it may also be used whenever the skirt is deployed.")

h("5.5 Twist-layered outer shell")
p("Referring to FIG. 5, a cheap outer shell (500) is made of the same flap-type thermal material and is placed on top of the skirt or the rest of the thermal protection. The layers may be twist-layered. Variants are chevron or corrugated layers (502), conical layers (504), rounded belly layers (506), and free-form layers (508). The structural hull (510) carries the shell. Twisting or offsetting successive layers is intended to avoid a continuous straight gap through the stack. The rounded variant is preferred where belly entry favors rounded shapes.")

h("5.6 Tiers")
p("Referring to FIG. 6, the architecture (600) has three tiers, and each tier has multiple options.")
p("Tier C (602), commercial:")
c("C1: three compact methalox combustors, a fixed moderate waist, a single slide-down throw-away lampshade skirt, a passive overlapping lip, and nitrogen purge.")
c("C2: four combustors, a staged inflection contour, a retractable skirt for reuse, and a ceramic-rope seal plus purge.")
c("C3: four combustors with differential-throttle landing, a cheap flap-material skirt, a chevron twist-layered outer shell, and purge while the skirt is deployed.")
p("Tier M (604), middle:")
c("M1: four to six combustors, with a cooled shared expansion wall using the cooling path (608) as a thermal path of the ship or engines.")
c("M2: a deployable rounded heat-spreader overhang, flush or blended on ascent, and lowered or flared for belly entry.")
c("M3: a twist-layered conical or rounded outer shell over the lampshade, an overlapping lip, and purge sized for growth of the seam gap.")
p("Tier P (606), top-end:")
c("P1: six compact combustors, a free-form twist-layered outer shell, and a rounded belly profile after skirt deployment.")
c("P2: skirt jettison or retraction before the landing burn, with differential throttle for landing vector.")
c("P3: the new materials as the cheap skirt and shell stock, material path (610), with cooling channels only where waist heating needs them. Material recipes are not disclosed in this application.")

h("5.7 First-order modeled performance")
p("All numbers in this section are first-order modeled. They are not wind-tunnel tested and not hot-fire tested. They are not a guarantee of flight performance. The model compares a 9 m Starship-class aft bay with three sea-level bells and three vacuum bells against the cluster-fed hull nozzle.")
p("Modeled baseline specific impulse is 325.8 s at sea level for the sea-level nozzle, and 359.6 s for a vacuum nozzle at expansion ratio 80. The mixed three-plus-three vacuum baseline is 353.5 s.")
p("Invention cases, worst / middle / best: three, four, and six combustors; exit diameters 6.5 m, 8.0 m, and 9.0 m; full expansion ratios about 283, 322, and 272; staged sea-level effective expansion ratios 28, 34, and 40. Modeled sea-level specific impulse is 311.3 s, 317.5 s, and 319.7 s. Modeled vacuum specific impulse is 360.2 s, 369.0 s, and 371.3 s. Sea-level specific impulse is slightly below the baseline sea-level nozzle in this model. Vacuum specific impulse is about equal to about 12 s above the baseline vacuum nozzle. A large geometric expansion ratio does not produce a proportional specific-impulse gain.")
p("Modeled dead-base drag reduction at a maximum-dynamic-pressure ambient pressure on the order of 25 kPa is about 34 percent in the worst case and about 71 percent in the middle case. In the best case the exit can fill the 9 m base, so the dead-base area is removed, but base drag is not claimed to be literally zero.")
p("Net dry-mass delta versus the baseline six-engine aft, open-gap purge model, worst / middle / best: about +8,970 kg, +4,077 kg, and +3,818 kg. The vehicle is heavier in this mass budget once the skirt, outer shell, seal, tracks, purge gas, and tankage are counted. A less-material result is not demonstrated.")
p("With an overlapping lip and only a residual leak, modeled purge gas for a 12-minute reentry is about 948 kg, 360 kg, and 130 kg, plus tankage of about 332 kg, 126 kg, and 46 kg. The corresponding closed-overlap dry-mass delta is about +2,968 kg, +2,003 kg, and +2,802 kg, that is about +2.0 to +3.0 tonnes. The open-gap comparison remains heavier: about +4.1 to +9.0 tonnes.")
p("A rocket-equation payload comparison is sensitive to the assumed baseline impulse and the assumed ship delta-v. Using propellant of 1,200 tonnes and comparing against the mixed three-plus-three vacuum baseline of 353.5 s, at a ship delta-v of 4.0 km/s, the closed-overlap cases model a payload change of about +14.7 tonnes, +39.0 tonnes, and +44.4 tonnes. At 4.5 km/s the same comparison is about +12.3 tonnes, +33.5 tonnes, and +38.0 tonnes. If the baseline is instead the dedicated vacuum nozzle at 359.6 s, the worst closed-overlap case is slightly negative, about -1 to -2 tonnes, while middle and best remain positive but smaller. These payload figures are ideal rocket-equation estimates. They are not trajectory results, and they are not a promise of payload gain. The open-gap mass penalty reduces any such gain.")

h("5.8 Overlap with the earlier filed engine")
p("U.S. Provisional Application No. 64/225,563 describes a high-intake rocket engine, a shaped inner expansion nozzle, an outer aerodynamic shroud, regenerative cooling, and Mode C, Mode M dual-bell, and Mode P shrouded contours. Those features concern the engine. The present claims are limited to the vehicle integration: compact cluster feed into a hull-integrated staged aft nozzle with a moderate waist; the slide-down lampshade skirt; the twist-layered outer shell; the overlapping lip and seal; positive-pressure purge; and clearing the skirt before differential-throttle landing. Dual-bell staging alone, an engine shroud alone, and a high-intake collector alone are not the subject of the independent claims.")

h("6. PRIOR PATENTS AND PRIOR ART")
p("The following granted patents and published applications are third-party references located in a prior-patent screen. They are listed to distinguish the integrated combination. This is not a legal opinion and not an exhaustive search.")
p("Granted patents:")
c("US6318071B2, Volvo Aero AB, granted November 20, 2001, dual-bell nozzle with an inflection. https://patents.google.com/patent/US6318071B2/en")
c("US8220249B2, Mitsubishi Heavy Industries, granted July 17, 2012, dual-bell nozzle with gas introduction. https://patents.google.com/patent/US8220249B2/en")
c("US12152553B2, Stoke Space Technologies, granted November 26, 2024, annular aerospike with spaced thrust chambers. https://patents.google.com/patent/US12152553B2/en")
c("US3314609A, United Aircraft, granted April 18, 1967, vectorable plug cluster nozzle. https://patents.google.com/patent/US3314609A/en")
c("US7823376B2, Aerojet, granted November 2, 2010, plug and expansion-deflection nozzles. https://patents.google.com/patent/US7823376B2/en")
c("US5067316A, Societe Europeenne de Propulsion, granted November 26, 1991, complementary annular nozzle. https://patents.google.com/patent/US5067316A/en")
c("US4162040A, Textron, granted July 24, 1979, extendible nozzle skirt. https://patents.google.com/patent/US4162040A/en")
c("US4779799A, Rockwell International, granted October 25, 1988, extendible nozzle. https://patents.google.com/patent/US4779799A/en")
c("US7837154B2, Astrium, granted November 23, 2010, deployable heat shield with panels driven by an axially sliding ring. https://patents.google.com/patent/US7837154B2/en")
c("US8733706B1, NASA, granted May 27, 2014, transformable entry decelerator. https://patents.google.com/patent/US8733706B1/en")
c("US12187460B2, ArianeGroup, granted January 7, 2025, reusable non-ablative heat shields. https://patents.google.com/patent/US12187460B2/en")
c("US4344591A, NASA, granted August 17, 1982, multiwall thermal protection. https://patents.google.com/patent/US4344591A/en")
c("US10792891B2, Composites Horizons, overlapping ceramic-matrix tile joints. https://patents.google.com/patent/US10792891B2/en")
c("US6702300B1, NASA, granted March 9, 2004, high-temperature seal for moving structures. https://patents.google.com/patent/US6702300B1/en")
c("US5076590A, NASA, granted December 31, 1991, high-temperature brush seal. https://patents.google.com/patent/US5076590A/en")
c("US9567113B2, Boeing, granted February 14, 2017, thermal seal with thermally induced shape change. https://patents.google.com/patent/US9567113B2/en")
c("US12715621, Mark Alkire Pruitt, granted August 25, 2026, active gas-exuding heat shield for entry and reentry. https://patents.justia.com/patent/12715621")
p("Published patent applications, listed separately from granted patents:")
c("US20240083597A1, Stoke Space Technologies, published March 14, 2024, augmented aerospike nozzle. https://patents.google.com/patent/US20240083597A1/en")
c("US20200254725A1, Composites Horizons, published application for polymer-matrix and ceramic-matrix hybrid composites with overlapping tiles. https://patents.google.com/patent/US20200254725A1/en")
c("US20150353210A1, Boeing, published December 10, 2015, thermal seal with thermally induced shape change. https://patents.google.com/patent/US20150353210A1/en")
c("US20080078884A1, Astrium, published application corresponding to the deployable heat shield. https://patents.google.com/patent/US20080078884A1/en")
c("CN109455318A, Beijing Research Institute of Mechanical and Electrical Technology, published March 12, 2019, inflatable deployable reentry deceleration system. https://patents.google.com/patent/CN109455318A/en")
p("Non-patent literature:")
c("NASA, Altitude Compensating Nozzle, dual-bell operation. https://ntrs.nasa.gov/citations/20160008031")
c("Chloe Nurnberger-Genin and Ralf Stark, DLR, Experimental Study on Flow Transition in Dual Bell Nozzles, 2009. https://elib.dlr.de/62752/")
c("NASA, Further Investigations of Control Surface Seals for the X-38 Re-Entry Vehicle. https://ntrs.nasa.gov/citations/20010069994")
c("Ignazio Dimino and others, A Morphing Deployable Mechanism for Re-Entry Capsule Aeroshell, Applied Sciences, 2023. https://www.mdpi.com/2076-3417/13/5/2783")
p("Dual-bell staging, clustered shared expansion, plug and aerospike nozzles, deployable heat shields, extendable nozzle skirts, overlapping thermal-protection joints, high-temperature seals, and active gas protection are known individually. The distinction offered here is the vehicle-level combination of a cluster-fed moderate-waist hull nozzle, a slide-down lampshade reentry skirt, a twist-layered flap-material outer shell, an overlapping lip and seal, positive-pressure purge, and differential-throttle landing after the skirt is cleared.")

h("7. REFERENCE NUMERALS")
nums = [
("100", "vehicle"),
("102", "nose"),
("104", "heat-spreader overhang"),
("106", "wide main hull"),
("108", "moderate waist"),
("110", "staged converging aft section"),
("112", "inflection region"),
("114", "expanding bell"),
("116", "exit plane"),
("200", "combustor cluster"),
("202", "compact combustor"),
("204", "individual throat"),
("206", "shared expansion region"),
("208", "staged inflection"),
("210", "shared expansion wall"),
("212", "differential throttle"),
("214", "vectored exhaust"),
("300", "lampshade skirt"),
("302", "stow station"),
("304", "slide track"),
("306", "deployed skirt"),
("308", "release or retract mechanism"),
("400", "overlapping lip"),
("402", "seal"),
("404", "purge manifold"),
("406", "purge plenum"),
("408", "purge outlet"),
("410", "track interface"),
("500", "outer shell"),
("502", "chevron twist layers"),
("504", "conical twist layers"),
("506", "rounded belly layers"),
("508", "free-form layers"),
("510", "structural hull"),
("600", "architecture"),
("602", "Tier C"),
("604", "Tier M"),
("606", "Tier P"),
("608", "cooling path"),
("610", "material path"),
]
for n, name in nums:
    c(f"{n}: {name}")

h("8. CLAIMS")
claims = [
"1. A civilian launch and reentry vehicle comprising: a wide main hull; a moderate waist that tapers aft of the wide main hull without forming a deep pinch; an aft body that converges in stages and then expands to form a hull-integrated staged converging-diverging nozzle; a compact cluster of high-pressure combustors disposed inside the vehicle, each combustor having an individual throat that discharges into a shared expansion region formed by the aft body; a lampshade skirt stowed around the wide main hull and slidable downward from the wide main hull over the moderate waist; an overlapping lip at an upper seam of the lampshade skirt; and a purge path configured to supply positive-pressure purge gas to the upper seam.",
"2. The vehicle of claim 1, wherein the compact cluster comprises three to six combustors.",
"3. The vehicle of claim 1, wherein the combustors are methalox combustors, and high chamber pressure is contained in the compact combustors rather than in the wide main hull.",
"4. The vehicle of claim 1, further comprising a staged inflection in the shared expansion region, the staged inflection separating an inner expansion from an outer expansion so that an effective expansion ratio can change between sea-level operation and vacuum operation.",
"5. The vehicle of claim 1, further comprising differential throttles on the combustors, the differential throttles configured to vector exhaust by unequal thrust.",
"6. The vehicle of claim 1, further comprising a heat-spreader overhang at an upper portion of the vehicle, the overhang being rounded and optionally fitted lower on the hull.",
"7. The vehicle of claim 1, wherein the lampshade skirt is a throw-away cover or a retractable cover, and is configured to add bulk over a thinner aft section during reentry.",
"8. The vehicle of claim 1, further comprising a slide track and a release or retract mechanism configured to clear the lampshade skirt from an exit plane before a landing burn.",
"9. The vehicle of claim 1, further comprising a seal at a sliding joint between the lampshade skirt and the hull, the seal comprising a ceramic rope seal or another physical high-temperature seal.",
"10. The vehicle of claim 1, further comprising an outer shell of flap-type thermal material disposed over the lampshade skirt or the hull, the outer shell comprising twist-layered plies.",
"11. The vehicle of claim 10, wherein the twist-layered plies are arranged as chevron layers, conical layers, rounded belly layers, or free-form layers.",
"12. The vehicle of claim 1, wherein the purge path comprises a purge manifold, a purge plenum, and purge outlets opening toward the upper seam.",
"13. A method of operating a civilian launch and reentry vehicle, comprising: feeding a hull-integrated staged converging-diverging aft nozzle from a compact cluster of high-pressure combustors, each combustor discharging through an individual throat into a shared expansion region of the aft body; ascending with a lampshade skirt stowed around a wide main hull; sliding the lampshade skirt downward from the wide main hull over a moderate waist before or during reentry so that the skirt adds bulk over a thinner aft section and presents a rounded belly profile; supplying positive-pressure purge gas to an upper seam covered by an overlapping lip; and clearing the lampshade skirt before a landing burn.",
"14. The method of claim 13, further comprising differentially throttling the combustors to vector the vehicle during ascent or landing.",
"15. The method of claim 13, wherein clearing the lampshade skirt comprises retracting the skirt or releasing the skirt as a throw-away cover while the vehicle is subsonic.",
"16. The method of claim 13, further comprising operating a staged inflection so that flow separates at the inflection at low altitude and remains attached through an outer expansion at higher altitude.",
"17. The method of claim 13, further comprising covering the lampshade skirt or the hull with a twist-layered outer shell of flap-type thermal material.",
"18. The method of claim 17, wherein the twist-layered outer shell is arranged as chevron layers, conical layers, rounded belly layers, or free-form layers.",
"19. The method of claim 13, wherein the purge gas is supplied through a purge manifold and a purge plenum to purge outlets at the upper seam, including when a seal at the seam leaks.",
"20. The method of claim 13, wherein the moderate waist tapers less severely than a deep pinch, so as to retain structural stability of the aft body.",
"21. A reentry protection assembly for a vehicle having a wide main hull, a moderate waist, and a hull-integrated aft nozzle, the assembly comprising: a lampshade skirt slidable on a slide track from a stow station around the wide main hull to a deployed position over the moderate waist; an overlapping lip covering an upper seam of the lampshade skirt; a seal at a track interface of the slide track; a purge manifold and a purge plenum configured to deliver positive-pressure purge gas through purge outlets to the upper seam; and an outer shell of flap-type thermal material over the lampshade skirt, the outer shell having twist-layered plies.",
"22. The assembly of claim 21, wherein the twist-layered plies comprise chevron layers, conical layers, rounded belly layers, or free-form layers over a structural hull.",
"23. The assembly of claim 21, further comprising a release or retract mechanism configured to clear the deployed lampshade skirt before landing.",
"24. The assembly of claim 21, wherein the seal is a ceramic rope seal.",
"25. The vehicle of claim 1, wherein the vehicle is built in a Tier C commercial embodiment, a Tier M middle embodiment, or a Tier P top-end embodiment, each tier having multiple options.",
"26. The vehicle of claim 25, wherein a Tier C option comprises three or four compact combustors, a slide-down lampshade skirt, an overlapping lip, and purge gas.",
"27. The vehicle of claim 25, wherein a Tier M option comprises a cooled shared expansion wall and a deployable rounded heat-spreader overhang.",
"28. The vehicle of claim 25, wherein a Tier P option comprises six compact combustors, a free-form twist-layered outer shell, and clearance of the skirt before differential-throttle landing.",
"29. The vehicle of claim 1, further comprising a cooling path cooling the shared expansion wall or the moderate waist.",
"30. The method of claim 14, wherein, after the lampshade skirt is cleared, the differential throttling provides landing steering while the exit plane of the hull-integrated nozzle is unobstructed.",
]
for cl in claims:
    c(cl)


h("PART II. MODULAR QUICK-DROP CYLINDER SECTIONS AND PUSH-AND-TWIST INTERLOCK")
p("The ship can split apart and open. A cylindrical section can detach as a quick-drop pod. Where a twist joint is better, the sections use an interlock like pushing down on a bottle cap: block teeth engage, . Reattachment is by connecting and turning, then locking with a secondary latch. The sections can also be joined and released by the latch alone, for quick separation and connection. A caret, or chevron, tooth is preferred over a 90-degree T tooth. Other shapes may be better, including a rounded light-bulb lug, a flat light-bulb lug, or a block-bulb lug in the manner of interlocking brick building.")
p("The cylinders are quick-drop pods. Any suitable fitting may be used. A pod may be an extra safety pod or cylinder, and it may be the whole disk section or a partial disk section. A pod may instead be a fuel pod, a construction pod, or a cargo pod. The drop-pod cylinder sections use the whole space. The interior can be one room or more than one room, and it can be stocked with anything, including an extra kitchen or galley, living space, play quarters, robots, medical equipment, or any other fit. The cylinder drop-room sections are sealed, in case they are escape pods. The interiors are multi-room configurable, and they use mission loadout stocking.")

h("10. MODULAR SHIP AND QUICK-DROP PODS")
p("A modular ship (700) is assembled from cylindrical sections (702). A cylindrical section can detach as a quick-drop pod (704). The pods are interchangeable. Illustrated roles are a crew or extra-safety pod (706), a fuel or propellant pod (708), a cargo pod (710), and a construction or surface-base pod (712). A pod may occupy a full disk section (714) or a partial disk section (716).")
p("An interior volume (718) uses the whole space of the cylinder section. The interior may be a single room, or it may be divided by one or more partitions (720) into more than one room. Room fits include a galley or kitchen (722), living quarters (724), recreation or play quarters (726), a robotics bay (728), and a medical bay (730). The same volume may instead be fitted for safety or crew, fuel, cargo, or construction. Fuel pods use the volume primarily as tank volume rather than as living rooms.")
p("The cylinder drop-room sections are sealed. Each detachable full disk section or partial disk section can be independently pressure-sealed, and hermetically sealed, by pressure bulkheads and by sealable hatches and valves. After emergency separation, a detached full-disk or partial-disk pod can operate as a standalone pressurized escape pod or crew lifeboat.")
p("The interior is multi-room configurable. The same full-volume layout can be a single room or a multi-room partitioned layout. Mission loadout stocking fills that layout for the mission. Mission-swappable loadouts include a galley or kitchen, living quarters, recreation or play quarters, a robotics bay, a medical bay, emergency escape or lifeboat equipment, fuel, cargo, or construction.")
p("First-order modeled volumes, assuming a 9 m diameter cylinder and an 82 percent usable fraction, are about 313 m3 usable in a 6 m crew or safety cylinder, about 417 m3 usable in an 8 m fuel cylinder, and about 365 m3 usable in a 7 m cargo or construction cylinder. A partial half-disk is about half of the corresponding full volume. An example of three partitions adds about 540 kg and about 4 percent volume loss. These figures are modeled assumptions, not measured hardware.")

h("11. PUSH-AND-TWIST INTERLOCK RING")
p("An interlock ring (800) joins two cylindrical sections. In a push-and-twist mode, the sections are brought together by an axial push-in stroke (814) and then turned through a twist path (812) so that teeth or lugs engage. Separation reverses the twist and withdraws the section. After the turn, a secondary latch (816) locks the joint against rotation. In a latch-only mode, a latch release (818) joins or separates the sections without requiring the twist, for quick separation and connection.")
p("Three tooth families are disclosed. Ninety-degree T teeth (802) are the bottle-cap style block teeth. Caret chevron teeth (804) use angled flanks rather than 90-degree corners, and the angled flanks can draw the joint into axial preload as the ring is twisted. Block-bulb lugs (806) include rounded bulb lugs (808) and flat bulb lugs (810), including a block-bulb form like interlocking brick building. The rounded or flat bulb retains the joint in tension, shear, and bending.")
p("The ring seam uses an overlapping seam lip (820), a seam seal (822), and a seam purge (824). The lip overlaps the joint. The seal limits gas entry. The purge supplies positive pressure at the seam, consistent with the overlapping lip, seal, and purge of Part I.")
p("The unlock twist is about 3 to 10 degrees. On a 9 m ring, that is an arc travel of about 236 mm at 3 degrees, about 471 mm at 6 degrees, and about 785 mm at 10 degrees. The axial push-in stroke is modeled at about 40 to 80 mm. A chevron flank of about 12 to 28 degrees gives a modeled axial-preload ratio of about 0.21 to 0.53 of the circumferential twist force. These are first-order geometry results, not tests.")

h("12. FIRST-ORDER MODELED JOINT STRESS AND MASS")
p("The following numbers are first-order modeled mechanics on a 9 m ring joint under assumed launch axial thrust plus Max-Q bending, and under assumed belly-entry loads. They are not finite-element results and not flight tests. Notch factors are assumed handbook-style values inside the comparison bands, not measurements on this joint.")
p("Assumed notch-factor bands: 90-degree T teeth, about 3.0 to 4.0 or higher; caret chevron teeth, about 1.6 to 2.2; rounded or flat block-bulb lugs, about 1.25 to 1.6.")
p("Worst assumed case, governing nominal stress about 162 MPa, set by belly entry: T teeth at Kt 4.0 give a peak of about 649 MPa, static notch safety factor about 0.53, and fatigue notch safety factor about 0.17. Caret chevron at Kt 2.2 gives about 357 MPa, static safety factor about 0.97, and fatigue safety factor about 0.31. Block-bulb at Kt 1.6 gives about 259 MPa, static safety factor about 1.33, and fatigue safety factor about 0.42. In this worst assumed case the T and chevron peaks exceed the assumed 345 MPa yield, so the worst case would need a thicker ring, more lugs, or a lower load. That is an honest modeled limit, not a demonstrated failure.")
p("Middle assumed case, governing nominal stress about 43.9 MPa: T teeth at Kt 3.5 give about 154 MPa, static safety factor about 2.25, fatigue safety factor about 0.72. Caret chevron at Kt 1.9 gives about 83 MPa, static safety factor about 4.14, fatigue safety factor about 1.32. Block-bulb at Kt 1.42 gives about 62 MPa, static safety factor about 5.53, fatigue safety factor about 1.76.")
p("Best assumed case, governing nominal stress about 11.9 MPa: T teeth at Kt 3.0 give about 36 MPa, static safety factor about 9.7, fatigue safety factor about 3.1. Caret chevron at Kt 1.6 gives about 19 MPa, static safety factor about 18.2, fatigue safety factor about 5.8. Block-bulb at Kt 1.25 gives about 15 MPa, static safety factor about 23.3, fatigue safety factor about 7.4.")
p("Modeled joint mass versus a bolted or clamp-band flange, including a secondary latch and seam hardware: in the worst case the T joint is about 504 kg versus about 624 kg bolted, a delta of about -120 kg; chevron about 491 kg, delta about -133 kg; block-bulb about 493 kg, delta about -131 kg. In the middle case the deltas are about -89 kg, -100 kg, and -99 kg. In the best case the deltas are about -29 kg, -39 kg, and -38 kg. A negative delta means the modeled twist joint is lighter than the modeled bolted baseline. This is not a measured mass saving, and lug machining can change it.")
p("Secondary latch anti-rotation, assumed capacities: two latches at 80 kN give about 720 kN-m; three latches at 120 kN give about 1620 kN-m; four latches at 160 kN give about 2880 kN-m. An emergency standalone latch-release mode uses the latch alone.")
p("Ring-seam purge, first-order slot model after an overlapping lip: worst residual gap 1.0 mm, about 1.80 kg/s and about 1297 kg over 12 minutes; middle gap 0.4 mm, about 0.57 kg/s and about 410 kg; best gap 0.15 mm, about 0.17 kg/s and about 119 kg.")

h("13. PART II TIER OPTIONS")
p("Each of Tier C, Tier M, and Tier P can hold more than one option.")
p("Tier C options include a latch-only quick connection, a simple T-tooth or lug ring, one full-cylinder pod, and a single-room interior. A Tier C fuel, cargo, or safety pod may use the same ring.")
p("Tier M options include a caret chevron twist ring plus a secondary latch, a full or partial disk pod, a multi-room interior, and an overlapping seam lip with purge.")
p("Tier P options include rounded or flat block-bulb lugs plus redundant latches, interchangeable crew or safety, fuel, cargo, and construction pods, full or partial disk sections, multi-room fitted interiors including galley, living, play, robotics, and medical fits, and a lip, seal, and purge at the ring seam.")

h("14. PART II PRIOR PATENTS AND PRIOR ART")
p("A screen of granted patents and published applications found push-and-lock rings, bayonet joints, breech locks, clamp bands, rotating tooth separation rings, and detachable crew modules. Examples include US4763470A, Spring collar coupling, Rockwell International, granted August 16, 1988; DE2231549B2, bayonet joint locking between missile sections, Bayern-Chemie, published February 8, 1979; WO2026074212A1, Separation system for spacecraft, Airbus Defence and Space, published April 9, 2026, which uses circumferential teeth and a rotating ring; EP0576814A1, clamp-band connection of cylindrical components, published January 5, 1994; US6827313B1, multi-crew modules, granted December 7, 2004; US11878816B2, reusable modular spacecraft, granted January 23, 2024; and CN119975853A, on-orbit module docking with a primary lock and a secondary lock, published May 13, 2025. Bottle-cap interlocking and stud-brick interlocking are also known outside spacecraft.")
p("Those references show that twist locks, tooth rings, clamp bands, secondary locks, and detachable modules are known separately. The distinction offered for Part II is the combination of interchangeable full or partial disk quick-drop cylinder pods, including full-volume one-room or multi-room interiors, with a push-and-twist ring that prefers caret chevron teeth or rounded or flat block-bulb lugs over 90-degree T teeth, a secondary latch after turning or a latch-only quick release, and an overlapping seam lip, seal, and positive-pressure purge. This screen is not a legal opinion.")

h("15. PART II REFERENCE NUMERALS")
for line in [
"700: modular ship",
"702: cylindrical section",
"704: quick-drop pod",
"706: crew or extra-safety pod",
"708: fuel pod",
"710: cargo pod",
"712: construction pod",
"714: full disk section",
"716: partial disk section",
"718: interior volume",
"720: partition",
"722: galley or kitchen",
"724: living quarters",
"726: recreation or play quarters",
"728: robotics bay",
"730: medical bay",
"800: interlock ring",
"802: ninety-degree T teeth",
"804: caret chevron teeth",
"806: block-bulb lug",
"808: rounded bulb lug",
"810: flat bulb lug",
"812: twist path",
"814: axial push-in stroke",
"816: secondary latch",
"818: latch-only release",
"820: overlapping seam lip",
"822: seam seal",
"824: seam purge",
]:
    c(line)

h("16. PART II CLAIMS")
claims2 = [
"31. A civilian modular spacecraft comprising: a modular ship formed of cylindrical sections that can split apart; at least one cylindrical section configured as a quick-drop pod, the quick-drop pod being a full disk section or a partial disk section; and an interlock ring joining the cylindrical section to the ship, the interlock ring having teeth or lugs that engage by an axial push and a twist, wherein the teeth or lugs comprise caret chevron teeth, rounded bulb lugs, flat bulb lugs, or block-bulb lugs, and wherein a secondary latch locks the interlock ring after the twist, or a latch joins and releases the cylindrical section without the twist.",
"32. The spacecraft of claim 31, wherein the quick-drop pod is a crew or extra-safety pod, a fuel pod, a cargo pod, or a construction pod.",
"33. The spacecraft of claim 31, wherein an interior volume of the quick-drop pod uses the whole space of the cylindrical section and is one room or more than one room.",
"34. The spacecraft of claim 33, wherein the interior volume is multi-room configurable and uses mission loadout stocking, and is fitted as a galley or kitchen, living quarters, recreation or play quarters, a robotics bay, a medical bay, emergency escape or lifeboat equipment, safety or crew space, fuel volume, cargo, or construction equipment.",
"35. The spacecraft of claim 31, wherein the interlock ring comprises caret chevron teeth having angled flanks, the caret chevron teeth being used instead of ninety-degree T teeth.",
"36. The spacecraft of claim 31, wherein the interlock ring comprises rounded bulb lugs or flat bulb lugs.",
"37. The spacecraft of claim 31, wherein the interlock ring comprises block-bulb lugs that interlock in the manner of brick building.",
"38. The spacecraft of claim 31, wherein reattachment comprises connecting the cylindrical section, turning the cylindrical section, and then locking the secondary latch.",
"39. The spacecraft of claim 31, wherein the latch alone provides quick separation and quick connection.",
"40. The spacecraft of claim 31, further comprising an overlapping seam lip, a seam seal, and a seam purge at a seam of the interlock ring.",
"41. The spacecraft of claim 31, wherein the twist that unlocks the interlock ring is about 3 degrees to about 10 degrees.",
"42. The spacecraft of claim 31, wherein the quick-drop pod is the partial disk section.",
"43. A method of separating and reattaching a cylindrical quick-drop pod of a civilian modular spacecraft, comprising: unlocking an interlock ring by twisting the cylindrical section so that teeth or lugs disengage, the teeth or lugs being caret chevron teeth, rounded bulb lugs, flat bulb lugs, or block-bulb lugs; separating the cylindrical section as a quick-drop pod that is a full disk section or a partial disk section; and reattaching by connecting the cylindrical section, turning the cylindrical section, and locking a secondary latch, or connecting and releasing by the latch alone.",
"44. The method of claim 43, wherein an interior of the quick-drop pod uses the whole space as one room or as more than one room, is multi-room configurable, and uses mission loadout stocking as a galley or kitchen, living quarters, recreation or play quarters, a robotics bay, a medical bay, emergency escape or lifeboat equipment, safety or crew space, fuel, cargo, or construction equipment.",
"45. The method of claim 43, further comprising purging a seam of the interlock ring while an overlapping seam lip and a seam seal limit gas entry.",
"46. The spacecraft of claim 31, wherein the spacecraft is built in a Tier C option, a Tier M option, or a Tier P option, the Tier C option comprising a latch-only connection or T teeth and a single-room full-cylinder pod, the Tier M option comprising caret chevron teeth, a secondary latch, and a full or partial disk pod, and the Tier P option comprising block-bulb lugs, redundant latches, interchangeable pod roles, and a multi-room interior.",
"47. The spacecraft of claim 31, wherein the cylinder drop-room section is sealed, so that a detached full disk section or partial disk section can serve as an escape pod.",
"48. The spacecraft of claim 47, wherein the cylinder drop-room section is independently pressure-sealed and hermetically sealed by pressure bulkheads and sealable hatches and valves, and operates after emergency separation as a standalone pressurized escape pod or crew lifeboat.",
"49. The spacecraft of claim 31, wherein the interior volume is multi-room configurable and uses mission loadout stocking, the mission loadout being swappable among a galley or kitchen, living quarters, recreation or play quarters, a robotics bay, a medical bay, emergency escape or lifeboat equipment, fuel, cargo, and construction.",
"50. The method of claim 43, further comprising sealing the cylinder drop-room section before separation, and, after emergency separation, operating the detached full disk section or partial disk section as a standalone pressurized escape pod or crew lifeboat.",
]
for cl in claims2:
    c(cl)

h("9. ABSTRACT")

p("A civilian launch and reentry vehicle uses its aft body as a hull-integrated staged converging-diverging nozzle. A compact cluster of high-pressure combustors, each with an individual throat, feeds the shared expansion so the wide hull is not the high-pressure chamber. A moderate waist avoids a deep pinch. A slide-down lampshade skirt is stowed around the widest hull on ascent, slides down over the waist for rounded belly reentry, and is retracted or released before landing. An overlapping lip, a seal, and positive-pressure purge protect the skirt seam. A twist-layered outer shell of flap-type thermal material covers the skirt or hull. Differential throttling of the cluster steers the vehicle, including during landing after the skirt is cleared. The ship may also be modular: cylindrical sections detach as quick-drop pods, including crew or safety, fuel, cargo, and construction pods, as a full or partial disk, with an interior that uses the whole volume as one room or more than one room. The cylinder drop-room sections are sealed, in case they are escape pods. The interiors are multi-room configurable and use mission loadout stocking. The sections join by a push-and-twist interlock using caret chevron teeth or rounded or flat block-bulb lugs, then a secondary latch, or by the latch alone, with an overlapping seam lip, seal, and purge.")

doc = SimpleDocTemplate(OUT, pagesize=letter, leftMargin=0.85*inch, rightMargin=0.75*inch, topMargin=0.85*inch, bottomMargin=0.7*inch, title="MYSTERIUM-BUNDLE-11", author="the project")
doc.build(story, onFirstPage=header_footer, onLaterPages=header_footer)
os.chmod(OUT, 0o600)
print("wrote", OUT)
