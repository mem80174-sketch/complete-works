from model import *
T=traffic(); S={k:stats(v) for k,v in T.items()}
real=[k for k in S if k.startswith(('bf16_L','int8_L'))]
def avg(key,ks=real): return float(np.mean([S[k][key] for k in ks]))
A={k:avg(k) for k in S[real[0]]}
R={'traffic':S,'avg_real':A}
lat=I('latch')
# ---- HoldGate
def hg(d,**k): return E(duty=d,latch=lat,**k)
# Baseline OOK: NRZ optical link. Laser on for ones; electronics toggle on transitions.
def nrz(ones,trans,**k):
    p=link(duty=ones,**k); q=link(duty=trans,**k)
    return p['laser']+q['tx']+q['rx']+p['serdes']+p['tune']
def pulse(d,lanes=1.0,**k):
    # return-to-zero pulse coding: electronics active per pulse
    return E(duty=d,latch=lat,lanes=lanes,**k)
base=nrz(A['ones'],A['change'])
H1=dict(ook=base,holdgate=pulse(A['change']),holdgate_flip=pulse(A['flip'],lanes=66/64),holdgate_perlane=pulse(A['perlane']),
 dbi_dc=nrz(A['dbi_dc'],A['change'])+lat*1e-3+link()['tune']/8,
 dbi_ac=pulse(A['dbi_ac'],lanes=9/8),
 cw_ook=E(cw=True),cw_holdgate=E(cw=True,latch=lat))
H1['breakeven_latch_fJ']=(base-E(duty=A['change']))*1000
H1['dyn_sweep']={d:dict(ook=nrz(A['ones'],A['change'],dyn=d),hg=pulse(A['change'],dyn=d),flip=pulse(A['flip'],lanes=66/64,dyn=d)) for d in (0,0.2,0.4,0.6)}
H1['by_traffic']={k:dict(ook=nrz(v['ones'],v['change']),hg=pulse(v['change']),flip=pulse(v['flip'],lanes=66/64),perlane=pulse(v['perlane']),dbi=min(pulse(v['dbi_ac'],lanes=9/8),nrz(v['dbi_dc'],v['change'])+lat*1e-3+link()['tune']/8)) for k,v in S.items()}
H1['wins_vs_ook']=sum(v['hg']<v['ook'] for k,v in H1['by_traffic'].items() if k in real)
H1['flip_wins_vs_dbi']=sum(v['flip']<v['dbi'] for k,v in H1['by_traffic'].items() if k in real)
H1['n_real']=len(real)
H1['perlane_wins_vs_dbi']=sum(v['perlane']<v['dbi'] for k,v in H1['by_traffic'].items() if k in real)
# receiverless photodiode latch
H1['rxless']={f'C{c}_V{v}':dict(ook=nrz(A['ones'],A['change'],rxless=True,pdC=c,pdV=v),hg=E(duty=A['change'],rxless=True,pdC=c,pdV=v,latch=lat)) for c in (1,2,5,10) for v in (0.1,0.2,0.5)}
H1['rxless_sens_dBm']=10*math.log10(I('pd_C')*1e-15*I('pd_V')/I('resp')*I('lane_Gbps')*1e9/1e-3)
# burst gating: idle lanes
def burst(util,gate_idle=0.1,window=32):
    on=link(cw=True)['total']
    return util*on+(1-util)*on*gate_idle
H1['burst']={u:dict(always_on=link(cw=True)['total']/u,gated=burst(u)/u,gated_nrz=(burst(u)-u*(E(cw=True)-base))/u,gated_hg=(burst(u)-u*(E(cw=True)-pulse(A['change'])))/u) for u in (0.25,0.5,0.75)}
# window gating on real data: fraction of 32-bit windows with no change
b=T[real[0]]; tr=(b[1:]!=b[:-1]).T.reshape(-1); tr=tr[:len(tr)//32*32].reshape(-1,32)
H1['windows_without_change']=float((tr.sum(1)==0).mean())
R['holdgate']=H1

# ---- TwinPath
def pd(mm,wg=None): return (wg or I('wg'))*mm/10
def twin(p,short=None,ratio=None,wg=None,sw=None,nrx=2,idle=1.0,duty=1.0,**k):
    short=short or I('short_mm'); ratio=ratio or I('ratio'); sw=I('sw') if sw is None else sw
    a=E(duty=duty,extra=pd(short,wg)+sw,nrx=nrx,idle_rx=idle,lanes=2,**k)
    c=E(duty=duty,extra=pd(short*ratio,wg)+sw,nrx=nrx,idle_rx=idle,lanes=2,**k)
    return p*a+(1-p)*c
one=nrz(A['ones'],A['change'],extra=pd(I('short_mm')))
TP=dict(single=one,majority=A['majority'],
 literal=twin(A['majority']),literal_random=twin(0.5),
 literal_lowidle=twin(A['majority'],idle=0.3),
 polarity_default=nrz(A['polarity'],A['change'],extra=pd(I('short_mm'))),
 flip_window_default=nrz(1-A['majority']+1/64,A['change'],extra=pd(I('short_mm')))+lat*1e-3)
# timing-coded: one receiver, two time slots per bit
TP['timing_coded']=twin(A['majority'],nrx=1,bps=0.5)
# combined with HoldGate: only changes fire, routed by value
TP['with_holdgate']=twin(A['change_to_common'],duty=A['change'],latch=lat)
TP['with_holdgate_lowidle']=twin(A['change_to_common'],duty=A['change'],latch=lat,idle=0.3)
TP['with_holdgate_rxless']=twin(A['change_to_common'],duty=A['change'],latch=lat,rxless=True)
TP['rxless_single_hg']=E(duty=A['change'],rxless=True,latch=lat,extra=pd(I('short_mm')))
TP['sweep']={f'{s}mm_x{r}_wg{w}':dict(twin=twin(A['majority'],s,r,w),gain=twin(0.5,s,r,w)-twin(A['majority'],s,r,w),single=nrz(A['ones'],A['change'],extra=pd(s,w))) for s in (3,20) for r in (1.2,2,4) for w in (0.034,0.3,2)}
TP['skew_ps']=I('short_mm')*(I('ratio')-1)*1e-3*2/3e8*1e12
TP['bit_ps']=1000/I('lane_Gbps')
# existing unequal routes: frequent traffic on the short route
TP['existing_routes']={r:dict(random=(1+r)/2,assigned=A['majority']+(1-A['majority'])*r) for r in (1.5,2,4)}
# electrical TwinPath: two wires of unequal length
ws=wire(1e-6,1e-6,1e-6,L=2e-3); wl=wire(1e-6,1e-6,1e-6,L=4e-3)
TP['electrical']=dict(single_fJ=ws['E_fJ']*A['change'],twin_fJ=A['majority']*ws['E_fJ']+(1-A['majority'])*wl['E_fJ'],
  twin_on_change_fJ=A['change']*(A['change_to_common']*ws['E_fJ']+(1-A['change_to_common'])*wl['E_fJ']))
# bounce delay vs active delay
TP['bounce']=dict(mm_per_10ps=10e-12*3e8/2*1e3,dB_per_10ps=pd(10e-12*3e8/2*1e3))
R['twinpath']=TP
# ---- multipath
MP={}
for n in (2,4,6,7,8):
    bps=math.log2(n)
    ex=np.mean([pd(I('short_mm')*(1+i/(n-1))) for i in range(n)])+I('sw')*math.log2(n)
    MP[n]=dict(bits=bps,full=E(duty=1,extra=ex,nrx=n,lanes=n,bps=bps),lowidle=E(duty=1,extra=ex,nrx=n,idle_rx=0.3,lanes=n,bps=bps),
      rxless=E(duty=1,extra=ex,lanes=n,bps=bps,rxless=True,nrx=n,latch=lat*n),area=n/bps)
R['multipath']=MP
# ---- tower package
bits=I('stacks')*I('bits')*I('pin')*1e9
W=lambda p:p*1e-12*bits
stack_dB=0.3*I('dies')
def tower(duty=A['change'],**k): return E(duty=duty,latch=lat,extra=k.pop('extra',pd(I('short_mm'))),**k)
TW={}
TW['package_Tbps']=bits/1e12
TW['hbm']=I('hbm_phy')
TW['std_optical']=nrz(A['ones'],A['change'],extra=pd(I('short_mm')))
TW['hg_single']=tower()
TW['hg_perlane']=tower(duty=A['perlane'])
TW['hg_flip']=E(duty=A['flip'],latch=lat,lanes=66/64,extra=pd(I('short_mm')))
TW['combined_literal']=TP['with_holdgate']
TW['combined_lowidle']=TP['with_holdgate_lowidle']
TW['rxless_hg']=tower(rxless=True)
TW['rxless_combined']=TP['with_holdgate_rxless']
TW['native8']=tower(rate=8)
TW['native8_rxless']=tower(rate=8,rxless=True)
best=dict(wpe=0.3,sens=-18,loss=5,tx=0.05,rx=0.2,tune=0.2)
TW['best_parts']=tower(**best)
TW['best_parts_native8']=tower(rate=8,**best)
TW['best_rxless_native8']=E(duty=A['change'],latch=1,rate=8,rxless=True,pdC=1,pdV=0.1,wpe=0.3,loss=5,tx=0.05,tune=0.2)
TW['std_native8']=nrz(A['ones'],A['change'],rate=8,extra=pd(I('short_mm')))
TW['std_native8_rxless']=nrz(A['ones'],A['change'],rate=8,rxless=True,extra=pd(I('short_mm')))
TW['std_best_parts_native8']=nrz(A['ones'],A['change'],rate=8,extra=pd(I('short_mm')),**best)
TW['worst_parts']=tower(wpe=0.1,sens=-10,loss=12,tx=0.3,rx=0.55,tune=3)
TW['rate_sweep']={r:dict(tia=tower(rate=r),rxless=tower(rate=r,rxless=True)) for r in (8,16,32,64)}
core=I('hbm_access')-I('hbm_phy')
TW['total_access']={k:core+TW[k] for k in ('hbm','hg_single','combined_literal','rxless_hg','best_parts_native8')}
TW['watts']={k:W(TW[k]) for k in ('hbm','hg_single','combined_literal','rxless_hg','best_parts_native8')}
f0=E(duty=A['change'],latch=lat,tx=0,rx=0,serdes=0)
TW['breakeven_electronics']=I('hbm_phy')-f0
# in-stack: replacing data TSVs
tsv_C=30e-15; tsv=0.5*tsv_C*0.8**2*I('dies')/2*1e15*A['change']
TW['tsv_fJ']=tsv
TW['instack_optical_fJ']=1000*E(duty=A['change'],latch=lat,extra=stack_dB/2,loss=3,rate=8)
# shaft then edges
TW['shaft_edge']=dict(central_dB=stack_dB,hybrid_dB=stack_dB/3+1.0+0.1*I('dies')*2/3)
# color per layer / shoreline
for pitch in (20,40):
    TW[f'shore_{pitch}']=1000/pitch*I('lane_Gbps')/1000
TW['colors_to_match_ucie']=I('ucie_shore')/TW['shore_20']
TW['shore_12colors']=TW['shore_20']*12
# reach: memory beyond the GPU edge
TW['reach']={mm:dict(copper=copper(mm),hg=tower(extra=pd(mm,I('glass'))),rxless=tower(rxless=True,extra=pd(mm,I('glass')))) for mm in (2,10,25,50,100,150)}
TW['crossover_mm']=bisect(lambda mm:copper(mm)-tower(extra=pd(mm,I('glass'))),2,1000)
TW['crossover_rxless_mm']=bisect(lambda mm:copper(mm)-tower(rxless=True,extra=pd(mm,I('glass'))),2,1000)
# package bandwidth: edge-limited electrical vs area-fed optical
gpu_mm2=1600; edge=2*(40+40)*0.5  # half the perimeter usable for memory
elec_cap=edge*I('ucie_shore')
opt_area=0.25*gpu_mm2
opt_cap=opt_area/(I('tile')*1e-3)**2*I('lane_Gbps')/1000
# heat limit on endpoint layer 1 W/mm2
opt_heat=opt_area*1.0/(TW['hg_single']*1e-12)/1e12
TW['package_cap_Tbps']=dict(electrical_edge=elec_cap,optical_area=opt_cap,optical_heat=opt_heat,optical=min(opt_cap,opt_heat))
# off-package memory pool at 1 m
TW['pool_1m']=dict(copper=copper(1000),cpo=I('cpo'),ocm=I('ocm'),hg=tower(extra=1.0),std_same_parts=nrz(A['ones'],A['change'],extra=1.0))
TW['rxless_breakeven_C_fF']=bisect(lambda c:tower(rxless=True,pdC=c)-TW['hg_single'],1,2000)
TW['rxless_clk_sweep']={c:tower(rxless=True,clk=c) for c in (0.01,0.03,0.1,0.2)}
TW['package_cap_rxless']=min(opt_cap,opt_area/(TW['rxless_hg']*1e-12)/1e12)
# thermal
area=121e-6; Pst=core*1e-12*bits/I('stacks')
def io(p): return p*1e-12*bits/I('stacks')
TH=dict(stack_W=Pst,hbm=stack_rise(Pst+io(I('hbm_phy')),area,12),
 per_layer=stack_rise(Pst+io(TW['hg_single']),area,12),
 hub_top=stack_rise(Pst,area,12),
 two_sided=stack_rise(Pst/2,area,6),hbm_two_sided=stack_rise((Pst+io(I('hbm_phy')))/2,area,6),
 interleaved_every4=stack_rise(Pst/3,area,4),hbm_interleaved=stack_rise((Pst+io(I('hbm_phy')))/3,area,4),
 on_gpu_extra=1000*0.0113)
TW['thermal']=TH
# max width per stack at 45 K rise
def maxw(p,rise=45,n=12,two=False):
    per=(core+p)*1e-12*8e9
    f=(lambda P:stack_rise(P/2,area,n//2)) if two else (lambda P:stack_rise(P,area,n))
    return rise/f(per)
TW['max_width_45K']=dict(hbm=maxw(I('hbm_phy')),hg=maxw(TW['hg_single']),hbm_two=maxw(I('hbm_phy'),two=True),hg_two=maxw(TW['hg_single'],two=True))
TW['sizes']={s:dict(Tbps=s*8/1000,hbm_W=s*8e9*I('hbm_phy')*1e-12,hg_W=s*8e9*TW['hg_single']*1e-12) for s in (2000,2250,2500,2750,3000,8000,16000)}
# latch placement
TW['latch_place']=dict(rx=TW['hg_single'],both=TW['hg_single']+lat*1e-3,hub=TW['hg_single']+1.0/bits*1e12)
TW['tiers']=dict(C=tower(wpe=0.1,rx=0.55,tx=0.3),M=tower(extra=2),P=TW['best_parts'])
R['tower']=TW
# ---- add-ons
AD={}
AD['coating_1dB']=TW['hg_single']-tower(extra=pd(I('short_mm'))-1)
AD['big_laser_wpe25']=tower(wpe=0.25)
AD['converter_pair']=TW['hg_single']+0.1
p_opt=1e-3*10**((I('rx_sens')+I('loss')+I('margin'))/10)
AD['recapture_light']=p_opt*(1-A['ones'])*0.5/(I('lane_Gbps')*1e9)*1e12
AD['heat_reuse']=teg(273+80,273+35,I('ZT'))
AD['shutter_bits']=1e-3*I('lane_Gbps')*1e9
arr=arrivals(10000,0.7,8,burst=1.3)
AD['clog_holdgate']={b:queue(arr,buf=b) for b in (8,32,128,512)}
# doubled HoldGate meeting in middle: redundancy
AD['double_holdgate']=TW['hg_single']+lat*1e-3
# stacked HoldGates: second latch adds nothing to pulse count
AD['stacked_holdgate']=TW['hg_single']+lat*1e-3
# pocket burst: store energy and release
AD['pocket_burst_note']='A pocket store shifts when energy is used; round-trip loss of 5 to 10 percent is added.'
# prism inside HoldGate sampling 1 percent
AD['sample_prism']=TW['hg_single']-tower(extra=pd(I('short_mm'))+0.044)
# one step early gate
AD['early_gate']={l:queue(arr,extra=4,mode='shoulder',look=l) for l in (0,2,4)}
# light plus slower energy path sync
AD['sync_delay_mm_for_1ns']=1e-9*3e8/2*1e3
# acoustic steering
AD['acoustic_switch_ns']=10e-6/4000*1e9
R['addons']=AD
save('001',R)
