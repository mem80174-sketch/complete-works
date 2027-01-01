import json
O='/workspace/legal/every-invention-audit-2026-12-29/'
E=[json.loads(l) for l in open(O+'v1/work_entries.jsonl') if l.strip()]
def g(i): return E[i-1]
def add(i,ev): g(i)['ev']+='; '+ev
def more(i,t): g(i)['text']+=' '+t
W='L/WORDS-MASTER.txt:'
INV='L/unfiled-sealed-nonsecret-2026-12-20/01-PRIVATE-INVENTORY-REVERSE-ENGINEERING-AUDIT.csv:'
B='L/bundle-11-3d-conical-stack-2026-12-27/'
BW=B+'DEC27-BUNDLE11-WORDS-SUPPLEMENT-PRIVATE.txt:'
DEV='Devices and computing'; SEC='Security, Syldrun and software'; EN='Energy, factories and materials'; SP='Space and rockets'

# point 2
e=g(21)
e['text']="I had a roughly 10,000-word draft and filed a short overview that leaves out the split-cell idea itself. Only a partial description survives in another filing, and the December 20 test passed through typed inputs. This was held for a lawyer on December 1 and released on December 10. The only deliberate exclusions I found were a few side extensions, and on December 20 you asked for everything left out to go back in. I found no decision to cut the rest."
add(21,'N/packet-JX-PPA-039-PN-9C/HELD-FOR-COUNSEL.md:13-21; '+INV+'7; '+W+'19686')
e=g(22)
e['text']="I had a roughly 14,000-word draft and filed a short overview. I did not find the self-filling part in any filing, and the December 20 test used typed inputs. The December 20 inventory listed it as included, and I found no decision to cut it down."
add(22,'N/ppa-386-lanes-draft/src/PPA-386-spec-v8-dec11.md:109-111; '+INV+'8; '+W+'19686')
more(23,'Only the crystal-growth recipes were meant to stay out, as trade secrets. I found no decision to cut the rest.')
add(23,INV+'9')
e=g(39)
e['text']="Each got about one sentence, and the test numbers were typed in. Your December 6 hold on the probe was about proving it later, once your inventions were made, and on December 20 you asked for all unfiled work to go in. The filed version does not describe your actual probe ideas, and I found no decision to trim it."
add(39,INV+'12; '+W+'19683')
more(47,'The internal weak-spot lists and stress-test notes were deliberately kept out as trade secrets.')
add(47,INV+'11; '+INV+'25')
e=g(67)
e['sev']='Significant'
e['text']="The power and heat figures were mostly typed constants, though the filing labels them as assumed and not claimed. The first ten claims were removed on purpose after you said you were not sure about that sewage-pump combination, and one other claim had assumed figures taken out. The field, background and abstract were left blank when that combination was removed, and drafting notes remain."
add(67,'T/27.txt:10-20; T/27.txt:292-294; N/run-claims-phase4-/families/U-PN7/REVIEW-SHEET-U-PN7-.md:5-8; '+W+'10411-10414; N/run-file-packets-/MASTER-SUMMARY-.md:58')
e['test']='Typed constants, labeled as assumed'
e=g(95)
e['text']="Your December 2 drawings were never written into a filing draft. The inventory said the engine was included, but the filing is a generic overview, and I did not find your hex shafts, sized nozzle holes or tripod design in any filing. You held the engine for a lawyer on December 11, then on December 20 asked for all unfiled and sealed work to go in and for the held packet to be made ready. On December 27 you again asked for any rocket work not yet filed. I found no decision to leave the drawings out."
add(95,W+'16708; '+W+'19683; '+W+'19871; N/HELD-B2-rocket-engine/README.md:1-9; L/bundle-11-rocket-nozzle-skirt-2026-12-27/DEC27-BUNDLE11-ROCKET-WORDS-PRIVATE.txt:63-64')
more(94,'It had been held privately on December 11 and was released with the December 20 batch.')
add(94,INV+'2')
more(117,'The deeper notes were deliberately kept sealed, and on December 20 you approved separating this filing from your other civilian work.')
add(117,'L/day-one-full-audit-2026-12-20/01-REVIEW-PACKETS-AND-REMOVAL-GUIDE.md:4-6')
g(128)['text']=g(128)['text'].replace('the deeper notes stay sealed','the deeper notes were deliberately kept sealed')
g(129)['text']=g(129)['text'].replace('the deeper notes stay sealed','the deeper notes were deliberately kept sealed')
add(129,'L/day-one-full-audit-2026-12-20/01-REVIEW-PACKETS-AND-REMOVAL-GUIDE.md:6')
g(130)['text']=g(130)['text'].replace('the deeper notes stay sealed','the deeper notes were deliberately kept sealed')
add(130,INV+'16')
add(79,'L/DAY-ONE-FULL-AUDIT-FILED-AND-UNFILED-2026-12-23.md:166-167')
g(79)['text']="No money was spent and nothing was exposed. These were my own generic drafts, and you retired them on December 23."
g(96)['text']="These were only reserved names and were never drafted. The plan on record was to file them no earlier than the space version of the engine. No money was spent."

# point 3
common="It went into a paid December 1 provisional filing, and its label was repeated in later follow-on filings. Provisional filings are not public. I found no decision to file it: it was on the keep-out list, and it slipped in during a large batch you approved without looking at each item."
d={148:([32,36,40],"What went in is a one-line label, two short fragments of your words about giant molds over smaller molds, and generic assembly text. No recipe or process steps were disclosed. A line of your words about tiny pinholes dripping dots was also attached by mistake to two other methods in another filing that day.","The tests were simple calculations, and a December 17 hybrid gain was typed in.",'T/36.txt:4623; T/40.txt:4223; T/31.txt:1507-1508; S/SECRET-VS-FILE-DECISIONS--PRIVATE-2026-11-26.md:20; L/TRADE-SECRETS-VAULT-PRIVATE/00-TRADE-SECRET-VS-PATENT-INDEX.md:25'),
149:([31,40],"What went in is a one-line label, a short fragment of your words about chemical and magnetic layering, and generic assembly text. The longer quote attached to it came from other ideas. No recipe or process steps were disclosed.","The early check honestly showed polar alignment is weak at room temperature.",'T/40.txt:3851; N/chain-coverage-/SEALED-LIST-.md:16; S/SECRET-VS-FILE-DECISIONS--PRIVATE-2026-11-26.md:21; L/TRADE-SECRETS-VAULT-PRIVATE/00-TRADE-SECRET-VS-PATENT-INDEX.md:26'),
150:([31,40],"What went in is a one-line label, one sentence of your words about how flash drives trap and store, and generic assembly text. The longer quote attached to it belonged to the making cascade. No recipe or process steps were disclosed.","",'T/40.txt:3675; N/chain-coverage-/SEALED-LIST-.md:17; S/SECRET-VS-FILE-DECISIONS--PRIVATE-2026-11-26.md:22; L/TRADE-SECRETS-VAULT-PRIVATE/00-TRADE-SECRET-VS-PATENT-INDEX.md:27'),
151:([31,40],"What went in is a one-line label, a short fragment of your words about a bondable mat stretched super thin, and generic assembly text. The longer quote attached to it belonged to the making cascade. No recipe or process steps were disclosed.","",'T/40.txt:3856; N/chain-coverage-/SEALED-LIST-.md:18; S/SECRET-VS-FILE-DECISIONS--PRIVATE-2026-11-26.md:23; L/TRADE-SECRETS-VAULT-PRIVATE/00-TRADE-SECRET-VS-PATENT-INDEX.md:35')}
for i,(f,a,b,ev) in d.items():
    e=g(i); e['f']=f; e['text']=' '.join(x for x in (common,a,b) if x); add(i,ev+'; '+W+'11401')
    e['fix']='Keep those entries out of any later public application.'
g(148)['text']=g(148)['text']
for i in (149,150,151): g(i)['text']=g(i)['text'].replace('later follow-on filings','a later follow-on filing')
g(152)['text']="No money was spent and I found no exposure of these steps. These are process steps attached to the making methods. The particle inspection method is a public technique, and a separate inspection workstation using that technique was filed on December 23."
add(152,'T/55.txt:529')

# other fixes
g(27)['text']="The test kept leftovers at full precision and compared that with a deliberately coarse baseline, so the win was built in. The same weak figures went into the public tester, which was unpublished on December 28."
add(27,'L/private-tensor-lane-code-2026-12-26/DESIGN-NOTES.md:1-8; L/competitive/ZERO-DRIFT-TESTER-SECURITY-AUDIT-2026-12-28.md:11-13; /workspace/tester-cleanup-2026-12-28/TRACES.md:3-7')
g(30)['ev']=g(30)['ev'].replace('; '+B+'ncc_ssc_reference_sim_.py:484-491','')
g(30)['text']=g(30)['text'].replace(' Some throughput figures were typed in.','')
g(37)['text']+=' The same section also applies the ceramic materials to other uses.'
add(37,'T/60.txt:2066')
g(45)['name']="Security hooks and multi-CUDA fallback: built-in security cutoffs and extra independent CUDA planes"
g(45)['text']="The detection rates and fallback survival figures were typed-in probabilities. My private notes marked the multi-CUDA fallback and the slot-remapping idea as trade secrets to keep out of filings, yet both were filed. You had asked me to bring in all your security concepts, but I found no record of a decision to change those notes."
add(45,'L/bundle-10-tensor-ceramic-overflow-2026-12-27/part6_sim/sim_part6_security_gem.py:61-70; T/60.txt:937-966; '+BW+'72-79; '+B+'SYLDRUN-PRIVATE-NATIVE-CUDA-AND-MULTI-CUDA-FALLBACK-2026-12-27.md:4; L/TRADE-SECRETS-VAULT-PRIVATE/01-PERMANENT-IN-HOUSE-TRADE-SECRETS/syldrun-security-notes-2026-12-24.md:5; L/TRADE-SECRETS-VAULT-PRIVATE/01-PERMANENT-IN-HOUSE-TRADE-SECRETS/syldrun-security-notes-2026-12-24.md:36')
g(45)['fix']='Drop the percentages, and confirm which of these security ideas you want kept private.'
add(50,'T/36.txt:86')
add(106,'T/57.txt:159-160')
g(106)['name']+=', including the limestone fire barrier'
add(108,'T/57.txt:277-284')
g(108)['name']+=', with the silica tires and depot dock'
add(109,'T/57.txt:275')
e=g(113); e['f']=[59]; e['code']='MYSTERIUM-BUNDLE-09'; e['ev']=e['ev'].replace('; L/bundle-10-tensor-ceramic-overflow-2026-12-27/step4/sim_bundle10.py:157','')
add(115,'L/step4-bundle09-new-mats-sweep-2026-12-27/STEP4-B09-MATS-CIVILIAN-SWEEP.md:1')
add(136,'L/step4-bundle09-new-mats-sweep-2026-12-27/STEP4-B09-MATS-PRIVATE-SEALED-ONLY.md:1-12')

def N(fam,name,sev,risk,code,ev,text,claim,alt,old,how,test,fix,st='Filed',f=(60,)):
    return dict(fam=fam,name=name,st=st,sev=sev,risk=risk,dep='checked',f=list(f),code=code,ev=ev,text=text,claim=claim,alt=alt,old=old,how=how,test=test,fix=fix)
C='Can be tested by computation'
dev=[
N(DEV,"Sub-level rounding underlanes: rounding lanes dropped into a layer under the main lanes",'Minor','Multilayer chip wiring is standard','MYSTERIUM-BUNDLE-10 Part VI 8C.4','T/60.txt:1023-1054; T/60.txt:3041-3056; '+BW+'84-85; '+B+'COMPLETENESS-CHECKLIST--PRIVATE.md:12-13',"Your idea is described with a realistic way to build it, and no figures were attached. I found no test of it.","Moving rounding lanes to a lower layer frees space on the main wiring layer",'Conventional multilayer chip routing','',C,'No dedicated test','Test it in a real chip layout.'),
N(DEV,"Tiny negative-exponent scaling and power jumps: carrying big numbers as a small number plus an exponent",'Severe','Floating-point arithmetic already works this way','MYSTERIUM-BUNDLE-10 Part VI 8C.4A, 8C.8C',B+'sim_negexp_scaling_.py:17-53; T/60.txt:1055-1108; T/60.txt:1499-1523; T/60.txt:3182; T/60.txt:3344; '+BW+'94-104; '+BW+'181-186',"The test compared this with moving whole 512-bit and larger numbers, instead of with the floating-point format computers already use. The power-jump speedup was compared with stepping one unit at a time, which real hardware does not do.","Carrying numbers as a small mantissa and exponent saves energy and speeds up math",'Standard floating-point and block floating-point hardware',B+'sim_negexp_scaling_.py:17-53',C,'Unfair comparison','Retest against standard floating-point hardware.'),
N(DEV,"Roots, veins and Flashpoints: branching paths that run straight to the exit and convert numbers there",'Severe','Tree-shaped chip networks exist','MYSTERIUM-BUNDLE-10 Part VI 8C.6',B+'sim_flashpoint_roots_maxloops.py:42-110; T/60.txt:1141-1235; T/60.txt:3218-3236; '+BW+'108-118',"The savings came from comparing diagonal paths with right-angle ones and from a baseline that sent 512-bit or larger numbers down every wire.","Tapered branching paths and conversion at the exit cut wiring energy",'Tapered H-tree carrying floating-point values',B+'sim_flashpoint_roots_maxloops.py:42-110',C,'Unfair comparison','Retest against a normal floating-point interconnect.'),
N(DEV,"Three-tier interconnect: copper nearby, laser and crystal links farther, and waves that hop past obstacles",'Severe','Optical and wireless chip links are an active field','MYSTERIUM-BUNDLE-10 Part VI 8C.7',B+'sim_3tier_optical_wave_maxloops.py:13-48; T/60.txt:1236-1325; T/60.txt:3237; '+BW+'122-135',"The energy costs were assumed, and most of the reported saving came from the same oversized 512-bit baseline. The copper cladding gain reused the earlier gemstone model.","Mixing copper, light and wave links cuts interconnect energy",'Copper on-chip links plus commercial optical interconnects',B+'sim_3tier_optical_wave_maxloops.py:13-48',C,'Assumed costs and unfair comparison','Retest with published link costs and the same data format on both sides.'),
]
sec=[
N(SEC,"Crystal wrap and hardware path-cut: wrapping the rack chain in crystal and cutting the physical path of bad signals",'Severe','Tamper-resistant enclosures and optical switches exist','MYSTERIUM-BUNDLE-10 Part VI 8C.8; Part VII 8D.3C',B+'sim_crystal_wrap_pathcut_maxloops.py:15-48; T/60.txt:1326-1405; T/60.txt:1806; T/60.txt:3263-3274; '+BW+'148-152',"The near-perfect detection figures came from typed-in probabilities stacked on earlier typed-in probabilities.","Wrapping and path-cutting stop more tampering than standard enclosures",'Commercial tamper-resistant enclosure with hardware isolation',B+'sim_crystal_wrap_pathcut_maxloops.py:15-48',C,'Typed in','Drop the percentages.'),
N(SEC,"Temp-cloud undo: incoming signals only touch temporary copies, so bad actions can be undone",'Severe','Sandboxing and rollback are common','MYSTERIUM-BUNDLE-10 Part VI 8C.8A; Part VII 8D.3D',B+'sim_tempcloud_undo_.py:12-41; T/60.txt:1406-1428; T/60.txt:1823; T/60.txt:3298; '+BW+'155-156; '+B+'SECURITY-STACK-FULL-AUDIT-PRIVATE.md:154-158',"The containment figures came from typed-in fractions. I also presented this as new when much of it was already in your earlier security work.","Temporary copies and staged commits limit damage from stolen keys",'Standard sandbox with transaction rollback',B+'sim_tempcloud_undo_.py:12-41',C,'Typed in','Drop the percentages.'),
N(SEC,"Four-way sensing: checking heat, frequency, electromagnetic waves and multi-color laser light against known devices",'Severe','Physical side-channel monitoring exists','MYSTERIUM-BUNDLE-10 Part VI 8C.8B; Part VII 8D.3E',B+'sim_4modality_telemetry_.py:43-81; T/60.txt:1429-1498; T/60.txt:1844; T/60.txt:3326; '+BW+'159-177',"The detection and false-alarm rates were typed in.","Combining four kinds of sensing catches tampering with fewer false alarms",'Power and thermal side-channel monitoring',B+'sim_4modality_telemetry_.py:43-81','Computation first, then a lab','Typed in','Drop the percentages.'),
N(SEC,"Sealed backup containers and color control: sealed library backups, colored signals, hopping and carrier-encoded math",'Severe','Sealed backups and frequency hopping exist','MYSTERIUM-BUNDLE-10 Part VI 8C.8D; Part VII 8D.3F',B+'ncc_ssc_reference_sim_.py:414-491; T/60.txt:1525-1668; T/60.txt:1862; T/60.txt:3371-3399; '+BW+'189-200',"The containment gains and the math speedups were typed in, and the speedup again assumed a slow 512-bit baseline.","Sealed backups, color control and carrier-encoded math improve security and speed",'Immutable backups and wavelength-division optical links',B+'ncc_ssc_reference_sim_.py:414-491',C,'Typed in','Drop the percentages.'),
]
cer=N(EN,"Ceramic-hex sandwich panel: small ceramic hex tiles over a roll-packed braided tube and foam core",'Significant','Sandwich panels and tiled armor exist','MYSTERIUM-BUNDLE-10 Part II','T/60.txt:345-383; T/60.txt:2752-2775; L/bundle-10-tensor-ceramic-overflow-2026-12-27/step4/sim_bundle10.py:150-227; L/ceramic-hex-sandwich-step4-2026-12-26/STEP4-CERAMIC-HEX-TUBE-FOAM-SANDWICH-REPORT.md:11-21; L/ceramic-hex-sandwich-step4-2026-12-26/step4_ceramic_hex_model.py:1',"The panel structure is described and the main claim is structural. The table is labeled verified but reuses the typed ceramic density and assumed core and seam values, and two narrower claims rely on those figures. The weight saving was against steel plate without checking equal strength, and impact was never computed.","A curved ceramic-hex sandwich panel is lighter than steel at useful strength",'Fiberglass foam-core sandwich panel of equal strength','L/bundle-10-tensor-ceramic-overflow-2026-12-27/step4/sim_bundle10.py:150-227','Computation first, then a lab','Assumed inputs; mass-only comparison','Compare at equal strength and drop the modeled figures from the claims.')
mis=N(SP,"Moon and Mars mission plans: a mothership in orbit, boosters, fuel and battery pods, and pre-staged mini ships",'Minor','Orbital rendezvous and strap-on boosters are established','-','L/bundle-11-rocket-nozzle-skirt-2026-12-27/MISSION-ARCHITECTURE-NOTES-2026-12-28-PRIVATE.md:1-70',"No money was spent and I found no exposure. These December 28 notes mostly state the physical limits honestly, but they reuse the weak ceramic weight figures and the modeled super-battery energy.",'An orbiting mothership and modular pods cut the cost of Moon and Mars trips','Conventional orbital refueling mission','',C,'First-order notes reusing weak figures','Keep private and redo with measured figures.',st='Unfiled',f=())
out=[]
for i,e in enumerate(E,1):
    out.append(e)
    if i==30: out+=dev
    if i==45: out+=sec
    if i==101: out.append(mis)
    if i==113: out.append(cer)
for e in out:
    if e['name'].startswith('New media family 6'):
        e['text']=e['text'].replace('No money was spent. A December 1 filing','No separate fee was spent. A paid December 1 filing')
    if e['sev']=='No real problem found' and e['st']!='Filed':
        e['text']+=' This rating only means my work did no damage; it does not show the idea works.'
open(O+'work_entries.jsonl','w').write(''.join(json.dumps(e)+'\n' for e in out))
print(len(out))
