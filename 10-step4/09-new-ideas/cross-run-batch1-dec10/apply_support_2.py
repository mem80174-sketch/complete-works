
import re
B='/workspace/legal/09-new-ideas/'
def rd(p): return open(p).read()
def wr(p,s): open(p,'w').write(s)
def sub1(s,a,b):
    assert s.count(a)==1,(a[:70],s.count(a)); return s.replace(a,b)
def before_heading(s,prefix,text):
    m=[x for x in re.finditer(r'^'+re.escape(prefix)+r'.*$',s,re.M)]
    assert len(m)==1,(prefix,len(m)); i=m[0].start()
    return s[:i]+text.rstrip()+'\n\n'+s[i:]
LOCK_NUM = "(PUBLIC geometry, MODELED) If each set of ribs resists only the part of a sliding motion at right angles to it, all sets being equally stiff (ASSUMED), then, in units of the resistance of one set, the weakest direction resists 0.0 for one set, 1.0 for two sets at 90 degrees, 1.7320508075688772 for three sets at 60 degrees and 2.414213562373095 for four sets at 45 degrees, and the best direction resists 1.0, 1.414213562373095, 2.0 and 2.613125929752753. Friction, tooth shear and layer bending are not modeled, and nothing has been built or measured."
# ---- #386 v7
src=B+'ppa-386-lanes-draft/src/PPA-386-spec-v6-dec10.md'; dst=B+'ppa-386-lanes-draft/src/PPA-386-spec-v7-dec10.md'
s=rd(src)
s=before_heading(s,"### 6.9 Making and assembly","""**Coolant mode on an exhaust warm-side loop.** The coolant channels 9561 may be the warm-side loop on the cool face of a thermoelectric skin on the exhaust of a heat-making host (as in the exhaust lane of the application with docket JX-PPA-039). The heat they carry may heat the regenerator of a salt-liquid desiccant of a drying and evaporative cooling unit, driving water out of the weak solution so that strong solution is stored for later cooling (as in the application with docket JX-PPA-042). (SIM, from the runs of those applications, regenerator efficiency ASSUMED 0.5 / 0.7 / 0.85) For a 40 kW host heat load and warm-loop heat of 18.6 / 24.24 / 27.08 kW, the water driven out is 14.506 / 26.4665 / 35.9032 kilograms per hour, which gives 9.8386 / 17.9507 / 24.3511 kW of latent cooling when it is taken up again.

**Local energy store of a computing rack.** Where the heat-exchange body is a cold plate or a rack coolant path of a computing system, the rack may hold a local energy store of battery cells and capacitor cells, short dips in the load going to the capacitor cells and longer ride-through to the battery cells (as in the application with docket JX-PPA-041).""")
s=before_heading(s,"### 6.10 Further options","""**Layered lane bed (as in JX-PPA-043).** The lane bed, or the body that carries the lanes, may be made of stacked layers that lock together without fasteners by raised lamellae in at least three orientation sets that cross one another at set angles, received in matching grooves in the face of the adjacent layer, so that the layers resist sliding relative to each other in every in-plane direction, the lanes being formed in or between the layers. """+LOCK_NUM)
wr(dst,s)
# ---- PN-9C
p=B+'packet-JX-PPA-039-PN-9C/src/PN-9C-spec-v4-dec10.md'; s=rd(p)
s=sub1(s,"and the mode selector 9471 sends each load pulse to one or the other by its length. (Claim 21.)","and the mode selector 9471 sends each load pulse to one or the other by its length. The mode selector may also find a peak-to-average ratio of the load from a sensor and send the load above the average to the fast buffer when the pulse length is below a pulse threshold and the peak-to-average ratio is above a ratio threshold, the split cells carrying the average and otherwise running alone; the thresholds are set per product from its cell data. (Claim 21.)")
s=sub1(s,"so the salt choice 9472 is made from the loop temperature. (Claim 20.)","so the salt choice 9472 is made from the loop temperature. Where the driven-out vapor goes to a condenser instead of scavenging air, the water is collected in a tank for reuse; at the 40 kW host heat load of 6.5 the water driven out and collected is up to 14.506 / 26.4665 / 35.9032 kg per hour (SIM, regenerator efficiency ASSUMED 0.5 / 0.7 / 0.85). (Claims 10 and 20.)")
s=sub1(s,"with coolant cells in the layers, as the engine and machine housings of that application. (Claim 22.)","with coolant cells in the layers, as the engine and machine housings of that application. The ribs or tabs may be raised lamellae in at least three orientation sets that cross one another at set angles, received in matching grooves in the face of the adjacent layer, so that the layers resist sliding relative to each other in every in-plane direction. "+LOCK_NUM+" (Claim 22.)")
s=sub1(s,"so the loop carries more flow where the heat is thin and makes better contact where heat is thick. (Claim 23.)","so the loop carries more flow where the heat is thin and makes better contact where heat is thick. The shaper has a smooth zone that makes a lane thin and a notched zone that makes a lane wide, and the shaper and a wall of the lanes move relative to each other, either a wall member moving past a shaper fixed in the housing or the shaper moving along a wall. (Claim 23.)")
wr(p,s)
print('ok')
