import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','common'))
from model import *
P=I('rack','power_kW')*1e3; V=I('rack','bus_V'); It=P/V; rho=I('power','cu_rho')
res={}
# Power cone: a tapered intake conductor of length L, same copper volume as a uniform bar
L=0.1; A=I('power','bus_mm2')*1e-6
def cone(ratio):
    # volume of frustum = L/3*(A1+A2+sqrt(A1*A2)) = A*L
    A2=A*3/(ratio+1+math.sqrt(ratio)); A1=ratio*A2
    return taper_R(rho,L,A1,A2)
Ru=rho*L/A
res['power_cone']={str(r):dict(R_uohm=cone(r)*1e6,loss_W=2*cone(r)*It**2) for r in (1,2,4,10)}
res['power_cone_uniform_W']=2*Ru*It**2
# If the cone is extra copper beyond the uniform bar, loss falls with added copper
res['power_cone_added']={str(r):dict(loss_W=2*taper_R(rho,L,A*r,A)*It**2,copper_ratio=(r+1+math.sqrt(r))/3,
   uniform_same_copper_W=2*rho*L/(A*(r+1+math.sqrt(r))/3)*It**2) for r in (2,4,10)}
# contact
c=I('power','contact_uohm')*1e-6
res['contact_W']=2*c*It**2
res['shelf_loss_W']=P/I('rack','shelf_eff')-P
res['bus_W']=bus_loss(P,V,I('power','bus_mm2'),I('power','bus_len_m'))
res['hvdc_800V']=dict(current_A=P/800,bus_W_same_copper=bus_loss(P,800,I('power','bus_mm2'),I('power','bus_len_m')))
# superconducting intake
def hts(length=0.5,lead=None,cryo=None,current=It):
    lead=lead or I('power','lead_W_per_kA'); cryo=cryo or I('power','cryo_W_per_W')
    q=2*lead*current/1000+I('power','cryostat_W_per_m')*length
    return q*cryo
res['hts_intake']=dict(cryo_W=hts(),copper_saved_W=2*rho*0.5/A*It**2,cryo_W_800V=hts(current=P/800),copper_saved_800V=2*rho*0.5/A*(P/800)**2)
res['hts_breakeven_length_m']=bisect(lambda l: hts(l)-2*rho*l/A*It**2,0.1,1000)
res['hts_sweep']={f'lead{l}_cryo{c}':hts(lead=l,cryo=c) for l in (30,40,50) for c in (12,22,30)}
# Optical cone: etendue. Output etendue of a single-mode guide is fixed.
lam=1.31e-6; w0=2.6e-6
def cone_capture(r_in,theta_in):
    # fraction of input etendue that a single-mode guide can accept
    E_in=(math.pi*r_in**2)*(math.pi*math.sin(theta_in)**2)
    E_out=lam**2
    return min(1.0,E_out/E_in)
res['optical_cone']={f'{r*1e6:.0f}um_{t}rad':cone_capture(r,t) for r in (5e-6,50e-6,500e-6) for t in (0.1,0.5)}
# mode-matched taper vs edge coupler
def overlap(w1,w2): return (2*w1*w2/(w1**2+w2**2))**2
# adiabatic taper: loss falls as the taper gets longer than the beat length
def taper_loss(Lt,w1=5.2e-6,w2=w0):
    zb=2*math.pi*w1**2/lam
    return -10*math.log10(1-(1-overlap(w1,w2))*math.exp(-Lt/zb))
res['optical_taper']=dict(unmatched_dB=-10*math.log10(overlap(5.2e-6,w0)),edge_coupler_dB=I('optics','coupler_dB'),
  taper_dB={f'{l*1e6:.0f}um':taper_loss(l) for l in (50e-6,100e-6,200e-6,400e-6)},
  note='An adiabatic taper is the same principle an edge coupler uses.')
# Indexing release
def index_throughput(cycle_s,stations,bits_per_station):
    return bits_per_station/cycle_s
res['index']={}
for name,cyc in (('mechanical_1ms',1e-3),('mems_10us',1e-5),('electrooptic_1ns',1e-9)):
    res['index'][name]=dict(cycles_per_s=1/cyc,bits_needed_per_cycle_for_1Tbps=1e12*cyc)
# electrical revolver: extra contact pair and duty
res['index_power']=dict(extra_contact_W=2*c*It**2,duty_loss_frac=0.5)
# Open side: n parallel feeds
res['open_side']={}
for n in (1,2,4,8):
    # each feed has its own contact; copper total fixed
    Lb=I('power','bus_len_m')
    bl=bus_loss(P,V,I('power','bus_mm2'),Lb) if n==1 else n*bus_loss(P/n,V,I('power','bus_mm2'),Lb/n,feeds='mid',nload=8)
    res['open_side'][n]=dict(contact_W=2*c*(It/n)**2*n,bus_W=bl,feeder_W_same_total_copper=2*rho*0.5/A*It**2,feeder_W_each_full_size=2*rho*0.5/A*It**2/n)
# regulator/fuse
res['regulator']=dict(fuse_W=2*10e-6*It**2,efuse_W=P*0.002)
# add-ons
res['addons']=dict(magnetic_support_note='A floating support removes bearing friction of a moving part; a fixed busbar has no bearing loss to remove.',
 gear_note='A gear ratio changes speed and torque of a moving index member; it adds mesh loss of about 1 to 2 percent per stage.',
 hub_note='A circulation hub adds path length and a switching stage.')
save('002',res)
