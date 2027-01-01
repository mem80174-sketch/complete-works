import math, json
src=open('s4b_superunit_.py').read.split('# ---------- spaces')[0]; exec(src)
U=0.04445; PANEL=0.4826; RW=0.6
RUNS={'worst':dict(s=0.5,ch=0.30,acc=0.45,depth=0.8,aisle=1.15,end=3.0,cap=2),
      'mid':dict(s=0.25,ch=0.20,acc=0.20,depth=0.9,aisle=1.0,end=2.0,cap=6),
      'best':dict(s=0.1,ch=0.10,acc=0.0,depth=1.0,aisle=0.9,end=1.0,cap=20)}
def capfill(Lr): r=1.0; V=math.pi*r*r*Lr+4/3*math.pi*r**3; return V/(2*S3*r*r*(Lr+2*r))
def best_fill(reg,s):
    f={sh:frac(sh,s,reg)[0] for sh in ('square','hex')}
    if reg[0]=='circle': f['ring']=sector_fill_circle(reg[1],s)
    k=max(f,key=f.get); return k,f[k]
def racks_in_section(reg,depth_rack,aisle):
    """max total rack-U per 0.6 m slice in a cross-section with a flat floor; brute force"""
    kind,d=reg
    if kind=='rect': W,H=d; ins=in_rect(W,H); x0,y0,x1,y1=0,0,W,H
    elif kind=='circle': ins=in_circle(d); x0,y0,x1,y1=-d,-d,d,d
    else: ins=in_hexenc(d); x0,y0,x1,y1=-d,-d*S3/2,d,d*S3/2
    best=(0,0,0)
    for k in (1,2,3,4,5,6,7,8):
        wtot=k*depth_rack+(k-1+ (1 if aisle>0 else 0))*aisle if k>0 else 0
        # rows arranged back-to-back pairs not modelled: each row needs one aisle (front), simple
        wtot=k*depth_rack+k*aisle
        if wtot>(x1-x0)+1e-9: break
        for fy in [y0+i*(y1-y0)/200 for i in range(200)]:
            for xs in [x0+j*((x1-x0)-wtot)/40 for j in range(41)]:
                for u in range(42,0,-1):
                    h=u*U+0.13  # frame/plinth allowance (labeled assumption)
                    ok=all(ins(xs+i*(depth_rack+aisle)+dx,fy+dy,0) for i in range(k) for dx in (0,depth_rack) for dy in (0,h))
                    if ok:
                        if k*u>best[0]: best=(k*u,k,u)
                        break
    return best
CASES={
 '20ft standard container (5.90 x 2.35 x 2.39 m internal, public approx.)':('box',(5.90,2.35,2.39)),
 '40ft high-cube container (12.03 x 2.35 x 2.69 m, reference)':('box',(12.03,2.35,2.69)),
 'the hexagonal case (circumradius 1.2 m, hypothetical; per metre of length)':('sec',('hex',1.2)),
 'the round / best-fit case (R 1.2 m, hypothetical; per metre)':('sec',('circle',1.2)),
 'open room (10 m wide x 3 m tall, hypothetical; per metre of length)':('sec',('rect',(10.0,3.0))),
 'wall unit (0.6 m deep x 2.7 m tall slab, hypothetical; per metre of wall)':('wall',('rect',(0.6,2.7))),
 'flood / gel-packing setup in a 40ft HC (capsules; per the #146/#154)':('flood',(12.03,2.35,2.69)),
 'one standard 42U rack cabinet space (0.6 x 1.2 x 2.0 m)':('cab',(0.6,1.2,2.0)),
}
out={}
for name,(kind,dims) in CASES.items:
    res={}
    for run,p in RUNS.items:
        perrack=PANEL*42*U*p['depth']
        if kind in('box','flood'):
            L,W,H=dims; n=int((L-p['end'])//RW); rows=int(W//(1.2+p['aisle']))
            racks=n*rows; Vr=racks*perrack; Vbox=L*W*H
            if kind=='box':
                sh,f=best_fill(('rect',(W,H)),p['s']); Vh=(L-p['end'])*W*H*f*(1-p['ch'])*(1-p['acc'])
            else:
                sh='capsules L=%dr'%p['cap']; f=capfill(p['cap']); Vh=(L-p['end'])*W*H*f*(1-p['acc'])
            unit='per container'
        elif kind=='sec':
            tot,k,u=racks_in_section(dims,1.2,p['aisle'])
            Vr=tot*U*PANEL*p['depth']/RW; racks=round(k/RW,2); area=(1.5*S3*dims[1]**2 if dims[0]=='hex' else math.pi*dims[1]**2 if dims[0]=='circle' else dims[1][0]*dims[1][1])
            sh,f=best_fill(dims,p['s']); Vh=area*f*(1-p['ch'])*(1-p['acc']); Vbox=area; unit='per metre (racks: %d row(s) of %dU)'%(k,u)
        elif kind=='wall':
            dep={'worst':0.45,'mid':0.5,'best':0.55}[run]; racks=round(1/RW,2); perrack=PANEL*42*U*dep; Vr=racks*perrack
            sh,f=best_fill(dims,p['s']); Vh=0.6*2.7*f*(1-p['ch'])*(1-p['acc']); Vbox=0.6*2.7; unit='per metre (600 mm-deep wall cabinets, 42U)'
        else:
            racks=1; Vr=perrack; W,D,H=dims; sh,f=best_fill(('rect',(W,D)),p['s']); Vh=W*D*H*f*(1-p['ch'])*(1-p['acc']); Vbox=W*D*H; unit='per cabinet space'
        res[run]=dict(normal_racks=racks,normal_gear_m3=round(Vr,2),his_m3=round(Vh,2),his_shape=sh,his_fill=round(f,3),
            his_rack_equiv=round(Vh/perrack,1) if perrack else None,ratio=round(Vh/Vr,2) if Vr>0 else 'normal racks do not fit',unit=unit)
    out[name]=res
json.dump({'as_of':'','basis':'sized from the shapes via public math; same worst/mid/best fractions as SUPERUNIT- (labeled assumptions); public dims: ISO 668 approx. container internals, EIA-310 19-inch 42U, common 600 mm-deep wall cabinets','OPEN':['real case sizes','thermal/power limits','service access','immersion-tank rack formats','other enclosures on record not sized'],'results':out},open('COUNTS--2026-11-24.json','w'),indent=1)
for n,r in out.items:
    print(n)
    for k,v in r.items: print('  ',k,v)
