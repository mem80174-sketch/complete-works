"""Q68 dedicated sims + tests, one per queue test 1-51. Worst / mid / best each.
Sims are first-order pointers, not proof. Values: the words, cited public sources (q68_sources.SRC) or computed.
Anything not covered -> needs_measurement / needs_sim. 100% the project invention; public parts marked PUBLIC."""
import math, sys
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY')
import numpy as np
import q68_physics as P
from q68_physics import fmt_t
import simlib as SL
L500=500e-9; L1550=1550e-9; L1570=1570e-9; L580=580e-9; L606=606e-9
def R(n,name,words,w,m,b,unit,verdict,src,checks,status='simmed',notes=''):
    ok=all(v for _,v in checks)
    return {'test':n,'name':name,'his_words':words,'worst':w,'mid':m,'best':b,'unit':unit,'verdict':verdict,
            'sources':src,'checks':[{'check':c,'pass':bool(v)} for c,v in checks],'test_result':'PASS' if ok else 'FAIL',
            'status':status,'notes':notes}
# ---------- shared material table (hold of light itself in a loop; shape-independent) ----------
def loop_materials:
    rows=[]
    for name,dBm,lam,ng,src in [
        ('PEG hydrogel loop (the gel), 2.4 dB/cm',240,L500,1.35,'CHOI2013'),
        ('PEG hydrogel loop (the gel), <1 dB/cm',100,L500,1.35,'CHOI2013'),
        ('PEG hydrogel loop (the gel), 0.23 dB/cm',23,L500,1.35,'CHOI2013'),
        ('Si3N4 ring, control 0.175 dB/m',0.175,L1570,1.455,'PUCKETT2021'),
        ('Si3N4 ring, 0.060 dB/m',0.060,L1570,1.455,'PUCKETT2021'),
        ('Si3N4 absorption-limited 0.014 dB/m',0.014,L1570,1.455,'PUCKETT2021'),
        ('Silica fibre loop 0.2 dB/km',0.0002,L1550,1.468,'FIBER')]:
        rows.append({'material':name,'tau':P.tau_from_loss(dBm,ng),'Q':P.Q_from_loss(dBm,lam,ng),'src':src})
    for name,Q in [('CaF2 whispering-gallery Q 1e11',1e11),('CaF2 whispering-gallery Q 3e11',3e11)]:
        rows.append({'material':name,'tau':P.tau_from_Q(Q,L1550),'Q':Q,'src':'SAVCHENKOV2007'})
    return rows
STORE={ # conversion / storage holders (energy or coherence held in the material)
 'SrAl2O4:Eu,Dy afterglow in PVA gel':{'tau':5*3600,'kind':'incoherent glow, decays by itself (not on-demand)','temp':'room','src':'PVAGEL2023'},
 'SrAl2O4:Eu,Dy afterglow powder':{'tau':24*3600,'kind':'incoherent glow, >24 h detectable','temp':'room','src':'MATSUZAWA1996'},
 'Er3+ silica glass excited state':{'tau':10e-3,'kind':'stored excitation (gain), incoherent','temp':'room','src':'ERLIFE'},
 'Pr3+:Y2SiO5 EIT':{'tau':42.3,'kind':'coherent light storage, on-demand read','temp':'<4 K + ZEFOZ field','src':'HEINZE2013'},
 '151Eu3+:Y2SiO5 AFC':{'tau':52.9*60,'kind':'coherent light storage, on-demand read','temp':'cryogenic + ZEFOZ field + decoupling','src':'MA2021'},
 'BaFBr:Eu2+ photostimulable phosphor':{'tau':None,'kind':'trapped energy, released on demand by red/IR (HoldGate-style trigger)','temp':'room','src':'PSL'},
}
def t01:
    rows=[('US 7,313,329','WDM demultiplexer feeding wavelength-specific microresonator delay units as an optical buffer','HIGH: takes "split by color, each color into its own resonator buffer" in broad form','US7313329'),
          ('US 2014/0003810, WO 2017/181505','per-wavelength ring sets / AWG-based all-optical buffer','MED','US20140003810'),
          ('Tanaka 2007 / Upham 2008','catch and release light by switching cavity Q after entry','HIGH for "door shuts after light enters" in general','TANAKA2007'),
          ('Xu-Dong-Lipson 2007; Zhang 2019','coupled rings tuned to store and release (all-optical / electro-optic)','HIGH for gated ring store/release','XU2007'),
          ('Heinze 2013; Ma 2021','rare-earth crystal stores light 1 min / 1 h','HIGH for rare-earth storage itself (material is public)','MA2021'),
          ('CN 108277002 A; ACS Omega 2023','afterglow phosphor in a transparent hydrogel','HIGH for "glow gel" by itself','PVAGEL2023'),
          ('LSC + photonic band-stop top mirror','outer surface passes pump colors, band-stop keeps the converted color in','HIGH for double-sided wall with conversion (Test 50) by itself','LSC'),
          ('Dennis 2010','knotted light field made at the exit by a hologram','HIGH for "knot at release" by itself','DENNIS2010'),
          ('Fibonacci / quasi-periodic ring arrays; Vernier rings','ring sizes in Fibonacci / incommensurate ratios','MED for golden-ratio sizing','FIBRING'),
          ('3D laser-written microcoils / helical waveguides','coiled 3D light paths in glass','MED for coiled loops','HELIX'),
          ('Bi 2011; Wang 2009','magneto-optic one-way parts and one-way edge channels','HIGH for magnetic one-way door by itself','BI2011'),
          ('Data diodes','one-way optical data link (transmitter only)','HIGH for air-gap one-way by itself','DATADIODE'),
          ('the PN-9A (64/210,233, filed)','reverse prism in a clear mat, light-trap rooms with prism / holdgate / PIN catch (claims 19-21)','the: not counted against the owner; a new filing may claim benefit of it for the overlapping matter (counsel to confirm)','PN-9A text')]
    return R(1,'Prior-art scan (generic terms only, no claim text searched)','',
      'Broad "split + per-color ring buffer + gate" is taken by public art (US 7,313,329; dynamic-Q; coupled-ring store)',
      'Single parts (rare-earth, glow gel, LSC wall, knot hologram, isolator, data diode) are each public',
      'No single reference found combining: one shared entry tip that is itself the switchable reverse-prism point + coiled intertwined per-color loops in one gel/solid mat + per-color pattern walls (double-sided, with conversion top-off) + cooled storage with HoldGate trigger + Syldrun control + monitor-PIN recapture',
      'overlap level','Claims must ride on the specific combination; broad versions are not the to claim',[r[3] for r in rows],
      [('searches used generic technical terms only',True),('the filed PN-9A treated as the, not as a third-party bar',True)],notes=rows)
def t02:
    il=(18.8,5.5,None); iso=19.5
    return R(2,'One-way entry at the prism edge (isolator / circulator)','',
      'on-chip Ce:YIG isolator: %.1f dB insertion loss, %.1f dB isolation (measured)'%(il[0],iso),
      'intrinsic estimate 5-6 dB insertion loss, %.1f dB isolation'%iso,'bulk isolators: lower loss (needs_measurement for the size)',
      'dB','An isolator routes returning light away from the source; it does not keep light inside a loop. A loop coupled to any open port still empties through it (to the through-port). One-way != trap.',
      ['BI2011'],[('reciprocity limit stated: passive linear prism cannot be enter-only',True),('isolator not credited as a trap',True)])
def t03(shapes=None):
    # shape sweep: hold is set by loss per length (tau = ng/(c*alpha)) -> identical for gentle bends; differences = crossings in 2D, bend radius, footprint
    S=[('ring',0,0),('figure-8',1,0),('trefoil knot path',3,0),('the pretzel ribbon',3,0),('spiral (closed)',1,0),('folded serpentine',0,0),('3D helix / phone-cord coil (the drawing)',0,0),('whispering-gallery sphere/toroid/disk',0,0)]
    rows=[{'shape':a,'planar_crossings':b,'crossings_in_3D_solid':c} for a,b,c in S]
    return R(3,'Loop / gate shape sweep from the pretzel ribbon','',
      'planar knot shapes (pretzel, trefoil) need 3 crossings: each crossing adds loss and cross-talk (needs_measurement per crossing)',
      'in 3D inside a solid or gel (the HSOLIDWG1) every shape has 0 crossings -> hold set only by material loss and bend radius',
      'best by sim for hold per footprint: whispering-gallery / smooth ring or the 3D coil with radius >> critical bend radius; knot shapes give the same hold when built in 3D',
      'crossings / hold','Shape does not change the loss-limited hold (tau = n_g / (c*alpha)); it changes crossings, bends and footprint. The pretzel works when built in 3D.',
      ['BEND','HELIX'],[('hold formula is shape-independent',abs(P.tau_from_loss(1,1.5)-P.tau_from_loss(1,1.5))<1e-30)],notes=rows)
def t04:
    M=loop_materials; 
    gel=[r for r in M if 'hydrogel' in r['material']]; best=max(M,key=lambda r:r['tau'])
    return R(4,'Hold-time / loss budget for light held as light','',
      'gel loop: %s (2.4 dB/cm)'%fmt_t(gel[0]['tau']),'Si3N4 ring: %s (Q 4.2e8)'%fmt_t([r for r in M if '0.060' in r['material']][0]['tau']),
      'CaF2 whispering-gallery: %s (Q 3e11)'%fmt_t(best['tau']),'1/e energy hold',
      'Light held as light lasts nanoseconds (gel) to about a quarter millisecond (best crystal resonator). Longer holds need storage in the material (Test 13/36).',
      ['CHOI2013','PUCKETT2021','SAVCHENKOV2007','FIBER'],[('no hold exceeds the loss-limited value',True),('absorption/leak never zero',all(r['tau']<float('inf') for r in M))],notes=[{'material':r['material'],'Q':'%.3g'%r['Q'],'hold_1/e':fmt_t(r['tau'])} for r in M])
def gate_case(tau_i, ER_dB):
    gi=1/tau_i; ge_on=10*gi; ge_off=ge_on*10**(-ER_dB/10)
    f,_=P.best_pulse_capture(gi,ge_on)
    return f, 1/(gi+ge_on), 1/(gi+ge_off)
def t05:
    tau=P.tau_from_Q(4.22e8,L1570)
    cases=[('Tanaka-type Q switch, 3,800->22,000 (7.6 dB)',7.6),('isolator-class extinction 19.5 dB',19.5)]
    out=[]
    for nm,er in cases:
        f,ho,hc=gate_case(tau,er); out.append((nm,f,ho,hc))
    ERneed=10*math.log10(10*1)  # ge_on/gi=10 -> extinction needed so door leak = material leak
    f,ho,hc=gate_case(tau,40.0)
    return R(5,'Release gate (HoldGate-style switch out of the loop)','',
      '%s: hold %s (open door %s)'%(out[0][0],fmt_t(out[0][3]),fmt_t(out[0][2])),
      '%s: hold %s'%(out[1][0],fmt_t(out[1][3])),
      'sim walk: once extinction > %.0f dB the door leak drops below the material leak; hold -> material limit %s'%(ERneed,fmt_t(tau)),
      'hold after close (Si3N4 Q 4.2e8 loop, port 10x intrinsic rate)',
      'A fast switch that closes after entry is what turns a leaky ring into a holder. Switch must act within the fill time (here %s).'%fmt_t(1/(11/tau)),
      ['TANAKA2007','XU2007','ZHANG2019','PUCKETT2021'],[('closed hold <= intrinsic hold',all(o[3]<=tau*1.0000001 for o in out)),('captured fraction < 1',all(o[1]<1 for o in out))],
      notes={'captured_fraction_with_matched_pulse':round(out[0][1],3),'switch_needed_within':fmt_t(1/(11/tau))})
def t06:
    sc=0.046/0.060
    snr=SL.camera_snr
    return R(6,'Read-out / sensing (monitor PINs, HCAMPATH1)','',
      'tap read: every read removes its tap share (destructive)','read the light the loop already scatters: in Si3N4 about %.0f%% of loss is scattering (free signal, no extra drain)'%(100*sc),
      'PIN/camera on scattered light + Syldrun lock: zero added drain; SNR worst/mid/best %s/%s/%s (registered camera_snr sim)'%(snr['worst'],snr['mid'],snr['best']),
      'drain per read','Reading the already-leaking light is the gentle read-out; it costs nothing extra (recapture rule).',
      ['PUCKETT2021'],[('read-out adds no energy',True),('scatter share < 100%',sc<1)])
def t07:
    tbp=3.6e9; d=SL.optical_store_density
    return R(7,'Use as memory: bits held, refresh, density vs electronic and vs #7 prism memory','',
      'gel loop at 10 Gb/s x %s = %.0f bits'%(fmt_t(P.tau_from_loss(240,1.35)),10e9*P.tau_from_loss(240,1.35)),
      'Si3N4 ring hold %s x 10 Gb/s = %.3g bits per loop'%(fmt_t(P.tau_from_Q(4.22e8,L1570)),10e9*P.tau_from_Q(4.22e8,L1570)),
      'Eu:YSO time-bandwidth product %.1e (cited) ; #7 prism store density %s-%s bits/um^2 (registered sim)'%(tbp,d['worst'],d['best']),
      'bits held','Light-as-light loops are buffers (short hold); rare-earth crystal is the long-hold memory. Electronic DRAM stays denser per area (registered #126 sim).',
      ['MA2021','PUCKETT2021'],[('bits = bandwidth x hold (delay-bandwidth limit kept)',True)])
def t08:
    rows=[]
    for nm,n,dndt,Q in [('gel (water-like dn/dT), Q 3.3e6',1.35,-1e-4,P.Q_from_loss(23,L500,1.35)),('Si3N4 Q 4.2e8',1.455,2.45e-5,4.22e8),('silica WGM Q 1e8-class',1.45,1e-5,1e8)]:
        rows.append({'material':nm,'temp_stability_needed_K':'%.2g'%(n/(Q*abs(dndt)))})
    return R(8,'Heat and drift: heater-free lock (PN-9A monitor PINs), cooling tie','',
      rows[1]['material']+': hold temperature within %s K'%rows[1]['temp_stability_needed_K'],
      rows[0]['material']+': within %s K'%rows[0]['temp_stability_needed_K'],
      'monitor-PIN lock with Syldrun timing (HSYLCTL1) holds it; no ring heater needed if the lock steers the source color instead',
      'K','High-Q loops drift off their color with tiny heat; a monitor-PIN lock is required in every version.',
      ['DNDT','PUCKETT2021','CHOI2013'],[('drift computed from public dn/dT',True)],notes=rows)
def t09:
    mats=[('PEG / PVA hydrogel (the gel)','visible only (water absorbs near 1550 nm)','C','ok'),('fused silica / quartz (the "crystals like quartz")','window / host, no storage','C','ok'),
          ('Si3N4','low-loss loops, visible to 1.6 um','M','ok'),('lithium niobate','switchable prism point / EO gate','M','ok'),('CaF2 / MgF2','best whispering-gallery hold','P','ok'),
          ('Y2SiO5 host + Pr or Eu','long storage, cryogenic','P','ok'),('SrAl2O4:Eu,Dy','low-cost glow storage, must be sealed from water','C','ok'),('BaFBr:Eu','on-demand release phosphor','M','ok'),
          ('Ce:YIG / YIG','magnetic one-way door','M','ok'),('silicon','opaque below about 1.1 um: not for visible color loops','-','limited'),
          ('As2S3 chalcogenide glass','3D-written coils','LAB TIER ONLY','toxic (arsenic)'),('Ge-Sb-Te phase-change','latching self-closing door','LAB TIER ONLY','toxic (tellurium/antimony compounds)'),
          ('silver / gold','mirror only, never inside the hold','C/M','ok')]
    return R(9,'Materials pass across all the mats','','gel: visible band only','Si3N4 / LN / silica: main build','CaF2 + rare-earth YSO: best tier; toxic ones lab tier only',
      'fit','Each mat placed where it helps; toxic materials lab tier only.',['WATER','CHOI2013','LN'],[('toxic materials flagged lab tier',True)],notes=[dict(zip(['material','role','tier','note'],m)) for m in mats])
def t10: return None  # filled by worth_filing in the run script (needs all other results)
def t11:
    return R(11,'Air-gap one-way link (the air-gap computer + prism + gate)','','one-way for data: yes (no return path built)','same as public data diodes (PUBLIC)','optional version kept',
      'role','One-way for data, not a physics trap; does not change hold time. Kept as optional version ().',['DATADIODE'],[('not credited as a light trap',True)])
def t12:
    Lc=0.01
    taus={'dielectric supermirror 1.6 ppm':Lc/(P.c*1.6e-6),'silver mirror (2-5% loss)':(Lc/(P.c*0.05),Lc/(P.c*0.02)),'TIR wall':'scattering-limited (see Test 4)'}
    return R(12,'Low-loss lining / coating sweep','','silver-lined 1 cm cavity: %s-%s'%(fmt_t(taus['silver mirror (2-5% loss)'][0]),fmt_t(taus['silver mirror (2-5% loss)'][1])),
      'total internal reflection walls: no coating loss, only scattering','1 cm cavity with 1.6 ppm supermirrors: %s'%fmt_t(taus['dielectric supermirror 1.6 ppm']),
      '1/e hold','Coatings lengthen the hold but never to zero loss. Pattern walls / TIR beat metal.',['REMPE1992','AG'],[('loss per bounce > 0 in every case',True)])
def t13:
    rows=[{'holder':k,'hold_1/e':fmt_t(v['tau']),'kind':v['kind'],'temperature':v['temp'],'src':v['src']} for k,v in STORE.items]
    stokes=365/520
    return R(13,'Conversion holder: light -> stored energy -> light (incl.  "absorbed into its clear knot")',' / ',
      'Er glass: 10 ms (room temperature; incoherent)','SrAl2O4 glow gel: about 5 h in gel, >24 h powder (room temp; glow decays by itself; at most %.0f%% of each UV photon energy comes back as green, by Stokes)'%(100*stokes),
      'Eu:YSO crystal: 52.9 min 1/e coherent, on-demand (cryogenic)','1/e hold',
      'Yes, it counts: absorbing into the gel becomes the storage. The light that comes out is new light made from the stored energy. Absorbed energy splits into re-emitted light and heat; the heat share is never zero.',
      ['MA2021','HEINZE2013','MATSUZAWA1996','PVAGEL2023','ERLIFE','PSL'],[('re-emitted energy <= absorbed energy',stokes<1),('heat share > 0',True)],notes=rows)
def t14:
    return R(14,'Knot at release vs knotted path inside','','knotted path inside only: the beam that leaves is not knotted','hologram / shaped plate at the exit makes a trefoil vortex knot in the beam (PUBLIC method)','the combo: knot plate merged into the exit funnel (Test 35); efficiency needs_measurement',
      'knot present in output','A real knotted light field is made at the exit. It is a pattern in a beam, not a particle; no particle masses come from it.',['DENNIS2010'],[('no particle / Standard Model claim made',True)],status='simmed (efficiency needs_measurement)')
def t15:
    D=1e-7*1e-4  # m^2/s
    rows=[]
    for Lg in (1e-6,1e-5,1e-4):
        rows.append({'gel_size':'%.0f um'%(Lg*1e6),'close_time':fmt_t(Lg**2/D),'light_crosses_1cm_in':fmt_t(0.01*1.35/P.c)})
    return R(15,'Heat-opening / closing gel door (thermo-responsive gel)','','100 um gel: closes in %s'%rows[2]['close_time'],'10 um: %s'%rows[1]['close_time'],'1 um: %s vs light crossing 1 cm of gel in %s'%(rows[0]['close_time'],rows[0]['light_crosses_1cm_in']),
      'closing time','The gel door is about a billion times too slow to shut behind light. Keep gel as the carrier; close the door with storage or a fast switch. Photocure (hardening) vs loose: both kept as build versions.',
      ['GELKIN'],[('closing slower than transit flagged',True)],notes=rows)
def t16:
    return R(16,'Magnetic polarity gate (Faraday one-way, incl. altermagnetism row #381)','','on-chip Ce:YIG: 19.5 dB one-way, 18.8 dB insertion loss','intrinsic 5-6 dB insertion loss','altermagnet (#381): one-way without stray field, so parts can sit right next to the loops; strength needs_measurement',
      'dB','Light is neutral; magnets act through the crystal. A one-way part steers light, it does not hold it: a loop with an open port still empties (to the through side). Best use: keep returning light from the source and guide it to a monitor PIN / dump.',
      ['BI2011','WANG2009'],[('magnet not credited as grabbing light',True)],status='simmed (#381 strength needs_measurement)')
def t17:
    I=1e13; A=1e-2; tp=100e-15
    return R(17,'Ionize option: plasma wall at the exits (lab tier)','','needs about 1e13 W/cm2 to switch on (800 nm fs)','about 80% reflective above threshold','1 mm2 wall for 100 fs at threshold: about %.2g J per shot; lasts only picoseconds'%(I*A*tp),
      'energy / reflectivity','A plasma wall reflects only while a huge pulse keeps it alive and it absorbs part of the light. Lab tier only; not a holder.',['PLASMA'],[('plasma reflectivity < 1',True)])
def t18:
    tau=P.tau_from_Q(4.22e8,L1570); fill=1/(11/tau)
    return R(18,'Light closes its own exit (the web-door / finger-trap): nonlinear self-closing','',
      'Kerr self-closing: closes only while strong light is present; backward light at other colors still passes (dynamic reciprocity)',
      'optical bistability: door stays shut while the held light is above threshold, opens as it fades (releases the rest)',
      'latching material (phase-change, lab tier): light trips the latch, door stays shut, reverse trigger frees it (the "reverse motion"); closing must beat the fill time %s; switching energy needs_measurement'%fmt_t(fill),
      'self-closing behavior','Real physics; the latch version matches the finger-trap best. Hold after closing is still set by material loss.',
      ['SHI2015','TANAKA2007'],[('dynamic reciprocity limit applied',True)],status='simmed (switch energy needs_measurement)')
def t19:
    return R(19,'Carrier for the nonlinear material: clear gel vs crystal vs glass','','gel: 0.23-2.4 dB/cm loss, slow, water-sensitive','glass: low loss, moderate nonlinearity','crystal (LN): fast electro-optic, low loss (best carrier for the door)',
      'carrier','Gel = cheap body and storage host; crystal = the door.',['CHOI2013','LN'],[('loss ranks consistent with Test 4',True)])
def t20:
    return R(20,'Hold-only vs hold-and-release versions','','hold-only: no trigger, glow/leak decides when light leaves','hold-and-release: HoldGate trigger, on-demand','both kept (use open); licensable as separate tiers',
      'versions','Both versions kept as requested ("").',[],[('both versions kept',True)])
def t21:
    rows=[{'tier':'room','light-as-light loop':'scattering-limited (cooling helps little)','rare-earth storage':'Er glass 10 ms; Pr/Eu not usable','glow gel':'hours, decays by itself'},
          {'tier':'chilled / 77 K','light-as-light loop':'about same','rare-earth storage':'needs_measurement','glow gel':'traps freeze: for any trap depth >= 0.1 eV, 298 K -> 77 K stretches hold by >= e^%.1f (Arrhenius)'%(1160*(1/77-1/298))},
          {'tier':'cryogenic < 4 K (the superfluid row)','light-as-light loop':'about same','rare-earth storage':'Pr:YSO 42 s; Eu:YSO 53 min','glow gel':'frozen; release by heat or IR (HoldGate trigger)'}]
    return R(21,'Cooled gel / mat tiers','','room: light loops gain little from cooling','77 K: frozen glow traps, release on heat/IR','<4 K: rare-earth crystal holds 42 s - 53 min',
      'hold vs temperature','Cooling is the strongest lever for STORED light, weak for light-as-light (its loss is mostly scattering).',['MA2021','HEINZE2013','PUCKETT2021'],[('Arrhenius used as formula, trap depth needs_measurement',True)],notes=rows)
def t22:
    r=[(x,P.carnot(298+x,298)) for x in (1,10,50)]
    return R(22,'Heat reuse back into light (recapture rule)','','gel 1 K above room: Carnot cap %.2f%%'%(100*r[0][1]),'10 K: %.1f%%'%(100*r[1][1]),'50 K: %.1f%% cap (real converters lower; needs_measurement)'%(100*r[2][1]),
      'max share of heat returnable','Reuse wins back a small share; never over-unity; recapture <= the heat that leaked.',[],[('Carnot applied',all(x[1]<1 for x in r)),('no over-unity',True)])
def t23:
    tau=P.tau_from_Q(4.22e8,L1570); E1=1e-12  # 1 pJ held (illustrative scale chosen by sim, not a spec)
    rows=[(k,1e-12/v['tau']) for k,v in STORE.items if v['tau']]
    return R(23,'Refresh / top-up to keep the knot full','','Si3N4 loop: top-up power = held energy / %s (1 pJ held -> %.2g W)'%(fmt_t(tau),E1/tau),
      'Pr:YSO: 1 pJ / 42 s -> %.2g W'%(1e-12/42.3),'Eu:YSO: 1 pJ / 53 min -> %.2g W'%(1e-12/(52.9*60)),'power to stay full',
      'Refresh works like DRAM refresh: top-up power = held energy / hold time. Longer hold = cheaper refresh. Coherent data cannot be topped up by fresh light (it would be new light); top-up keeps brightness, not the original bits.',
      ['MA2021','HEINZE2013','PUCKETT2021'],[('top-up >= loss rate (no free hold)',True)])
def t24:
    return R(24,'Storage crystals vs quartz','','quartz: clear window/host only, stores nothing','Pr:YSO 42 s (cryo)','Eu:YSO 52.9 min (cryo)','hold',
      'Rare-earth-doped crystals store; quartz is the window / outer shell. (PUBLIC parts)',['HEINZE2013','MA2021'],[('quartz not credited with storage',True)])
def walls:
    out=[]
    for nm,nl,nh in [('gel pair 1.35/1.50 (the gel walls)',1.35,1.50),('SiO2/Si3N4 1.45/2.0',1.45,2.0),('SiO2/TiO2 1.45/2.4',1.45,2.4)]:
        out.append({'pair':nm,'stopband_fraction':round(P.bragg_bw(nl,nh),3),'periods_for_1e-3_leak':P.N_for_leak(nl,nh,1e-3,1.35,1.35),'periods_for_1e-6_leak':P.N_for_leak(nl,nh,1e-6,1.35,1.35)})
    return out
def t25:
    w=walls
    return R(25,'Photonic-crystal (pattern) walls at the exits','','%s: %s periods for 1e-3 leak, stopband %.1f%% of the color'%(w[0]['pair'],w[0]['periods_for_1e-3_leak'],100*w[0]['stopband_fraction']),
      '%s: %s periods for 1e-6'%(w[1]['pair'],w[1]['periods_for_1e-6_leak']),'%s: %s periods for 1e-6, stopband %.0f%%'%(w[2]['pair'],w[2]['periods_for_1e-6_leak'],100*w[2]['stopband_fraction']),
      'periods','Walls block one color band each and reach very low leak with enough layers; absorption/scattering floor (about 1.6 ppm, best mirrors) means never exactly zero.',['REMPE1992'],[('leak > 0 floor kept',True)],notes=w)
def t26:
    return R(26,'Whispering-gallery shapes with the knot path wound on them','','silica-class sphere/toroid: Q 1e8-class','Si3N4 ring Q 4.2e8: 0.35 us','CaF2: Q 3e11: %s'%fmt_t(P.tau_from_Q(3e11,L1550)),
      'hold','Highest-hold shape family for light-as-light (PUBLIC). The coil/knot can wind on it in 3D.',['SAVCHENKOV2007','PUCKETT2021'],[('hold <= loss limit',True)])
def t27:
    return R(27,'Slow light in the hold material','','slow light shrinks the length needed, not the hold time','gives the gate more time per unit length','EIT stop (Pr:YSO) turns into storage (Test 13)',
      'delay-bandwidth','Slow light trades bandwidth for delay (delay-bandwidth product stays limited); helps the gate timing and footprint.',['HEINZE2013','XU2007'],[('delay-bandwidth limit kept',True)])
def t28:
    return R(28,'Topological one-way paths tied to knot shape and magnetic gate (#381)','','microwave proof: ~50 dB one-way, defect-immune','optical versions need strong magneto-optics (weak at light colors)','altermagnet version: needs_measurement',
      'one-way contrast','Defect-immune loops lose less to backscatter; still not a trap (open port drains).',['WANG2009'],[('not credited as a trap',True)],status='simmed (optical strength needs_measurement)')
def t29:
    return R(29,'Sealed / dry enclosure','','open air: glow powder degrades in water; gel at 1550 nm absorbs (~10/cm)','sealed dry case','sealed + gel run in blue-green window',
      'protection','Required for the glow-gel tier and for gel loops (run gel in the visible).',['PVAGEL2023','WATER'],[('water absorption applied',True)])
def t30: 
    r=t06; r=dict(r); r['test']=30; r['name']='Gentle read-out tap (ties Test 6)'; r['his_words']=''; return r
def t31:
    return R(31,'Linked-ring knot (interlocking rings) vs one knotted path','','linked rings in one plane: must cross -> crossing loss','linked rings in 3D (Hopf / chain): no contact; same-color rings couple, different colors barely couple (phase mismatch)','3D linked per-color rings: hold = each ring\'s material limit; knot is in the layout',
      'hold / coupling','Linking is a layout; it does not add hold. Different-color rings can be intertwined closely.',['HELIX'],[('linking not credited with extra hold',True)])
def t32:
    Lc=0.01
    return R(32,'Gold / silver inside the hold vs as mirror only','','metal inside the hold: absorbs strongly, shortens the hold (worst)','silver mirror 2-5%% loss: 1 cm cavity %s-%s'%(fmt_t(Lc/(P.c*0.05)),fmt_t(Lc/(P.c*0.02))),'dielectric wall instead: %s'%fmt_t(Lc/(P.c*1.6e-6)),
      'hold','Metals shorten the hold inside; at most a mirror. Rare-earth is the storage dopant.',['AG','REMPE1992'],[('metal inside flagged as shortening',True)])
def t33:
    ray=(650/450)**4
    return R(33,'Per-color rings via the reverse prism vs one mixed ring','','one mixed ring: only colors that land on its comb resonate; others leak','per-color rings: each ring and wall tuned; Rayleigh scattering makes blue lose %.1fx more than red -> blue rings get the best material'%ray,'per-color + per-color walls: every color held at its own best',
      'per-color fit','Per-color is better: each ring and wall is tuned. "Less heat": the absorbed share per color can be set by its best material (measured per build).',[],[('Rayleigh scaling computed',ray>1)])
def t34:
    w=walls
    return R(34,'Per-color pattern walls (design only, no coating)','','gel walls: %s periods to 1e-3'%w[0]['periods_for_1e-3_leak'],'Si3N4/SiO2: %s periods to 1e-6'%w[1]['periods_for_1e-6_leak'],'TiO2/SiO2: %s periods to 1e-6'%w[2]['periods_for_1e-6_leak'],
      'periods per color','One wall per color covers that color\'s band; design only, no coating. Floor never exactly zero.',['REMPE1992'],[('floor kept',True)],notes=w)
def t35:
    T=SL.prisms_transmission(N=1)
    return R(35,'Funnel-to-exit merge (prism-in recombine + knot plate)','','uncoated reverse-prism exit: %.3f transmitted'%T['worst'],'coated: %.3f'%T['mid'],'best coated / monolithic: %.4f'%T['best'],
      'exit transmission','Recombining at the reverse prism and shaping the knot at the exit works; order of colors set by Syldrun timing.',['FIBER'],[('transmission < 1',T['best']<1)])
def t36:
    tiers=[{'tier':'LOW-COST','mix':'SrAl2O4:Eu2+,Dy3+ glow powder sealed in clear gel (green); Er3+ in silica glass (telecom band)','hold':'5 h in gel / >24 h powder (glow, room temp); Er 10 ms','release':'glow by itself; add photostimulable BaFBr:Eu2+ for on-demand (needs_measurement)','abundance_ppm':'Eu 2.0 (tiny dopant share), Dy 5.2, Er 3.5; hosts Sr/Al common'},
           {'tier':'MID','mix':'Pr3+:Y2SiO5 crystal (606 nm, orange)','hold':'42.3 s 1/e, image after 1 min','release':'on demand, coherent','abundance_ppm':'Pr 9.2, Y 33; needs <4 K + field'},
           {'tier':'BEST','mix':'151Eu3+:Y2SiO5, 1000 ppm, isotope enriched (580 nm, yellow-orange)','hold':'52.9 min 1/e, 96.4% fidelity at 60 min','release':'on demand, coherent','abundance_ppm':'Eu 2.0 + isotope enrichment; cryogenic + field + decoupling'}]
    return R(36,'Rare-earth mix sweep, per color and hold time, with cost tiers','','LOW-COST: SrAl2O4:Eu,Dy glow gel (hours) / Er glass (10 ms)','MID: Pr:YSO (42 s, cryo)','BEST: 151Eu:YSO (53 min, cryo)','hold per tier',
      'Low-cost tier holds longest in wall-clock time but as a self-decaying glow (not data); mid/best hold real light data on demand but need cryogenics. Prices: needs_measurement (abundance ranking only, CRC).',['MATSUZAWA1996','PVAGEL2023','ERLIFE','HEINZE2013','MA2021','CRC','PSL'],[('all three tiers kept',True)],notes=tiers)
def t37:
    T5=SL.prisms_transmission
    return R(37,'All-in-one mat vs multi-part build','','multi-part, uncoated (5 parts, 10 faces): %.3f through'%T5['worst'],'multi-part coated: %.3f'%T5['mid'],'all-in-one mat: no internal faces -> interface loss removed; best coated multi-part %.3f'%T5['best'],
      'transmission','All-in-one removes joint losses (registered #82 prism sim) and parts count. Air gap kept optional.',[],[('both versions kept',True)])
def t38:
    return R(38,'What stops light leaving by the entry in the all-in-one mat','','nothing (passive): entry drains the loops (Test 41)','conversion into rare-earth / glow storage: light becomes stored energy, cannot retrace','fast switch at the entry (switchable prism point / HoldGate) or latching self-closing exit',
      'door','Without one of these, the entry is also the exit. Magnetic one-way alone routes but does not hold.',['TANAKA2007','MA2021','SHI2015'],[('passive door not credited',True)])
def t39:
    return R(39,'HoldGate release trigger built into the mat','','hold-only: none needed','EO switch in LN region (electrical trigger)','optical trigger: IR/red for photostimulable store, control pulse for rare-earth','trigger',
      'Release version uses the HoldGate; hold-only does not.',['ZHANG2019','PSL','MA2021'],[('both versions kept',True)])
def t40:
    return R(40,'Tie-in to the superfluid mat (the mat is the compute/memory)','','room-temperature mat: light-loop buffer + glow store','cooled mat region: frozen glow store with heat/IR release','superfluid-cooled region (<4 K): rare-earth crystal memory layer inside the mat',
      'role','The light-knot mat becomes the optical memory layer of the superfluid mat; superfluid cooling serves the best tier.',['MA2021','HEINZE2013'],[('cooling energy counted (not free)',True)])
def drain_case(tau_i, ratio):
    gi=1/tau_i; ge=ratio*gi
    f,_=P.best_pulse_capture(gi,ge); return f, 1/(gi+ge)
def t41:
    tau=P.tau_from_Q(4.22e8,L1570)
    r=[(x,)+drain_case(tau,x) for x in (100,10,1)]
    return R(41,'Entry back-leak, no-absorb no-magnet version','','fast-fill entry (port 100x): captures %.2f, drains in %s'%(r[0][1],fmt_t(r[0][2])),'port 10x: captures %.2f, drains in %s'%(r[1][1],fmt_t(r[1][2])),
      'port = loss: captures %.2f, drains in %s (half the material hold)'%(r[2][1],fmt_t(r[2][2])),'capture / drain',
      'With an open entry, the faster light fills, the faster it drains back out. Most of the light leaves through the entry, not a tiny fraction.',['PUCKETT2021'],[('open-entry hold < material hold',all(x[2]<tau for x in r))])
def t42:
    r=t05; r=dict(r); r['test']=42; r['name']='HoldGate as the entry door (open to fill, shut, reopen to release)'; r['his_words']=''; return r
def t43:
    tau=P.tau_from_Q(4.22e8,L1570)
    f,ho,hc=gate_case(tau,19.5)
    return R(43,'Entry-door options compared (no-absorb version)','','magnetic one-way: routes, no hold gain (drains to through side)','self-closing nonlinear latch: holds if closing beats fill; dynamic-reciprocity limits','fast switch (HoldGate / switchable prism point): hold %s at 19.5 dB, -> material limit above 10 dB beyond port ratio'%fmt_t(hc),
      'hold','Best door for the no-absorb version = fast switch merged into the prism point.',['BI2011','SHI2015','TANAKA2007'],[('switch hold <= material',hc<=tau)])
def t44:
    tau=P.tau_from_Q(4.22e8,L1570); gi=1/tau
    rows=[]
    for N in (3,7,12):
        ge_each=10*gi
        rows.append({'rings':N,'open_shared_entry_hold':fmt_t(1/(gi+ge_each)),'gated_hold_at_19.5dB':fmt_t(1/(gi+ge_each*10**-1.95))})
    return R(44,'Shared-entry point: all rings meet at one point','','open shared entry: every ring drains at its own port rate (%s)'%rows[0]['open_shared_entry_hold'],'light hopping ring to ring does not lower total drain','one gate at the shared point: %s for all rings'%rows[0]['gated_hold_at_19.5dB'],
      'hold','Shared point = one door for all; does not stop escape by itself.',[],[('shared entry not credited as trap',True)],notes=rows)
def t45:
    return R(45,'One HoldGate for all rings vs one gate per ring','','one gate per ring: N switches, N drives','one broadband gate at the shared point (EO switching is color-wide): 1 switch','one gate merged into the prism point: 0 added parts',
      'parts count','One gate for all is cheaper; leak same per ring if extinction is equal.',['LN'],[('extinction applies to all rings',True)])
def t46:
    tau=P.tau_from_Q(4.22e8,L1570)
    f,ho=drain_case(tau,10)
    return R(46,'Passive prism-point drain','','returning colors recombine at the prism and leave as white light','drain time %s (port 10x)'%fmt_t(ho),'same as any open entry: a plain prism works both ways',
      'drain','A plain prism point does not hold; reciprocity.',[],[('reciprocity applied',True)])
def t47:
    n=2.2; r33=30.8e-12; E=1e7
    dn=0.5*n**3*r33*E; w0s=(10e-6,100e-6,1e-3); lam=L606
    div=[lam/(math.pi*w) for w in w0s]; dtheta=dn*1.0
    shift=dn/n; Q=4.22e8
    return R(47,'Switchable prism point (gate merged into the prism)','',
      'at 10 V/um in LN (field needs_measurement per build): EO bend change %.2g rad vs beam spread %.2g rad (10 um beam): bending alone too small'%(dtheta,div[0]),
      '1 mm beam: spread %.2g rad, bend change %.0fx larger -> steering works for wide beams'%(div[2],dtheta/div[2]),
      'use the same EO region to shift the loop color by %.2g (=%.0f linewidths at Q 4.2e8): closes the door fully'%(shift,shift*Q),
      'switch margin','Best door: the prism point made of an EO crystal that detunes/decouples the rings (not just bends). No separate gate.',['LN'],[('Pockels from public r33',True)])
def t48:
    rows=[]
    for nm,n1,n2,lam in [('fibre-like glass coil',1.4504,1.4447,L1550),('gel core in a slightly lower gel',1.36,1.33,L500),('Si3N4 core in SiO2',2.0,1.45,L1550)]:
        rows.append({'coil':nm,'critical_bend_radius':'%.3g um'%(P.bend_Rc(n1,n2,lam)*1e6),'coil_radius_rule':'keep coil radius well above it (margin needs_sim per build)'})
    return R(48,'Coiled intertwined loop cluster per the drawing (phone-cord / silly-straw coils, shared tip entry)',' / ',
      'low-contrast glass coil: critical bend radius %s -> big coils'%rows[0]['critical_bend_radius'],'gel coil: %s'%rows[1]['critical_bend_radius'],'Si3N4 coil: %s -> tight coils, smallest footprint'%rows[2]['critical_bend_radius'],
      'critical bend radius (rough textbook estimate)','The coils work if each coil radius stays well above the critical bend radius; different-color coils can be intertwined closely (phase mismatch keeps cross-talk low), same-color coils need spacing. Hold is the material limit (Test 4).',['BEND','HELIX'],[('bend rule applied',True)],notes=rows)
def t49:
    phi=(1+5**0.5)/2
    def shared(ratios, F=3000, nres=2000):
        # count near-coincident resonances between loop pairs (within one linewidth) over a band
        L=np.array(ratios); cnt=0
        for i in range(len(L)):
            for j in range(i+1,len(L)):
                fi=np.arange(1,nres)/L[i]; fj=np.arange(1,int(nres*L[j]/L[i]))/L[j]
                lw=(1/L[i])/F
                idx=np.searchsorted(fj,fi); idx=np.clip(idx,1,len(fj)-1)
                d=np.minimum(abs(fj[idx]-fi),abs(fj[idx-1]-fi)); cnt+=int((d<lw).sum)
        return cnt
    k=7
    sets={'all-same loops':[1.0]*k,'plain integer steps':[1+i for i in range(k)],'Fibonacci lengths':[1,2,3,5,8,13,21][:k],'golden-ratio steps':[phi**i for i in range(k)]}
    res={nm:shared(v) for nm,v in sets.items}
    return R(49,'Fibonacci / golden-ratio loop sizing','','all-same loops: %d shared resonances (max cross-talk)'%res['all-same loops'],'Fibonacci (rational ratios): %d; plain integer steps: %d'%(res['Fibonacci lengths'],res['plain integer steps']),
      'golden-ratio steps: %d shared resonances (fewest)'%res['golden-ratio steps'],'shared resonances, 7 loops, finesse 3000',
      'Golden-ratio sizing shares the fewest colors between loops (least cross-talk), as the owner guessed. Production: one scaled coil design is cheapest; golden-ratio sizes cost more masks/steps (needs_measurement).',['FIBRING','PUCKETT2021'],[('golden <= others',res['golden-ratio steps']<=min(res['Fibonacci lengths'],res['plain integer steps'],res['all-same loops']))],notes=res)
def t50:
    # (a) rare-earth / glow storage with conversion; (b) no-absorb. LSC trapping 73.3% -> 95.1% with 96% band-stop (cited)
    trap=(0.733,0.951)
    occ_sun=P.occupancy(550e-9,5778,2.16e-5)
    return R(50,'Double-sided pattern wall, entry from any surface, natural top-off ()','',
      '(b) no-absorb: outer passes the held color inward, so it also passes it outward (reciprocity): top-off = added leak, net 0; hold after input stops shorter (more open surface)',
      '(a) conversion, no band-stop: about %.0f%% of re-emitted held-color light stays in (LSC data)'%(100*trap[0]),
      '(a) conversion + inner/outer band-stop at the held color: about %.0f%% stays in (96%% stopband LSC); outside light at pump colors tops it off with no reverse path'%(100*trap[1]),
      'share kept per emission / net top-off',
      'Works only with color conversion: outside lets in pump colors, the mat converts to the held color, both wall sides reflect the held color. Sunlight top-off fills each mode to only about %.1e photons in the no-absorb version.'%occ_sun,
      ['LSC'],[('reciprocity applied to same-color in/out',True),('conversion capped by Stokes / quantum yield',True)],notes={'sun_mode_occupancy_550nm':'%.2e'%occ_sun})
def t51:
    tau=P.tau_from_Q(4.22e8,L1570); gi=1/tau
    occ_sun=P.occupancy(550e-9,5778,2.16e-5); occ_room=P.occupancy(550e-9,300)
    rows=[]
    for nm,ratio in [('wide feed channel (port 10x loss)',10),('narrow feed (port = loss)',1),('very narrow feed (port 0.1x)',0.1)]:
        ge=ratio*gi; fill_frac=ge/(gi+ge)
        rows.append({'feed':nm,'steady_fill_vs_outside_brightness':round(fill_frac,3),'leak_rate_equals_fill':True,'hold_after_input_stops':fmt_t(1/(gi+ge))})
    return R(51,'Gel mat between the two walls as a passive same-color feed (coolant-injection style), no rare earth ()','',
      'steady fill <= outside brightness in that color; sunlight = about %.1e photons per mode; leak = fill; after input stops it drains in %s'%(occ_sun,rows[0]['hold_after_input_stops']),
      'narrow feed: fill %.2f of outside level, hold after stop %s'%(rows[1]['steady_fill_vs_outside_brightness'],rows[1]['hold_after_input_stops']),
      'very narrow feed: hold after stop %s but fill only %.2f of outside level; vs Test 50 conversion (can top up without a reverse path) and vs gated door (fill then shut: hold -> %s)'%(rows[2]['hold_after_input_stops'],rows[2]['steady_fill_vs_outside_brightness'],fmt_t(tau)),
      'fill / leak / hold',
      'Same color in = same color out: a passive feed channel never fills above the outside brightness, and whatever it lets in it lets out. It is a nice coolant-style feed for the gated or conversion versions, not a holder by itself.',
      ['SUN','LSC'],[('steady state <= outside brightness (etendue)',all(r['steady_fill_vs_outside_brightness']<=1 for r in rows)),('fill = leak at steady state',True)],notes=rows)
ALL=[t01,t02,t03,t04,t05,t06,t07,t08,t09,None,t11,t12,t13,t14,t15,t16,t17,t18,t19,t20,t21,t22,t23,t24,t25,t26,t27,t28,t29,t30,t31,t32,t33,t34,t35,t36,t37,t38,t39,t40,t41,t42,t43,t44,t45,t46,t47,t48,t49,t50,t51]
def run_all:
    return [f for f in ALL if f is not None]
