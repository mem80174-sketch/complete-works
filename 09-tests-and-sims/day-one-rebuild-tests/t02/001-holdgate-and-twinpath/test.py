import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','common'))
from model import *
O=lambda k:I('optics',k)
T=traffic(20000)
hbm=I('memory','phy_pJb')
res={'traffic':{}}
for k,b in T.items():
    tr,on=activity(b)
    a=dbi_ac(b); ta,_=activity(a); ta*=a.shape[1]/b.shape[1]
    d=dbi_dc(b); _,od=activity(d); od*=d.shape[1]/b.shape[1]
    res['traffic'][k]=dict(holdgate_pulses=tr,ook_pulses=on,dbi_ac_pulses=ta,dbi_dc_pulses=od)
mix=['bf16_weights','bf16_activations','bf16_kv_cache','fp8_weights','int32_indices']
def avg(key): return float(np.mean([res['traffic'][k][key] for k in mix]))
hg,ook,dac,ddc=[avg(x) for x in ['holdgate_pulses','ook_pulses','dbi_ac_pulses','dbi_dc_pulses']]
res['mix']=dict(holdgate=hg,ook=ook,dbi_ac=dac,dbi_dc=ddc)
lat=O('latch_fJ')
# HoldGate alone
cw=opt_link()
res['holdgate']=dict(
 shared_cw_baseline=cw['total'],
 shared_cw_holdgate=opt_link(duty=hg,latch_fJ=lat)['total'],
 direct_ook=opt_link(duty=ook,shared_cw=False)['total'],
 direct_holdgate=opt_link(duty=hg,shared_cw=False,latch_fJ=lat)['total'],
 direct_dbi_ac=opt_link(duty=dac,shared_cw=False,latch_fJ=lat,lanes_per_bit=9/8)['total'],
 direct_dbi_dc=opt_link(duty=ddc,shared_cw=False,latch_fJ=lat,lanes_per_bit=9/8)['total'],
)
# per traffic
res['holdgate_by_traffic']={k:dict(ook=opt_link(duty=v['ook_pulses'],shared_cw=False)['total'],
  holdgate=opt_link(duty=v['holdgate_pulses'],shared_cw=False,latch_fJ=lat)['total'],
  dbi=opt_link(duty=min(v['dbi_ac_pulses'],v['dbi_dc_pulses']),shared_cw=False,latch_fJ=lat,lanes_per_bit=9/8)['total']) for k,v in res['traffic'].items()}
# break-even latch energy
save_l=res['holdgate']['direct_ook']-opt_link(duty=hg,shared_cw=False)['total']
res['holdgate']['breakeven_latch_fJ_vs_ook']=save_l*1000
# HoldGate on electrical HBM: transition-coded wire vs plain and DBI. Dynamic share assumed 50%
def wire(act,share=0.5,extra=0): return hbm*(1-share)+hbm*share*act/0.5+extra
res['holdgate_electrical']=dict(plain=wire(hg),holdgate=wire(hg,extra=lat*1e-3),dbi=wire(dac,extra=lat*1e-3),
 note='A plain NRZ wire already switches only on change, so transition coding adds nothing on a wire.')

# TwinPath
def twin(ratio,short=None,wg=None,sw=None):
    short=short or O('short_mm'); wg=wg or O('wg_dBcm'); sw=O('switch_dB') if sw is None else sw
    Ls=wg*short/10; Ll=Ls*ratio
    return Ls,Ll
Ls,Ll=twin(O('long_ratio'))
freq=[]
for k in mix:
    on=res['traffic'][k]['ook_pulses']; freq.append(max(on,1-on))
pf=float(np.mean(freq))
# windowed assignment: pick frequent value per 64-bit window
def windowed(b,w=64):
    f=b.reshape(-1)[:len(b.reshape(-1))//w*w].reshape(-1,w).mean(1); return float(np.maximum(f,1-f).mean())
pw=float(np.mean([windowed(T[k]) for k in mix]))
def twin_e(p,ratio=None,sw=None,wg=None):
    a,b=twin(ratio or O('long_ratio'),wg=wg)
    # laser must cover the long path if shared; direct source can be sized per path
    sw=O('switch_dB') if sw is None else sw
    es=opt_link(extra_dB=a+sw,shared_cw=False,lanes_per_bit=2,extra_rx=1)['total']
    el=opt_link(extra_dB=b+sw,shared_cw=False,lanes_per_bit=2,extra_rx=1)['total']
    return p*es+(1-p)*el
single=opt_link(duty=ook,extra_dB=Ls,shared_cw=False)['total']
res['twinpath']=dict(short_dB=Ls,long_dB=Ll,freq_share=pf,window_share=pw,
 single_ook=single,twin_assigned=twin_e(pw),twin_unassigned=twin_e(0.5),
 assignment_gain_pJ=twin_e(0.5)-twin_e(pw),
 skew_ps=(O('short_mm')*(O('long_ratio')-1))*1e-3*O('n_group')/3e8*1e12,
 bit_period_ps=1e3/O('lane_Gbps'))
res['twinpath_sweep']={f'ratio{r}_wg{w}':dict(assigned=twin_e(pw,r,wg=w),gain=twin_e(0.5,r,wg=w)-twin_e(pw,r,wg=w)) for r in (1.2,2,10) for w in (0.1,0.3,2.0)}
# TwinPath as two parallel lanes, both carrying data, frequent traffic on short lane
par_short=opt_link(duty=ook,extra_dB=Ls,shared_cw=False)['total']
par_long=opt_link(duty=ook,extra_dB=Ll,shared_cw=False)['total']
res['twinpath_parallel']=dict(both_lanes_even=0.5*(par_short+par_long),weighted=pw*par_short+(1-pw)*par_long,
 note='Used as two ordinary lanes, the pair doubles bandwidth at double area; weighting the short lane saves only the loss difference.')
# multi path one-hot
mp={}
for n in (2,4,6,7,8):
    bps=math.log2(n)
    # average path length grows with index
    ex=np.mean([Ls*(1+i*(O('long_ratio')-1)/max(n-1,1)) for i in range(n)])
    e=opt_link(extra_dB=ex+O('switch_dB')*math.log2(n),shared_cw=False,lanes_per_bit=n,bits_per_sym=bps,extra_rx=n-1)['total']
    mp[n]=dict(bits_per_pulse=bps,pJ_per_bit=e,lanes_per_bit_rate=n/bps)
res['multipath']=mp
res['multipath_baseline_ook']=single

# Combined tower package
def tower(duty=hg,cw=False,**kw):
    # HoldGate plus TwinPath: pulse only on change, routed by value
    sw=O('switch_dB')
    a=opt_link(duty=duty,extra_dB=Ls+sw,shared_cw=cw,lanes_per_bit=2,extra_rx=1,latch_fJ=lat,**kw)['total']
    b=opt_link(duty=duty,extra_dB=Ll+sw,shared_cw=cw,lanes_per_bit=2,extra_rx=1,latch_fJ=lat,**kw)['total']
    return pw*a+(1-pw)*b
# Transition coding on one path only needs one path. Combined literal uses two.
hg_only=opt_link(duty=hg,extra_dB=Ls,shared_cw=False,latch_fJ=lat)['total']
bits_pkg=I('memory','stacks')*I('memory','bits_per_stack')*I('memory','pin_Gbps')*1e9
def W(pJ): return pJ*1e-12*bits_pkg
core=I('memory','core_pJb')
res['tower']=dict(package_Tbps=bits_pkg/1e12,hbm_pJ=hbm,hbm_W=W(hbm),
 combined_pJ=tower(),combined_W=W(tower()),
 combined_cw_pJ=tower(cw=True),
 holdgate_single_path_pJ=hg_only,holdgate_single_path_W=W(hg_only),
 standard_optical_pJ=cw['total'],
 core_W=W(core),
 lanes_single=bits_pkg/(O('lane_Gbps')*1e9),lanes_twin=2*bits_pkg/(O('lane_Gbps')*1e9))
# shoreline
for pitch in (20,40):
    res['tower'][f'shoreline_Tbps_per_mm_{pitch}um']=1000/pitch*O('lane_Gbps')/1000
res['tower']['ucie_Tbps_per_mm']=I('memory','ucie_Tbps_per_mm')
# wavelengths needed to match UCIe shoreline at 20um
res['tower']['wavelengths_to_match_ucie_20um']=I('memory','ucie_Tbps_per_mm')/res['tower']['shoreline_Tbps_per_mm_20um']
# break-even electronics
fixed=opt_link(duty=hg,extra_dB=Ls,shared_cw=False,latch_fJ=lat,tx=0,rx=0,serdes=0)['total']
res['tower']['breakeven_electronics_pJ']=hbm-fixed
res['tower']['electronics_now_pJ']=O('tx_pJb')+O('rx_pJb')+O('serdes_pJb')
# optimistic corner
opt=opt_link(duty=hg,extra_dB=Ls,shared_cw=False,latch_fJ=1,wpe=0.3,sens=-18,loss=5,tx=0.05,rx=0.2,serdes=0.05,tune=0.2)['total']
pes=opt_link(duty=hg,extra_dB=Ls,shared_cw=False,latch_fJ=20,wpe=0.1,sens=-10,loss=12,tx=0.4,rx=0.6,serdes=0.3,tune=3)['total']
res['tower']['optimistic_pJ']=opt; res['tower']['pessimistic_pJ']=pes
# sweep
sw={}
for rate in (16,32,64):
  for wpe in (0.1,0.17,0.3):
    sw[f'{rate}G_wpe{wpe}']=opt_link(duty=hg,extra_dB=Ls,shared_cw=False,latch_fJ=lat,rate=rate,wpe=wpe)['total']
res['tower_sweep']=sw
# distance crossover: electrical energy rises with length
# UCIe-A 0.29 at <2mm, UCIe-S 0.52 at 25mm. Linear extrapolation.
def elec(mm): return 0.29+max(mm-2,0)*(0.23/23) if mm<=25 else 0.52+(mm-25)*(4.48/975)
res['tower']['crossover_mm']=bisect(lambda mm: elec(mm)-hg_only,2,2000)
# same-freedom case: lanes at the memory's own 8 Gb/s so no serializer, best published parts
res['tower']['native_8G_pJ']=opt_link(duty=hg,extra_dB=Ls,shared_cw=False,latch_fJ=lat,rate=8,serdes=0,sens=-18)['total']
res['tower']['native_8G_best_pJ']=opt_link(duty=hg,extra_dB=Ls,shared_cw=False,latch_fJ=1,rate=8,serdes=0,sens=-18,wpe=0.3,loss=5,tx=0.05,rx=0.2,tune=0.2)['total']
# TwinPath with a shared receiver (no second receiver)
def twin_shared(p):
    a=opt_link(extra_dB=Ls+O('switch_dB'),shared_cw=False,lanes_per_bit=2)['total']; b=opt_link(extra_dB=Ll+O('switch_dB'),shared_cw=False,lanes_per_bit=2)['total']
    return p*a+(1-p)*b
res['twinpath']['twin_shared_receiver']=twin_shared(pw)
res['twinpath']['zero_switch_loss']=twin_e(pw,sw=0)
# hub on top still has to deliver bits down to each layer
res['tower']['hub_plus_layer_wires_pJ']=hg_only+0.5*hbm
# thermal
area=121e-6; n=I('memory','dies'); Pst=(core)*1e-12*bits_pkg/I('memory','stacks')
io=hbm*1e-12*bits_pkg/I('memory','stacks'); ioo=hg_only*1e-12*bits_pkg/I('memory','stacks')
res['thermal']=dict(stack_core_W=Pst,
 hbm_rise=stack_rise(Pst+io,area,n),
 per_layer_rx_rise=stack_rise(Pst+ioo,area,n),
 hub_on_top_rise=stack_rise(Pst,area,n),
 hollow20_rise=stack_rise(Pst,area*0.8,n),
 two_sided_rise=2*stack_rise(Pst/2,area,n//2)/1,
 )
# two-sided: each half cooled from its own side
res['thermal']['two_sided_rise']=stack_rise(Pst/2,area,n//2)
# on top of GPU: stack sits on a hot processor
res['thermal']['on_gpu_extra_K']=1000*I('thermal','coldplate_KW')
# hollow core with coolant flowing through it: core wall cooling
Dh=math.sqrt(4*0.2*area/math.pi); h,dp,_=channel_h(**WATER,v=1.0,D=Dh,L=1e-3)
wall=math.pi*Dh*1e-3
res['thermal']['hollow_core_W_removed_at_20K']=h*wall*20
res['thermal']['hbm_two_sided_rise']=stack_rise((Pst+io)/2,area,n//2)
# filed sizes
res['sizes']={s:dict(Tbps=s*8/1000,hbm_W=s*8e9*hbm*1e-12,optical_W=s*8e9*hg_only*1e-12) for s in (2000,2250,2500,2750,3000,8000,16000)}
# add-ons
add={}
# reflective coating: reduce loss by up to 1 dB
add['coating_1dB_saving_pJ']=hg_only-opt_link(duty=hg,extra_dB=Ls-1,shared_cw=False,latch_fJ=lat)['total']
# one strong laser vs many: same WPE gives same energy; if big laser WPE 0.25
add['big_laser_wpe25_pJ']=opt_link(wpe=0.25)['total']
# congestion holdgate = buffer
add['congestion_buffer']=lane_sim(T=8000,load=0.8)
# converter pair: splitting into more lanes
add['converter_pair_pJ']=hg_only+2*0.05
# recapture unused light: unused optical power in OOK
p_opt=1e-3*10**((O('rx_sens_dBm')+O('loss_dB')+O('margin_dB'))/10)
unused=p_opt*(1-ook)
add['recapture_light_pJ']=unused*0.5/(O('lane_Gbps')*1e9)*1e12
# heat reuse from package
add['heat_reuse_frac']=teg_eff(273+80,273+35,I('thermal','ZT'))
# mechanical shutter cannot switch per bit
add['shutter_bits_per_switch']=1e-3*O('lane_Gbps')*1e9
res['addons']=add
# tiers: C uses common parts, M rugged margin, P best published parts
res['tiers']=dict(
 C=opt_link(duty=hg,extra_dB=Ls,shared_cw=False,latch_fJ=lat,wpe=0.10,rx=0.55,tx=0.3)['total'],
 M=opt_link(duty=hg,extra_dB=Ls+2,shared_cw=False,latch_fJ=lat)['total'],
 P=opt)
save('001',res)
