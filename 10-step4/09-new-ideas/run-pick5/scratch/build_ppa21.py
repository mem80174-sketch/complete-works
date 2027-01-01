import sys,json,re
sys.path.insert(0,'/workspace/legal/09-new-ideas/run-pick5-/scratch')
from drafts_lib import *
from ppa21_data import FAM
R='/workspace/legal/09-new-ideas/run-pick5-/'
FIELD={'PPA-1':'a service or care vehicle with a deployable work space','PPA-2':'a floating module with buoyancy cells and thermosyphon cooling','PPA-4':'a power island with a modular compute campus','PPA-5':'an orbital solar compute block','PPA-6':'a multi-fab industrial park','FS-A':'an optical memory package','FS-B':'a concentrating intake with sequenced release','FS-C':'a path family with a tightest node','FS-D':'a storage-to-rack-edge arrangement','FS-E':'a rack frame carrying power and heat','FS-F':'a control layer for paths, intake, recycle and cooling','FS-G':'a container or rack in a shared cooling medium','PPA-15':'a system for stopping malicious software agents','PPA-16':'a chambered energy and signal cable path','PPA-17':'a light-decoded hybrid processor core','PPA-18':'an equal-length branching superlink'}
d=Draft('PN-4 (PPA-21)','JX-PPA-021 (proposed)','Sixteen improvement families applied to eighteen filed provisionals: diodes, dampers, black walls, fin ways, latch ladders, frequency-split pointing, isolators, polarization stacking, relay cans, ledgers, hybrid paths, clear carriers, strips, pinholes',
 'The invention relates to improvements that apply across the eighteen earlier filed provisional applications (PPA-1 to PPA-6, FS-A to FS-G and PPA-14 to PPA-18): power OR-ing, vibration damping, heat rejection, latching, optical pointing and isolation, metering and path arrangements.',
 'Each family below is new matter relative to the earlier filings in which it is listed (the feature is not named in the filed text, by regex search of the filed specifications on Nov 28, 2026) or is a generic feature given new forms and numbers. The model numbers quoted are from a calculation model with ASSUMED inputs and are illustrative only. PPA-3 and PPA-14 have no new-matter row.',
 'applying an improvement family to a filed system')
d.defs={'Family':'one improvement that is applied in more than one earlier filing','Application':'the use of a family in the field of one earlier filing','New matter':'a feature not named in the filed text of the earlier filing','Latch ladder':'two or more latches of different principle in series so that a gate fails to seal only if all fail','Dot ledger':'a count of fixed small units used to meter or record','Illustrative model number':'a number from a calculation with ASSUMED inputs; not a claimed performance'}
P=d.part
rows=[]
for fi,(fid,title,purpose,filings,model,parts) in enumerate(FAM):
    base=3000+20*fi; refs=[]
    for k,(n,w,do,mad) in enumerate(parts,1):
        r=base+k; d.part(r,n+' (%s)'%fid,w,do,mad); refs.append(r)
    d.subs['%s %s'%(fid,title)]=refs
    d.steps.append(('%s: fit %s, %s and %s in that order and connect them'%(fid,parts[0][0].lower,parts[1][0].lower,parts[2][0].lower),refs))
    d.dis.append(('DI-4-%02d'%(fi+1),'FIG. %d (new)'%(fi+1),'%s: parts and arrangement; applications to %s'%(title,filings),refs))
    el=[(parts[j][0].lower,[refs[j]]) for j in range(3)]
    a=d.claim('apparatus',None,'An apparatus for %s, comprising: %s (%d); %s (%d); and %s (%d).'%(purpose,parts[0][0].lower,refs[0],parts[1][0].lower,refs[1],parts[2][0].lower,refs[2]),el)
    fl=[f.strip for f in filings.split(',')]
    for f in fl[:2]:
        d.claim('apparatus',a,'The apparatus of claim %d, installed in %s.'%(a,FIELD.get(f,'the field of '+f)),[('installed in %s'%f,[refs[0]])])
    d.claim('apparatus',a,'The apparatus of claim %d, further comprising a control layer that receives the state of each part and sends commands to it.'%a,[('control layer',[refs[0]])])
    m=d.claim('method',None,'A method of %s, comprising: providing %s (%d), %s (%d) and %s (%d); connecting them; and operating them together.'%(purpose,parts[0][0].lower,refs[0],parts[1][0].lower,refs[1],parts[2][0].lower,refs[2]),[('providing',refs),('connecting',refs),('operating',refs)])
    d.claim('means',None,'An apparatus for %s, comprising: means for %s (%d); means for %s (%d); and means for %s (%d).'%(purpose,parts[0][2],refs[0],parts[1][2],refs[1],parts[2][2],refs[2]),[('means 1',[refs[0]]),('means 2',[refs[1]]),('means 3',[refs[2]])])
    d.alts.append('%s: applied in %s. Illustrative model: %s. Alternative: use a different kind of the first part (see parts table "Made of").'%(fid,filings,model))
    rows.append((fid,title,filings,model))
d.extra=['## Application of each family to the eighteen filings','| Family | Title | Applied in filings | Illustrative model (ASSUMED) |','|---|---|---|---|']+['| %s | %s | %s | %s |'%r for r in rows]
d.extra.append('Totals: 16 families; 55 new-matter rows over 16 of the 18 filings (none for PPA-3 or PPA-14) and 17 supported-generic rows (source: FILED-18-IMPROVEMENTS-).')
d.extra.append('## Cross-reference\nThe pumped fin-block content (fins on both sides, black perforated wall with fin sweep) is developed as a standalone provisional, PN-3, and is not duplicated here; PPA-21 families F3 and F4 refer to it for the fin block details.')
d.abstract='Sixteen improvement families are described, each with parts, assembly and claims: ideal-diode OR-ing, dampers, black perforated walls with fin sweep, two-sided fin ways, black radiators, a latch ladder, a water-jacket-free heat path, frequency-split pointing, Faraday isolators, polarization stacking, relay cans, a dot ledger, hybrid cup-light paths, clear carriers, strips on carrier rows, and pinholes.'
d.abstract=d.abstract.replace('a water-jacket-free heat path','a water-jacket tube')
d.notes=['ASSUMPTION FLAG: the part names, where-it-goes and what-it-does entries in this draft are the analysis\'s proposals written from the titles and facts on file; each needs OK before filing (optional suggestions, labelled as options).','PPA-21 released from hold by  message; content only: nothing filed.','Each family is a separate inventive concept: counsel may split the 16 independent apparatus claims into groups (restriction risk).','F7 (water-jacket tube) and F13 to F16 are the thinnest families; they are mostly forms with no model gain; consider keeping them as dependent claims of F1 to F6 or dropping.','Model numbers are illustrative only; no performance claim is made.','Fee: provisional micro $65 / small $130 / undiscounted $325; micro status needs the certification.']
open(R+'ppa21/PPA-21-IMPROVEMENTS-PROVISIONAL-DRAFT-.md','w').write(d.md('Status: DRAFT (off hold), content ready; drawings HELD.'))
json.dump(d.check,open(R+'ppa21/ppa21-check.json','w'),indent=1)
topdf(R+'ppa21/PPA-21-IMPROVEMENTS-PROVISIONAL-DRAFT-.md')
print(d.check)
