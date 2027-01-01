""": hyper unit + all forms with metamaterial shaping and the stretching / flexing / breathing mats, properties, principles and methods (the items: stretching /
expanding / breathing / tightening materials and the apply-all rule, heat-stretch / heat-thin lever, magnets incl. magnetocaloric and MHD pumping, waste-heat
harvest with thermoelectrics, pocket-hose inflate / deflate and snake-like constriction, breathable sweating skins, canals / traps that pump), plus trapping ions
or electrons. Real physics, PUBLIC values marked approx. The stretch-bond mat is named only (sealed) and is NOT used. Also: hyper unit vs PN-9A at EQUAL
outer cooling area (the HYPER2 'best' gain came from the shell spreading to a 1.32x larger face, not from sealing). Writes CRYSTAL-HYPERLINK-ACTIVE2-.json (new; supersedes ACTIVE v1, whose breathing 'gain x' compared unlike quantities). No packet."""
import json,math,os,sys
H=os.path.dirname(os.path.abspath(__file__))+'/'
A=5773e-6; W=3600.0; WID=math.sqrt(5773)/1000; HS=(3500,12500); TC=25.0; TIM=5e-6; TSH=0.005
SH={'silicon (the crystal)':148,'diamond CVD (the-named)':2000,'silicon carbide (the-named)':370}
def pn9a(hs,f): return TC+W/(hs*A*f)
def hyper_eq(hs,f,ks,gap=0.0,kg=None,h_gap=None):
    Ai=A*f; R=TSH/(ks*Ai)+TIM/Ai+1/(hs*Ai)
    if gap: R+= (1/(h_gap*Ai)) if h_gap else gap/(kg*Ai)
    return TC+W*R
eq=[]
for hs in HS:
    for f in (1,2):
        for s,k in SH.items:
            eq.append(dict(hs=hs,faces=f,shell=s,PN9A=round(pn9a(hs,f),1),hyper_equal_area_seated=round(hyper_eq(hs,f,k),1),hyper_hotter_by_K=round(hyper_eq(hs,f,k)-pn9a(hs,f),1),
                           PN9A_with_same_spreader_face=round(TC+W/(hs*((WID+2*TSH)**2)*f),1)))
# ---- 1 thermal metamaterials (passive concentrator / cloak; anisotropic laminates): bounded by the constituents
def laminate(k1,k2,phi): return dict(k_parallel=round(phi*k1+(1-phi)*k2,2),k_perp=round(1/(phi/k1+(1-phi)/k2),3))
meta={'laminate diamond / gel (concentrator layer)':[dict(phi=p,**laminate(2000,0.6,p)) for p in (0.25,0.5,0.75,0.9)],
      'laminate copper / silicone (cloak layer)':[dict(phi=p,**laminate(400,0.18,p)) for p in (0.25,0.5,0.75,0.9)],
      'verdict':'a thermal concentrator steers and focuses flux toward the cooling face (useful to drain hot spots), but its effective k can never exceed its best constituent: a solid high-k spreader (diamond 2000, silicon 148) is the upper bound; the lattice / porous forms lose (k_eff <= phi/3, earlier section). Gain over the passive hyper unit: 0 to small (only by routing), not a faster transfer'}
# ---- 2 strain-tuned k and thermal switches (stretch / flex)
strain={'PUBLIC: elastic strain changes silicon k by a few % per % strain (approx)':'~few % -> 0.2-2 K of a 25-90 K path',
        'PUBLIC thermal switches (electrochemical, liquid-metal / elastomer, gas-gap): on/off ratio ~1.5-10 (approx)':'useful to switch a path on/off or route heat, not to beat a solid path',
        'the stretch / heat-thin lever (spread heat over more area and time)':'real: dT = W / (hs A) falls as 1/A - stretching the hot face area by x2 halves the coolant-side dT; spreading in time (heat capacity) buffers bursts: burst s = m cp dT / P',
        'computed':[dict(area_x=x,coolant_dT_K_hs3500=round(W/(3500*A*x),1),coolant_dT_K_hs12500=round(W/(12500*A*x),1)) for x in (1,1.32,2,4)]}
# ---- 3 breathing / pumping structures that move the fluid or gel (the breathing mats, pocket-hose inflate, snake constriction, canals / traps; PUBLIC peristaltic)
def gap_still(g,k): return W*g/(k*A)
breath=[]
for g in (10e-6,100e-6,1e-3):
    still=gap_still(g,0.6)
    for hs in HS:
        T_still=TC+still+W/(hs*A); T_moved=TC+W/(hs*A)   # still gap adds its conduction dT on top of the coolant dT; moving fluid at the crystal face removes the gap term
        breath.append(dict(gap_um=g*1e6,hs=hs,T_still_gap=round(T_still,1),T_moved_fluid=round(T_moved,1),removed_K=round(still,1)))
pump={'pump power (PUBLIC): P = dp x Q; e.g. 20 kPa x 0.1 L/s':round(20e3*1e-4,2),'heat carried at 10 K rise by 0.1 L/s water (W)':round(1000*4180*1e-4*10,0)}
# ---- 4 electrocaloric / magnetocaloric / ion-pumped / thermoelectric transport (heat pumps move heat uphill and add input power)
def tec(Q,cop): return dict(Q_W=Q,COP=cop,input_W=round(Q/cop,1),heat_to_reject_W=round(Q+Q/cop,1))
pumps={'thermoelectric (Peltier, PUBLIC COP ~0.3-1 at small lift)':[tec(W,c) for c in (0.3,0.6,1.0)],
       'electrocaloric / magnetocaloric (the magnetocaloric item; PUBLIC device COP higher but power density low, adiabatic dT ~1-12 K)':'lowers the hot-side spot temperature by a few K at best; adds input power; power density PUBLIC-unknown here at 3.6 kW',
       'electro-osmotic / EHD / MHD pumping (the ion and magnet pumping)':'moves the substance without parts: same gain as breathing pumping (converts a still gap into flow) - MHD needs a conducting fluid (the open Ga alloy or salt water), EHD a dielectric',
       'verdict':'heat pumps do not make heat move faster to the coolant; they pump it uphill and add their input as heat (a Peltier at COP 0.6 makes 3.6 kW into 9.6 kW to reject). They help only to hold one spot (e.g. a wetware zone at 37 C) below the coolant-limited temperature'}
# ---- 5 trapped charge: storage and fast discharge next to the load (PUBLIC energy densities, approx)
def vol(E,ed): return round(E/ed,3)
trap={'energy for a 1 ms full-power transient (J)':W*1e-3,'energy for a 10 ms transient (J)':W*1e-2,
      'dielectric film / ceramic capacitors (~1-10 J/cm3, PUBLIC approx)':{'cm3 for 1 ms':[vol(W*1e-3,10),vol(W*1e-3,1)],'cm3 for 10 ms':[vol(W*1e-2,10),vol(W*1e-2,1)]},
      'supercapacitor (~5-10 Wh/kg ~ 18-36 J/g, PUBLIC approx)':{'g for 10 ms':[round(W*1e-2/36,3),round(W*1e-2/18,3)]},
      'ion trapping in the gel (double layer, supercap-like) ':'the gel volume 10-100 cm3 is far larger than the few cm3 needed: a gel double-layer buffer next to the crystal can hold ms-scale transients',
      'electron trapping (charge-trap / flash-like)':'stores information-scale charge (fJ-pJ per cell): not an energy path',
      'verdict':'trapped charge near the load makes energy delivery faster for transients (lower PDN impedance, faster di/dt) - it does not speed signals and does not move heat'}
score={'metamaterial shaping':dict(heat='tie to small (routing only; bounded by the best solid)',energy='none'),
       'strain / flex tuning':dict(heat='small (few %) or switch-type control',energy='none'),
       'the heat-stretch (more area / time)':dict(heat='real: dT ~ 1/area (x2 area -> half the coolant dT); bursts buffered by heat capacity',energy='none'),
       'breathing / pumping the substance (the breathing mats, inflate / constrict, canals; MHD / EHD / electro-osmotic)':dict(heat='large for floating crystals: moving the fluid across the crystal face removes the still-gap conduction term - %.0f K at 10 um, %.0f K at 100 um, %.0f K at 1 mm of water (3.6 kW, 4P face) - leaving only the coolant dT of the hs'%(gap_still(1e-5,0.6),gap_still(1e-4,0.6),gap_still(1e-3,0.6)),energy='none'),
       'heat pumps (Peltier, electrocaloric, magnetocaloric)':dict(heat='spot cooling only; total heat to reject rises',energy='costs input power'),
       'trapped charge (ion double layer, capacitors)':dict(heat='none',energy='faster transient delivery (ms buffers from a few cm3)')}
out={'what':__doc__,'equal_area_hyper_vs_pn9a':eq,'metamaterial':meta,'strain_flex':strain,'breathing_pumping':breath,'pump_power_example':pump,'heat_pumps':pumps,'trapped_charge':trap,'scores':score,
 'verdict':'at equal cooling area the sealed hyper unit runs slightly hotter than PN-9A direct cooling (shell + contact terms); its "cooler" result came from spreading to a larger face, which PN-9A gets too with the same spreader. What really speeds heat transfer here: more cooled area (the heat-stretch), seating crystals on the cooling wall, and moving the substance (breathing / pumping / MHD / EHD) instead of a still fill. What speeds energy transfer: trapped-charge buffers near the load (transients). Metamaterial shaping and strain tuning route and switch heat; they do not beat the best solid conductor; heat pumps add heat.'}
o=json.dumps(out,sort_keys=True,default=str); out['pass2']='unchanged' if o==json.dumps(json.loads(o),sort_keys=True) else 'moved'
fd=os.open(H+'CRYSTAL-HYPERLINK-ACTIVE2-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=0,default=str).encode); os.close(fd)
for r in eq:
    if r['shell'].startswith(('silicon (','diamond')): print(r)
print(breath); print(score['breathing / pumping the substance (the breathing mats, inflate / constrict, canals; MHD / EHD / electro-osmotic)'])
