"""Build PN-9B (JX-PPA-038): #378 plug-in memory stick family. Writes only ../../packet-JX-PPA-038-PN-9B/."""
import json, os
from pk import *
DK, SH = 'JX-PPA-038', 'PN-9B'
PK = '/workspace/legal/09-new-ideas/packet-JX-PPA-038-PN-9B/'
os.makedirs(PK + 'src', mode=0o700, exist_ok=True); os.chmod(PK, 0o700)
S = json.load(open('../outputs/maximprove_.json'))['378']
A, B = S['A'], S['B']
W_ = {
 '': ('; card answer at ', ''),
 '': ('Dec 1, 2026, PT; exact clock not recorded', '?'),
 '': ('', 'Can my things make one tho?'),
 'abc':    ('; A/B/C stick answer', 'Test all three in the full run and keep them as tiers'),
 '': ('', '.'),
 '#0785':  ('', "?"),
 '': ('', 'Always reroute idles and extra energy appropriately'),
 '': ('', ""),
}
def q(k): return f'"{W_[k][1]}" ({k}, {W_[k][0]})'
def a(k): return A[k]
TITLE = 'Plug-in memory stick family for stacked memory towers: a memory-slot stick with an interface bridge, an own-protocol plug-in module, and an on-package path, each offered with and without control-layer gating, with tower count and height sized to the slot link'
# ---------------- figures ----------------
F = []
b = ''
rungs = [(9301, 'C: public DDR5 sticks + towers on the host package (path C)'), (9302, 'M: memory-slot stick with interface bridge (path A)'), (9303, 'P: own-protocol plug-in module or card (path B)')]
for i, (n, s) in enumerate(rungs):
    y = 760 - i * 150; b += R(150, y, 470, 70) + T(385, y + 30, s, 'middle', 13) + T(385, y + 52, 'with control layer  |  without control layer', 'middle', 11) + lead(620, y + 35, 670, y + 35, n)
    b += L(385, y + 50 - 8, 385, y + 62, DASH)
    if i: b += arrow(385, y + 150, 385, y + 72)
b += lead(385, y + 62 - 4, 700, 300, 9304) + R(150, 860, 470, 50) + T(385, 890, 'existing optical package,  kept', 'middle', 11) + lead(620, 885, 670, 885, 9305)
b += T(150, 960, 'every lower tier stays a buyer option', 'start', 11) + lead(150, 955, 110, 930, 9306) + lead(150, 470, 100, 430, 9300)
F.append(page(DK, 1, 'Plug-in memory family: tiers C, M, P, each with and without the control layer', b))
# FIG 2 path A front
b = R(110, 360, 600, 200) + ''.join(R(130 + k * 9, 560, 6, 30) for k in range(64)) + R(120, 560, 580, 30, DASH)
for k in range(4): b += R(150 + k * 130, 395, 100, 90) + ''.join(L(150 + k * 130, 395 + j * 18, 250 + k * 130, 395 + j * 18, 'stroke-width="0.6"') for j in range(1, 5))
b += R(355, 500, 110, 45) + T(410, 527, 'bridge / PHY', 'middle', 11) + R(170, 500, 70, 40) + R(590, 500, 70, 40) + R(260, 505, 50, 30) + R(520, 505, 40, 30)
b += L(395, 560, 395, 590, 'stroke-width="3" stroke="white"') + T(410, 620, 'key notch', 'middle', 10)
b += lead(130, 380, 80, 330, 9311) + lead(300, 590, 300, 660, 9312) + lead(250, 420, 300, 300, 9313) + lead(465, 522, 520, 660, 9314) + lead(205, 540, 160, 660, 9315) + lead(625, 540, 700, 660, 9316) + lead(285, 535, 240, 700, 9317)
b += T(410, 760, 'path A stick 9310, front view (not to scale)', 'middle', 11)
F.append(page(DK, 2, 'Path A: memory-slot stick with towers, interface bridge, register / clock driver, power manager and configuration store', b))
# FIG 3 path A section
b = R(150, 640, 520, 22) + ''.join(R(170 + k * 9, 662, 6, 60) for k in range(56))
for k, x in enumerate((200, 330, 460)):
    for j in range(6): b += R(x, 610 - j * 34, 110, 30)
b += R(170, 380, 480, 22) + R(170, 402, 480, 10, 'stroke-dasharray="2,2"') + L(120, 360, 700, 360, DASH) + L(120, 722, 700, 722, DASH) + arrow(110, 700, 110, 365) + arrow(110, 380, 110, 717)
b += lead(600, 651, 720, 651, 9311) + lead(500, 520, 720, 520, 9313) + lead(500, 390, 720, 390, 9318) + lead(400, 407, 720, 430, 9307) + lead(110, 540, 70, 540, 9319) + lead(250, 520, 90, 470, 9354)
b += T(410, 800, 'section: tower height and count chosen to fit under the module height limit', 'middle', 11)
F.append(page(DK, 3, 'Path A section: towers, thermal pad, heat spreader and module height limit', b))
# FIG 4 path B
b = R(150, 220, 380, 300, 'rx="10"') + R(120, 330, 30, 80) + R(190, 260, 120, 70) + T(250, 300, 'controller', 'middle', 11)
for k in range(3): b += R(340, 250 + k * 85, 160, 70) + ''.join(L(340, 250 + k * 85 + j * 14, 500, 250 + k * 85 + j * 14, 'stroke-width="0.6"') for j in range(1, 5))
b += R(190, 400, 120, 70) + T(250, 440, 'power stage', 'middle', 11)
b += lead(130, 370, 80, 370, 9321) + lead(250, 260, 250, 190, 9322) + lead(500, 285, 600, 250, 9323) + lead(250, 470, 250, 560, 9324) + lead(530, 480, 600, 520, 9325)
b += R(120, 650, 560, 190) + ''.join(R(150 + k * 9, 840, 6, 25) for k in range(40)) + R(160, 680, 130, 80) + T(225, 725, 'controller', 'middle', 11)
for k in range(4): b += R(320 + k * 85, 680, 70, 120)
b += lead(680, 700, 730, 680, 9326) + lead(300, 865, 300, 905, 9327) + lead(290, 720, 300, 630, 9322) + lead(600, 800, 730, 820, 9323)
b += T(410, 960, 'top: drive-form module 9320 (E3.S / E3.L class); bottom: x16 add-in card variant 9326', 'middle', 11)
F.append(page(DK, 4, 'Path B: own-protocol plug-in module and add-in card', b))
# FIG 5 path C
b = R(90, 250, 640, 520) + R(260, 330, 300, 240) + R(340, 400, 140, 100) + T(410, 455, 'CPU / GPU', 'middle', 12)
for x, y in ((280, 345), (480, 345), (280, 505), (480, 505)): b += R(x, y, 60, 50)
for k in range(4): b += R(130 + k * 150, 640, 110, 26) + R(120 + k * 150, 670, 130, 14)
b += lead(90, 270, 60, 230, 9335) + lead(560, 350, 660, 300, 9331) + lead(540, 370, 660, 360, 9332) + lead(240, 653, 200, 740, 9333) + lead(400, 684, 420, 740, 9334)
b += T(410, 840, 'path C 9330: public DDR5 sticks in the host slots; towers on the host package', 'middle', 11)
F.append(page(DK, 5, 'Path C: public sticks plus towers on the host package', b))
# FIG 6 control layer
b = box(320, 180, 180, 60, 'host link', 9346, tx=560, ty=200) + box(300, 320, 220, 70, 'activity monitor', 9341, tx=580, ty=340)
b += box(120, 480, 200, 70, 'tower gate', 9342, tx=110, ty=600) + box(500, 480, 200, 70, 'interface gate', 9343, tx=720, ty=600)
b += box(300, 660, 220, 70, 'reroute idle and|extra energy', 9344, tx=580, ty=680) + box(300, 820, 220, 70, 'with / without|selector', 9345, tx=580, ty=840)
b += arrow(410, 240, 410, 318) + arrow(360, 390, 230, 478) + arrow(460, 390, 600, 478) + arrow(220, 550, 360, 658) + arrow(600, 550, 460, 658) + arrow(410, 818, 410, 732)
b += lead(300, 355, 150, 300, 9340)
F.append(page(DK, 6, 'Control layer gating of towers and interface, selectable on or off', b))
# FIG 7 sizing
b = L(140, 820, 700, 820) + L(140, 820, 140, 220) + T(420, 860, 'tower count and height', 'middle', 12) + T(100, 520, 'bandwidth', 'middle', 12)
b += L(140, 520, 700, 520, DASH) + T(690, 510, 'slot link ceiling', 'end', 11) + lead(600, 520, 640, 470, 9351)
b += ''.join(R(170 + k * 85, 820 - min(k + 1, 7) * 75, 50, min(k + 1, 7) * 75) for k in range(6))
b += R(170 + 3 * 85, 820 - 4 * 75, 50, 4 * 75, 'stroke-width="3.5"') + lead(450, 520, 470, 260, 9352) + lead(195, 760, 120, 900, 9353) + lead(480, 600, 520, 640 - 0, 9354)
b += T(420, 950, 'the chosen size is the smallest whose bandwidth reaches the link ceiling', 'middle', 11)
F.append(page(DK, 7, 'Sizing the towers to the slot link', b))
# FIG 8 build chain
steps = [(9361, 'materials'), (9362, 'parts: towers, board,|bridge, controller'), (9363, 'subassemblies:|tested tower sets'), (9364, 'module assembly'), (9365, 'test: link, power,|height, with / without'), (9366, 'tier assignment|C / M / P')]
b = ''
for i, (n, s) in enumerate(steps):
    y = 150 + i * 135; b += box(260, y, 300, 80, s, n, tx=610, ty=y + 30)
    if i: b += arrow(410, y - 55, 410, y - 2)
b += lead(260, 190, 160, 160, 9360)
F.append(page(DK, 8, 'Build chain: materials to parts, subassemblies, assembly, test and tier', b))
sheets = drawings(F, PK, SH + '-drawings')
NUM = {9300: 'plug-in memory family', 9301: 'C tier (path C)', 9302: 'M tier (path A)', 9303: 'P tier (path B)', 9304: 'with / without control-layer versions', 9305: 'kept existing memory lines', 9306: 'buyer-option rule', 9307: 'thermal pad',
       9310: 'path A stick', 9311: 'module board', 9312: 'edge connector', 9313: 'memory tower', 9314: 'interface bridge (PHY)', 9315: 'register / clock driver', 9316: 'power manager', 9317: 'configuration store', 9318: 'heat spreader', 9319: 'module height limit',
       9320: 'path B module', 9321: 'module connector', 9322: 'protocol controller', 9323: 'memory tower (path B)', 9324: 'power stage', 9325: 'module case', 9326: 'x16 add-in card variant', 9327: 'card edge',
       9330: 'path C arrangement', 9331: 'host package', 9332: 'towers on host package', 9333: 'public DDR5 stick', 9334: 'host memory slot', 9335: 'host board',
       9340: 'control layer', 9341: 'activity monitor', 9342: 'tower gate', 9343: 'interface gate', 9344: 'reroute path for idle and extra energy', 9345: 'with / without selector', 9346: 'host link',
       9351: 'slot link ceiling', 9352: 'chosen tower bandwidth', 9353: 'tower count', 9354: 'tower height',
       9360: 'build chain', 9361: 'materials', 9362: 'parts', 9363: 'subassemblies', 9364: 'module assembly', 9365: 'test', 9366: 'tier assignment'}
# check every numeral drawn is listed and vice versa
import re
drawn = set(int(x) for s in F for x in re.findall(r'>(9[0-9]{3})<', s))
assert drawn <= set(NUM), drawn - set(NUM)
missing = set(NUM) - drawn
# ---------------- spec ----------------
r56 = lambda c, d: a(f'DDR5-5600|{c}|{d}')
spec = f"""# PROVISIONAL APPLICATION FOR PATENT

**Docket:** {DK} ({SH}) · **Inventor:** the project, California

## TITLE
{TITLE}

{CROSSREF}

The memory towers, including the optical hold-until-change store in a memory tower of 64/205,038 (PPA-FS-A) and the stacked towers of the other applications above, are the towers referred to here. Reference numerals in this application are 9300-9366 and do not reuse numerals of those applications or of the application JX-PPA-037.

## 2. FIELD
Computer memory: plug-in memory modules, memory-slot sticks, expansion-slot memory modules, and the build and test of a family of such modules offered as buyer tiers.

## 3. BACKGROUND
Public computers take memory as plug-in sticks in memory slots (for example DDR5 DIMM and SODIMM slots) or as modules in expansion slots (for example CXL memory modules on a PCIe link in E3.S drive form). Each slot has a link with a bandwidth ceiling and a power budget. the memory, including the optical hold-until-change towers of 64/205,038, was described for a computing package, with towers on a package and packages on a rack tray. Those towers are not in a stick form a buyer can plug into an ordinary computer.

## 4. SUMMARY
This tier is included. requested {q('')}, and chose to keep all three paths: {q('abc')}; {q('')}. For smaller parts noted: {q('#0785')}.

The family has three paths, each a buyer tier, each made both with and without the control layer, and every lower tier stays selectable:
- **Path C (C tier 9301):** public DDR5 sticks stay in the host slots and the towers sit on the host package.
- **Path A (M tier 9302):** a memory-slot stick 9310 carries the towers behind an interface bridge 9314 so the stick presents as standard memory to the host.
- **Path B (P tier 9303):** an own-protocol plug-in module 9320 (drive form) or add-in card 9326 carries the towers behind a protocol controller 9322 on an expansion link (for example CXL on PCIe).

On each stick or module the number of towers 9353 and their height 9354 are chosen so that the towers' bandwidth reaches, and does not far exceed, the slot link ceiling 9351. A control layer 9340 gates idle towers and interface parts and reroutes idle and extra energy, in the words {q('')}.

## 5. BRIEF DESCRIPTION OF THE DRAWINGS
- FIG. 1: the family of tiers C, M and P, each with and without the control layer.
- FIG. 2: path A stick, front view.
- FIG. 3: path A section with the tower height limit.
- FIG. 4: path B module and add-in card.
- FIG. 5: path C, public sticks plus towers on the host package.
- FIG. 6: the control layer gating towers and interface.
- FIG. 7: sizing the towers to the slot link.
- FIG. 8: the build chain from materials to tier.

## 6. DETAILED DESCRIPTION
Figures in this section are first-order model estimates (**sim**) built from public interface figures and the tower model. They are not measurements. Ranges are worst / mid / best. Every part may be made in a first (C), second (M) or third (P) version, and every lesser version stays selectable.

### 6.1 Family and tiers (FIG. 1)
The plug-in memory family 9300 has a C tier 9301, an M tier 9302 and a P tier 9303. Each is made in a with-control-layer and a without-control-layer version 9304. The existing optical package, laptop and edge cut-downs and the M and P package lines are kept 9305. Under the buyer-option rule 9306 every lower tier stays on sale.

### 6.2 Path A: memory-slot stick (FIG. 2, FIG. 3)
**Parts.** The path A stick 9310 has:
1. a module board 9311 (multilayer printed circuit board, high-Tg glass-epoxy laminate, copper planes for power and ground, impedance-controlled traces);
2. an edge connector 9312 with gold-plated fingers in the slot's outline (for example a 288-pin DIMM or 262-pin SODIMM outline) and its key notch;
3. memory towers 9313 of the incorporated applications;
4. an interface bridge 9314 (a memory-interface PHY and bridge) between the towers and the edge connector, so the stick answers the host's memory commands;
5. a register / clock driver 9315 where the slot standard uses one;
6. a power manager 9316 that makes the tower and bridge rails from the slot supply;
7. a configuration store 9317 that tells the host the stick's size and timing;
8. a thermal pad 9307 and a heat spreader 9318 (aluminium or copper) over the towers.

**Height.** The towers, pad and spreader fit under the module height limit 9319 of the slot outline (about 31.25 mm for a DIMM and 30 mm for a SODIMM, public figures). Tower height in this application is a design choice. It is not yet modelled and is set by test.

**Power (sim).** With the towers sized to a DDR5-5600 link (44.8 GB/s), the towers use about {r56('mid','no Syldrun')['tower_W']} W (from the tower energy of about 3.47 pJ/bit). Public memory-interface energy is about 4.4, 11.6 and 27.7 pJ/bit (best / mid / worst), giving about {r56('best','no Syldrun')['phy_W']} / {r56('mid','no Syldrun')['phy_W']} / {r56('worst','no Syldrun')['phy_W']} W in the bridge. A register / clock driver adds about 0.54 W (public figure). The stick then uses about {r56('best','no Syldrun')['total_W']} / {r56('mid','no Syldrun')['total_W']} / {r56('worst','no Syldrun')['total_W']} W without the control layer, against an observed DIMM operating range up to about 5.9 W ({r56('best','no Syldrun')['x_of_DIMM_5p9W']} / {r56('mid','no Syldrun')['x_of_DIMM_5p9W']} / {r56('worst','no Syldrun')['x_of_DIMM_5p9W']}x). With the control layer at a duty of 0.7 the mid case is about {r56('mid','Syldrun 0.7')['total_W']} W ({r56('mid','Syldrun 0.7')['x_of_DIMM_5p9W']}x), and the worst case at a duty of 0.5 is about {r56('worst','Syldrun 0.5')['total_W']} W ({r56('worst','Syldrun 0.5')['x_of_DIMM_5p9W']}x). At a DDR5-8000 link (64 GB/s) the mid case is {a('DDR5-8000|mid|no Syldrun')['x_of_DIMM_5p9W']}x without the control layer, {a('DDR5-8000|mid|Syldrun 0.7')['x_of_DIMM_5p9W']}x at 0.7 and {a('DDR5-8000|mid|Syldrun 0.5')['x_of_DIMM_5p9W']}x at 0.5. Duty values are assumed.

### 6.3 Path B: own-protocol plug-in module and card (FIG. 4)
**Parts.** The path B module 9320 has:
1. a module connector 9321 in a drive-form outline (for example E3.S or E3.L);
2. a protocol controller 9322 that speaks an expansion-link memory protocol (for example CXL on a PCIe 5.0 link) and runs the towers;
3. memory towers 9323;
4. a power stage 9324;
5. a module case 9325 that also spreads heat.

The x16 add-in card variant 9326 carries the same parts on a card with a card edge 9327.

**Power (sim).** Public PCIe 5.0 transceiver energy is about 11.4 pJ/bit. On an x8 link (31.5 GB/s each way) the link uses about {B['x8|no Syldrun']['serdes_both_dir_W']} W with both directions loaded, and towers sized to that link use about {B['x8|no Syldrun']['tower_W']} W. That leaves about {B['x8|no Syldrun']['headroom_for_controller_core_W']['E3.S 1T']} W for the controller core in a 25 W E3.S slot, and {B['x8|no Syldrun']['headroom_for_controller_core_W']['E3.S 2T']} W in a 40 W E3.S 2T slot. On an x16 card (63 GB/s) the link and towers use about {B['x16|no Syldrun']['load_W']} W, leaving about {B['x16|no Syldrun']['headroom_for_controller_core_W']['AIC x16']} W of a 75 W card budget. Controller core power is not public for the controllers checked, so it is set by test. A public CXL memory module of this drive form is rated about 27-31 W in total.

### 6.4 Path C: public sticks plus towers on the package (FIG. 5)
Path C 9330 has a host board 9335 with host memory slots 9334 holding public DDR5 sticks 9333, and a host package 9331 with towers on the host package 9332. This path fits as it is and is the C tier.

### 6.5 Control layer (FIG. 6)
The control layer 9340 has an activity monitor 9341 on the host link 9346. A tower gate 9342 idles towers that are not in use, and an interface gate 9343 idles bridge or link parts that are not in use. A reroute path 9344 for idle and extra energy sends saved power where it is needed. A with / without selector 9345 sets whether the control layer runs, so each path is made and sold in both versions, as specified: {q('')}. The control layer can raise link use toward the ceiling but never above it.

### 6.6 Sizing the towers to the link (FIG. 7)
For each slot, the slot link ceiling 9351 is known: about 44.8 GB/s for DDR5-5600, 64 GB/s for DDR5-8000, 31.5 GB/s for PCIe 5.0 x8 and 63 GB/s for x16. The tower count 9353 and tower height 9354 are chosen so that the chosen tower bandwidth 9352 is the smallest that reaches the ceiling. A larger tower set would add power and height without adding speed. This follows the {q('#0785')}

**Limit.** Every path is capped by its slot link. The family is a capacity and buyer-option family, not a bandwidth family; the on-package towers stay the bandwidth tier.

### 6.7 Build chain (FIG. 8)
The build chain 9360 runs as follows.
1. **Materials 9361:** laminate, copper, gold finger plating, solder and underfill, thermal pad, aluminium or copper spreader, case metal, and the tower materials of the incorporated applications.
2. **Parts 9362:** towers, module boards, interface bridges or protocol controllers, register / clock drivers, power managers or power stages, configuration stores, connectors, spreaders and cases.
3. **Subassemblies 9363:** towers are tested as known-good tower sets of the chosen count and height.
4. **Module assembly 9364**, in this order:
    1. fabricate and inspect the board;
    2. place and reflow the bridge or controller, the power parts and the configuration store;
    3. place and reflow the tested tower set, then underfill;
    4. program the configuration store;
    5. fit the thermal pad and spreader or case, and check the height limit;
    6. for path B, close the case or fit the card bracket.
5. **Test 9365:**
    1. link training with a host;
    2. bandwidth against the link ceiling;
    3. power against the slot budget;
    4. temperature at steady load;
    5. height;
    6. each of these with the control layer on and off.
6. **Tier assignment 9366:** each module is placed in its tier, C, M or P, with or without the control layer.

### 6.8 Connections
- Edge connector 9312 to the bridge 9314: memory data, command, clock and power.
- Bridge 9314 or controller 9322 to the towers 9313 / 9323: board traces.
- Power manager 9316 or power stage 9324: slot supply to the rails.
- Configuration store 9317: to the host on the slot's side band.
- Control layer 9340: runs in the bridge or controller and on the host side.

### 6.9 Reference numerals
""" + '\n'.join(f'- {k}: {v}' for k, v in sorted(NUM.items)) + """

## 7. CLAIMS
"""
CL = [
 ('1', 'A plug-in memory module comprising: a module board having a connector configured to plug into a memory slot or an expansion slot of a host computer; one or more stacked memory towers carried on the module board; and an interface circuit between the memory towers and the connector that presents the memory towers to the host computer over the link of the slot; wherein the number of memory towers, the height of the memory towers, or both, are chosen so that the combined bandwidth of the memory towers reaches the bandwidth ceiling of the link of the slot.', ['', '', '#0785']),
 ('2', 'The plug-in memory module of claim 1, wherein the slot is a memory slot, the connector is a memory-stick edge connector, and the interface circuit is an interface bridge that answers memory commands of the host computer so that the module presents as memory of the slot\'s standard.', ['abc', '']),
 ('3', 'The plug-in memory module of claim 1, wherein the slot is an expansion slot, and the interface circuit is a protocol controller that carries an own memory protocol over the expansion link, the module being in a drive form or an add-in card form.', ['abc', '']),
 ('4', 'The plug-in memory module of claim 1, wherein the memory towers comprise optical hold-until-change storage elements.', ['', '']),
 ('5', 'The plug-in memory module of claim 1, further comprising a control layer that idles memory towers and interface parts that are not in use and reroutes idle and extra energy, and a selector that turns the control layer on or off.', ['', '']),
 ('6', 'The plug-in memory module of claim 2, wherein the memory towers, a heat spreader over the memory towers and a thermal pad between them fit under the module height limit of the memory-stick outline.', ['#0785', '']),
 ('7', 'A memory product family comprising at least two of: (a) a memory-slot stick according to claim 2; (b) an expansion-slot module according to claim 3; and (c) a host arrangement having public memory sticks in its memory slots and stacked memory towers on its host package; wherein the members are offered as buyer tiers, each lower tier remaining selectable.', ['abc', '']),
 ('8', 'The memory product family of claim 7, wherein each member is offered both with and without a control layer that idles unused memory towers and interface parts.', ['', 'abc']),
 ('9', 'A method of making a plug-in memory module, comprising: making and testing stacked memory towers; choosing the number and height of the memory towers so that their combined bandwidth reaches the bandwidth ceiling of the link of a target slot; mounting an interface circuit and the chosen memory towers on a module board having a connector for the target slot; testing the module for bandwidth against the link ceiling and for power against the slot budget; and assigning the module to a buyer tier.', ['', 'abc', '#0785']),
 ('10', 'The method of claim 9, wherein the testing is done both with a control layer that idles unused memory towers and interface parts turned on and with it turned off, and the module is assigned to a with-control-layer tier or a without-control-layer tier.', ['', 'abc']),
]
spec += '\n'.join(f'{c}. {t}\n' for c, t, _ in CL)
spec += f"""
## 8. ABSTRACT
A plug-in memory family carries the stacked memory towers in buyer tiers. A memory-slot stick holds the towers behind an interface bridge. An own-protocol module or card holds them behind a protocol controller on an expansion link. A host arrangement keeps public sticks with towers on the host package. Each is made with and without a control layer that idles unused towers and interface parts and reroutes idle energy. On each module, tower count and height are sized so the towers' bandwidth reaches the slot link ceiling.
"""
open(PK + 'src/' + SH + '-spec.md', 'w').write(spec); os.chmod(PK + 'src/' + SH + '-spec.md', 0o600)
h = PK + 'src/' + SH + '-specification.html'; open(h, 'w').write(html(spec, SH + ' specification'))
psp = topdf(h, PK + SH + '-specification.pdf')
json.dump(dict(psp=psp, sheets=sheets, nclaims=len(CL), title=TITLE, missing_drawn=sorted(missing), claims=CL, words=W_), open(PK + 'src/meta.json', 'w'), indent=1); os.chmod(PK + 'src/meta.json', 0o600)
print('spec pages', psp, 'sheets', sheets, 'claims', len(CL), 'not drawn', sorted(missing))
