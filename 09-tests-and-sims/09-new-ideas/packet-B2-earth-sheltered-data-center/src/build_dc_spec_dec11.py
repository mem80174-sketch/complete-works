#!/usr/bin/env python3
# JX-PPA-050 spec/card/README update, Dec 11, 2026 (run after build_dc_figs_dec11.py). Edits the packet's own files only.
import sys, re, json
sys.path.insert(0, '/workspace/legal/09-new-ideas/released-four-dec10')
from build_common import *
P = '/workspace/legal/09-new-ideas/packet-B2-earth-sheltered-data-center'
BK = P + '/backups/pre-dec11-update/src/PPA-B2-DC-spec.md'
s = open(BK).read   # always start from the backed-up Dec 10 text, so re-runs give the same result
# sanity: the hydrostatic figures quoted from the R2 run
for h, want in [(0.25, 5.88399), (0.5, 11.76798), (1.0, 23.53596)]:
    assert abs(2400 * 9.80665 * h / 1000 - want) < 2e-5, (h, want)
assert round(10000 / (2400 * 9.80665), 6) == 0.424882 and round(20000 / (2400 * 9.80665), 6) == 0.849764
NEWTITLE = 'Earth-sheltered computing facility buried under farms, cities, mountains, deserts, water or plain earth, usable as a sealed public shelter, with capture of cooling evaporation in the cover for town water and networked rain poles, a waste-factory elevator bin that reuses the excavated earth, an underground utility and shelter network linking towns, and methods for lifting existing places and building cities upward with interlocking levels, mounds, roads and walkways'
OLDTITLE = re.search(r'## TITLE\n(.*)\n', s).group(1)
s = s.replace(OLDTITLE, NEWTITLE)
s = s.replace('**Docket:** JX-PPA-050 (proposed)', '**Docket:** JX-PPA-050 (proposed, updated Dec 11, 2026)')
s = s.replace('''Computing facilities (data centers) built into the ground under a usable top surface, and the water, waste, earthworks, utility network and town arrangements built with them.''',
'''Computing facilities (data centers) built into the ground under a usable or untouched top surface at any site (farm, city, mountain, desert, water-covered or plain earth), their use as sealed public shelters, and the water, waste, earthworks, utility network and town arrangements built with them, including lifting existing places and building cities upward.''')
s = s.replace('''Each part has a version that works today with normal equipment''',
'''The same arrangement is placed wherever there is ground or water to build in (6.14): under farmland, under a raised community, under existing places, in rock under a mountain or hill, under desert, under a pond, lake or coastal water, or under plain earth with nothing built on top. Built all underground and sealed, its halls, tunnels and shelter rooms also protect the public from severe weather, natural disasters and fallout (6.15). The earthworks and forms of the facility also lift existing places in small stages, large or small (6.16), are made with light forms, hanging tarps and drone-sprayed concrete that is dried in small pulsed areas (6.17), and build cities upward with existing buildings as struts, interlocking levels, mounds on higher ground, roads and walkways (6.18 and 6.19).

Each part has a version that works today with normal equipment''')
s = s.replace('(6.10), and the parts are built in stages from today\'s equipment upward (6.11).', '(6.10 and 6.20), and the parts are built in stages from today\'s equipment upward (6.11 and 6.20).')
s = s.replace('- FIG. 10: method steps for building.', '''- FIG. 10: method steps for building.
- FIG. 11: placement by site: mountain, desert, water-covered and plain buried versions, sections.
- FIG. 12: sealed all-underground public shelter use, section.
- FIG. 13: lifting an existing section in stages, three sections.
- FIG. 14: forms, hanging tarps, drone-sprayed concrete and mist, and pulsed drying.
- FIG. 15: upward makeover with an upper level carried by existing buildings.
- FIG. 16: mound on higher ground with deck road, raised walkway and a wide bridge roadway.
- FIG. 17: build chain stages for lifting and upward building.''')
# Public sources: add S7
s = s.replace('- S6: USGS Mineral Commodity Summaries 2026, net import reliance, 2025 estimates.', '- S6: USGS Mineral Commodity Summaries 2026, net import reliance, 2025 estimates.\n- S7: standard fluid statics, hydrostatic pressure p = rho g h, used for the wet-layer figures of 6.17.')
# numerals: renumber to 6.21, add new ones, sorted
m = re.search(r'### 6\.14 Reference numerals\n(.*?)\n\n## 7\. CLAIMS', s, re.S)
items = dict((int(a), b) for a, b in re.findall(r'^- (\d+): (.*)$', m.group(1), re.M))
new = {10704: 'mountain version', 10705: 'desert version', 10706: 'water-covered version', 10707: 'plain buried version', 10708: 'sealed public shelter use', 10709: 'lifting and upward building methods',
 10719: 'plain earth cover', 10724: 'rock cover', 10725: 'water cover layer', 10726: 'dry-air stage ahead of the cover', 10727: 'sealed door or airlock', 10728: 'filtered air supply of the shelter', 10729: 'shelter stores (water, food, power, sanitation)',
 10736: 'mound on higher ground', 10737: 'mound terrace', 10738: 'deck road', 10739: 'raised walkway',
 10742: 'service tunnel under a section to be lifted', 10743: 'jack', 10744: 'lift stage (one increment)', 10745: 'level and load monitors', 10746: 'fill placed under a lifted section', 10747: 'flexible utility joint', 10748: 'hanging tarp or hanging form', 10749: 'overhead frame, cable or anchor for hung forms and gear',
 10753: 'upper city level', 10754: 'existing building used as a strut', 10755: 'interlocking hex frame', 10756: 'pocket wrap', 10757: 'inflatable mold', 10758: 'blanket cover over a section', 10759: 'foam, origami or paper-mache form',
 10764: 'wide bridge roadway', 10765: 'recess for animal passage', 10766: 'decorated walkway', 10767: 'rail or vehicle lane', 10768: 'ramp between levels', 10769: 'drone sprayer',
 10776: 'curing device (heater, laser or other, fixed or on a drone)', 10777: 'pulse sequencer', 10778: 'mist nozzle', 10779: 'wet concrete layer', 10787: 'stage C0', 10788: 'stage C4'}
for k in new: assert k not in items and 10700 <= k <= 10799, k
items.update(new)
numtxt = '### 6.21 Reference numerals\n' + '\n'.join(f'- {k}: {v}' for k, v in sorted(items.items))
s = s[:m.start] + '@@NEWSECTIONS@@\n\n' + numtxt + '\n\n## 7. CLAIMS' + s[m.end:]
SEC = '''### 6.14 Placement at any site and climate (FIG. 11)
The facility is built wherever there is ground or water to build in. The versions are:
- farm version 10701 and community-deck version 10702 (6.2), and the version under an existing place 10703 (6.8);
- mountain version 10704: the halls 10710 are set in a chamber cut or bored in rock or in a hill, under rock cover 10724, reached by tunnels 10790 from outside; the excavated rock and soil are kept as in 6.5;
- desert version 10705: the cover and condensing arrangement of 6.4, with a dry-air stage 10726 (the salt-liquid unit of JX-PPA-042) ahead of the cover, which lifts the dew limit in dry air; the captured water is new water for the town;
- water-covered version 10706: the halls are built in the bed under a pond, lake, reservoir or coastal water, with a water cover layer 10725 above the waterproofing and drainage layer 10716; the water layer shields the halls and may serve as a sink for the condensing zone. No figure is given for this version here; it is left to a site test;
- plain buried version 10707: the halls sit under an earth cover 10719 only, with the surface left as natural ground, bare or planted. Dirt alone is enough, and it is the simplest arrangement where nothing is to be built on top.

The depth figures of 6.3 are relations of soil or rock diffusivity and do not depend on what is on top. DERIVED, for alpha ASSUMED from 0.3 to 1.0 square millimetres per second: damping depth 1.736 to 3.1694 m; 90 percent of the yearly swing gone at 3.9972 to 7.2978 m; at 3 m the swing left is 0.1776 to 0.3881, arriving 100.46 to 55.02 days late. The cover conducts only 4 to 50 W per square metre (0.4 to 5 percent of 1 kW per square metre of hall floor), so whatever lies on top (crop soil, plain earth, buildings, water or rock) sets the use and look of the surface and a share of the shielding, and the main heat path stays the cooler loops of 6.4. The cover depth, the surface and the version are chosen per site from a survey of soil, bedrock, water table and climate (6.9, step 1), with the measured diffusivity put in place of the ASSUMED range.

Fill from the site's own dig (6.5, DERIVED): 0.3646 of the fill when the halls are fully buried under a raised mound, against 0.1571 when half buried (0.5209 with cores), so the fully buried arrangement needs the least brought-in earth.

### 6.15 Sealed all-underground use as a public shelter (FIG. 12)
The halls, tunnels 10790 and shelter rooms 10793 serve a second use as a shelter for the public against severe weather, natural disasters and fallout from a nuclear event. The preferred form is sealed and wholly underground: no part of the shelter sticks out above grade to meet wind, debris, flood water or heat, the earth or rock cover 10720 lies over it, and the surface above may carry any use or none. Where a part is built above grade for other reasons (a raised deck, a mound, a rain pole), the shelter rooms are still placed in the sealed part below grade, and the above-grade part is a trade-off taken for the surface use and not for the shelter.

A shelter room has sealed doors or an airlock 10727 to the tunnels, a filtered air supply 10728 that keeps the room above outside pressure, and stores 10729 of water, food, power and sanitation; water may come from the pool and water store 10751 and power from the hall backup and the hybrid store of JX-PPA-041. The tunnels give several exits (6.7). The protection level is set per site from public civil-defense and structural guidance and the measured soil or rock; the thermal figures of 6.3 are not shielding figures and are not used as such. The use is defensive and civilian: protection of the public, with no offensive use.

### 6.16 Lifting existing places, small and large (FIG. 13)
The lifting of 6.8 is done at any size, from a single house or building, to a block, a district or a whole town. The steps, in a best order chosen per site:
1. survey the soil, bedrock, water table and the buried lines;
2. dig service tunnels 10742 under the section and stabilize them in the usual way;
3. place in the tunnels forms 10718 (inflatable foam, gel or fabric bags, or fabric tubes filled with water, sand or mud) and, alone or with them, jacks 10743 (hydraulic or screw);
4. raise the section in lift stages 10744, each a small increment, with level and load monitors 10745 holding the section level; the raising medium may be inflation, flooding with water, gravity-fed fill, plumbing methods or jacking, and all known public methods are included so that the best combination is chosen for each terrain, climate, soil and bedrock;
5. cut and rejoin pipes and cables at flexible utility joints 10747 (some lines may be removed or rerouted, and some places lift with few changes);
6. place fill 10746 (the kept earth of 6.5) under the raised section, then build the tunnels, halls and centers below in a best order.

DERIVED: the lift pressure is the building load per area, 10 to 20 kPa for two storeys (5 to 10 kPa per storey, ASSUMED). A place that cannot be lifted gets the facility under it (10703), so that it also gains the water, heat, jobs and shelter of the facility.

### 6.17 Forms, hanging tarps and sprayed concrete (FIG. 14)
For raising and building upward, the lifted or built volume may be made with light giant forms 10759 of foam (for example expanded polystyrene), of folded sheet in the manner of origami, or of paper-mache, used alone or together with inflatable molds 10757. Tarps or membranes and forms may be hung (hanging tarps and hanging forms 10748) from cables, an overhead frame or anchors 10749, and construction gear and scaffolds may be hung overhead from the same frame. A blanket cover 10758 may be laid over a city section or over a whole place so that tarps, forms and gear hang from it at chosen points; from below, inflatable molds 10757 are inflated against the underside, concrete is poured or sprayed, it sets, and the mold is released. The hung parts help hold and anchor, and where the cover is strong enough it is another way to inflate from above. The same method may be used for earth: inflate, or fill forms with water, sand or mud, and then build earth above.

Drones 10769 spray concrete and mist 10778 onto the forms, building a wet concrete layer 10779. DERIVED, from the PUBLIC relation p = rho g h with a concrete density of 2400 kg per cubic metre (ASSUMED normal weight): an inflation pressure of 5.88399, 11.76798 and 23.53596 kPa is needed under a wet layer of 0.25, 0.5 and 1 m; at the 10 to 20 kPa lift pressure of 6.16 a wet layer of up to 0.424882 to 0.849764 m is carried, and the forms take the rest after set.

Curing is sped up so that pours and builds go faster: heaters, lasers or other devices 10776, fixed or carried by drones, dry small areas quickly in short pulses, in a sequence set by a pulse sequencer 10777 that never hits the same spot twice until every spot has been hit, which keeps moisture loss low and may save mist. Public concrete maturity methods are used only to size the curing.

### 6.18 Building a city upward with interlocking levels (FIG. 15)
Where the existing buildings are strong enough, they serve as struts and posts, and an upper city level 10753 is built between and above them and joined across the whole place; little extra support is then needed, which saves time and money (a building survey decides). Where the place is lifted (6.16), the lift and the upper level may be built together. The upper level may carry homes, roads and rail or vehicle lanes 10767 (electric rail, or autonomous cars), walkways, shops and planting, so the place gains one or more levels. The levels are tied by an interlocking hex frame 10755 (the interlocking layers of JX-PPA-043), which reinforces everything it joins, and each building may sit in its own pocket wrap 10756 so that earthquake loads spread across the frame while the whole still flexes. The forms and spraying of 6.17 may build the levels.

### 6.19 Mounds on higher ground, roads and walkways (FIG. 16)
The raised ground of 6.2 and 6.5 may be made as a stepped mound or plateau 10736 with terraces 10737, built from the kept earth over the buried halls, on higher ground where there is any, and carrying farm, homes (mound homes), greenhouse and planting. Raising towns and cities to higher elevation puts them higher against floods and storm surge and similar water hazards. On the mounds and decks are deck roads 10738 and raised walkways 10739 made pleasant to walk; wide interlocking bridge roadways 10764 join city to city and town to town, with recesses 10765 below for animal passage; ramps 10768 join the levels; and all join the tunnel network of 6.7. Larger facilities dig more earth, so larger places need less brought-in earth for their size (6.5).

### 6.20 Two versions and build chain for 6.14 to 6.19 (FIG. 17)
**Version A, works today with normal equipment.** Ordinary excavators, tunnel shoring and boring, hydraulic or screw jacks, inflatable lifting bags, geotextile tubes, foam blocks, folded-sheet or paper-mache forms, ordinary tarps, cranes and scaffolds, shotcrete rigs, standard heaters, blowers and curing blankets, standard sealed doors and air filters, standard road and bridge building.

**Version B, with the units of the filed applications (called spider units), for when they are built.** The work units and additive construction of 64/209,179 dig, place the forms, spray, print and cure; the interlocking layers of JX-PPA-043 form the hex frame and pocket wraps; the other parts of 6.10 are used as there.

Build chain; every stage stays selectable as a buyer option.
1. **Stage C0, 10787, today's equipment:** one building or section lifted with tunnels, jacks and inflatable bags; hand-sprayed shotcrete over foam forms; plain buried or farm halls.
2. **Stage C1:** a district lifted in stages with monitors; hanging tarps, inflatable molds and foam forms.
3. **Stage C2:** drone-sprayed concrete and mist; pulsed quick drying; an upper level on existing buildings; mounds with roads and walkways.
4. **Stage C3:** interlocking hex frame with pocket wraps; bridge roadways between towns; sealed shelter rooms in the network.
5. **Stage C4, 10788, most advanced:** Version B throughout.

'''
s = s.replace('@@NEWSECTIONS@@', SEC.rstrip)
# placeholder claims (rough; final claims only after the big runs)
CL = '''28. The facility of claim 1, wherein the halls are placed under a site selected from farmland, a city, a mountain or hill, a desert, water, and plain earth with no surface use.

29. The facility of claim 1, wherein the halls, tunnels and shelter rooms are wholly below grade and sealed, and the shelter rooms have sealed doors, a filtered air supply and stores, for use by the public.

30. A method of raising a section of an existing built place, comprising: digging service tunnels under the section; placing in the tunnels inflatable forms, jacks or both; raising the section in stages while holding it level; and placing fill under the raised section.

31. The method of claim 30, further comprising forming a volume with foam, folded-sheet or paper-mache forms, hung tarps or hung forms, and sprayed concrete, and drying the concrete in small areas by pulses that do not repeat a spot until all spots have been dried.

32. A method of building a city upward, comprising: using existing buildings as struts; building an upper level between them; tying the levels with an interlocking frame; and carrying roads and walkways on the upper level.

33. The facility of claim 1, further comprising a mound of kept earth on higher ground over the halls, with a road and a walkway on the mound and a bridge roadway having recesses below for animal passage.

34. A family according to claims 28 to 33, offered as selectable stages from lowest to highest, wherein every lower stage remains available.

'''
s = s.replace('## 8. ABSTRACT', CL + '## 8. ABSTRACT')
ABS = '''Computing halls are built into the ground under an earth cover and can sit under farms, cities, mountains, deserts, water or plain earth, with the top left useful or untouched. Cooling exhaust is condensed in the cover for town water. Earth dug for the halls and for a waste-factory elevator bin becomes the cover and raised ground. Sealed all-underground halls, tunnels and shelter rooms also protect the public from severe weather, disasters and fallout. The same earthworks lift existing places in small stages using service tunnels, inflatable forms and jacks, and build cities upward with existing buildings as struts, interlocking levels, mounds, roads and walkways, using light forms, hanging tarps, drone-sprayed concrete and pulsed quick drying. Tunnels link towns.'''
head, _ = s.split('## 8. ABSTRACT')
s = head + '## 8. ABSTRACT\n' + ABS + '\n'
open(P + '/src/PPA-B2-DC-spec.md', 'w').write(s)
n = md_pdf(P + '/src/PPA-B2-DC-spec.md', P + '/PPA-B2-DC-specification.pdf', 'JX-PPA-050 specification')
nclaims = len(re.findall(r'^\d+\. ', s.split('## 7. CLAIMS')[1].split('## 8.')[0], re.M))
absw = len(s.split('## 8. ABSTRACT')[1].split)
sheets = pages(P + '/PPA-B2-DC-drawings.pdf')
res = dict(spec_pages=n, sheets=sheets, total=n + sheets, claims=nclaims, abstract_words=absw)
json.dump(res, open('/tmp/dc_res.json', 'w')); print(res)
