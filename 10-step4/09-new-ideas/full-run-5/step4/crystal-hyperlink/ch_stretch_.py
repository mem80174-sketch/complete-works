""" STRETCH add-on to the dark-energy branch (the-OPEN),  (): dark energy changes because space is stretched / forced out, and
that act may seed hidden particles. Parker creation, time-varying w, coupling to hidden seeding. 'giddeons' held the-OPEN (answer pending; nothing picked).
Writes STRETCH-.json."""
import json,math,os,sys
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_sweep7_t4460u as S
g=S.g; hbar=1.055e-34; c=2.998e8; Mpc=3.086e22
H0=67.7e3/Mpc; rhoL=5.3e-10
def parker:
    rho_now=hbar*H0**4/c**3
    return dict(what='quantum fields in an expanding universe create particles (Parker, Phys. Rev. Lett. 21 (1968) 562; Phys. Rev. 183 (1969) 1057)',
        rule='conformally coupled massless fields (photons) are NOT created in a flat FRW universe (Parker theorem); massive or minimally coupled fields are; rate set by the expansion rate H vs mass',
        today=dict(scale_J_m3=g(rho_now),over_dark_energy=g(rho_now/rhoL),reading='today H is tiny (2.2e-18 /s): stretch-created energy ~H^4 is ~1e-121 of dark energy'),
        early=dict(inflation='during inflation (H up to ~1e13 GeV) gravitational production is large: seeds density fluctuations, can make superheavy dark matter ("WIMPzillas", Chung-Kolb-Riotto 1998; Kuzmin-Tkachev)',status='PUBLIC'),
        his_fit='the "stretching seeds hidden particles" is real physics in the EARLY universe; today it is negligible',status='PUBLIC')
def wz:
    rows=[]
    for nu in (1e-3,3e-3):    # running vacuum rho_L(H)=rho0+nu*3(H^2-H0^2)/(8piG) (Sola Peracaula et al.)
        rows.append(dict(model='running vacuum',nu=nu,dw_today_approx=g(-2*nu*0.31/0.69*3/2)))
    for xi in (0.1,0.3,0.9):  # DE -> hidden transfer Q=xi*H*rho_de with w_DE=-1: rho_de ~ a^-xi -> w_eff=-1+xi/3
        rows.append(dict(model='interacting: dark energy decays into hidden particles, Q = xi H rho_de',xi=xi,w_eff=g(-1+xi/3)))
    return dict(rows=rows,DESI_compare='DESI DR2 w0 ~ -0.7..-0.75 would need xi ~ 0.8-0.9 if all of it were decay; interacting-dark-sector fits to CMB + growth usually allow |xi| <~ 0.1-0.3 (model dependent) -> tension',
        phantom='DESI fits cross w=-1 in the past (w<-1 earlier); simple decay into particles gives w_eff > -1 only: matches today, not the earlier phantom part unless energy flows the other way (hidden -> dark energy) at early times',status='PUBLIC fits + this toy')
def coupling:
    return dict(chain='stretch -> (Parker today: negligible; or dark-energy decay Q=xi H rho_de) -> hidden particles (w=0) -> those particles dilute and add positive pressure',
        energy='if xi ~ 0.1, hidden particles gain ~10% of a Hubble time\'s dark energy: ~5e-11 J/m3 -> would show as extra dark-matter-like density growing at late times; constrained by growth (fsigma8) and lensing at the ~few % level',
        ties=['JETS () energy is 6e-7 of dark energy: the stretch route is a far bigger possible source than jets','matches the "forced out" picture only as an energy transfer, not as a push'],tier='the-OPEN')
def giddeons:
    return dict(his_word='giddeons (half-remembered)',status='the-OPEN: answer pending; nothing chosen',offered_by_relay=['geons (Wheeler 1955: self-held gravitational/EM wave bundles)','gravitinos (supergravity partner of the graviton)','gluons (strong force carriers)','chameleons (screened scalar dark-energy field, Khoury-Weltman 2004)'],
        note='kept as a placeholder slot in the combine; filled only from the answer')
if __name__=='__main__':
    def build: return dict(what=' STRETCH add-on to dark-energy branch (the-OPEN)',the='dark energy changes over time because space is being stretched / forced out; that act may also seed hidden particles',
        parker_creation=parker,time_varying_w=wz,coupling_to_hidden_seeding=coupling,giddeons=giddeons,
        verdict='real: stretching creates particles (Parker) - huge in inflation, ~1e-121 of dark energy today. A dark-energy -> hidden-particle decay gives w>-1 now (DESI-like) but needs a coupling larger than growth data like; no phantom past. Open, bounded.')
    a=build; b=build; a['pass2']='unchanged (re-run identical: %s)'%(json.dumps(a,sort_keys=True)==json.dumps(b,sort_keys=True))
    S.wj(H+'STRETCH-.json',a)
    print(a['pass2'],a['parker_creation']['today'],[r.get('w_eff',r.get('dw_today_approx')) for r in a['time_varying_w']['rows']])
