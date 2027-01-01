import sys,json,re
sys.path.insert(0,'/workspace/legal/09-new-ideas/run-pick5-/scratch')
from drafts_lib import *
from ppa21_data import FAM
R='/workspace/legal/09-new-ideas/run-pick5-/'
from narrow_data import NAR4,DEMOTE4
from art_pn4 import ART4
FIELD={'PPA-1':'a service or care vehicle with a deployable work space','PPA-2':'a floating module with buoyancy cells and thermosyphon cooling','PPA-4':'a power island with a modular compute campus','PPA-5':'an orbital solar compute block','PPA-6':'a multi-fab industrial park','FS-A':'an optical memory package','FS-B':'a concentrating intake with sequenced release','FS-C':'a path family with a tightest node','FS-D':'a storage-to-rack-edge arrangement','FS-E':'a rack frame carrying power and heat','FS-F':'a control layer for paths, intake, recycle and cooling','FS-G':'a container or rack in a shared cooling medium','PPA-15':'a system for stopping malicious software agents','PPA-16':'a chambered energy and signal cable path','PPA-17':'a light-decoded hybrid processor core','PPA-18':'an equal-length branching superlink'}
d=Draft('PN-4 (PPA-21)','JX-PPA-021 (proposed)','Ten improvement families (six more as dependent features) applied to eighteen filed provisionals: diodes, dampers, black walls, fin ways, latch ladders, frequency-split pointing, isolators, polarization stacking, relay cans, ledgers, hybrid paths, clear carriers, strips, pinholes',
 'The invention relates to improvements that apply across the eighteen earlier filed provisional applications (PPA-1 to PPA-6, FS-A to FS-G and PPA-14 to PPA-18): power OR-ing, vibration damping, heat rejection, latching, optical pointing and isolation, metering and path arrangements.',
 'Each family below is new matter relative to the earlier filings in which it is listed (the feature is not named in the filed text, by regex search of the filed specifications on Nov 28, 2026) or is a generic feature given new forms and numbers. The model numbers quoted are from a calculation model with ASSUMED inputs and are illustrative only. PPA-3 and PPA-14 have no new-matter row.',
 'applying an improvement family to a filed system')
d.defs={'Family':'one improvement that is applied in more than one earlier filing','Application':'the use of a family in the field of one earlier filing','New matter':'a feature not named in the filed text of the earlier filing','Latch ladder':'two or more latches of different principle in series so that a gate fails to seal only if all fail','Dot ledger':'a count of fixed small units used to meter or record','Illustrative model number':'a number from a calculation with ASSUMED inputs; not a claimed performance'}
P=d.part

rows=[]; famclaim={}; screenrows=[]
for fi,(fid,title,purpose,filings,model,parts) in enumerate(FAM):
    base=3000+20*fi; refs=[]
    for k,(n,w,do,mad) in enumerate(parts,1):
        r=base+k; d.part(r,n+' (%s)'%fid,w,do,mad); refs.append(r)
    nar=NAR4.get(fid)
    if nar:
        np_=nar[0]; r4=base+4; d.part(r4,np_[0]+' (%s)'%fid,np_[1],np_[2],np_[3]); refs4=refs+[r4]
    else: refs4=refs
    d.subs['%s %s'%(fid,title)]=refs4
    stepn=parts[0][0].lower+', '+parts[1][0].lower+' and '+parts[2][0].lower
    if nar: stepn='%s, %s, %s and %s'%(parts[0][0].lower,parts[1][0].lower,parts[2][0].lower,nar[0][0].lower)
    d.steps.append(('%s: fit %s in that order and connect them'%(fid,stepn),refs4))
    d.dis.append(('DI-4-%02d'%(fi+1),'FIG. %d (new)'%(fi+1),'%s: parts and arrangement; applications to %s'%(title,filings),refs4))
    fl=[f.strip for f in filings.split(',')]
    if fid in DEMOTE4:
        par=DEMOTE4[fid]; pc=famclaim[par]
        d.claim('apparatus',pc,'The apparatus of claim %d, further comprising %s (%d), %s (%d) and %s (%d), configured to %s.'%(pc,parts[0][0].lower,refs[0],parts[1][0].lower,refs[1],parts[2][0].lower,refs[2],purpose),[(parts[0][0].lower,[refs[0]]),(parts[1][0].lower,[refs[1]]),(parts[2][0].lower,[refs[2]])])
        d.alts.append('%s (dependent feature of %s): applied in %s. Illustrative model: %s. Alternative: use a different kind of the first part (see parts table "Made of").'%(fid,par,filings,model))
    else:
        txt='An apparatus for %s, comprising: %s (%d); %s (%d); %s (%d); and %s (%d), %s.'%(purpose,parts[0][0].lower,refs[0],parts[1][0].lower,refs[1],parts[2][0].lower,refs[2],nar[0][0].lower,refs4[3],nar[1])
        el=[(parts[j][0].lower,[refs[j]]) for j in range(3)]+[(nar[0][0].lower,[refs4[3]]),('narrowing limitation',refs4)]
        a=d.claim('apparatus',None,txt,el); famclaim[fid]=a
        for j in range(3):
            d.claim('apparatus',a,'The apparatus of claim %d, wherein the %s (%d) is made of: %s.'%(a,parts[j][0].lower,refs[j],parts[j][3][0].lower+parts[j][3][1:]),[('made of',[refs[j]])])
        for f in fl[:2]:
            d.claim('apparatus',a,'The apparatus of claim %d, installed in %s.'%(a,FIELD.get(f,'the field of '+f)),[('installed in %s'%f,[refs[0]])])
        d.claim('apparatus',a,'The apparatus of claim %d, further comprising a control layer that receives the state of each part and sends commands to it.'%a,[('control layer',[refs[0]])])
        mt=nar[1]
        d.claim('method',None,'A method of %s, comprising: providing %s (%d), %s (%d), %s (%d) and %s (%d); connecting them; and operating them together, %s.'%(purpose,parts[0][0].lower,refs[0],parts[1][0].lower,refs[1],parts[2][0].lower,refs[2],nar[0][0].lower,refs4[3],mt),[('providing',refs4),('connecting',refs4),('operating',refs4)])
        d.claim('means',None,'An apparatus for %s, comprising: means for %s (%d); means for %s (%d); means for %s (%d); and means for %s (%d).'%(purpose,parts[0][2],refs[0],parts[1][2],refs[1],parts[2][2],refs[2],nar[0][2],refs4[3]),[('means 1',[refs[0]]),('means 2',[refs[1]]),('means 3',[refs[2]]),('means 4',[refs4[3]])])
        d.alts.append('%s: applied in %s. Illustrative model: %s. Alternative: use a different kind of the first part (see parts table "Made of").'%(fid,filings,model))
    art=ART4[fid]
    screenrows.append((fid,title,art[0],('dependent feature of %s'%DEMOTE4[fid]) if fid in DEMOTE4 else 'independent, narrowed with %s'%nar[0][0].lower,'; '.join(x[0] for x in art[1][:3])))
    rows.append((fid,title,filings,model))

d.extra=['## Application of each family to the eighteen filings','| Family | Title | Applied in filings | Illustrative model (ASSUMED) |','|---|---|---|---|']+['| %s | %s | %s | %s |'%r for r in rows]
d.extra.append('Totals: 16 families; 55 new-matter rows over 16 of the 18 filings (none for PPA-3 or PPA-14) and 17 supported-generic rows (source: FILED-18-IMPROVEMENTS-).')
d.extra.append('## Cross-reference\nThe pumped fin-block content (fins on both sides, black perforated wall with fin sweep) is developed as a standalone provisional, PN-3, and is not duplicated here; PPA-21 families F3 and F4 refer to it for the fin block details.')
d.extra.append('## Prior-art screen and narrowing (; free web screen, claim text read where shown; not a freedom-to-operate opinion)')
d.extra.append('| Family | Title | Art verdict | Claim treatment | Closest documents (full list with links: screen/PRIOR-ART-CLAIM-SCREEN-.md) |\n|---|---|---|---|---|\n'+'\n'.join('| %s | %s | %s | %s | %s |'%r for r in screenrows))
d.extra.append('Narrowing rule used: each independent claim now recites a fourth, distinguishing part tied to the first three; the earlier three-part claim is kept only as the reserve wording in the notes below (not in the claim set). Six families whose art is crowded (F5, F7, F9, F14, F15, F16) became dependent features of F3, F4, F8, F13, F13 and F3.')
d.abstract='Ten improvement families are described, each with parts, assembly and claims, and six more as dependent features: ideal-diode two-way transfer, hybrid dampers with a gap adjuster, black perforated walls with fin sweep and emissivity coat, two-sided fin ways with spacer ribs, a latch ladder with a release inhibit relay, a three-way pointing split with radio housekeeping, polarization lanes with a lane-balance monitor, relay cans with a chambered cable passage, an energy dot ledger, and a hybrid cup-light path.'
d.notes=['TERRITORY: US only for now (); foreign filing is later through the lawyer and buyers; all licence and territory options stay as offering modes.','ASSUMPTION FLAG: the part names, where-it-goes and what-it-does entries in this draft are the analysis\'s proposals written from the titles and facts on file; each needs OK before filing (optional suggestions, labelled as options).','PPA-21 released from hold by  message; content only: nothing filed.','Each independent family is a separate inventive concept: ten independent apparatus claims remain (down from 16); counsel may split them into groups (restriction risk). US-only filing for now by ; foreign filing is a later decision.',': F5, F7, F9, F14, F15, F16 were made dependent features after the art screen (crowded art); reserve wording: each earlier independent claim recited only its three parts, e.g. an apparatus comprising ideal-diode controller (3001), pass transistor (3002) and common bus (3003); counsel may restore any of them. All fourth parts and limitation clauses are optional narrowing options needing OK.','Model numbers are illustrative only; no performance claim is made.','Fee: provisional micro $65 / small $130 / undiscounted $325; micro status needs the certification.']
open(R+'ppa21/PPA-21-IMPROVEMENTS-PROVISIONAL-DRAFT-.md','w').write(d.md('Status: DRAFT (off hold), content ready; drawings HELD.'))
json.dump(d.check,open(R+'ppa21/ppa21-check-.json','w'),indent=1)
topdf(R+'ppa21/PPA-21-IMPROVEMENTS-PROVISIONAL-DRAFT-.md')
print(d.check)
