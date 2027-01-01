import json,collections,datetime
R='/workspace/legal/09-new-ideas/spider-drones-build-audit-/'
r=json.load(open(R+'step4/BUILD-AUDIT-.json')); K=json.load(open(R+'step4/PACKET-BUILD-GRADES-.json'))
NOTPROD={41,88,90,120,124,44,45,193}
for x in r:
    if x['row'] in NOTPROD and x['score']!='N/A':
        x.update(score='N/A',type='not a product (name / rule / business / direction)',enable='N/A (nothing to build)',why='not a buildable item (catalog: not a product, or a name/tier/rule row)',filed=None)
def lab(x):
    if x['score']=='MISSING' and x.get('filed'): return 'MISSING (family-level claim only)'
    if x['score']=='MISSING': return 'MISSING (not in any filing)'
    return x['score']
# page estimate per row (spec pages, drawing sheets)
EST={('apparatus','PARTIAL'):(0.5,0.3),('apparatus','MISSING'):(1.0,0.5),('apparatus','FULL'):(0.1,0),
     ('method/software','PARTIAL'):(0.3,0.1),('method/software','MISSING'):(0.6,0.2),('method/software','FULL'):(0.1,0),
     ('variant/lever','PARTIAL'):(0.2,0),('variant/lever','MISSING'):(0.3,0.1),('variant/lever','FULL'):(0,0)}
def bucket(x):
    if x['score']=='N/A': return 'excluded'
    if x.get('filed') is None: return 'not in any filing (new provisional)'
    if x.get('filed') is False: return 'PPA-19 draft (fix now, after the go)'
    if x.get('filed'): return 'filed (add in non-provisional ~Nov 2027, or a new provisional sooner)'
    return 'not in any filing (new provisional)'
B=collections.defaultdict(lambda:[0,0.0,0.0,collections.Counter])
for x in r:
    b=bucket(x)
    if b=='excluded': continue
    sp,dw=EST[(x['type'],x['score'])]; B[b][0]+=1; B[b][1]+=sp; B[b][2]+=dw; B[b][3][x['score']]+=1
C=collections.Counter(lab(x) for x in r); E=collections.Counter(x['enable'] for x in r)
fam=collections.defaultdict(collections.Counter)
for x in r:
    if x['score']!='N/A':
        for p in [w.split(' (')[0] for w in x['where'].split(', ')] if x.get('filed') is not None else ['none']:
            fam[p][x['score']]+=1
L=[]
L+=['# BUILD-BREAKDOWN AUDIT —  (AUDIT ONLY; no breakdowns written)','',
f'Written {datetime.datetime.now:%a %b %d %Y, %-I:%M %p} PT (America/Los_Angeles). 100% the project. Private. Nothing filed, sent or changed in any filed packet; PPA-19 draft not changed.','',
'**Question ():** for everything on record, is the way it is built, made and put together written down so people know ""?','',
'**Test used for each row:** does the filed text (or the PPA-19 draft) give (1) a parts list, (2) where each part goes (numbered parts tied to drawings / exploded or assembly views), (3) what each part does, and (4) how it is made or assembled (materials, steps, sizes)?',
'- **FULL** = all four for that row. **PARTIAL** = some, usually function + a figure, but no parts list / materials / assembly steps. **MISSING (family-level claim only)** = the row sits in a filed family, but the text only says what it does. **MISSING (not in any filing)** = no filed or PPA-19 text found. **N/A** = trade-secret pointers and sealed rows (kept out on purpose), plus 8 name / tier / rule / direction rows that are not buildable things.',
'- **Enablement** (could a skilled person build it from the text?): LOW / MEDIUM / HIGH risk. Counsel decides; this is a pointer.','',
'## Counts (324 master rows)','']
for k in ['FULL','PARTIAL','MISSING (family-level claim only)','MISSING (not in any filing)','N/A']: L.append(f'- {k}: **{C[k]}**')
L+=['','Enablement risk: '+'; '.join(f'{k}: {v}' for k,v in E.most_common),'',
'## Packet build-detail grade (description text only, claims removed)','','| Packet | Words | Numbered parts in text | Material classes | Assembly/making words | Sizes | Figs | Grade |','|---|---|---|---|---|---|---|---|']
for p,v in K.items: L.append(f"| {p} | {v['words']} | {v['numerals']} | {v['materials']} | {v['asm']} | {v['dims']} | {v['figs']} | {v['grade']} |")
L+=['','Note: PPA-FS-A..G drawings are image sheets with numbered parts (spot-checked FS-A FIG. 5: 20, 30, 32, 100, 132, 134, 136), but the filed FS text does not define those numbers ("Existing FIG. 1–56 show…"). That is the single biggest gap.','',
'## Rows by packet','','| Packet | FULL | PARTIAL | MISSING |','|---|---|---|---|']
for p in sorted(fam): L.append(f"| {p} | {fam[p]['FULL']} | {fam[p]['PARTIAL']} | {fam[p]['MISSING']} |")
L+=['','## Fill plan (estimate; NOT started — the refresh rule: ask first)','','Rough rule: apparatus PARTIAL 0.5 p + 0.3 sheet; apparatus MISSING 1 p + 0.5 sheet; method PARTIAL 0.3 p; method MISSING 0.6 p + 0.2 sheet; option/lever 0.2–0.3 p.','','| Where it goes | Rows | FULL/PARTIAL/MISSING | Spec pages | Drawing sheets |','|---|---|---|---|---|']
for b,(n,sp,dw,c) in B.items: L.append(f"| {b} | {n} | {c['FULL']}/{c['PARTIAL']}/{c['MISSING']} | ~{sp:.0f} | ~{dw:.0f} |")
L+=['','Important: build detail added after a provisional is filed does not get that provisional\'s date. Adding it in the non-provisional (~Nov 2027) gets only the NP date for the new detail. A short "build-detail" provisional filed sooner locks an earlier date. Unfiled NP-1..NP-7 drafts (5–7k words each) and CLAIMS-DRAFT-v9..v11 may already hold some of this detail and should be mined first.','',
'## Heuristic limits (honest)','','- Automatic text matching (hand-built TF-IDF + regex counts) over pdftotext. Row→packet mapping from the private catalog "Filing status" (rows 1–266), the PPA-16/17/18 source traces (rows 267+), the PPA-19 trace (picks and the 4 deferred rows removed), and explicit PPA refs in the master.',
'- Image-only drawing text is not read; numbered parts on FS sheets are counted only by the hand spot-check.','- Counts can move a few rows either way. Counsel review needed before relying on any single row.','',
'## Row table','','| # | Item | Type | Where (app no.) | Score | Enablement | Why |','|---|---|---|---|---|---|---|']
for x in r:
    t=x['title'].replace('|','/')[:90]
    if x['score']=='N/A' and not x['type'].startswith('not a product'): t='(trade secret or sealed — title withheld)'
    L.append(f"| {x['row']} | {t} | {x['type']} | {x['where'][:70]} | {lab(x)} | {x['enable']} | {x['why'][:160]} |")
open(R+'BUILD-BREAKDOWN-AUDIT-.md','w').write('\n'.join(L)+'\n')
json.dump({'counts':C,'enable':E,'buckets':{b:[n,round(sp,1),round(dw,1),dict(c)] for b,(n,sp,dw,c) in B.items},'fam':{p:dict(v) for p,v in fam.items}},open(R+'step4/AUDIT-SUMMARY-.json','w'),indent=1,default=dict)
print(C,'\n',{b:(n,round(sp),round(dw),dict(c)) for b,(n,sp,dw,c) in B.items},'\n',{p:dict(v) for p,v in sorted(fam.items)})
