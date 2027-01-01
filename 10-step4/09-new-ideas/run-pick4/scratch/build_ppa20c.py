import json,re,sys,os,subprocess,markdown,html
sys.path.insert(0,'/workspace/legal/09-new-ideas/run-pick4-/scratch')
import ppa20c_spec as SP
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
D='/workspace/legal/09-new-ideas/run-pick4-/'
rows=json.load(open(D+'scratch/ppa20c-rows.json')); cc=json.load(open(D+'scratch/crosscheck-data.json'))
APP={'PPA-14':'64/205,094','PPA-15':'64/205,101','PPA-16':'64/205,358','PPA-17':'64/206,028','PPA-18':'64/206,175'}
TIER={
'PPA-14':'C (least): bottom tiers 202, vendor share 220 large, native share 222 small. M (mid): middle tiers 204. P (best): top tiers 206 with the largest native share 222. The filed FIG. 2 describes the three bands; relative shares are not stated here.',
'PPA-15':'C (least): SA-1 perimeter, SA-2 endless core, SA-7 owner-only stop. M (mid): C plus SA-3 brains and observers, SA-4 decoys, SA-6 sanitized update path. P (best): all sub-assemblies SA-1 to SA-10.',
'PPA-16':'C (least): SA-1 to SA-3 (chamber cable, fill, jacket and splices). M (mid): C plus SA-4 and SA-5 (couplings, rack board pieces, superunits). P (best): all of SA-1 to SA-8.',
'PPA-17':'C (least): SA-1 core and SA-4 converter body. M (mid): C plus SA-2, SA-3 and SA-5. P (best): all of SA-1 to SA-8.',
'PPA-18':'C (least): SA-1 and SA-2 (superlink and control layer). M (mid): C plus SA-3 and SA-4 (ledger, follower stage). P (best): all of SA-1 to SA-8.'}
def clip(s,n=230,num=None):
    s=re.sub(r'\s+',' ',s).strip()
    if len(s)<=n: return s
    i=s.find(num) if num else 0
    if i<0: i=0
    a=max(0,i-n//2); 
    if a>0: a=s.find(' ',a)+1
    b=min(len(s),a+n)
    if b<len(s): b=s.rfind(' ',a,b)
    return ('... ' if a>0 else '')+s[a:b]+(' ...' if b<len(s) else '')
def esc(s): return html.escape(s).replace('|','/')
OUT={}; problems=[]; STATS={}
def build(fl):
    R=[r for r in rows[fl]['rows'] if r['ref'] not in SP.DROP[fl]]
    for r in R:
        if r['ref'] in SP.NAME[fl]: r['part']=SP.NAME[fl][r['ref']]
    byref={r['ref']:r for r in R}
    sas=SP.SA[fl]; assign={}
    for sid,nm,rng,txt in sas:
        for r in R:
            if r['ref'] in assign: continue
            v=int(r['ref'])
            if any(a<=v<=b for a,b in rng): assign[r['ref']]=sid
    left=[r['ref'] for r in R if r['ref'] not in assign]
    if left:
        for x in left: assign[x]='SA-X'
    # validate numerals in step text
    for sid,nm,rng,txt in sas:
        for n in set(re.findall(r'\b(\d{2,4})\b',txt)):
            if n not in byref and not (1<=int(n)<=60 and int(n)<100): problems.append((fl,sid,'step text numeral not in rows',n))
    md=[]
    a=md.append
    a('## %s. %s (application %s)\n'%(fl.split('-')[1],SP.TITLE[fl],APP[fl]))
    c=cc[fl]
    a('Source of the rows: the filed specification text and the filed drawings of %s (numerals read from the drawings PDF text layer; spec sentence quoted in "What it does"). %d numerals: %d in the drawings and the spec, %d only in the drawings, %d only in the spec text. Assembly order below is PROPOSED from the filed text; the filing itself states no order.\n'%(fl,len(R),sum(1 for r in R if r['in_drawing'] and r['in_spec']),sum(1 for r in R if r['in_drawing'] and not r['in_spec']),sum(1 for r in R if r['in_spec'] and not r['in_drawing'])))
    a('### Sub-assemblies\n')
    a('| ID | Sub-assembly | Numerals | Parts | FIGs where it is drawn |\n|---|---|---|---|---|')
    for sid,nm,rng,txt in sas+([('SA-X','Remaining numerals (not placed in a sub-assembly above)',[],'')] if left else []):
        P=[r for r in R if assign[r['ref']]==sid]
        if not P: continue
        figs=sorted({f for r in P for f in r['figs']},key=int)
        a('| %s | %s | %s to %s | %d | %s |'%(sid,esc(nm),P[0]['ref'],P[-1]['ref'],len(P),', '.join(figs[:14])+(' ...' if len(figs)>14 else '')))
    a('\n### Parts table\n')
    a('| Ref. | Part | Where it goes | What it does | Made of / kind |\n|---|---|---|---|---|')
    for sid,nm,rng,txt in sas+([('SA-X','Remaining',[],'')] if left else []):
        for r in [r for r in R if assign[r['ref']]==sid]:
            figs=', '.join(r['figs'][:4]) if r['figs'] else '-'
            where='%s; FIG. %s%s'%(sid,figs,('; para [%s]'%r['para']) if r['para'] and r['para']!='----' else '')
            if r['sentence']: what=clip(r['sentence'],230,r['ref'])
            else: what=clip(('FIG. %s: '%(r['figs'][0] if r['figs'] else '?')+r['figdesc']) if r['figdesc'] else 'Shown in the filed drawing; not described in the filed text.')
            kind=', '.join(r['mats']) if r['mats'] else ('flow-chart step' if fl=='PPA-14' and 302<=int(r['ref'])<=314 else 'not stated in filed text')
            flag='' if (r['in_drawing'] and r['in_spec']) or fl=='PPA-15' else (' [drawing only]' if r['in_drawing'] else ' [spec text only]')
            a('| %s | %s | %s | %s | %s |'%(r['ref'],esc(r['part'])+flag,esc(where),esc(what),esc(kind)))
    a('\n### Assembly order (proposed)\n')
    k=0
    for sid,nm,rng,txt in sas:
        k+=1; a('(%d) %s: %s\n'%(k,nm,txt))
    k+=1; a('(%d) Check each sub-assembly against its parts rows, then run the combined tier you are building (C, M or P). Non-safety steps may be reordered.\n'%k)
    n_steps=k
    a('### Assembly drawing list\n')
    a('| Drawing | What it shows | Status |\n|---|---|---|')
    a('| A-1 | Assembled view with every sub-assembly and its numerals | NEW, to draw |')
    for i,(sid,nm,rng,txt) in enumerate(sas,1):
        P=[r for r in R if assign[r['ref']]==sid]; figs=sorted({f for r in P for f in r['figs']},key=int)
        a('| A-2.%d | %s (%s): exploded or sub-assembly view | %s |'%(i,esc(nm),sid,('existing FIG. '+', '.join(figs[:8])+' shows it as a diagram; exploded view NEW, to draw') if figs else 'NEW, to draw'))
    a('| A-3 | Assembly sequence chart, steps (1) to (%d) | draft chart below; patent-style figure to draw |'%n_steps)
    a('| A-4 | Interconnection map of the sub-assemblies | NEW, to draw |')
    a('\n![assembly sequence](ppa20c-seq-%s.png)\n'%fl)
    a('### Tier labels\n'); a(TIER[fl]+' These are proposed build-depth tiers, not performance claims.\n')
    a('### Gaps found while building this section\n')
    g=[]
    if c['dr_only']: g.append('Numerals in the filed drawings but not in the filed spec text (%d): %s.'%(len(c['dr_only']),', '.join(c['dr_only'][:40])+(' ...' if len(c['dr_only'])>40 else '')))
    if c['spec_only']: g.append('Numerals in the filed spec text but not in the filed drawings (%d; small numbers may be quantities, not part numerals): %s.'%(len(c['spec_only']),', '.join(c['spec_only'])))
    if fl=='PPA-15': g.append('The filed PPA-15 spec text has no reference numerals at all; the 198 numerals exist only in its 34 drawing sheets, so every "What it does" cell uses the FIG. description.')
    if fl=='PPA-16': g.append('Drawing-only numerals 154, 170, 186 and 300 to 310 are view labels and section markers, not parts; kept so counsel can see them. Container-size words (15, 20, 40) were dropped from the parts rows.')
    if fl=='PPA-17': g.append('Numerals 20 and 32 belong to an incorporated application, not to this filing; they are kept and marked.')
    g.append('No filed FIG. is an assembly drawing; the only making-method figure is %s.'%('FIG. 59 (an eleven-step making method)' if fl=='PPA-17' else 'none'))
    for x in g: a('- '+x)
    a('')
    STATS[fl]={'rows':len(R),'sa':len(sas),'steps':n_steps,'left':len(left),'drawings':1+len(sas)+2,'dr_only':len(c['dr_only']),'spec_only':len(c['spec_only'])}
    # sequence chart
    fig,ax=plt.subplots(figsize=(10,1.6+0.45*((len(sas)+1)//2)))
    ax.axis('off'); n=len(sas); cols=2; 
    for i,(sid,nm,rng,txt) in enumerate(sas):
        P=[r for r in R if assign[r['ref']]==sid]
        x=0.02+0.5*(i%cols); y=1-0.95*(i//cols+1)/((n+1)//2)
        ax.text(x,y,'(%d) %s  %s\n     %d parts, %s-%s'%(i+1,sid,nm[:46],len(P),P[0]['ref'] if P else '-',P[-1]['ref'] if P else '-'),transform=ax.transAxes,fontsize=7.5,va='top',bbox=dict(boxstyle='round',fc='#eef3fb',ec='#557'))
    ax.set_title('A-3 draft: assembly sequence, %s (steps run in order (1)...(n))'%fl,fontsize=9)
    plt.savefig(D+'ppa-20c/ppa20c-seq-%s.png'%fl,dpi=130,bbox_inches='tight'); plt.close()
    return '\n'.join(md)
body=[]
hdr="""# PPA-20C DRAFT: full parts tables, sub-assemblies, assembly order and assembly drawing list for PPA-14, PPA-15, PPA-16, PPA-17 and PPA-18

**DRAFT FOR the REVIEW. Content only. Nothing filed, sent or paid. Not a legal document and not legal advice. PPA-21 stays HELD.**

Date: Saturday, Nov 28, 2026, America/Los_Angeles. Run:  (PICK--1, "1 yes and thank you").

**How to read this.** Format follows PPA-20 (Ref. / Part / Where it goes / What it does / Made of; assembly order; tier labels). Conventions: "about" means within 10 percent, ranges include their ends, all numbers are estimates and not test results, and non-safety steps may be reordered. Part names, "Where it goes" and "What it does" come from the filed text and drawings of each filing; where the filed text did not say, the cell says so. The assembly order, sub-assembly grouping and tier labels are PROPOSED by this draft because none of the five filings states them. Sealed, secret, nuclear and military items stay named only: no keys, codes, timings or parameters are given for the owner-only stop (PPA-15) or the sealed matching zone keys (PPA-14).

| Filing | Application | Parts rows | Sub-assemblies | Assembly steps | Assembly drawings listed | Drawing-only numerals | Spec-only numerals |
|---|---|---|---|---|---|---|---|
"""
secs=[build(f) for f in ['PPA-14','PPA-15','PPA-16','PPA-17','PPA-18']]
tot=sum(v['rows'] for v in STATS.values())
for f,v in STATS.items(): hdr+='| %s | %s | %d | %d | %d | %d | %d | %d |\n'%(f,APP[f],v['rows'],v['sa'],v['steps'],v['drawings'],v['dr_only'],v['spec_only'])
hdr+='| **Total** | | **%d** | **%d** | **%d** | **%d** | | |\n\n'%(tot,sum(v['sa'] for v in STATS.values()),sum(v['steps'] for v in STATS.values()),sum(v['drawings'] for v in STATS.values()))
hdr+='All five sections together also carry **Combinations**: each part, kind and step above may be combined with any part, kind or step of any other section, as in PPA-20.\n\n'
md=hdr+'\n\n'.join(secs)
open(D+'ppa-20c/PPA-20C-DRAFT.md','w').write(md)
CSS="body{font-family:Arimo,Arial,sans-serif;font-size:10px;line-height:1.33;margin:16px}table{border-collapse:collapse;width:100%;margin:6px 0}td,th{border:1px solid #888;padding:3px 4px;vertical-align:top;font-size:7.8px;word-break:break-word}td:first-child{white-space:nowrap}table{table-layout:auto}th{background:#e8e8e8}h1{font-size:15px}h2{font-size:12.5px;page-break-before:always}h3{font-size:11px}img{max-width:100%}"
h=D+'ppa-20c/PPA-20C-DRAFT.html'
open(h,'w').write("<html><head><meta charset='utf-8'><style>"+CSS+"</style></head><body>"+markdown.markdown(md,extensions=['tables'])+"</body></html>")
subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--no-pdf-header-footer','--print-to-pdf='+D+'ppa-20c/PPA-20C-DRAFT.pdf','file://'+h],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=180)
json.dump({'stats':STATS,'problems':problems,'total_rows':tot},open(D+'scratch/ppa20c-stats.json','w'))
print(STATS,problems,tot)
