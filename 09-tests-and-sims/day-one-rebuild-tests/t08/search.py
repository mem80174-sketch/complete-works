import json, math, itertools
import core
from core import *
from console_model import *
V=json.load(open(HERE+'/raw/versions.json')); FL=json.load(open(HERE+'/raw/float.json')); PA=json.load(open(HERE+'/raw/partners.json'))
O={}
# Retail Tier C search over the knobs
rows=[]
cache={}
def cap(lay,H,fin,fill,wall):
    key=(lay,H,fin,fill)
    if key not in cache:
        kw={'Al':{},'Cu':dict(k=I['k_Cu']),'hp':dict(heatpipe=True)}[fin]
        ex=fill*1000/(H*30)
        best=None
        for g,t in itertools.product((0.8,1.0,1.2,1.6,2.0),(0.2,0.3,0.5,0.8)):
            r=run(lay,H=H,gap=g,t=t,extra_face=ex,**kw)
            if best is None or r['W']>best['W']: best=r
        cache[key]=best
    r=cache[key]
    side=V['wall_shed'][wall]['W_at_45C'] if wall else 0
    return r, r['W']+side
for lay,H,fin,fill,wall,psu in itertools.product(('A','D','F','G','H_big_in'),(59.74,69.74),('Al','Cu','hp'),(0,130.25),(None,'aluminum'),('in','out','dual')):
    if psu=='in' and fill: continue
    r,W=cap(lay,H,fin,fill,wall)
    s=system(W,r['fanW'],psu_inside=(psu=='in'))
    cab=0 if psu=='in' else (2*2.0*1.72e-8/1.31e-6)*((W/48)**2)/(2 if psu=='dual' else 1)
    mass=r['fin_kg']+r['fan_kg']+(0.86 if wall else 0)+(0.8 if psu=='in' else 0)
    rows.append(dict(layout=lay,H=H,fin=fin,fill=fill,wall=wall,psu=psu,W=W,fps=s['gpu']['raster'],rt=s['gpu']['rt'],wallW=s['wall_W']+cab,mass=mass))
rows.sort(key=lambda x:(-x['W'],x['wallW']))
O['assistant_layout_H']=max([x for x in rows if x['layout']=='H_big_in'],key=lambda x:x['W'])
rows=[x for x in rows if x['layout']!='H_big_in']
O['n_searched']=len(rows); O['top']=rows[:10]
O['best_light']=max([x for x in rows if x['mass']<1.5],key=lambda x:x['W'])
O['best_filed_layout']=max([x for x in rows if x['layout']=='G'],key=lambda x:x['W'])
# baseline with same wall shed
bx=V['optimized']['box_hp']; sb=system(bx['W']+V['wall_shed']['aluminum']['W_at_45C'],bx['fanW'])
O['box_with_wall']=dict(W=sb['Pcap'],fps=sb['gpu']['raster'],rt=sb['gpu']['rt'])

cons={}
for Rd in (0.06,0.09,0.12):
    h=opt_fins(heatpipe=True,Rdie=Rd); bx=V['optimized']['box_hp']
    bw=70/(bx['R']-0.06+Rd)
    cons[str(Rd)]=dict(hex_W=h['W'],box_W=bw,hex=system(h['W'],h['fanW'])['gpu'],box=system(bw,bx['fanW'])['gpu'])
O['conservative']=cons
# Floating tiers
skin=V['shells']['diamond_flagship']['skin']
tiers={'C1':(3.0,17.5,'still_air','slag',3.2),'C2':(3.0,17.5,'N2','slag',17.5),'C3':(3.0,17.5,'pcm_al','thin',14),
       'M1':(4.0,24,'liquid1','sic',31.5),'M2':(4.0,24,'the owner','sic',17.5),'M3':(4.0,24,'two_phase','sic',28),
       'P1':(5.25,30,'immersion','sic',31.5),'P2':(5.25,30,'N2','sic',17.5),'P3':(5.25,30,'two_phase','sic',31.5)}
hmap={'still_air':5,'N2':30,'the owner':80,'liquid1':800,'two_phase':3000,'immersion':500,'pcm_al':None}
shellk={'slag':20,'sic':100,'thin':200}
shellrho={'slag':2800,'sic':3000,'thin':2700}
TT={}
for k,(m,g,sub,sh,link) in tiers.items:
    UA_out=skin*8
    # sealed interior path: heat from a 0.04 m2 spreader to the shell, then shell to room
    if sub=='pcm_al':
        sealed=UA_out*20; pcm_s=0.15*200e3/250
    else:
        Ui=hmap[sub]*0.04; sealed=20/(1/Ui+1/UA_out); pcm_s=None
    w=FL['wpt']['%d_0.9'%min((15,20,25,30,35),key=lambda x:abs(x-g))]['dc']
    lp=FL['loop']['%s_%s_0.5'%({'C':3.0,'M':4.0,'P':5.25}[k[0]],{'C':17.5,'M':24,'P':30}[k[0]])]
    hover=2*lp['copper_W']+5.1
    load=250
    loss=load/w-load
    TT[k]=dict(mass=m,gap=g,substance=sub,sealed_W_at_20K=sealed,pcm_s=pcm_s,hover_W=hover,wpt_loss_W=loss,link_gbps=link,
               shell_kg=skin*(0.0005 if sh=='thin' else 0.002)*shellrho[sh],extra_W=hover+loss+3)
O['tiers']=TT
# combined latest: best retail hex body floating
bb=O['top'][0]; b,_=cap(bb['layout'],bb['H'],bb['fin'],bb['fill'],bb['wall'])
m0=V['mass']['flagship_hp']['total']-V['mass']['flagship_hp']['fins']-V['mass']['flagship_hp']['fans']+bb['mass']
def mag(m,g):
    k=2*math.pi/0.2; Bm=0.45*math.exp(-k*g/1000)
    L=0.5*Bm*Bm/(2*4e-7*math.pi)*0.036
    B0=0.45*math.sqrt(m*9.81/L); x=B0/(1.3*math.sqrt(2)*0.9)
    return 0.036*(-math.log(1-x)/k)*7500
comb={}
load=bb['W']
for g in (15,25,35):
    mg=0.8
    for _ in range(20): mg=mag(m0+mg+0.2,g)
    m=m0+mg+0.2
    w=FL['wpt']['%d_0.9'%g]['dc']; w95=FL['wpt']['%d_0.95'%g]['dc']
    recv=load*(1/w-1)*0.5   # half of link loss lands in the console
    s=system(load,b['fanW'],extra_inside=recv)
    under=V['foot']['%d_False'%g]['W_per_K']*20
    hover=2*FL['loop']['6.0_35_0.5']['copper_W']+5.1
    comb[str(g)]=dict(mass=m,magnet_kg=mg,recv_heat_W=recv,fps=s['gpu']['raster'],rt=s['gpu']['rt'],under_W=under,
                      wall_W=(load/w+hover+4)/I['PSU_eff'],wall95_W=(load/w95+hover+4)/I['PSU_eff'],hover_W=hover)
stand=system(load,b['fanW'])
comb['stand']=dict(mass=m0,fps=stand['gpu']['raster'],rt=stand['gpu']['rt'],wall_W=bb['wallW'],under_W=V['foot']['6_False']['W_per_K']*20)
O['combined']=comb
json.dump(O,open(HERE+'/raw/search.json','w'),indent=1)
for k,v in O.items: print(k,json.dumps(v)[:1500])
