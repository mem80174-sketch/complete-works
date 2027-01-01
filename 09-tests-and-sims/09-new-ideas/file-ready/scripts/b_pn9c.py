"""Build PN-9C (JX-PPA-039): #379 heat-activated split cells on the exhaust of heat-making hosts (#260 #330 #331 #348).
Writes only ../../packet-JX-PPA-039-PN-9C/. No military, nuclear, space (#318/#322) or held new-fuel (#319) matter."""
import json, os, re
from pk import *
DK, SH = 'JX-PPA-039', 'PN-9C'
PK = '/workspace/legal/09-new-ideas/packet-JX-PPA-039-PN-9C/'
os.makedirs(PK + 'src', mode=0o700, exist_ok=True); os.chmod(PK, 0o700)
S = json.load(open('../outputs/maximprove_.json'))['379']['lane']
W_ = {
 '-a': ('', '.'),
 '-b': ('', "."),
 '': ('', '... .'),
 '': ('', ''),
 '#0739': ('', "?"),
 '#0740': ('', ''),
 '': ('', '... .'),
 '': ('', 'Always reroute idles and extra energy appropriately'),
 '': ('', '. ...'),
 '': ('Nov 27, 2026, ~5:17-', '... .'),
 '': ('Nov 27, 2026, ~5:49-', "... . ..."),
 '': ('', '... . ...'),
 '': ('', ""),
}
def q(k): return f'"{W_[k][1]}" ({k.split("-")[0]}, {W_[k][0]})'
TITLE = 'Heat-activated split cells on the exhaust of heat-making hosts: an exhaust lane with a thermoelectric skin, a warm-side cascade with heat reuse and storage, and sealed ion-conducting split cells kept conducting by the waste heat and run in either direction, routed by a control layer'
F = []
# FIG 1 ladder
b = ''
for i, (n, s, s2) in enumerate([(9401, 'C: thermoelectric skin on the exhaust jacket', 'heat to electricity'), (9402, 'M: warm-side cascade', 'electricity + heat used as heat + stores'), (9403, 'P: heat-activated split cells', 'waste heat keeps the cells conducting; both directions')]):
    y = 760 - i * 160; b += R(150, y, 480, 76) + T(390, y + 32, s, 'middle', 13) + T(390, y + 56, s2, 'middle', 11) + lead(630, y + 38, 680, y + 38, n)
    if i: b += arrow(390, y + 160, 390, y + 78)
b += T(150, 900, 'every lower tier stays selectable; the control layer may run more than one', 'start', 11) + lead(150, 895, 110, 870, 9404) + lead(150, 560, 100, 520, 9400)
F.append(page(DK, 1, 'Exhaust lane tiers C, M and P', b))
# FIG 2 lane section
b = R(80, 430, 660, 90) + T(410, 480, 'exhaust flow', 'middle', 12) + arrow(120, 500, 220, 500) + arrow(600, 500, 700, 500)
b += R(80, 400, 660, 30) + R(80, 520, 660, 30) + ''.join(R(110 + k * 75, 360, 55, 40) for k in range(8)) + R(80, 330, 660, 30, DASH)
b += R(80, 550, 660, 40, 'stroke-dasharray="2,3"') + R(560, 180, 160, 90) + T(640, 230, 'heat store', 'middle', 12) + L(700, 330, 700, 270) + L(100, 330, 100, 250) + L(100, 250, 560, 250)
b += R(150, 140, 130, 60) + T(215, 175, 'heat use', 'middle', 11) + L(215, 200, 215, 250) + R(330, 140, 150, 60) + T(405, 175, 'electric store', 'middle', 11) + L(405, 200, 405, 360, 'stroke-dasharray="1,3"')
b += R(300, 640, 220, 80) + T(410, 685, 'split cell zone', 'middle', 12) + L(410, 590, 410, 640) + R(600, 640, 90, 60) + T(645, 675, 'damper', 'middle', 11) + L(645, 590, 645, 640)
b += lead(90, 480, 50, 610, 9411) + lead(740, 415, 770, 420, 9412) + lead(600, 380, 770, 370, 9413) + lead(740, 345, 770, 320, 9414) + lead(720, 225, 770, 200, 9415) + lead(150, 170, 110, 120, 9416) + lead(480, 170, 520, 120, 9417)
b += lead(740, 570, 770, 580, 9418) + lead(690, 670, 760, 720, 9419) + lead(520, 680, 560, 760, 9420) + lead(80, 470, 50, 420, 9410)
b += T(410, 820, 'section along the exhaust path (not to scale)', 'middle', 11)
F.append(page(DK, 2, 'Exhaust lane: jacket, thermoelectric skin, warm-side loop, stores, heat use and split cell zone', b))
# FIG 3 split cell stack
b = ''
for k in range(3):
    y = 250 + k * 190
    b += R(200, y, 420, 40) + R(200, y + 40, 420, 10, 'stroke-dasharray="2,2"') + R(200, y + 50, 420, 14) + R(200, y + 64, 420, 10, 'stroke-dasharray="1,2"') + R(200, y + 74, 420, 40) + R(190, y + 114, 440, 16)
    b += L(200, y, 190, y + 130) + L(620, y, 630, y + 130)
b += R(140, 220, 540, 600, DASH) + R(110, 200, 600, 640, 'stroke-dasharray="1,4"')
b += lead(620, 270, 700, 260, 9424) + lead(620, 295, 700, 300, 9422) + lead(620, 307, 700, 340, 9421) + lead(620, 319, 700, 380, 9423) + lead(620, 344, 700, 420, 9425) + lead(630, 372, 700, 460, 9426)
b += lead(200, 300, 130, 320, 9427) + lead(140, 600, 90, 620, 9428) + lead(110, 760, 80, 800, 9418)
b += T(410, 900, 'three repeat units shown; count set by test', 'middle', 11)
F.append(page(DK, 3, 'Sealed split cell stack in the jacket zone', b))
# FIG 4 variants
b = ''
for i, (n, s) in enumerate([(9431, 'both held'), (9432, 'one and one'), (9433, 'combos'), (9434, 'open side (air is part of the item)')]):
    x = 120 + (i % 2) * 330; y = 220 + (i // 2) * 330
    b += R(x, y, 250, 200) + L(x + 125, y, x + 125, y + 200, 'stroke-width="4"') + T(x + 125, y + 230, s, 'middle', 12) + lead(x + 250, y + 30, x + 290, y + 10, n)
    if i == 0: b += T(x + 62, y + 105, 'side 1', 'middle', 11) + T(x + 188, y + 105, 'side 2', 'middle', 11)
    if i == 1: b += T(x + 62, y + 105, 'one held', 'middle', 11) + T(x + 188, y + 105, 'one held', 'middle', 11) + L(x + 20, y + 150, x + 105, y + 150, DASH)
    if i == 2: b += L(x, y + 100, x + 250, y + 100) + T(x + 62, y + 60, 'A', 'middle') + T(x + 188, y + 60, 'B', 'middle') + T(x + 62, y + 160, 'C', 'middle') + T(x + 188, y + 160, 'D', 'middle')
    if i == 3: b += L(x + 250, y + 20, x + 250, y + 180, 'stroke="white" stroke-width="3"') + ''.join(L(x + 250, y + 30 + j * 30, x + 280, y + 30 + j * 30, 'stroke-dasharray="3,3"') for j in range(5))
b += lead(245, 300, 60, 180, 9430) + T(410, 900, 'the heavy line is the ion-conducting layer', 'middle', 11)
F.append(page(DK, 4, 'Split cell variants: both held, one and one, combos, and an open side', b))
# FIG 5 control
b = box(80, 200, 170, 60, 'temperature sensors', 9441, tx=120, ty=170) + box(320, 200, 180, 60, 'heat router', 9442, tx=560, ty=180)
b += box(80, 400, 160, 60, 'C lane') + box(330, 400, 160, 60, 'M lane') + box(580, 400, 160, 60, 'P lane')
b += box(320, 560, 180, 60, 'energy ledger', 9443, tx=560, ty=560) + box(320, 700, 180, 70, 'output router:|use, store, return', 9444, tx=560, ty=720) + box(320, 860, 180, 60, 'with / without', 9445, tx=560, ty=880)
b += arrow(250, 230, 318, 230) + arrow(380, 260, 160, 398) + arrow(410, 260, 410, 398) + arrow(440, 260, 660, 398) + arrow(160, 460, 380, 558) + arrow(410, 460, 410, 558) + arrow(660, 460, 440, 558) + arrow(410, 620, 410, 698) + arrow(410, 858, 410, 772)
b += lead(320, 215, 260, 120, 9440)
F.append(page(DK, 5, 'Control layer routing heat among the lanes and routing the energy out', b))
# FIG 6 hosts
b = ''
for i, (n, s) in enumerate([(9451, 'carrier at a store-feed dock'), (9452, 'bond break-down / build-up unit'), (9453, 'cleanup processing with|built-in backup supply'), (9454, 'grid-tied backup generator,|double connections')]):
    x = 110 + (i % 2) * 330; y = 200 + (i // 2) * 360
    b += R(x, y, 260, 160) + ''.join(T(x + 130, y + 75 + j * 16, part, 'middle', 11) for j, part in enumerate(s.split('|'))) + L(x + 260, y + 120, x + 300, y + 120) + R(x + 200, y + 160, 80, 40) + T(x + 240, y + 185, 'lane', 'middle', 10)
    b += lead(x + 130, y, x + 170, y - 30, n) + lead(x + 280, y + 190, x + 300, y + 230, 9455)
b += L(110 + 260 + 330, 560 + 60, 760, 620) + L(110 + 260 + 330, 560 + 100, 760, 660) + T(770, 640, 'grid', 'start', 10)
F.append(page(DK, 6, 'Hosts fitted with the exhaust lane', b))
# FIG 7 reverse
b = box(150, 220, 200, 70, 'released energy out', None) + box(470, 220, 200, 70, 'electric input', 9462, tx=700, ty=210)
b += R(260, 420, 300, 180) + L(410, 420, 410, 600, 'stroke-width="4"') + T(335, 515, 'side 1', 'middle') + T(485, 515, 'side 2', 'middle') + lead(560, 440, 640, 400, 9420)
b += arrow(320, 418, 250, 292) + arrow(570, 292, 500, 418) + R(200, 700, 420, 60) + T(410, 735, 'exhaust heat keeps the cell conducting', 'middle', 12) + arrow(410, 698, 410, 602) + lead(620, 730, 680, 760, 9461)
b += lead(260, 560, 180, 640, 9463) + T(410, 870, 'forward: held reactants release energy; reverse: electric input restores them', 'middle', 11) + lead(260, 440, 170, 400, 9460)
F.append(page(DK, 7, 'Running the split cell in either direction with the same waste heat', b))
# FIG 8 build chain
steps = [(9471, 'materials'), (9472, 'parts: jacket, TE modules,|cells, stores, sensors'), (9473, 'subassemblies: TE skin,|sealed cell stack, warm loop'), (9474, 'assembly on the host'), (9475, 'test: leaks, heat-up,|power, heat use, overhead'), (9476, 'tier assignment|C / M / P')]
b = ''
for i, (n, s) in enumerate(steps):
    y = 150 + i * 135; b += box(260, y, 300, 80, s, n, tx=610, ty=y + 30)
    if i: b += arrow(410, y - 55, 410, y - 2)
b += lead(260, 190, 160, 160, 9470)
F.append(page(DK, 8, 'Build chain: materials to parts, subassemblies, assembly, test and tier', b))
sheets = drawings(F, PK, SH + '-drawings')
NUM = {9400: 'exhaust lane', 9401: 'C tier: thermoelectric skin lane', 9402: 'M tier: warm-side cascade lane', 9403: 'P tier: heat-activated split cell lane', 9404: 'buyer-option rule',
       9410: 'host exhaust path', 9411: 'exhaust duct', 9412: 'heat-collecting jacket', 9413: 'thermoelectric skin', 9414: 'warm-side loop', 9415: 'heat store', 9416: 'heat-use outlet', 9417: 'electric store', 9418: 'insulation', 9419: 'damper',
       9420: 'split cell stack', 9421: 'ion-conducting layer', 9422: 'first electrode', 9423: 'second electrode', 9424: 'first sealed chamber', 9425: 'second sealed chamber', 9426: 'interconnect', 9427: 'cell seal', 9428: 'jacket contact plate',
       9430: 'split cell variants', 9431: 'both-held cell', 9432: 'one-and-one cell', 9433: 'combo cell', 9434: 'open-side cell',
       9440: 'control layer', 9441: 'temperature sensors', 9442: 'heat router', 9443: 'energy ledger', 9444: 'output router', 9445: 'with / without selector',
       9451: 'carrier at a store-feed dock', 9452: 'bond break-down / build-up unit', 9453: 'cleanup processing with built-in backup supply', 9454: 'grid-tied backup generator with double connections', 9455: 'lane module',
       9460: 'two-direction operation', 9461: 'heat path from the exhaust', 9462: 'electric input', 9463: 'restored reactants',
       9470: 'build chain', 9471: 'materials', 9472: 'parts', 9473: 'subassemblies', 9474: 'assembly on the host', 9475: 'test', 9476: 'tier assignment'}
drawn = set(int(x) for s in F for x in re.findall(r'>(9[0-9]{3})<', s))
assert drawn <= set(NUM), drawn - set(NUM)
missing = sorted(set(NUM) - drawn)
w, m, bst = S['worst'], S['mid'], S['best']
spec = f"""# PROVISIONAL APPLICATION FOR PATENT

**Docket:** {DK} ({SH}) · **Inventor:** the project, California

## TITLE
{TITLE}

{CROSSREF}

In particular, the waste-heat cascade (phase-change store and thermoelectric harvester) of 64/206,028 (PPA-17), the heat-assisted conversion of 64/205,065 (PPA-FS-D), the control layer of 64/205,084 (PPA-FS-F), the store-feed arrangement of 64/205,061 (PPA-FS-C), and the bond, cleanup and grid-backup items of 64/209,404 (PN-8BC) are used here. Reference numerals in this application are 9400-9476 and do not reuse numerals of those applications or of the applications JX-PPA-037 and JX-PPA-038.

## 2. FIELD
Recovery and use of waste heat from engines, generators, processing units and other heat-making hosts, including ion-conducting cells that are kept active by that heat.

## 3. BACKGROUND
Engines, generators and processing units reject much of their energy as hot exhaust. Public public solid-oxide and proton-conducting ceramic cells conduct ions only when hot (roughly 400-600 degrees C for proton ceramics and 600-1000 degrees C for solid-oxide cells), so they are normally heated on purpose. Thermoelectric modules turn a part of a temperature difference into electricity. the filed applications already describe a waste-heat cascade into a store and a thermoelectric harvester, and heat used to help conversions.

## 4. SUMMARY
In the words, about a public solid-oxide cell: {q('-a')} And: {q('-b')}

(Accurate physics: in such a cell the heat does not open the material; it lets ions hop through the ceramic. the point, that waste heat can switch a material on so it releases energy, and that the cell can run in reverse, is kept.)

An exhaust lane 9400 on a heat-making host has three tiers, and every lower tier stays selectable:
- **C tier 9401:** a thermoelectric skin 9413 on a heat-collecting jacket 9412.
- **M tier 9402:** a warm-side cascade. The skin's cool side is a warm-side loop 9414 whose heat is used as heat, with a heat store 9415 and an electric store 9417, as in the {q('')} and {q('#0739')}
- **P tier 9403:** heat-activated split cells 9420. They are placed where the exhaust holds the ion-conducting layer at its conducting temperature, so the waste heat that would be lost keeps the cells working. The cells are sealed and hold both reactants, one and one, or combos, and may run in either direction.

A control layer 9440 routes the heat among the lanes and routes the energy out, in the words {q('')} and {q('')}.

## 5. BRIEF DESCRIPTION OF THE DRAWINGS
- FIG. 1: lane tiers C, M and P.
- FIG. 2: section of the exhaust lane.
- FIG. 3: sealed split cell stack in the jacket zone.
- FIG. 4: split cell variants.
- FIG. 5: control-layer routing.
- FIG. 6: hosts fitted with the lane.
- FIG. 7: two-direction operation with the same waste heat.
- FIG. 8: the build chain.

## 6. DETAILED DESCRIPTION
Figures in this section are first-order model estimates (**sim**) or public physics limits. They are not measurements. Ranges are worst / mid / best for exhaust at {w['T_hot_C']:.0f} / {m['T_hot_C']:.0f} / {bst['T_hot_C']:.0f} degrees C, thermoelectric figure of merit ZT {w['ZT']} / {m['ZT']} / {bst['ZT']} (assumed), and a fixed overhead of 50 / 20 / 5 W on a 40 kW heat load (assumed). Larger, steadier heat sources gain most, as stated: {q('')}

### 6.1 Exhaust lane (FIG. 2)
**Parts.**
1. A host exhaust path 9410 with an exhaust duct 9411.
2. A heat-collecting jacket 9412: stainless steel or nickel alloy, finned inside.
3. A thermoelectric skin 9413: modules whose material is chosen by temperature (bismuth telluride class near the cool end; skutterudite, half-Heusler or silicon-germanium class nearer the hot end).
4. A warm-side loop 9414: water or thermal oil channels on the skin's cool face.
5. A heat store 9415, which may be a phase-change store of 64/206,028.
6. A heat-use outlet 9416, for example cooking, space or water heat, or process heat.
7. An electric store 9417 (battery or other store) with its converter.
8. Insulation 9418.
9. A damper 9419 that sends exhaust to the split cell zone or past it.

**Limits (public physics, then sim).** The Carnot limit is {w['carnot_pct']} / {m['carnot_pct']} / {bst['carnot_pct']} % of the heat with a 25 degree C sink. A thermoelectric skin with a 25 degree C sink gives about {w['C_skin_electric_pct']:.1f} / {m['C_skin_electric_pct']:.1f} / {bst['C_skin_electric_pct']:.1f} % electricity, net of overhead (C tier). If the skin's cool side is held at about 80 degrees C and that heat is used as heat (share used 50 / 70 / 85 %, assumed), about {w['M_cascade_use_pct']} / {m['M_cascade_use_pct']} / {bst['M_cascade_use_pct']} % of the heat is put to use. Counted fairly as work-equivalent, this is {w['M_cascade_work_eq_pct']} / {m['M_cascade_work_eq_pct']} / {bst['M_cascade_work_eq_pct']} % (M tier).

### 6.2 Heat-activated split cells (FIG. 3, FIG. 4)
The split cell stack 9420 has repeat units. Each unit has:
1. an ion-conducting layer 9421, for example yttria-stabilised zirconia, doped ceria, or a proton-conducting barium zirconate / cerate ceramic;
2. a first electrode 9422 and a second electrode 9423;
3. a first sealed chamber 9424 and a second sealed chamber 9425;
4. an interconnect 9426 of ferritic stainless steel;
5. a cell seal 9427 of glass-ceramic.

A jacket contact plate 9428 carries exhaust heat into the stack, and insulation 9418 surrounds it.

**Placement.** The stack is placed in the part of the jacket where the exhaust holds the layer in its conducting range. If the exhaust is cooler than that range, the P lane stays off and the heat goes to the M lane. In the model this happens at the worst-case {w['T_hot_C']:.0f} degrees C. The mid case of {m['T_hot_C']:.0f} degrees C is at the low end of the public proton-ceramic range and is set by test. The best case of {bst['T_hot_C']:.0f} degrees C lies inside both ranges.

**Variants (FIG. 4).** In the words, the cells may "" ():
- a both-held cell 9431 with both reactants sealed in;
- a one-and-one cell 9432 with one reactant on each side;
- a combo cell 9433 with several sections;
- an open-side cell 9434, where air is part of the item.

Where no air is part of the item, the chambers are sealed. Reactant pairs are those of public sealed solid-oxide cells, for example a metal and its oxide on one side with a hydrogen and steam atmosphere. They are chosen by test, and only low-hazard pairs are used.

### 6.3 Two-direction operation (FIG. 7)
In two-direction operation 9460, a heat path from the exhaust 9461 keeps the cell conducting in both directions. Forward, the held reactants release energy. In reverse, an electric input 9462 makes restored reactants 9463, so the cell is recharged, as in the words "Plus in reverse" (). Public thermodynamics (NIST-JANAF water tables) gives the share of the splitting energy that heat, not electricity, can pay at the cell temperature: about {w['P_heat_share_of_recharge_pct']} / {m['P_heat_share_of_recharge_pct']} / {bst['P_heat_share_of_recharge_pct']} % at {w['T_hot_C']:.0f} / {m['T_hot_C']:.0f} / {bst['T_hot_C']:.0f} degrees C. This is a ceiling, and real cell losses are lower.

The cell does not turn heat into electricity by itself. The gain is that heat the host already rejects keeps the cell working, and pays part of the recharge.

### 6.4 Control layer (FIG. 5)
The control layer 9440 reads temperature sensors 9441. A heat router 9442 sends the heat to the C, M or P lane, or to more than one. An energy ledger 9443 books what each lane returns and counts the overhead, and recovery never exceeds the unused remainder. An output router 9444 sends the energy to use, to a store or back to the host. A with / without selector 9445 runs the lane with or without the control layer.

### 6.5 Hosts (FIG. 6)
Each host carries a lane module 9455.
- **Carrier at a store-feed dock 9451.** The vehicles or carriers of the store-feed arrangement: {q('')}
- **Bond break-down / build-up unit 9452.** The lane's heat is used in the unit's own process: {q('')}
- **Cleanup processing with built-in backup supply 9453.** {q('')}
- **Grid-tied backup generator with double connections 9454.** The lane and its stores feed the backup: {q('')}

### 6.6 Build chain (FIG. 8)
The build chain 9470 runs as follows.
1. **Materials 9471:** jacket alloy, insulation, thermoelectric modules by temperature, ceramic powders for the layer, electrode inks, ferritic steel interconnects, glass-ceramic seal, store media, sensors and wiring.
2. **Parts 9472:**
    - the jacket, finned and welded;
    - thermoelectric modules with hot and cool plates;
    - cells: the layer tape-cast and sintered, the electrodes printed and fired;
    - interconnects, stores, the damper and sensors.
3. **Subassemblies 9473:**
    - the thermoelectric skin mounted on the jacket, with the warm-side loop plate;
    - the sealed cell stack, built in this order: stack the units with interconnects, apply the seal, fill and seal the chambers, then leak-test;
    - the warm loop, joined to the heat store and outlets.
4. **Assembly on the host 9474:**
    1. fit the jacket into the exhaust path;
    2. place the cell stack in the zone that matches its temperature range;
    3. insulate;
    4. join the loop, the stores and the converter;
    5. fit the sensors and the control layer.
5. **Test 9475:** leak and seal test; heat-up; open-circuit voltage; power out; recharge in reverse; heat put to use; and the overhead. Each test is run with the control layer on and off, at the host's real exhaust temperatures.
6. **Tier assignment 9476:** C, M or P, by the heat the host actually gives.

### 6.7 Connections
- Exhaust duct 9411 to the jacket 9412, then to the skin 9413 or cell stack 9420 through the damper 9419.
- Skin cool face to the warm-side loop 9414, then to the heat store 9415 and outlets 9416.
- Electrical outputs to the electric store 9417 through converters.
- Sensors 9441 to the control layer 9440.

### 6.8 Reference numerals
""" + '\n'.join(f'- {k}: {v}' for k, v in sorted(NUM.items())) + """

## 7. CLAIMS
"""
CL = [
 ('1', 'An exhaust-heat apparatus for a host that produces waste heat, comprising: a heat-collecting jacket on an exhaust path of the host; at least one split cell in thermal contact with the jacket, the split cell having an ion-conducting layer that conducts ions when hot, placed where the waste heat in the exhaust path holds the ion-conducting layer at a conducting temperature, so that the split cell releases energy from reactants held in it using heat the host already rejects; and a control layer that routes the waste heat and the energy released.', ['-a', '-b', '', '']),
 ('2', 'The apparatus of claim 1, wherein the split cell is sealed against outside air and holds both reactants, one reactant on each side, or a combination of sections.', ['-b']),
 ('3', 'The apparatus of claim 1, wherein the split cell also runs in reverse, the waste heat keeping the ion-conducting layer conducting while an electric input restores the reactants.', ['-a', '-b']),
 ('4', 'The apparatus of claim 1, further comprising a thermoelectric skin on the jacket.', ['']),
 ('5', 'The apparatus of claim 4, wherein the cool side of the thermoelectric skin is a warm-side loop whose heat is used as heat, and further comprising a heat store on the loop.', ['', '#0739']),
 ('6', 'The apparatus of claim 1, further comprising an electric store that stores the energy released.', ['#0740', '']),
 ('7', 'An exhaust lane for a heat-making host, comprising a thermoelectric skin lane, a warm-side cascade lane that uses leftover heat as heat, and a split cell lane according to claim 1, offered as tiers, each lower tier remaining selectable, wherein the control layer routes the waste heat to one or more of the lanes.', ['-b', '', '', '']),
 ('8', 'The apparatus of claim 1, wherein the host is a vehicle or carrier of a store-feed arrangement.', ['', '-b']),
 ('9', 'The apparatus of claim 1, wherein the host is a unit that breaks down or builds up chemical bonds in recovered materials, and the waste heat is also used in that unit\'s process.', ['', '']),
 ('10', 'The apparatus of claim 1, wherein the host is cleanup processing that turns recovered matter into products such as biodiesel or fertilizer, and the split cell and its store form a built-in backup power supply.', ['']),
 ('11', 'The apparatus of claim 1, wherein the host is a backup generator tapped into a grid with double connections to the generators, and the split cell and its store feed the backup.', ['']),
 ('12', 'A method of using waste heat of a host, comprising: collecting the waste heat from an exhaust path of the host in a jacket; holding an ion-conducting layer of a split cell at a conducting temperature with the collected heat; releasing energy from reactants held in the split cell; routing the energy to use or to a store with a control layer; and, when the exhaust is too cool for the split cell, routing the heat to a thermoelectric skin or a warm-side cascade instead.', ['-b', '', '', '']),
]
spec += '\n'.join(f'{c}. {t}\n' for c, t, _ in CL)
spec += """
## 8. ABSTRACT
An exhaust lane on a heat-making host has a thermoelectric skin, a warm-side cascade that uses leftover heat as heat with heat and electric stores, and heat-activated split cells. The split cells have an ion-conducting ceramic layer placed where the host's waste heat holds it conducting. They are sealed, hold both reactants or one on each side, and run in either direction, so heat the host already rejects keeps them working. A control layer routes heat among the lanes and routes the energy out. Hosts include store-feed carriers, bond-processing units, cleanup processing and grid-tied backup generators.
"""
spec = spec.replace('Public public', 'Public')
open(PK + 'src/' + SH + '-spec.md', 'w').write(spec); os.chmod(PK + 'src/' + SH + '-spec.md', 0o600)
h = PK + 'src/' + SH + '-specification.html'; open(h, 'w').write(html(spec, SH + ' specification'))
psp = topdf(h, PK + SH + '-specification.pdf')
json.dump(dict(psp=psp, sheets=sheets, nclaims=len(CL), title=TITLE, missing_drawn=missing, claims=CL, words=W_), open(PK + 'src/meta.json', 'w'), indent=1); os.chmod(PK + 'src/meta.json', 0o600)
print('spec pages', psp, 'sheets', sheets, 'claims', len(CL), 'not drawn', missing)
