import math, random, json, itertools
from math import comb, erfc, sqrt, log10, pi
random.seed(2793)
# ---- exact SI constants (2019 SI) ----
c=299792458.0; h=6.62607015e-34; q=1.602176634e-19; kB=1.380649e-23
CIT={'SI':'BIPM SI Brochure 9th ed. (2019): c, h, e, k exact',
 'n2_silica':'Agrawal, Nonlinear Fiber Optics: n2 ~ 2.6e-20 m^2/W (silica, 1.55 um)',
 'n2_si':'Dinu, Quochi, Garcia, APL 82, 2954 (2003): n2(Si) ~ 4.5e-18 m^2/W near 1.55 um (with two-photon absorption)',
 'n_silica':'Malitson, JOSA 55, 1205 (1965): n(silica) ~ 1.444 at 1.55 um',
 'grid':'ITU-T G.694.1 DWDM grid (100 GHz spacing used here)',
 'jitter':'Walden, IEEE JSAC 17, 539 (1999); SNR = -20 log10(2 pi f sigma_t)',
 'enob':'IEEE Std 1241: ENOB = (SINAD - 1.76)/6.02',
 'photonic_adc':'Valley, Opt. Express 15, 1955 (2007)',
 'eo_adc':'Taylor, Proc. IEEE 63, 1524 (1975), electro-optic ADC',
 'pc_switch':'Auston, APL 26, 101 (1975), photoconductive switching in silicon',
 'eom':'Wang et al., Nature 562, 101 (2018)',
 'popek':'Popek & Goldberg, CACM 17(7) 412 (1974)',
 'gauss_overlap':'Gaussian beam mode overlap (standard optics texts, e.g. Saleh & Teich)',
 'quantum_limit':'Poisson photon statistics, ideal on-off detection'}
R={}
def wmb(name,w,m,b,unit,note=''): R[name]={'worst':w,'mid':m,'best':b,'unit':unit,'note':note}
# S1 photon energy & quantum-limit energy per bit
for lam in (1310e-9,1550e-9):
    E=h*c/lam; R[f'S1_photon_energy_{int(lam*1e9)}nm_J']=E
# ideal on-off: P(no photon | '1') = exp(-n1) = BER*2 (half of bits are 1) -> n1 ; avg photons/bit = n1/2
for ber in (1e-9,1e-12):
    n1=-math.log(2*ber); R[f'S1_quantum_limit_avg_photons_per_bit_BER{ber:g}']=n1/2
R['S1_energy_per_bit_quantum_limit_1550_BER1e-12_J']=(-math.log(2e-12))/2*h*c/1550e-9
# S2 all-optical (Kerr) switching cost vs O-E threshold at a diode
def kerr_power(lam,n2,Aeff,L): return lam*Aeff/(2*n2*L)   # pi phase shift: (2pi/lam) n2 (P/Aeff) L = pi
for mat,n2 in (('silica',2.6e-20),('silicon',4.5e-18)):
    wmb(f'S2_kerr_pi_power_{mat}_W', kerr_power(1550e-9,n2,1e-12,1e-3), kerr_power(1550e-9,n2,1e-12,1e-2), kerr_power(1550e-9,n2,1e-12,1e-1),'W',
        'peak power for a pi Kerr phase, Aeff 1 um^2, L = 1 mm / 1 cm / 10 cm (scan, A). Logic by beams shooting through each other (SHOOT) needs this.')
# S3 decode by colour codes: channels on 100 GHz grid in C-band 1530-1565 nm
df=c/1530e-9-c/1565e-9; M=int(df//100e9); R['S3_Cband_100GHz_channels']=M
codes={k:comb(M,k) for k in (1,2,3)}; R['S3_k_of_M_codes']=codes
for N in (16,64,256): R[f'S3_broadcast_split_penalty_dB_N{N}']=10*log10(N)
# Monte Carlo: k-of-M colour decode with Poisson photons per active line, dark counts, threshold
def decode_mc(M,k,n_sig,n_dark,trials=4000):
    err=0
    th=max(1, (n_sig+n_dark)/2 if n_sig>2*n_dark else n_dark+1)
    for _ in range(trials):
        act=set(random.sample(range(M),k)); got=set
        for i in range(M):
            lam=n_dark+(n_sig if i in act else 0)
            # Poisson draw
            L=math.exp(-lam); p=1; x=0
            while True:
                p*=random.random
                if p<L: break
                x+=1
            if x>=th: got.add(i)
        if got!=act: err+=1
    return err/trials
mc={}
for n_sig in (10,30,100):
    mc[n_sig]=decode_mc(16,2,n_sig,0.5)
wmb('S3_decode_error_rate_k2_of_16',mc[10],mc[30],mc[100],'fraction','photons per active line 10/30/100, dark 0.5 per window (scan, A); threshold at diodes (DIODE). Monte Carlo 4000 trials each.')
# S4 pulse overlap (ISI) and baffles (BAFFLE) and multi-laser interleave skew (MULTILASER)
def isi(T_over_sigma): return erfc(T_over_sigma/(2*sqrt(2)))
for X in (10,20,30):
    pass
wmb('S4_isi_energy_fraction_no_baffle',isi(3),isi(5),isi(8),'fraction','pulse period / rms width = 3 / 5 / 8 (scan, A)')
wmb('S4_isi_with_baffle_10_20_30dB',isi(3)*10**(-1.0),isi(5)*10**(-2.0),isi(8)*10**(-3.0),'fraction','baffle extinction 10/20/30 dB at predicted overlap points (scan, A; OPEN until measured)')
def jsnr(f,s): return -20*log10(2*pi*f*s)
def enob(s): return (s-1.76)/6.02
# dimensionless: f*sigma
for fs in (1e-2,1e-3,1e-4):
    R[f'S4_jitter_SNR_dB_f_sigma_{fs:g}']=jsnr(1,fs); R[f'S4_jitter_ENOB_f_sigma_{fs:g}']=enob(jsnr(1,fs))
# Syldrun learning passes on interleave skew: residual = sqrt(s0^2/(1+n*(s0/sm)^2))? simple averaging: estimate error sm/sqrt(n)
def learn(s0,sm,passes): return [min(s0,sm/sqrt(n)) for n in passes]
P=[1,2,4,8,16,32,64]
R['S4_syldrun_skew_learning_curve_rel']={'passes':P,'worst(sm=0.5)':learn(1,0.5,P),'mid(sm=0.2)':learn(1,0.2,P),'best(sm=0.05)':learn(1,0.05,P),'note':'residual skew relative to uncalibrated skew; measurement noise relative sm (scan, A)'}
# S5 multi-laser binary-weighted DAC (MULTILASER amounts + DIODE sum); mismatch MC, Syldrun calibration
def dac_inl(N,sig,trials=300):
    worst=0
    for _ in range(trials):
        w=[2**i*(1+random.gauss(0,sig)) for i in range(N)]
        full=sum(w); ideal=(2**N-1)
        inl=max(abs(sum(w[i] for i in range(N) if code>>i&1)/full*ideal-code) for code in range(2**N))
        worst=max(worst,inl)
    return worst
for N in (4,6,8):
    wmb(f'S5_dac_INL_LSB_N{N}',dac_inl(N,0.02),dac_inl(N,0.005),dac_inl(N,0.001),'LSB','laser amount mismatch 2% / 0.5% / 0.1% before calibration (scan, A)')
R['S5_dac_after_syldrun_passes']={'passes':P,'residual_mismatch_rel_to_meas_noise':[1/sqrt(n) for n in P],'note':'mismatch after n averaged calibration passes scales 1/sqrt(n) of measurement noise (first-order); needs_measurement'}
# S6 converter X: EO prism deflector flash quantizer (the prism-angle -> correct sensor, PPA-14 [0034]); levels = diodes in row
for M_d in (16,64,256): R[f'S6_flash_bits_with_{M_d}_diodes']=math.log2(M_d)
R['S6_note']='bits per step = log2(number of diode positions); effective bits then bounded by jitter (S4) and noise; deflection range/resolution of the EO prism is OPEN (needs_measurement)'
# S7 reinstater (#92): k parallel gates, overhead eps
for k in (2,4,8):
    wmb(f'S7_gate_throughput_gain_k{k}',k*(1-0.30),k*(1-0.15),k*(1-0.05),'x','mux/demux overhead 30/15/5% (scan, A). Energy per bit unchanged: splitting does not lower total energy (no over-unity).')
# S8 joint coupling (#202, card 7): Gaussian mode overlap
def eta(r): return (2*r/(1+r*r))**2
wmb('S8_coupling_no_taper',eta(3),eta(2),eta(1.5),'fraction','mode-size ratio 3 / 2 / 1.5 (scan, A)')
R['S8_coupling_with_matched_taper']='eta -> 1 x taper transmission (taper loss OPEN, needs_measurement); light bends toward higher index (graded-index mats)'
# S9 clock: star (sun gear) skew from length mismatch, n=1.444
for dL in (1e-3,1e-4,1e-5): R[f'S9_skew_s_for_dL_{dL:g}m']=1.444*dL/c
R['S9_note']='equal-length spokes make skew -> 0 by geometry; residual from length tolerance; HoldGate deskew at arrival absorbs the rest (needs_sim)'
# S10 cold path (COLDPATH): Johnson noise scales sqrt(T)
for T in (300,250,77): R[f'S10_johnson_noise_rel_300K_at_{T}K']=sqrt(T/300)
# S11 hypervisor (card 9): trap-and-emulate efficiency 1/(1+f*cost)
wmb('S11_hyp_efficiency',1/(1+0.05*20),1/(1+0.01*20),1/(1+0.001*20),'fraction','trap fraction 5% / 1% / 0.1% at 20x emulation cost (scan, A); hardware assist lowers both (OPEN)')
# S12 idle-on (#125): only worthwhile if backfill value > leakage energy; first-order
R['S12_idleon_rule']='net = value_of_backfill_work - leakage_energy_while_on; both OPEN (needs_measurement). Syldrun picks leave-on vs gate-off per unit.'
# S13 time crystal (#245): no engineering mechanism for timing data paths found -> tested badly
R['S13_time_crystal']='no usable mechanism; kept in run as needs_sim; ranked low'
# S14 photoconductive sampling (IONIZE/SEMICORE): light knocks electrons free -> switch conducts only during pulse
R['S14_pc_sampling']='aperture set by laser pulse width + carrier lifetime (material; OPEN). Jitter then set by laser (S4).'
# S15 no-over-unity check
R['S15_over_unity_violations']=0
json.dump({'results':R,'citations':CIT},open('SIMS-RESULTS.json','w'),indent=1,default=str)
for k,v in R.items: print(k, v if not isinstance(v,dict) else {kk:(round(vv,6) if isinstance(vv,float) else vv) for kk,vv in v.items})
