import numpy as np, json, math, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
c=299792458.0
def tauQ(Q,lam): return Q/(2*math.pi*c/lam)
def tauL(dbm,n): a=dbm/4.342944819; return n/(a*c)
R={'validation_si3n4_ns':tauQ(4.22e8,1570e-9)*1e9}
media={'gel_0.23dBcm':tauL(23,1.35),'si3n4_Q4.22e8':tauQ(4.22e8,1570e-9),'caf2_Q3e11':tauQ(3e11,1550e-9),
 'laser_written_0.29dBm':tauL(0.29,1.46),'fiber_0.2dBkm':tauL(0.2e-3,1.468)}
R['tau_ns']={k:v*1e9 for k,v in media.items()}
# retained after delay, including 1.3 dB switch in and out for the switched stores
sw=10**(-2*1.3/10)
ret={}
for d in (1e-9,10e-9,100e-9,1e-6,10e-6):
    ret[f'{d*1e9:g}ns']={k:(math.exp(-d/v)*(1 if k.startswith('fiber') else sw)) for k,v in media.items()}
    ret[f'{d*1e9:g}ns']['fiber_length_m']=c/1.468*d
R['retained']=ret
# capacity: a loop of round-trip time T stores T*bitrate bits per color
cap={}
for Lloop in (1e-3,0.1,10):
    T=Lloop*2.0/c
    cap[f'loop_{Lloop}m']=dict(roundtrip_ps=T*1e12,bits_per_color_at_100Gbps=T*100e9)
R['capacity']=cap
# shared tip: one switch for N loops vs N switches, but all loops release together
R['shared_tip']=dict(switches_saved={n:n-1 for n in (3,5,7,12)},independent_release=False)
# loss compensated loop with ASE
h=6.62607015e-34; f=c/1550e-9
ase={}
for comp in (0.9,0.99,0.999):
  for tau0 in (2.02811e-9,351.7e-9):
    Trt=1e-9 if tau0>1e-7 else 0.1e-9
    loss=1-math.exp(-Trt/tau0)
    G=1/(1-comp*loss)  # gain per round trip
    # ASE photons added per round trip in one mode: nsp*(G-1)
    nsp=1.0
    tau=tau0/(1-comp)
    # signal photons 1e4, bandwidth one mode
    nrt=tau/Trt
    # steady accumulation: noise decays at same rate
    noise_photons=nsp*(G-1)/(1-math.exp(-Trt/tau))
    ase[f'comp{comp}_tau0_{tau0*1e9:g}ns']=dict(tau_ns=tau*1e9,roundtrip_ns=Trt*1e9,ase_photons_per_mode=noise_photons,
       snr_dB_for_1e4_photons_after_one_tau=10*math.log10(1e4/math.e/noise_photons))
R['loss_compensated']=ase
# cavity assisted gel cladding: switching swing vs hold
ca={}
for G_ in (0.1,0.01,0.001):
    t=1/(G_/media['gel_0.23dBcm']+(1-G_)/media['si3n4_Q4.22e8'])
    ca[str(G_)]=dict(tau_ns=t*1e9,swing_share=G_)
R['cavity_assisted_using_0.23dBcm']=ca
json.dump(R,open('results.json','w'),indent=1); print(json.dumps(R,indent=1))
