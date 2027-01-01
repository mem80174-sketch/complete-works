"""Full verbatim inclusion audit, day one through the latest message. READ ONLY on the words log.
Line 512 of the words log holds private contact data: it is never printed, quoted or copied; any text
equal to it is replaced by [private line withheld]. Health / benefits / birth-date / address patterns are withheld too."""
import sys, re, csv, json, subprocess, collections
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY')
from step4_loader import load
P='/workspace/legal/WORDS-MASTER.txt'
RAW=open(P,encoding='utf-8',errors='ignore').read.split('\n')
PRIV=RAW[511].strip            # held in memory only, never output
PRIVATE_PAT=re.compile(r'disab|calfresh|ssi\b|ssdi|medical|diagnos|\bshore\b|birth|\bborn\b|1985|7/18|july 18|\bstreet\b|\bave\b|\bapt\b|phone ?(number|#|no\.)|\(\d{3}\)\s*\d{3}|\d{3}[-.]\d{3}[-.]\d{4}|zip|password|passphrase|pin code',re.I)
def safe(txt):
    if PRIV and PRIV in txt: txt=txt.replace(PRIV,'[private line withheld]')
    if PRIVATE_PAT.search(txt): return '[private or sensitive content withheld from this file]'
    return txt
def supplemental:
    """entries the shared loader misses (formats after ): 'tNNNNu — date', 'tNNNNu [date] text', '[tNNNNu] date', '=== tNNNNu ...'"""
    out=[];cur=None
    hdr=re.compile(r'^(?:\[|=== )?(t\d{4}u)(?:a\d+|-text|-card)?(?:\]|\s)(.*)$')
    for i,l in enumerate(RAW):
        if i==511: continue
        m=hdr.match(l)
        if m and not re.match(r'^\[?t\d{4}s',l):
            rest=m.group(2); date=''; txt=''
            mm=re.match(r'^—\s*(.*)$',rest) or re.match(r'^\[([^\]]+)\]\s*(.*)$',rest)
            if rest.startswith('—'): date=rest[1:].strip
            elif mm and rest.startswith('['): date,txt=mm.group(1),mm.group(2)
            else: date=rest[:60]; txt=rest
            cur={'id':m.group(1),'date':date.strip,'txt':[txt],'line':i+1}; out.append(cur); continue
        if cur is not None:
            if l.startswith('> '): cur['txt'].append(l[2:])
            elif l.strip=='' : pass
            elif re.match(r'^(#\d{4} |\[t\d{4}s|PART )',l): cur=None
            else: cur['txt'].append(l)
    for c in out: c['txt']='\n'.join(t for t in c['txt'] if t is not None).strip
    return out
def all_messages:
    M=load; have={m['id'] for m in M}
    S=supplemental; added=[]
    for s in S:
        if s['id'] in have: continue
        have.add(s['id']); added.append({'id':s['id'],'date':s['date'],'txt':s['txt'],'src':'supplemental header scan (read-only)'})
    for m in M: m.setdefault('src','shared step4_loader')
    def key(m):
        x=re.match(r'#(\d+)',m['id']); y=re.match(r't(\d+)u',m['id'])
        return (0,int(x.group(1))) if x else ((1,int(y.group(1))) if y else (2,0))
    return sorted(M+added,key=key), len(added)
STOP=set('the and that this with have from your what would will they them then just like also maybe make could should into there their about been were when which some more than only other ones these those because does dont cant isnt its it\'s ok yes yeah please thank thanks lol haha'.split)
def words(t): return [w for w in re.findall(r"[a-z][a-z']{3,}",t.lower) if w not in STOP]
def coverage(txt,corpus):
    w=set(words(txt))
    return (round(sum(1 for x in w if x in corpus)/len(w),3) if w else 1.0)
def cited_ids:
    r=subprocess.run(['rg','-o','--no-filename','-g','*.md','-g','*.csv','-g','!**/lean/**','-g','!**/full-run-/**','--max-filesize','3M',r't(4[6-9]\d\d|5[01]\d\d)u','/workspace/legal/09-new-ideas'],capture_output=True,text=True)
    return collections.Counter(r.stdout.split)
def classify(m, cites):
    t=m['txt'].strip; tl=t.lower
    urls=re.findall(r'https?://\S+',t); rest=re.sub(r'https?://\S+','',t).strip(' /\n')
    if urls and len(words(rest))<=2: return 'PUBLIC LINK shared (not the invention text)','PUBLIC'
    if len(words(t))<=3 and not re.search(r'\b(add|run|log|file|make|use|test)\b',tl): return 'CHAT ONLY',''
    q=t.rstrip.endswith('?') or re.match(r'^(is|are|do|does|did|can|could|would|wouldn|what|why|how|when|where|which|who|should)\b',tl)
    n=cites.get(m['id'],0)
    if q and len(words(t))<=25: return ('QUESTION (cited in %d run/queue files)'%n if n else 'QUESTION ONLY'),''
    if n: return 'IDEA/INSTRUCTION — included (cited %d times in queue / run files)'%n,('PUBLIC context' if urls else '')
    return 'IDEA/INSTRUCTION/CHAT — words-coverage (no file cites this id)',('PUBLIC context' if urls else '')
