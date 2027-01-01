import re,json,collections,sys
sys.path.insert(0,'/workspace/legal/09-new-ideas/run-pick4-/scratch')
from extract import parse, FT
from drlabels import labels
PDF={'PPA-14':'/workspace/legal/10-filing-packet/PPA-14/PPA-14-drawings.pdf','PPA-15':'/workspace/legal/10-filing-packet/PPA-15/PPA-15-drawings.pdf','PPA-16':'/workspace/legal/ppa-16-packet-2026-11-24/PPA-16-drawings.pdf','PPA-17':'/workspace/legal/ppa-17-packet-2026-11-24/PPA-17-drawings.pdf','PPA-18':'/workspace/legal/ppa-18-packet-2026-11-24/PPA-18-drawings.pdf'}
APP={'PPA-14':'64/205,094','PPA-15':'64/205,101','PPA-16':'64/205,358','PPA-17':'64/206,028','PPA-18':'64/206,175'}
MATS=r'silicon|silica|glass|copper|alumin(?:i)?um|steel|polymer|rubber|silicone|ceramic|diamond|quartz|graphene|gallium|indium|germanium|fibre|fiber|water|glycol|oil|gel|foam|titanium|tungsten|gold|silver|niobium|YBCO|superconduct\w*|lithium|hydrogen|ice|wax|paraffin|PTFE|nickel|magnet\w*'
BAD=set('roughly section example standard length near high-cube foot'.split())
def figdesc(name):
    t=re.sub(r'\s+',' ',open(FT+name+'-specification-and-claims.txt',errors='ignore').read())
    i=t.find('BRIEF DESCRIPTION'); j=t.find('DETAILED DESCRIPTION',i) if t.find('DETAILED DESCRIPTION',i)>0 else i+30000
    seg=t[i:j]
    parts=re.split(r'(?=FIG\.? ?\d+\s+(?:shows|—|-|is|are|illustrates|depicts))',seg)
    d={}
    for p in parts:
        m=re.match(r'FIG\.? ?(\d+)\s+(?:shows|—|-|is|are|illustrates|depicts)\s*(.*)',p)
        if m: d[m.group(1)]=re.sub(r'\[\d{4}\]','',m.group(2))[:260].strip(' .—-')
    return d
from crosscheck import spec_nums as _loose, spec_text as _stext, spec_split as _ssplit
def _fallback(name,n):
    t=re.sub(r'\[\d{4}\]','|P|',_ssplit(_stext(name))[0])
    for m in re.finditer(r'(?<![\w$/\-:])'+n+r'(?![\w%/\-]|[.,]\d)',t):
        a=t.rfind('. ',0,m.start())+2; b=t.find('. ',m.end()); b=len(t) if b<0 else b+1
        sent=t[a:b].replace('|P|','').strip()
        pm=re.findall(r'\|P\|',t[:m.start()])
        return sent,None
    return None,None
def build(name):
    L=labels(PDF[name]); sp=parse(name); fd=figdesc(name); loose=_loose(name)
    for n in loose:
        if n not in sp and int(n)>=100 or (n not in sp and n in {l['num'] for l in L}):
            se,_=_fallback(name,n)
            if se: sp[n]={'name':'','para':None,'sent':se[:400],'figs':[],'n':1}
    dn=collections.OrderedDict()
    for l in L:
        if int(l['num'])<10: continue
        e=dn.setdefault(l['num'],{'figs':set(),'labels':collections.Counter()})
        if l['fig']: e['figs'].add(l['fig'])
        if l['label']: e['labels'][l['label']]+=1
    nums=sorted(set(dn)|{k for k in sp if int(k)>=10 and sp[k]['name'].lower() not in BAD and (sp[k]['name'] or k in dn)},key=int)
    rows=[]
    for n in nums:
        d=dn.get(n); s=sp.get(n)
        lab=d['labels'].most_common(1)[0][0] if d and d['labels'] else None
        figs=sorted(d['figs'],key=int) if d else (s['figs'] if s else [])
        nm=None
        if s and len(s['name'].split())<=4 and not re.search(r'\b(is|are|was)\b',s['name']): nm=s['name']
        if (not nm) and lab: nm=lab
        if not nm and s and s['name']: nm=s['name']
        if not nm: nm='(unlabelled in filed drawing; see FIG. %s)'%(','.join(figs) or '?')
        sent=''
        if s:
            sent=s['sent']; 
            sent=re.sub(r'\[\d{4}\]\s*','',sent)
        mats=sorted(set(m.lower() for m in re.findall(r'\b(%s)\b'%MATS,sent,re.I)))
        fdesc=fd.get(figs[0],'') if figs else ''
        rows.append({'ref':n,'part':nm[0].upper()+nm[1:] if nm else nm,'figs':figs,'label':lab,'para':s['para'] if s else None,'sentence':sent,'mats':mats,'in_drawing':bool(d),'in_spec':bool(s),'figdesc':fdesc})
    return {'rows':rows,'figdesc':fd,'n_dr':len(dn),'n_sp':len(sp)}
if __name__=='__main__':
    out={k:build(k) for k in PDF}
    json.dump(out,open('/workspace/legal/09-new-ideas/run-pick4-/scratch/ppa20c-rows.json','w'))
    for k,v in out.items(): print(k,len(v['rows']),'figs',len(v['figdesc']),'in_drawing_only',sum(1 for r in v['rows'] if r['in_drawing'] and not r['in_spec']),'in_spec_only',sum(1 for r in v['rows'] if r['in_spec'] and not r['in_drawing']))
