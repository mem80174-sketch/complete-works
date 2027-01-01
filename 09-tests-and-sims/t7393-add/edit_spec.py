import re
s=open('spec.md').read()
N=5
# renumber paragraph labels and references >= 0133
def bump(m):
    n=int(m.group(1))
    return '[%04d]'%(n+N) if n>=133 else m.group(0)
s=re.sub(r'\[(0\d{3})\]',bump,s)

def rep(old,new,count=1):
    global s
    c=s.count(old)
    assert c==count,(c,old[:80])
    s=s.replace(old,new)

# sheet counts
rep('Sheets 1/22 through 6/22','Sheets 1/24 through 6/24')
rep('Sheets 7/22 through 12/22','Sheets 7/24 through 12/24',2)
rep('Sheets 13/22 through 22/22','Sheets 13/24 through 24/24')
rep('lists all 200 reference numerals together','lists all 203 reference numerals together')
rep('## UNIFIED PARTS AND REFERENCE-NUMERAL LIST (ALL 200 REFERENCE NUMERALS)','## UNIFIED PARTS AND REFERENCE-NUMERAL LIST (ALL 203 REFERENCE NUMERALS)')
rep('Part III contains 81 numerals (3100-4010)','Part III contains 84 numerals (3100-4010)')

# summary
rep('so third-party cloud operators and local utilities can plug in cleanly.\n','so third-party cloud operators and local utilities can plug in cleanly.\n')
old='while standardized Racklink power, fiber, coolant, and HVAC rails 3414 and an open third-party interoperability adapter interface 3416 allow plug-and-play connection with commercial equipment.'
rep(old, old+' The earth-sheltered computing hall cluster 3400 is built in three versions that share the same hexagonal shared-wall computing hall modules 3404 and the same earth-mass thermal shielding cover 3402: a farm version, a mound city version, and a regular version without a city on top, as described in Section 5A and shown in FIG. 17, FIG. 17A, and FIG. 17B.')

# brief description
old='and a wide interlocking bridge with wildlife passage recesses.'
assert s.count(old)>=1
# find the [0104] paragraph end
i=s.index('[0104] ')
j=s.index('\n',i)
p=s[i:j]
assert p.endswith('wildlife passage recesses.'), p[-80:]
s=s[:j]+' FIG. 17A is a schematic cross-sectional elevation view of the farm version of the earth-sheltered computing hall cluster 3400, showing the hexagonal shared-wall computing hall modules 3404 in a pit beneath the earth-mass thermal shielding cover 3402, a farm surface 3418 of cropland on the cover level with the adjoining fields 3420, and the subsurface tunnel 3504 and sealed underground public shelter room and airlock 3508 below the halls. FIG. 17B is a schematic cross-sectional elevation view of the regular version without a city of the earth-sheltered computing hall cluster 3400, showing the hexagonal shared-wall computing hall modules 3404 under the earth-mass thermal shielding cover 3402 only, with the natural ground surface 3422 left as natural ground, bare or planted, and nothing built on top, together with the subsurface tunnel 3504 and the sealed underground public shelter room and airlock 3508, and listing the other regular versions without a city chosen for the site.'+s[j:]

new_section = '''### 5A. Farm Version, Mound City Version, and Regular Version Without a City of the Earth-Sheltered Computing Hall Cluster (FIG. 17, FIG. 17A, FIG. 17B)

[0133] The earth-sheltered and subsea computing hall cluster 3400 is built in three versions that use the same hexagonal shared-wall computing hall modules 3404 beneath the same bermed or subsurface earth-mass thermal shielding cover 3402, and that share the cooling, condensate recovery, waste-heat cascading, Racklink, and mandatory tamper-protection features of Sections 4 and 9: (1) a farm version, in which cropland lies on the cover (FIG. 17A); (2) a mound city version, in which the stepped mound and plateau structure 3500 carries the terraced city-on-a-mound community decks 3114 and the concentric terraced community decks 3502 above the halls (FIG. 17, Section 5); and (3) a regular version without a city, in which the halls sit under an earth cover only and nothing is built on top (FIG. 17B). The version is chosen for each site from a survey of the terrain, the climate, the soil, the bedrock, and the water table, and from the permits or law that apply to building on the surface. The depth of the earth-mass thermal shielding cover 3402 follows the thermal damping relation of [0125], which depends on the soil or rock and not on what lies on the surface.

[0134] Referring to FIG. 17A, in the farm version the farm stays a farm: the hexagonal shared-wall computing hall modules 3404 of the cluster 3400 are buried under the fields, and the top of the earth-mass thermal shielding cover 3402 is a farm surface 3418 of crop soil, level with the adjoining fields 3420, so that farm machines cross the site without a step. The crops are chosen so that their roots stay above the hall roofs and do not reach the waterproofing and drainage membranes of the cover 3402. The farmland keeps working, and the halls are out of sight. Where cropland also occupies the terraces of a mound, the topsoil depth is maintained as described in [0129]. As in the other earth-sheltered versions, the earth-sheltered computing halls 3404, their tunnels 3504, and the shelter rooms 3508 also serve a second use as sealed public shelters for the public against severe weather, natural disasters, and other emergencies.

[0135] Referring to FIG. 17B, in the regular version without a city the hexagonal shared-wall computing hall modules 3404 of the cluster 3400 sit under the earth-mass thermal shielding cover 3402 only, as a plain earth cover, and the natural ground surface 3422 above the cover is left as natural ground, bare or planted, with nothing built on top. Dirt alone is enough, and this is the simplest arrangement where nothing is to be built on top. The regular version without a city is used where the terrain, the climate, or the permits or law of the site do not allow a farm surface or a city on top of the halls, or where no surface use is wanted. The cooling, condensate recovery, and waste-heat cascading of Section 4 operate in the same way, with the condensed water of the collection pool and distribution manifold 3410 returned to the coolers or sent to other uses.

[0136] Other regular versions without a city place the same halls 3404 where a city is not built on top because of terrain, climate, or permits or law. In a mountain version, the halls are set in a chamber cut or bored in rock or in a hill, under a rock cover, and reached by tunnels from outside, and the excavated rock and soil are kept on site. In a desert version, the cover and condensing arrangement of Section 4 is used with a dry-air stage ahead of the cover, which lifts the dew limit in dry air, and the captured water is new water for nearby uses. In an under-water version, the halls are built in the bed under a pond, lake, reservoir, or coastal water, with a water layer above the waterproofing and drainage membranes; the water layer shields the halls and may serve as a sink for the evaporative cooling exhaust and vapor condensing zone 3408, and the coastal or subsea pods of Section 4 are an example of this placement. In a version under an existing place, where the existing place cannot be raised, the halls are still built under it. Whatever lies on top, whether crop soil, plain earth, buildings, water, or rock, sets the use and look of the surface and a share of the shielding, and the main heat path stays the cooler loops of Section 4.

[0137] Siting options for a community relative to the halls are the community directly above the halls, as in the mound city version of FIG. 17; slightly offset; or at a distance where law, permits, terrain, climate, or other reasons require, joined to the halls by a tunnel, including the subsurface transit, barge-link, and utility corridor network 3504. In every version, the earth-sheltered computing halls 3404, their tunnels, and the shelter rooms 3508 also serve a second use as sealed public shelters for the public against severe weather, natural disasters, and other emergencies, in the preferred form sealed and wholly underground; this shelter use is defensive and civilian, protection of the public, with no offensive use. The security controller of the cluster 3400 in every version is housed in the tamper-protected critical control module enclosure 3900 with opaque potting encapsulation 3902 and an active intrusion-detection mesh 3904, and the trigger circuit 3908 erases the stored keys in the zeroizable volatile cryptographic key storage register 3906 upon a breach, as described in Section 9; this tamper protection is mandatory and required, not optional.

'''
anchor='### 6. Multi-Tier Higher-Architecture Elevated Cities'
assert s.count(anchor)==1
s=s.replace(anchor,new_section+anchor)

# assembly steps
old='stockpiling all clean spoil on site for mound construction.'
rep(old, old+' The site survey also records the terrain, climate, soil, bedrock, and water table, and the permits or law that apply to the surface, and selects the farm version, the mound city version, or the regular version without a city, including its mountain, desert, under-water, or under-an-existing-place placement (Section 5A).')
old='Where vertical expansion is selected, erect lift-stage columns'
rep(old,'For the farm version (FIG. 17A), after the halls 3404 are installed and the cover 3402 is placed with its waterproofing and drainage membranes, spread crop soil to form the farm surface 3418 level with the adjoining fields 3420, using crops whose roots stay above the hall roofs. For the regular version without a city (FIG. 17B), place the earth-mass thermal shielding cover 3402 only and leave the natural ground surface 3422 as natural ground, bare or planted, with nothing built on top; for the mountain, desert, under-water, and under-an-existing-place regular versions, set the halls in the rock chamber, under the desert cover with the dry-air stage, in the bed under the water, or under the existing place, as selected for the site. '+old)

# parts rows after 3416 row in both tables
row3416_idx=[m.start() for m in re.finditer(r'^\| 3416 \|', s, re.M)]
assert len(row3416_idx)==2
rows=('| 3418 | Farm Surface (Cropland on the Cover), Farm Version | Keeps the farmland working above the buried halls; level with the adjoining fields so farm machines cross without a step | Crop soil on the earth-mass thermal shielding cover 3402, with crops whose roots stay above the hall roofs and the waterproofing and drainage membranes [0134] | 1 farm surface over the cover of each farm-version cluster 3400 [0134] (FIG. 17A) |\n'
      '| 3420 | Adjoining Fields, Farm Version | Neighboring fields that the farm surface 3418 meets level, so farm machines cross without a step | Cultivated farmland [0134] | Fields adjoining the farm surface 3418 on each side [0134] (FIG. 17A) |\n'
      '| 3422 | Natural Ground Surface, Regular Version Without a City | Surface above the plain earth cover, left as natural ground, bare or planted, with nothing built on top | Natural ground, bare or planted [0135] | Above the earth-mass thermal shielding cover 3402 of each regular version without a city [0135] (FIG. 17B) |\n')
lines=s.split('\n')
out=[]
for l in lines:
    out.append(l)
    if l.startswith('| 3416 |'):
        out.append(rows.rstrip('\n'))
s='\n'.join(out)

# unified sequence
old='8. **U8 - Mound, Terrace, and Higher-Architecture Construction:** Backfill mound bases, form terraces, install shelters and subsurface corridors, and lift higher-architecture decks where selected (step 4008).'
rep(old, old[:-1]+'; where the farm version or the regular version without a city is selected, finish the farm surface 3418 or leave the natural ground surface 3422 as natural ground instead of building mound terraces (step 4008, Section 5A).')
old='1. **U1'
i=s.index(old); j=s.index('\n',i)
print('U1:', s[i:j][:400])
open('spec-new.md','w').write(s)
print('ok')
