import re
P='/workspace/legal/provisional-packets-new/MYSTERIUM-BUNDLE-002/01-MYSTERIUM-BUNDLE-002-SPECIFICATION.md'
s=open(P).read()
px=open('/workspace/cargo-extratier-/partx.md').read().strip('\n')
def rep(old,new,count=1):
    global s
    assert s.count(old)>=1, old[:80]
    s=s.replace(old,new,count)

# title
rep("NON-LETHAL HARDEN-ON-COMMAND PROTECTIVE ARMOR, AND RECONFIGURABLE FLUID-GEL COMPUTING MEDIA",
    "NON-LETHAL HARDEN-ON-COMMAND PROTECTIVE ARMOR, RECONFIGURABLE FLUID-GEL COMPUTING MEDIA, AND STRETCHED OR ENLARGED HEXCOMB-RIBLET CARGO HULLS WITH ACTIVE EXTRA-TIER STABILITY, BALLAST, AND AIR-DRAFT CONTROL")
rep("discloses eight standalone, self-contained modular hardware and system inventions (Parts I through VIII) together with a unified cross-system integration architecture (Part IX)",
    "discloses nine standalone, self-contained modular hardware and system inventions (Parts I through VIII and Part X) together with a unified cross-system integration architecture (Part IX)")
rep("illustrated in the accompanying drawings (FIG. 1 through FIG. 18)","illustrated in the accompanying drawings (FIG. 1 through FIG. 20)")
rep("architectural acoustic noise-reshaping structures, non-lethal protective harden-on-command personal armor, and reconfigurable dielectric fluid-gel computing media.",
    "architectural acoustic noise-reshaping structures, non-lethal protective harden-on-command personal armor, reconfigurable dielectric fluid-gel computing media, and container-cargo ship hulls with active extra-tier stability, ballast, and air-draft control.")
rep("The disclosure provides eight standalone modular inventions and a ninth cross-system integration architecture:",
    "The disclosure provides eight standalone modular inventions, a ninth cross-system integration architecture, and a tenth standalone modular invention:")
anchor="- **Part IX (FIG. 17 - FIG. 18, numerals 900-906):** Cross-system integration architecture linking Parts I through VIII to each other, to companion unfiled systems, and to verified filed U.S. Provisional Patent Applications."
rep(anchor, anchor+"\n\n- **Part X (FIG. 19 - FIG. 20, numerals 1000-1014):** A stretched or enlarged hexcomb-riblet container-cargo hull with a sleek slightly rounded bow, rounded-tip micro-riblet film, hexcomb sandwich decks, hatch covers and bulkheads, a retractable waterline collar, and a tamper-protected active stability, ballast-trim, wind-heel, and air-draft controller that sets the maximum safe extra on-deck container tier count and stack height.")
# sheet counts
s=s.replace("/18)**","/20)**")
fig18="- **Part IX"  # noop
old22=[l for l in s.split('\n') if l.startswith('[0022]')][0]
add = ("\n\n[0023] **FIG. 19 (Sheet 19/20)** is a side profile and midship cross-section of the stretched or enlarged hexcomb-riblet cargo hull (1000) showing the sleek slightly rounded bow (1001), the rounded-tip micro-riblet hull film (1002), hexcomb sandwich deck, hatch-cover and bulkhead panels (1003), the retractable waterline collar (1004), the hull-flush fouling and wave sensor set (1005), the extra-tier container stack envelope (1006) with baseline and extra deck tiers, the air-draft sensor (1007), and the air-draft clearance line.\n\n"
       "[0024] **FIG. 20 (Sheet 20/20)** is a block diagram of the active stability, ballast-trim, wind-heel, and air-draft control system showing the loading and stability computer (1008), ballast tanks (1009), ballast and trim control unit (1010), and the stability, ballast, and air-draft controller (1011) protected by opaque potting (1012), a key-erase tamper-detection mesh (1013), and an authorized owner re-key interface (1014).")
rep(old22, old22+add)
# renumber bill and abstract paragraphs
rep("[0051] Every reference numeral below","[0059] Every reference numeral below")
rep("[0052] A modular, tamper-protected hardware ecosystem","[0060] A modular, tamper-protected hardware ecosystem")
rep("Every reference numeral below (67 unique numerals across non-overlapping blocks 100-906)","Every reference numeral below (82 unique numerals across non-overlapping blocks 100-1014)")
rep("its designated drawing sheet (FIG. 1 through FIG. 18)","its designated drawing sheet (FIG. 1 through FIG. 20)")
rep("## UNIFIED BI-DIRECTIONALLY MATCHED BILL OF PARTS AND REFERENCE NUMERALS (PARTS I - IX)","## UNIFIED BI-DIRECTIONALLY MATCHED BILL OF PARTS AND REFERENCE NUMERALS (PARTS I - X)")
# insert part X before bill heading
h="## UNIFIED BI-DIRECTIONALLY MATCHED BILL OF PARTS AND REFERENCE NUMERALS (PARTS I - X)"
rep(h, px+"\n\n"+h)
# table IX row add? add Part X row after Part VIII row
row=[l for l in s.split('\n') if l.startswith('| Part VIII: HyperID Standalone')][0]
rep(row, row+"\n\n| Part X: Stretched/Enlarged Hexcomb-Riblet Cargo Hull with Active Extra-Tier Stability, Ballast, and Air-Draft Control (1000-1014) | Part II Super Cable (sensor, controller, and ballast-valve power/data), Part III Command Vehicle & Fleet (terminal handling coordination), Part VI Noise Reshaping (machinery and accommodation noise), Part IX backbone and tamper layer (904, 906), MYSTERIUM-BUNDLE-001 / SEACITY-001 (sea-city and tube-track systems) | 64/204,951 (Nov 23, 2026, floating fibre-reinforced module and foam-cored pontoon); 64/204,976 (Nov 23, 2026, lightweight hull structure for large floating structures); 64/209,404 (Dec 1, 2026, vehicle/field-platform completions); 64/218,343 (Dec 11, 2026, keyed sensor admission); 64/218,617 (Dec 12, 2026, modular assembly, safety & BOM) |")
rep("#### Table IX-1: Cross-System Tie-In Matrix (Parts I - VIII Verified","#### Table IX-1: Cross-System Tie-In Matrix (Parts I - VIII and Part X Verified")
# bill rows
last=[l for l in s.split('\n') if l.startswith('| 906 |')][0]
rows = [
"| 1000 | Stretched or Enlarged Hexcomb-Riblet Cargo Hull | Container-ship hull lengthened or enlarged to recover bow-reshaping slot loss and carry more containers | Shipbuilding steel hull with stretched parallel midbody or enlarged length, beam and depth | 1 per ship, FIG. 19 |",
"| 1001 | Sleek Slightly Rounded Bow | Reduces calm-water and head-sea resistance with a reduced entrance half-angle and small stem-nose radius | Welded steel bow section, stem nose radius about 0.05-0.30 m | 1 per ship, FIG. 19 |",
"| 1002 | Rounded-Tip Micro-Riblet Hull Film | Streamwise micro-riblets with sharp yet slightly rounded tips reduce skin-friction drag | Foul-release film or molded coating on underwater hull | Hull wetted surface, FIG. 19 |",
"| 1003 | Hexcomb Sandwich Deck, Hatch-Cover and Bulkhead Panels | Increases stiffness per mass in decks, hatch covers, bulkheads and secondary structure | Steel hexcomb, or aluminum honeycomb core with steel faces and galvanic isolation | Decks, hatches, bulkheads, FIG. 19 |",
"| 1004 | Retractable Waterline Collar | Stowed flush while cruising; deployed in heavy seas to damp roll, heave and slap | Hexcomb or baffled collar with hydraulic or electric retraction | Waterline perimeter, FIG. 19 |",
"| 1005 | Hull-Flush Fouling and Wave Sensor Set | Monitors biofilm growth on the riblet film and wave conditions ahead of and alongside the hull | Hull-flush electrode, piezo, and pressure sensors | Hull-flush locations, FIG. 19 |",
"| 1006 | Extra-Tier Container Stack Envelope | Defines baseline and extra on-deck container tiers and the maximum permitted stack height | ISO container stacks with lashing bridges and stack supports | On and above weather deck, FIG. 19 |",
"| 1007 | Air-Draft Sensor and Route Clearance Monitor | Measures or computes air draft from waterline to highest point and compares with bridge, canal and crane clearances | Rangefinder, draft gauges, route clearance database | Mast or deckhouse top, FIG. 19 |",
"| 1008 | Loading and Stability Computer | Computes GM, steady wind-heeling angle and deck-edge immersion angle from loading plan, tank levels, drafts, motion and wind | Marine computer with inclinometers and motion sensors | Bridge / control room, FIG. 20 |",
"| 1009 | Ballast Tanks | Hold low ballast water that lowers KG and corrects heel and trim | Double-bottom and wing tanks with seawater ballast | Below and beside holds, FIG. 20 |",
"| 1010 | Ballast and Trim Control Unit | Transfers ballast among tanks to correct heel and trim and to restore GM for extra tiers | Ballast pumps, remotely operated valves, tank-level gauges | Pump room, FIG. 20 |",
"| 1011 | Active Stability, Ballast, and Air-Draft Controller | Sets maximum safe extra-tier count and stack height from stability, wind-heel, ballast and air-draft limits | Embedded controller linked to 1005, 1007, 1008, 1010 | Control room, FIG. 20 |",
"| 1012 | Opaque Tamper-Protective Potting | Encapsulates controller and computer to prevent inspection or probing | Opaque dielectric potting compound | Controller and computer enclosures, FIG. 20 |",
"| 1013 | Key-Erase Tamper-Detection Mesh | Detects drilling, opening or probing and erases stored cryptographic and route-limit signing keys | Conductive traces, light sensors, continuity loops | Inside potting, FIG. 20 |",
"| 1014 | Authorized Owner Re-Key Interface | Restores keys after authorized service and accepts owner stop command | Authenticated owner service port | Controller enclosure, FIG. 20 |",
]
rep(last, last+"\n\n"+"\n\n".join(rows))
# abstract
rep("and (VIII) a standalone reconfigurable fluid/gel computing and optical-identity medium, all governed",
    "(VIII) a standalone reconfigurable fluid/gel computing and optical-identity medium, and (X) a stretched or enlarged hexcomb-riblet container-cargo hull with a sleek slightly rounded bow, rounded-tip micro-riblet film, hexcomb sandwich decks, hatch covers and bulkheads, a retractable waterline collar, and a tamper-protected active stability, ballast-trim, wind-heel, and air-draft controller that sets the maximum safe extra on-deck container tier count and stack height, all governed")
open(P,'w').write(s)
print('done')
