"""- CRYSTAL single-unit sims. First-order, MODEL-ONLY, needs bench. Ranges worst/mid/best.
Core = IMPROVE- max GPU block (unchanged). Public anchors cited inline; ASSUMED ranges labelled."""
import json, math, numpy as np, importlib.util
spec=importlib.util.spec_from_file_location('imp','sims_improve_.py'); imp=importlib.util.module_from_spec(spec); spec.loader.exec_module(imp)
IMP=json.load(open('SIM-IMPROVE-.json'))
PUB=dict(
 hybrid_bond_pJb=(0.05,0.03,0.015),            # Nature Electronics 2024 UCIe-3D
 ucie_2p5d_pJb=(0.6,0.25,0.25),                # TSMC 2025 measured / UCIe-A
 ring_wdm_pJb=(5.56,5.26,4.96),                # Ayar Labs TeraPHY 2021: 4.96 meas.; 4.9-5.5 incl. est. tuning (paper says 4.96-5.56)
 ring_tuning_pJb=(0.6,0.5,0.4),                # same paper: max est. thermal tuning 0.4-0.6 pJ/b
 microled_link_pJb=(1.0,1.0,1.0),              # Avicena: <1 pJ/b full link (claim, upper bound used)
 microled_tx_pJb=(0.2,0.14,0.08),              # Avicena Tx 200 fJ/b (Sep 2025), 80 fJ/b (Nov 2025)
 his_twinpath_pJb=(0.27,0.23,0.19),            # registered (model-only)
 soa_W=(0.54,0.456,0.41), soa_gain_dB=(27,17,24.7),  # UGent III-V/Si SOA 540 mW/27 dB, 410 mW/24.7 dB; transfer-printed 456 mW/17 dB
 sin_loss_dBcm=(0.8,0.55,0.3),                 # SiN waveguides 0.3-0.8 dB/cm (SPIE 2018; JLT 2019)
 sin_vs_si_dndT=(1/7,1/8.5,1/10),              # SiN dn/dT 7-10x lower than Si
 rubin_nvlink_TBs=3.6, rubin_hbm_TBs=19.2,
 dimple=dict(Nu=(1.53,4.76),f=(1.10,1.31)), protr=dict(Nu=(1.07,2.32),f=(1.48,2.25)),   # Oyewola 2020 teardrop ducts
 blade=dict(dimple=(1.08,1.005),protr=(1.16,1.108)),                                   # Appl Sci 2019 9:2900
 both=dict(Nu=(2.1,2.2),f=(1.9,2.1)),                                                  # ASME J Heat Transfer 2016 (dimple + secondary protrusion)
 plasma_street_um=(15,12,10),                  # plasma dicing streets ~10-15 um
)
# ---------- (a) prism / reverse prism / both ----------
def optics:
    bps=PUB['rubin_nvlink_TBs']*8e12   # scale-up I/O demand, Rubin-class (NVLink 6 3.6 TB/s)
    modes={}
    for k,v in [('copper_hybrid_bond_in_stack',PUB['hybrid_bond_pJb']),('copper_2p5D_UCIe',PUB['ucie_2p5d_pJb']),
                ('ring_WDM_SiPh (public)',PUB['ring_wdm_pJb']),
                ('prism_passive_WDM (the #96/#19 reverse prism demux, no ring heaters)',tuple(r-t for r,t in zip(PUB['ring_wdm_pJb'],PUB['ring_tuning_pJb']))),
                ('microLED parallel (public)',PUB['microled_link_pJb']),
                ('the TwinPath/HoldGate optical (registered)',PUB['his_twinpath_pJb'])]:
        modes[k]=dict(pJb=list(v),W_at_scaleup=[round(x*1e-12*bps,1) for x in v])
    # heat cut from passive prism vs ring WDM
    heat_cut=[round(t/r,3) for t,r in zip(PUB['ring_tuning_pJb'],PUB['ring_wdm_pJb'])]
    # boost point: active SOA per bit at a 200 Gb/s WDM bundle (8 lambda x 25G, Ayar-class) and 1.6 Tb/s bundle (ASSUMED)
    boost=[dict(bundle_Gbps=g,pJb_per_boost=[round(w/(g*1e9)*1e12,2) for w in PUB['soa_W']]) for g in (200,1600)]
    # in-stack / package distances need no boost: loss over 1 mm and 50 mm of SiN
    loss=[dict(mm=d,dB=[round(l*d/10,3) for l in PUB['sin_loss_dBcm']]) for d in (1,10,50)]
    # identification: distinguishable channels = colors x positions x slots; colors coarse for LED (ASSUMED 2/3/4), laser comb 8/16 (CW-WDM MSA 8; TeraPHY 16 per port)
    ident=dict(led_colors=[2,3,4],laser_colors=[8,8,16],positions=[1,2,4],slots=[1,2,4])
    ident['ids_led']=[a*b*c for a,b,c in zip(ident['led_colors'],ident['positions'],ident['slots'])]
    ident['ids_laser']=[a*b*c for a,b,c in zip(ident['laser_colors'],ident['positions'],ident['slots'])]
    # verdicts by reach
    verdict={'in_stack (<1 mm vertical)':'copper hybrid bond wins (0.015-0.05 pJ/b) - prism/light FAILS here; keep electrical HoldGate hold',
             'in_package (beyond 7.5-11 mm crossover)':'the TwinPath/HoldGate light + reverse-prism colour split (passive, SiN/glass) - more channels per path, no ring heaters, colour IDs',
             'unit-to-unit / rack (cm-m)':'colour split (prism out) + reverse prism (in) + passive refocus lenses; active boost only where loss budget runs out (metres+), never in-unit'}
    mat={'C':'glass / fused-silica block or glass interposer (cheapest clear mat; no loss figure opened - needs bench)',
         'M':'silicon nitride waveguides + SiN echelle/prism demux (0.3-0.8 dB/cm; dn/dT 7-10x below Si; athermal echelle shown 20-80 C)',
         'P':'SiN + hybrid-bonded Ge PIN photodiodes per colour at each catch point; microLED variant where only coarse colours are needed'}
    return dict(scaleup_bps=bps,modes=modes,prism_heat_cut_vs_ring=heat_cut,boost_cost=boost,loss=loss,ident=ident,verdict=verdict,best_material=mat)
# ---------- (b) crystal unit: shapes ----------
def shape_geom:
    # per unit area: perimeter (I/O shoreline + side cooling), max & mean centre-to-edge distance (routing / H-tree)
    out={}
    rng=np.random.default_rng(3); n=200000
    def mean_r(shape):
        if shape=='square':
            p=rng.uniform(-.5,.5,(n,2)); return float(np.mean(np.hypot(*p.T)))
        if shape=='hex':
            s=math.sqrt(2/(3*math.sqrt(3))); p=rng.uniform(-s,s,(n*2,2))
            q=np.abs(p); ok=(q[:,1]<=math.sqrt(3)/2*s)&(math.sqrt(3)*q[:,0]+q[:,1]<=math.sqrt(3)*s); return float(np.mean(np.hypot(*p[ok].T)))
        if shape=='capsule':  # stadium L=2w, area 1
            w=math.sqrt(1/(1+math.pi/4)); L=2*w; p=rng.uniform([-L/2,-w/2],[L/2,w/2],(n,2))
            x=np.abs(p[:,0]); ok=(x<=L/2-w/2)|(np.hypot(x-(L/2-w/2),p[:,1])<=w/2); return float(np.mean(np.hypot(*p[ok].T)))
    w=math.sqrt(1/(1+math.pi/4)); s=math.sqrt(2/(3*math.sqrt(3)))
    out['square']=dict(perimeter=4.0,max_r=round(math.sqrt(0.5),3),mean_r=round(mean_r('square'),3),plane_tiling=1.0)
    out['hex']=dict(perimeter=round(6*s,3),max_r=round(s,3),mean_r=round(mean_r('hex'),3),plane_tiling=1.0)
    out['capsule']=dict(perimeter=round(2*w+math.pi*w,3),max_r=round(w,3),mean_r=round(mean_r('capsule'),3),plane_tiling=round((w*w+math.pi*w*w/4)/(2*w*w),3))
    # hex-capsule = hex footprint column with capsule (domed) top/bottom cooling caps: plane geometry of hex; volume loss of domes ASSUMED 5-10% of height
    out['hex_capsule']=dict(out['hex'],dome_volume_loss=[0.10,0.075,0.05])
    return out
def wafer_count(area_mm2, shape, street_mm, D=300, edge=3):
    R=D/2-edge
    if shape=='square':
        a=math.sqrt(area_mm2); p=a+street_mm; c=0
        for off in (0,0.5):
            n=int(2*R/p)+2; cnt=0
            for i in range(-n,n):
                for j in range(-n,n):
                    x0,y0=(i+off)*p,(j+off)*p
                    if all(math.hypot(x0+dx,y0+dy)<=R for dx in (0,a) for dy in (0,a)): cnt+=1
            c=max(c,cnt)
        return c
    s=math.sqrt(2*area_mm2/(3*math.sqrt(3))); h=math.sqrt(3)*s; px=1.5*s+street_mm*math.sqrt(3)/2; py=h+street_mm
    n=int(2*R/min(px,py))+2; best=0
    for off in (0,0.5):
        cnt=0
        for i in range(-n,n):
            for j in range(-n,n):
                x=(i+off)*px; y=j*py+(i%2)*py/2
                if math.hypot(x,y)+s<=R: cnt+=1   # circumradius test (conservative)
        best=max(best,cnt)
    return best
def wafer:
    res=[]
    for A in (25,100,800):
        sq=wafer_count(A,'square',0.06)      # saw street ASSUMED 60 um
        hx=[wafer_count(A,'hex',st/1000) for st in PUB['plasma_street_um']]
        res.append(dict(die_mm2=A,square_saw=sq,hex_plasma=hx,hex_vs_square=[round(h/sq,3) for h in hx]))
    return res
# ---------- surfaces: flat / wavy / louvered + dimples / pimples / both ----------
def tpf(Nu,f): return Nu/(f**(1/3))
def surfaces:
    d=[round(tpf(PUB['blade']['dimple'][0],PUB['blade']['dimple'][1]),2),round(tpf(1.53,1.31),2),round(tpf(4.76,1.10),2)]
    p=[round(tpf(1.07,2.25),2),round(tpf(PUB['blade']['protr'][0],PUB['blade']['protr'][1]),2),round(tpf(2.32,1.48),2)]
    b=[round(tpf(2.1,2.1),2),round(tpf(2.15,2.0),2),round(tpf(2.2,1.9),2)]
    # allowable power multiplier at same temperature when convection is share s of total thermal resistance (ASSUMED 0.4/0.5/0.6)
    s=(0.4,0.5,0.6)
    pick=[d[0],d[1],b[2]]   # worst: dimple blade case; mid: dimple; best: dimple + small pimple
    mult=[round(1/((1-si)+si/t),3) for si,t in zip(s,pick)]
    fins={'water/dielectric':'plates / wavy / louvered / offset-strip best (registered P03/P08 fin run, )',
          'oil':'elliptical pin best; hex honeycomb and hex pins trail (registered: oil mid Al 843,640 vs 507,048 W/m2)'}
    return dict(TPF_dimple=d,TPF_pimple=p,TPF_both=b,picked=pick,conv_share=s,power_mult_same_T=mult,fins=fins)
# ---------- P run harder again with the better surfaces ----------
def p_hard_crystal(mult):
    rows=IMP['rows']; caps={'T1 edge':0.6e3,'T2 workstation':2e3,'T3 datacentre':8e3,'T4 hyperscale':(12e3,25e3,25e3)}
    lim=[2.0*mult[0],4.0*mult[1],8.0*mult[2]]; layers=[4,6,8]; out=[]
    for r in rows:
        if r['tier']!='P': continue
        cap=caps[r['size']]; res=[]
        for i in range(3):
            c=cap[i] if isinstance(cap,tuple) else cap
            U=int(r['units_after'][i]*layers[i]/4); foot=r['footprint_after_mm2'][i]; best=None
            for f in np.linspace(0.4,2.4,41):
                v=max((0.68,0.65,0.62)[i],imp.v_of_f(f)); epo=(v/imp.VNOM)**2
                peak=2*U*8192*f*1e9; eff=r['eff_noL2_TFW'][i]/(imp.DYN*epo+imp.SPLIT['static']*(v/imp.VNOM))
                pw=peak/(eff*1e12)
                if pw<=c and pw/foot<=lim[i]: best=dict(layers=layers[i],units=U,clock=round(float(f),2),peak_fp8_PF=round(peak/1e15,1),power_W=round(pw),W_mm2=round(pw/foot,2),TF_per_W=round(eff,2))
            res.append(best)
        out.append(dict(size=r['size'],hard=res))
    return out
# ---------- single unit feasibility ----------
def single_unit:
    # supply current at core voltage: I = P / V
    cur=[dict(power_W=p,V=v,amps=round(p/v)) for p,v in [(1800,0.65),(3600,0.65),(12000,0.65),(25000,0.62)]]
    # compound yield if EVERYTHING is one bonded stack: per-bond yield from registered 8-layer stack yield 0.89-0.99
    per=[0.89**(1/8),0.95**(1/8),0.99**(1/8)]
    dies_all=8+8*12+1+2   # 8 GPU layers + 8 HBM stacks x 12-high + CPU + 2 converter dies (ASSUMED counts)
    mono=[round(p**dies_all,3) for p in per]
    # modular-inside: pre-tested sub-stacks (KGD) bonded as units: 8 GPU layers + 8 HBM units + CPU + 2 conv = 19 bonds
    mod=[round(p**19,3) for p in per]
    parts=[('max GPU block (IMPROVE-, HGPUOWN1)','core, unchanged'),('HBM + memory towers','the towers beside/over the GPU; already counted in PK6 / towers - no double credit'),
           ('CPU core (#36 / HCPU3IN1 #214)','on-unit control/digital side; board hop removed; no opened figure so credited 0'),
           ('converters: bit/prism converter pair (#92 / #96 / HPRISMCV1 #216)','at the optical gate in the unit edge'),
           ('power converters (voltage regulators)','must sit in the base (#11) - see current table'),
           ('#11 base / interposer / package board','the crystal base'),('#265 SUPERUNIT + #266 RACKLINK','base extended to board + rack; short light/radio links'),
           ('#286 H-TREE SUPERLINK','equal-length tree from the unit centre (hex centre = shortest max reach)'),
           ('prism stack #7, reverse prism #19/HREVPRISM1, prism-converter pair #96','edge and long hops only'),
           ('cooling: #171, two-phase, HIMMERS1, double-layer fins, dimples/pimples','interlayer + two-face'),
           ('rack feet / pads (K1) + wrap of pieces and whole (K2) - PN-8A, /','the base underneath + flexible wrap around the unit'),
           ('Syldrun control (#107)','runs cooling, bursts, routing'),('altermagnet CrSb idle-hold + recorder ()','all layers'),
           ('improve-pass levers (format, wide-and-slow, HoldGate, guardband, cold)','already inside the core numbers')]
    blockers=[('power delivery current','1.8 kW at 0.65 V = ~2,800 A; 25 kW = ~40,000 A into one unit - needs on-unit converters in the base and many power layers (bench)'),
              ('one bonded stack yield','if all ~107 dies are bonded as one stack, unit yield falls to {}; pre-tested sub-stacks bonded as 19 units give {}'.format(mono,mod)),
              ('DRAM heat','memory tolerates less heat than logic, so HBM layers need their own cooling layer (public EP4823313 puts a cooling die between)'),
              ('light inside the stack','loses to hybrid bonds per bit; prisms stay at the edges/long hops'),
              ('reticle / package size','9.5-reticle CoWoS-L (~8,151 mm2, 2027) caps a package; bigger = wafer-scale (Cerebras 46,225 mm2) = P-max only'),
              ('serviceability','nothing can be swapped once bonded; keep a socketed/modular lesser mode'),
              ('rack feet/pads + wrap','mechanical; fine as the base/wrap of the module, not bonded silicon')]
    return dict(current=cur,per_bond_yield=[round(p,4) for p in per],dies_if_all_bonded=dies_all,yield_monolithic=mono,yield_modular_inside=mod,parts=parts,blockers=blockers,
                verdict='YES as one sealed unit (one module/SKU: crystal stack + base + wrap), modular inside; NO as one monolithic bonded stack at P-max power with today\'s yields and current delivery')
def run:
    S=surfaces
    R=dict(public=PUB,optics=optics,shapes=shape_geom,wafer=wafer,surfaces=S,P_hard_crystal=p_hard_crystal(S['power_mult_same_T']),P_hard_before=IMP['L5_P_hard'],single_unit=single_unit)
    R['io_gain']=dict(prism_vs_ring_W_saved=[round(t*1e-12*R['optics']['scaleup_bps'],1) for t in PUB['ring_tuning_pJb']],
                      of_1800W=[round(t*1e-12*R['optics']['scaleup_bps']/1800*100,2) for t in PUB['ring_tuning_pJb']])
    return R
def tests(R):
    t=[]
    t.append(('in-stack copper beats every optical mode per bit',max(R['optics']['modes']['copper_hybrid_bond_in_stack']['pJb'])<min(PUB['microled_tx_pJb'])))
    t.append(('passive prism saves only the tuning share (<15%)',all(0<x<0.15 for x in R['optics']['prism_heat_cut_vs_ring'])))
    t.append(('active boost costs >=0.25 pJ/b even on a 1.6 Tb/s bundle',min(R['optics']['boost_cost'][1]['pJb_per_boost'])>=0.25))
    t.append(('hex max reach < square',R['shapes']['hex']['max_r']<R['shapes']['square']['max_r']))
    t.append(('capsule tiles <100%',R['shapes']['capsule']['plane_tiling']<1))
    t.append(('surface power multiplier in [1,2)',all(1<=m<2 for m in R['surfaces']['power_mult_same_T'])))
    t.append(('P-hard crystal >= before',all(a['peak_fp8_PF']>=b['peak_fp8_PF']-1e-9 for x,y in zip(R['P_hard_crystal'],R['P_hard_before']) for a,b in zip(x['hard'],y['hard']))))
    t.append(('modular yield > monolithic',all(a>b for a,b in zip(R['single_unit']['yield_modular_inside'],R['single_unit']['yield_monolithic']))))
    t.append(('no over-unity',all(0<=x<1 for x in R['optics']['prism_heat_cut_vs_ring'])))
    return t
if __name__=='__main__':
    R=run; T=tests(R); R['tests']=[(a,bool(b)) for a,b in T]
    json.dump(R,open('SIM-CRYSTAL-.json','w'),indent=1,default=str)
    for a,b in T: print('PASS' if b else 'FAIL',a)
