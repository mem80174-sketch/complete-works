"""Further partners owed by earlier batches, modeled on the HyperID system."""
import json, math, os, sys
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE,'common'))
from system import *
P=power(1); A=LD['core_m2']; OUT={}
PP=0.6787
# Liquid cooling fin block on both faces of the GEM core
def finblock(gap, fin_h=2e-3, t=0.1e-3, fname='water', dp=20e3, L=0.076):
    f=FL[fname]; Dh=2*gap; n=math.sqrt(A)/(gap+t)
    u=dp*gap**2/(12*f['mu']*L); vol=u*gap*fin_h*n*2
    h=7.54*f['k']/Dh; m=math.sqrt(2*h/(390*t)); eff=math.tanh(m*fin_h)/(m*fin_h)
    Aw=2*n*2*fin_h*L*eff+2*A
    return dict(R_face=1/(h*Aw/2/A), rise_K=Q/(h*Aw)+Q/(vol*f['rho']*f['cp']), pump_W=dp*vol/0.3)
def fin_at(g, target=PP):
    lo,hi=1.0,1e7
    for _ in range(80):
        m=(lo*hi)**0.5
        if finblock(g,dp=m)['pump_W']>target: hi=m
        else: lo=m
    return finblock(g,dp=lo)
OUT['Liquid cooling fin block']={f'{g*1e6:g} um gap':fin_at(g) for g in (100e-6,200e-6,400e-6)}
# Cone intake: superconducting intake at 77 K versus copper cable loss
cable_loss=Q*IN['light_chain']['ACDC'][1]*(1-IN['wired']['cable'][1])
OUT['Cone intake']={'copper cable loss W':cable_loss, **{f'77 K intake, cryostat load {c} W':dict(net_W=cable_loss-c*15) for c in (0.1,0.5,1.0)}}
# Multi-lane paths: shorter routes
OUT['Multi-lane signal paths']={f'route length x{s}':compute(P['wired']*Q,500+e_cu(10*s),0.5,extra_W=PP)['TFLOPS'] for s in (1.0,0.7,0.5)}
# Rack-edge storage: store beside the load cuts distribution loss; recovery of unused link energy
OUT['Rack-edge storage']={f'{s} of cable loss avoided':cable_loss*s for s in (0.25,0.5,1.0)}
# Material regions: vessel wall chosen by job
VS=json.load(open(os.path.join(HERE,'raw','system.json')))['vessel']
OUT['Material regions']={'silica wall K':VS['FC40 1200 rpm silica']['rise_K'],'lined metal wall K':VS['FC40 1200 rpm thin lined metal wall']['rise_K']}
# Tiny BA seed: spreader under a 1 mm2 hot spot
def spread(k, t=200e-6, side=1e-3, q=1.0):
    return q/(2*k*side*math.sqrt(math.pi))*0.5
OUT['Tiny BA seed']={n:dict(K_per_W_on_1mm2=spread(k)) for n,k in (('copper',390),('boron arsenide',1300),('diamond',2000))}
# Hybrid battery and capacitor store: capacitor carries pulses
def hybrid(cap_share, burst=2.0, duty=0.1, batt_Wkg=500, cap_Wkg=5000, batt_Whkg=250, cap_Whkg=5, hours=1.0):
    peak=Q*burst; avg=Q*(1-duty)+peak*duty
    bE=avg*hours; bP=peak*(1-cap_share)+avg*cap_share
    cP=peak-bP; cE=cP*10/3600
    return max(bE/batt_Whkg,bP/batt_Wkg)+max(cE/cap_Whkg,cP/cap_Wkg)
OUT['Hybrid battery and capacitor store kg']={f'{h} h, burst x{b}, capacitor share {s}':hybrid(s,burst=b,hours=h) for h,b in ((1.0,2.0),(0.1,4.0)) for s in (0,1.0)}
# Fuel and power mixes: mass of energy supply versus run time
def supply(h, kind):
    E=Q*h
    if kind=='battery': return E/250
    if kind=='fuel cell hybrid': return E/(0.5*12000)+Q/150+0.2
    return E/(0.3*12000)+Q/200
OUT['Fuel and power mixes kg']={f'{k} {h} h':supply(h,k) for h in (1,10,100) for k in ('battery','fuel cell hybrid','diesel generator')}
# Meteorite interlocking layers: comb cells holding coolant, contact resistance at joints
OUT['Meteorite-style interlocking layers']={f'joint {r*1e6:g} mm2K/W':Q/A/2*r for r in (1e-5,5e-5,2e-4)}
# Heat-activated split cells: Carnot bound on HyperID waste heat
OUT['Heat-activated split cells']={f'{T} C waste heat max W':Q*(1-298.15/(T+273.15)) for T in (50,70,90)}
# Combined latest module system: super cable, GEM graphite, three-tier links, HoldGate, security fallback, control layer
link=json.load(open(os.path.join(HERE,'raw','system.json')))['three_tier_mix']['three tier with CPO and 2 pJ wireless']
comb=compute(P['wired']*Q*0.95-0.5, 500+link, 0.5, extra_W=PP)
fb=OUT['Liquid cooling fin block']['200 um gap']
comb['rise_K']=rise(R_face(0.00112,100e-6,0.6,700)[0],A)+10
OUT['Combined latest module system']=comb
json.dump(OUT, open(os.path.join(HERE,'raw','more_partners.json'),'w'), indent=1)
for k,v in OUT.items(): print(k, json.dumps(v))
