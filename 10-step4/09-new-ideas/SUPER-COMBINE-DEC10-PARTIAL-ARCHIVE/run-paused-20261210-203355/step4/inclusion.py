import sys,re,collections,json,math,glob,os
sys.path.insert(0,'.')
import audit_words as A
M,nsupp=A.all_messages
mp=A.cited_map; cites={k:sum(v.values) for k,v in mp.items}
ROOT='/workspace/legal/09-new-ideas/'
# corpus: master rows + packet specs + inventory/older rows
ML=open('/workspace/legal/INVENTIONS-MASTER.md',encoding='utf-8').read.split('\n')
ROWS=[]
for i,l in enumerate(ML):
    m=re.match(r'^\| *#?(\d+[a-z]?) *\|(.*)',l)
    if m: ROWS.append({'n':m.group(1),'line':i+1,'txt':m.group(2)})
PK={'PN-9C':'packet-JX-PPA-039-PN-9C/src/PN-9C-spec-v4-dec10.md','386':'ppa-386-lanes-draft/src/PPA-386-spec-v7-dec10.md','382':'packet-382-interlocking-layers/src/PPA-382-spec.md','383':'packet-383-hybrid-store/src/PPA-383-spec.md','384':'packet-384-desiccant-cooling/src/PPA-384-spec.md','044':'packet-B2-gel-ring-lightgate/src/PPA-044-spec.md','045':'packet-B2-waste-energy-hubs/src/PPA-045-spec.md','046':'packet-B2-pipe-protection-sensing/src/PPA-046-spec.md','047':'packet-B2-gravity-uses/src/PPA-047-spec.md','HY':'packet-B2-hyperid-gel-medium/src/PPA-B2-HY-spec.md','CX':'packet-B2-unit-arrays-light-source/src/PPA-B2-CX-spec.md','DC':'packet-B2-earth-sheltered-data-center/src/PPA-B2-DC-spec.md','V':'packet-B2-vessel-gyro/src/B2-vessel-gyro-spec.md','T':'packet-B2-two-note-trumpet/src/B2-trumpet-spec.md','C':'packet-B2-chaos-uses/src/B2-chaos-spec.md','F7':'packet-B2-anatomy-sensing/src/PPA-B2F7-spec-built.md','F8':'packet-B2-see-through-relay/src/PPA-B2F8-spec-built.md'}
DOCS=[('ROW#'+r['n'],r['txt']) for r in ROWS]+[('PKT:'+k,open(ROOT+v).read) for k,v in PK.items]
for f in ['UNFILED-INVENTORY-2026-12-09.md','OLDER-ROWS-AUDIT-DEC10.md','CROSS-RUN-BATCH1-DEC10.md']: DOCS.append(('DOC:'+f,open(ROOT+f).read))
W=lambda t:set(A.words(t))
DW=[(k,W(t)) for k,t in DOCS]
df=collections.Counter(w for _,s in DW for w in s); N=len(DW)
idf={w:math.log((N+1)/(c+1))+1 for w,c in df.items}
def best_doc(t):
    ws=W(t); best=(0,None,[])
    for k,s in DW:
        ov=ws&s
        if not ov: continue
        sc=sum(idf.get(w,1) for w in ov)/ (sum(idf.get(w,1) for w in ws)+1e-9)
        if sc>best[0]: best=(sc,k,sorted(ov,key=lambda w:-idf.get(w,1))[:6])
    return best
def where(m):
    c=mp.get(m['id'])
    if not c: return ''
    return '; '.join(f for f,_ in c.most_common(4))
OUT=[]
for m in M:
    t=m['txt']; aid=m['id']
    if 'OPTIONAL-POST' in aid or 'OPTIONAL-POST' in m.get('date',''):
        cls,pub='optional POST (not the words; excluded from the-words counts)',''
    else:
        cls,pub=A.classify(m,cites)
    rec={'id':aid,'date':m['date'][:40],'cls':cls,'pub':pub,'where':where(m),'len':len(A.words(t))}
    if cls.startswith('IDEA/INSTRUCTION/CHAT'):
        sc,k,ov=best_doc(t)
        rec['map']=(k,round(sc,3),ov)
        if sc>=0.45: rec['cls2']='COVERED (content maps to %s, overlap %.3f)'%(k,sc)
        elif rec['len']<8: rec['cls2']='CHAT/SHORT (no invention content)'
        else: rec['cls2']='RESIDUAL (read by hand)'
    OUT.append(rec)
json.dump({'n':len(M),'nsupp':nsupp,'rows':len(ROWS),'out':OUT},open('../scratch/inclusion_pass1.json','w'))
C=collections.Counter(o.get('cls2',o['cls'].split(' (')[0].split(' —')[0]) .split(' (')[0] for o in OUT); print(C)
res=[o for o in OUT if o.get('cls2','').startswith('RESIDUAL')]
print('residual',len(res)); print(collections.Counter(('t' if o['id'].startswith('t') else o['id'][:2]) for o in res))
