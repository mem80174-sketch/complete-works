"""VSMS first-pass sims: the VACUUM, SOUND, MAGNET and SHAPE ideas. Textbook physics + public material data. Every number is an ESTIMATE pending measurement (A).
worst / mid / best per idea. Pluggable: each sim returns dict(numbers=..., effects=...). `effects` use hook names the combine understands (see vsms_plugin.py):
  tower_gain_frac (tower heat-removal gain), chiller_cop_mult, msg_prop_saving (share of message time saved), insul_k (effective conductivity W/mK), none (no combine hook).
usage: python3 vsms.py  -> ck/vsms_results.json"""
import math, json, os, sys
CASES=("worst","mid","best"); SIG=5.670374e-8; G0=9.80665
def tri(w,m,b): return dict(zip(CASES,(w,m,b)))
RES={}
def reg(idea,words,title):
    def deco(f):
        RES[idea]=dict(idea=idea,title=title,words=words,fn=f); return f
    return deco
# ---------------------------------------------------------------- VACUUM
@reg("VAC-1",["#0673 (16 Nov 10:43 PM) \"\"","#0674 \"\""],"Vacuum-insulated panels (VIP) on the insulated stores (Lifehaven battery wall, ice module envelope, covers)")
def vac1(c):
    # VIP core: fumed silica / evacuated aerogel. Centre-of-panel 0.004 W/mK new, 0.007-0.008 after ~15 y aging; edge (thermal-bridge) factor 1.2-1.8 for small panels. Public: IEA Annex 39, Fraunhofer ZAE, EN 17140.
    k_core=tri(0.008,0.005,0.004)[c]; edge=tri(1.8,1.4,1.2)[c]; k_eff=k_core*edge
    k_aer=0.016; k_pir=0.023
    return dict(numbers=dict(k_vip_eff_WmK=round(k_eff,4),k_aerogel=k_aer,k_pir=k_pir,leak_vs_aerogel_same_thickness=round(k_eff/k_aer,3),leak_vs_pir_same_thickness=round(k_eff/k_pir,3),
        thickness_for_same_leak_vs_90mm_pir_mm=round(90*k_eff/k_pir,1),thickness_for_same_leak_vs_750mm_aerogel_mm=round(750*k_eff/k_aer,1),
        atm_load_kPa=101.3,puncture_note="a pin-hole raises k to 0.020-0.030 (like foam); life 15-25 y design"),effects=dict(insul_k=k_eff))
@reg("VAC-2",["#0673 \"\"","inventions master item #7 (light-lane stack): \"remove the wires entirely ... light or laser\""],"Light travelling in vacuum / air-core (hollow-core) instead of glass: flight time")
def vac2(c):
    c0=299792458.0; n_glass=1.468; n_hc=1.0030   # SMF-28 core index; hollow-core fibre (Lumenisity/Microsoft DNANF, public) ~ -47% latency => group index 1.003..1.05
    n_hc_eff=tri(1.05,1.03,1.003)[c]; ns_m_glass=n_glass/c0*1e9; ns_m_hc=n_hc_eff/c0*1e9
    hops=tri(10,6,4)[c]; L=tri(3.0,2.0,1.5)[c]                      # metres of fibre per hop inside a rack / pod (A)
    saved_ns=hops*L*(ns_m_glass-ns_m_hc); step_us=tri(8.0,5.0,3.0)[c]  # decode message time per step (software + switch + flight), stand-in (A)
    frac=saved_ns/(step_us*1e3)
    on_chip=dict(mm=10,glass_ps=10*1e-3*n_glass/c0*1e12,vac_ps=10*1e-3*1.0/c0*1e12)
    return dict(numbers=dict(glass_ns_per_m=round(ns_m_glass,3),hollow_ns_per_m=round(ns_m_hc,3),saved_ns_per_step=round(saved_ns,1),step_time_us=step_us,saved_share_of_message_time=round(frac,5),on_chip_10mm_glass_ps=round(on_chip["glass_ps"],1),on_chip_10mm_vacuum_ps=round(on_chip["vac_ps"],1),gate_window_ns=45),effects=dict(msg_prop_saving=frac))
@reg("VAC-3",["#0673 \"\""],"Vacuum gap inside a heat path (between tower layers / base): what it does to heat flow")
def vac3(c):
    gap=tri(2e-4,1e-4,5e-5)[c]; Tm=350.0; eps=tri(0.3,0.5,0.8)[c]
    h_air=0.026/gap; h_rad=4*SIG*Tm**3*eps/(2-eps)
    return dict(numbers=dict(gap_um=gap*1e6,h_air_W_m2K=round(h_air),h_vacuum_radiation_W_m2K=round(h_rad,1),vacuum_gap_conducts_x_less=round(h_air/h_rad,1),verdict="a vacuum gap in a heat path blocks heat; use it only as insulation, never in the cooling path"),effects=dict(none=True))
# ---------------------------------------------------------------- SOUND
@reg("SND-1",["#0671 (16 Nov 10:40 PM) \"?\"","#0672 \"\"","#0732 \"?\""],"Sound / ultrasonic vibration to boost the coolant heat transfer at the towers")
def snd1(c):
    I=tri(1.0,2.0,4.0)[c]*1e4                     # W/m2 acoustic intensity delivered at the wall (1-4 W/cm2, bonded piezo, A)
    rho,cs=1000.0,1480.0; va=math.sqrt(2*I/(rho*cs)); u_stream=va**2/cs     # Rayleigh-type streaming speed scale (m/s)
    v_flow=1.75                                    # flagship M1 coolant channel speed (g2 pick)
    g_lit=tri(0.0,0.05,0.15)[c]                    # literature range of ultrasound enhancement of forced liquid convection in small channels: 0 to +30% (A, taken conservatively)
    conv_share=tri(0.25,0.35,0.45)[c]              # share of tower thermal resistance on the coolant side (A)
    tower_gain=1/(1-conv_share*(1-1/(1+g_lit)))-1
    return dict(numbers=dict(acoustic_particle_velocity_m_s=round(va,3),streaming_speed_m_s=round(u_stream,7),forced_flow_m_s=v_flow,streaming_over_flow=round(u_stream/v_flow,8),h_gain_assumed=g_lit,coolant_side_share=conv_share,tower_heat_gain=round(tower_gain,4),
        why="plain acoustic streaming is about a million times slower than the pumped flow; any gain comes from bubble micro-streaming (cavitation), which erodes channel walls"),effects=dict(tower_gain_frac=tower_gain))
@reg("SND-2",["#0732 \"try sound vibrations frequency ... for the towers\"","#0738 \"or sound or vibrations or frequency\""],"Thermoacoustic heat pump (sound-wave refrigerator) in place of the rack chiller")
def snd2(c):
    frac=tri(0.10,0.18,0.30)[c]; chiller=0.55      # published thermoacoustic coolers 10-30% of Carnot; fm chiller model uses 0.55 of Carnot
    return dict(numbers=dict(thermoacoustic_pct_of_carnot=frac*100,flagship_chiller_pct_of_carnot=chiller*100,cop_ratio=round(frac/chiller,3),note="no moving parts and no refrigerant is the attraction; efficiency is lower"),effects=dict(chiller_cop_mult=frac/chiller))
@reg("SND-3",["#0807 (17 Nov 11:05 AM) \"...steering by light polarization, movable lenses ... try sound also\"","#1182 \"\""],"Sound (acousto-optic) steering of the light lanes")
def snd3(c):
    a=tri(2e-4,1e-4,5e-5)[c]; v=5960.0 if c=="best" else (3500.0 if c=="mid" else 620.0)   # fused silica longitudinal / LiNbO3 SAW / TeO2 slow shear (public data)
    tacc=a/v; bw=tri(50e6,100e6,200e6)[c]; N=bw*tacc; lam=1.55e-6; f=bw; theta=lam*f/v
    return dict(numbers=dict(aperture_um=a*1e6,sound_speed_m_s=v,access_time_ns=round(tacc*1e9,1),resolvable_spots=round(N,1),deflection_range_mrad=round(theta*1e3,3),gate_window_ns=45,faster_than_gate=tacc*1e9<45,
        verdict="switching takes 10-1000 ns and gives a few to a few tens of beam positions: fine for slow re-routing, not for per-bit steering"),effects=dict(none=True))
@reg("SND-4",["#0970 (18 Nov 12:20 PM) \"?\"","#0972 \"...\""],"Colour / frequency as the matcher: how many distinct light colours fit (wavelength addressing)")
def snd4(c):
    bw_thz=4.4; spacing=tri(100,50,25)[c]; N=int(bw_thz*1000/spacing); bits=math.log2(N); rate=tri(25,50,100)[c]
    return dict(numbers=dict(c_band_thz=bw_thz,channel_spacing_GHz=spacing,distinct_colours=N,address_bits_per_light=round(bits,1),per_colour_Gbps=rate,aggregate_Tbps_one_lane=round(N*rate/1000,2),
        note="colour matching works physically (wavelength-division); the limit is laser/filter precision, not the idea"),effects=dict(none=True))
# ---------------------------------------------------------------- MAGNETS
@reg("MAG-1",["#0734 (17 Nov 1:25 AM) \"Or magnets?\"","#0958 (18 Nov) \"?\""],"Magnetocaloric (gadolinium) cooling in place of / next to the rack chiller")
def mag1(c):
    B=tri(1.0,1.4,1.9)[c]; dT_ad=2.9*B; span=tri(0.25,0.4,0.55)[c]*dT_ad; f=tri(1.0,3.0,8.0)[c]; phi=tri(0.2,0.3,0.4)[c]
    rcp=7.9*0.30                                   # J/cm3K Gd near 294 K (rho 7.9 g/cm3, cp 0.30 J/gK)
    q_cm3=rcp*span*f*phi; carnot_frac=tri(0.12,0.25,0.40)[c]; chiller=0.55
    return dict(numbers=dict(field_T=B,adiabatic_dT_K=round(dT_ad,2),span_K=round(span,2),freq_Hz=f,cooling_W_per_cm3_Gd=round(q_cm3,1),gd_kg_for_1kW=round(1000/q_cm3*7.9/1000,2),pct_of_carnot=carnot_frac*100,flagship_chiller_pct=chiller*100,cop_ratio=round(carnot_frac/chiller,3),note="rare-earth metal; permanent-magnet assembly adds mass; silent, no refrigerant"),effects=dict(chiller_cop_mult=carnot_frac/chiller))
@reg("MAG-2",["#0735 (17 Nov 1:29 AM) \"?\""],"Lowering / dispersing / absorbing magnetic fields: shield factors")
def mag2(c):
    D=0.1; mu_r=tri(20000,50000,80000)[c]; t=tri(0.5,1.0,1.5)[c]*1e-3
    S_dc=1+mu_r*t/D*0.5                            # cylindrical high-permeability shell, static: S ~ mu_r t / (2 D) (textbook, thin-shell)
    sigma_cu=5.8e7; f=1e6; delta=1/math.sqrt(math.pi*f*4e-7*math.pi*sigma_cu); t_cu=tri(0.2,0.5,1.0)[c]*1e-3
    S_ac=math.exp(t_cu/delta); dipole_ratio=(2.0)**3   # moving a source twice as far cuts a dipole field 8x
    return dict(numbers=dict(mu_metal_static_shield_factor=round(S_dc),mu_metal_mass_kg_per_m2=round(8.7e3*t,1),copper_skin_depth_um_at_1MHz=round(delta*1e6,1),copper_sheet_mm=t_cu*1e3,copper_shield_factor_1MHz=round(S_ac,1),double_the_distance_cuts_dipole_field_x=dipole_ratio,superconductor_note="a superconducting (Nb / MgB2) shell expels static fields almost fully but needs the cold stage"),effects=dict(none=True))
@reg("MAG-3",["#0737 (17 Nov 1:32 AM) \"\""],"Storing the field as energy (superconducting magnetic storage) and what a field can give back")
def mag3(c):
    B=tri(5.0,10.0,20.0)[c]; e_vol=B**2/(2*4e-7*math.pi); wh_l=e_vol/3600/1000; usable=tri(0.2,0.3,0.5)[c]   # fraction of coil volume that is field (coil + structure + cryostat) (A)
    li=tri(400,600,700)[c]
    return dict(numbers=dict(field_T=B,ideal_Wh_per_L=round(wh_l,1),practical_Wh_per_L=round(wh_l*usable,1),liion_cell_Wh_per_L=li,battery_over_field_x=round(li/(wh_l*usable),1),
        physics_note="a steady magnetic field holds energy only because a current keeps it up; the energy you get back is the energy you put in, minus losses. Converting a static field into new energy is not possible."),effects=dict(none=True))
@reg("MAG-4",["#0733 (17 Nov 1:25 AM) \"?\"","#0738 \"......\""],"Spinning magnets: heater, generator, flywheel store; and a powder-driven spin ring (energy numbers only, safety flagged)")
def mag4(c):
    sig=tri(1.0e9,1.5e9,2.0e9)[c]; rho=1600.0; sf=tri(0.5,0.6,0.7)[c]; e_fly=0.5*sig/rho*sf       # thin ring CFRP, K=0.5, design factor sf (J/kg)
    wh_kg=e_fly/3600; tip=math.sqrt(2*e_fly)                  # tip speed at that energy (m/s)
    nai=tri(110,140,160)[c]; bp=3.0e6; eff=tri(0.10,0.18,0.25)[c]
    return dict(numbers=dict(ring_energy_Wh_per_kg=round(wh_kg,1),ring_tip_speed_m_s=round(tip),sodium_ion_pack_Wh_per_kg=nai,flywheel_over_battery=round(wh_kg/nai,2),eddy_heater_COP=1.0,heat_pump_COP_typ=3.0,
        powder_MJ_per_kg=bp/1e6,powder_to_spin_MJ_per_kg=round(bp*eff/1e6,2),powder_one_use=True,safety="powder / explosives: class 5 safety, licensing and range-safety review; the safe alternative scored earlier was endothermic materials (not explosives)",
        verdict="spinning magnets move energy, they do not make it: as a heater they equal a plain resistive heater (COP 1); as a store a ring holds less per kg than a battery but cycles without wear"),effects=dict(none=True))
@reg("MAG-5",["#1182 (18 Nov 7:10 PM) \"...magnetics, gravity, forced gravity,\""],"Forced gravity by spinning (orbital builds): how much pull a ring gives and what it does to natural-convection cooling")
def mag5(c):
    r=tri(1.0,2.0,4.0)[c]; rpm=tri(4.0,10.0,20.0)[c]; om=rpm*2*math.pi/60; a=om*om*r; g=a/G0; conv=g**0.25
    return dict(numbers=dict(ring_radius_m=r,spin_rpm=rpm,pull_g=round(g,4),natural_convection_h_vs_1g=round(conv,3),tip_speed_m_s=round(om*r,2),note="in free fall there is no natural convection; a slow spin restores some (h scales about with g^0.25). Pumped loops already work in orbit, so this matters only for passive designs"),effects=dict(none=True))
# ---------------------------------------------------------------- SHAPES
@reg("SHP-1",["#0654 (16 Nov 9:45 PM) \"?\"","#0655 \"\"","#0700 \"...Also perhaps golden ratios if that helps\""],"Hexagon / honeycomb vs square vs triangle cells, and the golden ratio: wall material per cell")
def shp1(c):
    per={"circle":2*math.sqrt(math.pi),"hexagon":2*math.sqrt(2*math.sqrt(3)),"square":4.0,"triangle":math.sqrt(4*3*math.sqrt(3))}  # perimeter for unit area
    phi=(1+5**.5)/2; rect=2*(1+phi)/math.sqrt(phi)
    t_over_l={"worst":0.08,"mid":0.05,"best":0.03}[c]; rel_rho=2/math.sqrt(3)*t_over_l
    return dict(numbers=dict(wall_per_unit_cell_area={k:round(v,3) for k,v in per.items},hexagon_wall_saving_vs_square_pct=round(100*(1-per['hexagon']/4),1),hexagon_saving_vs_triangle_pct=round(100*(1-per['hexagon']/per['triangle']),1),
        golden_rectangle_wall_vs_square_pct=round(100*(rect/4-1),1),
        honeycomb_rel_density=round(rel_rho,4),out_of_plane_stiffness_over_solid=round(rel_rho,4),in_plane_stiffness_over_solid=round(2.3*t_over_l**3,6),triangle_cells_in_plane_over_solid=round(rel_rho/3,5),
        verdict="hexagons use the least wall for a cell that tiles flat (7% less than squares, 18% less than triangles). Load along the cell axis: strong. Load across the cells: floppy; triangles are stiffer across. The golden-ratio rectangle uses about 3% MORE wall than a square: no gain from the ratio itself"),effects=dict(none=True))
def _spheroid_area(a,b):
    if abs(a-b)<1e-12: return 4*math.pi*b*b
    e=math.sqrt(1-b*b/(a*a)); return 2*math.pi*b*b*(1+a/(b*e)*math.asin(e))
@reg("SHP-2",["#0700 (17 Nov 12:10 AM) \".\""],"Egg / shell / sphere vs cylinder vs box as an insulated or pressure-holding shell")
def shp2(c):
    ar=tri(1.2,1.35,1.5)[c]; b=1.0; a=ar*b; V=4/3*math.pi*a*b*b; Sm=_spheroid_area(a,b)
    # internal pressure p, wall stress limit sigma: mass index m/(pV)*sigma/rho
    t_sph=b*1.0/2; m_sph=4*math.pi*b**2*t_sph; V_sph=4/3*math.pi*b**3; idx_sph=m_sph/V_sph
    t_egg=b*(1-b*b/(2*a*a)); m_egg=Sm*t_egg; idx_egg=m_egg/V
    R=1.0; idx_cyl=2.0
    area_n=lambda A,V_: A/V_**(2/3)
    shapes={"sphere":area_n(4*math.pi,4/3*math.pi),"egg (prolate %.2f)"%ar:area_n(Sm,V),"cube":6.0,"box 2:1:1":area_n(2*(2+2+1),2.0),"cylinder L=2D":area_n(2*math.pi*0.5*0.5+2*math.pi*0.5*2,math.pi*0.25*2)}
    base=shapes["sphere"]; rel={k:round(v/base,3) for k,v in shapes.items}
    L=1.0; V_sphere_in_cube=math.pi/6; A_sphere=math.pi; leak_per_vol_sphere_in_cube=A_sphere/V_sphere_in_cube; leak_per_vol_cube=6.0
    return dict(numbers=dict(pressure_wall_mass_index_sphere=round(idx_sph,3),egg=round(idx_egg,3),cylinder_with_hoop_stress=idx_cyl,egg_vs_cylinder_mass_pct=round(100*(idx_egg/idx_cyl-1),1),sphere_vs_cylinder_mass_pct=round(100*(idx_sph/idx_cyl-1),1),
        surface_per_volume_vs_sphere=rel,sphere_in_cube_volume_used_pct=round(100*V_sphere_in_cube,1),heat_leak_per_usable_volume_sphere_in_cube_vs_cube=round(leak_per_vol_sphere_in_cube/leak_per_vol_cube,3),
        verdict="a sphere holds pressure with 25% less wall than a cylinder and leaks the least heat for its volume. A stretched egg (prolate shape) loses the pressure advantage: its wall is about the same as a cylinder (-7% to +5%). In a fixed box a sphere fills only 52% of it and its heat leak per litre stored equals the box's: no gain unless the enclosure is shaped to it"),effects=dict(none=True))
@reg("SHP-3",["#0910 (18 Nov 7:34 PM) \"...\"","#0911 \"\""],"Helix (coiled) coolant tubes: heat transfer gain vs pumping penalty")
def shp3(c):
    dD=tri(0.05,0.10,0.20)[c]; Re=1e4; h_gain=3.5*dD; f_ratio=(Re*dD*dD)**0.05
    # same pumping power: h ~ Re^0.8 (turbulent), dP*Q ~ f*Re^3 -> equal-power flow scale
    net=(1+h_gain)/(f_ratio**(0.8/2.8))
    return dict(numbers=dict(coil_to_tube_diameter_ratio=dD,heat_transfer_gain_pct=round(100*h_gain,1),friction_penalty_pct=round(100*(f_ratio-1),1),net_gain_at_equal_pumping_power_pct=round(100*(net-1),1),note="textbook coil correlations (Jeschke heat transfer, Ito friction); straight channels in a flat chip plate cannot be coiled tightly, so the usable curvature is small there"),effects=dict(none=True))
@reg("SHP-4",["#0911 \"...their roots please\"","#0974 \"...\""],"Tree / root / vein branching (Murray's law) for coolant networks")
def shp4(c):
    # fixed total channel volume, binary tree, laminar: power ~ sum Q^2 L / d^4 ; compare Murray ratio 2^(-1/3) with other diameter ratios, same volume and same lengths
    levels=tri(3,4,5)[c]; lr=2**(-1/3)
    def power(beta):
        # diameters d_i = d0 beta^i ; flow per branch Q/2^i ; branches 2^i ; length L0*lr^i
        sv=0;pw=0
        for i in range(levels):
            n=2**i; d=beta**i; L=lr**i; sv+=n*math.pi/4*d*d*L; pw+=n*(1/2**i)**2*L/d**4
        return sv,pw
    res={}
    for beta in (0.6,0.7,0.794,0.9,1.0):
        v,p=power(beta); res[beta]=(v,p)
    # normalise to equal volume: scale diameters by s so volume equals Murray's volume: p scales s^-4
    v0=res[0.794][0]; out={}
    for beta,(v,p) in res.items:
        s=math.sqrt(v0/v); out[beta]=p*s**-4/res[0.794][1]
    best=min(out,key=out.get)
    return dict(numbers=dict(levels=levels,pumping_power_vs_Murray_at_equal_volume={str(k):round(v,3) for k,v in out.items},murray_ratio=round(2**(-1/3),3),best_ratio_in_test=best,note="laminar-flow result; in a chip the tree must also hold the heat spread, which this does not model"),effects=dict(none=True))
@reg("SHP-5",["#0807 (17 Nov 11:05 AM) \".\"","#0808 \").\"","#0803 \"...\""],"Alphabet / geometric shapes as light-lane paths: extra length and corner loss")
def shp5(c):
    smooth=tri(0.05,0.02,0.005)[c]; corner=tri(1.0,0.5,0.2)[c]     # dB per 90 deg bend (smooth radius / sharp mirror corner) (A, silicon-photonics literature range)
    n_si=4.2/299792458e-12*1e-3                                      # ps per mm in a silicon waveguide (group index ~4.2)
    D=10.0; shapes={"straight":(1.0,0,0),"S (2 smooth bends)":(1.1,2,0),"U (semicircle)":(math.pi/2,2,0),"V (one sharp corner, 45 deg legs)":(1/math.cos(math.radians(45)),0,1),"Z (2 sharp corners)":(1.7,0,2),"O (loop round)":(math.pi,4,0)}
    out={}
    for k,(lr,ns,nc) in shapes.items: out[k]=dict(length_mm=round(D*lr,1),flight_ps=round(D*lr*n_si,1),extra_loss_dB=round(ns*smooth*0.5+nc*corner,3))
    return dict(numbers=dict(link_distance_mm=D,paths=out,verdict="the straight lane or a gentle S is best; letter shapes cost 10-200% more length and, with sharp corners, 0.2-2 dB. Use them only where routing needs them"),effects=dict(none=True))
@reg("SHP-6",["#0892 (18 Nov 1:46 AM) \"... ... try all patterns shapes sizes etc.\"","#1018 \"Golden\""],"Golden-angle (sunflower) spiral vs hexagonal lattice for placing cooling pins / vias")
def shp6(c):
    N=int(tri(61,127,271)[c]); ga=math.pi*(3-5**.5)
    pts=[(math.sqrt((i+0.5)/N)*math.cos(i*ga),math.sqrt((i+0.5)/N)*math.sin(i*ga)) for i in range(N)]
    dmin=min(math.dist(pts[i],pts[j]) for i in range(N) for j in range(i+1,N))/math.sqrt(math.pi/N)
    hexd=math.sqrt(2/math.sqrt(3))
    return dict(numbers=dict(points=N,sunflower_closest_pair_over_sqrt_area_per_point=round(dmin,3),hex_lattice_ideal=round(hexd,3),sunflower_spacing_vs_hex_pct=round(100*dmin/hexd,1),hex_fits_more_pins_at_same_min_spacing_x=round((hexd/dmin)**2,2),
        verdict="a golden-angle spiral fits any outline with no rows, but at the same minimum spacing a hexagonal lattice fits about 50% more pins. The golden ratio gives no heat or strength benefit by itself"),effects=dict(none=True))
def run:
    out={}
    for k,v in RES.items:
        out[k]=dict(idea=k,title=v["title"],words=v["words"],cases={c:v["fn"](c) for c in CASES})
    return out
if __name__=="__main__":
    out=run; os.makedirs("ck",exist_ok=True); json.dump(out,open("ck/vsms_results.json","w"),indent=1,default=str)
    for k,v in out.items: print(k,v["title"][:60],"|",{c:v["cases"][c]["effects"] for c in CASES})
