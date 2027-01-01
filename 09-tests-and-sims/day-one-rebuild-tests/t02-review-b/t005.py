from model import *
P=I('rack_kW')*1e3; V=I('bus_V'); L=I('bus_m'); A=I('bus_mm2'); It=P/V
R={}
base=bus(P,TOPBOT)
R['base_W']=base
# ---------- function-placed materials ----------
def yr(w): return w/1000*8760*I('usd_kWh')
mass=lambda rho_m,a=A: 2*a*1e-6*L*rho_m
R['conductors']={
 'copper':dict(W=base,kg=mass(8960),usd=mass(8960)*I('cu_usd_kg')),
 'silver':dict(W=bus(P,TOPBOT,rho=AG),kg=mass(10490),usd=mass(10490)*I('ag_usd_kg')),
 'aluminum_equal':dict(W=base,kg=mass(2700,A*AL/CU),usd=mass(2700,A*AL/CU)*3,area=AL/CU),
 'tapered_copper':dict(W=bus(P,TOPBOT,taper=True),kg=mass(8960),usd=mass(8960)*I('cu_usd_kg')),
}
# silver only on the highest-current quarter
R['silver_spot']=dict(W=base-(base*0.6)*(1-AG/CU),usd=mass(10490)*0.25*I('ag_usd_kg'))
# forced superconductor intake inside the rack
R['hts_rack']=dict(W=hts(It,0.3)+base,cryo_limit=300/77-1)
# outside intake at facility scale: 10 MW hall feeder
def hall(MW,Vh,length,J=1.5):
    I_=MW*1e6/Vh; a=I_/J
    cu=2*CU*length/(a*1e-6)*I_**2
    h=hts(I_,length)
    return dict(I=I_,cu_W=cu,hts_W=h,cu_t=2*a*1e-6*length*8960/1000)
R['hts_hall']={f'{mw}MW_{v}V_{l}m':hall(mw,v,l) for mw in (1,10) for v in (400,800) for l in (50,200,1000)}
R['hts_mv']=hall(10,13800,200)
R['hts_breakeven_m']={v:bisect(lambda l: hall(10,v,l)['hts_W']-hall(10,v,l)['cu_W'],1,20000) for v in (400,800)}
# semiconductor placement: better switches at conversion points
si=P*(1/I('dcdc_si')-1); gan=P*(1/I('dcdc_gan')-1)
R['semi']=dict(si_W=si,gan_W=gan,saved_W=si-gan,usd_yr=yr(si-gan))
R['semi_sweep']={g:si-P*(1/g-1) for g in (0.965,0.97,0.975,0.985)}
# math-chosen placement: pick the lowest 5-year cost option for each region
def cost5(w,cap): return cap+5*yr(w)
opts={k:cost5(v['W'],v['usd']) for k,v in R['conductors'].items()}
opts['hts']=cost5(R['hts_rack']['W'],0)
R['math_choice']=min(opts,key=opts.get); R['math_costs']=opts
# ---------- sectioned unit ----------
c=I('contact_uohm')*1e-6; Itr=P/18/V
R['sections']={}
for n in (1,2,4,8):
    j=(n-1)*2*c*Itr**2*18
    # repair: a failed section is replaced; standard trays are already 18 separate units
    # 4 GPUs per tray; only the share of failures that scrap the whole tray is saved
    rep=I('tray_usd')*18*min(1,4*I('gpu_afr'))*0.25/n
    joint_cap=(n-1)*18*200
    R['sections'][n]=dict(joint_W=j,repair_usd_yr=rep,joint_usd_yr=yr(j)+joint_cap/5,total=rep+yr(j)+joint_cap/5)
R['sections_share']={s:I('tray_usd')*18*min(1,4*I('gpu_afr'))*s/2 for s in (0.05,0.25,0.5)}
# ---------- functional frame ----------
# integrated rails replace separate busbar, manifolds and cable bundles
sep_L=dict(busbar=2*A*1e-6*L*1000*1.5,manifold=2*math.pi*0.03**2*L*1000,cables=0.05*0.1*L*1000)
R['frame_volume']=dict(separate_L=sum(sep_L.values()),**sep_L)
# four corner rails each 60x60 mm hollow
rail_L=4*0.06*0.06*L*1000
R['frame_volume']['rail_L']=rail_L
flow=P/(4180*10)/994
dp,pw=pipe(flow/2,0.05,L)
R['frame_heat']=dict(flow_Ls=flow*1000,pump_W=2*pw,dp_Pa=dp,solid_cu_W=390*0.0036*10/1.0)
# liquid-cooled busbar: cooler copper has lower resistance
R['cooled_bus']=dict(W=bus(P,TOPBOT,rho=CU*(1-0.0039*20)),saved_W=base-bus(P,TOPBOT,rho=CU*(1-0.0039*20)))
# shortcuts: neighboring trays talk directly along the rail instead of through a central switch
nb=L/18; central=np.abs((np.arange(18)+0.5)/18*L-1).mean()*2
R['shortcut']=dict(direct_m=nb,central_m=float(central),direct_pJb=best_link(nb),central_pJb=2*best_link(central/2)+5)
# share of traffic that is neighbor traffic
# 72 GPUs at 1.8 TB/s, 30 percent average use
R['shortcut_W']={s:72*1.8e12*8*0.3*s*(R['shortcut']['central_pJb']-R['shortcut']['direct_pJb'])*1e-12 for s in (0.05,0.1,0.3)}
# ---------- two-way power and dual supply ----------
R['dual']={f:bus(P,[(0,1-f),(2,f)]) for f in (0.1,0.2,0.3,0.5)}
R['dual_one_end']=bus(P,[(0,1)])
# far-end feeder if the inside supply is fed from the same outside source
R['dual_feeder']={f:bus(P,[(0,1-f),(2,f)])+2*CU*L/(A*1e-6)*(f*It)**2 for f in (0.1,0.2,0.3,0.5)}
# equal copper: put the feeder copper into the main bus
R['dual_equal_cu']=bus(P,[(0,1)],A=2*A)
# two-way: recovered and peak energy flows back on the same bus
pk=(I('peak_kW')-I('rack_kW'))*1e3
R['twoway']=dict(peak_kW=pk/1000,return_loss_W=bus(pk,TOPBOT),supply_saved_kW=pk/1000)
# ---------- encased endpoint ----------
# 5 W endpoint on 1 cm2. Air heatsink vs immersion vs cold plate
R['encased']={}
for k,h in (('still_air',10),('fan_air',60),('oil_immersion',300),('cold_plate',3000)):
    R['encased'][k]=dict(area_cm2_for_10K=5/(h*10)*1e4)
# potting layer
R['potting']={kk:5*1e-3/(kk*1e-4) for kk in (0.2,1.0,3.0)}
# lifetime: Arrhenius, doubling per 10 K
R['encased_life']={d:2**(d/10) for d in (5,10)}
# ---------- ionizing core ----------
# avalanche photodiode gain vs PIN: sensitivity gain about 5 to 10 dB at cost of high bias
R['ionize']={g:dict(laser_saving=1-10**(-g/10)) for g in (3,6,10)}
# noise damping: shielding attenuation of a copper skin
R['noise']=dict(skin_um_1GHz=1e6*math.sqrt(CU/(math.pi*1e9*4e-7*math.pi)))
# radio link energy
R['radio']=dict(pJb=10,note='short-range mmWave links are around 5 to 20 pJ/bit')
# ---------- optical rack ----------
R['optical']={}
for k,dbm in (('polymer',I('polymer_dBcm')*100),('fused_silica',I('silica_dBm')),('fiber',I('fiber_dBkm')/1000),('free_space',0.0)):
    for d in (0.1,0.5,2.0):
        R['optical'][f'{k}_{d}']=dbm*d+2*I('conn_dB')
# alignment tolerance of a free-space rack beam
def gb(dr,w,th,lam=1.55e-6): return -10*math.log10(math.exp(-(dr/w)**2)*math.exp(-(math.pi*w*th/lam)**2))
R['beam']={w:gb(10e-6,w*1e-6,1e-4) for w in (5,50,500)}
R['latency_ns']={k:2*n/3e8*1e9 for k,n in (('free_space',1.0),('fiber',1.47),('copper',1.4))}
# magnetic levitation support
R['levitation']=dict(note='Levitation removes contact friction but adds coil power and cannot carry current through contact.')
# ---------- hex and container packing ----------
# hex cells tile with no gaps, as rectangles do; perimeter per area
R['hex']=dict(hex_perim=2*math.sqrt(2*math.sqrt(3)),sq_perim=4.0)
# warehouse: same floor, container-as-rack removes aisles
rack_area=0.6*1.068; aisle=0.6*1.2/2*2
R['packing']=dict(std_fill=rack_area/(rack_area+aisle),packed_fill=0.9)
R['packing']['ratio']=R['packing']['packed_fill']/R['packing']['std_fill']
# gravity loop: thermosyphon head
R['gravity']=dict(head_Pa=994*9.81*2*3e-4*10,turbine_W=0)
R['gravity']['turbine_W']=R['gravity']['head_Pa']*flow*0.5
# ---------- combined latest design ----------
R['combined']=dict(
 bus_W=R['cooled_bus']['W'],
 semi_saved_W=R['semi']['saved_W'],
 shortcut_saved_W=R['shortcut_W'][0.1],
 volume_freed_L=R['frame_volume']['separate_L'],
 repair_saved=R['sections'][1]['total']-R['sections'][2]['total'],
 joint_W=R['sections'][2]['joint_W'])
R['combined']['net_W']=R['combined']['shortcut_saved_W']-R['combined']['joint_W']
R['combined']['with_new_semi_W']=R['combined']['net_W']+R['combined']['semi_saved_W']
save('005',R)
