exec(open('/workspace/legal/09-new-ideas/full-run-/step4/run_.py').read)
import os, csv, json, re, collections
OUT=RUN
# ---------- final verbatim pass for Q68 messages ----------
Q68MAP={'':('PUBLIC LINK (the trapped-light knot post that started this; PUBLIC; not cited in vbench)',[],[]),
'—':None}
HANDS={
'':('PUBLIC LINK shared (not the invention text)',[],[]),
'':('QUESTION — origin of Q68 (answered: HoldGate cannot stand in for a missing law; led to  idea)',['HLK-PRISMGATE'],[1]),
'':('IDEA — INCLUDED',['HLK-PRISMGATE','HLK-ENTERONLY','HLK-PRETZEL','HLK-DIODEHOOK'],[1,2,3,4,5,6,13,14,31]),
'':('INSTRUCTION — done (registered as Q68, tests added, not run until go; run now on the go)',['HLK-PRISMGATE'],[1,10]),
'':('QUESTION — answered (PN-9A filed 64/210,233; this run does not touch it)',[],[1,10]),
'':('IDEA — INCLUDED',['HLK-AIRGAP','HLK-COAT','HLK-CONVERT','HLK-GELDIODE','HLK-HEATGEL'],[11,12,13,14,15]),
'':('IDEA — INCLUDED',['HLK-MAGPOL','HLK-SELFCLOSE'],[16,17,18,19]),
'':('IDEA/QUESTION — INCLUDED',['HLK-ABSORBKNOT'],[13]),
'':('IDEA — INCLUDED',['HLK-HOLDONLY','HLK-COOLMAT','HLK-HEATREUSE'],[20,21,22,23]),
'':('IDEA + request for helpful parts — INCLUDED (parts PUBLIC)',['HLK-TOPOFF','HLK-QUARTZ'],[23,24,25,26,27,28,29,30]),
'':('RULE — INCLUDED (ownership rule on Q68; worth-filing check)',['HLK-OWN'],[1,10]),
'':('INSTRUCTION — public knowledge may be used as parts',['HLK-OWN'],[1]),
'':('CHAT / rule restated (always the)',['HLK-OWN'],[]),
'':('IDEA — INCLUDED',['HLK-LINKRINGS','HLK-RAREEARTH','HLK-METALS','HLK-PERCOLOR','HLK-PATWALL','HLK-FUNNEL'],[31,32,33,34,35]),
'':('IDEA + INSTRUCTION (run finds the mix) — INCLUDED',['HLK-REMIXCOST','HLK-ALLINONE','HLK-SFMAT'],[36,37,38,39,40]),
'':('IDEA — INCLUDED (own version kept)',['HLK-NOABSORB'],[41,42,43]),
'':('IDEA — INCLUDED',['HLK-SHAREDENTRY'],[44,45]),
'':('IDEA — INCLUDED',['HLK-PRISMPOINT'],[46,47]),
'':('IDEA — INCLUDED ("Ok this works" = accepts the switchable prism point)',['HLK-COIL','HLK-PRISMPOINT'],[3,47,48]),
'':('IDEA + DRAWING — INCLUDED',['HLK-TIPS','HLK-GOLDEN','HLK-COIL'],[48,49]),
'':('INSTRUCTION — GO for this run',['HLK-GOAL'],[4,13,21,33,14]),
'':('IDEA (live add) — INCLUDED as Test 50',['HLK-DOUBLEWALL'],[50]),
'':('IDEA (live add) — INCLUDED as Test 51',['HLK-GELFEED'],[51]),
'':('INSTRUCTION (live add) — INCLUDED: run uses what we have plus the older items (ALL rule)',['HLK-USEOLDER'],[1,9,10]),
}
KT={k[0]:k for k in K}
FIXES=[
 {'item':'Test 48 earliest id','old':' (queue Test 48)','his_words':': "......."','fix':'earliest id for the coil shape is  (); drawing '},
 {'item':'storage record told to the owner on Dec 6 ( reply)','old':'"The best labs have held light for about a minute in special cold crystals"','his_words':' "...hold it there"','fix':'public record is about one hour (52.9 min 1/e) in 151Eu:YSO, Ma et al. 2021; one minute was the 2013 Pr:YSO record'},
 {'item':'the go message typo','old':'"real light know"','his_words':' "give us a real light know possibly"','fix':'read as "real light knot" (typo-accurate quote kept)'},
 {'item':'magnetic door role','old':'queue Test 16 "the way back is blocked" (could read as a trap)','his_words':' ""','fix':'sim: a one-way part blocks the way back to the source but a loop with an open port still empties to the through side; magnet = routing, not holding'},
 {'item':'double-wall top-off','old':'(none: new)','his_words':' ""','fix':'outer wall passing the held color in also passes it out (reciprocity); the working form lets pump colors in and converts (Test 50)'},
]
q68rows=[]
for i in sorted(HANDS,key=lambda x:int(x[1:-1])):
    ms=byid.get(i)
    txt=A.safe(ms[0]['txt']) if ms else '(not in words log)'
    st,ks,ts=HANDS[i]
    ktxt=' '.join(KT[k][1] for k in ks)+' '+' '.join(RES[t]['name']+' '+RES[t]['verdict'] for t in ts if t in RES)
    cov=A.coverage(txt,set(A.words(ktxt+' '+open('/workspace/legal/09-new-ideas/FULL-RUN-QUEUE-.md').read[-40000:])))
    q68rows.append({'id':i,'date':ms[0]['date'] if ms else '','verbatim':txt,'status':st,'knobs':ks,'tests':ts,'coverage':cov})
# ---------- full matrix ----------
carry={}
fin='/workspace/legal/09-new-ideas/full-run-/INCLUSION-MATRIX--fin29.csv'
for r in csv.DictReader(open(fin,encoding='utf-8')): carry.setdefault(r['id'],r)
cites=A.cited_ids
corpus=set(A.words(open('/workspace/legal/INVENTIONS-MASTER.md',encoding='utf-8').read+open('/workspace/legal/09-new-ideas/FULL-RUN-QUEUE-.md',encoding='utf-8').read))
MAT=[]; seen=collections.Counter
for m in M:
    seen[m['id']]+=1
    i=m['id']; txt=A.safe(m['txt']); short=txt[:200].replace('\n',' ')
    if i in HANDS:
        h=[r for r in q68rows if r['id']==i][0]
        MAT.append({'idea':i,'verbatim words':txt.replace('\n',' '),'earliest id and date':i+' / '+m['date'],'where included':'Q68 run : '+', '.join(h['knobs']),'sims and tests':', '.join('Test %d'%t for t in h['tests']),'status':h['status'],'PUBLIC flag':'PUBLIC' if 'PUBLIC LINK' in h['status'] else 'the','wording fixes':'; '.join(f['fix'] for f in FIXES if i in f['his_words']),'source':m.get('src','')})
    elif i in carry and seen[i]==1:
        r=carry[i]
        MAT.append({'idea':i,'verbatim words':short,'earliest id and date':r.get('earliest id','')+' / '+r.get('date',''),'where included':r.get('where included',''),'sims and tests':'carried (INCLUSION-MATRIX--fin29)','status':r.get('status',''),'PUBLIC flag':r.get('PUBLIC flag',''),'wording fixes':r.get('wording fix',''),'source':'carried'})
    else:
        st,pf=A.classify(m,cites)
        cov=A.coverage(txt,corpus)
        if st.startswith('IDEA/INSTRUCTION/CHAT'): st='IDEA/INSTRUCTION/CHAT — words-coverage %.2f (no file cites this id)'%cov
        MAT.append({'idea':i,'verbatim words':short,'earliest id and date':i+' / '+m['date'][:40],'where included':('queue / run files' if 'included' in st else 'combine words-coverage'),'sims and tests':'outside Q68 subject: not re-run here (standing ALL rule: pulled as enabler where tags match)','status':st,'PUBLIC flag':pf,'wording fixes':'','source':m.get('src','')})
# master rows
for p,r in zip(PAIRS,ROWS):
    MAT.append({'idea':'MASTER ROW #'+r['n'],'verbatim words':A.safe(r['txt'][:200]),'earliest id and date':'inventions master line %d'%r['line'],'where included':'Q68 combine (best Q68 knob %s, score %.3f)'%(p['best_q68_knob'],p['score']),'sims and tests':p['sim'],'status':'IN COMBINE as enabler (channel: %s)'%p['channel'],'PUBLIC flag':'the (public parts inside rows marked in master)','wording fixes':'','source':'INVENTIONS-MASTER.md'})
with open(OUT+'INCLUSION-MATRIX-.csv','w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=list(MAT[0].keys)); w.writeheader; w.writerows(MAT)
STC=collections.Counter(r['status'].split(' (')[0].split(' — words')[0] for r in MAT if not r['idea'].startswith('MASTER'))
nmsg=sum(1 for r in MAT if not r['idea'].startswith('MASTER'))
lowcov=[r for r in MAT if 'words-coverage 0.' in r['status'] and float(re.search(r'coverage (0\.\d+)',r['status']).group(1))<0.5 and r['source']!='carried']
json.dump({'n_messages':nmsg,'n_supp':n_supp,'status_counts':STC,'lowcov':[r['idea'] for r in lowcov]},open(OUT+'scratch/audit-counts.json','w'),indent=1)
# ---------- worth-filing (test 10) ----------
WF={'test':10,'name':'Worth-filing check (facts only)','his_words':' / ',
 'taken_by_prior_art':['split by color into per-color resonator buffers (US 7,313,329)','a cavity door that shuts after light enters (dynamic-Q, coupled-ring store)','rare-earth crystal light storage itself','afterglow phosphor in a clear hydrogel','conversion + band-stop mirror keeping converted light in (LSC)','knotted beam made by a hologram','magneto-optic one-way parts; data diodes','Fibonacci / incommensurate ring sizing; 3D coiled waveguides'],
 'not_found_in_scan (the combination)':['ONE shared entry tip where all color loops converge, and that tip is itself the switchable reverse-prism point (gate merged into the prism, no separate gate)','coiled, intertwined per-color loops (phone-cord / silly-straw coils) with tips tied at that point, in one gel/solid mat, sized in golden-ratio steps','per-color pattern walls, double-sided, with conversion top-off from any surface (Test 50) and the between-walls gel feed (Test 51) as a feed into gated loops','version ladder in one mat: no-absorb gated loops / glow-gel hold-only / Pr / Eu crystal regions, cooled region tied to the superfluid mat','HoldGate trigger + monitor-PIN read-out on already-scattered light + Syldrun lock / refresh scheduling + recapture of leak'],
 'his_own_overlap':'PN-9A (64/210,233, filed Dec 1 2026): reverse prism in a clear mat; light-trap rooms with prism / holdgate / PIN catch (claims 19-21). the; a new filing could claim benefit of it for overlapping matter within 12 months (counsel to confirm). PN-9A is not edited.',
 'provisional_requires':['a written description that shows the owner had the invention (35 USC 112(a))','enough detail for a skilled person to make and use it (enablement)','drawings where needed to understand it (35 USC 113)','cover sheet + fee (no claims, oath or IDS needed for a provisional)'],
 'parts':['entry tip / switchable reverse-prism point (EO region)','per-color coiled loops (material versions)','per-color pattern walls (single and double-sided)','mat body (gel or solid; sealed case)','storage regions (no-absorb, glow-gel, Pr, Eu)','door versions (EO switch, latch self-closing, magnetic routing as add-on)','HoldGate trigger','monitor PINs + lock / Syldrun','cooling region','exit funnel + knot plate'],
 'assembly':['how the loops meet and tie at the tip','wall layering around each loop','where the door sits in the tip','where storage / cooled regions sit','exit funnel order'],
 'drawings':['the Dec 6 sketch (light -> entry -> coiled loop cluster)','tip cross-section with the door','one coil with its wall stack','double-wall cross-section (pump colors in, held color kept)','versions block diagram'],
 'from_his_words_vs_run_filled':'Colors / bands, coil radius rule, wall periods, door extinction and materials are not in the words; the run fills them from public sources and sims (start at the gel / pretzel / one entry, walk up). These are not cards.',
 'licensable_versions':['C: glow-gel hold-only (room temp, low cost)','M: Si3N4 + LN on-chip gated light buffer (ns-us) and Pr crystal region','P: CaF2 / whispering-gallery gated loops (up to ~0.1-0.25 ms) and Eu:YSO crystal region (~53 min) in a superfluid-cooled mat','hold-only and hold-and-release kept as separate licensable tiers'],
 'verdict_facts':'Broad forms are taken by public art. The specific combination (shared switchable prism-point tip + coiled intertwined golden-sized per-color loops + per-color double walls with conversion top-off + version ladder + HoldGate / PIN / Syldrun) was not found as one reference in this scan. The scan is a first pass with generic terms, not a full search. No packet written (the owner has not named one); nothing filed.'}
json.dump({'tests':RES,'worth_filing':WF,'versions':VERS,'improve_loop':IMP,'test_loop':TL,'learning':LEARN,'pairs':PAIRS,'q68':q68rows,'fixes':FIXES,'conc':conc,'maxshare':maxshare,'thr':THR},open(OUT+'step4/RESULTS-.json','w'),indent=1,default=str)
print('matrix rows',len(MAT),'messages',nmsg,STC.most_common(8),'lowcov',len(lowcov))
for r in q68rows: print(r['id'],r['coverage'],r['verbatim'][:60])
