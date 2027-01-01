#!/usr/bin/env python3
import os, re, json, glob, subprocess
B='/workspace/legal/09-new-ideas/'
D={'PN9C':'packet-JX-PPA-039-PN-9C','p386':'ppa-386-lanes-draft','p383':'packet-383-hybrid-store','p384':'packet-384-desiccant-cooling','p382':'packet-382-interlocking-layers','p044':'packet-B2-gel-ring-lightgate','p045':'packet-B2-waste-energy-hubs','p046':'packet-B2-pipe-protection-sensing','p047':'packet-B2-gravity-uses','HY':'packet-B2-hyperid-gel-medium','CX':'packet-B2-unit-arrays-light-source','DC':'packet-B2-earth-sheltered-data-center','V':'packet-B2-vessel-gyro','T':'packet-B2-two-note-trumpet','C':'packet-B2-chaos-uses','F7':'packet-B2-anatomy-sensing','F8':'packet-B2-see-through-relay'}
import importlib.util
_s=open(B+'packet-B2-runs/dec11-sync/rebuild.py').read(); _pk=_s[_s.index('PK={'):_s.index('WRAP=')]; exec(_pk)
SPEC={k:(c['spec'],c['spec']) for k,c in PK.items()}
SPEC['PN9C']=('src/PN-9C-spec-v5-dec11.md','src/PN-9C-spec-v4-dec10.md'); SPEC['p386']=('src/PPA-386-spec-v8-dec11.md','src/PPA-386-spec-v7-dec10.md')
PRED={'src/PN-9C-spec-v5-dec11.md':'src/PN-9C-spec-v4-dec10.md','src/PN-9C-specification-v5-dec11.html':'src/PN-9C-specification-v4-dec10.html','src/PPA-386-spec-v8-dec11.md':'src/PPA-386-spec-v7-dec10.md','src/JX-PPA-040-specification-v8-dec11.html':'src/PPA-386-specification-v7-dec10.html','src/FILING-CARD-v8-dec11.html':'src/FILING-CARD-v7-dec10.html'}
R=json.load(open(B+'packet-B2-runs/dec11-sync/REBUILD-PAGES.json'))
LEAK=['syldrun','pn-8h','pn-5a','pn-5b','pn-5c','pn-5d','alchemy','nuclear','weapon','stun','heliomesh','military','California address','birth','phone','trap-and-hold','trapped ion','ion trap','spider','boron-seeded','growth chamber','transmut','proton','neutron','#450','row 450','']
PERS=[r'\(?\d{3}\)?[ .-]\d{3}[ .-]\d{4}', r'[\w.+-]+@[\w-]+\.[\w.]+', r'\b\d{2,5} [A-Z][a-z]+ (St|Street|Ave|Avenue|Rd|Road|Dr|Drive|Ln|Lane|Ct|Way|Blvd)\b', r'July 18|1985|07/18', r'customer number', r'REDACTED_CUSTOMER_NUMBER']
DASH=re.compile('[\u2012\u2013\u2014\u2015\u2212]')
def txtfiles(root):
    out=[]
    for dp,dn,fn in os.walk(root):
        if '/backups' in dp or '/superseded' in dp: continue
        for f in fn:
            if f.endswith(('.md','.html','.svg','.txt')) and not f.startswith('SHA256'): out.append(os.path.join(dp,f))
    return out
def cnt(files, pats, regex=False):
    c={}
    for f in files:
        t=open(f,errors='ignore').read(); tl=t.lower()
        for p in pats:
            n=len(re.findall(p,t)) if regex else tl.count(p)
            if n: c[p]=c.get(p,0)+n
    return c
def claims(md):
    t=open(md).read(); s=t.split('## 7. CLAIMS')[1].split('\n## 8.')[0]
    return re.sub(r'\d+','N',s)
OUT={}
for k,d in D.items():
    P=B+d+'/'; BK=P+'backups/pre-dec11-delta-chaos-sync/'
    cur=txtfiles(P); newleak={}; newpers={}; nobase=[]
    for f in cur:
        rel=os.path.relpath(f,P); b=BK+rel
        if not os.path.exists(b) and rel in PRED: b=BK+PRED[rel] if os.path.exists(BK+PRED[rel]) else P+PRED[rel]
        if not os.path.exists(b): b=BK+os.path.basename(rel)
        if not os.path.exists(b): nobase.append(rel); continue
        for pats,rx,acc in ((LEAK,False,newleak),(PERS,True,newpers)):
            a,z=cnt([f],pats,rx),cnt([b],pats,rx)
            for p in a:
                if a[p]>z.get(p,0): acc[rel+':'+p]=a[p]-z.get(p,0)
    lc=cnt([P+SPEC[k][0]],LEAK)
    dash={os.path.relpath(f,P):len(DASH.findall(open(f,errors='ignore').read())) for f in cur}; dash={a:b for a,b in dash.items() if b}
    # pdf text dashes
    pdfd={}
    for f in glob.glob(P+'*.pdf'):
        if 'SB-15A' in f: continue
        t=subprocess.run(['pdftotext',f,'-'],capture_output=True,text=True).stdout; n=len(DASH.findall(t))
        if n: pdfd[os.path.basename(f)]=n
    sp,bs=SPEC[k]
    bspec=BK+bs if os.path.exists(BK+bs) else BK+os.path.basename(bs)
    same=claims(P+sp)==claims(bspec) if os.path.exists(bspec) else 'nobackup:'+bspec
    # chmod
    subprocess.run('find "%s" -type d -exec chmod 700 {} + ; find "%s" -type f -exec chmod 600 {} +'%(P,P),shell=True)
    # checksums
    sumf='SHA256SUMS-DEC11-v8.txt' if k=='p386' else 'SHA256SUMS.txt'
    files=[]
    for dp,dn,fn in os.walk(P):
        if '/backups' in dp or '/superseded' in dp: continue
        for f in fn:
            if f.startswith('SHA256SUMS'): continue
            files.append('./'+os.path.relpath(os.path.join(dp,f),P))
    files.sort()
    h=subprocess.run(['sha256sum']+files,cwd=P,capture_output=True,text=True).stdout
    open(P+sumf,'w').write(h); os.chmod(P+sumf,0o600)
    chk=subprocess.run(['sha256sum','-c','--quiet',sumf],cwd=P,capture_output=True,text=True)
    perm=subprocess.run(r'find "%s" \( -type d ! -perm 700 \) -o \( -type f ! -perm 600 \) | wc -l'%P,shell=True,capture_output=True,text=True).stdout.strip()
    OUT[k]=dict(pages=R[k],new_leak=newleak,spec_leak_terms=lc,nobase=len(nobase),new_personal=newpers,dash_text=dash,dash_pdf=pdfd,claims_same_mod_numerals=same,sumfile=sumf,n_files=len(files),sha_ok=chk.returncode==0,bad_perm=perm)
    print(k, json.dumps(OUT[k]), flush=True)
json.dump(OUT,open(B+'packet-B2-runs/dec11-sync/VERIFY.json','w'),indent=1)
