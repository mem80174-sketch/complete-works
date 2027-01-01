import json, math
src=open('/workspace/legal/fair-retest-2026-12-29/batch2-other/tests/06b_cargo_hull.py').read().split('o={}')[0]
ns={}; exec(src,ns)
H=ns['holtrop']; KT=ns['KT']; rho=ns['rho']; nu=ns['nu']; g=ns['g']
o={}
v=H(205,32,10,37500,0.98,0.75,25*KT,S=7381.45,c2=0.7595,c5=0.9592,Cstern=10)
o['validation_Rw_err_pct']=100*(v['Rw']/557110-1); o['validation_k1_err_pct']=100*(v['k1']/1.156-1)
# baseline, stretched design (Dec 18), enlarged design
S=[
 dict(b=(100,16,6.5,0.70),s=(101,16,6.5,0.72,18),e=(135,23,8.0,0.70,12),Cm=0.98,Cwp=0.82,kt=14,teu=(500,500.2,1204.2),hex=(15.5,1150),D=8.5),
 dict(b=(200,32.2,12,0.72),s=(204,32.2,12,0.74,18),e=(266,32.31,12.04,0.74,8),Cm=0.99,Cwp=0.84,kt=18,teu=(3500,3504.7,4815.5),hex=(159.9,8000),D=17),
 dict(b=(300,43,14.5,0.65),s=(303,43,14.5,0.67,12),e=(366,49,15.2,0.67,8),Cm=0.98,Cwp=0.80,kt=22,teu=(10000,10100,15214.5),hex=(0,18000),D=24.5),
]
rows=[]
for d in S:
    V=d['kt']*KT
    L,B,T,Cb=d['b']
    hb=H(L,B,T,Cb*L*B*T,d['Cm'],d['Cwp'],V)
    r=dict(L=L,base_iE=round(hb['iE'],1),base_Rt_kN=round(hb['Rt']/1e3))
    r['riblet_only_pct']=round(100*0.06*hb['Rf']/hb['Rt'],2)
    for key,ti in (('s',1),('e',2)):
        L2,B2,T2,Cb2,iE=d[key]
        Vol2=Cb2*L2*B2*T2
        hn=H(L2,B2,T2,Vol2,d['Cm'],d['Cwp'],V)          # same size, normal bow
        hf=H(L2,B2,T2,Vol2,d['Cm'],d['Cwp'],V,iE=iE)    # same size, fine bow
        rib=0.06*hf['Rf']
        R_design=hf['Rt']-rib
        R_base_same=hn['Rt']*(1-0.035)
        R_base_fine=hf['Rt']*(1-0.035)
        r[key]=dict(L=L2,iE_est=round(hn['iE'],1),iE=iE,
            size_change_pct=round(100*(hn['Rt']/hb['Rt']-1),2),
            bow_pct=round(100*(1-hf['Rt']/hn['Rt']),2),
            design_saving_vs_same_size_pct=round(100*(1-R_design/hn['Rt']),2),
            design_vs_airlub_same_size_pct=round(100*(1-R_design/R_base_same),2),
            design_vs_finebow_airlub_pct=round(100*(1-R_design/R_base_fine),2),
            per_teu_vs_original_pct=round(100*(1-(R_design/d['teu'][ti])/(hb['Rt']/d['teu'][0])),2),
            per_teu_same_size_airlub_pct=round(100*(1-(R_base_same/d['teu'][ti])/(hb['Rt']/d['teu'][0])),2))
    r['hexcomb_pct_lightship']=round(100*d['hex'][0]/d['hex'][1],2)
    # submerged: same ship fully submerged, no wave resistance
    for mult,name in ((1.48,'purpose'),(1.65,'faired')):
        Cf=hb['Cf']; q=0.5*rho*V*V
        k=1.14 if name=='purpose' else 1.22
        Rsub=q*hb['S']*mult*Cf*0.94*k + q*hb['S']*mult*0.0004
        Rsurf=hb['Rt']-0.06*hb['Rf']
        r['sub_'+name+'_vs_calm_pct']=round(100*(Rsub/Rsurf-1),1)
        r['sub_'+name+'_breakeven_added_resistance_pct']=round(100*(Rsub/Rsurf-1),1)
    rows.append(r)
o['ships']=rows
# wave attenuation at 40 m
for lam in (200,300):
    o[f'wave_left_40m_{lam}']=math.exp(-2*math.pi*40/lam)
print(json.dumps(o,indent=1))
