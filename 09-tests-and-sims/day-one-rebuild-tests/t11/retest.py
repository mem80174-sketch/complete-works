import json, math, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import water as Wt, wellspring as Ws
Q=Ws.P; R={}
b=Ws.dispatch(); c0=b['usd_per_MWh_IT']
# original Wellspring page costs
R['orig_page']=Ws.dispatch(gas_capex=2200,solar_capex=1690,bcost=350)
# geothermal phase 2: $79-140/MWh, modeled as capex with no fuel
for name,cap in (('geo_low',6000),('geo_high',10000)):
    R[name]=Ws.dispatch(gas_capex=cap,firm_eff_hr=0.0)
# finance check from ws.py
gpus=1000*1000/2.0; hours=gpus*8760*0.7
en=1000*b['pue']*8760*(c0/b['pue'])
capex=1000*28e6+1000*11.3e6; opex=capex*0.02; dep=1000*28e6/5+1000*11.3e6/20
R['finance']=dict(breakeven_usd_gpu_h=(en+opex+dep)/hours,energy_share=en/(en+opex+dep))
# two-store per kW-year retest
def perkw(day=12,lull=72,n=4):
    lfp=(day+lull)*Q['batt_usd_kWh']*Q['crf']
    dies=day*Q['batt_usd_kWh']*Q['crf']+600*Q['crf']+n*lull*0.3
    two=day*Q['naion_usd_kWh']*Q['crf']+lull*Q['ironair_usd_kWh']*Q['crf']+n*lull*(1/Q['ironair_rte']-1)*0.05
    return dict(lfp=lfp,lfp_diesel=dies,two_store=two)
R['two_store_kw']=perkw()
# commission leak
R['commission']=dict(no_test=1000*0.005,with_test=1000*0.005*0.03)
# earlier combos
C={}
def c(name,**kw):
    r=Ws.dispatch(**kw); C[name]=dict(usd=r['usd_per_MWh_IT'],delta=r['usd_per_MWh_IT']-c0,wue=r['wue'],pue=r['pue'])
c('Two-store pack with heat to farm',bcost=Q['naion_usd_kWh'],rte=0.86,lMWh=20000,lMW=200,heat_export=100,hp=False)
c('Pykrete-X ice store frozen on surplus hours',store_h=4)
c('Battery-to-grid on the DC unit',rte=0.90)
c('Breathable sweating skins',approach=5)
c('Thin-fin standard cooling block',supply=43)
c('Ideal-diode OR-ing',dc_gain=Q['dc_gain']+0.002)
c('Desalination as flexible load',solar=3000,flex=500)
c('Syldrun flex-run',curtail=0.1,reserve=0.3)
c('Deep water holes thermal store',store_h=8)
c('Geothermal firm phase',gas_capex=6000,firm_eff_hr=0.0)
R['combos']=C
# decon earlier mixing
R['decon_mix']=Wt.decon()['vortex_120rpm']
json.dump(R,open('raw/retest.json','w'),indent=1,default=float)
print(json.dumps({k:(v if k!='orig_page' and not k.startswith('geo') else v['usd_per_MWh_IT']) for k,v in R.items()},default=float,indent=0))
