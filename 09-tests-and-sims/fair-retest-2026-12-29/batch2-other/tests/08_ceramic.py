
import json, math, re, glob
import numpy as np
Z={'H':1,'B':5,'C':6,'N':7,'O':8,'Al':13,'Si':14,'Ti':22,'Fe':26,'Zr':40,'Gd':64,'W':74,'Pb':82}
A={'H':1.008,'B':10.81,'C':12.011,'N':14.007,'O':15.999,'Al':26.98,'Si':28.09,'Ti':47.87,'Fe':55.85,'Zr':91.22,'Gd':157.25,'W':183.84,'Pb':207.2}
tab={}
for e,z in Z.items():
    s=open(f'public/nist/z{z:02d}.html').read()
    nums=re.findall(r'(\d\.\d+E[+-]\d+)',s)
    arr=np.array([float(x) for x in nums]).reshape(-1,3)
    tab[e]=arr
def mu(e,E):
    t=tab[e]; return float(np.exp(np.interp(math.log(E),np.log(t[:,0]),np.log(t[:,1]))))
rem={'H':0.598,'B':0.054,'C':0.0407,'O':0.0372,'Al':0.0292,'Fe':0.0214,'W':0.00821,'Pb':0.0103}
def R(e): return rem.get(e, 0.21*A[e]**-0.56)
def comp(d):
    tot=sum(A[e]*n for e,n in d.items()); return {e:A[e]*n/tot for e,n in d.items()}
def mix(parts):
    out={}
    for c,f in parts:
        for e,w in c.items(): out[e]=out.get(e,0)+w*f
    s=sum(out.values()); return {e:w/s for e,w in out.items()}
HDPE=comp({'C':1,'H':2}); B4C=comp({'B':4,'C':1}); GdO=comp({'Gd':2,'O':3})
SiC=comp({'Si':1,'C':1}); Al2O3=comp({'Al':2,'O':3}); WB4=comp({'W':1,'B':4}); ZrH=comp({'Zr':1,'H':1.6})
W={'W':1.0}; Pb={'Pb':1.0}
def g(c,E): return sum(mu(e,E)*w for e,w in c.items())
def n(c): return sum(R(e)*w for e,w in c.items())
def th(c,enrich):
    # thermal absorption cm2/g
    b=c.get('B',0)*enrich*3837*0.6022/10.0
    gd=c.get('Gd',0)*49700*0.6022/157.25
    return b+gd
o={}
water=comp({'H':2,'O':1})
o['validation_water_removal']=[n(water),0.103,100*(n(water)/0.103-1)]
hvl=math.log(2)/(mu('Pb',0.662)*11.35)*10
o['validation_Pb_HVL_mm']=[hvl,6.5,100*(hvl/6.5-1)]
L1=mix([(HDPE,.80),(B4C,.18),(GdO,.02)])
L1h=mix([(ZrH,.80),(B4C,.18),(GdO,.02)])
L2=mix([(SiC,.5),(Al2O3,.5)])
BPE=mix([(HDPE,.95),({'B':1.0},.05)])
stacks={
 'tierP_W':[(L1,4.4,.5),(L2,3.0,0),(W,12.6,0)],
 'tierP_WB4':[(L1,4.4,.5),(L2,3.0,0),(WB4,12.6,.2)],
 'tierP_hydride_W':[(L1h,4.4,.5),(L2,3.0,0),(W,12.6,0)],
 'BPE_Pb_same_split':[(BPE,4.4,.2),(Pb,15.6,0)],
 'BPE_W_same_split':[(BPE,4.4,.2),(W,15.6,0)],
 'BPE_Pb_50_50':[(BPE,10,.2),(Pb,10,0)],
 'BPE_only':[(BPE,20,.2)],
 'Pb_only':[(Pb,20,0)],
 'W_only':[(W,20,0)],
}
res={}
for k,s in stacks.items():
    r={}
    for E in (0.662,1.25,6.0):
        r[f'gamma_{E}']=math.exp(-sum(g(c,E)*m for c,m,_ in s))
    r['fast_n']=math.exp(-sum(n(c)*m for c,m,_ in s))
    r['thermal_n_log10']=-sum(th(c,en)*m for c,m,en in s)/math.log(10)
    res[k]=r
o['stacks']=res
o['L3_W_gamma_blocked_0.478']=1-math.exp(-mu('W',0.478)*12.6)
o['L3_W_gamma_blocked_2.2']=1-math.exp(-mu('W',2.2)*12.6)
o['L3_W_gamma_blocked_7.9']=1-math.exp(-mu('W',7.9)*12.6)
o['hydrogen_wt_frac_L1']=L1['H']; o['hydrogen_wt_frac_BPE']=BPE['H']; o['hydrogen_wt_frac_hydride']=L1h['H']
# panels
vol=30.48*30.48*0.635
o['tile_volume_cm3']=vol
o['tile_density_g_cm3']=1620/vol
o['alumina_92_tile_kg']=vol*3.6/1000
o['steel_tile_kg']=vol*7.85/1000
o['tierMplus_density']=2510/vol
o['rule_of_mixtures_10vol_W_in_3.5']=0.9*3.5+0.1*19.3
# thermal gradient: heat flux through 6.35 mm to drop 1200 -> 460
for kk in (1,5,20,30):
    o[f'flux_kW_m2_for_740K_drop_k{kk}']=kk*740/0.00635/1000
o['ion_range_fraction_of_tile_5MeV_Si']=1.88e-6/0.00635
o['ion_range_fraction_1MeV_proton']=8.99e-6/0.00635
print(json.dumps(o,indent=1))
