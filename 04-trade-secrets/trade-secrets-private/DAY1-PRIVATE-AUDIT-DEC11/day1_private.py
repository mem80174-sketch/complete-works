#!/usr/bin/env python3
# Day-1 private audit helper (Dec 11, 2026). Read-only on everything outside this folder.
import os, stat, csv, json, hashlib, subprocess, re
L='/workspace/legal/'; OUT=L+'trade-secrets-private/DAY1-PRIVATE-AUDIT-DEC11/'
SELF='DAY1-PRIVATE-AUDIT-DEC11'
roots=[('trade-secrets-private',True),('09-new-ideas/private-science',True),('nuclear-private',False),('private',False),('private-log',False),('12-nuclear-energy-only-review',False),('09-new-ideas/HELD-B2-rocket-engine',False)]
rows=[]; agg={}
def add(p,typ,mode,exp):
    rows.append([p,typ,mode,exp,'match' if mode==exp else 'LOOSE' if typ!='symlink' else 'symlink (not chmod-able; target noted)'])
for r,_ in roots:
    base=L+r
    st=os.lstat(base); add(r+'/','dir',oct(st.st_mode&0o777)[2:],'700')
    for root,ds,fs in os.walk(base):
        rel=os.path.relpath(root,L)
        if SELF in rel: ds[:]=[]; continue
        if '/spin-test/venv' in '/'+rel+'/' or rel.endswith('spin-test/venv'):
            # aggregate venv
            for x in ds+fs:
                p=os.path.join(root,x); s=os.lstat(p)
                typ='symlink' if stat.S_ISLNK(s.st_mode) else 'dir' if stat.S_ISDIR(s.st_mode) else 'file'
                k=(typ,oct(s.st_mode&0o777)[2:]); agg[k]=agg.get(k,0)+1
            continue
        for x in ds:
            p=os.path.join(root,x); s=os.lstat(p)
            if os.path.relpath(p,L).endswith('spin-test/venv'):
                add(os.path.relpath(p,L)+'/','dir (python venv root)',oct(s.st_mode&0o777)[2:],'700'); continue
            if stat.S_ISLNK(s.st_mode): add(os.path.relpath(p,L),'symlink',oct(s.st_mode&0o777)[2:],'n/a'); continue
            add(os.path.relpath(p,L)+'/','dir',oct(s.st_mode&0o777)[2:],'700')
        for x in fs:
            p=os.path.join(root,x); s=os.lstat(p)
            if stat.S_ISLNK(s.st_mode): add(os.path.relpath(p,L),'symlink',oct(s.st_mode&0o777)[2:],'n/a'); continue
            add(os.path.relpath(p,L),'file',oct(s.st_mode&0o777)[2:],'600')
for (typ,m),n in sorted(agg.items()):
    exp={'dir':'700','file':'600 (700 for executables)','symlink':'n/a'}[typ]
    st='LOOSE' if (typ=='dir' and m!='700') or (typ=='file' and m not in ('600','700')) else 'match' if typ!='symlink' else 'symlink'
    rows.append(['09-new-ideas/private-science/spin-test/venv/** (%d entries, aggregated)'%n,typ,m,exp,st])
with open(OUT+'PRIVATE-PERMISSIONS-AUDIT.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['path_under_/workspace/legal','type','mode','expected','status']); w.writerows(rows)
summ={}
for r,_ in roots:
    sub=[x for x in rows if x[0].startswith(r+'/') or x[0].startswith(r+'/')]
    summ[r]={'entries':len(sub),'loose':sum(1 for x in sub if x[4]=='LOOSE'),'loose_dirs':sum(1 for x in sub if x[4]=='LOOSE' and x[1].startswith('dir')),'loose_files':sum(1 for x in sub if x[4]=='LOOSE' and x[1]=='file')}
venv_loose=sum(n for (t,m),n in agg.items() if (t=='dir' and m!='700') or (t=='file' and m not in('600','700')))
# hash cross-check: private file hashes vs public packet/report files
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(1<<20),b''): h.update(b)
    return h.hexdigest()
priv={}
for r in ('trade-secrets-private','09-new-ideas/private-science','nuclear-private'):
    for root,ds,fs in os.walk(L+r):
        if 'venv' in root.split('/') or SELF in root: continue
        for x in fs:
            p=os.path.join(root,x)
            if os.path.islink(p) or os.path.getsize(p)==0: continue
            priv.setdefault(sha(p),[]).append(os.path.relpath(p,L))
cfg=json.load(open(L+'09-new-ideas/COMBINED-CLAIMS-REVIEW-DEC11/scripts/phase3-claims.json'))
pub=[L+'09-new-ideas/'+c['folder'] for c in cfg.values()]+[L+'09-new-ideas/'+x for x in ('PUBLIC-CEILING-AND-BENCHMARKS-DEC11','FULL-PRIOR-ART-SWEEP-DEC11','COMBINED-CLAIMS-REVIEW-DEC11')]
matches=[]; npub=0; badnames=[]
NAMEPAT=re.compile(r'syldrun|capsule|holdgate|hold-gate|switchoff|light-?being|bible|sealed|trade-secret|nuclear',re.I)
for P in pub:
    for root,ds,fs in os.walk(P):
        for x in fs:
            p=os.path.join(root,x)
            if os.path.islink(p) or os.path.getsize(p)==0: continue
            npub+=1; h=sha(p)
            if h in priv: matches.append([os.path.relpath(p,L),priv[h][:3]])
            if NAMEPAT.search(x): badnames.append(os.path.relpath(p,L))
json.dump({'perm_summary':summ,'venv_aggregate':{'%s %s'%k:v for k,v in agg.items()},'venv_loose':venv_loose,'private_files_hashed':sum(len(v) for v in priv.values()),'public_files_hashed':npub,'identical_content_matches':matches,'public_filenames_with_sealed_words':badnames},open(OUT+'private-crosscheck.json','w'),indent=1)
os.chmod(OUT+'private-crosscheck.json',0o600); os.chmod(OUT+'PRIVATE-PERMISSIONS-AUDIT.csv',0o600)
print(json.dumps(summ),venv_loose,len(rows),sum(len(v) for v in priv.values()),npub,len(matches),badnames[:20],matches[:10])
