import re,glob,os,json,collections
exec(open('filed18_scan.py').read().split('def pdir')[0])
inv={v:k for k,v in APPS.items()}
bad=collections.Counter(); ok=collections.Counter(); ex=[]
idre=re.compile(r'\b(PPA-FS-[A-G]|PPA-1[4-8]|PPA-[1-6])\b(?!\d)')
for f in glob.glob(L+'**/*.md',recursive=True):
    if '.bak' in f or '/run-pick5-/' in f or '/backups/' in f: continue
    try: txt=open(f,errors='ignore').read()
    except: continue
    for ln in txt.split('\n'):
        apps=set(re.findall(r'64/20\d,\d{3}',ln)); ids=set(idre.findall(ln))
        if len(apps)==1 and len(ids)==1:
            a=apps.pop(); i=ids.pop()
            if a in inv:
                if inv[a]==i: ok[i]+=1
                else:
                    bad[(i,a)]+=1
                    if len(ex)<12: ex.append((f.replace(L,''),i,a,ln[:140]))
print('consistent lines',sum(ok.values()),'mismatched lines',sum(bad.values()))
print(bad.most_common(10))
for e in ex: print(e)
json.dump({'ok':sum(ok.values()),'bad':[[list(k),v] for k,v in bad.items()],'examples':ex},open(R+'filed18/appnum-check.json','w'),indent=1)
