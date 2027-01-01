import json, math, itertools
import core
from core import *
from console_model import *
O={}
def save(): json.dump(O,open(HERE+'/raw/versions.json','w'),indent=1)

# shells
sh={}
for nm,kw in [('flat_hex_prism',dict(H=120,kind='prism')),('cupola_150',dict(kind='cupola')),('cupola_145',dict(H=145,kind='cupola')),
              ('diamond_flagship',{}),('diamond_76mm_waist',dict(waist=76.2)),('diamond_sleek',dict(H=140)),
              ('diamond_compact_290',dict(f2f=290,top=191.2*290/318.7)),('diamond_compact_300',dict(f2f=300,top=191.2*300/318.7)),
              ('inverted_hex',dict(kind='inverted')),('box_same_volume',dict(kind='box'))]:
    sh[nm]=geom(**kw)
O['shells']=sh
# chimney buoyancy and shell loss
Q=0.025; A=hexA(318.7)/1e6; v=Q/A
O['shell_physics']=dict(chimney_Pa_13K=RHO*9.81*0.15*13/298, shell_dynamic_Pa=0.5*RHO*v*v)

# versions of the body
V={}
V['flat_hex_120']=run('A',H=40)
V['cupola_145']=run('A',H=54.74); V['cupola_150']=run('A',H=59.74)
V['rev5_drawer']=run('G',H=56.74)
V['flagship']=run('G',H=69.74); V['sleek']=run('G',H=59.74)
# compact: smaller footprint trims intake area proportionally
for f in (290,300):
    i,e=layout('G',chin=0.140*0.044*(f/318.7)); sk=ring(69.74)
    r=Net(i,e,sk).at_noise(30); V['compact_%d'%f]=dict(W=capacity(sk,r['Q'])[0],CFM=r['Q']*CFM,fanW=r['W'])
O['bodies']=V
O['layouts']={l:run(l) for l in ['A','C','D','E','F','G','G_passive_in','H_big_in']}
O['fan_timing']={str(x):run('G',ratio=x) for x in (0.5,0.6,0.8,1.0,1.2,1.5,2.0)}
# positive top flow: what if top fan is slowed
sk=ring(); i,e=layout('G')
O['top_flow']={}
for m in (0.0,0.3,0.5,0.7,1.0):
    e2=e[:-1]+[(e[-1][0],m,e[-1][2])]
    r=Net(i,e2,sk).solve(0.8,0.8); O['top_flow'][str(m)]=dict(top_CFM=r['qe'][-1]*CFM,W=capacity(sk,r['Q'])[0])
save()

# optimized and baseline
opt={}
opt['flagship_Al']=opt_fins(); opt['flagship_Cu']=opt_fins(k=I['k_Cu']); opt['flagship_hp']=opt_fins(heatpipe=True)
opt['sleek_hp']=opt_fins(H=59.74,heatpipe=True); opt['sleek_Al']=opt_fins(H=59.74)
opt['box_hp']=box_baseline(10.68); opt['box_Al']=box_baseline(10.68,heatpipe=False)
O['optimized']=opt
# sensitivity
sens={}
for Rd in (0.04,0.06,0.09,0.12):
    sens['Rdie_%s'%Rd]=dict(hex=opt_fins(heatpipe=True,Rdie=Rd)['W'])
for db in (0,6,10):
    core.INSTALL_DBA=db
    sens['install_%d'%db]=dict(hex=opt_fins(heatpipe=True)['W'],box=box_baseline(10.68)['W'])
core.INSTALL_DBA=6.0
for by in (0.0,0.2,0.4):
    core.BYPASS=by
    sens['bypass_%s'%by]=dict(hex=opt_fins(heatpipe=True)['W'],box=box_baseline(10.68)['W'])
core.BYPASS=0.2
for K in (1.0,2.5):
    sens['K_%s'%K]=dict(hex=opt_fins(heatpipe=True,net=dict(K=K))['W'])
O['sensitivity']=sens
save()

# dust
d={}
for f in (2,4,8,16,32):
    d[str(f)]=run('G',net=dict(filt=f))['W']
O['dust']=d

# foot spreader: 3 mm aluminum base plate fed from the center, underside gap
def foot(gap_mm, forced=False, k=200, t=3.0, Rb=0.16, dT=20.0):
    g=gap_mm/1000; A=math.pi*Rb**2
    if forced: v=1.0
    else:
        dp=RHO*9.81*g*dT/298; v=min(dp*g*g/(12*MU*Rb), math.sqrt(2*dp/RHO))
    Dh=2*g; Re=RHO*v*Dh/MU; Gz=Dh/Rb*Re*PR
    h=(4.86+0.03*Gz/(1+0.016*Gz**(2/3)))*KA/Dh
    h=max(h, 0.27*(9.81/298*dT*(Rb/2)**3/(1.6e-5*2.2e-5))**0.25*KA/(Rb/2)) if gap_mm>=25 else h
    C=RHO*CP*v*g*math.pi*Rb
    m=math.sqrt(h/(k*t/1000)); x=m*Rb; eta=math.tanh(x)/x
    UA=h*A*eta; eps=1-math.exp(-UA/C)
    return dict(v=v,h=h,W_per_K=C*eps,eta=eta)
O['foot']={('%d_%s'%(g,f)):foot(g,f) for g in (3,6,12,15,25,35) for f in (False,True)}

# wall shed
skin=sh['diamond_flagship']['skin']
O['wall_shed']={}
for nm,k in (('polymer',0.2),('aluminum',200),('copper',390),('ceramic_20',20),('ceramic_100',100)):
    mm=math.sqrt(8/(k*0.002)); x=mm*0.15; eta=math.tanh(x)/x
    O['wall_shed'][nm]=dict(eta=eta,W_at_45C=skin*8*20*eta)
save()

# power supply versions
base=opt['flagship_hp']; P=base['W']; fw=base['fanW']
pw={}
pw['inside_psu']=system(P,fw,psu_inside=True)
pw['outside_dc']=system(P,fw)
# cooling fill: extend fin ring by the reachable block volume
for cm3 in (59.5,130.25,332.75):
    extra=cm3*1000/(69.74*30)
    r=run('G',gap=base['gap'],t=base['t'],heatpipe=True,extra_face=extra)
    pw['cool_fill_%s'%cm3]=system(r['W'],r['fanW'])
pw['storage_fill_2XL']=system(P,fw,extra_inside=16)
pw['storage_fill_9M2']=system(P,fw,extra_inside=9*5)
pw['mix_fill']=system(run('G',gap=base['gap'],t=base['t'],heatpipe=True,extra_face=65*1000/(69.74*30))['W'],fw,extra_inside=8)
# cable loss
def cable(Pw,V=48,L=2.0,awg_mm2=1.31,n=1):
    R=2*L*1.72e-8/(awg_mm2*1e-6); Icur=Pw/V/n; return n*Icur**2*R
pw['cable']={str(v):cable(P,v) for v in (12,24,48,60)}
pw['dual_inlet']=cable(P,48,n=2)
pw['psu_eff_sweep']={str(e):dict(inside=system(P,fw,True,psu=e)['gpu'],outside=system(P,fw,psu=e)['gpu']) for e in (0.88,0.92,0.95)}
O['power']=pw

# graphics per version
G={}
for nm,r in [('flagship_Al',opt['flagship_Al']),('flagship_hp',opt['flagship_hp']),('sleek_hp',opt['sleek_hp']),('box_hp',opt['box_hp']),('as_filed_default',V['flagship'])]:
    s=system(r['W'],r['fanW']); s['gpu_linear']=gpu_pick(r['W']*0.9-I['nonGPU_W'],1.0); s['gpu_sq']=gpu_pick(r['W']*0.9-I['nonGPU_W'],2.0)
    P_g=(r['W']-r['fanW'])*I['VRM_eff']-I['nonGPU_W']
    s['fixed']={n:dict(raster=ra*min(1,(P_g/b)**(1/3)),rt=rt*min(1,(P_g/b)**(1/3)),W=min(P_g,b)) for n,b,tf,ra,rt,pr in I['GPUs']}
    G[nm]=s
O['graphics']=G
# PC tandem
td={}
g0=G['flagship_hp']['gpu']
for eff in (0.0,0.3,0.5,0.7,0.9):
    for n,b,tf,ra,rt,pr in I['GPUs']:
        td['%s_%s'%(n,eff)]=dict(raster=g0['raster']+eff*ra,rt=g0['rt']+eff*rt,extra_W=b)
O['tandem']=td
O['tandem_link']=dict(oculink_gbps=63.0,v4k120=3840*2160*120*24/1e9,v4k60=3840*2160*60*24/1e9,
    usb4=40, frame_ms_4k=3840*2160*24/63e9*1000)
save()

# mass and cost
def mass(r,skin,psu_in=False,shell_rho=1200,t=2.0):
    shell=skin*t/1000*shell_rho; spreader=hexA(318.7)/1e6*0.003*2700
    elec=1.8; vc=0.25
    return dict(shell=shell,spreader=spreader,fins=r['fin_kg'],fans=r['fan_kg'],electronics=elec,vapor=vc,psu=0.8 if psu_in else 0,
                total=shell+spreader+r['fin_kg']+r['fan_kg']+elec+vc+(0.8 if psu_in else 0))
O['mass']={'flagship_hp':mass(opt['flagship_hp'],skin),'box_hp':mass(opt['box_hp'],sh['box_same_volume']['skin'],False),
           'flagship_Cu':mass(opt['flagship_Cu'],skin)}
def cost(r,g):
    return dict(gpu=g['price'],cpu_board_mem_storage=550,cooling=40+r['fin_kg']*15+r['fan_kg']*60,shell=30,psu=60,
                total=g['price']+550+40+r['fin_kg']*15+r['fan_kg']*60+30+60)
O['cost']={k:cost(opt[k],G[k]['gpu']) for k in ('flagship_hp','box_hp')}
save()
print(json.dumps({k:(v['W'] if 'W' in v else v) for k,v in V.items()}))
for k,v in opt.items(): print(k,round(v['W']),v['gap'],v['t'],round(v['fin_kg'],2))
print(sens); print(d); print(O['top_flow'])
for k,v in G.items(): print(k,v['gpu'],v['gpu_linear']['gpu'],round(v['gpu_linear']['raster']),round(v['wall_W']))
for k,v in pw.items(): print(k, v['gpu'] if isinstance(v,dict) and 'gpu' in v else v)
print(O['mass']); print(O['cost']); print(O['foot']); print(O['wall_shed'])
