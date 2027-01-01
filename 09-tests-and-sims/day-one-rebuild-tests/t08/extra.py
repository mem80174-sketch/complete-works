import json, math, itertools
from core import *
from console_model import *
J=lambda n: json.load(open(HERE+'/raw/'+n+'.json'))
V,FL,PA,S=J('versions'),J('float'),J('partners'),J('search')
O={}
# every body version with the same fin optimization and heat pipes
bod={}
for nm,lay,H,chin in (('flat_hex_120','A',40,1),('cupola_145','A',54.74,1),('cupola_150','A',59.74,1),('rev5_drawer','G',56.74,1),
                      ('compact_290','G',69.74,290/318.7),('compact_300','G',69.74,300/318.7)):
    best=None
    for g,t in itertools.product((0.8,1.0,1.2,1.6,2.0),(0.2,0.3,0.5)):
        sk=ring(H,gap=g,t=t,heatpipe=True); i,e=layout(lay,chin=0.140*0.044*chin)
        r=Net(i,e,sk).at_noise(30); W=capacity(sk,r['Q'])[0]
        if best is None or W>best[0]: best=(W,r['W'])
    s=system(best[0],best[1])
    bod[nm]=dict(W=best[0],gpu=s['gpu']['gpu'],fps=s['gpu']['raster'],rt=s['gpu']['rt'])
O['bodies_hp']=bod
# break-even die resistance for 60 fps ray tracing
b=V['optimized']['flagship_hp']
def rt(Rd):
    g=system(70/(b['R']-0.06+Rd),b['fanW'])['gpu']; return g['rt'] if g else 0
O['Rdie_for_60fps_RT']=bisect(lambda x:rt(x)-60,0.03,0.15)
# baseline with a larger cooler: twice the fin volume
def bigbox(mult):
    best=0
    for nf in (2,3):
      for g,t in itertools.product((1.0,1.2,1.6,2.0,2.5),(0.2,0.3,0.5)):
        vol=math.pi*(75**2-45**2)*69.74*mult
        sk=Sink(120,120,vol/(120*120),gap=g,t=t,heatpipe=True)
        f=[(fan(120),1.0,fan(120)['A'])]*nf
        r=Net(f,list(f),sk).at_noise(30); best=max(best,capacity(sk,r['Q'])[0])
    return best
O['box_bigger_cooler']={str(m):bigbox(m) for m in (1.5,2.0)}
# floating partners applied to the floating body
c=S['combined']['25']; load=S['top'][0]['W']
fp={}
for k,v in PA['top_tier_compute'].items():
    if 'rel_compute' in v: fp[k]=v['rel_compute']
O['float_top_tier']=fp
O['float_liquid']={k:(v['W'] if isinstance(v,dict) else v)-c['recv_heat_W'] for k,v in PA['013'].items()}
O['float_mass_saving']={k:PA['122_equal_stiffness']['PC_ABS']-v for k,v in PA['122_equal_stiffness'].items()}
O['float_control']={'feedback_W':2*FL['loop']['4.0_24_0.5']['copper_W'],'feedforward_W':2*FL['loop_ff']['copper_W']}
# sealed passive reading at 150 W
skin=V['shells']['diamond_flagship']['skin']
O['passive_shell_rise_K']={str(w):w/(skin*8) for w in (50,150,250,350)}
# magnet cost at about $60/kg NdFeB, assumed
O['magnet_cost_usd']={g:2*S['combined'][g]['magnet_kg']*60 for g in ('15','25','35')}
O['rev6_fins_5mm_pitch']=run('G',gap=3.5,t=1.5)['W']
# GPU floor of 0.8 of board power, as in the Dec 14 check
def pick08(P):
    best=None
    for n,bd,tf,ra,rt_,pr in I['GPUs']:
        if P<0.8*bd: continue
        c=min(1.0,(P/bd)**(1/3))
        if best is None or ra*c>best['fps']: best=dict(gpu=n,fps=ra*c,rt=rt_*c)
    return best
O['floor_0p8']={str(Rd):pick08((70/(b['R']-0.06+Rd)-b['fanW'])*I['VRM_eff']-I['nonGPU_W']) for Rd in (0.06,0.09,0.12)}
json.dump(O,open(HERE+'/raw/extra.json','w'),indent=1)
print(json.dumps(O,indent=0))
