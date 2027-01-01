import sys,json,csv
sys.path.insert(0,'/workspace/legal/09-new-ideas/run-pick5-/scratch')
from drafts_lib import *
from twin_data import ITEMS
R='/workspace/legal/09-new-ideas/run-pick5-/'
d=Draft('PN-5','JX-PPA-024 (proposed)','Civilian twins: twenty-eight general-purpose systems for disaster relief, logistics, remote power, water, waste and space services, each in capacity tiers C, M and P',
 'The invention relates to civil systems for relief, logistics, remote-site power and supply, water, waste handling, protective construction and space services, and to offering each system in three capacity tiers, to several customer classes, and under several licence kinds.',
 'Each of the twenty-eight systems below is described in general terms using parts that are publicly known in kind. The filing is directed to civil use; a public-sector customer is only a customer class. The three capacity tiers C, M and P are defined by capacity class, in general wording, with no invented numbers.',
 'a civil system')
d.defs={'Tier C, M, P':'capacity tiers of one system: C smallest capacity class, M middle class, P largest class; the tier changes the size or count of the main components, not the kinds of parts','Customer class':'commercial, private or public-sector customer; the customer class is independent of the tier','Licence kind':'sale, licence or rental of a system or of a right to make it','Control layer':'a controller that receives the state of parts of a system and sends commands to them','Advisory computer':'a computer that gives information only and cannot override an interlock or an emergency stop','Territory':'the region in which an offering is made: one country, a group of allied countries, or global'}
P=d.part
P(2000,'Control layer','Common to every system','receive the state of the parts and send commands to them','Controller and wiring')
P(2002,'Interlock and emergency stop','In the power feed of the actuators of every system','stop the system without passing through the control layer','Hard-wired relay or switch')
P(2004,'Capacity-tier selector','Common to every system','set the capacity class of the system as tier C, M or P','Configuration table and part set')
P(2006,'Frame or enclosure','Carrying the parts of every system','hold the parts in place','Steel, aluminium or composite frame')
P(2008,'Advisory computer','Beside the control layer','give information only','Computer with a display')
d.subs={'SA-0 Common control set':[2000,2002,2004,2006,2008]}
d.steps.append(('Fit the frame or enclosure of the chosen system',[2006]))
d.steps.append(('Fit the control layer and the capacity-tier selector',[2000,2004]))
d.steps.append(('Wire the interlock and emergency stop into the actuator power feed so that it does not pass through the control layer',[2002]))
d.steps.append(('Connect the advisory computer for information only',[2008]))
d.dis.append(('DI-5-0','FIG. 0 (new)','Common control set: frame, control layer, interlock and emergency stop, tier selector, advisory computer',[2000,2002,2004,2006,2008]))
c=d.claim('apparatus',None,'A civil system offered in a capacity tier selected from a first tier, a second tier of larger capacity and a third tier of still larger capacity, the system comprising: a frame (2006) carrying main parts of the system; a control layer (2000) configured to receive a state of the main parts and to send commands to them; a capacity-tier selector (2004) configured to set the tier by the size or count of the main parts; and an interlock and emergency stop (2002) in an actuator power feed that does not pass through the control layer.',[('frame',[2006]),('control layer',[2000]),('tier selector',[2004]),('interlock and emergency stop',[2002])])
d.claim('apparatus',c,'The civil system of claim 1, further comprising an advisory computer (2008) that gives information only and cannot override the interlock.',[('advisory computer',[2008])])
d.claim('apparatus',c,'The civil system of claim 1, offered to a commercial, a private or a public-sector customer, the customer class being independent of the tier.',[('customer class',[2004])])
tmap=[]
for i,(tw,sid,title,purpose,parts,alt) in enumerate(ITEMS):
    base=2100+10*i; refs=[]
    for k,(n,w,do,mad) in enumerate(parts,1):
        r=base+k; d.part(r,n,w+' (%s)'%tw,do,mad); refs.append(r)
    d.subs['%s assembly'%tw]=refs
    d.steps.append(('%s: fit %s, %s and %s on the frame and connect them to the control layer; check the tier selector'%(tw,parts[0][0].lower,parts[1][0].lower,parts[2][0].lower),refs+[2000]))
    d.dis.append(('DI-5-%02d'%(i+1),'FIG. %d (new)'%(i+1),'%s: %s'%(tw,title),refs+[2000,2004,2006]))
    el=[('%s'%parts[j][0].lower,[refs[j]]) for j in range(3)]
    txt='An apparatus for %s, comprising: %s (%d); %s (%d); %s (%d); and a control layer (2000) configured to receive a state of each and to send commands, the apparatus being offered in a first, a second or a third capacity tier.'%(purpose,parts[0][0].lower,refs[0],parts[1][0].lower,refs[1],parts[2][0].lower,refs[2])
    a=d.claim('apparatus',None,txt,el+[('control layer',[2000]),('capacity tiers',[2004])])
    d.claim('apparatus',a,'The apparatus of claim %d, wherein the %s (%d) is of a larger size or count in the third tier than in the first tier.'%(a,parts[0][0].lower,refs[0]),[('size per tier',[refs[0]])])
    m=d.claim('method',None,'A method of %s, comprising: fitting %s (%d), %s (%d) and %s (%d) to a frame (2006); connecting them to a control layer (2000); selecting a capacity tier (2004); and operating the apparatus.'%(purpose,parts[0][0].lower,refs[0],parts[1][0].lower,refs[1],parts[2][0].lower,refs[2]),[('fitting',refs+[2006]),('connecting',[2000]),('selecting tier',[2004])])
    d.claim('means',None,'An apparatus for %s, comprising: means for %s (%d); means for %s (%d); and means for %s (%d).'%(purpose,parts[0][2],refs[0],parts[1][2],refs[1],parts[2][2],refs[2]),[('means 1',[refs[0]]),('means 2',[refs[1]]),('means 3',[refs[2]])])
    d.alts.append('%s: %s'%(tw,alt))
    tmap.append((tw,sid))
d.abstract='Twenty-eight civil systems, each built from a frame, a control layer, a capacity-tier selector, a hard-wired interlock and three or more main parts, are offered in three capacity tiers to commercial, private and public-sector customers under sale, licence or rental.'
d.notes=['ASSUMPTION FLAG: the part names, where-it-goes and what-it-does entries in this draft are the analysis\'s proposals written from the titles and facts on file; each needs OK before filing (optional suggestions, labelled as options).','General civil wording only; the mapping from TW numbers to the sealed items is in sealed/TWIN-MAP-.csv (sealed, not for the filing).','Export-control check stays on counsel\'s list: some systems (space, beamed power, hazardous handling) may need classification before filing; the public text is generic and civil.','Claims per system are a starting ladder; the 28 independent apparatus claims may be too many for one provisional: counsel may split into groups.','TW-05 (fuel router) and TW-27 (regeneration) are generic only; control-layer detail of the sealed items is excluded.','Drawings: one new drawing item per system (28) plus a common sheet: production HELD until "get all ready to file".']
open(R+'twin/PN-5-CIVILIAN-TWIN-PROVISIONAL-DRAFT-.md','w').write(d.md('Status: DRAFT, content ready; drawings HELD.'))
json.dump(d.check,open(R+'twin/twin-check.json','w'),indent=1)
sc=list(csv.DictReader(open('/workspace/legal/09-new-ideas/run-pick5-/sealed/SEALED-REVIEW-.csv'))); by={x['id']:x for x in sc}
with open(R+'sealed/TWIN-MAP-.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['TW id','sealed id','sealed title','flags','what stays out of the public draft']); 
    for tw,sid in tmap: w.writerow([tw,sid,by[sid]['name-level title'],by[sid]['flags'],by[sid]['path']])
topdf(R+'twin/PN-5-CIVILIAN-TWIN-PROVISIONAL-DRAFT-.md')
print(d.check)
