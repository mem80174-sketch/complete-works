""": Pascal's law (PUBLIC post: pressure in a confined fluid is transmitted equally in all directions) applied to the substance rack and hyper unit as a
hydraulic / pressure method to move, hold and evenly load the crystals and to pump coolant or gel; compared with the ion, polarization and magnetic movers.
All per unit face area (pressure-equivalent) so no face size is chosen. PUBLIC values marked. Writes CRYSTAL-HYPERLINK-PASCAL-.json (new). No packet."""
import json,math,os
H=os.path.dirname(os.path.abspath(__file__))+'/'
MU0=4e-7*math.pi; E0=8.854e-12
def model:
    hyd={'%g MPa'%p:dict(pressure_kPa=p*1e3,range=('microfluidic (PUBLIC)' if p<=1 else 'industrial hydraulics (PUBLIC 10-35 MPa)')) for p in (0.01,0.1,1,10,35)}
    mag={'%g T'%B:round(B*B/(2*MU0)/1e3,1) for B in (0.1,0.5,1.0,1.3)}                     # magnetic pressure kPa
    pol={'oil er 2.2, E %g MV/m'%E:round(E0*2.2*(E*1e6)**2/2/1e3,3) for E in (1,5,12,20)}    # Maxwell stress kPa; PUBLIC oil breakdown ~10-20 MV/m
    pol_w={'water er 80, E %g kV/m (electrolysis-limited DC; AC only)'%E:round(E0*80*(E*1e3)**2/2/1e3,6) for E in (10,100,1000)}
    # Pascal: uniform pressure on a fully immersed body gives zero net force (only the gravity gradient: buoyancy). Moving needs a pressure DIFFERENCE across the crystal
    # (crystal as a piston in a channel / bellows / chamber wall). Holding: uniform clamp pressure on every face, equal on all crystals in one chamber.
    move=dict(rule='net force = dp x face area; uniform p alone = 0 net force (buoyancy only)',dp_needed_to_lift_1cm_Si_kPa=round(2329*9.81*0.01/1e3,3),
              note='a 1 cm tall silicon crystal needs only 0.23 kPa of dp to lift; 0.1 MPa gives 437x its weight')
    hold=dict(evenness='every crystal in one sealed chamber sees the same p (static); under flow p drops along the path, so only equal-length paths (the superlink [0019]: equal pressure drop to every end) keep it equal',
              contact_conductance='clamp pressure raises thermal contact conductance (PUBLIC: rises roughly with pressure^0.6-1 for bare contacts); a gel or paste gap needs much less clamp')
    # shell must take the pressure: thin sphere sigma = p r / (2 t); cylinder p r / t. PUBLIC design stress: glass ~7-50 MPa, silicon ~100-300 MPa (brittle), steel 200 MPa
    shell={}
    for p in (0.1,1,10):
        shell['%g MPa'%p]={m:dict(sphere_t_over_r=round(p/(2*s),4),cylinder_t_over_r=round(p/s,4)) for m,s in (('glass 30 MPa design',30),('silicon 100 MPa design',100),('steel 200 MPa design',200))}
    # pumping: P = dp Q / eta; coolant for 3.6 kW (PN-9A face load used before) at dT 10 K
    Q=3600/(1000*4186*10)
    pump={'%g MPa'%dp:dict(hydraulic_W=round(dp*1e6*Q,2),shaft_W_eta_0_5=round(dp*1e6*Q/0.5,2),share_of_3_6kW=round(dp*1e6*Q/0.5/3600,4)) for dp in (0.01,0.1,0.3)}
    # gel: Hagen-Poiseuille dp = 8 mu L Q / (pi r^4); 1 m of 5 mm-radius pipe, same Q
    gel={nm:round(8*mu*1.0*Q/(math.pi*0.005**4)/1e6,4) for nm,mu in (('water 1 mPa s',1e-3),('oil 30 mPa s',0.03),('gel 1 Pa s',1.0),('gel / paste 100 Pa s',100.0))}
    speed=dict(pressure_wave_water_m_per_s=1480,delay_per_m_ms=round(1/1480*1e3,3),magnet_coil_note='coil L/R time, typically ms (PUBLIC)',electrostatic_note='us-ms, set by the driver')
    rank=[('hydraulic dp (Pascal), 0.1-35 MPa','100-35000 kPa','highest force per area; needs a sealed, pressure-rated chamber; moves a crystal only as a piston / across a wall; holds all crystals evenly'),
          ('magnet edge / magnet combos','%s kPa'%mag['1.3 T'],'contact-free, needs magnetic material or coils; no pressure vessel'),
          ('polarization / Maxwell stress in oil (the polar)','up to %s kPa'%pol['oil er 2.2, E 20 MV/m'],'fast, tiny force; breakdown-limited'),
          ('ion movers (the ion)','see HYPER: 3.1 N vs magnet 3,882 N on the same face','electro-osmotic / ion drag; small force, can pump fluid')]
    return dict(hydraulic=hyd,magnetic_pressure_kPa=mag,polar_oil_kPa=pol,polar_water_kPa=pol_w,move=move,hold=hold,shell_thickness=shell,pump_3_6kW=pump,
                gel_dp_MPa_per_m_at_coolant_flow=gel,speed=speed,rank_force_per_area=rank,
                verdict=('Pascal pressure is the strongest holder and the best even-loader (same pressure on every crystal face in one chamber) and is how coolant / gel is pumped; '
                 'it does not move a free-floating crystal by itself - a uniform pressure has zero net force - so moving needs a pressure difference across a wall, piston or bellows, '
                 'or the magnet / ion / polar movers. Ranking by force per area: hydraulic > magnet (672 kPa at 1.3 T) >> polar (<=4 kPa in oil) ; ion small. A pressurised sealed unit '
                 'needs its shell sized for it (sphere t/r = p/2sigma) and an expansion volume. Gels need 1000-100000x the pump pressure of water at the same flow, so gel is moved slowly or held, not circulated.'))
a=model; b=model
out=dict(what=__doc__,public=dict(post='PhysicsExpvf, Pascal law and hydraulics (Dec 4 2026)'),**a,pass2=('unchanged' if json.dumps(a,sort_keys=True)==json.dumps(b,sort_keys=True) else 'moved')+' (deterministic re-run of every walk)')
fd=os.open(H+'CRYSTAL-HYPERLINK-PASCAL-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=0,default=str).encode); os.close(fd)
print(a['magnetic_pressure_kPa'],a['polar_oil_kPa'],a['pump_3_6kW'],a['gel_dp_MPa_per_m_at_coolant_flow'],out['pass2'])
