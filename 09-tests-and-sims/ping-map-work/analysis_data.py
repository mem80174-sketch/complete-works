import numpy as np, json, math, re
from scipy.ndimage import uniform_filter1d
from scipy import signal
from scipy.io import wavfile
from common import *
from sched import schedule
D={}
# ---- sources with real positions
psr=json.load(open('psr_raw.json'))
def hms(s): h,m,sec=map(float,s.split(':')); return 15*(h+m/60+sec/3600)
def dms(s):
    sg=-1 if s.strip().startswith('-') else 1; d,m,sec=map(float,s.strip().lstrip('+-').split(':')); return sg*(d+m/60+sec/3600)
src=[]
def add(name,ra,dec,d_pc,dlo,dhi,dsrc,possrc,voice,notes=''):
    src.append(dict(name=name,ra_deg=ra,dec_deg=dec,dist_pc=d_pc,dist_lo_pc=dlo,dist_hi_pc=dhi,dist_source=dsrc,pos_source=possrc,voice=voice,notes=notes))
p=psr['Crab (B0531+21)']; add('Crab pulsar PSR B0531+21',hms(p['RAJ'][0][0]),dms(p['DECJ'][0][0]),2000,1500,2500,'ATNF v2.9.0 DIST_A 2.0 kpc (range 1.5-2.5 kpc; key tri68)','ATNF v2.9.0 RAJ/DECJ (catalogue reference key lvk+23)','Crab Pulsar rotation 29.947 Hz (x2^2 = 119.788 Hz)')
p=psr['Vela (B0833-45)']; add('Vela pulsar PSR B0833-45',hms(p['RAJ'][0][0]),dms(p['DECJ'][0][0]),280,None,None,'ATNF v2.9.0 DIST_A 0.28 kpc (key vwc+12); catalogue parallax PX = 3.5 mas (key dlrm03)','ATNF v2.9.0 RAJ/DECJ (key dlrm03)','Vela rotation about 11.2 Hz (x2^3 = 89.6 Hz)')
p=psr['PSR J1748-2446ad']; add('PSR J1748-2446ad (Terzan 5)',hms(p['RAJ'][0][0]),dms(p['DECJ'][0][0]),6620,6620-150,6620+150,'ATNF v2.9.0 DIST_A 6.62 +/- 0.15 kpc (key bv21)','ATNF v2.9.0 RAJ/DECJ (key clge02)','PSR J1748-2446ad rotation 716.356 Hz (x2^0)')
# B1937+21 ecliptic -> equatorial (J2000 obliquity 84381.406")
lam=math.radians(301.973244511); bet=math.radians(42.296752229); eps=math.radians(84381.406/3600)
sd=math.sin(bet)*math.cos(eps)+math.cos(bet)*math.sin(eps)*math.sin(lam); dec=math.degrees(math.asin(sd))
ra=math.degrees(math.atan2(math.sin(lam)*math.cos(eps)-math.tan(bet)*math.sin(eps),math.cos(lam)))%360
add('PSR B1937+21',ra,dec,3500,3500-900,3500+900,'ATNF v2.9.0 DIST_A 3.5 kpc (key dcl+16)','ATNF v2.9.0 ELONG/ELAT 301.973245, 42.296752 (key rsc+21), converted here to RA/Dec with the J2000 obliquity','PSR B1937+21 rotation about 642 Hz (x2^0)','distance error bar not given in the catalogue row; shown without an error bar')
src[-1]['dist_lo_pc']=None; src[-1]['dist_hi_pc']=None
D['b1937_check_ra_hms']=(ra/15,dec)
add('Kepler-223 (4 planets, 3:4:3:2 chain)',298.3183909,47.2794824,1859.71,1859.71-111.045,1859.71+111.045,'NASA Exoplanet Archive, Planetary Systems table, sy_dist = 1859.71 +/- 111.05 pc (queried 2026-12-05)','NASA Exoplanet Archive ra, dec','Kepler-223 adjacent period ratios 4:3 and 3:2 (Mills et al. 2016)')
add('NGC 1275 (centre of the Perseus cluster)',49.9506671,41.5116961,None,None,None,'redshift z = 0.017559 +/- 0.000037 (NED, helio. velocity 5264 +/- 11 km/s)','NED, J2000 03h19m48.1601s +41d30m42.106s','Perseus cluster black-hole pressure wave (Chandra 2003): about 1 cycle per 3.0e14 s, x2^55 = 120.096 Hz')
src[-1]['z']=0.017559
add('M42, Orion Nebula',(5+35/60+17.3/3600)*15,-(5+23/60+28/3600),388,383,393,'388 +/- 5 pc (Kounkel et al. 2017, ApJ 834, 142, VLBA parallaxes of Orion Nebula Cluster stars)','approximate J2000 05h35m17.3s -05d23m28s (catalogue value to about 1 arcmin; nebula is 65 x 60 arcmin across)','Hydrogen-alpha, H-beta and O III peaking filters on the 60 s compose (M42 relative line weights)')
add('GW150914 (binary black-hole merger)',None,None,410e6,230e6,570e6,'luminosity distance 410 +160/-180 Mpc, z = 0.09 +0.03/-0.04 (Abbott et al. 2016, PRL 116, 061102)','NO POINT: 90% credible region about 600 deg^2 (mostly an arc in the southern sky); no single RA/Dec is plotted','GW150914 chirp 35 to 150 Hz (schematic sweep in the symphony)')
D['sources']=src
D['not_on_sky']=[
 dict(name='Sun (p-mode envelope peak, 3.10 mHz)',why='the Sun is at the origin of the map; no sky position',voice='101.581 Hz (x2^15)'),
 dict(name='Earth hum and normal modes (0S0, 0S2, 2-7 mHz)',why='inside Earth; no sky position',voice='131.072, 114.688, 106.784, 81.081 Hz'),
 dict(name='Schumann resonances 7.83-33.8 Hz',why='Earth-ionosphere cavity; no sky position',voice='125.28, 114.4, 83.2, 109.2, 135.2 Hz'),
 dict(name='Moon (Apollo 12 impact record, 1969-11-20 22:17:17.7 UTC)',why='Moon at 3.844e8 m mean distance; moves on the sky, no fixed RA/Dec',voice='Moon-song, real seismic record sped up 270x'),
 dict(name='CMB acoustic peaks (Planck 2018 TT ell = 220.6, 538.1, 809.8)',why='all-sky field; multipoles are not hertz, not a point source',voice='93.12, 113.57, 85.46 Hz via ratios on 5.82 Hz'),
 dict(name='HI 21 cm line (1,420,405,751.768 Hz) and Cs-133 line',why='laboratory/atomic frequencies, no position',voice='5418.42 and 4383.39 Hz'),
 dict(name='Kepler-223 ratios',why='see on-sky point; the ratio itself has no position',voice='124.16, 139.68 Hz'),
 dict(name='BAO sound horizon (mock twin): comoving scale 147.05 Mpc',why='a length scale, not a place; the BAO-REWIND track sonifies a MOCK power spectrum and a MOCK density box',voice='320.305 Hz note; BAO-REWIND 110-880 Hz'),
 dict(name='Constants and chosen tones (5.82 Hz tonic, 528 Hz, Fibonacci integers, 15/16 Hz)',why='musical choices, no position',voice='various'),
]
# ---- ping schedule from code
s=schedule(); D['schedule']=dict(perc2000=[(h['t'],h['accent']) for h in s['perc2000']],mist3500=[h['t'] for h in s['mist3500']],decay1200=s['decay1200'],bubbles={str(k):v for k,v in s['bubbles'].items()})
D['ping_Hz']=0.00309*2**9; D['canon_delay_s']=60/((1+5**.5)/2)
# ---- BAO twin
z=np.load('/workspace/legal/09-new-ideas/full-run-/step4/crystal-hyperlink-/PUBLIC-SONG/digital-twins/twin-results/bao_rewind_arrays.npz')
k,Ppre,Ppost,z20,z20i=z['k'],z['Ppre'],z['Ppost'],z['z20'],z['z20inj']
sm=lambda P: uniform_filter1d(np.log(P),15,mode='nearest'); wig=lambda P: np.exp(np.log(P)-sm(P))
wpre,wpost=wig(Ppre),wig(Ppost)
f=110*(880/110)**((np.log(k)-np.log(k[0]))/(np.log(k[-1])-np.log(k[0])))
tm=np.linspace(0,1,9)[:,None]; Wrew=(1-tm)*wpre[None,:]+tm*wpost[None,:]
def drop(w): 
    a=w-0.85; return dict(frac_modes_below_threshold=float((a<0).mean()),mean_neg_part=float(np.mean(np.minimum(a,0))),n=int(a.size),n_below=int((a<0).sum()))
D['bao']=dict(k=k.tolist(),f_Hz=f.tolist(),wpre=wpre.tolist(),wpost=wpost.tolist(),drop_pre=drop(wpre),drop_post=drop(wpost),drop_rewind_grid=drop(Wrew),
  peaks_post=[dict(k=float(k[i]),f_Hz=float(f[i]),w=float(wpost[i])) for i in signal.find_peaks(wpost)[0]],
  peaks_pre=[dict(k=float(k[i]),f_Hz=float(f[i]),w=float(wpre[i])) for i in signal.find_peaks(wpre)[0]])
sl=z20i[48]; row=np.abs(sl).mean(axis=0); rown=(row-row.min())/(np.ptp(row)+1e-9)
# scan pulses
fs=44100; t=np.arange(int(4*fs))/fs; env=np.interp(t/4,np.linspace(0,1,len(rown)),rown); gate=(np.sin(2*np.pi*4*t)>0)
on=np.where(np.diff(gate.astype(int))==1)[0]/fs; 
pulses=[]
for i,t0 in enumerate(on):
    seg=(t>=t0)&(t<t0+0.125); pulses.append(dict(t=float(18+t0),f_Hz=float(220+440*env[seg].mean())))
D['bao']['scan_pulses']=pulses
neg=sl<0; D['bao']['residual_slice']=dict(frac_negative_pixels=float(neg.mean()),mean_z=float(sl.mean()),sum_abs_negative_over_sum_abs=float(np.abs(sl[neg]).sum()/np.abs(sl).sum()),n_pixels=int(sl.size),note='the scan reads |z| of this slice, so negative z is folded onto positive z in the sound')
D['bao']['tmap']='k 0.023-0.35 h/Mpc -> 110-880 Hz (log), glide 1.0->0.5 over 0-8 s, hold 8-10 s, replay 0.5->1.0 over 10-18 s, scan 18-22 s'
D['bao']['k_range']=[float(k[0]),float(k[-1])]
# ---- residuals
V=json.load(open(MUS+'PUBLIC-VOICES.json'))['voices']
res=[]
for v in V:
    fa=v['audible_Hz']
    if not fa: continue
    n=12*math.log2(fa/440.0); nr=round(n); cents=(n-nr)*100
    note=['A','A#','B','C','C#','D','D#','E','F','F#','G','G#'][(nr)%12]+str(4+ (nr+9)//12)
    res.append(dict(name=v['name'],audible_Hz=fa,nearest_ET_note=note,nearest_ET_Hz=440*2**(nr/12),cents=cents,polarity=v['polarity']))
D['et_residuals']=res
psi=(5**.5-1)/2; fibs=[1,1,2,3,5,8,13,21,34,55,89,144,233,377,610,987,1597]
conj=[]
for F in [55,89,144,233,377,610,987,1597]:
    g=F*psi; nearest=min(fibs,key=lambda q:abs(q-g)); conj.append(dict(fib=F,conj_Hz=g,nearest_fib=nearest,resid_Hz=g-nearest,resid_cents=1200*math.log2(g/nearest)))
D['fib_conj']=conj
P=json.load(open(MUS+'MUSICAL-EQUATION-PARAMS.json'))
sg=[(v['name'],v['f'],v['s'],v['A']) for v in P['voices']]
D['polarity']=dict(voices=[dict(name=a,f=b,s=c,A=d) for a,b,c,d in sg],sum_A_pos=sum(d for a,b,c,d in sg if c>0),sum_A_neg=sum(d for a,b,c,d in sg if c<0),net_signed_A=sum(c*d for a,b,c,d in sg),n_pos=sum(1 for x in sg if x[2]>0),n_neg=sum(1 for x in sg if x[2]<0))
# mp3 vs wav residual (compose)
L='/workspace/legal/09-new-ideas/full-run-/step4/crystal-hyperlink-/PUBLIC-SONG/PUBLIC-COMPOSE-EQUATION-.wav'
sr,xw=wavfile.read(L); xw=xw/32768.0; sr2,xm=load('PUBLIC-COMPOSE-EQUATION'); n=min(len(xw),len(xm)); r=xm[:n]-xw[:n]
D['mp3_vs_wav_compose']=dict(resid_rms_dBFS=float(20*np.log10(np.sqrt(np.mean(r**2)))),signal_rms_dBFS=float(20*np.log10(np.sqrt(np.mean(xw[:n]**2)))),SNR_dB=float(20*np.log10(np.sqrt(np.mean(xw[:n]**2))/np.sqrt(np.mean(r**2)))))
D['quantization_documented']=dict(rms_residual=8.808883434393506e-06,mix_rms=0.08496232577808426,source='SONG-GUIDE.md section 7 (residual line search)')
json.dump(D,open('analysis_data.json','w'),indent=1,default=float)
print(json.dumps({k:D[k] for k in ['mp3_vs_wav_compose','polarity']},indent=0,default=float)[:900])
print([ (s['name'],round(s['ra_deg'],3) if s['ra_deg'] else None,round(s['dec_deg'],3) if s['dec_deg'] else None) for s in src])
print(D['bao']['drop_pre'],D['bao']['drop_post'],D['bao']['residual_slice']); print(len(pulses),pulses[:3]); print(conj[:3]); print(sorted(res,key=lambda r:-abs(r['cents']))[:3])
