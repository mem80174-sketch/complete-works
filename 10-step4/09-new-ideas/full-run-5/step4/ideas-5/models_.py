""" item-specific IDEA MODELS. One first-order physics / engineering model per idea family; each option is one of the alternatives (from the line);
open inputs are WALKED (bounded range or from a physical start until the result stops moving); public constants are labelled PUBLIC (not the).
A rank is produced only from the model metric. Where two metrics pull opposite ways, both rankings are reported and no single best is locked."""
import math
g=9.81; RHO_W=1025.0; RHO_A=1.225; NU_W=1.19e-6; SIGMA=5.670e-8
def ittc(Re): return 0.075/(math.log10(Re)-2)**2
# ---------------- geometry helpers (exact formulas) ----------------
def prolate(a,b):
    e=math.sqrt(1-b*b/a/a); return 4/3*math.pi*a*b*b, 2*math.pi*b*b*(1+a/(b*e)*math.asin(e))
def capsule(LD,D=1.0):
    R=D/2; Lc=(LD-1)*D; return math.pi*R*R*Lc+4/3*math.pi*R**3, 2*math.pi*R*Lc+4*math.pi*R*R
def ngon_prism(n,LD,s=1.0):
    Ap=n*s*s/(4*math.tan(math.pi/n)); D=s/math.sin(math.pi/n); L=LD*D; return Ap*L, 2*Ap+n*s*L
def ngon_bipyramid_prism(n,LD,taper):
    """stretched n-sided angular body (the walnut: 2-9 sided angular faces, tapered like an upside v front and back): prism body + a pyramid taper each end, taper = end length / D"""
    s=1.0; Ap=n*s*s/(4*math.tan(math.pi/n)); D=s/math.sin(math.pi/n); Lb=LD*D; h=taper*D; ap=s/(2*math.tan(math.pi/n))
    V=Ap*Lb+2*Ap*h/3; slant=math.hypot(h,ap); A=n*s*Lb+2*(n*s*slant/2); return V,A
def nondim_area(V,A): return A/V**(2/3)    # wetted / surface area per volume^(2/3): friction drag per displaced volume, lower is better (exact geometry)
# ---------------- M01 hull / shell shape ----------------
def m_hull_shape(options):
    """metric 1: surface area per volume^(2/3) (skin-friction drag per displaced volume, lower better); metric 2: for floating at half depth, waterplane BM per draft proxy I_wp/V (higher = more initial roll stiffness).
    Each of the shapes is walked over its own open proportion (length/diameter 1..12, taper 0..3, sides 2..9 where noted 2-9) and the best and worst of the walk are reported."""
    out={}
    def walk(fn,grid):
        vals=[]
        for p in grid:
            try:
                V,A=fn(p); vals.append((nondim_area(V,A),p))
            except Exception: pass
        return {'min':round(min(vals)[0],4),'at':str(min(vals)[1]),'max':round(max(vals)[0],4),'at_max':str(max(vals)[1])}
    LDs=[1,1.5,2,3,4,5,6,8,10,12]
    lib={'sphere':lambda p:prolate(1.0000001,1.0),'capsule':lambda p:capsule(p),'egg':lambda p:prolate(p,1.0) if p>1 else prolate(1.0000001,1.0),
         'pinecone':lambda p:prolate(p,1.0) if p>1 else prolate(1.0000001,1.0),
         'hexagon':lambda p:ngon_prism(6,p),'tapered hexagon':lambda p:ngon_bipyramid_prism(6,p,1.0),'box':lambda p:(p,2+4*p),
         'V':lambda p:ngon_prism(3,p),'W':lambda p:(lambda VA:(2*VA[0],2*VA[1]))(ngon_prism(3,p,s=2**(-1/2))),'spiked':lambda p:ngon_bipyramid_prism(3,p,2.0),
         'walnut 2-9 sided tapered':None,'barge':lambda p:(p*3*1,2*(p*3+p*1+3*1)),'hex float':lambda p:ngon_prism(6,p/4+0.1)}
    for o in options:
        f=lib.get(o)
        if o=='walnut 2-9 sided tapered':
            best=None; worst=None
            for n in range(3,10):
                for LD in LDs:
                    for t in (0.25,0.5,1,1.5,2,3):
                        V,A=ngon_bipyramid_prism(n,LD,t); v=nondim_area(V,A)
                        best=min(best or (9e9,),(v,'n=%d L/D=%g taper=%g'%(n,LD,t))); worst=max(worst or (0,),(v,'n=%d L/D=%g taper=%g'%(n,LD,t)))
            out[o]={'min':round(best[0],4),'at':best[1],'max':round(worst[0],4),'at_max':worst[1],'note':'2 sides is a flat plate (no volume); walk starts at 3'}
        elif f:
            out[o]=walk(f,LDs)
            # second metric: displacement hull-speed scale 0.4 sqrt(g L) with L / V^(1/3) from the same geometry (longer for the volume = faster before the wave hump)
            sl=[]
            for p in LDs:
                try:
                    V,A=f(p); Lp={'sphere':2,'capsule':p,'egg':2*max(p,1),'pinecone':2*max(p,1),'hexagon':2*p,'tapered hexagon':2*p+4,'box':p,'V':1.1547*p,'W':1.1547*p*2**-0.5,'spiked':1.1547*p+4*1.1547,'barge':3*p,'hex float':2*(p/4+0.1)}[o]
                    sl.append(round(Lp/V**(1/3),4))
                except Exception: pass
            out[o]['length_over_volume_cuberoot_walk_max (exact geometry; speed side: displacement hull-speed 0.4 sqrt(g L) grows with it, higher)']=max(sl) if sl else None
        else: out[o]={'model':'no geometry form for this word'}
    return out,'surface area / volume^(2/3) (skin friction per displaced volume; exact geometry)','lower','min'
# ---------------- M02 surface texture (roughness) ----------------
def m_texture(options):
    """ITTC-1978 roughness allowance (PUBLIC formula): dCf = 0.044[(ks/L)^(1/3) - 10 Re^(-1/3)] + 0.000125; a texture feature height ks is WALKED from 0 (smooth) up; ship length walked 10..200 m (the 200 m top)"""
    out={}
    for o in options:
        rows=[]
        for L in (10,50,100,200):
            v=0.25*math.sqrt(g*L); Re=v*L/NU_W; Cf=ittc(Re)
            for ks in ((0.0,) if o=='smooth' else (1e-4,1e-3,1e-2,3e-2)):
                d=0.044*((ks/L)**(1/3)-10*Re**(-1/3))+0.000125 if ks>0 else 0.0
                rows.append((L,ks,round((Cf+max(d,0))/Cf,4)))
        out[o]={'friction_vs_smooth_min':min(r[2] for r in rows),'friction_vs_smooth_max':max(r[2] for r in rows),'friction_vs_smooth_mean':round(sum(r[2] for r in rows)/len(rows),4),'feature_height_walk_m':sorted(set(r[1] for r in rows)),'note':('dimples / grooves / rifling / zigzag / wavy / staggered / angles are all treated as a feature height on the hull; this public roughness formula cannot tell an aligned riblet from a random bump, so those words tie with each other here' if o!='smooth' else '')}
    return out,'skin friction relative to smooth (ITTC-1978 roughness, PUBLIC formula; mean over walked feature height and length)','lower','friction_vs_smooth_mean'
# ---------------- M03 roll / upright control ----------------
def m_roll(options):
    """moment available per kg of device, walked: gyro J w W per kg = k r^2 w W (k shape 0.5..1, rim speed r w walked up to the PUBLIC rim-speed limit of the rotor materials the words list for builds: steel / CFRP / composites (PUBLIC sigma/rho)),
    seawater MHD (mags / fields / ion): force density J x B, J walked 0..the-unbounded with Joule loss J^2/sigma (sigma seawater 4.8 S/m PUBLIC), B walked 0..1.4 T (PUBLIC NdFeB remanence) - per kg of magnet;
    coatings / build mats: passive, 0 active moment (stiffness only)."""
    out={}
    rim={'steel (PUBLIC 1 GPa / 7850)':math.sqrt(1e9/7850),'CFRP (PUBLIC 1.5 GPa / 1600)':math.sqrt(1.5e9/1600)}
    for o in options:
        if o=='gyro':
            vals={m:0.5*v*v*1.0/1 for m,v in rim.items}   # J/kg stored at the rim-speed limit = 0.5 k v^2 (k<=1)
            out[o]={'stored_J_per_kg_at_rim_limit':{m:round(x) for m,x in vals.items},'moment_per_kg_per_rad_s_precession (k r^2 w = k v r; per m radius)':{m:round(v) for m,v in rim.items},'metric':max(rim.values)}
        elif o in ('mags','fields','ion polar','magnetic'):
            rows=[]
            for B in (0.1,0.5,1.0,1.4):
                for J in (10,100,1000):
                    f=J*B; P=J*J/4.8; rows.append((B,J,f,P,f/P))
            out[o]={'force_N_per_m3_max':max(r[2] for r in rows),'N_per_W_best':round(max(r[4] for r in rows),5),'metric':max(r[2] for r in rows)/7500*1.0,'note':'per m3 of field region; per kg of magnet ~ /7500 kg/m3 (PUBLIC NdFeB density)'}
        elif o in ('coatings','build mats'):
            out[o]={'metric':0.0,'note':'passive: no active moment'}
        elif o=='none': out[o]={'metric':0.0}
    return out,'active roll moment capacity per kg of device (gyro at the PUBLIC rim-speed limit of the walked materials; MHD at walked field and current)','higher','metric'
# ---------------- M04 depth below waves ----------------
def m_depth(options):
    """wave orbital motion decays exp(-2 pi z / lambda) (linear wave theory, PUBLIC); depth walked from 0 down in lambda fractions; tsunami in deep water: u = a sqrt(g/h) (shallow-water wave theory, PUBLIC) independent of depth below surface"""
    out={}
    for o in options:
        if o=='surface': out[o]={'wave_motion_share':1.0}
        else:
            out[o]={'wave_motion_share_by_depth_over_wavelength':{str(f):round(math.exp(-2*math.pi*f),5) for f in (0.1,0.25,0.5,1.0)},'wave_motion_share':round(math.exp(-2*math.pi*0.5),5),
                    'note':'walked depth/wavelength 0.1..1; at half a wavelength 4 % of surface motion remains; a tsunami in open ocean moves the whole column slowly (u = a sqrt(g/h)), so depth does not remove it, but its open-ocean height is small'}
    return out,'share of surface wave motion felt (linear wave theory, PUBLIC)','lower','wave_motion_share'
# ---------------- M05 layered containment (Syldrun-type security) ----------------
def m_layers(options):
    """escape probability through N independent layers = prod(1 - catch_i); catch per layer walked 0..1; each of the named layer types counts as a layer; 'all' / 'combos' = every named layer stacked"""
    named=[o for o in options if o not in ('all','combos','one','none')]
    out={}
    for o in options:
        n=len(named) if o in ('all','combos') else (0 if o=='none' else 1)
        out[o]={'layers':n,'escape_at_catch':{str(c):round((1-c)**n,6) for c in (0.1,0.3,0.5,0.7,0.9)},'metric':(1-0.5)**n}
    return out,'escape probability through the stacked layers (catch per layer walked 0..1; ranking is the same at every walked catch)','lower','metric'
# ---------------- M06 kill / code entry ----------------
def m_code(options):
    """accidental trigger probability for one press p vs two presses p^2 (p walked 0..1); time to trigger 1 vs 2 presses"""
    out={}
    for o in options:
        k=2 if 'twice' in o else 1
        out[o]={'accidental_trigger_at_p':{str(p):round(p**k,6) for p in (0.001,0.01,0.1)},'presses':k,'metric':0.01**k}
    return out,'accidental trigger probability (per-press slip p walked); more presses = slower to trigger (both reported)','lower','metric'
# ---------------- M07 delivery speed ----------------
def m_delivery(options):
    """time to reach a point at distance d (walked 100..10000 km) = d / speed; speeds PUBLIC class values: plane 250 m/s, cruise missile 250 m/s, ICBM 7000 m/s (midcourse), from orbit 7800 m/s"""
    sp={'plane':250.0,'cruise missile':250.0,'ICBM':7000.0,'space':7800.0}
    out={o:{'minutes_at_km':{str(d):round(d*1e3/sp[o]/60,1) for d in (100,1000,10000)},'metric':1e6/sp[o]} for o in options if o in sp}
    for o in options:
        if o not in sp: out[o]={'metric':min(1e6/v for v in sp.values),'note':'all / combos: fastest of the set governs arrival'}
    return out,'time to reach the storm (distance walked; PUBLIC class speeds)','lower','metric'
# ---------------- M08 storm-energy placement ----------------
def m_storm_place(options):
    """power density 0.5 rho v^3: in the storm (wind 33-70 m/s Cat1-5 PUBLIC), above (upper-level outflow ~ 10-30 m/s PUBLIC, rho ~0.4), below in water (surface current 1-2 m/s PUBLIC, rho 1025)"""
    d={'into':(RHO_A,(33,50,70)),'above':(0.4,(10,20,30)),'below/water':(RHO_W,(1.0,1.5,2.0))}
    out={}
    for o in options:
        if o in d:
            r,vs=d[o]; out[o]={'W_per_m2':[round(0.5*r*v**3) for v in vs],'metric':0.5*r*vs[1]**3}
        else: out[o]={'metric':sum(0.5*r*vs[1]**3 for r,vs in d.values),'note':'all / combos: sum of the three placements (per m2 of each)'}
    return out,'kinetic power density available (W/m2; PUBLIC wind/current classes)','higher','metric'
# ---------------- M09 heat removal medium ----------------
H={'vacuum':(0,6),'air (natural)':(5,25),'air cooled (fan)':(25,250),'coolant (liquid)':(100,20000),'gel/paste':(50,500),'water':(500,10000),'fins':(25,250),'encased in mat':(5,50),'boiling':(2500,100000)}
def m_cooling(options):
    """heat-transfer coefficient ranges W/m2K (PUBLIC textbook ranges); vacuum = radiation only (eps sigma 4T^3 ~ 6 at 300 K); the gel/paste = conduction interface class"""
    out={}
    for o in options:
        lo,hi=H.get(o,(None,None))
        out[o]={'h_W_m2K_range (PUBLIC)':[lo,hi],'metric':hi} if lo is not None else {'model':'no class'}
    return out,'heat-transfer coefficient (upper end of the PUBLIC range; lower ends reported)','higher','metric'
# ---------------- M10 fin / sink shape ----------------
def m_fin_shape(options):
    """surface per volume of a fin array element: rectangular plate (thickness t walked) vs hexagonal pin (side s walked) vs round pin; same material volume"""
    out={}
    for o in options:
        if o=='rectangular': v=[2/t for t in (0.5,1,2)]   # plate of thickness t: area per volume 2/t (mm^-1)
        elif o=='hexagon': v=[(6*s)/(1.5*math.sqrt(3)*s*s) for s in (0.5,1,2)]
        elif o=='round': v=[2/(d/2) for d in (0.5,1,2)]
        else: v=[0]
        out[o]={'area_per_volume_1_per_mm_walk':[round(x,3) for x in v],'metric':v[1]}
    return out,'fin surface per fin volume at equal characteristic size (1 mm walked 0.5..2)','higher','metric'
# ---------------- M11 optical chain ----------------
def m_optics(options):
    """delivered fraction of a spreading beam (geometric optics, first order): spot radius r = r0 + L tan(theta) per segment; receiver radius r0.
    An element at the SOURCE end (prism / angles that focus) cuts divergence by a factor c walked 0.1..1 (bounded share); an element at the RECEIVING end (reverse prism) widens the catch radius by m walked 1..4;
    a MIDDLE element re-focuses (resets the spot) once; '1-4 or more around' = several re-focus points (3 walked); every element costs 2 faces x 1 % (PUBLIC AR-coated).
    Divergence walked 1..20 mrad, path 0.1..10 m, r0 = 5 mm."""
    def frac(th,L,cuts,c,m,faces):
        seg=L/(cuts+1); r=0.005+seg*math.tan(th*c); return min(1,(0.005*m/r)**2)*(0.99**faces)
    spec={'none':(0,0,0,0),'one end':(0,1,0,2),'both ends':(0,1,1,4),'middle':(1,0,0,2),'both + middle':(1,1,1,6),'1-4 or more around':(3,1,0,8)}
    out={}
    for o in options:
        cuts,src,rec,faces=spec.get(o,(0,0,0,0)); vals=[]
        for th in (1,5,20):
            for L in (0.1,1,10):
                for c in ((0.1,0.5,1.0) if src else (1.0,)):
                    for m in ((1,2,4) if rec else (1,)):
                        vals.append(frac(th/1000,L,cuts,c,m,faces))
        out[o]={'delivered_min':round(min(vals),5),'delivered_max':round(max(vals),5),'metric':sum(vals)/len(vals)}
    return out,'delivered fraction of a spreading beam (mean over the walked divergence, path, focus and catch factors)','higher','metric'
# ---------------- M12 absorbing layer thickness ----------------
def m_absorb(options):
    """transmission exp(-alpha d) through a clear gel / water layer, alpha walked 0.01..10 /m (PUBLIC clear water ~0.01-1 /m visible), d: thin coat 0.1 mm, encase 10 mm, fill 100 mm"""
    d={'thin coat':1e-4,'encase':1e-2,'fill':0.1}
    out={o:{'T_at_alpha':{str(a):round(math.exp(-a*d[o]),5) for a in (0.01,1,10)},'metric':math.exp(-1*d[o])} for o in options if o in d}
    return out,'light transmission through the layer','higher','metric'
# ---------------- M13 perforation (pinholes) ----------------
def m_pinholes(options):
    """open-area fraction phi walked 0..0.3: through-flow cooling area rises ~phi; net-section strength (1-phi) x stress concentration Kt~3 (PUBLIC, small round hole); drag: open holes add surface roughness"""
    out={}
    for o in options:
        phi=0.0 if o=='none' else 0.05
        rows=[(p,round(p,3),round((1-p)/3 if p>0 else 1.0,3)) for p in ((0.0,) if o=='none' else (0.01,0.05,0.1,0.2,0.3))]
        out[o]={'walk phi -> (cooling open area, strength share)':rows,'metric_cooling':max(r[1] for r in rows),'metric_strength':max(r[2] for r in rows)}
    return out,'cooling open area (higher) vs net strength share (higher): opposite directions; both reported, no single best','higher','metric_cooling'
# ---------------- M14 lane layout + vs x ----------------
def m_layout(options):
    """lane length covered inside a square of side 1 by a centred cross: + arms total 2, x arms total 2*sqrt(2), +x both 2+2*sqrt(2); n-armed star (walked 2..8 lines) total = sum of chord lengths"""
    def star(n):
        tot=0
        for k in range(n):
            a=math.pi*k/n; c=abs(math.cos(a)); s=abs(math.sin(a)); tot+=1/max(c,s)
        return tot
    m={'+':star(2),'x':2*math.sqrt(2),'+x':star(4),'other shapes (n-line stars walked)':max(star(n) for n in range(2,9)),
       'zigzag/wavy':2*sum(math.sqrt(1+(2*math.pi*A)**2) for A in (0.05,0.1,0.2))/3}   # one + with wavy arms: arc length factor of a sine of amplitude A per wavelength walked 0.05..0.2
    return {o:{'covered_lane_length':round(m[o],4),'metric':m[o]} for o in options if o in m},'lane length covered in a square cell (exact geometry)','higher','metric'
# ---------------- M15 energy carriers ----------------
E={'electric/batteries':0.9,'hybrid':(0.9+45)/2,'diesel/fuel':45.0,'hydrogen':120.0,'normal rocket fuel (RP-1/LOX)':10.3,'solar':0.0,'gas':50.0,'sea salt electrolysis/fuel':0.0}
def m_energy(options):
    """specific energy MJ/kg (PUBLIC: Li-ion ~0.9, diesel ~45, methane ~50, H2 ~120, RP-1+LOX ~10.3 incl. oxidiser); solar/salt store: not a carried fuel (energy per kg not defined), reported 0"""
    return {o:{'MJ_per_kg (PUBLIC)':E.get(o),'metric':E.get(o,0)} for o in options},'specific energy carried (MJ/kg, PUBLIC)','higher','metric'
# ---------------- M16 compartments (hexcomb etc.) ----------------
def m_cells(options):
    """wall length per cell area for regular tilings (exact): triangle 2*sqrt(3)*... ; flooding share after one breach = 1/N cells (N walked 2..1000)"""
    per={'triangle':(3*1)/(math.sqrt(3)/4)/2,'square':4/1/2,'hexagon/hexcomb':6/(3*math.sqrt(3)/2)/2}
    out={o:{'wall_per_area (unit cell side)':round(per[o],4),'flood_share_one_breach':{str(N):round(1/N,4) for N in (2,10,100,1000)},'metric':per[o]} for o in options if o in per}
    return out,'wall length per enclosed area at equal cell side (less wall material for the same cells is better)','lower','metric'
# ---------------- M17 hollow vs solid ----------------
def m_hollow(options):
    """bending stiffness per mass of a round section: I/A; hollow with inner/outer ratio walked 0..0.95"""
    out={}
    for o in options:
        ks=[0.0] if o=='solid' else [0.5,0.7,0.9,0.95]
        v=[(1+k*k)/1 for k in ks]   # I/A ∝ (Ro^2 + Ri^2)/4 at fixed Ro
        out[o]={'stiffness_per_mass_rel':[round(x,3) for x in v],'metric':max(v)}
    return out,'bending stiffness per unit mass at the same outer size','higher','metric'
# ---------------- M18 sliding vs rolling support ----------------
def m_support(options):
    """friction coefficient (PUBLIC ranges): rolling element (spokes/sprockets on bearings) 0.001-0.005, screw / thread sliding 0.1-0.2, magnetic (no contact) 0 + active power"""
    mu={'spokes/sprockets (rolling)':0.003,'screws/reverse screws (sliding)':0.15,'magnetic (no contact)':0.0,'grooves/indents (sliding)':0.15}
    return {o:{'mu (PUBLIC)':mu[o],'metric':mu[o]} for o in options if o in mu},'support friction coefficient (lower = shell spins / rolls more freely)','lower','metric'
# ---------------- M19 keels ----------------
def m_keels(options):
    """keels walked 0..the 'as many': each adds wetted area a (friction) and lateral area (roll damping, leeway). Friction share +n*a/S, damping proportional to n*a; a/S walked 0.01..0.05"""
    out={}
    for n in options:
        k=int(n); out[n]={'added_friction_share':[round(k*a,3) for a in (0.01,0.03,0.05)],'roll_damping_rel':[round(k*a,3) for a in (0.01,0.03,0.05)],'metric_friction':k*0.03,'metric_damping':k*0.03}
    return out,'added friction (lower) vs roll damping (higher): opposite; both reported, no single best','lower','metric_friction'
# ---------------- M20 hull opening ----------------
def m_opening(options):
    """hull girder section modulus kept with a side opening of width share w walked 0..0.5 of depth: ~ (1-w)^2 (plate side, first order); deck crane: no hull opening"""
    out={}
    for o in options:
        ws=[0.0] if o=='normal deck crane' else [0.1,0.2,0.3,0.5]
        out[o]={'section_modulus_kept':[round((1-w)**2,3) for w in ws],'metric':max((1-w)**2 for w in ws)}
    return out,'hull bending strength kept','higher','metric'
# ---------------- M21 throughput: ports / width / converter ----------------
def m_throughput(options):
    """throughput = lanes x rate; energy per bit = power / throughput. multiple ports n walked 1..16; larger converter rate walked x1..x4 at power ~ rate^1 (CMOS dynamic, PUBLIC first order); more efficient converter: same rate, power walked x0.25..1"""
    out={}
    for o in options:
        if o=='multiple ports/wider': v=[n/n for n in (1,2,4,8,16)]; tp=[n for n in (1,2,4,8,16)]
        elif o=='larger/faster converter': tp=[1,2,4]; v=[1,1,1]
        elif o=='more efficient converter': tp=[1,1,1]; v=[0.25,0.5,1]
        elif o=='both (larger and more efficient)': tp=[1,2,4]; v=[0.25,0.5,1]
        else: continue
        out[o]={'throughput_rel':tp,'energy_per_bit_rel':v,'metric':max(tp)/min(v)}
    return out,'throughput per energy-per-bit (relative; walked)','higher','metric'
# ---------------- M22 link medium ----------------
def m_link(options):
    """loss per km (PUBLIC): single-mode fibre 0.2 dB/km, copper coax at 1 GHz ~ 200 dB/km, mix: weighted by share walked 0..1"""
    out={}
    for o in options:
        if o=='fiber': v=[0.2]
        elif o=='wire': v=[200.0]
        elif o.startswith('polymer optic'): v=[150.0]   # PMMA polymer optical fibre ~150 dB/km at 650 nm (PUBLIC)
        elif o.startswith('pinhole laser'): v=[0.01]   # free-space optical in clear air ~0.01 dB/km class (PUBLIC; weather raises it)
        else: v=[0.2*s+200*(1-s) for s in (0.25,0.5,0.75,1.0)]
        out[o]={'dB_per_km':[round(x,2) for x in v],'metric':min(v)}
    return out,'link loss dB/km (PUBLIC)','lower','metric'
# ---------------- M23 IR signature ----------------
def m_ir(options):
    """IR emission eps sigma T^4 of the exhaust zone; spray cooling lowers T (walked drop 0..400 K from 900 K); light decoy adds a source of equal power (contrast of the true source halves); none"""
    out={}
    for o in options:
        if o=='spray': v=[(900-d)**4/900**4 for d in (0,100,200,400)]
        elif o=='light decoy': v=[0.5]
        elif o=='flameless engine': v=[(400/900)**4]
        else: v=[1.0]
        out[o]={'signature_rel':[round(x,4) for x in v],'metric':min(v)}
    return out,'true-source IR share (lower = harder for a heat seeker)','lower','metric'
# ---------------- M24 return options ----------------
def m_return(options):
    """mass fraction spent to return: propulsive landing m = 1-exp(-dv/ve) with dv walked 300..2000 m/s, ve 3000 m/s (PUBLIC class); parachute ~ 3-8% (PUBLIC class); waiting for a return launch: 0 own mass, time walked"""
    out={}
    for o in options:
        if o=='land like Starship': v=[1-math.exp(-dv/3000) for dv in (300,1000,2000)]
        elif o=='parachute': v=[0.03,0.05,0.08]
        elif o=='wait for return launch': v=[0.0]
        else: continue
        out[o]={'own_mass_share_for_return':[round(x,3) for x in v],'metric':min(v)}
    return out,'own mass spent to return (lower); waiting costs time instead (reported)','lower','metric'
# ---------------- M25 doors ----------------
def m_doors(options):
    """flow through openings ~ total open area; big: one door area A walked; many: n doors walked 1..20 each a; equal total area gives equal flow; perimeter (seal length) per area is lower for one big door"""
    out={o:{'seal_length_per_area_rel':(1.0 if o=='big' else 'sqrt(n) for n doors walked 1..20'),'metric':(1.0 if o=='big' else math.sqrt(20))} for o in options}
    return out,'seal length per opened area at equal total area (lower); flow equal at equal total area','lower','metric'
# ---------------- M26 laser timing ----------------
def m_laser(options):
    """N lasers (walked 1..8) on one spot: synchronized peak = N x single, staggered peak = 1 x single, average power N x in both"""
    out={}
    for o in options:
        out[o]={'peak_rel':[n if o=='same time' else 1 for n in (1,2,4,8)],'average_rel':[1,2,4,8],'metric':8 if o=='same time' else 1}
    return out,'peak intensity on the spot (average equal)','higher','metric'
MODELS={k[2:]:v for k,v in globals.items if k.startswith('m_')}
# ======== more idea models () ========
def m_sense(options):
    """signal loss per metre in the medium the item works in (PUBLIC classes): radar ~1e-5 dB/m in air, ~1000 dB/m in seawater (skin depth cm); sonar ~1e-4 dB/m in water (low kHz), ~1 dB/m in air; optical/spectrum ~1e-5 dB/m air, 0.1-1 dB/m clear water; contact pins / diodes: 0 path (local)"""
    t={'radar':{'air':1e-5,'water':1000},'sonar':{'air':1.0,'water':1e-4},'spectrums/light':{'air':1e-5,'water':0.3},'pins/diodes (contact, local)':{'air':0,'water':0}}
    return {o:{'dB_per_m':t[o],'metric':min(t[o].values)} for o in options if o in t},'path loss dB/m in the better of air / water (PUBLIC)','lower','metric'
def m_timeout(options):
    """exposure window share = timeout / session (timeout walked 0.001..1 of session): fast time-out shrinks the window in direct proportion"""
    v={'fast time-out':0.001,'slower time-out':1.0}
    return {o:{'exposure_share':v[o],'metric':v[o]} for o in options if o in v},'exposure window share','lower','metric'
def m_leak(options):
    """inflow through n holes of area A at head h: Q = 0.6 n A sqrt(2 g h) (PUBLIC orifice); n walked 1..100, A walked 1e-4..1e-1 m2, h 3..200 m (the 200 m depth); self-sealing sheets close holes after t_seal walked 1..60 s vs never"""
    out={}
    for o in options:
        vols=[]
        for n in (1,10,100):
            for A in (1e-4,1e-2,1e-1):
                for h in (3,200):
                    q=0.6*n*A*math.sqrt(2*g*h); vols.append(q*(60 if o=='self-sealing sheets' else 3600))
        out[o]={'water_in_m3_first_hour_range':[round(min(vols),3),round(max(vols),1)],'metric':sorted(vols)[len(vols)//2]}
    return out,'water in during the first hour (holes and depth walked)','lower','metric'
def m_duty(options):
    """coolant injected in bursts vs continuous: same mass absorbs the same heat; heat removed per second ∝ duty (walked 0..1); bursts at duty d remove d x continuous"""
    return {o:{'heat_removed_rel':(1.0 if o=='continuous' else [0.1,0.25,0.5,0.75]),'metric':(1.0 if o=='continuous' else 0.5)} for o in options},'heat removed per second relative to continuous (same coolant per pulse)','higher','metric'
def m_modules(options):
    """n stacked modules of equal total volume: surface ∝ n^(1/3) x single body (exact for equal spheres); n walked 1..20; detachable joints add no area in this model"""
    out={}
    for o in options:
        ns=[1] if o in ('one body','attached') else [2,4,8,20]
        out[o]={'surface_rel':[round(n**(1/3),3) for n in ns],'metric':min(n**(1/3) for n in ns)}
    return out,'wetted surface relative to one body of the same volume (friction)','lower','metric'
def m_mass_place(options):
    """mass m at height z inside vs outside-high: GM change = m (KG - z) / (displacement + m); z walked: inside low 0.1..0.3 of depth, outside/high 0.8..1.2"""
    out={}
    for o in options:
        zs=(0.1,0.2,0.3) if o=='inside (low)' else (0.8,1.0,1.2)
        out[o]={'GM_change_per_unit_mass_share (KG=0.5 depth)':[round(0.5-z,2) for z in zs],'metric':max(0.5-z for z in zs)}
    return out,'roll stiffness gained (GM change; higher = more stable)','higher','metric'
def m_conduct(options):
    """thermal / electrical conductivity (PUBLIC): silver 429 W/mK 6.3e7 S/m, copper 401 / 5.96e7, aluminium 237 / 3.5e7, silicon 150 / semiconductor, polymer (anti-conductive) 0.2 / ~1e-14"""
    k={'silver':429,'copper':401,'aluminum':237,'semiconductor (silicon)':150,'anti-conductive (polymer)':0.2,'combo':401}   # combo: bounded by its best part (upper bound), ties with it
    return {o:{'W_per_mK (PUBLIC)':k[o],'metric':k[o]} for o in options if o in k},'thermal conductivity (PUBLIC)','higher','metric'
def m_orient(options):
    """natural convection from a heated plate (PUBLIC correlations): hot face up Nu=0.54 Ra^1/4, vertical 0.59 Ra^1/4, hot face down 0.27 Ra^1/4"""
    c={'heat rising (top)':0.54,'vertical':0.59,'heat sinking (underneath)':0.27}
    return {o:{'Nu_coeff (PUBLIC)':c[o],'metric':c[o]} for o in options if o in c},'natural-convection heat removal coefficient','higher','metric'
def m_loop_shape(options):
    """perimeter per enclosed area at equal area (exact): circle 2 sqrt(pi)=3.545, hexagon 3.722, square 4, triangle 4.559"""
    p={'circle':2*math.sqrt(math.pi),'hexagon':math.sqrt(8*math.sqrt(3)),'square':4.0,'triangle':math.sqrt(12*math.sqrt(3))}
    return {o:{'perimeter_per_sqrt_area':round(p[o],4),'metric':p[o]} for o in options if o in p},'path length per enclosed area (lower = shorter loop)','lower','metric'
def m_queue(options):
    """M/M/n queue (PUBLIC): mean wait vs load; extra / emergency lanes raise n; a buffer (holdgate) or push/dump absorbs bursts; load walked 0.5..0.95"""
    def wq(rho,n):
        a=rho*n; s=sum(a**k/math.factorial(k) for k in range(n)); last=a**n/math.factorial(n)/(1-rho); pw=last/(s+last); return pw/(n*(1-rho))
    out={}
    for o in options:
        n={'base lanes':1,'+ emergency/bridge lanes':2,'holdgate buffer':1,'push/dump when jammed':2}.get(o,1)
        rows=[round(wq(r*(1 if n==1 else 0.5),n),4) for r in (0.5,0.8,0.95)]
        out[o]={'mean_wait_rel':rows,'metric':rows[1]}
    return out,'mean wait (relative; load walked)','lower','metric'
def m_ber(options):
    """BPSK bit error rate Q(sqrt(2 Eb/N0)) (PUBLIC): more energy per bit or less noise lowers errors; Eb/N0 walked 0..12 dB"""
    def Q(x): return 0.5*math.erfc(x/math.sqrt(2))
    out={}
    for o in options:
        d={'base':0,'extra energy per bit (+3 dB)':3,'noise dampened (-3 dB noise)':3,'exact charge (no extra)':0}.get(o,0)
        rows=[Q(math.sqrt(2*10**((e+d)/10))) for e in (0,4,8,12)]
        out[o]={'BER_walk':[float('%.3g'%x) for x in rows],'metric':rows[2],'heat_note':'extra energy per bit raises heat per bit by the same factor'}
    return out,'bit error rate at the walked Eb/N0 (lower); heat per bit rises with energy per bit','lower','metric'
def m_recapture(options):
    """recapturable work from waste heat <= Carnot (1 - Tc/Th); Th walked 320..900 K, Tc 300 K; dissipate = 0"""
    out={}
    for o in options:
        v=[0.0] if o=='dissipate' else [1-300/T for T in (320,400,600,900)]
        out[o]={'max_work_share':[round(x,3) for x in v],'metric':max(v)}
    return out,'upper bound of work recaptured per unit waste heat (Carnot, PUBLIC)','higher','metric'
def m_insul(options):
    """heat flux through a layer q = k dT / d; d walked 1..100 mm, k 0.03 (PUBLIC insulation class); none = bare h~10 W/m2K"""
    out={}
    for o in options:
        v=[10.0] if o=='none' else [0.03/(d/1000) for d in (1,10,100)]
        out[o]={'W_per_m2K':[round(x,3) for x in v],'metric':min(v)}
    return out,'heat leak per kelvin (lower keeps heat in; for cooling the opposite direction applies)','lower','metric'
def m_channels(options):
    """availability with n independent channels = 1 - prod(1 - a_i); a walked 0.5..0.99"""
    out={}
    for o in options:
        n=1 if o in ('one','phone only') else 2 if o in ('phone + fax','two') else 3
        out[o]={'availability_at_a':{str(a):round(1-(1-a)**n,6) for a in (0.5,0.9,0.99)},'metric':1-(0.1)**n}
    return out,'availability (higher)','higher','metric'
def m_resolution(options):
    """smallest feature by the tool (PUBLIC classes): mould ~0.1 mm, pinhole drip ~ droplet ~ pinhole d walked 10..500 um, DUV light 38 nm half-pitch, EUV 13 nm, electron beam ~2 nm"""
    r={'mould':1e-4,'pinhole drip':1e-5,'light (DUV)':3.8e-8,'light (EUV)':1.3e-8,'electron beam':2e-9}
    return {o:{'min_feature_m (PUBLIC)':r[o],'metric':r[o]} for o in options if o in r},'smallest feature (lower = smaller / thinner parts)','lower','metric'
def m_barrier(options):
    """share of wave energy flux in the top d of deep water = 1 - exp(-2 k d) (linear wave theory); a barrier from above the surface down to d blocks that share; a fully submerged barrier with top at depth s blocks exp(-2 k s) - exp(-2 k (s+d)); n rows: transmitted product; kd walked 0.1..3"""
    out={}
    for o in options:
        rows=[]
        for kd in (0.1,0.5,1,3):
            if o=='a little above (surface-piercing)': b=1-math.exp(-2*kd)
            elif o=='underwater (submerged)': b=math.exp(-2*0.2)-math.exp(-2*(0.2+kd))
            elif o=='multiple rows (3)': b=1-(math.exp(-2*kd))**3
            else: b=0
            rows.append(round(b,4))
        out[o]={'blocked_share_walk':rows,'metric':rows[2]}
    return out,'share of wave energy blocked (walked barrier depth)','higher','metric'
def m_disperse(options):
    """energy sent outward at distance r: one direction (cone of half-angle walked 10..45 deg) vs all directions (sphere) vs up (away from the coast: 0 toward coast)"""
    out={}
    for o in options:
        if o=='one direction': v=[2/(1-math.cos(math.radians(a))) for a in (10,30,45)]
        elif o=='all directions': v=[1.0]
        elif o=='up': v=[0.0]
        else: continue
        out[o]={'intensity_toward_target_rel_sphere':[round(x,2) for x in v],'metric':min(v)}
    return out,'energy arriving toward the coast relative to even spreading (lower protects the coast)','lower','metric'
def m_cluster(options):
    """one solid mass vs n clusters of equal total mass (n walked 2..100): ground footprint covered ∝ n x single crater area ∝ n^(1/3) (cube-root scaling of crater size with energy, PUBLIC); kinetic energy from orbit 0.5 v^2 = 30 MJ/kg at 7.8 km/s"""
    out={}
    for o in options:
        ns=[1] if o=='solid' else [2,10,100]
        out[o]={'area_covered_rel':[round(n**(1/3),3) for n in ns],'KE_MJ_per_kg_from_orbit':30.4,'metric':max(n**(1/3) for n in ns)}
    return out,'area covered for the same total mass (higher = wider dispersal); a solid single mass concentrates energy instead','higher','metric'
def m_storm_em(options):
    """force density from fields on air: J x B with J = sigma_air E; sigma_air ~1e-14 S/m (PUBLIC, fair weather) .. 1e-9 (ionised walked); E up to 3e6 V/m (PUBLIC breakdown), B walked 0.1..10 T; storm kinetic energy density 0.5 rho v^2 at 50 m/s = 1531 J/m3"""
    out={}
    for o in options:
        if o in ('magnets','ionizing','polar n reverse'):
            fmax=1e-9*3e6*10; out[o]={'force_N_per_m3_max':fmax,'storm_KE_J_per_m3':round(0.5*RHO_A*50**2),'metric':fmax}
    return out,'force density available on storm air (higher)','higher','metric'
def m_coldstore(options):
    """cold stored per kg (PUBLIC): ice / pykrete latent 334 kJ/kg (+ sensible), paraffin/paste PCM ~200 kJ/kg, water/gel sensible 4.2 kJ/kgK x dT walked 5..20 K, gas sensible 1.0 kJ/kgK x dT, solid (stone/metal) 0.5-0.9 kJ/kgK x dT; hexcomb / swiss cheese: same store, charge rate ∝ surface/volume = 3/r for pores of radius r walked 1..50 mm"""
    s={'ice/pykrete':334,'pastes (PCM)':200,'gels/fluids (sensible)':4.2*12.5,'gases (sensible)':1.0*12.5,'solid':0.7*12.5}
    out={}
    for o in options:
        if o in s: out[o]={'kJ_per_kg (dT 12.5 K mid of walk)':s[o],'metric':s[o]}
        elif o in ('hexcomb','swiss cheese holes','hollow hexcomb','combos/hybrids'): out[o]={'charge_rate_rel (3/r, r walked mm)':[round(3/r,3) for r in (1,5,20,50)],'metric':334,'note':'same stored energy as its fill; faster charge with smaller pores'}
    return out,'cold stored per kg (higher)','higher','metric'
def m_fouling(options):
    """output kept after 6 months with fouling decay d/month walked 0.03..0.3 (PUBLIC ranges); coating: decay x f, f walked 0..1; cleaner every c months walked 1..6 resets"""
    out={}
    for o in options:
        rows=[]
        for d in (0.03,0.1,0.3):
            if o=='none': rows.append((1-d)**6)
            elif o=='coating': rows+= [(1-d*f)**6 for f in (0.25,0.5,0.75)]
            elif o in ('cleaners','filler'): rows+= [(1-d)**c for c in (1,3,6)]
        out[o]={'kept_after_6_months':[round(x,3) for x in rows],'metric':sum(rows)/len(rows)}
    return out,'output kept after 6 months (mean over walk)','higher','metric'
def m_launch_share(options):
    """launch cost ∝ mass carried (rideshare) vs whole vehicle; payload share walked 0.01..1"""
    out={o:{'cost_share':([0.01,0.1,0.5,1.0] if 'hitch' in o else [1.0]),'metric':(0.1 if 'hitch' in o else 1.0)} for o in options}
    return out,'share of a whole launch paid (lower)','lower','metric'
def m_drain(options):
    """flow: gravity Q = Cd A sqrt(2 g h) (h walked 0.5..20 m), pump Q set by pump power P = rho g Q H / eta (P walked); gravity needs no power"""
    out={}
    for o in options:
        if o=='gravity': out[o]={'power_W_per_m3s':0,'metric':0}
        elif o=='pumps': out[o]={'power_W_per_m3s_per_m_head (eta 0.7 PUBLIC)':round(RHO_W*g/0.7),'metric':RHO_W*g/0.7}
        elif o=='both': out[o]={'note':'gravity first, pump for the rest','metric':RHO_W*g/0.7/2}
    return out,'power needed per flow per metre head (lower)','lower','metric'
def m_shell(options):
    """outer layer (shell) around a capsule of radius R with gap walked 0.02..0.2 R: wetted area x (1+gap/R)^2, added protection layer; no layer: area x1"""
    out={}
    for o in options:
        v=[1.0] if o=='no layer' else [(1+g_)**2 for g_ in (0.02,0.05,0.1,0.2)]
        out[o]={'wetted_area_rel':[round(x,3) for x in v],'metric':min(v),'note':'protection gained by the shell is not a number in this model (layered-impact model would be needed)'}
    return out,'wetted area relative to no shell (friction, lower); shell adds a protection layer (opposite direction, reported)','lower','metric'
def m_size(options):
    """friction power per m2 of wetted area at Fr 0.25 vs length L walked 1 m .. 10 km (the 'absolutely massive' has no top; the walk runs until per-area power stops moving); per tonne carried: area/volume ∝ 1/L"""
    out={}
    for o in options:
        Ls={'small boats':(1,3,10),'ships':(30,100,200),'barges':(30,100,200),'massive ships':(400,1000,3000,10000)}.get(o,(1,10,100,1000))
        rows=[]
        for L in Ls:
            v=0.25*math.sqrt(g*L); Re=v*L/NU_W; pa=0.5*RHO_W*ittc(Re)*v**3; rows.append((L,round(pa,1),float('%.4g'%(pa*3/(L*v)))))
        out[o]={'L, W/m2, friction energy per m3 displaced per metre travelled (J/m3/m; area ~ 3 V/L cancels shape)':rows,'metric':min(r[2] for r in rows)}
    return out,'friction energy per unit volume carried per metre travelled at the same Froude number (lower; falls with size)','lower','metric'
def m_rocket_walks(options):
    """links to walks already executed in this run (not rebuilt): wall SWEEP (WALL-WALK-.json), engines-per-hole walk (PACKING-EXT-.json), the heights/diameters walk (IMPROVE-LOOP- rocket section)"""
    import json
    R='/workspace/legal/09-new-ideas/full-run-/'
    W=json.load(open(R+'WALL-WALK-.json')); P=json.load(open(R+'PACKING-EXT-.json'))
    out={}
    for o in options:
        if o=='wall (adding / removing / thinning / bulging)': out[o]={'walk':'WALL-WALK-.json','cases':str(W.get('cases') if isinstance(W,dict) else len(W))[:40],'metric':1,'note':'strength rises and inside room falls at every step; no thickness locked'}
        elif o=='engines per hole (how many, placement)':
            t=P['table']; ks=sorted(int(k) for k in t); out[o]={'walk':'PACKING-EXT-.json','counts_walked':[ks[0],ks[-1]],'fill_last':t[str(ks[-1])]['hole_fill_computed'],'metric':1,'note':'fill still climbs at the end of the walk; no count locked'}
        elif o=='diameter around 9 (the 6-21 incl. 9)': out[o]={'walk':'IMPROVE-LOOP- rocket option walk (the 10 diameters x the heights)','metric':1}
    return out,'run walk (see linked file)','label','metric'
MODELS={k[2:]:v for k,v in globals.items if k.startswith('m_')}
def m_path(options):
    """loss ∝ path length (resistive / transport, first order): adjacent / combined path walked 0.01..0.1 of a separate path; loop ramp = full circle 2 pi r vs a gentle curve ~ (pi/2) r (exact arc lengths)"""
    L={'separate':1.0,'adjacent':0.05,'combined':0.01,'curve':math.pi/2,'loop ramp':2*math.pi}
    return {o:{'path_length_rel':round(L[o],4),'metric':L[o]} for o in options if o in L},'path length (lower = less loss and time)','lower','metric'
def m_adc(options):
    """ADC SNR = 6.02 ENOB + 1.76 dB; jitter-limited SNR = -20 log10(2 pi f sigma_j) (PUBLIC); f walked 0.1..10 GHz, sigma_j walked 10..200 fs"""
    out={}
    for o in options:
        rows=[]
        for f in (1e8,1e9,1e10):
            for sj in (1e-14,5e-14,2e-13):
                sjx=sj/2 if o=='jitter halved' else sj
                snr_j=-20*math.log10(2*math.pi*f*sjx); snr_q=6.02*(9 if o=='ENOB +1' else 8)+1.76
                rows.append(min(snr_j,snr_q))
        out[o]={'SNR_dB_walk_min_max':[round(min(rows),2),round(max(rows),2)],'metric':sum(rows)/len(rows)}
    return out,'converter SNR (dB, mean over walked frequency and jitter)','higher','metric'
E.update({'nuclear (fission, PUBLIC)':8.0e7})
MODELS={k[2:]:v for k,v in globals.items if k.startswith('m_')}

def m_buffer(options):
    """M/M/1/K (PUBLIC): blocking (lost / jammed) probability P_K = (1-rho) rho^K / (1 - rho^(K+1)); no buffer K=1, holdgate buffer K walked 2..10; load rho walked 0.5..0.95"""
    def pk(r,K): return (1-r)*r**K/(1-r**(K+1))
    out={}
    for o in options:
        Ks=[1] if o.startswith('base') else [2,5,10]
        rows=[round(pk(r,K),4) for r in (0.5,0.8,0.95) for K in Ks]
        out[o]={'blocking_walk':rows,'metric':sum(rows)/len(rows)}
    return out,'share of arrivals blocked / jammed (lower)','lower','metric'
MODELS={k[2:]:v for k,v in globals.items if k.startswith('m_')}
def m_media(options):
    """light transmission over 1 cm / 10 cm / 1 m through the path medium (attenuation PUBLIC classes, 1/m): gas ~1e-5, solid glass ~1e-3, clear fluid 0.01-1, gel 1-10, translucent mats (scattering) 10-100, paste (opaque) ~1000; range ends walked"""
    a={'gases':(1e-5,1e-5),'solid':(1e-4,1e-2),'fluids':(0.01,1),'gels':(1,10),'translucent mats':(10,100),'pastes':(300,3000)}
    out={}
    for o in options:
        if o not in a: continue
        lo,hi=a[o]; v=[math.exp(-x*L) for x in (lo,hi) for L in (0.01,0.1,1.0)]
        out[o]={'T_walk':[round(x,5) for x in v],'metric':sum(v)/len(v)}
    return out,'light transmission through the medium (mean over walked attenuation and path)','higher','metric'
def m_lattice(options):
    """neighbours per site in a planar layout (exact): hollow hexcomb 3, square 4, triangle 6; swiss cheese with mixed hole sizes: neighbours walked 2..6. More neighbours = more direct couplings per site (and more crosstalk paths); both reported"""
    d={'hollow hexcomb':[3],'square':[4],'triangle':[6],'swiss cheese holes':[2,3,4,5,6]}
    return {o:{'neighbours':d[o],'metric':sum(d[o])/len(d[o])} for o in options if o in d},'direct couplings per site (higher; crosstalk paths rise with it, reported)','higher','metric'
MODELS={k[2:]:v for k,v in globals.items if k.startswith('m_')}
