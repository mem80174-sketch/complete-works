""": 'single hyper unit' (the words Dec 4 2026 evening): orb (fixed or floating) + substance rack inside + crystals around it, the rack powering and moving
the crystals (ions, polarization, magnet edges, magnet combos, the other items), all contained in a crystal Rubik's / hex / capsule shell (or best mats),
stacked onto cooling; the '' tested with real heat paths. Wetware limits from PUBLIC culture practice for the
synthetic brain matter item (the log, parked until a professional search). The sealed bio line stays sealed and is not used. Writes CRYSTAL-HYPERLINK-HYPER-.json (new). No packet."""
import json,math,os,sys
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_inv2_t4460u as IV
A4=5773e-6; W4=3600.0; WID=math.sqrt(5773)/1000; HS=(3500,12500); T_COOL=(20.0,25.0,45.0)   # coolant inlet SWEEP (PUBLIC: chilled to warm-water cooling)
LIM={'silicon logic junction (PUBLIC ~85-105 C)':(85.0,105.0),'HBM (PUBLIC ~85-95 C)':(85.0,95.0),'wetware / living neural tissue (PUBLIC culture 37 C, about +-1 C)':(36.0,38.0)}
SHELL_K={'silicon (the crystal)':148,'glass / fused silica':1.4,'diamond CVD (the-named)':2000,'silicon carbide (the-named)':370,'aerogel layer (PUBLIC)':0.015}
H_NAT=(5.0,10.0)   # PUBLIC still-air natural convection W/m2K
SHAPES={'Rubik cube (the square 9144 / cube layout)':dict(area_over_V23=6.0,flat_contact_share=1/6),'hex prism 9130 (h/w 1)':dict(area_over_V23=None,flat_contact_share=None),'capsule 9143 (L = d)':dict(area_over_V23=None,flat_contact_share=0.0)}
def hexprism(hw=1.0):
    s=1.0; w=math.sqrt(3)*s; h=hw*w; A_base=1.5*math.sqrt(3)*s*s; V=A_base*h; A=2*A_base+6*s*h; return A/V**(2/3),A_base/A
def capsule(Ld=1.0):
    r=0.5; L=Ld; V=math.pi*r*r*L+4/3*math.pi*r**3; A=2*math.pi*r*L+4*math.pi*r*r; return A/V**(2/3),0.0
SHAPES['hex prism 9130 (h/w 1)']['area_over_V23'],SHAPES['hex prism 9130 (h/w 1)']['flat_contact_share']=[round(x,4) for x in hexprism]
SHAPES['capsule 9143 (L = d)']['area_over_V23']=round(capsule[0],4)
def heat_paths(P,side,shape,shell,t_shell,hs,Tc,faces=1):
    sh=SHAPES[shape]; V=side**3; A=sh['area_over_V23']*V**(2/3); Ac=sh['flat_contact_share']*A*faces
    G_cool=hs*Ac                                   # into the stacked cooling (the hs at the contact face)
    k=SHELL_K[shell]; G_wall=1/(t_shell/(k*max(A-Ac,1e-12))+1/(H_NAT[0]*max(A-Ac,1e-12)))   # shell wall then still air (worst natural convection)
    rows={}
    # (a) sealed except the cooling face
    rows['sealed shell + stacked cooling face']=dict(T_in=round(Tc+P/G_cool,1) if G_cool>0 else None,to_cooling_share=1.0,stray_to_room_W=0.0)
    # (b) fully sealed (no cooling face): only the wall + still air
    rows['fully sealed (no cooling face)']=dict(T_in=round(25.0+P/G_wall,1),to_cooling_share=0.0,stray_to_room_W=P)
    # (c) cooling face + leakage through the shell
    if G_cool>0:
        Tin=(G_cool*Tc+G_wall*25.0+P)/(G_cool+G_wall); stray=G_wall*(Tin-25.0)
        rows['cooling face + shell leakage']=dict(T_in=round(Tin,1),to_cooling_share=round(1-stray/P,6),stray_to_room_W=round(stray,3))
    return rows
def sealed_liquid_pressure:
    # PUBLIC: water thermal expansion beta 2.1e-4 /K, compressibility 4.6e-10 /Pa -> rigid full shell pressure rise per K
    return {'water: MPa per K in a rigid, full shell':round(2.1e-4/4.6e-10/1e6,3),'oil (beta ~7e-4, kappa ~6e-10): MPa per K':round(7e-4/6e-10/1e6,3),'note':'a sealed rigid shell full of liquid needs an expansion volume (gas pocket / bellows); without it a 10 K warm-up gives MPa-level pressure'}
def size_limit:
    # one-face cooling of a cube unit at the 4P power density: dT = q L / hs -> largest side before the junction limit
    q=W4/(A4*WID)
    out=[]
    for hs in HS:
        for Tc in T_COOL:
            for faces in (1,2,6):
                L=(85.0-Tc)*hs*faces/q
                out.append(dict(hs=hs,T_coolant=Tc,cooled_faces=faces,power_density_MW_m3=round(q/1e6,3),largest_cube_side_mm=round(L*1000,1)))
    return out
def power_delivery:
    return {'wired bus through the substance (the PDN)':dict(efficiency=[0.986,0.979],response='ns-us (electrical)',note='the PDN losses 1.4 / 2.1 %'),
            'optical power from the orb to photonic power converters at the parts':dict(efficiency='laser wall-plug ~0.4-0.5 x converter ~0.5-0.6 (PUBLIC GaAs laser power converters) -> ~0.2-0.3 end to end',response='ns',note='loses 70-80 % of the power as heat inside the unit'),
            'resonant inductive through the substance':dict(efficiency='~0.8-0.9 at short range (PUBLIC)',response='us',note='field near PIN / altermagnetic parts flagged'),
            'ionic conduction through an electrolyte gel':dict(efficiency='low: 1.23 V electrolysis cap forces high current and resistive loss; gas evolution',response='ms (ion drift)',note='not a power path at kW; fine for actuation'),
            'floating orb (PUBLIC levitated emitters)':dict(efficiency='none of the sourced floats makes energy; they re-emit an outside pump (mW-W class)',response='pulsed',note='cannot power kW crystals')}
def actuation:
    out=[]
    for hw in (1/8,1/2,1.0):
        t=hw*WID; m=2330*A4*t
        for sub in ('water flow (the plumbing flood / empty)','lightly gelled water (the gel)','oil (the-named)','non-stick fluid (perfluorinated, PUBLIC family)'):
            rho=IV.SUB[sub]['rho']; Wnet=(2330-rho)*9.81*A4*t
            caps={}
            for f in IV.FORCES:
                c,why=IV.force_cap(sub,f)
                if c is None: caps[f]='optical: needs %.3g W to lift'%(Wnet*IV.C/2)
                elif math.isinf(c): caps[f]='contact'
                else: caps[f]=dict(force_N=round(c*A4,4),lifts=bool(c*A4>=Wnet))
            out.append(dict(h_over_w=round(hw,4),crystal_mass_kg=round(m,4),substance=sub,net_weight_N=round(Wnet,4),forces=caps))
    return out
PREC={'needed for light coupling (Gaussian offset, 0.125 mode radius = 0.0679 dB)':'~0.65 um at a PUBLIC 10.4 um single-mode field (SMF-28 marker)','needed for the antinode catch':'12.5-54.7 nm (wave-bounce model)',
      'achievable by a floating magnetic / flow hold':'PUBLIC-unknown here (no stand-in); fixed seats meet both by construction'}
WET={'temperature':'living neural tissue needs ~37 C (+-1): the unit runs silicon at up to 85-105 C, so wetware cannot share the crystal substance at full power (see the wetware power cap); it needs its own thermal zone / loop',
     'chemistry':'cells need sterile aqueous media near pH 7.2-7.4 and ~280-320 mOsm (PUBLIC); dielectric, oil and perfluorinated fluids are not culture media; ion actuation in water gels evolves gas at 1.23 V; magnetic fields are not a chemistry issue',
     'contamination':'sealed, sterile zone; no shared fluid with the compute substance',
     'the item':'the synthetic brain matter item is parked until a professional search (the pick); used here only as the wetware case'}
def wet_cap:
    out=[]
    for hs in HS:
        for Tc in (25.0,30.0):
            P=(37.0-Tc)*hs*A4   # one 4P-sized face held at 37 C
            out.append(dict(hs=hs,T_coolant=Tc,max_W_per_4P_face_at_37C=round(P,1),share_of_4P_power=round(P/W4,4)))
    return out
def main:
    paths=[]
    for shape in SHAPES:
        for shell in SHELL_K:
            for side in (WID,2*WID,4*WID):
                n=round((side/WID)**3); P=n*W4
                for hs in HS:
                    for Tc in T_COOL:
                        for faces in (1,2):
                            r=heat_paths(P,side,shape,shell,0.005,hs,Tc,faces)
                            paths.append(dict(shape=shape,shell=shell,side_mm=round(side*1000,1),crystals=n,P_W=P,hs=hs,T_coolant=Tc,cooled_faces=faces,paths=r,
                                vs_limits={k:{p:(v['T_in'] is not None and v['T_in']<=lim[1]) for p,v in r.items} for k,lim in LIM.items}))
    best={}
    for p in paths:
        for path,v in p['paths'].items:
            key=(p['shape'],path)
            if v['T_in'] is not None and (key not in best or v['T_in']<best[key]['T_in']): best[key]=dict(T_in=v['T_in'],side_mm=p['side_mm'],shell=p['shell'],hs=p['hs'],T_coolant=p['T_coolant'],faces=p['cooled_faces'],stray_W=v['stray_to_room_W'])
    out={'what':'single hyper unit','shapes':SHAPES,'heat_paths':paths,'best_per_shape_and_path':{'%s | %s'%k:v for k,v in best.items},'size_limit_one_face':size_limit,'sealed_liquid_pressure':sealed_liquid_pressure,
      'power_delivery':power_delivery,'actuation':actuation,'precision':PREC,'wetware':WET,'wetware_power_cap':wet_cap,'limits':LIM,
      'stifled_heat_verdict':'a sealed shell does not remove heat: with no cooling face the inside climbs until the wall plus still air carry the full power (hundreds to thousands of C for kW units - far past every part limit). With a stacked cooling face, the inside sits at coolant + P / (hs x contact area); leakage through the shell is small and only helps a little. Containment does help one real thing: almost all heat goes into the cooling loop instead of the room or the neighbours (stray heat near 0 with an insulating shell) - that is a heat-capture gain, not a temperature gain.',
      'scale_verdict':'at the 4P power density a cube unit cooled through one face stays under 85 C only up to a few cm of side (size_limit_one_face); bigger hyper units need the substance itself to flow out to the cooling (the flood / empty plumbing) or cooling faces inside - so a sealed hyper unit is a chip / PC-scale form, and rack-to-building scale is many hyper units stacked on cooling plates, not one sealed block',
      'shape_verdict':'Rubik cube and hex prism have flat faces that sit fully on a cooling plate (contact share 1/6 and ~0.21 of the surface); the capsule has no flat face (needs a saddle, contact share 0 here); the cube packs and stacks with no gaps, the hex tiles in plan'}
    return out
if __name__=='__main__':
    o=main; o2=main
    o['pass2']={'result':'unchanged' if json.dumps(o,sort_keys=True,default=str)==json.dumps(o2,sort_keys=True,default=str) else 'moved','what':'full re-run of every shape x shell x size x hs x coolant x faces heat path and every walk'}
    fd=os.open(H+'CRYSTAL-HYPERLINK-HYPER-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(o,indent=0,default=str).encode); os.close(fd)
    print(o['pass2']['result'])
    for k,v in o['best_per_shape_and_path'].items: print(k,v)
    print([r for r in o['size_limit_one_face'] if r['T_coolant']==25.0])
    print(o['wetware_power_cap']); print(o['sealed_liquid_pressure'])
    a=[x for x in o['actuation'] if x['h_over_w']==1.0 and x['substance'].startswith('water')][0]; print(a)
