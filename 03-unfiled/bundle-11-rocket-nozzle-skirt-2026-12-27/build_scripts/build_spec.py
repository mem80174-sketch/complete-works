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

h("9. ABSTRACT")
p("A civilian launch and reentry vehicle uses its aft body as a hull-integrated staged converging-diverging nozzle. A compact cluster of high-pressure combustors, each with an individual throat, feeds the shared expansion so the wide hull is not the high-pressure chamber. A moderate waist avoids a deep pinch. A slide-down lampshade skirt is stowed around the widest hull on ascent, slides down over the waist for rounded belly reentry, and is retracted or released before landing. An overlapping lip, a seal, and positive-pressure purge protect the skirt seam. A twist-layered outer shell of flap-type thermal material covers the skirt or hull. Differential throttling of the cluster steers the vehicle, including during landing after the skirt is cleared.")

doc = SimpleDocTemplate(OUT, pagesize=letter, leftMargin=0.85*inch, rightMargin=0.75*inch, topMargin=0.85*inch, bottomMargin=0.7*inch, title="MYSTERIUM-BUNDLE-11", author="the project")
doc.build(story, onFirstPage=header_footer, onLaterPages=header_footer)
os.chmod(OUT, 0o600)
print("wrote", OUT)
