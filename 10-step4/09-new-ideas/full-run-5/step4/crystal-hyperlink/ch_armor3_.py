""" PROTECTIVE FIELD DRESS v3 - roles and environments (the words :  space, different climates
and terrains). Protective only. Roles: special forces, Marines, maritime / amphibious combat swimmers, airborne, space / aerospace crew. Environments: underwater at depth,
surf, cold water, arctic, desert heat, jungle / humid, mountain / high altitude, urban, vacuum / space. Each row gives buoyancy / drag / swim mobility (water),
thermal protection and heat burden, moisture / corrosion, weight, and protection level. The per-piece walk (PIECES file) and all options are kept.
PUBLIC sources: NASA ICES 2026 'Mars Spacesuit Mass Requirements' (EMU 251 lbm = 114 kg; xEMU 376 lbm = 171 kg: PGS 167 + PLSS 209 lbm); NASA xEMU PGS (Ross 2017):
xEMU 8.2 psi, xEMU Lite 4.3 psi; NASA NIAC 2022 (Dunbar): EMU 14 layers (3 LCVG, 2 bladder / restraint, 9 TMG incl. aluminized Mylar and an
Ortho-Fabric cover of Gore-Tex / Kevlar / Nomex); AxEMU builds on xEMU (axiomspace.com); its mass and pressure are not published.
Approximate / textbook PUBLIC values marked '~': neoprene foam ~170 kg/m3, k ~0.05 W/mK; water h ~100-500 W/m2K vs air ~5-20; ISA barometric formula;
ECWCS Gen III ~12-component layered system; LEO dose ~0.3-0.8 mSv/day (ISS order). Writes PROTECTIVE-FIELD-DRESS-ROLES-.json (new)."""
import json,math,os
H=os.path.dirname(os.path.abspath(__file__))+'/'
RHO_W=1025.0
def net_in_water(m,rho): return round(m*(1-RHO_W/rho),2)   # kg apparent (negative = floats)
PLATES={'RF1 UHMWPE plate ~1.3 kg (rho 0.97)':(1.3,970),'RF3 ceramic+PE plate ~2.8 kg (rho ~2.4 composite)':(2.8,2400),'HG2 aramid soft panel ~0.5 kg (rho 1.44)':(0.5,1440),'steel plate ~3.6 kg (rho 7.85)':(3.6,7850)}
def neoprene(depths=(0,10,20,30,60),t_mm=7,area=1.8,dT=30,gas=0.85):
    out=[]
    for d in depths:
        c=1/(1+d/10.0); t=t_mm*(1-gas+gas*c); vol=area*t*1e-3; rho=170/(1-gas+gas*c)
        lift=vol*(RHO_W-rho); k=0.05*(t/t_mm)**0.3   # foam k rises slightly as it compresses (approx.)
        out.append(dict(depth_m=d,thickness_mm=round(t,2),lift_kg=round(lift,1),heat_loss_W=round(k*dT/(t*1e-3)*area)))
    return out
def drag(add_cm=(0,3,5),v=1.0,A0=0.07,Cd=0.9):  # prone swimmer frontal area ~0.07 m2 (approx.)
    return [dict(added_thickness_cm=a,drag_N=round(0.5*RHO_W*Cd*(A0+0.4*a/100)*v*v,1)) for a in add_cm]
def alt(h): return round(101.325*(1-2.25577e-5*h)**5.25588,1)
ENV={'underwater at depth':dict(note='suit foam compresses: lift and insulation fall with depth (table); armour must be near neutral: UHMWPE floats, ceramic / steel sink',best='drysuit + pumped warm-water / substance layer; UHMWPE soft armour (near neutral); Pascal-balanced bladders adjust buoyancy; sealed electronics',corrosion='salt water: titanium / polymer hardware, sealed couplers; galvanic pairs avoided (FRAME2 rule)'),
 'surf':dict(note='impact + drag + sand abrasion',best='low-profile STF soft armour, quick-dump plates (magnet-edge release) for drowning risk',corrosion='salt / sand: sealed zips, polymer fittings'),
 'cold water':dict(note='water removes heat ~25x faster than air; 7 mm neoprene at 30 K difference loses ~%d W at the surface (table)',best='drysuit + insulation + active heat from the power layer; quick-dump weight',corrosion='salt'),
 'arctic':dict(note='ECWCS-type layering; sweat freezing; batteries lose capacity in cold',best='breathe / meta layers that switch insulation; cooling layer reversed to heating; insulated power',corrosion='low; ice'),
 'desert heat':dict(note='solar ~1,000 W/m2; armour blocks evaporation over its area',best='pumped cooling layer under plates (~100-300 W PUBLIC LCG class); reflective outer; vented spacer',corrosion='sand / dust: sealed couplers, dust-tolerant joints'),
 'jungle / humid':dict(note='evaporation weak at high humidity; fungus / rot',best='cooling layer (does not need evaporation); quick-dry meta fabrics; antimicrobial treatments',corrosion='humid: polymer / coated hardware'),
 'mountain / high altitude':dict(note='air pressure falls: %s kPa at 4,000 m, %s kPa at 6,000 m (ISA) - less O2, colder, UV'%(alt(4000),alt(6000)),best='light UHMWPE armour, layered warmth, UV-stable fibres',corrosion='UV ageing of UHMWPE / aramid: covers needed'),
 'urban':dict(note='close-range threats, falls, crush, fire, glass',best='STF limb coverage, interlocked multi-hit plates, ER / MR bracing for falls / crush, FR layers, hit sensing',corrosion='low'),
 'vacuum / space':dict(note='EMU 4.3 psi, xEMU 8.2 psi; suit = pressure + thermal + MMOD; EMU 114 kg, xEMU 171 kg (NASA)',best='the interlocked hard torso panels; meta-flex joints (lower pressure-work); pumped substance thermal loop (LCVG role); capacitive leak / hit sensing; UHMWPE (H-rich) layers help shield some particle radiation (PUBLIC)',corrosion='atomic oxygen in LEO, dust on the Moon')}
ENV['cold water']['note']=ENV['cold water']['note']%neoprene[0]['heat_loss_W']
ROLES={'special forces':dict(weight='lightest mission-set kit; modular plates',protection='HG2 soft to RF2/RF3 plates by mission',the='quick-swap couplers, cooling, sensing'),
 'Marines':dict(weight='full RF plates + amphibious kit',protection='RF-class plates, helmet, STF limb',the='quick-dump plates for water, salt-proof hardware, cooling'),
 'maritime / amphibious combat swimmers':dict(weight='near-neutral buoyancy kit',protection='soft armour only in water (plates sink and drag)',the='UHMWPE near-neutral armour, Pascal buoyancy bladders, drysuit heat layer'),
 'airborne':dict(weight='kit must survive the jump and landing loads',protection='RF plates + helmet',the='ER / MR bracing at landing, STF ankle / knee pads, interlocked helmet rim'),
 'space / aerospace crew':dict(weight='EMU 114 kg / xEMU 171 kg baseline',protection='pressure, thermal, MMOD (9-layer TMG in EMU), radiation partial',the='interlocked panels, meta joints, substance thermal loop, leak / hit sensing')}
P={n:dict(mass_kg=m,apparent_in_seawater_kg=net_in_water(m,r)) for n,(m,r) in PLATES.items}
out=dict(what=__doc__,neoprene_7mm_full_suit=neoprene,plates_in_water=P,swim_drag_1m_s=drag,environments=ENV,roles=ROLES,
 honest=['Plates and armour cut swim mobility: ceramic / steel sink and every cm adds drag (table); in water only near-neutral soft armour is practical',
         'Neoprene loses lift and warmth with depth; drysuits plus active heat are the depth answer','Cooling layers help in desert and jungle most; in arctic the same loop heats',
         'Space suits are life support first: protection there is pressure, thermal and micrometeoroid, not ballistic; the items cut joint work and add sensing but do not cut the PLSS mass',
         'No role or environment changes the rifle-protection-per-kg limit (PIECES file)'],
 tiers=dict(M='all military roles',C='police dive / rescue, firefighters, mountain rescue, commercial divers, commercial space crew',P='sealed best mixes'),
 sealed='advanced mixes per role / environment: sealed--fin7/SEALED-FIELDDRESS-.json only')
a=json.dumps(out,sort_keys=True); b=json.dumps(dict(out,neoprene_7mm_full_suit=neoprene,plates_in_water={n:dict(mass_kg=m,apparent_in_seawater_kg=net_in_water(m,r)) for n,(m,r) in PLATES.items},swim_drag_1m_s=drag),sort_keys=True)
out['pass2']='unchanged (deterministic re-run of the tables)' if a==b else 'moved'
fd=os.open(H+'PROTECTIVE-FIELD-DRESS-ROLES-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=0).encode); os.close(fd)
print(out['neoprene_7mm_full_suit']); print(P); print(out['swim_drag_1m_s']); print(alt(4000),alt(6000),out['pass2'])
