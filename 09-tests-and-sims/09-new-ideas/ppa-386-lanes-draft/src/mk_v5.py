
s=open('PPA-386-spec-v4-dec10.md').read
def rep(old,new,cnt=1):
    global s
    assert s.count(old)==cnt,(old[:60],s.count(old))
    s=s.replace(old,new)

# summary
rep("prisms around the field that aim light at lane points, including a reverse-prism arrangement (6.10).",
    "prisms around the field that aim light at lane points, including a reverse-prism arrangement (6.10); a six-arm shaper with arms 60 degrees apart (6.11); and shapers of a single material or of a hybrid of carbon steel and UHMW-PE (6.11, 6.14).")
# brief description
rep("- FIG. 16: dimples and diodes along a shaper line or arm, in a straight or other planform.\n",
    "- FIG. 16: dimples and diodes along a shaper line or arm, in a straight or other planform.\n- FIG. 17: a six-arm shaper with arms 60 degrees apart, compared with a plus and a plus with an X.\n- FIG. 18: hybrid shaper forms: a core with a locked or bolted facing, a zoned shaper, and a body with inserts.\n")
# 6.9 making
rep("a set of interchangeable shapers or toothed inserts with different pitches may be kept.",
    "a set of interchangeable shapers or toothed inserts with different pitches may be kept. A hybrid shaper (6.11) is made from two such parts: a bar of carbon steel is cut, and a strip of UHMW-PE sheet is sawn or milled to size; the strip is slid into a milled dovetail or captured groove, or is fixed with screws through slotted holes, with ordinary shop tools.")
rep("half-length arms 9600 are bolted to the hub and full-length arms 9601 span the bed.",
    "half-length arms 9600 are bolted to the hub and full-length arms 9601 span the bed; for six arms 9613, three bars are crossed at the hub at 60 degrees, or six arms are fixed to the hub at 60 degrees.")
# 6.11 six-arm paragraph after staggering
i=s.index("**Planform, size and material of the shaper (FIG. 15).**")
six="""**Six arms at 60 degrees (FIG. 17).** The shapers may be six arms 9613 about the hub 9583, spaced 60 degrees apart, that is three bars crossing at the hub, each bar divided at the centre into a smooth zone and a notched zone. It is an option beside the plus (four arms 90 degrees apart) and the plus with an X (eight arms 45 degrees apart). Estimate (geometry only, with an assumed measure): taking the effect of a bar on a lane as the cosine of the angle between the lane direction and the normal of the bar, the worst lane direction lies halfway between two neighbouring bar lines, and the effect there is the cosine of half the angle between the lines: 0.7071 for the plus (45 degrees), 0.8660 for six arms (30 degrees) and 0.9239 for the plus with an X (22.5 degrees). Six arms are three bars, against two for the plus and four for the plus with an X. The measure is assumed and was not tested on a built device.

"""
s=s[:i]+six+s[i:]
# hybrid paragraph after planform paragraph (ends with "chosen for the medium.")
old="Every part of the apparatus (the shaper, its teeth, pins, arms, joints, the lane walls and the bed) may be made of any one material or of a combination or hybrid of materials 9610, chosen for the medium.\n"
hyb="""
**Hybrid shaper material (FIG. 18).** The shaper 9510, or any arm or segment of it, may be of a single material (carbon steel or UHMW-PE) or of a hybrid of the two, as options that stay selectable beside each other and beside the single materials. The hybrids are:
- **Core and facing.** A core 9614 of carbon steel that carries the bending load and conducts heat, with a facing 9615 of UHMW-PE on the face of the shaper that meets the lane bed and its carrier, the facing being held to the core by a locking groove 9616 (a dovetail or captured groove), by screws or bolts 9616 through slotted holes, or by a bond, so that a worn facing is replaced without replacing the core. A locked or bolted facing is free to slide and expand with temperature; a bonded facing joins the bending stack of the core and is held by the bond.
- **Zoned.** One zone of carbon steel and the other of UHMW-PE, for example a smooth zone 9511 of carbon steel and a notched zone 9512 of UHMW-PE, or the reverse, joined at the boundary 9514.
- **Body with inserts.** A body of UHMW-PE with an edge, a tip, a tooth or a pin 9617 of carbon steel set in it.

Facing thickness: a locked facing of at least about 2 millimeters (assumed, no published figure found) and a bolted facing of at least 10 millimeters (a published installation guide for UHMW-PE sheet gives 10 to 12 millimeters for countersunk bolts) were used in the runs of 6.14; a facing may be thicker. Estimate (first-order model; the duty of bed depth, speed, hours and temperature is assumed; not measured): for the same limit of 0.5 millimeter deflection over an assumed span of 0.30 meter, a bar of carbon steel needed 3.0 millimeters and a bar of UHMW-PE needed 14.0, 16.5 and 47.5 millimeters in the best, mid and worst assumed duties; in the worst assumed duty the UHMW-PE bar reached a peak temperature of 82.16 C against the published service limit of 82.2 C, while a steel core of 3.0 millimeters with a locked UHMW-PE facing of 2 millimeters reached 71.52 C; and in a published sand-slurry test carbon steel wore 1.6 times as fast as UHMW-PE (relative abrasion 160 against 100), a facing keeping the longer wear life while the core carries the load. A bonded plastic facing on a steel core was not feasible in the worst assumed duty (assumed 70 C) because the published thermal expansion of UHMW-PE (198 micrometers per meter per C) against carbon steel (11.5) puts too much stress in the facing, so a locked or bolted facing is used where the bar runs warm. A steel edge, tip, tooth or pin in a plastic body wears 1.6 times faster than the plastic around it (same published test), which shortens the life of such an insert. As in 6.12, a hybrid is made in Version A from a steel bar and a plastic strip with ordinary shop tools, and in Version B the work units of 64/209,179 cut, fit and swap the strips through the coupler.
"""
assert s.count(old)==1
s=s.replace(old, old+hyb)
# 6.12 step 2
rep("half-length arms, staggering, tilts, jointed segments, planforms, adjustable comb pins, a field zone, diodes and dimples, and prisms or a prism with a reverse prism, under a controller that senses demand.",
    "half-length arms, a six-arm shaper at 60 degrees, staggering, tilts, jointed segments, planforms, hybrid-material shapers, adjustable comb pins, a field zone, diodes and dimples, and prisms or a prism with a reverse prism, under a controller that senses demand.")
# 6.14 tier paragraph before numerals
tier="""
**Tiers and the choice of material.** the owner grades the versions Commercial, Military and Private, in that order, Commercial being the lowest grade and Private the best. Any grade may use any shaper material or hybrid of 6.11 and any option of this application; the choice is made for the use and its cost, and a higher grade may use an option of a lower grade. The runs of Dec 10, 2026 ranked the shaper materials in six standing tiers: tier 1 cheapest-best, tier 2 cheapest-fastest, tier 3 cheapest-fastest-best, and tiers 4, 5 and 6, the same three each divided by 1 plus the highest U.S. net import reliance of the materials used, so that a U.S.-abundant supply ranks above an imported one (USGS Mineral Commodity Summaries 2026: carbon steel 13 percent, stainless steel 79, aluminum 60, silicon photodiodes 50, light-emitting diodes 100; UHMW-PE has no USGS figure and was set at 0, assumed). Each tier was run in a worst, a mid and a best assumed duty, with 1, 2, 3, 4, 6 or 8 bars, and the preferred embodiment above. The scores are ranking indexes, not dollars or days; the inputs marked assumed were not measured; nothing was built.

Outcome of the runs. Carbon steel led the worst-case tiers 1, 2 and 3. UHMW-PE led the worst-case tiers 4, 5 and 6 and every mid-case and best-case tier. Stainless steel and aluminum led no tier. A hybrid led no tier when its extra made parts (the facing piece and the fixing, 2 per bar) were counted in full at the made-part weight of the case (weight 1.0000). The locked carbon steel core with a UHMW-PE facing (the first hybrid of 6.11) leads on physics in 9 of the 18 cells, the worst-case tiers 1 to 6 and the mid-case tiers 1 to 3, and is the pick there when those extra made parts cost little or nothing, for example when they are made in house or on the same line. Its break-even weights for the extra made parts, as a share of the made-part weight of the case, run from 0.0035 to 0.1928, as the table shows; above the weight in a cell, the single material leads that cell.

| Tier | Worst case: single material that leads | Worst case: hybrid break-even weight | Mid case: single material that leads | Mid case: hybrid break-even weight | Best case: single material that leads | Best case: hybrid break-even weight |
|---|---|---|---|---|---|---|
| 1 cheapest-best | carbon steel | 0.1928 | UHMW-PE | 0.0124 | UHMW-PE | none |
| 2 cheapest-fastest | carbon steel | 0.1408 | UHMW-PE | 0.0080 | UHMW-PE | none |
| 3 cheapest-fastest-best | carbon steel | 0.0349 | UHMW-PE | 0.0035 | UHMW-PE | none |
| 4 cheapest-best, U.S. supply | UHMW-PE | 0.0258 | UHMW-PE | none | UHMW-PE | none |
| 5 cheapest-fastest, U.S. supply | UHMW-PE | 0.0055 | UHMW-PE | none | UHMW-PE | none |
| 6 cheapest-fastest-best, U.S. supply | UHMW-PE | 0.0060 | UHMW-PE | none | UHMW-PE | none |

"none" means that the single material leads even when the extra made parts cost nothing (weight 0). The hybrids are included for breadth and for uses where replacing a worn facing or the stiffness of the steel core matters; they are not claimed to lead where the table shows none. Each figure is for the best configuration of the grid (bar count, pins, sensing) found for that material or hybrid in that cell.
"""
rep("\n### 6.13 Reference numerals", tier+"\n### 6.13 Reference numerals")
# numerals
rep("- 9591: light lane walls;", "- 9613: six arms at 60 degrees; 9614: core of a hybrid shaper; 9615: facing of a hybrid shaper; 9616: locking groove, screw or fixing of the facing; 9617: edge, tip, tooth or pin insert of a hybrid shaper\n- 9591: light lane walls;")
# claims
claims="""
76. The lane apparatus of claim 1, wherein the shaper, or each of the shapers where two or more are used, has a core of carbon steel and a facing of ultra-high-molecular-weight polyethylene on a face of the shaper that faces the lane bed, the facing being held to the core by a locking groove, by a fastener or by a bond, so that a worn facing can be replaced without replacing the core.

77. The lane apparatus of claim 76, wherein the facing is held by a locking groove and is at least about 2 millimeters thick, or is held by bolts and is at least 10 millimeters thick.

78. The lane apparatus of claim 1, wherein one of the smooth zone and the notched zone of the shaper is of carbon steel and the other is of ultra-high-molecular-weight polyethylene.

79. The lane apparatus of claim 1, wherein the shaper has a body of ultra-high-molecular-weight polyethylene and an edge, a tip, a tooth or a pin of carbon steel set in the body.

80. The lane apparatus of claim 23, wherein three of the shapers cross at a hub so as to form six arms spaced 60 degrees apart.
"""
rep("\n## 8. ABSTRACT", claims+"\n## 8. ABSTRACT")
rep("Options include two or more staggered or tilted shapers, half-length arms,","Options include two or more staggered or tilted shapers, a six-arm shaper, hybrid-material shapers, half-length arms,")
open('PPA-386-spec-v5-dec10.md','w').write(s)
print(len(s))
