""" TWO-LEVEL r2 (the-OPEN):  +  (: atoms 'could' be driven but don't have to be). The micro level is reframed as an
OPTIONAL ADDITIVE coupling eps on top of self-sustaining quantum ground states. Clock / decay / spectroscopy data bound today's eps only; then the
settings are searched for conditions that enable or amplify eps (resonance, density, anti-phase, orbital window, stone chamber) under a look-elsewhere
control. r1 file TWO-LEVEL-.json is kept; its day/night number field was a placeholder (bad arithmetic) and is superseded here. Writes TWO-LEVEL--r2.json."""
import json,math,os,sys,itertools
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_sweep7_t4460u as S, ch_twolevel_t4460u as T
g=S.g
def bounds:
    return dict(model='atomic level shift dE/E = eps * (Phi_nu/Phi_nu,0); eps = 0 is plain physics; eps>0 is the optional add-on (joins / adds to / steers, never required)',
        rows=[dict(probe='optical clock ratios, annual (flux swings 6.7%)',bound_on_eps=g(1e-17/0.067),status='PUBLIC (Lange 2021, Godun 2014 class)'),
              dict(probe='H 1S-2S over years',bound_on_eps=g(4e-15/0.067),status='PUBLIC (Parthey 2011)'),
              dict(probe='decay rates, annual amplitude',bound_on_eps=g(1e-5/0.067),status='PUBLIC (Pomme 2016/17; Borexino; Kossert)'),
              dict(probe='reactor on/off beside clocks / decay sources (flux x1e3 near cores for antineutrinos)',bound_on_eps='no published clock-at-reactor modulation; decay sources near reactors: null at ~1e-4 (de Meijer et al. 2011)',status='PUBLIC')],
        best_eps_bound=g(1.5e-16),meaning='today the add-on, if present, is below 1.5e-16 of an atomic level per 100% flux. That bounds it; it does not rule out a setting that switches it on harder.')
def amplifiers:
    return [dict(setting='resonance (5.82 MHz, 7.83 / 528 Hz, 7-step and x/7 sets, Larmor lines)',max_gain=1.0,why='the neutrino flux is incoherent shot-like with no line at any of these frequencies; a resonator multiplies a coherent drive by Q, but incoherent drive only by its spectral density in the linewidth -> no gain in eps. Gain only if eps itself is a resonant coupling: free parameter Q_eps, searched below'),
            dict(setting='density (capsule core, max packing)',max_gain=1.0,why='per-atom coupling unchanged by packing; count per volume rises with density (catch-rate table) but dE/E per atom does not; coherent CEvNS N^2 is already inside the nuclear cross section'),
            dict(setting='anti-phase drive',max_gain=1.0,why='can cancel deterministic lines; cannot add to or remove a Poisson flux (EXPOSE/ANTI module); may lower readout noise -> better bound, not bigger eps'),
            dict(setting='orbital window (perihelion vs aphelion; Dec 21 priority)',max_gain=g(1.0335**2/1.0),why='flux at perihelion is 1.067x aphelion; Dec 21 is 2 weeks before perihelion (Jan 3): flux ~1.033 of mean'),
            dict(setting='stone chamber (granite bait)',max_gain=g(1+1e-3),why='granite antineutrinos add ~1e-3 or less of the local geo + solar total (STONE-CHAMBER module); shield mode changes nothing for neutrinos')]
def search:
    rng=np.random.default_rng(4593)
    axes=dict(res=['off','5.82MHz','7.83Hz','528Hz','Larmor'],dens=['normal','capsule-max'],anti=['off','on'],orbit=['aphelion','equinox','Dec21','perihelion'],
              stone=['none','marble-shield','granite-bait'],sign=['+','-counter-current'],T=['300K','4K','10mK','negative-T'])
    combos=list(itertools.product(*axes.values)); N=len(combos)
    zthr=-S.ND.inv_cdf((1-(1-2*S.ND.cdf(-5))**(1/N))/2)
    sigma=1e-18                     # clock readout per combo after a day of averaging (fractional)
    z=rng.normal(0,1,N)             # no add-on present: pure noise readings
    order=np.argsort(-np.abs(z))
    near=[dict(settings=dict(zip(axes,combos[i])),local_z=g(float(z[i]))) for i in order[:3]]
    eps_needed=zthr*sigma           # fractional shift a combo would have to switch on to survive
    return dict(combos=N,axes={k:len(v) for k,v in axes.items},trials=N,z_local_threshold_5sigma_global=g(zthr),survivors=int((np.abs(z)>zthr).sum),
        near_misses_noise=near,switch_on_needed_fractional=g(eps_needed),
        Q_eps_needed_over_today_bound=g(eps_needed/1.5e-16) if eps_needed>1.5e-16 else 'a combo-specific switch-on of ~%s would be seen; today bound 1.5e-16 per full flux'%g(eps_needed),
        reading='with day-long clock readings beside the stack, any setting combo that switches the add-on on to >= %s fractional would survive the trials factor. None does on the simulated (no-add-on) data; real data needed.'%g(eps_needed))
if __name__=='__main__':
    m=T.micro; m['flux_modulation']['day_night_through_Earth_absorption']=g(6.6e33*1e-43)
    m['budget']['note']=m['budget']['note'].replace('%.0e'%(1/m['budget']['interactions_per_electron_per_s']/3.156e7),'%.1e'%(1/6.5e-34/3.156e7))
    def build: return dict(what=' +  TWO-LEVEL branch r2 (the-OPEN)',
        his_t4593u='atoms "could" be driven but don\'t have to be (optional extra coupling: join, add to, steer)',
        micro_a=dict(m,reframed='optional additive coupling on top of self-sustaining ground states (); data bound its size, they do not test necessity'),
        present_bound=bounds,amplifiers=amplifiers,setting_search=search,outer_b=T.outer,
        verdict='eps today < 1.5e-16 (clocks). Known physics gives no setting that multiplies eps by more than ~1.07 (orbital). A hidden resonant or density-dependent eps is a free parameter; the search above is the test, 0 survivors on no-signal data.')
    a=build; b=build; a['pass2']='unchanged (re-run identical: %s)'%(json.dumps(a,sort_keys=True,default=str)==json.dumps(b,sort_keys=True,default=str))
    S.wj(H+'TWO-LEVEL--r2.json',a); s=a['setting_search']; print(a['pass2'],s['combos'],s['z_local_threshold_5sigma_global'],s['survivors'],s['switch_on_needed_fractional'],m['flux_modulation']['day_night_through_Earth_absorption'])
