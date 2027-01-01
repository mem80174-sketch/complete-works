"""Does GEM or the three-tier interconnect have a real role with the engine tech?"""
import json, math, os, sys
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(HERE,'..','t03','common'))
import engine_model as E
OUT={}
E.calibrate
eng=E.optimize_engine(mode="burn", shafts=2, shape="hex")
OUT['engine']={k:eng[k] for k in ('isp_vac','mass','Q','Tmax','qmax','pump_W','mdot','dp','Tout')}
# GEM as liner: gel conductivity and temperature limit
for kg in (0.2,0.6,2.0):
    OUT[f'gel_liner_dT_per_100um_{kg}']=eng['qmax']*100e-6/kg
OUT['copper_liner_dT_per_100um']=eng['qmax']*100e-6/310
# GEM power body for the hybrid rocket feed
p=E.propellant("methane",6e6,80.0); isp=E.isp(p,0,E.CAL['eta']); mdot=100e3/(isp*E.G0); tb=20e3/mdot
feed={}
for nm,wh,w in (('standard pack',150,3000),('GEM body 0.7 share LFP power',108.6*0.7,2600*0.7),('GEM body 0.85 share energy LFP',170*0.85,510*0.85),('GEM hybrid 0.85',150*0.85,4000*0.85),('LFP energy pack',130,390)):
    f=E.electric_feed(mdot,6e6,tb,batt_Whkg=wh,batt_Wkg=w)
    feed[nm]=dict(P_MW=f['P_elec']/1e6, batt_kg=f['m_batt'], total_kg=f['m_total'])
OUT['feed']=feed
# GEM as a shock mount for engine avionics
def shock(fn, tp):
    # half-sine shock through a spring-mass mount, peak transmitted / peak input
    w=2*math.pi*fn; dt=min(tp,1/fn)/400; x=v=0.0; pk=0; t=0
    while t<max(5*tp,5/fn):
        a_in=math.sin(math.pi*t/tp) if t<tp else 0.0
        acc=-w*w*x-0.2*w*v
        v+=(acc-a_in)*dt; x+=v*dt; pk=max(pk,abs(acc)); t+=dt
    return pk
OUT['avionics_shock']={f'{fn}Hz {tp*1e3:g}ms':shock(fn,tp) for fn in (100,300,1000,3000) for tp in (0.0005,0.002,0.01)}
# gelled fuel in engine: energy penalty and pumping
OUT['gelled_fuel_isp']={str(g):eng['isp_vac']*math.sqrt(1-g/(1+3.6)) for g in (0.01,0.03,0.05)}
# interconnect for engine sensor network
def harness(n_sens=200, rate=1e4, bits=16, L=3.0):
    bps=n_sens*rate*bits
    return dict(Mbps=bps/1e6, copper_W=bps*5e-12, optical_W=bps*6.25e-12, wireless_W=bps*20e-12,
                harness_kg=n_sens*L*0.01, bus_kg=L*0.05*4)
OUT['sensor_net']={str(n):harness(n) for n in (50,200,1000)}
# isolation of the two feeds: optical or wireless link keeps them electrically separate
# link availability when one feed's wiring is damaged
OUT['feed_link_avail']={f'p{p}':dict(single=1-p, dual_copper=1-p*p, copper_plus_optical=1-p*p) for p in (0.001,0.01)}
# ground unit powering GEM
gu=E.ground_unit('chp',P_fuel=1e6)
OUT['ground_chp']=gu
OUT['gem_units_per_MW_fuel']=1e6*gu['elec']/(424.268/0.9)
# heat from GEM cannot help a ground heater much
OUT['gem_heat_share_of_chp']=424.268/(1e6*gu['heat'])
json.dump(OUT,open(os.path.join(HERE,'raw','engine.json'),'w'),indent=1,default=float)
print('done')
