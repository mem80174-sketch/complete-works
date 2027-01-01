import sys, os, json, re, subprocess, hashlib, glob
sys.path.insert(0, '/workspace/legal/09-new-ideas/released-four-dec10')
from finish_packet import finish
B='/workspace/legal/09-new-ideas/'
PK=[('packet-B2-gel-ring-lightgate','JX-PPA-044','#11','PPA-044'),('packet-B2-waste-energy-hubs','JX-PPA-045','#14','PPA-045'),('packet-B2-pipe-protection-sensing','JX-PPA-046','#17 + #18','PPA-046'),('packet-B2-gravity-uses','JX-PPA-047','#20','PPA-047')]
out={}
for slug,d,item,sp in PK:
    P=B+slug; s=open(P+f'/src/{sp}-spec.md').read()
    title=s.split('## TITLE\n')[1].split('\n')[0].strip()
    nc=len(re.findall(r'^\d+\. ', s.split('## 7. CLAIMS')[1].split('## 8.')[0], re.M))
    open(P+'/README.md','w').write(f"# {item} draft provisional packet ({d}, proposed), NOT FILED\n\nThursday, Dec 10, 2026 (America/Los_Angeles). . Built after  in batch 2. Nothing filed, signed, uploaded, paid or sent. Claims wait for the combined Approve / Change / Drop review.\n\n| File | Upload? |\n|---|---|\n| {sp}-specification.pdf | YES, as \"Specification\" |\n| {sp}-drawings.pdf | YES, as \"Drawings-only black and white line drawings\" |\n| PTO-SB-15A-blank-unsigned.pdf | YES, after project fills and signs it the owner |\n| FILING-CARD.md /.pdf | no (copy the boxes) |\n| PRIOR-ART-CHECK.md /.pdf | no |\n| RUNS-DEC10.md | no |\n| src/ | no |\n")
    res=finish(P,d,item,title,f'{sp}-specification.pdf',f'{sp}-drawings.pdf',nc)
    h=[]
    for f in sorted(glob.glob(P+'/*')):
        if os.path.isfile(f) and not f.endswith('SHA256SUMS.txt'): h.append(hashlib.sha256(open(f,'rb').read()).hexdigest()+'  '+os.path.basename(f))
    open(P+'/SHA256SUMS.txt','w').write('\n'.join(h)+'\n')
    res['claims']=nc; res['title']=title; res['hashes']=h
    out[slug]=res
json.dump(out,open(B+'packet-B2-runs/FINISH.json','w'),indent=1)
for k,v in out.items(): print(k, v['spec_pages'], v['sheets'], v['claims'], 'dash', v['dashes_outside_official_form'], v['dash_files'], 'leaks', v['leaks'])
