import subprocess,hashlib,os,json,glob,tempfile,re
exec(open('filed18_scan.py').read().split('def pt(')[0])
out={}
for k in APPS:
    dr=pdir(k)+'%s-drawings.pdf'%k
    td=tempfile.mkdtemp()
    subprocess.run(['pdftoppm','-r','30','-gray',dr,td+'/p'],check=True)
    hs=[]
    for f in sorted(glob.glob(td+'/p-*.pgm')):
        hs.append(hashlib.md5(open(f,'rb').read()).hexdigest()[:10])
    out[k]=hs
    subprocess.run(['rm','-rf',td])
json.dump(out,open(R+'filed18/drawing-page-hashes.json','w'))
from collections import defaultdict
where=defaultdict(list)
for k,hs in out.items():
    for i,h in enumerate(hs): where[h].append((k,i+1))
dups={h:v for h,v in where.items() if len(set(x[0] for x in v))>1}
print(len(where),len(dups))
pairs=defaultdict(int)
for h,v in dups.items():
    ks=sorted(set(x[0] for x in v))
    for a in ks:
        for b in ks:
            if a<b: pairs[(a,b)]+=1
print(dict(pairs))
inner=defaultdict(int)
for k,hs in out.items(): inner[k]=len(hs)-len(set(hs))
print({k:v for k,v in inner.items() if v})
json.dump({'pairs':{'%s|%s'%k:v for k,v in pairs.items()},'internal_dups':dict(inner)},open(R+'filed18/drawing-dups.json','w'))
