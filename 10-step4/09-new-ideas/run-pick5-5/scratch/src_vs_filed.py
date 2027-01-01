import re,json
exec(open('filed18_scan.py').read().split('def pdir')[0])
def words(t): return re.findall(r"[a-z0-9]+",t.lower())
def sh(w,n=6): return {tuple(w[i:i+n]) for i in range(len(w)-n)}
out={}
for k in ('PPA-16','PPA-17','PPA-18'):
    d={'PPA-16':L+'ppa-16-packet-2026-11-24/','PPA-17':L+'ppa-17-packet-2026-11-24/','PPA-18':L+'ppa-18-packet-2026-11-24/'}[k]+'src/'
    src=' '.join(open(d+f).read() for f in ('spec-body.md','claims.md','abstract.md'))
    ft=open(FT+k+'.txt').read()
    a=sh(words(src)); b=sh(words(ft))
    cov=len(b&a)/len(b); cov2=len(a&b)/len(a)
    out[k]={'filed_shingles_in_src':round(cov,4),'src_shingles_in_filed':round(cov2,4)}
    print(k,out[k])
# 02-patents sources vs PPA-1..6 filed
import glob
m={'PPA-1':'PPA-1-starhitch-lifehaven.md','PPA-2':'PPA-2-px2-cold-core-module.md','PPA-3':'PPA-3-pxl-pxs-lightweight-hull.md','PPA-4':'PPA-4-wellspring-power-compute-campus.md','PPA-5':'PPA-5-sunreach-orbital-compute-and-return-packs.md','PPA-6':'PPA-6-swiftforge-fab-park.md'}
for k,f in m.items():
    src=open(L+'02-patents/'+f).read(); ft=open(FT+k+'.txt').read()
    a=sh(words(src)); b=sh(words(ft))
    out[k]={'filed_shingles_in_src':round(len(b&a)/len(b),4),'src_shingles_in_filed':round(len(a&b)/len(a),4)}
    print(k,out[k])
json.dump(out,open(R+'filed18/src-vs-filed.json','w'),indent=1)
