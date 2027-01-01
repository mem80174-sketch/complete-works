import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from model import *
RAW=os.path.join(HERE,'..','raw')
S=json.load(open(os.path.join(RAW,'system.json'))); r1=json.load(open(os.path.join(RAW,'001.json')))
P=I('rack','power_kW')*1e3; out={}
# Super cable: remove one conversion stage
out['super_cable']=dict(stage_removed_saving_W=P*(1/0.98-1),note='Saving if one 98 percent conversion stage is removed; the replacement stage must itself be at least as efficient.')
# H-tree superlink: equal length balance vs shortest
n=8; pts=np.array([(x,y) for x in range(n) for y in range(n)],float)
c=np.array([3.5,3.5]); d=np.abs(pts-c).sum(1)
out['h_tree']=dict(skew_star=float(d.max()-d.min()),skew_htree=0.0,mean_star=float(d.mean()),htree_len=float(d.max()))
# Overflow lane
out['overflow_lane']=dict(with_shoulder=lane_sim(T=10000,load=0.7,shoulder=4,wake=2),lpi=lane_sim(T=10000,load=0.7,shoulder=4,wake=2,policy='lpi'))
# Three-tier interconnect: choose cheapest per hop
r3=json.load(open(os.path.join(RAW,'003.json')))
out['three_tier']=dict(crossover_mm=r3['media_crossover_mm'],in_package_choice='copper')
# LightGate: optical storage time in a loop
for loss in (0.1,0.3):
    # time to lose 3 dB
    cm=3/loss; out.setdefault('lightgate',{})[str(loss)]=dict(hold_ns=cm/100*2/3e8*1e9)
# Prism face spacer: TIR needs low index behind face
def crit(n1,n2): return math.degrees(math.asin(n2/n1))
out['prism_spacer']=dict(si_air=crit(3.48,1.0),si_underfill=crit(3.48,1.5),glass_air=crit(1.45,1.0),glass_water=crit(1.45,1.33))
# Tiny seed spreader: spreading resistance
def spread(k,t=1e-3,a=0.01,b=0.03):
    return (1-a/b)**1.5/(k*a*math.sqrt(math.pi)*2)
out['seed_spreader']={k:spread(k) for k in (390,1300,2000)}
# Hybrid battery and capacitor store
peak=(I('rack','peak_kW')-I('rack','power_kW'))*1e3
out['hybrid_store']=dict(peak_kW=peak/1000,cap_L=max(peak*0.1/3600/I('power','cap_Wh_L'),peak/10000),
 battery_only_extra_kWh=peak/1000/5,note='Battery-only sizing assumes a 5C discharge limit.')
# Heat-activated split cells: need high temperature
out['split_cells']=dict(rack_exhaust_C=55,oxide_ion_needed_C=600,note='Rack exhaust is far below the temperature oxide-ion cells need.')
# Ground engine / fuel cell / super battery as on-site supply
for name,eff in (('fuel_cell',0.6),('gas_turbine',0.4),('fuel_cell_turbine',0.65)):
    out.setdefault('onsite_supply',{})[name]=dict(fuel_kW=P/eff/1000,waste_heat_kW=P*(1/eff-1)/1000)
# Liquid cooling fin block and chaos paths: effect of lower cold plate resistance on leakage
def leak_saving(dR):
    p=1000; dT=p*dR; return 150*(1-math.exp(-dT/30))
out['cooling_upgrade']={f'{x}pct_lower_R':leak_saving(I('thermal','coldplate_KW')*x/100) for x in (10,20,30)}
# Four-mode / KV pool: optical link over distance
out['kv_pool']=dict(optical_pJ=r1['tower']['holdgate_single_path_pJ'],hbm_pJ=I('memory','phy_pJb'),
 wins_beyond_mm=r1['tower']['crossover_mm'])
# Dataplex heat reuse
out['dataplex_heat']=dict(available_kW=P/1000,temp_C=55)
# Syldrun control layer bound
r6=json.load(open(os.path.join(RAW,'006.json')))
out['syldrun_control']=dict(oracle_gain=r6['oracle_gain'],breakeven_W_per_pkg=r6['oracle_breakeven_ctrl_W'])
# Color-coded core: break-even core power
out['color_core']=dict(breakeven_note='The core must use less power than the silicon it replaces by the extra link power.',
 extra_link_W_per_pkg=r1['tower']['holdgate_single_path_W']-r1['tower']['hbm_W'])
save('combinations',out)
