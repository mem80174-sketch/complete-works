#!/usr/bin/env python3
# Runs for PN-9C (#379), #383, #384, #382 and cross-combinations. Dec 10, 2026.
# Labels: PUBLIC = published data/relation; DERIVED = arithmetic on public relations; SIM = model with ASSUMED inputs swept worst/mid/best.
import json, math, os
D = os.path.dirname(os.path.abspath(__file__)) + '/data/'
R = {}
# ---------- public data ----------
jan = {}
for ln in open(D+'janaf-H-064.txt').read.splitlines[2:]:
    p = ln.split('\t')
    try: jan[float(p[0])] = (float(p[5]), float(p[6]))
    except: pass
def jint(T):
    ks = sorted(k for k in jan if k>0)
    for a,b in zip(ks, ks[1:]):
        if a <= T <= b:
            f=(T-a)/(b-a); return tuple(jan[a][i]+f*(jan[b][i]-jan[a][i]) for i in range(2))
sat = {}
L = open(D+'nist-water-sat.txt').read.splitlines
hdr = L[0].split('\t'); ih_l = hdr.index('Enthalpy (l, kJ/kg)'); ih_v = hdr.index('Enthalpy (v, kJ/kg)'); ip = hdr.index('Pressure (kPa)')
for ln in L[1:]:
    p = ln.split('\t'); sat[float(p[0])] = dict(p_kPa=float(p[ip]), hfg=float(p[ih_v])-float(p[ih_l]))
# Greenspan 1977 Table 2, equilibrium RH (%) over saturated salt solutions, value and uncertainty
GS = {'lithium bromide': {25:(6.37,0.52),30:(6.16,0.47),40:(5.80,0.39),50:(5.53,0.31)},
      'lithium chloride': {25:(11.30,0.27),30:(11.28,0.24),40:(11.21,0.21),50:(11.10,0.22)},
      'magnesium chloride': {25:(32.78,0.16),30:(32.44,0.14),40:(31.60,0.13),50:(30.54,0.14)},
      'potassium carbonate': {25:(43.16,0.39),30:(43.17,0.50)}}
# USGS MCS 2026 net import reliance, 2025e (%), from the PDFs in usgs/
NIR = {'iron and steel':13,'chromium':79,'nickel':41,'aluminum':60,'copper':57,'zirconium ores':25,'yttrium':100,'rare-earth compounds and metals':67,
       'bismuth':92,'tellurium':25,'cobalt':79,'graphite (natural)':100,'manganese':100,'lithium':50,'salt':31,'bromine':0,'titanium':100,'silicon metal':50,'lime':0}
NIR_note = 'zirconium "<25", tellurium ">25", lithium ">50", silicon ">50" are bounds; bromine and lime: U.S. net exporter (E); counted 0'
# ================= PN-9C =================
pn = {}
share = {}
for T in [523.15,600,673.15,700,800,873.15,900,1000]:
    dH,dG = jint(T); share[str(T)] = round((dH-dG)/dH*100, 4)
pn['A1_heat_share_pct_of_splitting_energy (PUBLIC JANAF H-064, water gas)'] = share
# A2 graded zoning along the exhaust (DERIVED: exponential gas cooling T(x)=Ts+(Tin-Ts)exp(-x/L) to a 25 C sink, useful length ends at 100 C)
Ts=25.0; Tend=100.0
def xlen(Tin, T): return math.log((Tin-Ts)/(T-Ts)) if T < Tin else 0.0
def window(Tin, lo, hi):
    if Tin <= lo: return 0.0
    return xlen(Tin, lo) - xlen(Tin, min(hi, Tin))
zon = {}
for Tin in range(250, 951, 50):
    tot = xlen(Tin, Tend)
    so = window(Tin, 600, 1000)/tot; pr = window(Tin, 400, 600)/tot
    zon[Tin] = dict(solid_oxide_only=round(so,4), proton_only=round(pr,4), graded_combo=round(so+pr,4))
pn['A2_share_of_useful_duct_length_where_cells_conduct (DERIVED)'] = zon
pn['A2_note'] = 'Windows from the spec: proton ceramic 400-600 C, solid oxide 600-1000 C (lower ends set by test). Graded = both types placed in series down the duct ("combos", ).'
# A3 host-off hold by a heat store ( "stored to use accordingly"), relation only
pn['A3_host_off_hold'] = 'hold time t = (stored latent + sensible heat above the conducting threshold) / heat loss rate. No real store or insulation datasheet in the words; not computed. Leftover to watch.'
# A4 sizing to average with a fast buffer is computed in X2.
R['PN-9C'] = pn
# ================= #383 hybrid =================
# PUBLIC per-kg figures already in the filed PPA-17 [0075]: 1 kg Li-ion carries 1 kW for 8-15 min; 1 kg supercapacitor for 10-35 s.
e_b = {'worst':8/60*1000,'mid':11.5/60*1000,'best':15/60*1000}   # Wh/kg
e_c = {'worst':10/3600*1000,'mid':22.5/3600*1000,'best':35/3600*1000}
Crate = {'worst':1.0,'mid':2.0,'best':4.0}       # ASSUMED max battery C-rate (1/h)
p_c = {'worst':5000.0,'mid':10000.0,'best':15000.0}  # ASSUMED capacitor W/kg
usable_c = 0.75  # usable share of capacitor energy at half-voltage cut-off (1 - 0.5^2), PUBLIC E=1/2 C V^2
hy = {}
for case in ['worst','mid','best']:
    pb = e_b[case]*Crate[case]
    rows = []; wins = {'battery':0,'capacitor':0,'hybrid':0}
    for r in [1,2,3,5,10,20,50,100]:
        for tau in [0.1,1,10,60,600]:
            Pavg = 1000.0; Ppk = r*Pavg; E = Pavg*3600.0  # one hour of average load, Wh = 1000
            mb = max(E/3600.0/e_b[case]*1.0, Ppk/pb)
            mc = max(E/3600.0/(e_c[case]*usable_c), Ppk/p_c[case])
            mh = max(E/3600.0/e_b[case], Pavg/pb) + max((Ppk-Pavg)*tau/3600.0/(e_c[case]*usable_c), (Ppk-Pavg)/p_c[case])
            best = min((mb,'battery'),(mc,'capacitor'),(mh,'hybrid'))[1]; wins[best]+=1
            rows.append(dict(peak_to_avg=r, pulse_s=tau, mass_battery_kg=round(mb,4), mass_cap_kg=round(mc,4), mass_hybrid_kg=round(mh,4), lightest=best, hybrid_vs_battery=round(mh/mb,4)))
    hy[case] = dict(battery_W_per_kg=round(pb,4), wins_of_40=wins, rows=rows)
R['#383'] = dict(walk='capacitor share walked from 0 (battery only, where the owner started) through the hybrid to capacitor only; peak-to-average 1-100, pulse 0.1-600 s, one hour of 1 kW average load', results=hy,
  battery_peak_C_rate_cut='with the capacitor carrying (peak - average), the battery sees average power only: its peak C-rate falls by the factor peak/average',
  heating='PPA-17 [0082] relation: for pulsed load with duty d carried by a buffer, resistive heating in the cells falls by about the fraction 1-d (already filed)')
# ================= #384 =================
def stull(T, RH):  # Stull 2011, J. Appl. Meteor. Climatol. 50:2267, valid RH 5-99 %, T -20..50 C, PUBLIC
    return T*math.atan(0.151977*(RH+8.313659)**0.5)+math.atan(T+RH)-math.atan(RH-1.676331)+0.00391838*RH**1.5*math.atan(0.023101*RH)-4.686035
def dew(T, RH):  # Magnus (Alduchov and Eskridge 1996) PUBLIC
    a,b=17.625,243.04; g=math.log(RH/100)+a*T/(b+T); return b*g/(a-g)
def rh_eq(salt, T):
    t = GS[salt]; ks = sorted(t)
    if T <= ks[0]: return t[ks[0]][0]
    if T >= ks[-1]: return t[ks[-1]][0]
    for a,b in zip(ks,ks[1:]):
        if a<=T<=b: return t[a][0]+(T-a)/(b-a)*(t[b][0]-t[a][0])
eps = {'worst':0.5,'mid':0.7,'best':0.9}  # ASSUMED contactor effectiveness on the RH gap (internally cooled, isothermal)
de = {}
for salt in GS:
    for case,e in eps.items:
        gains=[]; dps=[]; grid=[]
        for T in [25,30,35,40,45]:
            for RH in [10,20,30,40,50,60,70,80]:
                req = rh_eq(salt, T)
                if RH <= req: grid.append((T,RH,0.0)); gains.append(0.0); continue
                RHo = max(5.0, RH - e*(RH-req))
                g = stull(T,RH)-stull(T,RHo); gains.append(g); dps.append(dew(T,RH)-dew(T,RHo)); grid.append((T,RH,round(g,4)))
        de[f'{salt} | {case}'] = dict(mean_extra_wetbulb_drop_C=round(sum(gains)/len(gains),4), max_C=round(max(gains),4), mean_extra_dewpoint_drop_C=round(sum(dps)/max(1,len(dps)),4))
R['#384'] = dict(C1_isothermal_drying_then_evaporative=de,
  C1_adiabatic_note='If the drying is adiabatic (no cooling of the salt liquid), the air stays on about the same wet-bulb line and evaporative cooling gains about 0 C. The gain needs the salt liquid cooled while it absorbs (internally cooled contactor), e.g. by the evaporative stage itself or night sky / ground. This is kept in the spec.',
  C1_floor='saturated-salt equilibrium RH (Greenspan 1977) is the driest the air can be brought to; working solutions are weaker',
  C2_regeneration_heat_kJ_per_kg_water={str(int(T)): round(sat[T]['hfg'],3) for T in [25.0,50.0,60.0,70.0,80.0,90.0] if T in sat},
  C2_note='heat to drive one kg of water out of the salt liquid is at least the latent heat at the regeneration temperature (plus a heat of dilution not computed here); the same kg re-absorbed later gives latent cooling of h_fg at the supply temperature')
# ================= #382 =================
iso = {}
for n in range(1,7):
    phis=[k*math.pi/n for k in range(n)]
    vals=[sum(abs(math.sin(th-p)) for p in phis) for th in [i*math.pi/3600 for i in range(3600)]]
    iso[n]=dict(min_over_max=round(min(vals)/max(vals),4))
shapes = {'triangle': dict(P_over_sqrtA=round(3*math.sqrt(4/math.sqrt(3)),4)), 'square': dict(P_over_sqrtA=4.0), 'hexagon': dict(P_over_sqrtA=round(math.sqrt(8*math.sqrt(3)),4))}
# Fleck, Deshpande, Ashby 2010 (Proc. R. Soc. A 466:2495) in-plane stiffness: hexagonal 1.5 rho^3 (bending); triangulated and Kagome rho/3 (stretching)
stiff = {}
for rho in [0.01,0.02,0.05,0.1,0.2,0.3]:
    stiff[rho]=dict(hexagonal=1.5*rho**3, triangulated_or_kagome=rho/3, ratio_tri_over_hex=round((rho/3)/(1.5*rho**3),4))
R['#382'] = dict(D1_interlock_isotropy_min_over_max_by_number_of_lamella_orientations=iso,
  D1_note='resistance to in-plane sliding of an interlocked layer, summed |sin| over lamella sets spaced evenly over 180 degrees; Widmanstatten octahedrites have 4 lamella sets ({111}), seen as 2 to 4 sets in a section (PUBLIC)',
  D2_cell_shapes_perimeter_over_sqrt_area=shapes, D2_in_plane_stiffness_over_solid=stiff,
  D2_note='3 lamella sets at 60 degrees form a triangulated or Kagome net (stretch-dominated, in-plane isotropic); a hex comb is bending-dominated')
# ================= cross-combinations =================
X = {}
# X1 PN-9C warm loop -> #384 overnight regeneration ( cooling plus heat;  stored to use accordingly)
heat_kW = 40.0
used = {'worst':0.518,'mid':0.730,'best':0.876}; elec = {'worst':0.053,'mid':0.124,'best':0.199}  # PN-9C spec 6.1 (SIM)
eta = {'worst':0.5,'mid':0.7,'best':0.85}  # ASSUMED regenerator thermal efficiency
x1 = {}
for c in used:
    q = heat_kW*(used[c]-elec[c])
    w = q*eta[c]/sat[80.0]['hfg']*3600   # kg water per hour driven out at 80 C
    cool = w*sat[25.0]['hfg']/3600        # kW latent cooling when re-absorbed at 25 C
    x1[c]=dict(warm_heat_kW=round(q,4), water_out_kg_per_h=round(w,4), latent_cooling_kW=round(cool,4), cooling_per_kW_host_heat=round(cool/heat_kW,4))
X['X1 PN-9C x #384'] = x1
# X2 PN-9C split cell sized to average with a fast buffer (#383;  "all my battery energy engines stuff")
X['X2 PN-9C x #383'] = {r: dict(cell_area_vs_peak_sizing=round(1/r,4)) for r in [1,2,3,5,10]}
# X3 #382 x #383: cylindrical cells in a hex vs square layer (PUBLIC geometry)
X['X3 #382 x #383 packing'] = dict(hex=round(math.pi/(2*math.sqrt(3)),6), square=round(math.pi/4,6), gain_pct=round((math.pi/(2*math.sqrt(3)))/(math.pi/4)*100-100,4), overlap='PPA-17 [0082] already seats cells in a honeycomb')
# X4 #382 x #384: contactor channel surface per volume at equal channel area
X['X4 #382 x #384 channel surface'] = dict(triangle_vs_square_pct=round(shapes['triangle']['P_over_sqrtA']/4*100-100,4), hex_vs_square_pct=round(shapes['hexagon']['P_over_sqrtA']/4*100-100,4))
# X5 #384 x filed PPA-17 breathable skin / PPA-4 adiabatic assist: wet-bulb floor lowered by C1 (lithium chloride, mid)
X['X5 #384 x PPA-17 [0127]-[0128] / PPA-4'] = dict(floor_drop_mean_C=de['lithium chloride | mid']['mean_extra_wetbulb_drop_C'], floor_drop_max_C=de['lithium chloride | mid']['max_C'])
# X6 #382 lamella sets x #386 shaper arms (arms through the hub in n directions)
X['X6 #382 x #386 arms'] = dict(plus_2dirs_4arms=iso[2]['min_over_max'], sixarm_60deg_3dirs=iso[3]['min_over_max'], plus_and_X_4dirs_8arms=iso[4]['min_over_max'])
X['not computed'] = ['#382 x PN-9C jacket/frame (): no load or thermal input in the words',
  '#383 x #386 shaper drive buffer: #386 has no drive power profile', '#384 x #386 drying a granular bed: no public exact moisture-friction relation used',
  '#383 x #384: no linking words']
R['combos'] = X
R['NIR_pct_2025e']=NIR; R['NIR_note']=NIR_note
json.dump(R, open(os.path.dirname(os.path.abspath(__file__))+'/RUNS-RESULTS.json','w'), indent=1, default=str)
print(json.dumps({'A1':share,'A2_650':zon[650],'A2_450':zon[450],'A2_800':zon[800],'hyb_wins':{c:hy[c]['wins_of_40'] for c in hy},'iso':iso,'X1':x1,'X3':X['X3 #382 x #383 packing'],'X4':X['X4 #382 x #384 channel surface'],'X5':X['X5 #384 x PPA-17 [0127]-[0128] / PPA-4'],'X6':X['X6 #382 x #386 arms'],'de_LiCl':{k:v for k,v in de.items if 'chloride' in k}, 'stiff0.1':stiff[0.1]}, indent=0))
