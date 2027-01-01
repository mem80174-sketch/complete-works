import sys,json,csv,re,subprocess
sys.path.insert(0,'/workspace/legal/09-new-ideas/run-pick5-/scratch')
from drafts_lib import *
from twin_data import ITEMS
from narrow_data import NAR5,G,GNAME
from art_pn5 import ART5
R='/workspace/legal/09-new-ideas/run-pick5-/'
FIELDTXT={'A':'water supply, waste handling, hazardous-materials handling, protective construction and utility corridors','B':'remote-site power, fuel supply, beamed power and thermal storage','C':'civil services in orbit: servicing, towing, rescue, relay and electric tugs','D':'vehicles, cargo handling, sensor delivery, routing and plant-maintenance methods for logistics and remote work sites'}
ART_SUM={}
stats={}
for g in 'ABCD':
    items=[(i,it) for i,it in enumerate(ITEMS) if G[it[0]]==g]
    letter=g
    d=Draft('PN-5%s'%letter,'JX-PPA-024%s (proposed)'%letter,'Civilian twins, group %s (%s): %d general-purpose systems, each in capacity tiers C, M and P'%(letter,GNAME[g],len(items)),
     'The invention relates to civil systems for %s, and to offering each system in three capacity tiers, to several customer classes, and under several licence kinds.'%FIELDTXT[g],
     'Each of the %d systems below is described in general terms using parts that are publicly known in kind. The filing is directed to civil use; a public-sector customer is only a customer class. The three capacity tiers C, M and P are defined by capacity class, in general wording, with no invented numbers. This is one of four group filings (PN-5A to PN-5D) split from one twin set to lower restriction risk; each group stands alone.'%len(items),
     'a civil system')
    d.defs={'Tier C, M, P':'capacity tiers of one system: C smallest capacity class, M middle class, P largest class; the tier changes the size or count of the main components, not the kinds of parts','Customer class':'commercial, private or public-sector customer; the customer class is independent of the tier','Licence kind':'sale, licence or rental of a system or of a right to make it','Control layer':'a controller that receives the state of parts of a system and sends commands to them','Advisory computer':'a computer that gives information only and cannot override an interlock or an emergency stop','Territory':'the region in which an offering is made: one country, a group of allied countries, or global; the filing itself is US only for now'}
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
    d.dis.append(('DI-5%s-0'%letter,'FIG. 0 (new)','Common control set: frame, control layer, interlock and emergency stop, tier selector, advisory computer',[2000,2002,2004,2006,2008]))
    c=d.claim('apparatus',None,'A civil system offered in a capacity tier selected from a first tier, a second tier of larger capacity and a third tier of still larger capacity, the system comprising: a frame (2006) carrying main parts of the system; a control layer (2000) configured to receive a state of the main parts and to send commands to them; a capacity-tier selector (2004) configured to set the tier by the size or count of the main parts; and an interlock and emergency stop (2002) in an actuator power feed that does not pass through the control layer.',[('frame',[2006]),('control layer',[2000]),('tier selector',[2004]),('interlock outside the control layer',[2002])])
    d.claim('apparatus',c,'The civil system of claim %d, further comprising an advisory computer (2008) that gives information only and cannot override the interlock.'%c,[('advisory computer',[2008])])
    d.claim('apparatus',c,'The civil system of claim %d, offered to a commercial, a private or a public-sector customer, the customer class being independent of the tier.'%c,[('customer class',[2004])])
    artrows=[]
    for n,(i,(tw,sid,title,purpose,parts,alt)) in enumerate(items,1):
        base=2100+10*i; refs=[]
        for k,(nm,w,do,mad) in enumerate(parts,1):
            r=base+k; d.part(r,nm,w+' (%s)'%tw,do,mad); refs.append(r)
        np_,lim=NAR5[tw]; r4=base+4; d.part(r4,np_[0],np_[1]+' (%s)'%tw,np_[2],np_[3]); refs4=refs+[r4]
        d.subs['%s assembly'%tw]=refs4
        d.steps.append(('%s: fit %s, %s, %s and %s on the frame and connect them to the control layer; check the tier selector'%(tw,parts[0][0].lower,parts[1][0].lower,parts[2][0].lower,np_[0].lower),refs4+[2000]))
        d.dis.append(('DI-5%s-%02d'%(letter,n),'FIG. %d (new)'%n,'%s: %s'%(tw,title),refs4+[2000,2004,2006]))
        el=[(parts[j][0].lower,[refs[j]]) for j in range(3)]+[(np_[0].lower,[r4]),('control layer',[2000]),('capacity tiers',[2004]),('narrowing limitation',refs4)]
        txt='An apparatus for %s, comprising: %s (%d); %s (%d); %s (%d); %s (%d); and a control layer (2000) configured to receive a state of each and to send commands, the apparatus being offered in a first, a second or a third capacity tier (2004), %s.'%(purpose,parts[0][0].lower,refs[0],parts[1][0].lower,refs[1],parts[2][0].lower,refs[2],np_[0].lower,r4,lim)
        a=d.claim('apparatus',None,txt,el)
        d.claim('apparatus',a,'The apparatus of claim %d, wherein the %s (%d) is of a larger size or count in the third tier than in the first tier.'%(a,parts[0][0].lower,refs[0]),[('size per tier',[refs[0]])])
        d.claim('apparatus',a,'The apparatus of claim %d, wherein the %s (%d) is made of: %s.'%(a,np_[0].lower,r4,np_[3][0].lower+np_[3][1:]),[('made of',[r4])])
        d.claim('method',None,'A method of %s, comprising: fitting %s (%d), %s (%d), %s (%d) and %s (%d) to a frame (2006); connecting them to a control layer (2000); selecting a capacity tier (2004); and operating the apparatus, %s.'%(purpose,parts[0][0].lower,refs[0],parts[1][0].lower,refs[1],parts[2][0].lower,refs[2],np_[0].lower,r4,lim),[('fitting',refs4+[2006]),('connecting',[2000]),('selecting tier',[2004])])
        d.claim('means',None,'An apparatus for %s, comprising: means for %s (%d); means for %s (%d); means for %s (%d); and means for %s (%d).'%(purpose,parts[0][2],refs[0],parts[1][2],refs[1],parts[2][2],refs[2],np_[2],r4),[('means 1',[refs[0]]),('means 2',[refs[1]]),('means 3',[refs[2]]),('means 4',[r4])])
        d.alts.append('%s: %s'%(tw,alt))
        art=ART5.get(tw)
        artrows.append((tw,title,art[0] if art else 'UNSCREENED (see note)', '; '.join(x[0] for x in art[1][:3]) if art else 'not searched in  beyond related items'))
    d.extra=['## Prior-art screen and narrowing (; free web screen, claim text read where shown; not a freedom-to-operate opinion)','| System | Title | Art verdict | Closest documents (full list with links: screen/PRIOR-ART-CLAIM-SCREEN-.md) |\n|---|---|---|---|\n'+'\n'.join('| %s | %s | %s | %s |'%r for r in artrows),'Narrowing rule used: each independent claim now recites a fourth, distinguishing part tied to the first three; the earlier three-part wording is kept only as reserve wording in the notes (not in the claim set).','## Territory\nThis is a US provisional application only. Foreign filing, if any, is a later decision after the lawyer has seen the drafts and buyers have been consulted, inside 12 months of the US filing date. Territory options (US only, US and allies, global) stay as offering modes, not as filing choices.']
    d.abstract='Civil systems for %s, each built from a frame, a control layer, a capacity-tier selector, a hard-wired interlock and four or more main parts, are offered in three capacity tiers to commercial, private and public-sector customers under sale, licence or rental.'%FIELDTXT[g]
    d.notes=['ASSUMPTION FLAG: the part names, where-it-goes and what-it-does entries are the analysis\'s proposals; the part lists were accepted. The fourth part and the limitation clause of each system are optional narrowing options (art-driven) needing the OK.','General civil wording only; the mapping from TW numbers to the sealed items is in sealed/ only (not for the filing).','Export-control check stays on the lawyer\'s list: some systems (space, beamed power, hazardous handling) may need classification before filing; the public text is generic and civil. US only for now ().','Reserve wording: each earlier independent claim recited its first three parts, a control layer and the tiers, without the fourth part and limitation.','Fee: provisional micro $65 / small $130 / undiscounted $325 per 37 CFR 1.16(d); micro status needs the certification.']
    base='twin-split/PN-5%s-%s-PROVISIONAL-DRAFT-'%(letter,GNAME[g].upper.replace(',','').replace(' ','-'))
    import os; os.makedirs(R+'split',exist_ok=True)
    p=R+'split/PN-5%s-%s-DRAFT-'%(letter,GNAME[g].upper.replace(',','').replace(' ','-'))
    open(p+'.md','w').write(d.md('Status: DRAFT (split group %s, narrowed ), content ready; drawings HELD; US only.'%letter))
    chk=d.check; json.dump(chk,open(p+'-check.json','w'),indent=1)
    topdf(p+'.md')
    pages=int(re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo',p+'.pdf'],capture_output=True,text=True).stdout).group(1))
    stats[letter]={'name':GNAME[g],'systems':len(items),'parts':chk['n_parts'],'claims':chk['n_claims'],'indep':chk['indep'],'dis':chk['n_dis'],'steps':chk['n_steps'],'problems':len(chk['problems']),'text_pages':pages,'drawing_sheets':chk['n_dis'],'sheets':pages+chk['n_dis'],'file':p+'.pdf','tws':[x[1][0] for x in items]}
    print(letter,stats[letter])
json.dump(stats,open(R+'split/split-stats.json','w'),indent=1)
