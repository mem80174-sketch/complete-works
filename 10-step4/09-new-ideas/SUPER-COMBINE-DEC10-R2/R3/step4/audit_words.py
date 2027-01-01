"""Verbatim inclusion audit, day one -> latest, READ ONLY on the words log.
Words-log line 512 is blanked in memory the moment the file is split; it is never kept, printed, quoted or copied.
The shared step4_loader is fed this blanked text (its open is patched), so it never sees line 512 either."""
import sys, re, io, builtins, collections, subprocess
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY')
P='/workspace/legal/WORDS-MASTER.txt'
_L=open(P,encoding='utf-8',errors='ignore').read.split('\n'); _L[511]=''
TEXT='\n'.join(_L); RAW=_L
import step4_loader as SL
_real_open=builtins.open
def _open(f,*a,**k):
    if str(f)==P or str(f).endswith('WORDS-MASTER.txt'): return io.StringIO(TEXT)
    return _real_open(f,*a,**k)
SL.open=_open
PRIVATE_PAT=re.compile(r'disab|calfresh|ssi\b|ssdi|medical|diagnos|\bshore\b|birth|\bborn\b|\b19[5-9]\d\b|\b\d{1,2}/\d{1,2}/(19|20)?\d{2}\b|\bstreet\b|\bave\b|\bapt\b|phone ?(number|#|no\.)|\(\d{3}\)\s*\d{3}|\d{3}[-.]\d{3}[-.]\d{4}|zip|password|passphrase|pin code',re.I)
WEAPON_PAT=re.compile(r'missile|bomblet|munition|warhead|explosive|blast',re.I)
def safe(t):
    if WEAPON_PAT.search(t): return '[wording withheld; treated only as a sensing fan-out idea]'
    return '[private or sensitive content withheld from this file]' if PRIVATE_PAT.search(t) else t
def supplemental:
    out=[];cur=None
    hdr=re.compile(r'^(?:\[|=== )?(t\d{4}u)(?:a\d+|-text|-card)?(?:\]|\s)(.*)$')
    for i,l in enumerate(RAW):
        if i==511: continue
        m=hdr.match(l)
        if m and not re.match(r'^\[?t\d{4}s',l):
            rest=m.group(2); date=''; txt=''
            mm=re.match(r'^\[([^\]]+)\]\s*(.*)$',rest)
            if rest.startswith('—'): date=rest[1:].strip
            elif mm: date,txt=mm.group(1),mm.group(2)
            else: date=rest[:60]; txt=rest
            cur={'id':m.group(1),'date':date.strip,'txt':[txt],'line':i+1}; out.append(cur); continue
        if cur is not None:
            if l.startswith('> '): cur['txt'].append(l[2:])
            elif l.strip=='': pass
            elif re.match(r'^(#\d{4} |\[t\d{4}s|PART )',l): cur=None
            else: cur['txt'].append(l)
    for c in out: c['txt']='\n'.join(cur_t for cur_t in c['txt'] if cur_t).strip
    return out
def all_messages:
    M=SL.load; have={m['id'] for m in M}; added=[]
    for s in supplemental:
        if s['id'] in have: continue
        have.add(s['id']); added.append({'id':s['id'],'date':s['date'],'txt':s['txt'],'src':'supplemental header scan (read-only)'})
    for m in M: m.setdefault('src','shared step4_loader')
    def key(m):
        x=re.match(r'#(\d+)',m['id']); y=re.match(r't(\d+)u',m['id'])
        return (0,int(x.group(1))) if x else ((1,int(y.group(1))) if y else (2,0))
    return sorted(M+added,key=key), len(added)
STOP=set("the and that this with have from your what would will they them then just like also maybe make could should into there their about been were when which some more than only other ones these those because does dont cant isnt its it's ok yes yeah please thank thanks lol haha".split)
def words(t): return [w for w in re.findall(r"[a-z][a-z']{3,}",t.lower) if w not in STOP]
def cited_ids:
    r=subprocess.run(['rg','-o','--with-filename','-g','*.md','-g','*.csv','-g','!**/lean/**','--max-filesize','3M',r't\d{4}u','/workspace/legal/09-new-ideas'],capture_output=True,text=True)
    return collections.Counter(l.rpartition(':')[2] for l in r.stdout.split('\n') if l and 'SUPER-COMBINE-DEC10' not in l.rpartition(':')[0])
def classify(m,cites):
    t=m['txt'].strip; tl=t.lower
    urls=re.findall(r'https?://\S+',t); rest=re.sub(r'https?://\S+','',t).strip(' /\n')
    if urls and len(words(rest))<=2: return 'PUBLIC LINK shared (not the invention text)','PUBLIC'
    if len(words(t))<=3 and not re.search(r'\b(add|run|log|file|make|use|test)\b',tl): return 'CHAT ONLY',''
    q=t.rstrip.endswith('?') or re.match(r'^(is|are|do|does|did|can|could|would|wouldn|what|why|how|when|where|which|who|should)\b',tl)
    n=cites.get(m['id'],0)
    if q and len(words(t))<=25: return ('QUESTION (cited in %d run/queue files)'%n if n else 'QUESTION ONLY'),''
    if n: return 'IDEA/INSTRUCTION — included (cited %d times in queue / run files)'%n,('PUBLIC context' if urls else '')
    return 'IDEA/INSTRUCTION/CHAT — words-coverage (no file cites this id)',('PUBLIC context' if urls else '')

def cited_map:
    r=subprocess.run(['rg','-o','--with-filename','-g','*.md','-g','*.csv','-g','*.json','-g','!**/lean/**','-g','!**/SUPER-COMBINE-DEC10*/**','-g','!**/*.bak*','--max-filesize','3M',r't\d{4}u','/workspace/legal/09-new-ideas','/workspace/legal/counsel'],capture_output=True,text=True)
    mp=collections.defaultdict(collections.Counter)
    for line in r.stdout.split('\n'):
        if not line: continue
        f,_,i=line.rpartition(':')
        if 'SUPER-COMBINE-DEC10' in f: continue
        mp[i][f.replace('/workspace/legal/09-new-ideas/','')]+=1
    return mp
