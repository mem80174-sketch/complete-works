import json, math
o={}
chain=0.35*0.9*0.7*0.9*0.98*0.95*0.78*0.9
crf=0.03/(1-1.03**-30)
def lcoe(capex,fom,cf=0.997): return (capex*crf+fom)/(8760*cf)
CAP=90.57e9/2.0288e6; FOM=185.65e9/30/2.0288e6
l0=lcoe(CAP,FOM)
o['validation_lcoe_err_pct']=100*(l0/0.61007-1)
o['nasa_om_share']=FOM/CAP
o['earth_with_electric_tugs']=l0*(1-0.63)
o['earth_with_10M_launch']=l0*(1-0.64)
o['nasa_combined']=0.04
# filing cost model recomputed with NASA O&M share
for i,(kg,lc,gm,hw,cf) in enumerate([(3.0,500,1.5,15000,0.85),(1.5,150,1.35,4000,0.93),(0.6,50,1.2,1200,0.98)]):
    cap=kg*lc*gm+hw
    o[f'filing_case{i}_capex']=cap
    o[f'filing_case{i}_lcoe']=cap*(0.051+0.02)/(8766*cf)
    o[f'filing_case{i}_lcoe_nasa_om']=cap*(0.051+FOM/CAP)/(8766*cf)
o['nasa_kg_per_kW_delivered']=5.9e6/2.03e6
# buffer 10 min
o['buffer_t_per_GW_10min']=1e9*(10/60)/170/1000
# Lunar night
fsp=8929/40
o['fission_kg_per_kW']=fsp
o['fission_margin_kg_per_kW']=10046/40
o['battery_kg_per_kW_200Whkg']=354e3/200
o['rfc_kg_per_kW_400Whkg']=354e3/400
mw_link=0.9*0.7*0.9*0.98*0.95*0.78*0.9
o['microwave_dc_to_dc']=mw_link
# laser: wall plug 0.4 (assumed) x DARPA >0.2 optical to electric
o['laser_dc_to_dc_darpa']=0.4*0.2
for wkg in (30,100,200):
    for name,eff in (('laser10',0.10),('laser20',0.20),('microwave',mw_link)):
        arr=1000/wkg/eff
        # transmitter, receiver, bus: assume equal to array mass (assumed) 
        tot=arr*2
        o[f'lunar_{wkg}Wkg_{name}']=round(tot,1)
# break-even array specific power to beat fission by 10%
for name,eff in (('laser10',0.10),('laser20',0.20),('microwave',mw_link)):
    o[f'breakeven_Wkg_vs_fission_{name}']=round(2*1000/eff/(0.9*fsp),1)
# visibility: if a hub sees the site only half the time
o['lunar_100Wkg_mw_half_visibility']=o['lunar_100Wkg_microwave']*2
# Orbital customer: own array vs beamed
for eff in (0.1,0.2,mw_link):
    o[f'orbital_mass_ratio_beamed_over_own_{eff:.2f}']=round(2/eff,1)
# eclipse: LEO eclipse ~35 min. Battery for eclipse
o['leo_eclipse_battery_kg_per_kW']=1000*0.6/200
# node payback check
o['phase1_node_usd_per_W']=[60e6/50e3,35e6/100e3,25e6/250e3]
spot=lambda l,D,R: 2.44*l/D*R
o['laser_spot_L1_1m_optic']=spot(1.55e-6,1,6e7)
o['laser_spot_L1_10m_optic']=spot(1.55e-6,10,6e7)
o['microwave_spot_L1_1km']=spot(0.052,1000,6e7)
o['laser_spot_100km_1m']=spot(1.55e-6,1,1e5)
# low lunar orbit visibility fraction for one site: horizon distance
Rm=1737e3; hgt=100e3
o['low_orbit_visibility_fraction']=math.acos(Rm/(Rm+hgt))/math.pi
print(json.dumps(o,indent=1))
