import os,subprocess,re,json,shutil
import gen,draw,merge,bundle_d,entries as EN
from build_packets_lib import build_one
FAMS=[('A','PN-8A','JX-PPA-030','rack, path, signal and compute'),('BC','PN-8BC','JX-PPA-031','energy, buildings, vehicle, materials and field platforms')]
NEXT=[34,35,36,37,38,39]
out={}
def try_build(b,ents,voff):
    return build_one(b,ents,voff)
rest=[]
for b,code,dk,fam in FAMS:
    ents=EN.ENT[b]
    lo,hi=0,len(ents); best=None
    while lo<=hi:
        k=(lo+hi)//2; r=try_build(b,ents[:k],0)
        if r['total']<=100: best=(k,r); lo=k+1
        else: hi=k-1
    k,r=best; out[b]=try_build(b,ents[:k],0); out[b]['ids']=[(x['num'],x['v']['id']) for x in ents[:k]]; rest+=ents[k:]
part=1
while rest:
    ob=f'X{part}'; nd=NEXT.pop(0)
    gen.BUN[ob]=dict(code=f'PN-8E{part}',docket=f'JX-PPA-0{nd}',base=4000,companion='JX-PPA-030 and JX-PPA-031',
      title='Further chain versions and adopted picks — rack, path, signal and compute; energy, buildings, vehicle, materials and field platforms (companion to JX-PPA-030 and JX-PPA-031)',
      field=gen.BUN['A']['field'][:-1]+'; and '+gen.BUN['BC']['field'][0].lower+gen.BUN['BC']['field'][1:],keys=[],rows=[],refs=[])
    gen.CLAIMS[ob]=[]; gen.IMPL[ob]="Each entry of section 9 may be built from ordinary parts (C), with the filed materials, cooling and control (M), or with the best filed parts (P), as its tier states."
    gen.ABS[ob]="Further versions and adopted picks of the build chain, each logged from the words with its date and the test that chose it, each fitted to a named host feature, with C/M/P tiers kept as options."
    gen.VAR[ob]=[]
    lo,hi=1,len(rest); best=None
    while lo<=hi:
        m=(lo+hi)//2; r=try_build(ob,rest[:m],0)
        if r['total']<=100: best=(m,r); lo=m+1
        else: hi=m-1
    m,r=best; out[ob]=try_build(ob,rest[:m],0); out[ob]['ids']=[(x['num'],x['v']['id']) for x in rest[:m]]; rest=rest[m:]; part+=1
out['D']=try_build('D',[],0); out['D']['ids']=[]
json.dump({k:{x:y for x,y in v.items if x!='review'} for k,v in out.items},open('summary2.json','w'),indent=1,default=str)
json.dump({k:dict(code=gen.BUN[k]['code'],docket=gen.BUN[k]['docket'],title=gen.BUN[k]['title'],companion=gen.BUN[k].get('companion')) for k in out},open('bun2.json','w'),indent=1)
for k,v in out.items: print(k,v['code'],v['docket'],v['spec'],v['draw'],v['total'],v['nent'],v['vrange'])
