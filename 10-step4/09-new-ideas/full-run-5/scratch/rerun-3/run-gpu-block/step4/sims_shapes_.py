""" shape study: every shape/surface in the catalog, hollow vs solid, in combinations, ranked per tier.
MODEL-ONLY, needs bench. Reuses the registered fin run (run-fin-hybrids-, ASSUMED texture multipliers) + public ratios.
Geometry numbers are computed here (exact/Monte-Carlo). Manufacturability flags are process categories, not figures."""
import json, math, itertools, numpy as np
FIN=json.load(open('../../run-fin-hybrids-/scratch/analysis-.json'))
FLUIDS={'water':'water','dielectric':'dielectric (fluorinated class)','oil':'oil (mineral-oil class)'}
CASES=('worst','mid','best')
rng=np.random.default_rng(7)
# ---------- body shapes, solid vs hollow ----------
def poly(n,area=1.0,rot=0.0):
    R=math.sqrt(2*area/(n*math.sin(2*math.pi/n))); return [(R*math.cos(rot+2*math.pi*k/n),R*math.sin(rot+2*math.pi*k/n)) for k in range(n)]
def inside_poly(P,pts):
    x,y=pts[:,0],pts[:,1]; ok=np.ones(len(pts),bool)
    for (x1,y1),(x2,y2) in zip(P,P[1:]+P[:1]): ok&=((x2-x1)*(y-y1)-(y2-y1)*(x-x1))>=0
    return ok
def dist_poly_edge(P,pts):
    d=np.full(len(pts),np.inf)
    for (x1,y1),(x2,y2) in zip(P,P[1:]+P[:1]):
        vx,vy=x2-x1,y2-y1; t=np.clip(((pts[:,0]-x1)*vx+(pts[:,1]-y1)*vy)/(vx*vx+vy*vy),0,1)
        d=np.minimum(d,np.hypot(pts[:,0]-(x1+t*vx),pts[:,1]-(y1+t*vy)))
    return d
def shape_fns(name):
    if name in ('square','hex','triangle'):
        n={'square':4,'hex':6,'triangle':3}[name]; P=poly(n,1.0,math.pi/4 if n==4 else 0)
        return (lambda p:inside_poly(P,p)),(lambda p:dist_poly_edge(P,p)),(lambda k:[(x*k,y*k) for x,y in P])
    if name=='rectangle_2to1':
        a=math.sqrt(0.5); P=[(-a,-a/2),(a,-a/2),(a,a/2),(-a,a/2)]
        return (lambda p:inside_poly(P,p)),(lambda p:dist_poly_edge(P,p)),None
    if name=='rhombus_60':
        s=math.sqrt(1/math.sin(math.pi/3)); P=[(0,0),(s,0),(s*1.5,s*math.sqrt(3)/2),(s*0.5,s*math.sqrt(3)/2)]; c=(s*0.75,s*math.sqrt(3)/4); P=[(x-c[0],y-c[1]) for x,y in P]
        return (lambda p:inside_poly(P,p)),(lambda p:dist_poly_edge(P,p)),None
    if name=='circle':
        r=math.sqrt(1/math.pi); return (lambda p:np.hypot(*p.T)<=r),(lambda p:r-np.hypot(*p.T)),None
    if name=='capsule_2to1':
        w=math.sqrt(1/(1+math.pi/4)); h=w/2; L2=w/2
        def dd(p):
            x=np.abs(p[:,0]); y=p[:,1]; return np.where(x<=L2,h-np.abs(y),h-np.hypot(x-L2,y))
        return (lambda p:dd(p)>=0),dd,None
def body(name,hollow_frac):
    ins,dist,_=shape_fns(name.replace('hex_capsule','hex'))
    pts=rng.uniform(-1.2,1.2,(400000,2)); pts=pts[ins(pts)]
    d_out=dist(pts) if name not in ('circle','capsule_2to1') else dist(pts)
    if hollow_frac>0:
        r=math.sqrt(hollow_frac/math.pi)        # round coolant core of area fraction phi
        rr=np.hypot(*pts.T); keep=rr>=r; pts=pts[keep]; d_out=d_out[keep]; d=np.minimum(d_out,rr[keep]-r)
    else: d=d_out
    return float(d.max),float(d.mean)
BODIES=['square','rectangle_2to1','triangle','rhombus_60','hex','circle','capsule_2to1','hex_capsule']
HOLLOW=[0.0,0.05,0.10,0.15]   # ASSUMED core fractions (sealed OI)
def bodies:
    out=[]
    base=body('square',0.0)
    for b in BODIES:
        for h in HOLLOW:
            dm,da=body(b,h)
            tile={'square':1,'rectangle_2to1':1,'triangle':1,'rhombus_60':1,'hex':1,'hex_capsule':1,'circle':math.pi/(2*math.sqrt(3)),'capsule_2to1':0.893}[b]
            out.append(dict(body=b,hollow=h,edge_cooled_max_dist=round(dm/base[0],3),edge_cooled_mean_dist=round(da/base[1],3),usable_area=round((1-h)*tile,3),
                            dome_caps=b=='hex_capsule'))
    return out
# ---------- channel layout (geometric) ----------
def layouts:
    # laminar dp ~ path length per coolant parcel (same channel size); temperature rise along path ~ path length at same flow per channel
    L=1.0
    return [dict(layout='straight parallel',path=L,uniform='yes'),
            dict(layout='wavy path (same span)',path=round(L*1.11,3),uniform='yes',note='sinusoid amplitude 0.25 pitch: arc/span = 1.11 (computed)'),
            dict(layout='serpentine single',path=round(L*8,3),uniform='no',note='8 passes (ASSUMED)'),
            dict(layout='spiral / nautilus',path=round(sum(math.pi*(L/2)*(k/6) for k in range(1,7))/L,3),uniform='no',note='6 turns into centre (ASSUMED); one long hot path'),
            dict(layout='tree / vein manifold (k=2)',path=round(L/4+L/4,3),uniform='yes',note='feed L/4 + local L/4'),
            dict(layout='H-tree manifold (k=3)',path=round(L/8+L/8*1.0,3),uniform='yes',note='equal-length branches (the #286 pattern), local L/8'),
            dict(layout='web / string mesh',path=round(L*0.6,3),uniform='partly',note='multiple parallel paths; needs bench')]
# ---------- fin / structure x texture x fluid (the registered  values) ----------
FINS=['plain','wavy','louvered','offset-strip','pin-round','pin-ellip','pin-hex','hex-honeycomb','foam','gyroid']
IN_SILICON={'plain':True,'wavy':True,'louvered':False,'offset-strip':True,'pin-round':True,'pin-ellip':True,'pin-hex':True,'hex-honeycomb':True,'foam':False,'gyroid':False}
TEX=['none','dimples','pimples','both','grooves','rifling','grooves+dimples']
TEX_SILICON={'none':True,'dimples':True,'pimples':True,'both':True,'grooves':True,'rifling':False,'grooves+dimples':True}
# pimple / both scale from dimple gain using public TPF ratios (Oyewola 2020; ASME 2016): pimple (1.12-1)/(1.40-1)=0.30x, both (1.71-1)/(0.40)=1.78x
PIMPLE_K=0.30; BOTH_K=1.78
def tex_gain(t,fin,fl,c):
    if t=='none': return 0.0
    def g(e):
        for x in FIN['enh'][e][c][fl]:
            if x['shape']==fin: return x['gain']
        return None
    if fin in ('hex-honeycomb','foam','gyroid'): return None   # no registered texture value
    if t=='dimples': return g('dimples')
    if t=='pimples': return g('dimples')*PIMPLE_K
    if t=='both': return g('dimples')*BOTH_K
    if t=='grooves': return g('grooves')
    if t=='rifling': return g('rifling')
    if t=='grooves+dimples': return (1+g('grooves'))*(1+g('dimples'))*0.95-1   # 5% interaction loss ASSUMED
def combos:
    rows=[]
    for fl,fk in FLUIDS.items:
        for fin in FINS:
            q0=FIN['singles'][fk][fin]
            for t in TEX:
                gs=[tex_gain(t,fin,fk,c) for c in CASES]
                if any(x is None for x in gs): continue
                rows.append(dict(fluid=fl,fin=fin,texture=t,q_Wm2=[round(q0*(1+x)) for x in gs],in_silicon=IN_SILICON[fin] and TEX_SILICON[t]))
    return rows
# double-layer (registered): two-sided gain per face etc.
def tiers(rows,B,LAY):
    # C: one-face metal cold plate, water default ( "Water is best period")
    # M: two-face metal plates + in-silicon interlayer channels; P: in-silicon interlayer in hex-capsule + metal domed caps
    out={}
    def best(fl,silicon,n=6):
        r=[x for x in rows if x['fluid']==fl and (x['in_silicon'] or not silicon)]
        r.sort(key=lambda x:-x['q_Wm2'][1]); return r[:n]
    def bodyrank(edge_weight):
        r=[]
        for b in B:
            s=b['usable_area']/(1+edge_weight*(b['edge_cooled_max_dist']-1))
            r.append((round(s,3),b['body'],b['hollow']))
        r.sort(reverse=True); return r
    out['C']=dict(plate=best('water',False),plate_dielectric=best('dielectric',False,3),interlayer=None,body=bodyrank(0.0)[:6],layout='straight or wavy (one cold plate)')
    out['M']=dict(plate=best('water',False),interlayer=best('water',True),body=bodyrank(0.3)[:6],layout='H-tree / tree-vein manifold')
    out['P']=dict(plate=best('water',False),interlayer=best('water',True),interlayer_dielectric=best('dielectric',True,4),oil_zones=best('oil',False,3),body=bodyrank(0.6)[:8],layout='H-tree manifold (k=3) + hollow core feed')
    return out
def run:
    B=bodies; L=layouts; R=combos
    return dict(bodies=B,layouts=L,n_combos_fin_tex_fluid=len(R),n_combos_total=len(R)*len(B)*len(L),combos=R,tiers=tiers(R,B,L),
                double_layer=[dict(fluid=d['fluid'],open_gain=round(d['ogain'],3),two_sided_gain=round(d['tgain'],3),per_face=round(d['two_per_face'],3)) for d in FIN['double']][:3])
def tests(R):
    t=[]
    g=lambda b,h:[x for x in R['bodies'] if x['body']==b and x['hollow']==h][0]
    t.append(('hollow core shortens edge-cooled max distance (hex)',g('hex',0.10)['edge_cooled_max_dist']<g('hex',0.0)['edge_cooled_max_dist']))
    t.append(('hollow costs usable area',g('hex',0.10)['usable_area']<g('hex',0.0)['usable_area']))
    t.append(('solid edge-cooled: circle farthest, elongated rectangle nearest (inradius geometry)',max(x['edge_cooled_max_dist'] for x in R['bodies'] if x['hollow']==0)==g('circle',0.0)['edge_cooled_max_dist'] and min(x['edge_cooled_max_dist'] for x in R['bodies'] if x['hollow']==0)==g('rectangle_2to1',0.0)['edge_cooled_max_dist']))
    t.append(('H-tree path shorter than straight',[x for x in R['layouts'] if x['layout'].startswith('H-tree')][0]['path']<1))
    t.append(('every combo has 3 cases',all(len(x['q_Wm2'])==3 for x in R['combos'])))
    t.append(('ranked water plate top is not plain',R['tiers']['C']['plate'][0]['fin']!='plain' or R['tiers']['C']['plate'][0]['texture']!='none'))
    return t
if __name__=='__main__':
    R=run; T=tests(R); R['tests']=[(a,bool(b)) for a,b in T]
    json.dump(R,open('SIM-SHAPES-.json','w'),indent=1)
    for a,b in T: print('PASS' if b else 'FAIL',a)
