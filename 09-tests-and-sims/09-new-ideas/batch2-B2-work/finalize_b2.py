import sys, os, json, shutil, glob, re, subprocess, hashlib
sys.path.insert(0,'/workspace/legal/09-new-ideas/released-four-dec10')
from finish_packet import finish
from build_common import dash_count, leak_scan, pages
B='/workspace/legal/09-new-ideas'; W=B+'/batch2-B2-work'
TX=json.load(open(W+'/runs_texts.json')); TI=json.load(open(W+'/TIERS-B2.json'))
PK={'vessel':('packet-B2-vessel-gyro','JX-PPA-B2V','#21 + #23','B2-vessel-gyro','vessel-gyro',['runs_vessel_gyro.py','RUNS-VESSEL-GYRO.json']),
    'trumpet':('packet-B2-two-note-trumpet','JX-PPA-B2T','#25','B2-trumpet','two-note-trumpet',['runs_trumpet.py','RUNS-TRUMPET.json','RUNS-TRUMPET-GRID.json']),
    'chaos':('packet-B2-chaos-uses','JX-PPA-B2C','#27','B2-chaos','chaos-uses',['runs_chaos.py','RUNS-CHAOS.json'])}
out={}
for k,(d,D,item,stem,tk,files) in PK.items():
    P=B+'/'+d
    for f in files+['tiers_b2.py','TIERS-B2.json','build_b2.py','overlap7.py']: shutil.copy(W+'/'+f,P+'/runs/'+f)
    t=TI[tk]; tab='Performance basis: '+t['basis']+'. Cost and custom parts are ASSUMED index weights. Grade: C = lowest performing pick, M = middle, P = ceiling.\n\n| Grade | Tier | Pick | Performance | Cost | Custom | Max import reliance |\n|---|---|---|---|---|---|---|\n'
    for r in t['tiers']: tab+=f"| {r['grade']} | {r['tier']} | {r['config']} | {r['performance']} | {r.get('cost_index','')} | {r.get('custom_parts','')} | {str(r['max_import_reliance_pct'])+' %' if 'max_import_reliance_pct' in r else ''} |\n"
    open(P+'/RUNS-DEC10.md','w').write(TX[k].replace('TIERS_'+k,tab))
    spec=open(P+f'/src/{stem}-spec.md').read()
    title=spec.split('## TITLE\n')[1].split('\n')[0]
    nclaims=len(re.findall(r'^\d+\. ',spec.split('## 7. CLAIMS')[1].split('## 8.')[0],re.M))
    res=finish(P,D,item,title,f'{stem}-specification.pdf',f'{stem}-drawings.pdf',nclaims)
    c=open(P+'/FILING-CARD.md').read().replace("The claims wait for the Approve / Change / Drop in chat.","The claims are ROUGH PLACEHOLDERS: final claims come only after the max-ceiling runs and the all-against-all run, then the Approve / Change / Drop.")
    open(P+'/FILING-CARD.md','w').write(c)
    from build_common import md_pdf
    md_pdf(P+'/FILING-CARD.md',P+'/FILING-CARD.pdf',D+' FILING-CARD')
    if os.path.exists(P+'/FILING-CARD.html'): os.replace(P+'/FILING-CARD.html',P+'/src/FILING-CARD.html')
    readme=f"""# {item} {d.replace('packet-B2-','')} ({D}, proposed), draft provisional packet v1, NOT FILED

Thursday, Dec 10, 2026 (America/Los_Angeles). . Built after . Claims are rough placeholders until the max-ceiling runs and the all-against-all run. Docket is proposed.

| File | Upload? |
|---|---|
| {stem}-specification.pdf | YES, as "Specification" |
| {stem}-drawings.pdf | YES, as "Drawings-only black and white line drawings" |
| PTO-SB-15A-blank-unsigned.pdf | YES, after project fills and signs it the owner |
| FILING-CARD.md / .pdf | no (copy the boxes) |
| PRIOR-ART-CHECK.md / .pdf | no |
| RUNS-DEC10.md | no |
| src/, runs/ | no |
"""
    open(P+'/README.md','w').write(readme)
    out[k]=res
json.dump(out,open(W+'/FINISH.json','w'),indent=1,default=str)
for k,v in out.items(): print(k,v)
