"""v2 (text fix: eps cap ~2-3e13, ratio ~1e-25; numbers unchanged).  NEUTRINO-REJECTION FORCE branch (the-OPEN),  (log, ): passing neutrinos are rejected (not destroyed) by a hidden magnetic-like
component, shooting them away -> force + '. Verifies the parent's numbers, gives distinguishing signatures,
existing bounds on an enhanced coupling eps (free parameter), and required sensitivity. Writes NEUTRINO-REJECT2-.json (new, O_EXCL, 600)."""
import json,math,os,sys
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_sweep7_t4460u as S
NA=6.022e23; c=2.998e8; MeV=1.602e-13
# PUBLIC solar fluxes (BS05(OP)/B16 order, cm-2 s-1) and mean energies (MeV)
SOL={'pp':(5.98e10,0.267),'pep':(1.44e8,1.442),'7Be':(4.93e9,0.814),'8B':(5.46e6,6.7),'13N':(2.8e8,0.706),'15O':(2.1e8,0.996)}
NUC={'Be':(9.012,5),'Ti':(47.87,26),'Pt':(195.08,117),'Pb':(207.2,125),'W':(183.84,110),'H2O (per O)':(18.015,8)}
def solar:
    eflux=sum(f*E for f,E in SOL.values)*MeV*1e4            # W/m2
    return dict(energy_flux_W_m2=S.g(eflux),fraction_of_1361=S.g(eflux/1361),momentum_flux_full_absorption_Pa=S.g(eflux/c))
def accel(name,eps=1.0):
    A,N=NUC[name]; per_kg=1000/A*NA
    a=0.0
    for f,E in SOL.values: a+=f*1e4*(E*MeV/c)*(4.22e-45*N*N*E*E*1e-4)*per_kg     # m/s2 (upper bound: full momentum transfer per CEvNS)
    return eps*a
def run:
    s=solar; g_sun=5.93e-3
    acc={k:S.g(accel(k)) for k in NUC}
    da_BeTi=accel('Ti')-accel('Be'); da_TiPt=accel('Pt')-accel('Ti')
    bounds={'Eot-Wash torsion balance (Schlamminger et al. PRL 100, 041101, 2008; Wagner et al. CQG 29, 184002, 2012)':dict(da_m_s2=3e-15,pair='Be-Ti',eps_max=S.g(3e-15/da_BeTi)),
      'MICROSCOPE (Touboul et al. PRL 129, 121102, 2022: eta ~1e-15 in g~7.9 m/s2)':dict(da_m_s2=1e-14,pair='Ti-Pt',eps_max=S.g(1e-14/da_TiPt),note='Sun-direction force appears at a different frequency than its Earth-EP test; order-of-magnitude bound'),
      'COHERENT CEvNS rate (Science 357, 1123, 2017; PRL 129, 081801, 2022)':dict(eps_max='~1.2-1.5 if the enhancement is the same (Standard Model) interaction at 10-50 MeV',note='strongest by far for a universal enhancement'),
      'neutrino magnetic moment (XENONnT PRL 129, 161805, 2022)':dict(limit='mu_nu < 6.4e-12 Bohr magnetons',note='bounds a literal magnetic rejection of neutrinos by matter')}
    a_react=1.2e17*4*MeV/c*(4.22e-45*125**2*16*1e-4)*(1000/207.2*NA)
    sig=dict(sun_direction='force points away from the Sun (rejection) - a lab torsion balance sees it rotate once per solar day',
      day_night='flux through Earth drops by only ~1e-11 (optical depth); the day / night signal is the rotating direction, not the size',
      annual='flux ~1/r^2: eccentricity 0.0167 gives +-3.3% (peak early January); Borexino saw this in 7Be (Astropart Phys 92, 21, 2017)',
      reactor_on_off=dict(momentum_flux_3GW_20m_Pa=S.g(1.2e17*4*MeV/c),vs_solar=S.g(1.2e17*4*MeV/c/s['momentum_flux_full_absorption_Pa']),accel_Pb_m2_s=S.g(a_react),note='~2000x the solar momentum flux at 20 m: the best on/off handle'),
      geoneutrino_up=dict(momentum_flux_Pa=S.g(5e10*1.5*MeV/c),direction='net upward'),
      composition='a push ~sigma per kg ~N^2/A: differs between materials - gravity does not (equivalence principle)')
    need=dict(sm_accel_Pb_m2_s=acc['Pb'],torsion_floor_m2_s=1e-15,improvement_needed_x=S.g(1e-15/accel('Pb')),reactor_case_improvement_x=S.g(1e-15/a_react),
      capsule_and_nets='a dense capsule or net raises the total force (more mass) but not the acceleration per kg, which is what balances read; best gain = composition contrast (W vs Be: N^2/A 66 vs 2.8)')
    return dict(what=' NEUTRINO-REJECTION FORCE (the-OPEN)',the="",
      parent_numbers_check=dict(parent='~2% of L_sun, ~27 W/m2, ~1e-7 Pa',computed=s,verdict='close: from PUBLIC fluxes it is ~2.4% (~33 W/m2) and ~1.1e-7 Pa at full absorption; 1e-7 Pa order is right, 27 W/m2 is ~20% low'),
      sm_accel_per_kg_m2_s=acc,solar_gravity_m2_s=g_sun,ratio_Pb_to_gravity=S.g(accel('Pb')/g_sun),
      differential_BeTi_m2_s=S.g(da_BeTi),differential_TiPt_m2_s=S.g(da_TiPt),bounds_on_eps=bounds,signatures=sig,required_sensitivity=need,
      honest=['At Standard Model coupling the push is ~1e-25 of solar gravity on lead and differs by material - it cannot be gravity.',
        'An enhanced coupling eps is capped near 1 by CEvNS measurements if it is the same interaction; a separate hidden coupling is capped by torsion / MICROSCOPE only at eps ~2-3e13 (table) - still a push, composition-dependent, not gravity.',
        'Rejection (elastic) of an isotropic flux gives no net pull (Maxwell refill); only the directional solar / reactor parts give a push.'],
      tiers=dict(rejection_as_gravity='FAIL (size and composition dependence)',extra_hidden_push='the-OPEN, bounded',reactor_on_off_torsion_test='PARTIAL: feasible concept, needs ~1e7 better than today'))
if __name__=='__main__':
    a=run; b=run; same=json.dumps(a,sort_keys=True)==json.dumps(b,sort_keys=True); a['pass2']='unchanged (deterministic re-run identical: %s)'%same
    S.wj(H+'NEUTRINO-REJECT2-.json',a)
    print(json.dumps({k:a[k] for k in ('parent_numbers_check','sm_accel_per_kg_m2_s','ratio_Pb_to_gravity')}),json.dumps({k:v.get('eps_max') for k,v in a['bounds_on_eps'].items}),a['signatures']['reactor_on_off'],a['required_sensitivity'])
