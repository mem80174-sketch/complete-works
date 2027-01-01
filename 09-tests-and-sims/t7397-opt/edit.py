s=open('spec.md').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90])
    s=s.replace(o,n)
rep('Sheets 1/24 through 6/24','Sheets 1/25 through 6/25')
rep('Sheets 7/24 through 12/24','Sheets 7/25 through 12/25',2)
rep('Sheets 13/24 through 24/24','Sheets 13/25 through 25/25')

# [0104] brief description
i=s.index('[0104] '); j=s.index('\n',i)
assert 'FIG. 17B is' in s[i:j]
s=s[:j]+' FIG. 17C is a schematic cross-sectional elevation view of an option of the regular version without a city in which the hexagonal shared-wall computing hall modules 3404 are buried, where the site allows, partly or wholly below surrounding grade under the earth-mass thermal shielding cover 3402, with an optional Hex-Body Capsule Dome unit 2100 of Part II placed on top where a dome is wanted, beside the natural ground surface 3422 left as natural ground.'+s[j:]

# [0135]
old='The cooling, condensate recovery, and waste-heat cascading of Section 4 operate in the same way, with the condensed water of the collection pool and distribution manifold 3410 returned to the coolers or sent to other uses.'
assert s.count(old)==1
add=(' Where the site allows, the regular version without a city can be buried: the hexagonal shared-wall computing hall modules 3404 are set partly or wholly below surrounding grade, as described in [0124], beneath the earth-mass thermal shielding cover 3402, so the halls keep the earth cover over them. The arrangement of FIG. 17B, with the natural ground surface 3422 left as natural ground and nothing built on top, remains one option of the regular version.'
 ' As a further option, shown in FIG. 17C, a Hex-Body Capsule Dome unit 2100, or an interconnected honeycomb dome cluster 2200, of Part II is placed on top of the buried regular version where a dome is wanted, because the dome cools things; the dome is optional. The dome stands on its ring-beam foundation 2102 on or beside the natural ground surface 3422 above the buried halls, with its flat hexagonal perimeter walls 2104 and faceted low-profile domed roof 2106. As described in Part II [0078], the dome skin combines a hybrid active-optics and breathable membrane with multi-aperture structural ribs 2108: during peak solar loading the optical-louver filaments 2408 are tilted to reject solar infrared, chilled fluid circulated through the thermal rib fluid channels 2412 extracts heat at the rib-skin junction, and the rib vent apertures 2414 are opened to accelerate passive stack-effect exhaust through the breathable membrane layer. In this option the dome shelters the computing halls 3404 beneath it, and it can serve as a base for a farm or other use placed above later, as the site and permits allow. The pit for the buried halls is dug larger than the halls need, so there is room to work during construction, and quick-fill construction methods can then build the dome, or another surface structure where one is wanted. The security controller of the optional dome is protected by the mandatory tamper-protected potted enclosure 2514 with the active tamper-detection mesh 2516 and the volatile key-zeroization circuit 2518 of Part II, and the security controller of the cluster 3400 keeps the mandatory tamper protection of Section 9; this tamper protection is required, not optional.')
s=s.replace(old, old+add)

# [0133] mention options
old='(3) a regular version without a city, in which the halls sit under an earth cover only and nothing is built on top (FIG. 17B).'
rep(old,'(3) a regular version without a city, in which the halls sit under an earth cover only and nothing is built on top (FIG. 17B); the regular version can be buried where the site allows, and an optional Hex-Body Capsule Dome of Part II can be placed on top of the buried regular version where a dome is wanted (FIG. 17C, [0135]).')

# section heading
rep('### 5A. Farm Version, Mound City Version, and Regular Version Without a City of the Earth-Sheltered Computing Hall Cluster (FIG. 17, FIG. 17A, FIG. 17B)','### 5A. Farm Version, Mound City Version, and Regular Version Without a City of the Earth-Sheltered Computing Hall Cluster (FIG. 17, FIG. 17A, FIG. 17B, FIG. 17C)')

# assembly S5
old='or under the existing place, as selected for the site. Where vertical expansion is selected'
rep(old,'or under the existing place, as selected for the site. Where the site allows, bury the halls of the regular version partly or wholly below surrounding grade under the cover 3402, digging the pit larger than the halls need so there is room to work. Where a dome is wanted on the buried regular version, build an optional Hex-Body Capsule Dome unit 2100 or cluster 2200 of Part II on its ring-beam foundation 2102 above the buried halls, using quick-fill construction methods where selected, following the Part II assembly stages, including mandatory tamper potting of the dome controllers (FIG. 17C). Where vertical expansion is selected')

old='finish the farm surface 3418 or leave the natural ground surface 3422 as natural ground instead of building mound terraces (step 4008, Section 5A).'
rep(old,'finish the farm surface 3418 or leave the natural ground surface 3422 as natural ground instead of building mound terraces; where the site allows, bury the regular version, and where a dome is wanted, place an optional Part II Hex-Body Capsule Dome 2100 or cluster 2200 on top of the buried regular version (step 4008, Section 5A, FIG. 17C).')

# Part IV tie-in
old='and the elevated skybridges 3606 connect to shared portals 2206.'
rep(old, old+' As a further option (Part III Section 5A, [0135], FIG. 17C), a Hex-Body Capsule Dome unit 2100 or interconnected honeycomb dome cluster 2200 of Part II is placed on top of the buried regular version without a city of the earth-sheltered computing hall cluster 3400 where a dome is wanted, because the dome cools things; the dome is optional, shelters the buried halls beneath it, and can serve as a base for a farm or other use above later. The dome controllers and the security controller of the cluster 3400 both keep their mandatory potted active-mesh tamper protection with key zeroization (Section IV.4).')
open('spec-new.md','w').write(s)
print('ok')
