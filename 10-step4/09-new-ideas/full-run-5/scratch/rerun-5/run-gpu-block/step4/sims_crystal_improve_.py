""": improve the crystal single unit to the max. Targets the walls: power delivery, memory heat, no-swap, package size, light in stack.
MODEL-ONLY, needs bench. Public anchors inline. ASSUMED ranges -> sealed OI-19..OI-24."""
import json, math, numpy as np, importlib.util
spec=importlib.util.spec_from_file_location('imp','sims_improve_.py'); imp=importlib.util.module_from_spec(spec); spec.loader.exec_module(imp)
IMP=json.load(open('SIM-IMPROVE-.json')); CRY=json.load(open('SIM-CRYSTAL-.json'))
CASES=(0,1,2); VMIN=(0.68,0.65,0.62)
PUB=dict(
 pdn_lateral_uohm=50, pdn_vertical_uohm=5,          # Vicor 2019 AI HW Summit: lateral 50 uOhm vs vertical 5 uOhm
 pdn_lateral_frac=0.10, pdn_vertical_frac=0.03,     # Infineon: 2,000 A lateral ~180 W (>10 %), vertical ~50 W (~3 %), -70 %
 gcm_A=1000, gcm_mm2=33*30,                         # Vicor GCM 33x30 mm, 1,000 A continuous (1,800 A peak)
 powervia_droop_cut=0.30, powervia_freq=0.06,       # Intel VLSI 2023: >30 % droop, 6 % (6.7 %) freq
 hbm_trip=(85,95), hbm_trip_new=(95,105),           # OCP 30C coolant 2024: early HBM 85/95 C, later 95/105 C
 refresh_bw=(1.0,0.91,0.73), refresh_energy_share=0.12,  # UCLA (from [9]): 1x/2x/4x refresh BW; refresh 12 % of HBM energy
 r_microbump=4.2, r_hybrid=1.2,                     # mm2K/W interface (Electronics 2025 review)
 coolant_C=30,                                      # OCP 30 C coolant roadmap
 hbm4_W=35.1,                                       # Samsung JEDEC forum 2024: HBM4 logic-base 35.1 W
 reticle=858, cowos_9p5=8151, cowos_14=14*858, wafer_scale=46225,   # TSMC (9.5x 2027, 14x 2028 planned), Cerebras WSE-3
)
# ---------- helpers ----------
def g(f,i):
    v=max(VMIN[i],imp.v_of_f(f)); return 1/(imp.DYN*(v/imp.VNOM)**2+imp.SPLIT['static']*(v/imp.VNOM))
def solve(units,f0,eff0,budget,foot,wlim,m,i,fmax=2.4,mac=8192,absolute=False):
    best=None
    for f in np.linspace(0.3,fmax,211):
        eff=(eff0*m*g(f,i)) if absolute else (eff0*m*g(f,i)/g(f0,i)); pk=2*units*mac*f*1e9; pw=pk/(eff*1e12)
        if pw<=budget*1.0001 and pw/foot<=wlim: best=(round(float(f),2),round(pk/1e15,2),round(pw),round(eff,2))
    return best
# ---------- L1 power delivery ----------
def power_delivery:
    out={}
    I=1800/0.65
    modes={'lateral 2-side (public)':50e-6,'the multi-side via rack pads (4 sides)':25e-6,'lateral-vertical mix (public ~4x)':12.5e-6,
           'vertical converters in base (public)':5e-6,'base + 4-side pads + H-tree power':5e-6/1.5}
    out['pdn_loss_at_1p8kW']={k:dict(R_uohm=round(r*1e6,2),W=round(I*I*r),pct=round(I*I*r/1800*100,1)) for k,r in modes.items}
    out['input_48V_A']=round(1800/48,1); out['input_800V_A']=round(1800/800,2)
    # backside power on die: droop cut 30 % of a 5/7.5/10 % droop margin (ASSUMED) -> V margin back -> perf/W
    dm=(0.05,0.075,0.10); out['backside_perfW_x']=[round(1/(1-PUB['powervia_droop_cut']*d)**2,3) for d in dm]
    # delivery cap from geometry: GCM-class modules under the base + around the hex perimeter (rack-pad sides)
    caps=[]
    for r in IMP['rows']:
        if r['tier']!='P': continue
        foot=r['footprint_after_mm2'][0]; nb=int(foot//PUB['gcm_mm2']); per=3.722*math.sqrt(foot); ns=int(per//33)
        prod={'T1 edge':600,'T2 workstation':2000}.get(r['size'],1e12)
        caps.append(dict(size=r['size'],foot=foot,base_modules=nb,side_modules=ns,amps=(nb+ns)*PUB['gcm_A'],product_cap_W=prod if prod<1e12 else None,cap_W=[round(min(prod,(nb+ns)*PUB['gcm_A']*v)) for v in VMIN]))
    out['delivery_caps_P']=caps
    return out
# ---------- L2 memory heat ----------
def memory_heat:
    res=[]
    for q in (1.0,2.0):          # GPU flux W/mm2 passing up through the HBM if stacked without a tunnel
        for name,r,through in [('HBM on GPU, microbumps, no tunnel',PUB['r_microbump'],True),('HBM on GPU, hybrid bond, no tunnel',PUB['r_hybrid'],True),
                               ('tunnel layer between + hybrid bond + hollow core',PUB['r_hybrid'],False)]:
            hbm_q=PUB['hbm4_W']/121.0   # ASSUMED 11x11 mm HBM footprint
            qq=(q+hbm_q) if through else hbm_q
            n=12; dT=qq*n*r*(1 if through else 0.5)   # core/tunnel cools both ends -> half path (ASSUMED)
            T=PUB['coolant_C']+dT
            lvl=0 if T<PUB['hbm_trip'][0] else (1 if T<PUB['hbm_trip'][1] else 2)
            res.append(dict(gpu_flux=q,case=name,dT=round(dT,1),T_C=round(T,1),refresh=['1x','2x','4x'][lvl],bw=PUB['refresh_bw'][lvl],refresh_energy_x=[1,2,4][lvl]))
    return res
# ---------- L3 no-swap: spares + Syldrun reroute + pre-tested sub-stacks ----------
def spares:
    per=CRY['single_unit']['per_bond_yield']; n=19; out=[]
    for s in (0,1,2):
        y=[]
        for p in per:
            N=n+s; y.append(round(sum(math.comb(N,k)*(1-p)**k*p**(N-k) for k in range(s+1)),4))
        out.append(dict(spare_units=s,unit_yield=y,extra_silicon_pct=round(s/n*100,1)))
    return out
# ---------- L4 package size ----------
def package_size(m_eff,caps):
    rows=[r for r in IMP['rows'] if r['size']=='T4 hyperscale' and r['tier']=='P'][0]
    dens=rows['units_after'][0]/rows['footprint_after_mm2'][0]   # units per mm2 at 4 layers
    lim=[2.0*x for x in (1.031,1.167,1.357)]; lim=[2.0*1.031,4.0*1.167,8.0*1.357]
    out=[]
    for name,foot in [('9.5-reticle CoWoS-L (2027)',PUB['cowos_9p5']),('14-reticle CoWoS (2028, planned)',PUB['cowos_14']),('wafer-scale (Cerebras-class)',PUB['wafer_scale'])]:
        res=[]
        for i in CASES:
            layers=(4,6,8)[i]; U=int(dens*foot*layers/4)
            nb=int(foot//PUB['gcm_mm2']); ns=int(3.722*math.sqrt(foot)//33); cap=(nb+ns)*PUB['gcm_A']*VMIN[i]
            b=solve(U,None,rows['eff_noL2_TFW'][i],cap,foot,lim[i],m_eff[i],i,absolute=True)
            res.append(dict(layers=layers,units=U,cap_W=round(cap),clock=b[0],PF=b[1],W=b[2],TFW=b[3]) if b else None)
        out.append(dict(option=name,foot_mm2=foot,res=res))
    return out
# ---------- L5 light inside stack ----------
def light:
    ratio=IMP['L3_short_hops']['optical_vs_vertical_x_worse']
    return dict(in_stack_light_x_worse=ratio,fix='copper hybrid bonds for every vertical hop + electrical HoldGate hold; light only for hops beyond the 7.5-11 mm crossover (H-tree trunks across 14-reticle / wafer-scale crystals, unit-to-unit)',
                gain_new='0 at chip level (the loss case is designed out); W2 light path removing store-and-feed (, K4/PN-8A) and W7 diodes on necessary wires () kept as context, no figure')
# ---------- other: burst on gel buffer ----------
def burst:
    r=[x for x in IMP['rows'] if x['size']=='T4 hyperscale' and x['tier']=='M'][0]; out=[]
    for i in CASES:
        b=solve(r['units_after'][i],r['clock_after_GHz'][i],r['eff_after_TFW'][i],1.1*r['budget_W'],1e9,1e9,1.0,i)
        out.append(dict(PF_burst=b[1],clock=b[0]))
    return out
def run:
    PD=power_delivery; MH=memory_heat; SP=spares
    m=PD['backside_perfW_x']
    rows=[]
    for r in IMP['rows']:
        new=[]
        for i in CASES:
            mac=r['peak_after_PF'][i]*1e15/(2*r['units_after'][i]*r['clock_after_GHz'][i]*1e9); mac=4096 if mac<6000 else 8192
            b=solve(r['units_after'][i],r['clock_after_GHz'][i],r['eff_after_TFW'][i],r['budget_W'],r['footprint_after_mm2'][i],1e9,m[i],i,mac=mac)
            new.append(b)
        rows.append(dict(size=r['size'],tier=r['tier'],W=r['budget_W'],PF_before=r['peak_after_PF'],TFW_before=r['eff_after_TFW'],
                         PF_after=[b[1] for b in new],TFW_after=[b[3] for b in new],clock_after=[b[0] for b in new]))
    # P run harder with geometry delivery caps (instead of the old 8 / 12-25 kW caps) + crystal surfaces
    lim=[2.0*1.031,4.0*1.167,8.0*1.357]; ph=[]
    capmap={c['size']:c for c in PD['delivery_caps_P']}
    for r in IMP['rows']:
        if r['tier']!='P': continue
        res=[]
        for i in CASES:
            layers=(4,6,8)[i]; U=int(r['units_after'][i]*layers/4); foot=r['footprint_after_mm2'][i]
            b=solve(U,None,r['eff_noL2_TFW'][i],capmap[r['size']]['cap_W'][i],foot,lim[i],m[i],i,absolute=True)
            res.append(dict(layers=layers,units=U,cap_W=capmap[r['size']]['cap_W'][i],clock=b[0],PF=b[1],W=b[2],TFW=b[3],W_mm2=round(b[2]/foot,2)) if b else None)
        ph.append(dict(size=r['size'],res=res))
    ph_burst=[]
    for r in IMP['rows']:
        if r['tier']!='P': continue
        c=capmap[r['size']]; res=[]
        for i in CASES:
            layers=(4,6,8)[i]; U=int(r['units_after'][i]*layers/4); foot=r['footprint_after_mm2'][i]
            b=solve(U,None,r['eff_noL2_TFW'][i],(c['cap_W'][i] if c['product_cap_W'] else c['cap_W'][i]*1.8),foot,lim[i],m[i],i,absolute=True)
            res.append(dict(PF=b[1],W=b[2],clock=b[0],TFW=b[3]) if b else None)
        ph_burst.append(dict(size=r['size'],res=res))
    R=dict(P_hard_burst_peakA=ph_burst,public=PUB,power=PD,memory=MH,spares=SP,rows=rows,P_hard_new=ph,P_hard_before=CRY['P_hard_crystal'],package=package_size(m,PD['delivery_caps_P']),light=light,burst=burst)
    return R
def tests(R):
    t=[]
    t.append(('vertical PDN loss < lateral',R['power']['pdn_loss_at_1p8kW']['vertical converters in base (public)']['W']<R['power']['pdn_loss_at_1p8kW']['lateral 2-side (public)']['W']))
    t.append(('backside perf/W in [1,1.1)',all(1<=x<1.1 for x in R['power']['backside_perfW_x'])))
    t.append(('PF after >= before (same power)',all(a>=b-0.02 for r in R['rows'] for a,b in zip(r['PF_after'],r['PF_before']))))
    t.append(('tunnel keeps HBM at 1x refresh at 2 W/mm2',[x for x in R['memory'] if x['gpu_flux']==2.0 and x['case'].startswith('tunnel')][0]['refresh']=='1x'))
    t.append(('spares raise yield',all(a>b for a,b in zip(R['spares'][1]['unit_yield'],R['spares'][0]['unit_yield']))))
    t.append(('no over-unity: yields <=1',all(y<=1 for s in R['spares'] for y in s['unit_yield'])))
    return t
if __name__=='__main__':
    R=run; T=tests(R); R['tests']=[(a,bool(b)) for a,b in T]; json.dump(R,open('SIM-CRYSTAL-IMPROVE-.json','w'),indent=1)
    for a,b in T: print('PASS' if b else 'FAIL',a)
    print(json.dumps(R['power']['pdn_loss_at_1p8kW']),R['power']['backside_perfW_x']); print(R['power']['delivery_caps_P'])
    for x in R['memory']: print(x)
    print(R['spares'])
    for r in R['rows']: print(r['size'],r['tier'],r['PF_before'],r['PF_after'],r['TFW_before'],r['TFW_after'],r['clock_after'])
    for a,b in zip(R['P_hard_new'],R['P_hard_before']): print(a['size'],[(x['PF'],x['W'],x['clock'],x['TFW'],x['W_mm2']) if x else None for x in a['res']],[h['peak_fp8_PF'] for h in b['hard']])
    for p in R['package']: print(p['option'],[(x['PF'],x['W'],x['clock'],x['TFW'],x['cap_W']) if x else None for x in p['res']])
    print(R['burst'])
    for a in R['P_hard_burst_peakA']: print('burst',a['size'],[(x['PF'],x['W'],x['clock']) if x else None for x in a['res']])
