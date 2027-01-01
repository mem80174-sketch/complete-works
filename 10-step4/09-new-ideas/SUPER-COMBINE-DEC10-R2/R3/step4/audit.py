import sys,re,collections,json,math,csv,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import audit_words as A
RUN='/workspace/legal/09-new-ideas/SUPER-COMBINE-DEC10-R2/R3/'
ROOT='/workspace/legal/09-new-ideas/'
M,nsupp=A.all_messages
assert A.RAW[511]==''
mp=A.cited_map; cites={k:sum(v.values) for k,v in mp.items}
ML=open('/workspace/legal/INVENTIONS-MASTER.md',encoding='utf-8').read.split('\n')
ROWS=[]
for i,l in enumerate(ML):
    m=re.match(r'^\| *#?(\d+[a-z]?) *\|(.*)',l)
    if m: ROWS.append({'n':m.group(1),'line':i+1,'txt':m.group(2)})
PK=json.load(open(RUN+'step4/packets.json'))
DOCS=[('ROW#'+r['n'],r['txt']) for r in ROWS]+[('PKT:'+k,open(ROOT+v['spec']).read) for k,v in PK.items if v.get('spec')]
for f in ['UNFILED-INVENTORY-2026-12-09.md','OLDER-ROWS-AUDIT-DEC10.md','CROSS-RUN-BATCH1-DEC10.md','HOLD-LIST-.md','B2-DECLINED-INV049-INV122-INV124-DEC10.md']: DOCS.append(('DOC:'+f,open(ROOT+f).read))
W=lambda t:set(A.words(t))
DW=[(k,W(t)) for k,t in DOCS]
df=collections.Counter(w for _,s in DW for w in s); N=len(DW)
idf={w:math.log((N+1)/(c+1))+1 for w,c in df.items}
def best_doc(t):
    ws=W(t); best=(0,None)
    tot=sum(idf.get(w,1) for w in ws)+1e-9
    for k,s in DW:
        ov=ws&s
        if ov:
            sc=sum(idf.get(w,1) for w in ov)/tot
            if sc>best[0]: best=(sc,k)
    return best
HAND=json.load(open(RUN+'step4/hand_classes.json'))
OUT=[]
for m in M:
    t=m['txt']; aid=m['id']
    if 'OPTIONAL-POST' in aid: cls,pub='optional POST (not the words)',''
    else: cls,pub=A.classify(m,cites)
    status=cls; where='; '.join(f for f,_ in mp.get(aid,collections.Counter).most_common(3)); fix=''; sims=''
    if cls.startswith('IDEA/INSTRUCTION/CHAT'):
        sc,k=best_doc(t)
        if aid in HAND:
            h=HAND[aid]; status=h['status']; where=h.get('where',where or k or ''); fix=h.get('fix',''); sims=h.get('sims','')
        elif sc>=0.45: status='COVERED (content maps to %s, overlap %.3f)'%(k,sc); where=k
        elif len(A.words(t))<8: status='CHAT/SHORT'
        else: status='INSTRUCTION/CHAT (read by hand; no invention content)'
    elif aid in HAND:
        h=HAND[aid]; status=h['status']; where=h.get('where',where); fix=h.get('fix',''); sims=h.get('sims','')
    if status.startswith('IDEA/INSTRUCTION'): sims=sims or 'carried by the runs that cite it (%s)'%where
    OUT.append({'idea':aid,'verbatim':' '.join(A.safe(t).split)[:600],'earliest':aid+' '+m['date'][:40],'where':where,'sims':sims,'status':status,'public':pub,'fix':fix})
def bucket(s):
    if s.startswith('NEWLY ADDED'): return 'newly added'
    if s.startswith('FIXED'): return 'fixed mismatch'
    if s.startswith(('IDEA/INSTRUCTION','COVERED','PRIVATE SCIENCE','HELD','SEALED')): return 'idea or instruction, already correct'
    if s.startswith('OPTIONAL'): return 'optional post (excluded)'
    if s.startswith('PUBLIC'): return 'public link'
    return 'question or chat only'
C=collections.Counter(bucket(o['status']) for o in OUT)
with open(RUN+'INCLUSION-MATRIX.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['idea','verbatim words','earliest id and date','where included','sims and tests','status','PUBLIC flag','wording fixes'])
    for o in OUT: w.writerow([o['idea'],o['verbatim'],o['earliest'],o['where'],o['sims'],o['status'],o['public'],o['fix']])
# master rows
RCLS=json.load(open(RUN+'step4/row_classes.json'))
with open(RUN+'INCLUSION-MATRIX-MASTER-ROWS.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['row','master line','title (first 200 chars)','where included','knob in combine','status'])
    for r in ROWS:
        c=RCLS.get(r['n'],{}); w.writerow(['#'+r['n'],r['line'],' '.join(A.safe(r['txt']).split)[:200],c.get('where','combine knob ROW#'+r['n']),'ROW#'+r['n'],c.get('status','IN COMBINE (knob; tag-scored two ways against all items)')])
json.dump({'messages':len(M),'supplemental':nsupp,'rows':len(ROWS),'counts':C,'out_status':collections.Counter(o['status'].split(' (')[0] for o in OUT).most_common(40),'fixes':[o for o in OUT if o['status'].startswith(('FIXED','NEWLY'))]},open(RUN+'scratch/audit_summary.json','w'),indent=1,default=str)
print(len(M),C)
