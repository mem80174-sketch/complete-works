
import os,shutil,time,re
B='/workspace/legal/09-new-ideas/'
ts=time.strftime('%Y%m%d-%H%M%S')
def backup(d,name,ign):
    dst=B+d+'/backups/'+name+'-'+ts
    os.makedirs(B+d+'/backups',exist_ok=True)
    shutil.copytree(B+d,dst,ignore=shutil.ignore_patterns(*ign))
    print('backup',dst)
IGN=('backups','prior-art-scratch','sims','runs-dec10','superseded-v1','superseded-v2','superseded-v3')
backup('packet-382-interlocking-layers','pre-v4b-support',IGN)
backup('packet-383-hybrid-store','pre-v1b-support',IGN)
backup('packet-384-desiccant-cooling','pre-v1b-support',IGN)
backup('ppa-386-lanes-draft','pre-dec10-v7-support',IGN+('JX-PPA-040-REVIEW-COMBINED*.pdf',))
backup('packet-JX-PPA-039-PN-9C','pre-v4d-support',IGN)

def rd(p): return open(p).read
def wr(p,s): open(p,'w').write(s)
def sub1(s,a,b):
    assert s.count(a)==1,(a[:70],s.count(a)); return s.replace(a,b)
def before_heading(s,prefix,text):
    m=[x for x in re.finditer(r'^'+re.escape(prefix)+r'.*$',s,re.M)]
    assert len(m)==1,(prefix,len(m)); i=m[0].start
    return s[:i]+text.rstrip+'\n\n'+s[i:]

LOCK_NUM = "(PUBLIC geometry, MODELED) If each set of ribs resists only the part of a sliding motion at right angles to it, all sets being equally stiff (ASSUMED), then, in units of the resistance of one set, the weakest direction resists 0.0 for one set, 1.0 for two sets at 90 degrees, 1.7320508075688772 for three sets at 60 degrees and 2.414213562373095 for four sets at 45 degrees, and the best direction resists 1.0, 1.414213562373095, 2.0 and 2.613125929752753. Friction, tooth shear and layer bending are not modeled, and nothing has been built or measured."

# ---------- #382
p=B+'packet-382-interlocking-layers/src/PPA-382-spec.md'; s=rd(p)
s=sub1(s,"triangular cells have 13.975 % more wall than square cells and hexagonal cells 6.94 % less. Round cells on a hexagonal grid fill 0.9069 of the area against 0.7854 on a square grid.","triangular cells have 13.975352847738897 % more wall than square cells and hexagonal cells 6.939514089790033 % less. Round cells on a hexagonal grid fill 0.9068996821171089 of the area against 0.7853981633974483 on a square grid.")
blk382 = """**Pulse sharing in battery and capacitor layers (as in JX-PPA-041).** Where layers hold battery cells and capacitor cells 9942, a controller measures the length of each load pulse and sends pulses shorter than a pulse threshold to the capacitor cells and the average load to the battery cells, using the pair only where a run shows it is lighter than the battery cells alone; otherwise the battery cells carry the load alone. (SIM, from the run of JX-PPA-041, inputs ASSUMED as marked there) For one hour at 1 kW average load, the pair is the lighter choice when pulses are 10 seconds or shorter and the peak-to-average ratio is at least 2 / 3 / 5 for the worst / mid / best case, and with pulses of 60 seconds or longer the battery cells alone are lighter.

**Cooled contactor layers (as in JX-PPA-042).** Where layers hold salt liquid 9943 and air channels, each layer may carry on its back face a cooling channel carrying water cooled by evaporation into an exhaust air stream, so that the heat released while the salt liquid takes up water is removed and the drying lowers the wet-bulb temperature of the supply air. (SIM, from the run of JX-PPA-042, contactor effectiveness ASSUMED 0.5 / 0.7 / 0.9) With lithium chloride the mean extra wet-bulb drop is 3.5947 / 5.3561 / 7.4879 degrees C for the worst / mid / best case, and with an uncooled contactor it is about 0.

**Recovered water in flood compartments.** Where the regenerator of such a contactor drives water out of the salt liquid, a condenser may collect the water, and the water may be collected in the flood compartments 9941 through their filter ports, where it can be flushed, reused or filtered for drinking. (SIM, from the run of JX-PPA-042, inputs ASSUMED) For a host heat load of 40 kW the water driven out is 14.506 / 26.4665 / 35.9032 kilograms per hour for the worst / mid / best case, which is 348.144 / 635.196 / 861.6768 kilograms per day at 24 hours of running (ASSUMED)."""
s=before_heading(s,"### 6.5 Uses",blk382)
s=sub1(s,"- Cooling: salt-liquid contactor layers (JX-PPA-042).","- Cooling: salt-liquid contactor layers (JX-PPA-042).\n- Heat-making hosts: a frame or housing may be a jacket or housing on the exhaust path of a heat-making host, built of stacked layers locked by lamellae with coolant cells in the layers, the jacket collecting the host's waste heat, as in the exhaust lane of JX-PPA-039.")
wr(p,s)

# ---------- #383
p=B+'packet-383-hybrid-store/src/PPA-383-spec.md'; s=rd(p)
s=sub1(s,"Round cells on a hexagonal grid fill 0.9069 of the layer area against 0.7854 on a square grid, 15.4701 % more.","Round cells on a hexagonal grid fill 0.9068996821171089 of the layer area against 0.7853981633974483 on a square grid, 15.470053837925146 % more.")
blk="""**Locking by crossing lamellae.** The interlocking tabs 9766 may be raised lamellae in at least three orientation sets that cross one another at set angles, for example three sets at 60 degrees or four sets at 45 degrees, received in matching grooves in the face of the adjacent layer, so that the layers lock together and resist sliding relative to each other in every in-plane direction, which tabs running in one direction alone do not. """+LOCK_NUM+"""

**Width-switched coolant channels.** A wall of the coolant channels 9761 may move past a shaper that has a smooth zone and a notched zone and is fixed to the enclosure 9760, so that each channel is set to a wide setting giving more coolant flow or to a thin setting giving more contact with the cell walls, and the channels are reset each time the wall passes. The controller 9740 may set the share of wide and thin channels from a sensed temperature or coolant flow. (PUBLIC first-order physics, DERIVED, laminar flow, no entrance effects, no shaper wear) At the same pressure, flow goes as the cube of the gap ratio, 1.953125 for a gap ratio of 1.25, 8 for 2, 27 for 3, 64 for 4 and 125 for 5, while the heat-transfer coefficient goes as the inverse of the gap ratio, 0.8, 0.5, 0.3333333333333333, 0.25 and 0.2.

**Cooling by dried air.** The coolant for the channels 9761 may be air or water cooled by a drying and evaporative cooling unit, as follows: a salt liquid takes water out of supply air in a contactor that is cooled while it absorbs; the dried air is cooled by evaporation; and the salt liquid is recharged by heating weak solution, for example with the warm-side loop on the cool face of a thermoelectric skin on the exhaust of a heat-making host, the strong solution being stored for later cooling (as in the applications with dockets JX-PPA-042 and JX-PPA-039)."""
s=before_heading(s,"### 6.7 Uses in the filed families",blk)
blk2="""### 6.8.1 Two versions, and the steps between them
Every form above can be built in two versions: Version A works today with normal, existing equipment, and Version B uses the work units (called spider units) of the filed applications, for when they are built. Each lower version stays selectable; it is not replaced by a higher one.

**Version A: today, with normal equipment.** Bought lithium-ion cells (for example lithium iron phosphate), a bought supercapacitor module, a bought bidirectional DC/DC converter, ordinary current and voltage sensors and a microcontroller; layer frames molded or printed in polymer; bus bars welded or clamped; built, wired, run and serviced by a normal crew of people with ordinary tools.

**Version B: with the spider units.** The work units of 64/209,179 (PPA-19) have an energy system with at least two energy sources, which a control layer reroutes around a failed source; its short-range assignment is a battery or capacitor bank, and a battery or similar buffer takes peaks and restarts. The pair of this application is that short-range store and buffer: the fast store takes the peaks and the high-energy store holds the average, with the mode selector 9744 choosing the pair mode for the peaks of the unit's load. The work units come in a size family from micro to mega, and a larger hive or core unit carries, charges and dispatches smaller units, so the hive may charge the pair of each smaller unit. The additive heads and construction tools of those units build shells, frames, racks and jigs at a site while precision items are bought and installed rather than printed, so the units may print the layer frames 9765 with their hexagonal seats, interlocking tabs 9766 and wall channels 9761, seat the bought cells and press the layers until they lock; the cells, converters, sensors and bus bars are bought. At a network vault of 64/209,246 (PN-7), the small walking spider service unit of that application, which may service the vault, may service the hybrid store that holds hydro power or rides through (6.7), a human service visit remaining an option.

**Steps between Version A and Version B.**
- **Step 1, normal equipment, starting form.** Passive parallel, one converter or two converters (stages B0 to B2, connection options 9791 to 9793 of 6.4, in that order), built and run by people with bought parts (Version A).
- **Step 2, normal equipment with the added options.** The mode selector with its pulse timer, the split cell high-energy side (6.5) where a host's waste heat is present, and the interlocking hexagonal layers with wall coolant (stage B3), still built by people.
- **Step 3, mixed.** Some spider work units are on the site beside a normal crew: units print the layer frames and seat and press the layers, the hive charges the stores, and people buy and fit the cells, converters and controller.
- **Step 4, full spider family (Version B, stage B4).** The hive, the size family and the service unit of the filed applications build, charge and service the stores in the families (6.7).
At every step a part of the filed systems may be used in place of an ordinary part where it fits."""
s=before_heading(s,"### 6.9 Making and assembly",blk2)
wr(p,s)

# ---------- #384
p=B+'packet-384-desiccant-cooling/src/PPA-384-spec.md'; s=rd(p)
s=sub1(s,"triangular channels 9892 have 13.975 % more wetted wall than square channels and hexagonal channels 6.94 % less","triangular channels 9892 have 13.975352847738897 % more wetted wall than square channels and hexagonal channels 6.939514089790033 % less")
s=before_heading(s,"### 6.6 Interlocking layer contactor",
"""The recharge heat may be stored: the heat store 9863 may be charged by the warm-side loop 9864 of an exhaust lane whose split cells are kept in their conducting range by the waste heat of the host, so that the heat of the exhaust lane that is not used for the cells is held for the recharge at night (as in the exhaust lane of the application with docket JX-PPA-039).
The water collected in tank 9871 may also feed flood compartments of interlocking layers that have drain and filter ports, so that the water can be flushed, reused or filtered for drinking (as in the layers of the application with docket JX-PPA-043).""")
blk="""**Locking by crossing lamellae.** The interlocking ribs 9891 may be raised lamellae in at least three orientation sets that cross one another at set angles, for example three sets at 60 degrees or four sets at 45 degrees, seated in matching grooves in the face of the adjacent layer, so that the layers lock together and resist sliding relative to each other in every in-plane direction, which ribs running in one direction alone do not. """+LOCK_NUM+"""

**Width-switched channels.** A wall of the contactor channels may move past a shaper that has a smooth zone and a notched zone, so that each channel is set to a wide state giving more flow or to a thin state giving more contact with the salt-liquid film, and the channels are reset each time the wall passes. The controller 9880 may set the share of wide and thin channels from the readings of the sensors 9881. (PUBLIC first-order physics, DERIVED, laminar flow) Wetted area per volume goes as the inverse of the gap, so a thin state at a gap ratio of 1.25, 2, 3, 4 or 5 below the wide state has 1.25, 2, 3, 4 or 5 times the wetted area per volume, while flow at the same pressure goes as the cube of the gap ratio, 1.953125, 8, 27, 64 and 125 times, in the wide state."""
s=before_heading(s,"### 6.7 Uses in the filed families",blk)
blk2="""### 6.8.1 Two versions, and the steps between them
Every form above can be built in two versions: Version A works today with normal, existing equipment, and Version B uses the work units (called spider units) of the filed applications, for when they are built. Each lower version stays selectable; it is not replaced by a higher one.

**Version A: today, with normal equipment.** A bought liquid-desiccant unit with a lithium chloride, lithium bromide, calcium chloride or magnesium chloride solution (6.1), a bought direct evaporative cooler, bought tanks, pump, filter and regenerator, ordinary temperature and humidity sensors and a controller, and a heat source that is bought or already present (an electric heater, solar heat, a heat store or a computing warm-water loop); contactor plates and layers molded or printed in polypropylene; built, run and serviced by a normal crew of people.

**Version B: with the spider units.** The work units of 64/209,179 (PPA-19) have additive heads and construction tools with which the fleet builds shells, frames, racks and jigs at a site while precision items are bought and installed rather than printed, and they come in a size family from micro to mega with a hive or core unit that carries, charges and dispatches smaller units. Used with this unit, the work units print or assemble the contactor plates, the interlocking layers 9890, the frames, tanks and housings, and install the bought parts (pump, filter, sensors, controller). That application delivers the waste heat of a factory, of a hive or of a carrier into enclosed growing structures, and its energy system routes the waste heat of a fuel cell or fuel-cell and turbine hybrid to space heat, a process, a recapture loop or structures (64/209,179 and 64/209,236); that waste heat may likewise be routed to the recharge heat source 9860 to heat the regenerator 9850, so that heat which would otherwise be rejected also gives cooling.

**Steps between Version A and Version B.**
- **Step 1, normal equipment, starting form (stage B0).** A bought desiccant unit with a bought direct evaporative cooler, built and run by people.
- **Step 2, normal equipment with the added options (stages B1 and B2).** The internally cooled contactor plate and the two-tank stored recharge; recharge by waste heat with the salt picked by the temperature of the source, and the condenser for water recovery, all with ordinary parts, built by people.
- **Step 3, mixed (stage B3).** The interlocking layer contactor and the indirect dew-point stage; some spider work units are on the site beside a normal crew, printing the layers and housings, while people fit the bought parts.
- **Step 4, full spider family (Version B, stage B4).** The work units and hive of the filed applications build and service the unit in the families (6.7), and the waste heat of the hive, the carrier or the factory heats the regenerator.
At every step a part of the filed systems may be used in place of an ordinary part where it fits."""
s=before_heading(s,"### 6.9 Making and assembly",blk2)
wr(p,s)
print('done 382-384')
