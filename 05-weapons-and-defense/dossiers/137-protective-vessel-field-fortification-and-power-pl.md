# 137 Protective vessel, field fortification and power platforms

## Purpose (message IDs only)


## Design statement message IDs


## Versions retained

- Nov 12: noted the navy would want the ships.
- Nov 26: the military lines were sealed as names only, with the release policy .
- Nov 28: 28 non-harm lines were released and drafted as civilian twins PN-5A to PN-5D.
- Nov 30: PN-5A to PN-5D waited for an export check .
- Dec 2: the military version of the submarine-ship hybrid, just the ship with no weapons.
- Dec 10: private defensive narrowing sims.
- Dec 20: defense packet built; PN-5B and PN-5D filed inside the HelioMesh bundle.
- Dec 23: filed as Parts 2 to 8 of the defense bundle; PN-5A and PN-5C retired.

## Latest complete design

Purpose: non-weapon protective, logistics and rescue versions of the platforms, meant to keep people safe.

Protective vessel: the military version of the submarine-ship hybrid. The filing gives a faceted hardened hull, an internal damper-first gyro, active trim and submersible storm ballast, and quiet hybrid electric propulsion. The full vessel design (see the Submarine-ship hybrid dossier) also has the 200 m minimum depth at the top of the vessel, an optional outer shell and hexcomb flood compartments.

Signature panels: adaptive emissivity tiles over a fluid skin that moves heat into a phase-change sink, plus a transparent-panel optical relay. The fuller stealth design is in the Stealth and heat-signature skins dossier.

Field platforms: a hardened interlocking shelter core built by an extending-leg builder frame; a multi-fuel solid-oxide fuel-cell and aluminum-seawater power router; decontamination and unexploded-ordnance clearance tooling; and an orbital personnel recovery spider pod. The source ideas are the extending-leg builder and mobile hive , fuel and power mixes , all-purpose attachments , cleanup  and rescue spiders .

Power logistics: beamed power from orbital or high-altitude relays to forward bases and field hospitals with a perimeter shutoff and storage buffer; folding receivers on wheeled or tracked carriers; authenticated beam control that cuts the beam if the receiver cannot be verified; and solar-electric tugs for repositioning satellites and delivering modules. These come from HelioMesh.

Cross-system links: the pilot-safety decoy concept with flood, empty and seal fluid lines; cloud-avoiding beam routing and the post-storm microwave link; and the space aid unit, mapping and radar mesh.

Tiers: C, M and P with options per part (T/55.txt:327-371).

This record is private and covers only non-weapon protective, logistics and rescue hardware.

## What is in the filed text

- Filing of 12/23/2026 (64/229,159), T/55.txt:107-139: Protective vessel.
- Filing of 12/23/2026 (64/229,159), T/55.txt:141-176: Signature-management panels.
- Filing of 12/23/2026 (64/229,159), T/55.txt:178-213: Field shelter, builder, power router, decon and clearance tooling, recovery pod.
- Filing of 12/23/2026 (64/229,159), T/55.txt:215-244: Beamed power to forward bases.
- Filing of 12/23/2026 (64/229,159), T/55.txt:246-270: Mobile receivers.
- Filing of 12/23/2026 (64/229,159), T/55.txt:272-301: Authenticated beam control.
- Filing of 12/23/2026 (64/229,159), T/55.txt:303-325: Solar-electric logistics tugs.
- Filing of 12/23/2026 (64/229,159), T/55.txt:327-371: Tiers and options.
- Filing of 12/23/2026 (64/229,159), T/55.txt:373-410: Cross-system combinations.
- Filing of 12/19/2026 (64/224,727), T/45.txt:105-518: Civilian submarine-ship hybrid.
- Filing of 12/21/2026 (64/225,565), T/50.txt:1378-1887: Civilian twins PN-5B, remote power and fuel.
- Filing of 12/21/2026 (64/225,565), T/50.txt:1640-1890: Civilian twins PN-5D, logistics, vehicles and methods.


## Missing or altered

- The military vessel (T/55.txt:107-139) is a four-part summary. It says shallow-submerged storm transit and leaves out the 200 m minimum depth , the optional outer shell and the hexcomb compartments. Those are filed for the civilian vessel at T/45.txt:132 and 222.
- The modeled results for the vessel and field platforms (T/55.txt:131-136, 203-209) are typed-in values in run_unfiled_nonsecret_step4.py:266-281. The signature-panel result (T/55.txt:162-170) compares against a fixed 340 K reference and treats lower emission as better, while the Dec 10 narrowing found that matching the background is the goal (DEFENSIVE-MILITARY-NARROWING.md:85-90). On Dec 23 requested whether these had been through a maxed Step 4  and was told they had.
- Parts 5 to 8 each end with a one-line placeholder, "Prior working notes on ..." (T/55.txt:243, 269, 301, 324). Their parts were drafted from named-only sealed lines (S-L3, S-L6, S-L7, S-L8) in upgrade_all_4_packets.py:176 onward. The civilian forms are at T/50.txt:1413-1415 and T/50.txt:405-427.
- The cross-system section still has broken wording after the Dec 23 cleanup: a stray closing parenthesis at T/55.txt:379-385, a doubled "energy-degradation and decontamination" at 386-395, and an unclosed parenthesis at 399-410.
- Twelve of the 28 released civilian twins (PN-5A and PN-5C) were never filed as a set. The owner released them on Nov 28  and they waited for export review . I found no message that chose to file only PN-5B and PN-5D on Dec 20. On Dec 23 accepted retiring PN-5A and PN-5C  after the overlap check. The two slices that check called truly unfiled are the hazmat decon tent set (TW-13) and the seismic-isolated water reserve (TW-16); both are optional-drafted parts lists. the decontamination ideas  are filed in T/29.
- The decon and clearance tooling and the recovery pod are named parts with no internal structure in T/55. Rescue spider detail is filed at T/49.txt:774-805 and T/50.txt:370-404.
- Weapon-related sealed lines stay out by name only.

## Assumed values (not measured)

- project gave: 200 m minimum depth at the top of the vessel . Breathable space aid unit for 4 people .
- Assumed value: Roll, drag and submergence figures; infrared flux and contrast figures; fuel-cell efficiency, deployment time and safety factor; under 10 ms shutoff; 2.5 to 10 kW reception; 5.8 GHz link.

## Parts, assembly and drawings

Parts and assembly steps are in each Part of T/55.txt:107-325. Drawings: (FIG. 2 to 9). Counsel notes: 09-tests-and-sims/day-one-full-audit-2026-12-20/bundled-6-ready-2026-12-23/BUNDLE-05-MYSTERIUM-DEFENSE-STEALTH-ARMOR-452M/PRIVATE-COUNSEL-DO-NOT-UPLOAD/B4-MYSTERIUM-MIL-001__05-MYSTERIUM-MIL-001-PRIOR-PATENT-AND-PRIOR-ART.md.

## Scope note

Read all 2 rows tagged to this entry in MESSAGE-MAP.csv, searched all rows for military, navy, defensive, fortification, decon, rescue spider, space tug, PN-5, and checked ALL-tagged design changes. Quoted 55 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 157), (row 3061), (row 3066), (row 3070), (row 3075), (row 3080), (row 3081), (row 3086), (row 3093), (row 3102), (row 3103), (row 3413), (row 3414), (row 3415), (row 3416), (row 3419), (row 3732), (row 3790), (row 3825), (row 4200), (row 4211), (row 4212), (row 6201), (row 7344), (row 7345), (row 8093), (row 8094), (row 8097), (row 8100), (row 8103), (row 8121), (row 8143), (row 8147), card@30673 (row 8156), (row 8191), (row 8202), (row 8203), (row 8521), card@31736 (row 8522), (row 8697), (row 8698), (row 8701), (row 8702), (row 8704), (row 8707), (row 8708), (row 8709), (row 8710), (row 8711), (row 8722), (row 8723), (row 8724), (row 8725). Private, non-weapon only. The body armor, antimatter trap, stealth skins and military spider have their own dossiers.

## Test inputs

- Intended purpose: Protect crews and supply remote bases and rescue sites without weapons.
- Metric that matters: Vessel roll and storm survivability at the 200 m depth; shelter deployment time and load margin; delivered power and fuel saved per site; beam shutoff reliability.
- Strongest real-world alternative: A conventional naval logistics ship, a standard field shelter with diesel generators, and a fuel-convoy supply chain.
- Versions to test separately: Filed four-part vessel; military vessel with the full submarine-ship hybrid features; field platform set; beamed-power logistics set.
- Combinations from the full day-one set: Submarine-ship hybrid, New fuel and power mixes, Hybrid battery and capacitor store, HelioMesh and HelioMesh Prime, the spider builder and hive, Meteorite-style interlocking layers, Body armor and the engine tech. requested for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech , and for sealed and unfiled items to be included . Syldrun is the control layer required in every test .
- Earlier models: 03-unfiled/unfiled-sealed-nonsecret-2026-12-20/step4/run_unfiled_nonsecret_step4.py; 04-trade-secrets/trade-secrets-private/PRIVATE-NARROWING-SIMS-DEC10/sims/narrowing_sims.py; 10-step4/step4-all-sunday-0928/run_step4.py; 10-step4/09-new-ideas/run-pick5/twin/PN-5-CIVILIAN-TWIN-PROVISIONAL-DRAFT-.md
