import ast,glob,json,re,subprocess,collections
D='/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/drawings/'
key={}; srcof={}
for f in ['make_drawings.py']+sorted(glob.glob(D+'make_drawings_v*_add.py'),key=lambda s:int(re.search(r'_v(\d+)_',s).group(1))):
    p=f if f.startswith('/') else D+f
    t=ast.parse(open(p).read())
    for n in ast.walk(t):
        if isinstance(n,ast.Call) and getattr(n.func,'id',None)=='dict':
            par=None
            vals={k.arg:k.value.value for k in n.keywords if isinstance(k.value,ast.Constant) and isinstance(k.value.value,int)}
            if len(vals)>=3:
                for k,v in vals.items():
                    if v in key and key[v]!=k: key.setdefault(f'{v}_dups',[]).append((k,p.split('/')[-1]))
                    else: key[v]=k; srcof[v]=p.split('/')[-1]
nums=sorted(k for k in key if isinstance(k,int))
print(len(nums),nums[:5],nums[-5:])
dups={k:v for k,v in key.items() if isinstance(k,str)}
print('dups',len(dups),list(dups.items())[:8])
fs={}
for L in 'ABCDEFG':
    t=subprocess.run(['pdftotext','-layout',f'/workspace/legal/10-filing-packet/PPA-FS-{L}/PPA-FS-{L}-drawings.pdf','-'],capture_output=True,text=True).stdout
    found=set(int(x) for x in re.findall(r'(?<![\d.×x/-])\b(\d{2,4})\b(?![\d.%×/-])',t))
    fs[L]=sorted(found & set(nums))
    print(L,len(fs[L]))
json.dump({'key':{str(k):key[k] for k in nums},'src':{str(k):srcof[k] for k in nums},'dups':dups,'fs':fs},open('NUMKEY.json','w'),indent=1)
