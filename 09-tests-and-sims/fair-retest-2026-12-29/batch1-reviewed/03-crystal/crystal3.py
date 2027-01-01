# Supplementary: let the known baseline choose any channel width and wall thickness, including wide microgaps.
# Also scale memory cooling to the memory footprint.
import json, math, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
src=open('crystal2.py').read(); exec(src[:src.index('out={}')])
def bestany(q,pump,hgt,nseg):
    bv=None
    for w in (25e-6,40e-6,50e-6,75e-6,100e-6,150e-6,200e-6,400e-6,1000e-6,3000e-6):
        for wall in (25e-6,50e-6,100e-6):
            lo,hi=1e-9,1e-3
            for _ in range(50):
                mid=math.sqrt(lo*hi)
                if layer(q,mid,hgt,w,wall,nseg)['pump']>pump: hi=mid
                else: lo=mid
            r=layer(q,lo,hgt,w,wall,nseg)
            if r['Re']>2300: continue
            if bv is None or r['dT']<bv['dT']: bv=dict(dT=r['dT'],w_um=w*1e6,wall_um=wall*1e6)
    return bv
q=0.8e6; out={}
for hgt in (50e-6,100e-6):
  for pump in (0.5,2.0,5.0):
    for ns in (4,10):
        b=bestany(q,pump,hgt,ns); s=best(q,pump,hgt,'slot',ns)
        out[f'h{round(hgt*1e6)}_{pump}W_{ns}seg']=dict(known_any=b,slot=s['dT'],slot_over_known=s['dT']/b['dT'])
# memory on its own footprint: scale pump with area
qm=248/6/121e-6; bond=1.2e-6
ms=sum(qm/12*bond*i for i in range(1,13))
mem={}
for pp in (0.5,2.0,5.0):
    a=bestany(qm,pp,50e-6,4)['dT']+ms
    t=best(0.8e6+qm,pp,50e-6,'chan',4); Rc=(t['dT']-t['rise'])/(0.8e6+qm)
    mem[str(pp)]=dict(beside=a,shared_tunnel=qm*Rc+t['rise']+ms)
# texture: gain needed for slot to beat the free baseline by 10 percent
tex={}
for hgt in (50e-6,100e-6):
    tgt=0.9*bestany(q,2.0,hgt,4)['dT']
    for fg in (1.0,1.3):
        g=None
        for ng in np.arange(1.0,30.01,0.05):
            b=best(q,2.0,hgt,'slot',4,ng,fg)
            if b and b['dT']<=tgt: g=round(float(ng),2); break
        tex[f'h{round(hgt*1e6)}_friction{fg}']=g
json.dump(dict(interlayer=out,memory=mem,texture_needed=tex),open('crystal3.json','w'),indent=1)
for k,v in out.items(): print(k,round(v['known_any']['dT'],1),v['known_any']['w_um'],v['known_any']['wall_um'],round(v['slot'],1),round(v['slot_over_known'],2))
print(mem); print(tex)
