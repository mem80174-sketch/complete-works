#!/usr/bin/env python3
"""Barge-road mobile submerged tunnel sections + shore/subsea docking bays.
Public physics only. No claims. Nothing built. Tags: [PUBLISHED] [MODELED] [DERIVED] [ASSUMED].
"""
import math, json
rho_w = 1025.0     # [PUBLISHED] typical seawater kg/m3 (standard oceanographic value)
g = 9.80665        # [PUBLISHED] standard gravity
p0 = 101325.0      # [PUBLISHED] 1 atm Pa
rho_s = 7850.0     # [PUBLISHED] structural steel
E = 205e9; nu = 0.30   # [PUBLISHED] steel
SF = 1.5           # [ASSUMED] collapse safety factor sweep point
steels = {"S355 (355 MPa)": 355e6, "HY-80 (552 MPa)": 552e6}   # [PUBLISHED] nominal yield
depths = [50, 100, 200, 300]
R = {}

def pamb(d): return rho_w*g*d       # gauge hydrostatic [DERIVED]

def collapse(Di, t, Ls, Lb, sy, hf=0.25, tf=0.02, bfl=0.12, tfl=0.03):
    """ring-stiffened circular tube, external pressure. returns dict of modes [DERIVED, textbook von Mises / Johnson-Ostenfeld]"""
    Rm = Di/2 + t/2
    Af = hf*tf + bfl*tfl
    d = t/2 + (hf*tf*(hf/2) + bfl*tfl*(hf+tfl/2))/Af   # frame centroid from plate midplane
    be = min(Ls, 1.56*math.sqrt(Rm*t)+tf)
    Ap = be*t
    zc = Af*d/(Ap+Af)
    If = (tf*hf**3/12 + bfl*tfl**3/12)
    I = Ap*zc**2 + Af*(d-zc)**2 + be*t**3/12 + If
    teq = t + Af/Ls
    def vm(Lc, tm, Dbend):
        lam = math.pi*Rm/Lc
        best = 1e30
        for n in range(2, 40):
            m = (E*tm/Rm)/((n*n-1+lam*lam/2)*(n*n/lam/lam+1)**2)
            b = Dbend/Rm**3*(n*n-1+(2*n*n-1-nu)*lam*lam/(n*n+lam*lam))
            best = min(best, m+b)
        return best
    # inter-frame shell buckling: length Ls, plate bending E t^3/(12(1-nu^2))
    pel_shell = vm(Ls, t, E*t**3/(12*(1-nu**2)))
    py_shell = sy*t/Rm
    # general instability: length Lb between bulkheads, smeared frames
    pel_gen = vm(Lb, teq, E*I/Ls)
    py_gen = sy*teq/Rm
    def jo(pel, py):   # Johnson-Ostenfeld plasticity correction
        if pel <= 0.5*py: return pel
        return py*(1-py/(4*pel))
    pc_shell = jo(pel_shell, py_shell)
    pc_gen = jo(pel_gen, py_gen)
    return {"pc_shell":pc_shell, "pc_gen":pc_gen, "py_midbay":py_shell, "pc":min(pc_shell, pc_gen, py_shell), "teq":teq, "Af":Af, "Rm":Rm}

def thickness_for(Di, p_req, Ls, Lb, sy):
    lo, hi = 0.004, 0.40
    for _ in range(60):
        mid = (lo+hi)/2
        if collapse(Di, mid, Ls, Lb, sy)["pc"] >= p_req: hi = mid
        else: lo = mid
    return hi

def frame_mass_per_m(Di, t, Ls):
    c = collapse(Di, t, Ls, 25.0, 355e6)
    return rho_s*c["Af"]*2*math.pi*c["Rm"]/Ls        # kg per m length [DERIVED]

# ------------------------------------------------------------------ 1. collapse pressure vs depth, thickness, stiffening
Di = 9.0   # [ASSUMED] two-lane road bore
Ls = 1.0   # [ASSUMED] frame spacing m
Lb = 25.0  # [ASSUMED] bulkhead spacing m
tab = []
for sname, sy in steels.items():
    for d in depths:
        preq = SF*pamb(d)
        t_ring = thickness_for(Di, preq, Ls, Lb, sy)
        # unstiffened: Ls = Lb (no frames)  -> use tiny frame so Af~0: emulate by Ls=Lb and frame area 0 through bigger bay
        # unstiffened long tube: 
        lo, hi = 0.004, 0.6
        for _ in range(60):
            mid=(lo+hi)/2
            Rm=Di/2+mid/2
            lam=math.pi*Rm/Lb
            best=1e30
            for n in range(2,40):
                pel=(E*mid/Rm)/((n*n-1+lam*lam/2)*(n*n/lam/lam+1)**2)+E*mid**3/(12*(1-nu**2))/Rm**3*(n*n-1+(2*n*n-1-nu)*lam*lam/(n*n+lam*lam))
                best=min(best,pel)
            py=sy*mid/Rm
            pc = best if best<=0.5*py else py*(1-py/(4*best))
            pc = min(pc,py)
            if pc>=preq: hi=mid
            else: lo=mid
        t_plain = hi
        c = collapse(Di, t_ring, Ls, Lb, sy)
        m_ring = rho_s*math.pi*(Di+t_ring)*t_ring + frame_mass_per_m(Di, t_ring, Ls)
        m_plain = rho_s*math.pi*(Di+t_plain)*t_plain
        tab.append({"steel":sname,"depth_m":d,"p_hydro_MPa":pamb(d)/1e6,"p_design_MPa":preq/1e6,
            "t_ring_stiffened_mm":t_ring*1e3,"t_unstiffened_mm":t_plain*1e3,
            "pc_ring_MPa":c["pc"]/1e6,"mode_limit":"shell" if c["pc"]==c["pc_shell"] else ("general" if c["pc"]==c["pc_gen"] else "yield"),
            "steel_t_per_100m_ring":m_ring*100/1e3,"steel_t_per_100m_plain":m_plain*100/1e3,
            "t_over_D_ring":t_ring/Di})
R["collapse"] = tab

# hexagonal outer skin vs circular: flat panel clamped long plate sigma = p b^2/(2 t^2)  [DERIVED]
hexrows=[]
for sname, sy in steels.items():
    for d in depths:
        preq = SF*pamb(d)
        a = Di/2 / math.cos(math.pi/6)        # side length of hexagon circumscribing circle of dia Di  (inradius Di/2)
        t_hex = a*math.sqrt(preq/(2*sy))
        t_circ = preq*(Di/2)/sy               # yield-only thin wall
        hexrows.append({"steel":sname,"depth_m":d,"hex_side_m":a,"t_hex_flat_panel_mm":t_hex*1e3,"t_circle_yield_only_mm":t_circ*1e3,"ratio_hex_over_circle":t_hex/t_circ})
R["hex_vs_circle"]=hexrows

# ------------------------------------------------------------------ 2. buoyancy: wet vs dry/flushed, ballast need
def section(Di, L, t, cell_h=0.8, deck_t=0.30, deck_w=7.0, tcell=0.006):
    Do_hull = Di + 2*t
    Do_env = Do_hull + 2*cell_h
    V_hull = math.pi/4*Do_hull**2*L         # displaced by pressure hull (dry bore + shell)
    V_env = math.pi/4*Do_env**2*L           # displaced when hex cells are air-filled (flushed)
    V_cells = V_env - V_hull
    V_bore = math.pi/4*Di**2*L
    m_hull = rho_s*math.pi*(Di+t)*t*L
    m_frames = frame_mass_per_m(Di, t, Ls)*L
    m_cellwalls = rho_s*tcell*(2/ math.sqrt(3))*0 + 0.0   # placeholder, set below
    # hex honeycomb: wall fraction f = 2 t_c / (sqrt(3) * s) for cell side s (regular hex, cell inradius s*sqrt(3)/2); s=0.4 m
    s=0.4; fwall = 2*tcell/(math.sqrt(3)*s)*1.0
    m_cellwalls = rho_s*fwall*V_cells*2   # factor 2 [ASSUMED] for skins and bulkheads
    m_deck = 2400*deck_t*deck_w*L*0.6      # [ASSUMED] road deck concrete part, mean thickness factor 0.6
    m_fit = 600*L                           # [ASSUMED] lights, vent, utilities kg/m
    m_dry = m_hull + m_frames + m_cellwalls + m_deck + m_fit
    return dict(Di=Di,L=L,t=t,Do_hull=Do_hull,Do_env=Do_env,V_hull=V_hull,V_env=V_env,V_cells=V_cells,V_bore=V_bore,
                m_hull=m_hull,m_frames=m_frames,m_cellwalls=m_cellwalls,m_deck=m_deck,m_fit=m_fit,m_dry=m_dry)

def solid_vol(sec):
    # volume of solid material (for 'wet' i.e. everything flooded: displaced = solids only)
    return (sec["m_hull"]+sec["m_frames"]+sec["m_cellwalls"])/rho_s + sec["m_deck"]/2400 + sec["m_fit"]/rho_s*0.5

buoy=[]
secs={}
for d in depths:
    t = thickness_for(Di, SF*pamb(d), Ls, Lb, 355e6)
    sec = section(Di, 100.0, t)
    secs[d]=sec
    B_dry_hulls_only = rho_w*sec["V_hull"]               # cells flooded, bore dry
    B_flushed_full = rho_w*sec["V_env"]                  # cells air-filled
    B_wet = rho_w*solid_vol(sec)                         # bore flooded too
    row = {"depth_m":d,"t_mm":t*1e3,"m_dry_t":sec["m_dry"]/1e3,
      "net_up_bore_dry_cells_flooded_t":(B_dry_hulls_only-sec["m_dry"])/1e3,
      "net_up_bore_dry_cells_flushed_t":(B_flushed_full-sec["m_dry"])/1e3,
      "net_up_all_flooded_t":(B_wet-sec["m_dry"])/1e3,
      "V_bore_m3":sec["V_bore"],"V_cells_m3":sec["V_cells"]}
    # fixed solid ballast needed so that bore-dry, cells-flooded = BWR targets
    for lab,bwr in (("neutral_1.00",1.00),("tether_1.10",1.10),("seabed_0.95",0.95)):
        # (m_dry + mb) * bwr = B_hull + rho_w*0 ; ballast with density rb displaces mb/rb, included inside V_hull? ballast inside annulus counts as inside V_env, displaced by hull only if cells flooded: it adds weight and displaces water of its own volume (cell flooded case: V_hull is dry-bore displaced; ballast sits in cells so displaced extra)
        out={}
        for nm,rb in (("sand-water 1900",1900.0),("concrete 2400",2400.0),("heavy concrete 3500",3500.0),("steel shot 4500",4500.0)):
            # unknown mb: B = rho_w*(V_hull + mb/rb) ; W = m_dry+mb ; B/W=bwr -> rho_w V_hull + rho_w mb/rb = bwr m_dry + bwr mb
            mb = (rho_w*sec["V_hull"] - bwr*sec["m_dry"])/(bwr - rho_w/rb)
            vb = mb/rb
            out[nm]={"ballast_t":mb/1e3,"ballast_m3":vb,"fits_in_cells":vb<=0.9*sec["V_cells"],"share_of_cell_volume":vb/sec["V_cells"]}
        row[lab]=out
    buoy.append(row)
R["buoyancy_100m_section"]=buoy

# ------------------------------------------------------------------ 3. flush pump energy and time per 100 m section
pump=[]
eta=0.70      # [ASSUMED] pump or compressor-train efficiency
for d in depths:
    sec=secs[d]
    dP = rho_w*g*d
    E_bore = sec["V_bore"]*dP/eta                 # pump flooded bore out against hydrostatic head [DERIVED]
    E_cells_pump = 0.9*sec["V_cells"]*dP/eta       # pump water out of cells while venting cells to bore (1 atm) [DERIVED]
    pa = p0+dP
    E_cells_air_iso = 0.9*sec["V_cells"]*pa*math.log(pa/p0)/ (0.6)  # compressed-air blowdown, isothermal ideal / 0.6 train eff [ASSUMED 0.6]
    E_cells_air_ideal = 0.9*sec["V_cells"]*pa*math.log(pa/p0)
    # surface flush (at 2 m head) for comparison
    E_bore_surface = sec["V_bore"]*rho_w*g*2.0/eta
    times={}
    for Q in (1000, 5000, 20000):   # m3/h [ASSUMED] pump flow sweep
        times[str(Q)]={"hours_bore":sec["V_bore"]/Q,"MW_bore":(Q/3600.0)*dP/eta/1e6,
                       "hours_cells":0.9*sec["V_cells"]/Q}
    pump.append({"depth_m":d,"dP_MPa":dP/1e6,"E_bore_pump_GJ":E_bore/1e9,"E_bore_pump_MWh":E_bore/3.6e9,
      "E_cells_pump_GJ":E_cells_pump/1e9,"E_cells_air_ideal_isothermal_GJ":E_cells_air_ideal/1e9,"E_cells_air_with_train_GJ":E_cells_air_iso/1e9,
      "E_bore_at_surface_2m_GJ":E_bore_surface/1e9,"times":times})
R["flush"]=pump

# ------------------------------------------------------------------ 4. current drag and tether tension, steep drop-off
drag=[]
for d in (100,):
    sec=secs[d]
    for U in (0.5,1.0,2.0,2.5):          # m/s; 2.5 is the published Gulf Stream surface maximum [PUBLISHED, see sources]
        for Cd in (0.7,1.0,1.2):        # [ASSUMED] cross-flow cylinder Cd sweep
            F = 0.5*rho_w*Cd*sec["Do_env"]*sec["L"]*U*U
            drag.append({"U_mps":U,"Cd":Cd,"F_MN":F/1e6})
R["drag_100m_section_hex_envelope"]=drag
sec=secs[100]
W = sec["m_dry"]*g
tether=[]
for bwr in (1.05,1.10,1.30):   # buoyancy/weight ratio tethered SFT style [ASSUMED sweep]
    B = rho_w*g*sec["V_env"]
    # weight W2 so that B/W2=bwr : ballast added
    W2 = B/bwr
    up = B - W2
    for U in (0.5,1.0,2.5):
        F=0.5*rho_w*1.0*sec["Do_env"]*sec["L"]*U*U
        T=math.hypot(up,F)
        phi=math.degrees(math.atan2(F,up))
        A_req = 2.0*T/ (1770e6*0.45) # [ASSUMED] SF 2, 0.45 MBL-stress ref 1770 MPa wire; equals area for T*SF/sigma_allow
        tether.append({"BWR":bwr,"U":U,"uplift_MN":up/1e6,"drag_MN":F/1e6,"T_resultant_MN":T/1e6,"tilt_from_vertical_deg":phi,
                       "steel_area_m2_SF2":A_req,"tether_stretch_m_per_900m":(0.45*1770e6)*900/E_eff if (E_eff:=100e9) else 0})
R["tether_100m_section"]=tether
# slope sliding when resting on a drop-off, neg. buoyancy wn (kN) :
slope=[]
for wnf in (0.02,0.05,0.10):     # submerged weight as fraction of displaced weight [ASSUMED]
    Wn = wnf*rho_w*g*sec["V_env"]
    for th in (10,20,30,45):
        for mu in (0.3,0.5,0.7):  # [ASSUMED] seabed friction sand/mud/rock
            Fdown=Wn*math.sin(math.radians(th)); Fres=mu*Wn*math.cos(math.radians(th))
            slope.append({"neg_buoy_frac":wnf,"slope_deg":th,"mu":mu,"Wn_MN":Wn/1e6,"slide_drive_MN":Fdown/1e6,"friction_MN":Fres/1e6,
                          "holds_without_anchor":Fres>=Fdown,"min_mu_needed":math.tan(math.radians(th))})
R["slope_sliding"]=slope

# ------------------------------------------------------------------ 5. docking bay seal face load and alignment
dock=[]
for d in depths:
    for Dseal in (9.0, 2.2):
        dP=rho_w*g*d
        A=math.pi/4*Dseal**2
        F=dP*A
        line=F/(math.pi*Dseal)
        gap_30mm_tilt = math.degrees(math.atan(0.100/Dseal))   # tilt that opens 100 mm across the face
        dock.append({"depth_m":d,"seal_dia_m":Dseal,"hydrostatic_closing_force_MN":F/1e6,"line_load_MN_per_m":line/1e6,
                     "share_of_published_150MN_gina_limit":F/150e6,"tilt_for_100mm_gap_deg":gap_30mm_tilt})
R["docking_seal"]=dock
# thruster hold against current: ideal momentum bollard P = F^1.5 / sqrt(2 rho A)
thr=[]
for U in (0.5,1.0,2.0):
    F=0.5*rho_w*1.0*sec["Do_env"]*sec["L"]*U*U
    for n,Dp in ((4,2.0),(8,2.5)):
        A=n*math.pi/4*Dp**2
        Pid=F**1.5/math.sqrt(2*rho_w*A)
        thr.append({"U":U,"F_MN":F/1e6,"n_thrusters":n,"prop_dia_m":Dp,"ideal_MW":Pid/1e6,"shaft_MW_at_fm0.6":Pid/0.6/1e6})
R["station_keep"]=thr
# tow drag (axial): friction + blunt ends
tow=[]
for v in (0.5,1.0,1.5):
    Re=v*sec["L"]/1.19e-6; Cf=0.075/(math.log10(Re)-2)**2
    S=math.pi*sec["Do_env"]*sec["L"]
    Ff=0.5*rho_w*Cf*S*v*v
    Fe=0.5*rho_w*0.3*math.pi/4*sec["Do_env"]**2*v*v      # [ASSUMED] blunt end Cd 0.3 (faired) 
    P=(Ff+Fe)*v
    tow.append({"v_mps":v,"v_knots":v/0.514444,"F_kN":(Ff+Fe)/1e3,"P_effective_MW":P/1e6,"P_shaft_MW_eta0.5":P/0.5/1e6})
R["tow_self_propel"]=tow

# ------------------------------------------------------------------ 6. flight-portable limit
fp=[]
payloads={"Mi-26 external sling 20000 kg [PUBLISHED]":20000.0,"C-17 max payload 77519 kg (170,900 lb) [PUBLISHED]":77519.0}
for nm,mx in payloads.items():
    for d in depths:
        for Dsm in (1.6, 2.4):
            t=thickness_for(Dsm, SF*pamb(d), 0.5, 6.0, 355e6)
            m_per_m = rho_s*math.pi*(Dsm+t)*t + frame_mass_per_m(Dsm,t,0.5) + 400.0   # + ends/fit kg per m [ASSUMED]
            m_end = 2*rho_s*math.pi/4*Dsm**2*max(0.02, t*0.8)*1.0     # two flat-ish bulkheads
            Lmax=(mx-m_end)/m_per_m
            Vout = math.pi/4*(Dsm+2*t)**2*max(Lmax,0)
            fp.append({"payload":nm,"depth_m":d,"D_i_m":Dsm,"t_mm":t*1e3,"kg_per_m":m_per_m,"max_len_m":Lmax,"net_up_t_if_dry":(rho_w*Vout-mx)/1e3})
R["flight_portable"]=fp

# ------------------------------------------------------------------ 7. C0-C4 sizing
chain=[]
def chain_row(stage, desc, Dsm, L, d, ballast_note, extra):
    t=thickness_for(Dsm, SF*pamb(d), Ls if Dsm>5 else 0.5, 25 if Dsm>5 else 6, 355e6)
    mh=rho_s*math.pi*(Dsm+t)*t*L+frame_mass_per_m(Dsm,t,Ls if Dsm>5 else 0.5)*L
    Vh=math.pi/4*(Dsm+2*t)**2*L
    chain.append({"stage":stage,"desc":desc,"D_i":Dsm,"L":L,"design_depth_m":d,"t_mm":t*1e3,"steel_t":mh/1e3,"displaced_t":rho_w*Vh/1e3,
                  "steel_over_displaced":mh/(rho_w*Vh),"ballast_note":ballast_note, **extra})
chain_row("C0","today: steel immersed-tube style element, tug-towed, trench or placed on prepared bed, concrete ballast",9.0,100.0,50,"fixed ballast concrete sets weight; no flush at depth",{})
chain_row("C1","C0 + tether or anchor hold-down and Gina-type end seals, shore bays",9.0,100.0,100,"fixed ballast + hold-down tension",{})
chain_row("C2","C1 + hex flood-cell ring, bore always dry, cells blown/flooded for trim",9.0,100.0,200,"fixed heavy ballast; cells trim only",{})
chain_row("C3","C2 + self-propulsion/thrusters, crawler or tether-walking on slope, subsea docking bays",9.0,100.0,300,"as C2 + thrusters",{})
chain_row("C4","small flight-portable sections joined into long runs; units build and dock them",2.4,12.0,200,"fixed ballast or tether; airlift mass cap",{})
R["chain"]=chain
json.dump(R, open("/workspace/legal/09-new-ideas/GAP-SIMS-AND-BENCHMARKS-DEC11/results/barge_tunnel_results.json","w"), indent=1)
print("done")
