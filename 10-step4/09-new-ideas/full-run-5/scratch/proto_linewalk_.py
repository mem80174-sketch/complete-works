import sys,json,re,collections
sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4')
import guard_t4311u
import improve_t4311u as I, linewalk_t4324u as LW, loader_t4311u as LD
S='/workspace/legal/09-new-ideas/full-run-/'
SIMS=json.load(open(S+'step4/LOOP-RESULTS-.json'))['sims']
G=json.load(open(S+'GAP-LEDGER-.json'))
MT=open('/workspace/legal/INVENTIONS-MASTER.md').read
rows={}
for l in MT.split('\n'):
    m=re.match(r'^\| *(\d+) *\|',l)
    if m and int(m.group(1)) not in rows: rows[int(m.group(1))]=l
W={m['id']:m for m in LD.load if m['id']!=''}
def the(m):
    t=m['txt']
    if m['id'].startswith('#'): return t
    q=re.match(r'\s*"(.*?)"\s*(?:\n|$)',t,re.S)
    return q.group(1) if q else re.split(r'\n\s*(?:=|Decision:|optional)',t,maxsplit=1)[0]
def norm(it):
    m=re.match(r'^#(\d+)$',it) or re.match(r'^INV-?(\d+)$',it)
    return 'INV%03d'%int(m.group(1)) if m else it
serv=collections.defaultdict(set)
for i,r in SIMS.items:
    for it in r.get('serves',[]) or []: serv[norm(str(it))].add(i)
for n,l in rows.items:
    for k in set(re.findall(r'\b(H[A-Z0-9]+(?:-[A-Z0-9]+)*)\b',l)):
        if k in serv: serv['INV%03d'%n]|=serv[k]
IL={}
for k in G['items']:
    n=int(k[3:]); row=rows.get(n,'')
    rowt=list(dict.fromkeys(re.findall(r'\b(t\d{3,4}u)\b',row)))
    IL[k]=[{'id':i,'option_words':o.strip[:200]} for i in rowt if i in W for o in LW.OPTRE.findall(the(W[i]))]
o=LW.walk_lines(IL,serv,SIMS,I.tied,I.isnum,I.walk)
print(o['counts'],o['lines'],o['walk_A_improvements'],o['walk_B_improvements'])
for k,v in o['items'].items:
    for r in v:
        if r['reason'] in ('walked','no better-direction in the record','fewer than 2 of the options'): print(k,r['reason'],r['option_words'][:100],'|',json.dumps(r.get('walk') or r.get('detail'),default=str)[:300])
