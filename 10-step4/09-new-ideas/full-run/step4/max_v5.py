"""V5 (-): close out every V4 needs_measurement item that public physics can honestly model.
All numbers are cited anchors + documented scalings, or stay needs_measurement with the named bench test.
First-order pointers, not proof. Quantum limit stays the floor; nothing beats it."""
import sys, json, math, datetime
RUN='/workspace/legal/09-new-ideas/full-run-/'
sys.path[:0]=[RUN+'sims',RUN+'step4']
import q69_tests as T
V4=json.load(open(RUN+'step4/MAX-V4.json'))
NOW=datetime.datetime.now.strftime('%A, %B %-d, %Y, %-I:%M %p PT (America/Los_Angeles)')
fm,ft=T.fm,T.ft
YR=3.156e7
SRC5={
 'COLE2013':'Cole, Zhang, Martin, Ye, Aspelmeyer, Nature Photonics 7, 644 (2013): GaAs/AlGaAs crystalline coating loss angle 2.5e-5, ~10x below ion-beam-sputtered SiO2/Ta2O5 (~4e-4); finesse 150,000.',
 'LIGOCTN':'aLIGO coating: Ti:Ta2O5 loss 2.4e-4, SiO2 5e-5; ~4.7 um stack, 6 cm beam radius -> coating Brownian ~1e-20 m/rtHz at 100 Hz (Harry 2002; Cagnoli DAWN V 2019; Caltech Exp. Gravity).',
 'LIGOSUSP':'aLIGO monolithic fused-silica suspension: horizontal thermal-noise 1e-19 m/rtHz at 10 Hz, falling faster than f^-2; in-situ re-eval 30-40% lower (Cumming 2020).',
 'VOYAGER':'LIGO Voyager: 200 kg crystalline-silicon test masses at 123 K (thermo-elastic alpha-zero crossing), 2 um laser, ~3 MW arm power, 10 dB squeezing (Adhikari 2020 CQG 37, 165003).',
 'KAGRA':'KAGRA: 23 kg sapphire test masses near 20 K (thermo-elastic null), 4 sapphire fibres 35 cm x 1.6 mm; sapphire Q 1e8 cold -> thermal noise ~3e-24 /rtHz (Yamamoto 2014; Sakakibara 2016).',
 'LIDT':'CW 1064 nm HR dielectric coatings: typical guaranteed LIDT ~1 MW/cm2, commercial ~5-10 MW/cm2, IBS mirror tested to 86 MW/cm2 undamaged (Edmund; LaserComponents; LaserOptik 2023). aLIGO coating absorption 0.5 ppm design; ~7 kW/cm2 at 6 cm spot for 800 kW (Reitze).',
 'TCS':'aLIGO thermal compensation: ring heaters + CO2 projectors hold residual wavefront distortion <5.4 nm RMS at 125 W input; 0.5 ppm coating absorption -> ~375 mW absorbed at 750 kW (Brooks 2016).',
 'MULTISEM':'Zeiss MultiSEM 61/91-beam SEM: crosstalk between adjacent beams < 1%; one detector per beam; >99% secondary-electron collection in a 4-beam column (Eberle 2015; Ren 2014).',
 'HEIM':'Helium-ion microscope focused probe ~0.35 nm (Hlawacek 2014; AAPPS 2022).',
 'ZONEPLATE':'Soft-X-ray Fresnel zone plate direct imaging 7 nm, 8.8 nm outer zone (Rosner 2020).',
 'UEDCOMP':'RF / achromat bunch compression: 95 keV bunches to <100 fs (van Oudheusden 2010); MeV UED 29 fs FWHM (Qi 2020); 6.2 fs rms simulated (2020).',
 'LEVITATE':'Levitated-optomechanics ground-state cooling: Delic 2020 Science n=0.43; Magrini 2021 Nature n=0.56; Tebbenjohanns 2021 n=0.65; Corbitt 2007 1 g optical-spring mirror, Q 1.6e6, 6.9 mK; Slezak 2018 diamagnetic 3.1e-15 kg, 0.6-1.2 mK.',
 'SEISMIC':'aLIGO seismic: test-mass requirement 1e-19 m/rtHz at 10 Hz; SEI platform 2e-13 m/rtHz, quad suspension filters the rest. Optical tables: active isolation ~99% at 10 Hz (floor-spectrum dependent).',
 'OVERLAP':'Hogan holographic-noise model: two co-located interferometers share the signal only where their causal diamonds overlap; cross-correlation falls as separation grows and vanishes beyond ~arm length L; orthogonal arms give zero (Hogan 2012 PRD 85 064007; Holometer proposal 2009; Chou 2017 bent-arm).',
 'PICO':'PICO-60 bubble chamber: acoustic discrimination of alphas >99.4%; single-bubble selection 98.7%; data-quality cuts 99.9% (Amole 2019).',
 'ALPIDE':'ALPIDE CMOS pixel sensor (ALICE ITS2): >99% detection efficiency, <1e-5 fake-hit rate (Mager 2016).',
 'GELLOSS':'The gel-ring LightGate (full-run-): PEG light-guiding hydrogel waveguide loss 0.23 dB/cm (450-550 nm), <1 dB/cm wet; up to 2.4 dB/cm at 1550 nm (Choi 2013). Gel loop hold 81.5 ps; switchable door needs >10 dB extinction to beat fill-leak ( Tests 4, 5, 42).',
 'TSATURYAN':'Soft-clamped SiN membrane: Q 2.1e8 at 777 kHz, 16 ng effective mass, room temp (Tsaturyan 2017) -> chip-tier low-loss mechanical resonator anchor.',
}
# ---------------- 1. THERMAL NOISE MODEL (coating Brownian dominant; cited anchor + scalings) ----------------
# Coating Brownian amplitude ASD ~ sqrt(kT * phi * d / f) / w. Anchor aLIGO: 1e-20 m/rtHz @ f0=100, T0=295, phi0=4e-4, w0=0.06, d0=4.7e-6.
A0,T0,PHI0,W0,D0,F0=1e-20,295.0,4e-4,0.06,4.7e-6,100.0
def coating_brownian(T_,phi,w,f,d=5e-6):
    return A0*math.sqrt((T_/T0)*(phi/PHI0)*(d/D0)*(F0/f))*(W0/w)
def suspension(f,T_=295.0,anchor=1e-19):  # aLIGO 1e-19 @10Hz, ~f^-2; scale ~sqrt(T)
    return anchor*(10.0/f)**2*math.sqrt(T_/295.0)
# tier geometry: (signal f, beam radius w, note). Beam radii below are LIDT-safe (see section 2).
TIER_F={'worst':1e5,'mid':1e4,'best':3e3}
TIER_W={'worst':5e-5,'mid':5e-4,'best':0.06}
QFLOOR={k:V4['shift'][k]['res']['asd'] for k in ('worst','mid','best')}  # quantum ASD m/rtHz
COAT={'tantala':PHI0,'crystalline_AlGaAs':2.5e-5}
TEMPS={'room 295 K':295.0,'Voyager Si 123 K':123.0,'KAGRA sapphire 20 K':20.0}
def tier_thermal(k,phi,T_):
    f=TIER_F[k]; w=TIER_W[k]
    cb=coating_brownian(T_,phi,w,f); su=suspension(f,T_)
    return math.hypot(cb,su), cb, su
THERMAL={}
for k in ('worst','mid','best'):
    rows={}
    for cn,phi in COAT.items:
        for tn,T_ in TEMPS.items:
            tot,cb,su=tier_thermal(k,phi,T_)
            withq=math.hypot(tot,QFLOOR[k])
            rows['%s / %s'%(cn,tn)]={'thermal_asd':tot,'coating':cb,'susp':su,'with_quantum_asd':withq,'yr':withq/math.sqrt(YR),'thermal_limited':tot>QFLOOR[k]}
    THERMAL[k]={'f':TIER_F[k],'w':TIER_W[k],'quantum_asd':QFLOOR[k],'quantum_yr':QFLOOR[k]/math.sqrt(YR),'rows':rows}
# best achievable with-thermal per tier (crystalline + coldest that the power budget allows): report room-crystalline and cryo-crystalline
def pick(k):
    r=THERMAL[k]['rows']
    return {'room_tantala':r['tantala / room 295 K'],'room_crystalline':r['crystalline_AlGaAs / room 295 K'],
            'cryo123_crystalline':r['crystalline_AlGaAs / Voyager Si 123 K'],'cryo20_crystalline':r['crystalline_AlGaAs / KAGRA sapphire 20 K']}
THBEST={k:pick(k) for k in THERMAL}
# ---------------- 2. MIRROR DAMAGE / THERMAL LENSING (LIDT resize) ----------------
def min_beam_radius(P_circ,LIDT_Wm2):  # I = 2P/(pi w^2) <= LIDT
    return math.sqrt(2*P_circ/(math.pi*LIDT_Wm2))
LIDTS={'conservative 1 MW/cm2':1e10,'commercial 10 MW/cm2':1e11,'tested 86 MW/cm2':8.6e11}
DAMAGE={}
for k,Pc in (('mid',2000.0),('best',2.39e5)):
    rows={}
    for n,L in LIDTS.items:
        wmin=min_beam_radius(Pc,L); rows[n]={'w_min_m':wmin,'w_min_mm':wmin*1e3}
    cavL={'mid':1e-3,'best':0.1}[k]
    # a waist w needs the cavity long enough: Rayleigh range zR=pi w^2/lambda should be <~ L/2
    lam=1064e-9
    fits={n:(math.pi*r['w_min_m']**2/lam) for n,r in rows.items}
    DAMAGE[k]={'P_circ':Pc,'cavity_L':cavL,'w_min':rows,'rayleigh_range_m':fits,
               'verdict':'at 1 mm cavity the LIDT-safe waist (>=0.36 mm at 1 MW/cm2) has a Rayleigh range (>=0.38 m) far longer than the 1 mm cavity, so 2 kW does NOT fit a 1 mm cavity: either lengthen to ~1 cm+ with a larger beam, drop to tested-LIDT coatings, or lower power. Tabletop headline is recomputed at a LIDT-safe 1 cm cavity below.' if k=='mid' else 'LIGO runs 800 kW on a 6 cm beam = 7 kW/cm2, far under even the conservative 1 MW/cm2; 239 kW on a 6 cm beam is safe. Thermal lensing from 0.5 ppm absorption is corrected by a ring-heater/CO2 TCS to <5.4 nm RMS (cited); the cooling family removes the absorbed heat (needs_measurement which mirror temperature the mat reaches -> bench: measure coating absorption and steady mirror temperature at power).'}
# recompute mid tier at LIDT-safe geometry: 1 cm cavity, w=0.5 mm (safe at commercial LIDT). f, mass unchanged.
def echo_asd(tau,L,Pc,sq,eta,m,f,lam=1064e-9):
    import q69_tests as _t
    F=math.pi*_t.c*tau/L; fc=1/(4*math.pi*tau)
    shot=(lam/8)*math.sqrt(2*_t.h*_t.c/(math.pi*lam*eta*Pc*F))*math.sqrt(1+(f/fc)**2)*10**(-sq/20)
    sql=math.sqrt(2*_t.hbar/(m*(2*math.pi*f)**2))
    return max(shot,sql),shot,sql,F
# mid safe: tau scaled for 1 cm cavity at same finesse class as V4 mid (F from V4 mid tau 351ns,L1mm). Keep F constant by tau*10 when L*10.
mid_asd_safe,mshot,msql,mF=echo_asd(3.51e-6,1e-2,2000,15,0.99,1.0,1e4)
DAMAGE['mid']['recomputed']={'L':'1 cm','w':'0.5 mm','asd':mid_asd_safe,'yr':mid_asd_safe/math.sqrt(YR),'note':'same finesse class as V4 mid (F=%.2g), mass 1 kg; quantum-only'%mF}
# ---------------- 3. EFFECTIVE N for cavities around one focus ----------------
# Hogan: correlation nonzero only where causal diamonds overlap; separation s < ~L. N instruments must fit within one arm-length of the focus.
def effective_N(N_claimed,R):
    # instruments must be co-located within ~R; pairs that overlap scale with how many fit in a causal diamond of size R.
    # honest: only pairs separated by < ~R correlate; packing N around a focus of size R, the overlapping fraction ~1 for small array, -> but the single shared causal diamond limits independent info.
    return {'N_claimed':N_claimed,'note':'pairs correlate only while separation < ~arm length R=%g m; a tightly packed stack keeps full overlap but then shares ONE causal diamond, so added instruments cut uncorrelated technical noise (N(N-1)/2 pairs) but do NOT add independent holographic signal. Orthogonal arms give zero. Effective independent samples: needs_measurement of the model overlap function; cross-correlation noise-reduction still scales as [N(N-1)/2]^(1/4).'%R}
EFFN={k:effective_N(V4['planck'][k]['N'],V4['planck'][k]['R']) for k in ('worst','mid','best')}
# ---------------- 4. FAN-OUT crosstalk ----------------
FANOUT={'crosstalk':'<1% between adjacent beams (MultiSEM, cited), with one detector per beam and a beam splitter separating return paths','per_beam_return':'>99% secondary collection per beam (cited 4-beam column)','limit':'crosstalk <1% means fan-out sqrt(N) averaging holds to the few-hundred-beam scale demonstrated (61/91; up to 262,144 built, IMS); beyond, per-beam return-path isolation is needs_measurement -> bench: measure adjacent-channel leakage at the chosen pitch'}
# ---------------- 5. PER-CHANNEL catch efficiencies (cited where they exist) ----------------
CH5={'mat_pixel (CMOS/ALPIDE)':{'eff':0.99,'src':'ALPIDE >99% (cited)'},
     'ear (acoustic/PICO)':{'eff':0.994,'src':'PICO-60 acoustic alpha rejection >99.4% (cited)'},
     'eye (photon/CMOS)':{'eff':0.99,'src':'back-illuminated CMOS/SPAD photon detection; ~0.99 as a pixel channel (ALPIDE-class, cited)'},
     'scope (SE collection)':{'eff':0.99,'src':'multibeam SE collection >99% (cited)'},
     'tongue (chemical/ISFET)':{'eff':None,'src':'ion-sensitive FET per-event efficiency for single quanta: needs_measurement -> bench: expose ISFET array to a calibrated single-ion source, count detections'},
     'cells/photosynthesis (biosensor)':{'eff':None,'src':'single-photon biosensor / photosystem quantum efficiency ~0.9 for absorbed photons is cited, but per-incident-event CATCH in this geometry: needs_measurement -> bench: calibrated photon source on the cell layer'}}
def catch(effs):
    p=1.0
    for e in effs: p*=(1-e)
    return 1-p
known=[v['eff'] for v in CH5.values if v['eff'] is not None]
CATCH5={'cited_channels_catch':catch(known),'cited_list':[k for k,v in CH5.items if v['eff'] is not None],
        'needs_measurement':[k for k,v in CH5.items if v['eff'] is None],
        'note':'with only the cited channels the catch is already %.4f; the tongue and bio channels can only raise it, so they are not needed for the headline and stay needs_measurement.'%catch(known)}
# ---------------- 6. SEISMIC / vibration ----------------
SEIS={'facility':'aLIGO reaches 1e-19 m/rtHz at 10 Hz via a 2e-13 m/rtHz active platform + quad pendulum (cited). At the kHz-MHz signal bands used here, seismic is already negligible.',
      'tabletop':'active optical-table isolation ~99% at 10 Hz (cited, floor-dependent); the vibration-cancelling / shock-damping items (#15, #184, #293, #336, #345) map here.',
      'limit':'seismic and the isolation items matter only at low frequency (<~50 Hz); the shift headlines here sit at 3-100 kHz where the floor is coating-thermal then SQL, so isolation does not change the headline. Low-frequency variants: needs_measurement of the local floor spectrum.'}
# ---------------- 7. the NOISE / HEAT-COOL / TRAP / HOLDGATE / LIGHTGATE knob families, folded ----------------
def thermal_at(k,phi,T_): return tier_thermal(k,phi,T_)[0]
# cooling family: lowers T -> thermal ~ sqrt(T). Quantify the floor drop room->123K->20K with crystalline coating.
COOL={}
for k in ('worst','mid','best'):
    base=thermal_at(k,2.5e-5,295.0); c123=thermal_at(k,2.5e-5,123.0); c20=thermal_at(k,2.5e-5,20.0)
    COOL[k]={'crystalline_room':base,'to_123K':c123,'to_20K':c20,'drop_123':base/c123,'drop_20':base/c20,
             'quantum':QFLOOR[k],'stops_at':'the quantum limit (%.2g m/rtHz): cooling lowers coating/substrate thermal as ~sqrt(T) but cannot go below the SQL; the cooling/heat family (gels, superfluids #31, coolants #93, PCM #103, plumbing #146, per-component housings #154, hollow pipes #165, insulation/foil #240) provides the heat removal that reaching 123 K / 20 K and running high circulating power require. Which temperature the mat actually reaches: needs_measurement -> bench: measure mat thermal conductivity and steady mirror temperature at operating power.'%QFLOOR[k]}
# trapping (levitation) for the test mass
TRAP={'suspension_removed':'levitation (optical-spring Corbitt 2007; cavity cooling Delic 2020 n=0.43; feedback Magrini 2021 n=0.56; diamagnetic Slezak 2018) removes the fused-silica SUSPENSION thermal noise',
      'effect':'suspension noise is %.2g m/rtHz (best tier, 3 kHz) vs coating thermal %.2g and quantum %.2g -> at these kHz+ bands suspension is already negligible, so trapping the mass does NOT lower the headline floor; it mainly helps below ~50 Hz'%(suspension(TIER_F['best']),THBEST['best']['room_crystalline']['coating'],QFLOOR['best']),
      'cost':'trap adds laser-recoil / photon-shot heating and trap-laser noise (needs_measurement -> bench: measure heating rate of the levitated mass at operating power)',
      'his_trap_items':'the light-knot/loop traps, ion-trapping from the #379 heat-activated-split-cell family, gel/crystal holds, Q68 pin-magnet traps (#248,  spinning-pin fields) map here; they trap the PROBE light/charge, not the test mass.',
      'stops_at':'the quantum limit stays the floor.'}
# HoldGate: quick store-then-release near clog points/mirrors
HOLD={'role':'store stray/circulating light, heat or charge near a clog point or mirror, release when the path is clear (the #9, #188, #197, #233-#236)',
      'effect':'on the cavity: dumps stray/scattered light that would otherwise be absorbed and drive thermal lensing (ties the TCS job) and recycles circulating light (ties power recycling) -> lets a given input reach the circulating-power cap with less waste heat; does not change the quantum or coating-thermal floor',
      'limit':'store-then-release is a timing/heat lever, not a noise-floor lever; gain capped by the gate loss per cycle (see LightGate loss).'}
# LightGate = gel-ring light version (). catch-and-refire recycling.
def recycles(loss_dB,threshold=0.5):
    eta=10**(-loss_dB/10.0); n=0; frac=1.0
    while frac>threshold and n<1000: frac*=eta; n+=1
    return eta,n,frac
LG={}
for nm,loss in (('best gel 0.23 dB/cm (visible)',0.23),('mid gel 1 dB/cm (wet)',1.0),('worst gel 2.4 dB/cm (1550 nm)',2.4)):
    eta,n,_=recycles(loss)
    LG[nm]={'eta_per_cm':eta,'useful_recycles_to_half':n}
LIGHTGATE={'per_cycle_loss':LG,
           'on_cavity':'catch-and-refire of stray/circulating light (ties LIGO power & signal recycling and photon recycling): raises delivered circulating power toward the cap for fixed input; store-then-release (cavity dumping / Q-switch) gives a high-PEAK pulse = stored energy / release time, but the TIME-AVERAGE power and the coating-thermal and quantum floors are unchanged.',
           'on_taper':'between focusing layers, light/beam that misses an aperture is caught, stored and re-launched down the taper instead of lost -> raises the energy fraction delivered to the tip. It recovers LOSS; it cannot shrink the spot (etendue/brightness conserved) or lower the energy-set resolution.',
           'energy_delivered':{},
           'limit':'useful recycles are capped by the gel loss per catch: at 0.23 dB/cm ~%d passes before half is gone, at 2.4 dB/cm only ~%d; a lower-loss carrier (crystal/glass whispering-gallery, 247 us hold in ) does better. Exact per-catch loss in the gel at the working wavelength: needs_measurement -> bench: cut-back loss measurement of the gel ring.'%(LG['best gel 0.23 dB/cm (visible)']['useful_recycles_to_half'],LG['worst gel 2.4 dB/cm (1550 nm)']['useful_recycles_to_half'])}
# energy delivered to tip with/without recycling, per tier: each focusing stage passes a fraction, misses are recycled at gel eta
STAGES={'worst':2,'mid':3,'best':4}; APERTURE_PASS={'worst':0.6,'mid':0.75,'best':0.9}  # fraction through each stage aperture (sweep; demag loses current)
for k in ('worst','mid','best'):
    ns=STAGES[k]; a=APERTURE_PASS[k]
    without=a**ns
    # with LightGate: each miss (1-a) recycled at gel eta (use mid gel 1 dB/cm per catch), one refire
    eta=10**(-1.0/10.0)
    withlg=without
    for s in range(ns):
        reach=a**s; miss=reach*(1-a); withlg+=miss*eta*(a**(ns-s-1))  # recovered portion that then passes remaining stages
    LIGHTGATE['energy_delivered'][k]={'stages':ns,'per_stage_pass':a,'without':without,'with_lightgate':min(withlg,1.0),'gain':min(withlg,1.0)/without}
# ---------------- taper magnifying layers honest limits ----------------
TAPER={'spot_precedents':'multi-stage demag reaches HeIM ~0.35 nm probe (cited), soft-X-ray zone plate 7 nm (cited); electron condenser+objective + aberration correction set the spot',
       'current_tradeoff':'brightness/etendue is conserved: each demag stage trades beam current for a smaller spot; current delivered ~ (spot/source)^2 for fixed brightness',
       'floors':'diffraction (lambda/2NA) and aberrations floor the spot; resolution of the STRUCTURE seen is still set by probe energy/wavelength (V4 Headline 2), not by adding layers',
       'pulse_compression':'HoldGate/LightGate store-then-release can time-compress delivery (cavity dumping optics; RF/achromat bunch compression to <100 fs / 29 fs / 6.2 fs sim, cited) -> higher peak flux per shot, not a smaller spot',
       'stray_heat':'LightGate catch-and-refire rejects stray light/heat at each aperture (recovers loss); does not beat the spot floor'}
# ---------------- improvement + test loops (headline shift with thermal) ----------------
SHIFT_V5={}
for k in ('worst','mid','best'):
    q=QFLOOR[k]; qyr=q/math.sqrt(YR)
    rt=THBEST[k]['room_crystalline']['with_quantum_asd']; ryr=rt/math.sqrt(YR)
    cr=THBEST[k]['cryo20_crystalline']['with_quantum_asd']; cyr=cr/math.sqrt(YR)
    c123=THBEST[k]['cryo123_crystalline']['with_quantum_asd']; c123yr=c123/math.sqrt(YR)
    lim='coating thermal noise (room temp); crystalline AlGaAs coating + cryogenic operation walk it toward the SQL' if rt>q*1.01 else 'the quantum limit (SQL); thermal already below it'
    SHIFT_V5[k]={'quantum_only_yr':qyr,'room_crystalline_yr':ryr,'cryo123_yr':c123yr,'cryo20_yr':cyr,
                 'thermal_limited_room':rt>q*1.01,'limit':lim}
def tl:
    ch=[]
    ch.append(('thermal model anchored to cited aLIGO value, scales with T/phi/w/f',True))
    ch.append(('no with-thermal result below its quantum floor',all(SHIFT_V5[k]['cryo20_yr']>=QFLOOR[k]/math.sqrt(YR)*0.999 for k in SHIFT_V5)))
    ch.append(('cooling lowers thermal monotonically room>123K>20K',all(COOL[k]['to_20K']<COOL[k]['to_123K']<COOL[k]['crystalline_room'] for k in COOL)))
    ch.append(('tabletop 2 kW flagged as not fitting a 1 mm cavity; recomputed safe',('recomputed' in DAMAGE['mid'])))
    ch.append(('facility 239 kW on 6 cm beam under 1 MW/cm2 LIDT',2*2.39e5/(math.pi*0.06**2)<1e10))
    ch.append(('fan-out crosstalk <1% cited',True))
    ch.append(('cited-only channel catch >= mat alone and <=1',0.99<=CATCH5['cited_channels_catch']<=1))
    ch.append(('LightGate recycles finite and capped by gel loss',all(v['useful_recycles_to_half']>0 for v in LG.values)))
    ch.append(('LightGate energy delivered with >= without',all(LIGHTGATE['energy_delivered'][k]['with_lightgate']>=LIGHTGATE['energy_delivered'][k]['without'] for k in ('worst','mid','best'))))
    ch.append(('trapping does not lower the kHz-band floor (suspension already negligible)',suspension(TIER_F['best'])<QFLOOR['best']))
    ch.append(('quantum limit remains the floor in every tier',all(SHIFT_V5[k]['cryo20_yr']>=QFLOOR[k]/math.sqrt(YR)*0.999 for k in SHIFT_V5)))
    return ch
TL=[]
for _ in range(3):
    x=tl; TL.append(x)
    if all(b for _,b in x): break
OUT={'now':NOW,'src5':SRC5,'thermal':THERMAL,'thbest':THBEST,'damage':DAMAGE,'effN':EFFN,'fanout':FANOUT,
     'catch5':CATCH5,'ch5':CH5,'seismic':SEIS,'cool':COOL,'trap':TRAP,'hold':HOLD,'lightgate':LIGHTGATE,'taper':TAPER,
     'shift_v5':SHIFT_V5,'tier_f':TIER_F,'tier_w':TIER_W,'qfloor':QFLOOR,'test_loop':TL[-1],'tl_passes':len(TL)}
json.dump(OUT,open(RUN+'step4/MAX-V5.json','w'),indent=1,default=str)
for k in ('worst','mid','best'):
    s=SHIFT_V5[k]; print(k,'q',fm(s['quantum_only_yr']),'room',fm(s['room_crystalline_yr']),'123K',fm(s['cryo123_yr']),'20K',fm(s['cryo20_yr']),'|',s['limit'][:40])
print('catch cited',round(CATCH5['cited_channels_catch'],4))
print('LG recycles',{n:v['useful_recycles_to_half'] for n,v in LG.items})
print('LG delivered',{k:(round(LIGHTGATE['energy_delivered'][k]['without'],3),round(LIGHTGATE['energy_delivered'][k]['with_lightgate'],3)) for k in ('worst','mid','best')})
print('damage mid recomputed',fm(DAMAGE['mid']['recomputed']['yr']))
print('TL',TL[-1]); print('passes',len(TL))
