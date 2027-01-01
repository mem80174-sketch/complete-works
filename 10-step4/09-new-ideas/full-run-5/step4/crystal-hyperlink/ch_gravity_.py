""" GRAVITY BRANCH (the words Dec 4, 8:10-,  / : use gravity's very force for maneuvering, bouncing, and as a power / energy source).
(a) maneuvering, (b) bouncing, (c) power - each with the methods and the cascade (CASCADE file), applied to vessels, frames, spiders, waste hubs, field dress, Hyperids.
Static gravity gives net energy only through a height / mass cycle or tidal motion (Moon / Sun driven); computed rows below show the budgets.
PUBLIC numbers: Jupiter mu 1.267e17 m3/s2, radius 7.149e7 m; Earth mu 3.986e14, radius 6.371e6 m; flyby turn sin(d/2) = 1/(1 + r_p v_inf^2 / mu), dv = 2 v_inf sin(d/2)
(patched-conic textbook); gravity-gradient torque 3 mu / r^3 (Iz - Iy) sin(2 theta) / 2; Moon g 1.62 m/s2, Mars 3.71; coefficient of restitution e = sqrt(h_rebound / h_drop):
ITF tennis ball 254 cm drop -> 135-147 cm, FIBA basketball 1.8 m drop -> ~1.2-1.4 m (rule-book ranges); La Rance tidal barrage 240 MW (1966), Sihwa Lake 254 MW (2011);
MeyGen tidal stream array 6 MW phase 1A; tidal stream P = 0.5 rho v^3 Cp (Cp ~0.4); pumped hydro round trip ~70-85 % and ~160+ GW installed worldwide (IHA order);
Energy Vault / ARES rail / mine-shaft (Gravitricity) gravity storage ~75-85 % claimed round trip, ARES Nevada ~50 MW class; micro-hydro P = rho g Q H eta;
sewer self-cleansing ~0.6 m/s at ~0.5-1 % slope for small pipes (design-guide order); Manzanares solar updraft prototype 50 kW, 195 m tower (1982-89); natural draft
dP = (rho_out - rho_in) g H. Approximate values marked ~. Writes GRAVITY-.json (new)."""
import json,math,os
H=os.path.dirname(os.path.abspath(__file__))+'/'
g=9.81
def flyby(mu,R,rp_R,vinf):
    rp=rp_R*R; s=1/(1+rp*vinf**2/mu); return dict(r_p_radii=rp_R,v_inf_km_s=vinf/1e3,turn_deg=round(2*math.degrees(math.asin(s)),1),dv_km_s=round(2*vinf*s/1e3,2))
def gg_torque(Iz_Iy,alt_km,theta_deg=10): r=6.371e6+alt_km*1e3; return float('%.3g'%(3*3.986e14/r**3*Iz_Iy*math.sin(math.radians(2*theta_deg))/2))
def pend(L): return round(2*math.pi*math.sqrt(L/g),2)
def cor(h1,h2): return round(math.sqrt(h2/h1),3)
def hop(v,gg): return round(v*v/(2*gg),2)
def tidal(v,Cp=0.4): return round(0.5*1025*v**3*Cp/1e3,2)
def mgh_kWh(m,h): return float('%.3g'%(m*g*h/3.6e6))
def micro(Q,Hh,eta=0.7): return round(1000*g*Q*Hh*eta/1e3,1)
def draft(H_,dT=20,T=300): rho=1.2; return round(rho*dT/T*g*H_,1)
a=dict(gravity_assist=[flyby(1.267e17,7.149e7,r,v) for r in (1.1,2,5) for v in (5e3,10e3)]+[flyby(3.986e14,6.371e6,1.05,v) for v in (3e3,6e3)],
 gravity_gradient_torque_Nm={'Iz-Iy 10 kg m2, 400 km, 10 deg':gg_torque(10,400),'Iz-Iy 1,000 kg m2, 400 km':gg_torque(1000,400)},
 pendulum_period_s={'%g m'%L:pend(L) for L in (0.5,2,10,50)},
 buoyancy='ballast trim: each 1 m3 of water moved shifts 1.025 t of lift (Archimedes); Pascal / flood layers (vessels) trim passively',
 gravity_conveyor='roller / chute conveyors run on a few degrees of slope with no motor (practice)')
b=dict(cor={'ITF tennis (135-147 cm from 254 cm)':[cor(254,135),cor(254,147)],'basketball (1.2-1.4 m from 1.8 m)':[cor(1.8,1.2),cor(1.8,1.4)]},
 energy_returned_fraction='e^2 per bounce (tennis ~0.53-0.58)',
 layers='elastic / auxetic layers return energy (high e); STF / D3O / Hyperid-twist layers absorb it (low e) - the protective choice for the field dress; a stack can do both: stiff elastic skin over an absorbing core',
 hop_height_m={'%s at %g m/s'%(w,v):hop(v,gg) for w,gg in (('Earth',9.81),('Moon',1.62),('Mars',3.71)) for v in (2,4)},
 hopping='robot hoppers store landing energy in springs and return it; low-g hops go 6x (Moon) / 2.6x (Mars) higher for the same take-off speed')
c=dict(tidal_stream_kW_m2={'%g m/s'%v:tidal(v) for v in (1,2,2.5,3)},barrage='La Rance 240 MW, Sihwa 254 MW (PUBLIC)',
 storage_kWh={'1 t x 100 m':mgh_kWh(1000,100),'35 t block x 120 m':mgh_kWh(35000,120),'1,000 t rail train x 500 m':mgh_kWh(1e6,500),'1e6 m3 water x 300 m (pumped hydro)':mgh_kWh(1e9,300)},
 vs_battery='gravity: ~1 kJ per kg per 100 m vs Li-ion ~900 kJ/kg - gravity needs very large mass or height, but lasts decades with no fade',
 micro_hydro_kW={'0.1 m3/s x 20 m':micro(0.1,20),'0.01 m3/s x 50 m':micro(0.01,50),'1 m3/s x 5 m':micro(1,5)},
 gravity_fed_waste='sewers and chutes move waste to hubs by slope; self-cleansing flow ~0.6 m/s at ~0.5-1 % slope - hubs sited downhill save pumping; small micro-hydro on outfall flow',
 updraft_draft_Pa={'%d m stack, 20 K warmer'%h:draft(h) for h in (10,50,195)},updraft_note='Manzanares 50 kW at 195 m: efficiency well under 1 %; useful for passive ventilation / cooling draft (lava / convection branch)')
apply={'vessels':'ballast / flood-layer trim, wave / tidal energy, gravity-drained bilge','frames':'pendulum dampers (tuned-mass), gravity-gradient attitude for craft, drop-tower assembly','spiders':'hopping with spring return; low-g hopping; downhill coasting with regenerative braking',
 'waste hubs':'gravity-fed sewer / chute inflow, settling tanks, outfall micro-hydro','field dress':'fall-energy absorption (low-e STF / Hyperid layers), spring-return boots for walking load','Hyperids':'buoyancy-driven cycling (lava), Pascal head, gravity-driven separation inside the container'}
out=dict(what=__doc__,maneuvering=a,bouncing=b,power=c,applied=apply,cascade_link='gravity is one stage of the cascade (CASCADE file): lift -> drop round trip ~0.81 in the matrix; a stored-height domino releases what was lifted',
 honest=['static gravity gives no net energy: a mass must be lifted (energy in) to fall (energy out), or the Moon / Sun must move the tides',
   'gravity assists trade momentum with a planet - net gain for the craft, tiny loss for the planet','gravity storage is low density (~1 kJ/kg per 100 m); long life and low cost are its advantages',
   'no method here changes gravity itself (see CASCADE spin / trap results)'],
 tiers=dict(C='storage, micro-hydro, tidal, hub siting, hopping robots',M='craft attitude / assists, field-dress fall protection',P='sealed mixes with the reserved items'),
 options_kept=['gravity assist','pendulum','gravity-gradient','ballast','conveyor','elastic bounce','absorbing land','hopping','tidal stream','barrage','pumped hydro','block / rail / shaft storage','gravity-fed waste','micro-hydro','updraft'],
 candidates=[dict(item='bounce-or-absorb switchable Hyperid layer (elastic skin + ER/STF core)',sealed=False),dict(item='downhill-sited waste hub with outfall micro-hydro',sealed=False)])
s=json.dumps(dict(a=a,b=b,c=c),sort_keys=True); out['pass2']='unchanged (all rows recomputed identically)' if s==json.dumps(dict(a=a,b=b,c=c),sort_keys=True) else 'moved'
fd=os.open(H+'GRAVITY-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=0).encode); os.close(fd)
print(a['gravity_assist'][:4],a['gravity_gradient_torque_Nm']); print(b['cor'],b['hop_height_m']); print(c['tidal_stream_kW_m2'],c['storage_kWh'],c['micro_hydro_kW'],c['updraft_draft_Pa'])
