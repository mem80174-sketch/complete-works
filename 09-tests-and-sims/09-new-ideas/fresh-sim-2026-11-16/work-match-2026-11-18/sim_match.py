# -*- coding: utf-8 -*-
"""Can a colour (frequency) of light key an instruction lookup inside the sealed zone?  Uses the saved link loss 8.54 dB and demux 2-4 dB band (CONCEPT 11.2/18.4) and the 16-colour baseline.
All other numbers are (A) public-typical planning values. Worst / middle / best.
Key space = frequency channels x flash/1s-and-0s code bits x bounce (echo-delay) bins. Sound/vibration not modelled: the chip has no acoustic path."""
import numpy as np, json
from math import erfc, sqrt, log10, floor
C=3e8; LAM=1550e-9
def Q(x): return 0.5*erfc(x/sqrt(2))
P={
 "worst":dict(band_THz=4.4,fwhm_GHz=25.0,n_order=1,X_dB=-15.0,sigT_K=2.0,sigfab_GHz=10.0,demux_dB=4.0,thru_dB=0.05,Ptx_dBm=-3.0,sens_dBm=-10.0,lat_fixed_ns=20.0,lat_tune_ns=100e3,spare=0.0,fail=0.04,code_bits=8,bounce_bins=4,bin_ps=100.0,jit_ps=20.0),
 "mid":dict(band_THz=4.4,fwhm_GHz=10.0,n_order=4,X_dB=-25.0,sigT_K=0.2,sigfab_GHz=3.0,demux_dB=3.0,thru_dB=0.02,Ptx_dBm=0.0,sens_dBm=-13.0,lat_fixed_ns=2.0,lat_tune_ns=10e3,spare=0.05,fail=0.01,code_bits=12,bounce_bins=8,bin_ps=50.0,jit_ps=8.0),
 "best":dict(band_THz=9.0,fwhm_GHz=5.0,n_order=8,X_dB=-35.0,sigT_K=0.02,sigfab_GHz=1.0,demux_dB=2.0,thru_dB=0.005,Ptx_dBm=3.0,sens_dBm=-16.0,lat_fixed_ns=0.2,lat_tune_ns=1.0,spare=0.05,fail=0.001,code_bits=16,bounce_bins=16,bin_ps=20.0,jit_ps=2.0)}
LINK_LOSS=8.54  # the saved link loss, dB
DRIFT_GHZ_PER_K=C*80e-12/LAM**2/1e9   # silicon 80 pm/K -> ~10 GHz/K
NEED=[300,2000,20000]   # distinct instruction keys: base ops / with type and modifier variants / across generations (A)
def spacing_for_X(p):
    X=10**(p["X_dB"]/10); n=p["n_order"]
    return (p["fwhm_GHz"]/2)*((1/X-1)**(1/(2*n)))      # response 1/(1+(2d/F)^(2n)) = X
def pgood(n,spare,pf):
    from math import lgamma,exp,log
    k=int(n*spare); tot=0.0
    for i in range(k+1):
        tot+=exp(lgamma(n+1)-lgamma(i+1)-lgamma(n-i+1)+i*log(pf)+(n-i)*log(1-pf))
    return tot
out={"drift_GHz_per_K":DRIFT_GHZ_PER_K,"cases":{}}
for case,p in P.items:
    sig_tot=sqrt((p["sigT_K"]*DRIFT_GHZ_PER_K)**2+p["sigfab_GHz"]**2)
    sp_X=spacing_for_X(p)
    sp_drift=2*6.0*sig_tot            # half spacing >= 6 sigma  (error ~2e-9)
    spacing=max(sp_X,sp_drift)
    Nmax=int(floor(p["band_THz"]*1000/spacing)); Nuse=int(Nmax*(1-p["spare"]))
    def det(N):
        sp=min(p["band_THz"]*1000/N, 1e9) if N>Nuse else spacing   # more channels than the band allows at the safe spacing: squeeze
        sp=min(sp,spacing) if N>Nuse else spacing
        Xa=1/(1+(2*sp/p["fwhm_GHz"])**(2*p["n_order"])); a=sqrt(Xa)
        margin=p["Ptx_dBm"]-LINK_LOSS-p["demux_dB"]-p["thru_dB"]*N-p["sens_dBm"]
        Qn=7.0*10**(margin/20)
        Qe=1/(1/Qn+2*a)
        ber=Q(Qe); chan_err=min(1.0,2*ber)
        pdrift=erfc((sp/2)/(sqrt(2)*sig_tot))
        return margin,Qe,ber,min(1.0,chan_err+pdrift),pdrift
    rows={}
    for N in sorted(set([16,64,256,1024,Nuse])):
        mg,Qe,ber,err,pd=det(N); rows[N]=dict(margin_dB=round(mg,2),Q=round(Qe,2),ber=ber,lookup_err=err,squeezed=bool(N>Nuse))
    # key space with the other carriers
    bins=p["bounce_bins"]; bin_err=erfc((p["bin_ps"]/2)/(sqrt(2)*p["jit_ps"]))
    mg,Qe,ber,err,pd=det(Nuse)
    code_err=1-(1-ber)**p["code_bits"]
    freq_only=Nuse; with_bounce=Nuse*bins; with_code=Nuse*(2**p["code_bits"]); with_all=Nuse*bins*(2**p["code_bits"])
    key_err_all=1-(1-err)*(1-bin_err)*(1-code_err)
    cover={f"{n}":dict(freq_only=min(1.0,freq_only/n),freq_x_bounce=min(1.0,with_bounce/n),freq_x_bounce_x_code=min(1.0,with_all/n)) for n in NEED}
    # translation time for 1e6 static instructions
    t_fixed=1e6*p["lat_fixed_ns"]*1e-9; t_tune=1e6*p["lat_tune_ns"]*1e-9
    out["cases"][case]=dict(params=p,sigma_total_GHz=sig_tot,spacing_GHz=spacing,spacing_from_crosstalk=sp_X,spacing_from_drift=sp_drift,
        N_max=Nmax,N_used_after_spares=Nuse,p_spare_ok=pgood(Nmax,p["spare"],p["fail"]) if p["spare"]>0 else pgood(Nmax,0.0,p["fail"]),
        rows={str(k):v for k,v in rows.items},bounce_bin_err=bin_err,code_err=code_err,key_space=dict(freq_only=freq_only,with_bounce=with_bounce,with_code=with_code,with_all=with_all),
        key_err_all=key_err_all,coverage=cover,latency_fixed_ns=p["lat_fixed_ns"],latency_tunable_ns=p["lat_tune_ns"],translate_1e6_instr_s_fixed=t_fixed,translate_1e6_instr_s_tunable=t_tune)
    print(case,'sigma %.1f GHz spacing %.1f (X %.1f, drift %.1f) Nmax %d Nuse %d'%(sig_tot,spacing,sp_X,sp_drift,Nmax,Nuse))
    print('  rows',{k:(v['margin_dB'],'%.1e'%v['lookup_err'],'sq' if v['squeezed'] else '') for k,v in rows.items}, 'bin_err %.1e code_err %.1e keyerr %.1e'%(bin_err,code_err,key_err_all))
    print('  coverage',{n:{k:round(x,3) for k,x in c.items} for n,c in cover.items},'tx1e6 fixed %.3g s tunable %.3g s'%(t_fixed,t_tune), 'p_spare_ok %.4f'%out["cases"][case]["p_spare_ok"])
json.dump(out,open('sim_match.json','w'),indent=1)
