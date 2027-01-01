# -*- coding: utf-8 -*-
"""OPTIONS-AS-PROBLEMS: every unpicked optional design choice rewritten as an open problem with no answer. Source ids only in the internal appendix."""
from pathlib import Path
FS=Path(__file__).resolve.parent.parent
# (section, problem text, source id(s), source file)
S="SPACE-AND-RECOMBINE-PASS-2026-11-18.md"; H="HEATING-COOLING-MEDIA-2026-11-18.md"; K="KEYS-LOCKS-CLOCKS-2026-11-18.md"; NMF="FULL-REPORT-POOL-2026-11-18.md (Section 5) / work-pool-2026-11-18/results/newmedia.json"; B="BIOMIMETIC-LIBRARIES-2026-11-18.md (Section 4)"; M="HEATING-COOLING-MEDIA-2026-11-18.md / FULL-REPORT-POOL-2026-11-18.md (Section 3)"; D="DERATING-2026-11-18.md"
SECTIONS=[
("A. Sizes, steps and build rules",[
 ("The jump in speed between the workstation tier and the datacentre tier is far bigger than any other step on your ladder. What would you do about the empty space between them?","N1",S),
 ("Your smallest named product is still much bigger than a single light lane on one tower. What should exist below it, and what would it be allowed to use for cooling?","N2",S),
 ("The best way to cool and run the stack is different in a cold place, a hot place, space, under the sea and underground. How would you let each place have its own best setting instead of one setting for all?","N3",S),
 ("Above your best build there is a gap where only the strongest cooling reaches the widest builds. What, if anything, belongs on the step above 'best', and what would it need that does not exist yet?","N4",S),
 ("Your projections for the later generations come in low, middle and high versions with no names. Should those steps be named, and what should a buyer be told each one means?","N5",S),
 ("Today the three lines (commercial, military, private) share one endpoint area, sized for the best line. The slower lines may carry area they do not need. How would you size the endpoint area for each line?","N6",S),
 ("Tiles come in one size. Small builds waste a large share of their tile area on round-up. How would you size tiles so small builds waste less, and what does that do to how tiles are tested?","N7",S),
 ("The hollow core in the tower can be sized in many ways, and the slot it must fit is fixed. How would you choose the core size so nothing in the slot is left empty?","N8",S),
 ("There are several places a latch can sit, and each costs a different amount of speed, heat and ruggedness. How would you lay out the latch levels so a buyer can pick one?","N9",S),
 ("A laser gate per lane is the simplest, but it is the most parts. How many lanes should share one gate, and what would you measure to find out?","N10",S),
 ("The area for spare lanes is not charged anywhere in the saved builds, and some builds would need more area if it were. How should spare lanes be counted, and how many of them should each line carry?","N11",S),
 ("Towers along a die edge are all turned the same way, and the leftover edge length goes unused. How would you turn the towers along an edge to use more of it?","N12",S),
]),
("B. Media, places and heat-path materials",[
 ("The cooling classes in the saved builds are assumed numbers, not numbers built from named materials. How would you want each class to be defined, and by what?","MC1",H),
 ("You mentioned plant and animal materials. Which of them, if any, should be a named family of pastes, waxes, fats and fibres, and what would one family have to do for your tower?","MC2",H),
 ("The coolant in the cavity has to be safe for your parts and for people. Is there a plant-derived liquid that could do the job, and how would you know?","MC3",H),
 ("A moving liquid metal could carry heat out of the cavity if something moved it with no moving parts. What would move it, and what would stop it from harming the stack?","MC4",H),
 ("When the stack gates off and on, heat comes in bursts. What could soak up a burst and give it back later, and how big would it have to be?","MC5",H),
 ("A module on the Moon has no air to carry heat away. What, in or around it, could help hold or move heat there?","MC6",H),
 ("A shock or an earthquake hits the stack in all directions. What could soften it without adding heat or touching the light path?","MC7",H),
 ("In places that corrode things, one leak or a bit of moisture ends a part. What rule would you set for sealing and drying a case?","MC8",H),
 ("At the bottom of the sea the case is crushed from outside. How would you balance pressure without letting water near the optics?","MC9",H),
 ("Starting cold needs heat before the stack can run. Where would that heat come from, and how little could be stored to do it?","MC10",H),
 ("Each place has its own medium and role for cooling. How would you want each place described so the same part works in all of them?","MC11",H),
 ("Ten hard places (Moon, Mars, corrosion, dust, deep sea, radiation, shock, cold start and more) each have a unique problem. What should be written down first for each?","MC12",H),
]),
("C. Rotating parts, keys, locks and clocks",[
 ("Two spinning parts can overlap in plan without touching, if they sit at different heights. What could such an overlap carry that a fixed part cannot?","KC1",K),
 ("The space freed when the fan is removed has nothing in it. What could turn in that space to move heat from the hot side to a cooler side?","KC2",K),
 ("A pump for the coolant could use several turning parts at once. What would drive it, and how would you keep the flow steady when the drive is not?","KC3",K),
 ("Shutters and cyclers need a gate that opens at set times. What would set the opening and what would hold it between steps?","KC4",K),
 ("Slow parts like pumps and shutters need a time reference slower than the core. What could be that reference, and how steady must it be?","KC5",K),
 ("Pump and shutter timing could follow a fixed schedule. How would you write the schedule down, and how would it change with load?","KC6",K),
 ("Turning parts push back on their mount. In space or under shock that push can matter. What would you do about it?","KC7",K),
 ("Two turning parts could pass motion without touching. What would let them do that, and how much could they pass?","KC8",K),
 ("Anything that turns for years wears out where it touches. What would carry the turning part with nothing touching?","KC9",K),
 ("The set of turning parts could itself be carried and turned. Does that help any job, and which?","KC10",K),
 ("Space has no air and a radiator that has to turn. What would join a turning radiator to the loop, and what would move heat between loops there?","KC11",K),
 ("Some variants need to be locked, tamper-evident or accessible only to some people. How many levels of access should exist, and who holds each?","KC12",K),
]),
("D. New-material families (the new-media step)",[
 ("Your magnets and your organic materials could meet inside a paste or gel on the tower top. What would you want that mixture to do, and how would you tell it did?","NM-TS-M01",NMF),
 ("A layer can be a good conductor of heat and clear to light at once only with great care. What would you put in the same layer to do both?","NM-TS-M02",NMF),
 ("The same liquid could carry coolant and light through the hollow core. What would that liquid be, and how would you keep the light path clean?","NM-TS-M03",NMF),
 ("A gate and a rotor joint could both be closed by a magnet acting on the material between them. What material, and what would it close against?","NM-TS-M04",NMF),
 ("A heat store could sit inside a scaffold of another material. What goes in the store, what holds it, and what has to be true after a thousand cycles?","NM-TS-M05",NMF),
 ("Fibres in ice or in a wax store could change how it behaves. Which fibre, which fill, and what would you want it to do under load?","NM-TS-M06",NMF),
 ("Covers and fills could be made of natural fill in an aerogel or foam. What would you want from the combination that neither has alone?","NM-TS-M07",NMF),
 ("A paste could act like a switch if its state changed with something you control. What would change it, and what would it switch?","NM-TS-M08",NMF),
 ("Mixed gases could fill a sealed space. What would you want a gas mix to do there?","NM-TS-M09",NMF),
 ("A powder could damp a vibration. Which powder, in what cell, and how would you test that it did?","NM-TS-M10",NMF),
]),
("E. Heat-path and cooling-medium options from the media pass",[
 ("The side of the tower holds heat in. How would you get more of it out, and how much room does the side give you?","graphite wrap 50 to 100 um (media pass)",M),
 ("The film between the tower top and the lid limits how much heat leaves. What would you want in that film to lower its resistance without raising its cost?","tungsten- or SiC-filled paste (media pass)",M),
 ("A paste could be made to conduct better along one direction. What would you use to line it up, and how would you know it stayed lined up?","aligned BN paste (media pass)",M),
 ("The coolant in the cavity may boil for a big gain, but today the fluids that work best are toxic or flammable. What would you want from a boiling coolant that is safe?","R134a-class boiling fluid (media pass)",M),
 ("A single-phase liquid in the cavity is safe but weaker. What would you do with a plain liquid to make up the difference?","water cavity (media pass)",M),
 ("A store that soaks up heat should be small, cheap and reusable. What would it be made of, and how would it be held?","sodium acetate / copper store (media pass)",M),
 ("Cold start and reverse mode need heat on demand. What would make that heat, and how would you keep it from leaking while it waits?","wax or zeolite heater (media pass)",M),
 ("The wrap around the tower carries heat to the plate, but the metals that conduct best are costly or heavy. What could carry heat cheaply and lightly?","copper-tungsten wrap (media pass)",M),
]),
("F. Ideas taken from nature (trees, roots, plants, helices)",[
 ("The coolant has to reach many places from one pipe. How would you split the flow so the pump works less and no place starves?","Murray tree manifold",B),
 ("If one column or one channel fails, the rest should keep running. How would you lay out channels so a break does not starve the others, without using much more length?","reticulate loop veins",B),
 ("Openings or emitters laid out on a regular grid make unwanted copies of the beam. How would you place them to avoid that?","golden-angle aperiodic arrays",B),
 ("The slow path in TwinPath needs a lot of path length in a little area. How would you fit that length in, and what would it do to the loss?","spiral delay line",B),
 ("A pressure wall made of wound fibre can be thin if wound the right way. How would you wind a pipe or hose wall under pressure?","54.7-degree winding",B),
 ("Reverse mode and the flood gate need something that triggers with no power. What would trigger them by temperature alone?","helical bimetal gate",B),
 ("Power to the tower loses heat in the lines. How would you shape the lines so the same copper loses less?","constant-current-density power tree",B),
 ("Coolant hoses in the freed fan space must not collapse when bent or squeezed. How would you build one that does not?","spiral-rib hose",B),
 ("A tether between moving parts has to flex without breaking and without taking much force. How would you build one?","stranded or umbilical tether",B),
 ("A solid heat carrier has to be moved in a tight space. What would move it, and at what angle or pitch?","helical screw conveyor",B),
 ("A layer could pick out one colour of light and pass the rest. What kind of layer could do that in your stack?","cholesteric helical mirror",B),
 ("Covers and shells could be grown or shaped from living or natural material. What would you want from one that other covers do not give?","mycelium, bark and cork covers",B),
]),
("G. Options raised while testing losses (derating study)",[
 ("The first cooling measures work in the paper numbers but lose most of their gain in the worst case. What would you change in the heat path to keep it?","C1 (derating study)",D),
 ("The cavity coolant may not flow as well as the paper numbers assume. What would you do to protect heat removal when the pump or channel is worse than planned?","C2 (derating study)",D),
 ("The light source sits on the package and adds heat there. What would you do to keep it from heating the stack, and what would you lose?","C4 (derating study; the un-picked placement)",D),
 ("Some losses show up only in the worst corner. Which of them would you design out, which would you test for, and which would you accept?","C3 (derating study)",D),
]),
]
n=0; ap=[]; body=[]
for title,items in SECTIONS:
    body.append(f"\n## {title}\n")
    for txt,sid,fl in items:
        n+=1; pid=f"P-{n:03d}"
        body.append(f"**{pid}.** {txt}\n"); ap.append((pid,sid,fl))
head=f"""# Open problems for you to solve (18 Nov 2026) — PRIVATE

> **Simple version**
> Every option the optional and you have not picked is written here as an open problem with no answer. {n} problems, numbered P-001 to P-{n:03d}. Each one is yours to solve in your own words, and an answer you give becomes yours, logged word for word with the date. Nothing here is a design, a claim or a recommendation. Counsel decides inventorship.
> Where each problem came from is listed only in the internal appendix at the end. The problems themselves contain no answers and no option names.
> Nothing was filed, sent, paid or shared.

the words (, 18 Nov 2026, via the parent chat): required full inventor credit. (Logged as relayed by the parent agent.)

How to answer: pick any number, say what you would do or what you would try first, in your own words. A few words are enough. "No" and "skip" are valid answers.
"""
app=["\n\n---\n\n## Internal appendix (not part of the problems): where each came from\n","| Problem | Source option | File |","|---|---|---|"]
for pid,sid,fl in ap: app.append(f"| {pid} | {sid} | {fl} |")
app.append("\nThe optional's earlier options are not adopted. Anything not picked by you stays an open problem. Items with a source in the media pass marked 'optional-derived' were found in analysis from handbook-class values, not from your words.")
(FS/"OPTIONS-AS-PROBLEMS-2026-11-18.md").write_text(head+"\n".join(body)+"\n".join(app)+"\n",encoding="utf-8")
print("problems",n)
