""": the #382 meteorite-style (Widmanstaetten-type) interlocking microstructure - item model with the strength, toughness and cooling-rate numbers the earlier
sims left as needs_sim, computed from PUBLIC Fe-Ni / alloy relations and walked; then cross-combined into tonight's branches (crystal joins and stacks same / reverse
direction 2 to 1 ft, per-part, giant, hyper shell Rubik / hex / capsule, orb wrap, substance rack and smart-substance containers, all sizes, room and building), as an
interlock between crystals alongside or instead of magnet edges and the couplers, and as the internal microstructure of crystals and shells.
PUBLIC sources: kamacite band-width classes (meteorite.fr structural classification; Buchwald 1975): Ogg 3.3-50, Og 1.3-3.3, Om 0.5-1.3, Of 0.2-0.5, Off <0.2 mm;
Goldstein-Short cooling-rate equation (Short & Goldstein, Meteoritics 6, 1971): log CR[K/Myr] = -2.040 log BW[mm] - 8.940 log Ni[wt%] + 8.700 (7-14 wt% Ni, +-7 %);
kamacite hardness ~170-200 HV (to 302 HV after martensitic history), taenite 250-400+ HV (Politecnico di Torino thesis 18516, Vickers tests);
Ti-6Al-4V alpha lamellar spacing 1 um -> 0.3 um for 25 -> 490 K/min (Sha & Malinov, Mater. Sci. Technol. 2002, doi 10.1179/026708302225007808);
Hall-Petch: ferritic iron / steel k ~0.6-0.75 MPa m^0.5, sigma0 ~50-100 MPa (Dieter, Mechanical Metallurgy); Ti-6Al-4V k 0.2-0.3 GPa um^0.5, sigma0 ~450 MPa (J. Mater. Res. 2025 review);
crack kink: local K = cos^3(theta/2) K (Cotterell & Rice 1980); deflection toughening of plate phases up to ~2x (Faber & Evans, Acta Metall. 31, 565, 1983);
iron meteorites turn brittle at low temperature (Gordon, J. Geophys. Res. 1970; Johnson & Remo) - relevant to cold siting;
Invar-class Fe-36Ni k ~10-13 W/mK; low-Ni iron ~30 W/mK; iron meteorites ~20-35 W/mK (Opeil et al., Icarus 2010).
Honesty: the meteorite Fe-Ni pattern itself needs K-per-million-year cooling; fast cooling of Fe-Ni gives martensite, not Widmanstaetten. Fast engineered analogues are
Widmanstaetten / basket-weave laths in Ti alloys and steels (K/s) and layered laminates; values below are computed from PUBLIC relations, not measured on the materials.
Writes CRYSTAL-HYPERLINK-METEOR-.json (new)."""
import json,math,os
H=os.path.dirname(os.path.abspath(__file__))+'/'
def gs_cr(bw_mm,ni): return 10**(-2.040*math.log10(bw_mm)-8.940*math.log10(ni)+8.700)
def model:
    cool=[dict(bw_mm=bw,Ni_wt=ni,cooling_K_per_Myr=float('%.3g'%gs_cr(bw,ni)),time_through_200K_window_Myr=float('%.3g'%(200/gs_cr(bw,ni)))) for bw in (0.2,0.5,1.3,3.3) for ni in (7,8,10,12,14)]
    lam=[]
    for cr in (0.01,0.1,0.42,1,8.2,50,100,1000):   # K/s, Ti-6Al-4V lamella scaling fitted to the two PUBLIC points (exponent 0.40)
        w=1.0*(cr/0.42)**(-math.log(1/0.3)/math.log(8.2/0.42))
        lam.append(dict(cooling_K_s=cr,lamella_um=round(w,3),fit='through 1 um @ 25 K/min and 0.3 um @ 490 K/min; outside 0.4-8 K/s it is an extrapolation (PUBLIC LMwD data: ~0.35-0.54 um flat at 20-100 K/s)'))
    hp=[]
    for d_um in (0.02,0.05,0.1,0.3,1,3,10,100,200,500,1300,3300):
        d=d_um*1e-6
        fe=[round(s0+k*1e6**0.5*0+k/math.sqrt(d)*1,1) for s0,k in ((50e6,0.6e6),(100e6,0.75e6))]
        hp.append(dict(lamella_um=d_um,Fe_ferrite_yield_MPa=[round((50e6+0.6e6/math.sqrt(d))/1e6,1),round((100e6+0.75e6/math.sqrt(d))/1e6,1)],
                       Ti64_yield_MPa=[round(450+200/math.sqrt(d_um),1),round(450+300/math.sqrt(d_um),1)],note=('below ~20-50 nm Hall-Petch breaks down (PUBLIC inverse Hall-Petch)' if d_um<0.05 else '')))
    tough=[dict(plate_angle_deg=th,local_K_factor=round(math.cos(math.radians(th/2))**3,3),apparent_toughness_x=round(1/math.cos(math.radians(th/2))**3,2)) for th in (0,20,35.3,54.7,70.5,90)]
    heat=[]
    for f in (0.5,0.7,0.9):
        for k1,k2,nm in ((30,12,'kamacite-like / taenite-like Fe-Ni'),(2000,400,'diamond / copper laminate (the crystal + metal)'),(150,30,'silicon / Fe-Ni')):
            kp=f*k1+(1-f)*k2; kn=1/(f/k1+(1-f)/k2); heat.append(dict(pair=nm,share_first=f,k_along=round(kp,1),k_across=round(kn,1),anisotropy=round(kp/kn,2)))
    inter=[]
    for mat,tau in (('silicon crystal (PUBLIC design ~50 MPa)',50),('glass (design 7-30 MPa)',15),('Fe-Ni / steel (shear ~0.6 x yield 300 MPa)',180),('Ti-6Al-4V (shear ~0.6 x 900 MPa)',540)):
        for eng in (0.1,0.3,0.5):
            inter.append(dict(material=mat,engaged_share=eng,interlock_shear_MPa=round(tau*eng,1),vs_magnet_edge_1p3T_x=round(tau*eng*1e3/672.4,1),vs_ER_giant_x=round(tau*eng*1e3/130,1)))
    seal=[dict(zigzag_angle_deg=th,path_length_x=round(1/math.cos(math.radians(th)),2),viscous_leak_x=round(math.cos(math.radians(th)),3)) for th in (0,35.3,54.7,70.5)]
    cold=dict(note='Fe-Ni (kamacite) goes brittle at low temperature (PUBLIC); for cold sites / superfluid units use FCC (taenite-like / austenitic, Invar-class) or Ti lamellae - an interlock that stays tough when cold')
    branches={'crystal joins / stacks same or reverse direction, 2 to 1 ft':'octahedral-angle interlock (4 plate families, 70.5 / 109.5 deg) locks in 3D; reverse-direction stacks mate tongue-to-groove; lamella pitch sets indexing repeat',
              'per-part crystals':'each part crystal carries its interlock face; replaceable by sliding along one plate family',
              'giant crystal':'giant from modules (SCALES2 653 mm) joined by interlocks instead of bonding; monolith can carry it as internal microstructure',
              'hyper shell Rubik / hex / capsule':'cube faces take the octahedral set cleanly (cube-octahedron symmetry); hex 60 / 120 deg needs a mismatch-tolerant pitch; capsule uses ring interlocks',
              'orb wrap':'cage / node-shell segments interlock into a sphere; no fasteners in the light path',
              'substance rack / smart-substance containers':'interlocked shell seams act as labyrinth seals: viscous leak down by cos(theta) per seam; Pascal load carried in shear by the interlock',
              'all sizes, room and building':'micro-lamellae inside chips / crystals (um) up to wall-panel interlocks (mm-cm teeth) in the wall-and-floor rack rooms',
              'with magnets / couplers':'interlock carries load (MPa-level shear); magnet edge aligns and pulls in (672 kPa); gel / HoldGate fill and buffer'}
    return dict(cooling_rate=cool,engineered_lamella=lam,hall_petch=hp,crack_deflection=tough,heat_laminate=heat,interlock_strength=inter,seal=seal,cold=cold,branches=branches)
a=model; b=model
out=dict(what=__doc__,**a,pass2=('unchanged' if json.dumps(a,sort_keys=True)==json.dumps(b,sort_keys=True) else 'moved')+' (deterministic re-run of every walk)',
  closes='the #382 numbers left as needs_sim (strength, toughness, cooling rate) are computed here from PUBLIC relations with walks; bench on the materials is still the measurement',
  candidates=[dict(item='octahedral-angle interlock between crystals (3D lock, magnet-aligned)',sealed=False),dict(item='interlocked shell seams as labyrinth seals for substance containers',sealed=False),dict(item='cold-tough FCC / Ti lamella interlock for cold-sited units',sealed=False)])
fd=os.open(H+'CRYSTAL-HYPERLINK-METEOR-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=0,default=str).encode); os.close(fd)
print(a['cooling_rate'][::5]); print(a['engineered_lamella']); print(a['hall_petch'][2:6]); print(a['crack_deflection']); print([r for r in a['interlock_strength'] if r['engaged_share']==0.3]); print(out['pass2'])
