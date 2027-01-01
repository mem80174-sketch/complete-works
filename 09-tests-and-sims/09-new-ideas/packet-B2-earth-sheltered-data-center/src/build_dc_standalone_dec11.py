#!/usr/bin/env python3
# JX-PPA-050 standalone elevator bin, shielding figures and prior-art update, Dec 11, 2026 (run after build_dc_figs_standalone_dec11.py).
# Starts from backups/pre-dec11-standalone-bin/src/PPA-B2-DC-spec.md so re-runs give the same result. Edits this packet only.
import sys, re, json, math
sys.path.insert(0, '/workspace/legal/09-new-ideas/released-four-dec10')
from build_common import *
P = '/workspace/legal/09-new-ideas/packet-B2-earth-sheltered-data-center'
s = open(P + '/backups/pre-dec11-standalone-bin/src/PPA-B2-DC-spec.md').read
def rep(old, new, count=1):
    global s
    assert s.count(old) >= 1, old[:80]
    s = s.replace(old, new, count)
# ---- derived numbers (all recomputed here) ----
HV_E, HV_C = 3.6, 2.4            # PUBLISHED halving-thicknesses, inches (Kearny, ORNL-5037, ch. 1)
n40 = math.log2(40)
e40_in, c40_in = n40 * HV_E, n40 * HV_C
cov_lo, cov_hi = 2.0 / 0.0254 / HV_E, 3.0 / 0.0254 / HV_E
pf30 = 2 ** (30 / HV_E)
V = math.pi * 15 ** 2 * 40
f_lo, f_hi = V * 0.85, V * 0.95
A = (15 + 3) / 2 * 3
print('derived', n40, e40_in, e40_in * 2.54, c40_in, c40_in * 2.54, cov_lo, cov_hi, pf30, V, f_lo, f_hi, f_lo / A, f_hi / A)
fmt = lambda x, d: f'{x:.{d}f}'
# ---- title ----
OLD = re.search(r'## TITLE\n(.*)\n', s).group(1)
NEW = OLD.replace('a waste-factory elevator bin that reuses the excavated earth', 'a waste-factory elevator bin, usable with the facility or alone anywhere it fits, that reuses the excavated earth')
assert NEW != OLD
rep(OLD, NEW)
# ---- background: known art for the added scope (cited only as needed) ----
rep('These measures are separate. None arranges', '''Known for the added scope, each on its own: whole buildings raised on jacks or piles (Chicago, 1850s and 1860s; US 7,967,531; US 6,676,335; US 6,923,599) and slabs raised with inflatable hoses (US 8,092,116); levels added on top of existing buildings (CA 1,242,064; US 2022/0389728); data centers sunk in water (US 9,655,283), set in mountain halls (Lefdal Mine, Green Mountain) or in a tunnel (KR 101226196); inflatable, suspended and foam forms for concrete (US 3,686,818; US 5,857,293; US 5,174,074); drone printing and drone spraying (Zhang et al., Nature, 2022; KR 20230117718); pulsed or microwave heating of concrete (US 4,899,031; US 4,338,135); and waste containers lifted out of a pit (EP 0628499; CA 2621706). These measures are separate. None arranges''')
# ---- summary additions ----
rep('Each part has a version that works today with normal equipment', '''The waste-to-fuel factory 10780 with its elevator bin 10781 is a unit of its own: it is built beside the facility, or as a standalone unit 10789 placed anywhere it fits, such as a town, a neighborhood, a farm, an industrial park, a transfer station, or a mountain, hillside, desert or plain-earth site, without any computing hall or raised city center beside it. Its own shaft spoil is kept as the berm, cover and grade fill 10794 of its site, it may join nearby utility tunnels 10790 or run alone, and it may be paired with a waste-to-energy hub of JX-PPA-045 (6.21).

Each part has a version that works today with normal equipment''')
rep('- FIG. 17: build chain stages for lifting and upward building.', '- FIG. 17: build chain stages for lifting and upward building.\n- FIG. 18: the elevator bin and waste factory coupled to the facility, as a standalone unit, and paired with a hub of JX-PPA-045.')
# ---- 6.5 cross-reference ----
rep('The drive 10786 may brake regeneratively into the hybrid store of JX-PPA-041.', 'The drive 10786 may brake regeneratively into the hybrid store of JX-PPA-041. The same bin is used with or without the halls, as a standalone unit anywhere it fits (6.21).')
# ---- 6.15 shielding ----
OLDP = "The protection level is set per site from public civil-defense and structural guidance and the measured soil or rock; the thermal figures of 6.3 are not shielding figures and are not used as such. The use is defensive and civilian: protection of the public, with no offensive use."
assert OLDP in s
NEWP = f'''The protection level is set per site from public civil-defense and structural guidance and the measured soil or rock; the thermal figures of 6.3 and 6.14 are not shielding figures and are not used as such. The use is defensive and civilian: protection of the public, with no offensive use.

**Public civil-defense shielding figures (civilian fallout protection only).** These are published figures, quoted without rounding and marked PUBLISHED, with the sources S8 to S11 of 6.13; the DERIVED lines are simple arithmetic on them and are not design values.
- PUBLISHED (S8, Kearny, Nuclear War Survival Skills, ORNL-5037, chapter 1): one halving-thickness, the thickness that cuts the gamma dose from fallout in half, is about 3.6 inches (9 centimeters) of packed earth and about 2.4 inches (6.1 cm) of concrete; with added halving-thicknesses the protection factor (PF) goes from 32 at five thicknesses to 64, 128, 256, 512 and 1024.
- PUBLISHED (S8, chapter 5): a 3-foot thickness of earth, or a 2-foot thickness of concrete, attenuates about 99.9 percent of the gamma rays from fallout (one in 1000); a shelter with 30 inches of earth mounded over its roof had a PF of over 300, and more than 36 inches on the roof would not add much protection unless the entry and air-duct trenches were also dug deeper; a basement with earth 2 feet thick on its exposed walls has a PF of several hundred.
- PUBLISHED (S9, FEMA, Standards for Fallout Shelters, public fallout shelters and fallout shelters in hospitals): minimum PF 40 for public fallout shelters (section 6.0); minimum PF 100 for hospital fallout shelters (section 9.0); at least 10 square feet of net floor area, 65 cubic feet of net volume and 6.5 feet of head room per occupant (section 5.3), and 3 cubic feet of fresh air per minute per occupant (section 7.1); PF calculated by methods based on FEMA TR-20, volume 1 (1976); for hospital fallout shelters the same standard counts the dose through entranceways, ventilation ducts and other openings in the barrier and sets the PF at the least protected location in the space (section 9.0). A secondary digest of this standard (S9a, AFNA) gives 30 centimeters of concrete or 45 centimeters of earth as an example of PF 40.
- PUBLISHED (S10, ICC 500 section 305.2.2, the storm-shelter standard that FEMA P-361 references in its section B3.2.6.4, soil cover as protection from debris impact): for debris impact in storms, soil cover of at least 12 inches (305 millimeters) over horizontal surfaces and at least 36 inches (914 mm) beside vertical surfaces lets the covered parts skip impact testing, if the soil slopes away at not more than 2 inches per foot (167 mm per meter) for at least 3 feet (914 mm); FEMA states that in-ground safe rooms get inherent windborne-debris protection from the surrounding soil (S11). This is a storm figure and not a radiation figure.
- DERIVED from the S8 halving-thicknesses (thickness only, simple halving): PF 40 is {fmt(n40,4)} halving-thicknesses, that is {fmt(e40_in,3)} inches ({fmt(e40_in*2.54,2)} cm) of packed earth or {fmt(c40_in,3)} inches ({fmt(c40_in*2.54,2)} cm) of concrete; 30 inches of earth is {fmt(30/HV_E,4)} halving-thicknesses, PF {fmt(pf30,2)}, which agrees with the S8 statement of over 300; the 2 to 3 m earth cover of 6.3 is {fmt(cov_lo,4)} to {fmt(cov_hi,4)} halving-thicknesses, far above the {fmt(n40,4)} needed for PF 40, so the cover depth set for cooling and farming is not the limit and the openings (doors 10727, air supply 10728, tunnel mouths 10790) are what the site calculation must check.

**Kept distinct from 6.14.** The thermal-damping depths of 6.14 (damping depth 1.736 to 3.1694 m; 90 percent of the yearly swing gone at 3.9972 to 7.2978 m; cover conduction 4 to 50 W per square metre) are heat-wave figures of soil diffusivity (DERIVED, alpha ASSUMED). The shielding figures above are published gamma-attenuation and storm-cover figures. Neither set is computed from the other, neither is used in place of the other, and a site is checked against each on its own.'''
rep(OLDP, NEWP)
# ---- sources ----
rep('- S7: standard fluid statics, hydrostatic pressure p = rho g h, used for the wet-layer figures of 6.17.', '''- S7: standard fluid statics, hydrostatic pressure p = rho g h, used for the wet-layer figures of 6.17.
- S8: Cresson H. Kearny, Nuclear War Survival Skills, Oak Ridge National Laboratory report ORNL-5037 (OSTI record 814213; text of chapters 1 and 5 read at oism.org/nwss and in a full-text copy at archive.org, Dec 11, 2026).
- S9: Federal Emergency Management Agency, Standards for Fallout Shelters: Public Fallout Shelters and Fallout Shelters in Hospitals (TR-87), copy read Dec 11, 2026 at civil-defence.ca; S9a: digest of TR-87 by Y. Socol, AFNA, 2008 (secondary).
- S10: International Code Council, ICC 500 (ICC/NSSA Standard for the Design and Construction of Storm Shelters), section 305.2.2, text read in an ICC sample and at up.codes, Dec 11, 2026; FEMA P-361, Safe Rooms for Tornadoes and Hurricanes, fourth edition (2021), section B3.2.6.4 listed in its contents (its figures not read here).
- S11: FEMA Building Science FAQ, statement on in-ground safe rooms, read Dec 11, 2026.''')
# ---- new section 6.21 ----
shaft_note = f'DERIVED, for the 30 m wide, 40 m deep shaft used in 6.5 (ASSUMED) and earth shrinking to 0.85 to 0.95 of its dug volume when compacted (ASSUMED): the shaft volume is {fmt(V,2)} cubic metres, which gives {fmt(f_lo,2)} to {fmt(f_hi,2)} cubic metres of kept fill; as a berm of trapezoid section 15 m at the base, 3 m at the top and 3 m high (27 square metres, ASSUMED) that is a berm {fmt(f_lo/A,1)} to {fmt(f_hi/A,1)} m long.'
SEC = f'''### 6.21 Waste-factory elevator bin as a standalone unit, placed anywhere it fits (FIG. 18)
The waste-to-fuel factory 10780 and its elevator bin 10781 of 6.5 are one unit: a shaft 10782, a bin car or skip 10783, a gravity inlet 10784 at the bottom, a factory floor 10785 at the top, a drive 10786 and, optionally, the regenerative hybrid store of JX-PPA-041 on the drive. The unit is deployed in either of two ways, and a third way pairs it with a hub of JX-PPA-045.

**Coupled.** The unit is built next to, or tied by tunnels 10790 to, the earth-sheltered computing facility (10701, 10702 or 10703), as in 6.5: waste from the halls and from the community on the deck enters the inlet 10784 by gravity.

**Standalone.** The unit is a standalone unit 10789 placed alone anywhere the site geometry fits and a shaft can be dug or bored: a town, a neighborhood, a farm, an industrial park, a transfer station, the edge of a landfill, or a mountain, hillside, desert or plain-earth site. No computing hall, community deck or raised city center is needed beside it. The inlet 10784 is fed by chutes or pipes that run downhill from collection points, or, on level ground, from a receiving floor set above the bottom of the bin (the gravity receiving floor of JX-PPA-045) or a sunken lane, so that the bin's own lift is the only lift. The earth dug for the shaft is kept on site and placed as a berm, cover and grade fill 10794 around the unit, for screening and for filling its own site, before any brought-in earth. {shaft_note} The unit may join nearby utility tunnels 10790 (6.7) for water, power, data and waste lines, or may run alone, with trucks or the lines of the town bringing waste to the inlet and the fuel or power it makes leaving by truck, pipe or wire; its controller 10795 runs the elevator and the factory either way.

**Scale.** The DERIVED figures of 6.5 scale with the town: for a neighborhood of 2,000 people (one tenth of the 20,000 of 6.5, ASSUMED), the waste is 4.4452 tonnes per day (4.9 pounds per person per day, S3), lifting it 40 m takes 0.6057 kWh per day at a drive efficiency of 0.8 (ASSUMED), and 7 days of storage at 300 to 600 kg per cubic metre (ASSUMED) needs 103.72 to 51.86 cubic metres of bin.

**Paired with a hub of JX-PPA-045.** Any waste-to-energy hub 10200 of JX-PPA-045, with its receiving station 10210 and gravity receiving floor, may deliver sorted or unsorted waste to the inlet 10784 by a chute, conveyor or a mobile unit 10260 route 10799, and may take the fuel or heat of the factory 10780, wherever the site geometry fits, with or without a data center beside it. JX-PPA-045 is cross-referenced and its text is incorporated by reference.

**Two versions and build chain for the standalone unit (the stage names of 6.20).** Version A works today with normal equipment: a shaft sunk or bored with ordinary shaft-sinking or auger equipment and lined with ordinary shotcrete or precast rings, a standard freight elevator or skip hoist, ordinary chutes and conveyors, standard waste-to-fuel equipment, dozers and compactors for the berm. Version B uses the units of the filed applications (the work units and additive construction of 64/209,179 dig the shaft, place and compact the spoil, print the liner and run the waste-feedstock loop; the interlocking layers of JX-PPA-043 may line the shaft). Every stage stays selectable as a buyer option:
1. **Stage C0, 10787, today's equipment:** an ordinary shaft, a freight elevator or skip, ordinary chutes, and a berm from the spoil.
2. **Stage C1:** regenerative drive with the battery and capacitor store; level and load monitors on the car.
3. **Stage C2:** sprayed-concrete liner on forms (6.17); gravity inlets from several collection points; controller schedule.
4. **Stage C3:** link to utility tunnels 10790, and pairing with a hub of JX-PPA-045.
5. **Stage C4, 10788, most advanced:** Version B throughout.

'''
rep('### 6.21 Reference numerals', SEC.rstrip + '\n\n### 6.22 Reference numerals')
NUM = {10789: 'standalone waste-factory unit (factory 10780 with bin 10781 placed alone)', 10794: 'berm, cover and grade fill of the standalone unit, from its shaft spoil', 10799: 'delivery link (chute, conveyor or mobile-unit route) from a hub of JX-PPA-045 to the gravity inlet 10784'}
m = re.search(r'### 6\.22 Reference numerals\n(.*?)\n\n## 7\. CLAIMS', s, re.S)
items = dict((int(a), b) for a, b in re.findall(r'^- (\d+): (.*)$', m.group(1), re.M))
for k, v in NUM.items: assert k not in items; items[k] = v
s = s[:m.start] + '### 6.22 Reference numerals\n' + '\n'.join(f'- {k}: {v}' for k, v in sorted(items.items)) + '\n\n## 7. CLAIMS' + s[m.end:]
# ---- placeholder claim (rough) ----
CL = '''35. The elevator bin and waste factory of claim 11, wherein the bin and factory are placed alone, without computing halls, at a site selected from a town, neighborhood, farm, industrial park, transfer station, mountain or hillside, desert and plain earth, with earth dug for the shaft kept as a berm or fill at the site, and optionally paired with a waste-to-energy hub. (ROUGH PLACEHOLDER)

'''
rep('## 8. ABSTRACT', CL + '## 8. ABSTRACT')
# ---- abstract ----
ABS = '''Computing halls are built into the ground under an earth cover and can sit under farms, cities, mountains, deserts, water or plain earth. Cooling exhaust is condensed in the cover for town water. Earth dug for the halls and for a waste-factory elevator bin becomes the cover and raised ground. The bin and waste factory also work as a standalone unit placed anywhere they fit, with or without halls or a waste-to-energy hub. Sealed all-underground halls, tunnels and shelter rooms protect the public from severe weather, disasters and fallout. The earthworks lift existing places in small stages using service tunnels, inflatable forms and jacks, and build cities upward with existing buildings as struts, interlocking levels, mounds, roads and walkways, using light forms, hanging tarps, drone-sprayed concrete and pulsed quick drying. Tunnels link towns.'''
head = s.split('## 8. ABSTRACT')[0]
s = head + '## 8. ABSTRACT\n' + ABS + '\n'
open(P + '/src/PPA-B2-DC-spec.md', 'w').write(s)
n = md_pdf(P + '/src/PPA-B2-DC-spec.md', P + '/PPA-B2-DC-specification.pdf', 'JX-PPA-050 specification')
nclaims = len(re.findall(r'^\d+\. ', s.split('## 7. CLAIMS')[1].split('## 8.')[0], re.M))
absw = len(ABS.split)
sheets = pages(P + '/PPA-B2-DC-drawings.pdf')
res = dict(spec_pages=n, sheets=sheets, total=n + sheets, claims=nclaims, abstract_words=absw)
json.dump(res, open('/tmp/dc_res.json', 'w')); print(res)
