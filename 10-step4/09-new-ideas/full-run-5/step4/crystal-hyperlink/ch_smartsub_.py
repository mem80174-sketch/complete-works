""" SMART-SUBSTANCE ALL-IN-ONE (the Dec 4 evening words): the substance rack (fluid, gas, gel, paste, powder, non-stick fluid, light / laser, or the best mix)
removes all discrete parts as the crystal all-in-one did; every function is the substance itself using the methods (ions, polarization, magnet edges, couplers,
meta shaping, breathing, trapping ions / electrons, superlink, orb); energy inside, outside or both; any shell shape. Plus the size words: super and tiny sizes,
because it all runs on the energy types and functions within. Walk: full substance vs crystal-in-substance vs crystal all-in-one vs PN-9A vs a standard rack, at
the sizes and outward (tiny: droplet -> colloid; super: building -> campus -> largest logical). PUBLIC prior art (sources below) is the baseline and honesty check.
Writes CRYSTAL-HYPERLINK-SMARTSUB-.json (new). No packet. The reserved liquid-metal paste is a trade secret: not used here (PUBLIC EGaIn / galinstan only)."""
import json,math,os
H=os.path.dirname(os.path.abspath(__file__))+'/'
NA=6.022e23; KB=1.380649e-23; C=2.998e8
SRC={'iontronic':'Kamsma et al., PNAS 2024 (doi 10.1073/pnas.2320242121); tau = L^2/(12D), 4.8 ms standard (arXiv 2301.06158); SVM timescales ~1-100 ms to ~1-100 s (Faraday Discuss. 2025, d5fd00168d)',
     'bubble':'Prakash & Gershenfeld, Science 315, 832 (2007): AND/OR gate delay 2 ms, flip-flop 8 ms, 70 um channels; US 10012569: ~1000 Hz',
     'dna':'Qian & Winfree, Science 332, 1196 (2011): 4-bit square root, 130 strands, 6-10 h, 30-60 min per gate (Reif, Science 332, 1156)',
     'ER':'Wen et al., Nature Materials 2, 727 (2003): giant ER 130 kPa at 5 kV/mm, <10 ms; conventional ER 2-5 kPa (Olabi & Grunwald, DCU)',
     'MR':'carbonyl-iron MR ~100 kPa, ferrofluid ~10 kPa, response ms, coil L/R 10-100 ms (Bossis et al., JMMM 252, 224 (2002); Olabi & Grunwald)',
     'liquid metal':'EGaIn / galinstan conductivity ~3.4e6 S/m vs copper 5.96e7 (PUBLIC, Dickey group reviews); galinstan density ~6440 kg/m3, k ~16.5 W/mK',
     'reservoir':'Fernando & Sojakka, ECAL 2003: a bucket of water as a liquid-state machine (XOR, speech)',
     'cmos':'PUBLIC: logic gate delay ~10 ps class, clocks ~5 GHz, leading-node logic density ~1-2e8 transistors / mm^2',
     'ions':'PUBLIC: small-ion diffusion in water D ~1-2e-9 m^2/s; K+ mobility 7.6e-8 m^2/(V s); water viscosity 1 mPa s; sound 1480 m/s; water absorption ~0.04 /cm at 850 nm, ~10 /cm at 1550 nm',
     'floor':'PUBLIC: ~12 kPa data-centre floor rating (used before in INVERTED2 / SCALES2)'}
D=2e-9; MU=7.6e-8; ETA=1e-3; Q4P=8.207e6
def size_walk:
    rows=[]
    for L in (10e-9,100e-9,1e-6,10e-6,100e-6,1e-3,1e-2,0.05,0.5,2,12,30,100,1000,10000):
        r=dict(L_m=L)
        r['diffusion_s']=L*L/(2*D); r['iontronic_tau_s']=L*L/(12*D)
        r['ion_drift_1V_s']=L*L/(MU*1.0)
        r['flow_transit_s_0_1MPa_channel_L_over_10']=L/((L/10)**2*1e5/(32*ETA*L))
        r['pressure_wave_s']=L/1480; r['light_in_water_s']=L*1.33/C
        # heat: passive conduction at 4P density, slab cooled both faces: dT = q L^2 / (8 k)
        r['passive_dT_K_water']=Q4P*L*L/(8*0.6); r['passive_dT_K_galinstan']=Q4P*L*L/(8*16.5)
        # pumped: through-flow velocity v = q L / (rho cp dT10); 1 mm channels: dp = 32 mu v L / d^2
        v=Q4P*L/(4.186e6*10); dp=32*ETA*v*L/1e-6; r['pumped_dp_MPa_1mm_channels']=dp/1e6; r['pump_share']=dp/(4.186e6*10)
        # containment (Pascal): hydrostatic p = rho g L transmitted to every wall; sphere t/r = p / (2 sigma), steel 200 MPa
        for nm,rho in (('water',1000),('galinstan',6440),('MR fluid ~3000',3000)):
            p=rho*9.81*L; r['hydrostatic_kPa_'+nm]=p/1e3; r['steel_t_over_r_'+nm]=p/(2*200e6)
        # noise: ion-number fluctuations in a cube of side L at 10 mM
        N=0.01*1000*NA*L**3; r['ions_10mM']=N; r['ion_count_noise']=(1/math.sqrt(N)) if N>0 else None
        r['thermal_drift_um_colloid_like']=None
        rows.append({k:(float('%.4g'%v) if isinstance(v,float) else v) for k,v in r.items})
    return rows
def limits:
    return {'tiny end (stops)':'ion-number noise: a 1 um cube at 10 mM holds ~6e6 ions (0.04 % noise); 100 nm: ~6000 (1.3 %); 10 nm: ~6 (41 %) - below ~100 nm a droplet cannot carry a clean ionic state; colloids drift by kT (FLOAT: 116 nm at 100 Hz for 10 um). Gains stop at ~0.1-1 um',
            'diffusion':'L^2/2D: 1 um 0.25 ms, 10 um 25 ms, 1 mm 250 s, 1 m ~8 years - ions carry signals only over um-mm',
            'ion drift':'L^2/(mu V) at 1 V: 1 um 13 us, 100 um 0.13 s - faster than diffusion but electrolysis caps V near ~1-2 V in water',
            'viscous flow':'transit at 0.1 MPa in channels L/10 wide: 1 mm 0.32 ms ... 1 m 0.32 s ... 100 m 32 s; gels 1000-100000x slower (PASCAL)',
            'signal over distance':'light in water 4.4 ns/m; pressure wave 0.68 ms/m; superlink guided light 4.9 ns/m (SUPERLINK2) - only EM signals scale past mm',
            'heat':'passive conduction at 4P density keeps dT<60 K only below ~6 mm (water) / ~31 mm (galinstan); pumped through-flow with 1 mm channels reaches 1 MPa near ~12 m (pump share ~2.4 %) - one pumped substance domain stops at ~10 m; past that, cooling is by many domains in parallel',
            'containment (Pascal)':'hydrostatic p = rho g L reaches the 12 kPa floor rating at 1.22 m water, 0.41 m MR fluid, 0.19 m galinstan per storey; steel shell t/r grows with L (water at 100 m: t/r 0.0025 -> 0.12 m wall on a 50 m radius)',
            'super end (stops)':'one connected substance stops gaining at ~10 m (pumping) and ~1 m depth per storey (floor load); building, campus and larger run as many substance units joined by the superlink: latency 4.9 us/km guided, 3.3 us/km free space - the largest logical scale is set by the latency the job can take, not by the substance'}
def best_ranges:
    return {'ionic logic / memory (iontronic)':'0.1-100 um channels (tau ~ms, Kamsma); thousands of times slower than CMOS',
            'sensing / reservoir computing':'um-mm (ms-s dynamics match sensor and control signals)',
            'reconfigurable wiring (liquid metal, PUBLIC)':'um-m; conductivity 1/17 of copper',
            'hold / lock (ER 2-130 kPa, MR ~100 kPa, ferrofluid ~10 kPa)':'mm-m; ms response (coils 10-100 ms)',
            'cooling (pumped substance)':'mm channels in domains up to ~10 m',
            'optical links in the substance':'mm-m at visible / 850 nm in water (1550 nm is absorbed ~10 /cm); oil or index-matched gel for 1310 / 1550',
            'power / energy inside (electrolyte stores, PUBLIC redox ~25-35 Wh/L)':'cm-m',
            'compute (dense, fast)':'solid islands (CMOS / the crystals) at chip scale; no fluid range beats it',
            'linking':'superlink between domains from rack to campus and beyond'}
def compare:
    cm=dict(gate_delay_s=1e-11,density_per_mm2=1.5e8)
    fl={'bubble logic':dict(gate_delay_s=2e-3,density_per_mm2=1/(0.1*0.1)),'iontronic memristor':dict(gate_delay_s=4.8e-3,density_per_mm2=1/(0.15*0.2)),
        'DNA strand displacement':dict(gate_delay_s=45*60,density_per_mm2=None),'ER / MR reconfiguration':dict(gate_delay_s=1e-2,density_per_mm2=None)}
    rows={k:dict(v,slower_than_CMOS_x=float('%.3g'%(v['gate_delay_s']/cm['gate_delay_s'])),less_dense_x=(float('%.3g'%(cm['density_per_mm2']/v['density_per_mm2'])) if v['density_per_mm2'] else 'n/a (bulk parallel copies)')) for k,v in fl.items}
    arch={'full smart substance (no discrete parts)':dict(compute='ms gates: ~1e8-1e9x slower and ~1e6-1e7x less dense than CMOS',cooling='excellent (it is the coolant)',hold='ER/MR/magnet/Pascal',links='EM only past mm',sizes='0.1 um - ~10 m per domain',verdict='loses on compute; wins on cooling, reconfiguration, sensing'),
          'crystal-in-substance (the hyper unit)':dict(compute='solid crystals / chips',cooling='pumped substance around crystals (HYPER2: liquid tie / near PN-9A)',hold='magnet / Pascal / ER-MR lock',links='light through substance + superlink',sizes='chip - ~10 m domains, superlinked beyond',verdict='hybrid best case'),
          'crystal all-in-one':dict(compute='solid',cooling='through faces to cooling (size limit 25.6-91.4 mm per face, HYPER)',verdict='dense; heat-limited by size'),
          'PN-9A':dict(compute='solid',cooling='the filed design; 49.9 C at the HYPER2 head-to-head point',verdict='reference'),
          'standard rack (air / cold plate)':dict(compute='solid',cooling='air 316 C at that load (fails) / cold plate 53.8 C (HYPER2)',verdict='baseline')}
    return dict(cmos=cm,fluid=rows,architectures=arch,
      hybrid_best_case='solid compute islands (chips or the crystals, at chip scale) suspended in a smart substance that does what fluids do well: pumped cooling (it is the coolant), ER/MR or magnet/Pascal lock-and-release holding, liquid-metal reconfigurable buses, iontronic / reservoir layers for ms-scale sensing and learning, light links through index-matched fluid, electrolyte energy storage, all inside the shell, domains up to ~10 m, superlinked beyond')
def size_compare:
    return [dict(scale=s,full_substance=f,crystal_in_substance=c) for s,f,c in (
     ('colloid / nano-droplet (10-100 nm)','stops: <=6000 ions per droplet, 1.3-41 % noise','crystal too small to hold logic + cooling path; n/a'),
     ('droplet / microfluidic (1-100 um)','best for iontronic / reservoir (ms)','micro crystal islands; cooling by flow'),
     ('chip (mm-cm)','ms logic, ~6 mm passive heat limit','best: solid logic + pumped substance'),
     ('PC / rack','sensing, holding, cooling; compute loses','best hybrid; HYPER2 cooling near PN-9A'),
     ('container / wrap / room','one domain stops near ~10 m; floor load 1.2 m water per storey','domains + superlink'),
     ('building / campus / largest logical','many domains; latency 4.9 us/km','same; latency-limited'))]
a=dict(sources=SRC,size_walk=size_walk,limits=limits,best_size_per_function=best_ranges,compare=compare,size_compare=size_compare,
       orb_and_wrap='orb, orb wrap (CAGE2, WRAPVID2) and per-part forms ride inside both substance cases unchanged; in a full substance the orb light must pass the substance: use visible / 850 nm in water or oil for 1310/1550',
       candidates=[dict(item='smart-substance all-in-one (the words; full substance, no discrete parts)',sealed=False,note='loses on compute vs solid; candidate as a cooling + holding + sensing + reconfiguration medium'),
                   dict(item='hybrid: solid islands in a lockable smart substance (ER/MR lock, liquid-metal buses, iontronic sensing, pumped cooling, superlink)',sealed=False),
                   dict(item='substance domain size rule (~10 m pumped, ~1 m depth per storey) with superlinked domains',sealed=False),
                   dict(item='any mix using the reserved liquid-metal paste',sealed=True,note='named only; stays in the sealed file')])
b=dict(a); b['size_walk']=size_walk
out=dict(what=__doc__,**a,pass2=('unchanged' if json.dumps(a['size_walk'])==json.dumps(b['size_walk']) else 'moved')+' (deterministic re-run of the size walk; prior-art values are PUBLIC constants)')
fd=os.open(H+'CRYSTAL-HYPERLINK-SMARTSUB-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=0,default=str).encode); os.close(fd)
for r in a['size_walk']: print(r['L_m'],r['diffusion_s'],r['passive_dT_K_water'],r['pumped_dp_MPa_1mm_channels'],r['hydrostatic_kPa_water'],r['ion_count_noise'])
print(a['compare']['fluid'])
