""" JETS -> HIDDEN SEEDING -> DARK ENERGY branch (the-OPEN),  (). The rejection mechanism modelled as a hidden-sector fluid
seeded by black-hole jets with energy injection Q(z) tracking the AGN history; checked against w, DESI 2024/2025, Farrah 2023 + rebuttals, energy budget.
PUBLIC data + known physics; no discovery claim. Writes DARK-ENERGY-.json."""
import json,math,os,sys
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_sweep7_t4460u as S
g=S.g; c=2.998e8; Mpc=3.086e22; Msun=1.989e30
H0=67.7e3/Mpc; rho_c=3*H0**2/(8*math.pi*6.674e-11); OmL=0.69; OmM=0.31
def budget:
    rhoL=OmL*rho_c*c**2
    rhoBH=4.5e5*Msun/Mpc**3     # Soltan / local BH mass density (Marconi 2004; Shankar 2009), PUBLIC
    rad=0.1/(1-0.1)*rhoBH*c**2  # radiated, comoving
    jet_hi=rad*1.0; jet_lo=rad*0.1
    return dict(dark_energy_J_m3=g(rhoL),BH_mass_density_kg_m3=g(rhoBH),accretion_radiated_J_m3=g(rad),jet_energy_J_m3_range=[g(jet_lo),g(jet_hi)],
        ratio_jets_to_dark_energy=[g(jet_lo/rhoL),g(jet_hi/rhoL)],note='all energy ever released by black-hole growth (Soltan argument, 10% efficiency, jets 10-100% of it) is ~6e-8..6e-7 of today\'s dark energy density, before redshift losses')
def model:
    z=np.linspace(0,8,4001); a=1/(1+z)
    psi=(1+z)**2.7/(1+((1+z)/2.9)**5.6)             # AGN/SF history shape (Madau & Dickinson 2014)
    lna=np.log(a)[::-1]; ps=psi[::-1]; zz=z[::-1]
    Hz=lambda zv:H0*np.sqrt(OmM*(1+zv)**3+OmL)
    out={}
    for wh in (1/3,0.0,-1.0):
        rho=np.zeros_like(lna)
        for i in range(1,lna.size):
            d=lna[i]-lna[i-1]; Q=ps[i]/Hz(zz[i])   # dt = dlna / H
            rho[i]=rho[i-1]*math.exp(-3*(1+wh)*d)+Q*d
        bud=budget; E_tot=float(bud['jet_energy_J_m3_range'][1])
        scale=E_tot/np.trapezoid(ps/Hz(zz)*np.exp(3*(1+0)*0),lna)   # normalise injected comoving total to the max jet budget
        r0=rho[-1]*scale
        # effective w today from d ln rho / d ln a = -3(1+w_eff)
        dl=(np.log(rho[-1])-np.log(rho[-50]))/(lna[-1]-lna[-50]); weff=-1-dl/3
        out['w_h=%s'%('1/3' if wh>0 else int(wh))]=dict(rho_today_J_m3=g(r0),fraction_of_dark_energy=g(r0/float(bud['dark_energy_J_m3'])),w_eff_today=g(weff),
            pressure_sign='positive (decelerates in GR)' if wh>=0 else 'negative (accelerates)')
    return dict(fluid='d rho/d ln a = -3(1+w_h) rho + Q/H, Q(z) ~ AGN history, normalised to the MAX jet budget',runs=out,
        reading='flung / repelled particles carry kinetic pressure p>0 (w_h 0..1/3): in GR pressure GRAVITATES, so this decelerates. Only a vacuum-like w_h=-1 component accelerates; even then, at the jet budget it is ~6e-7 of the needed amount. Note: w_eff here is the APPARENT w of a fed component (feeding makes rho fall slower than a^-3); it does not change the sign of the real pressure, which is what sets acceleration')
def observations:
    return dict(w=dict(value='w = -1.03 +/- 0.03 (Planck 2018 + BAO + SN, constant-w)',uniform='dark energy shows no clustering on any probed scale; jets are localized to galaxies/clusters (lobes <~ few Mpc vs Hubble radius 4400 Mpc)',status='PUBLIC'),
        DESI=dict(DR1_2024='w0waCDM preferred at 2.5-3.9 sigma (w0 ~ -0.55..-0.73, wa ~ -1.3..-0.7 depending on SN set) (DESI 2024 VI)',DR2_2025='2.8-4.2 sigma preference for evolving dark energy (DESI DR2, March 2025)',
            reading='hint that dark energy weakens at late times, possibly crossing w=-1 in the past (phantom crossing). Not yet 5 sigma; systematics in SN samples debated',status='PUBLIC'),
        farrah2023=dict(claim='black-hole masses in elliptical galaxies grow as a^k with k ~ 3 since z ~ 0.7-2.5; k=3 BHs act as a w=-1 source and could supply dark energy (Farrah et al., ApJL 944 L31, 2023; Croker et al.)',
            rebuttals=['Andrae & El-Badry 2023 (A&A): Gaia BH binaries / X-ray binaries inconsistent with k=3 mass growth','Rodriguez 2023 (ApJL): Gaia BH1/BH2 and globular-cluster BHs rule out k=3','Lei et al. 2024: LIGO-Virgo BH mass spectrum bounds k well below 3','Mistele 2023 (ApJL): k=3 coupling would violate local cosmology / energy constraints for isolated BHs','Lacy et al. 2024 and others: AGN-host selection effects can mimic growth'],
            status='PUBLIC; contested, mostly disfavoured'),)
def verdict:
    return dict(fits=['timing: dark-energy dominance (z<~0.7) follows the cosmic peak of BH growth / jets (z~2) - a loose qualitative match',
                      'DESI late-time evolution hint would allow a source that changes with cosmic time, which a jet-fed component would',
                      'Farrah-type BH-coupled dark energy is a published (contested) version of "black holes make the dark energy"'],
        conflicts=['energy: jets supply ~6e-8..6e-7 of dark-energy density',
                   'sign: repelled / flung particles give POSITIVE pressure, which adds gravity and decelerates; acceleration needs p < -rho/3',
                   'uniformity: dark energy is smooth; jet seeding would cluster around AGN',
                   'dilution: seeded particles dilute as a^-3 or a^-4; dark energy density stays ~constant',
                   'Farrah k=3 disfavoured by Gaia / LIGO / X-ray binary BH masses'],
        open='a hidden field (not particles) with w~-1 that jets switch on or seed would evade the sign and dilution problems; nothing in data requires it, and the energy budget still needs ~2e6x amplification',tier='the-OPEN')
if __name__=='__main__':
    def build: return dict(what=' JETS -> HIDDEN SEEDING -> DARK ENERGY (the-OPEN)',the='jets disperse and seed the hidden particles and push gravity and space itself; expansion continues and accelerates because the hidden particles are repelled / rejected / flung away',
        energy_budget=budget,rejection_as_hidden_pressure=model,observations=observations,fits_and_conflicts=verdict)
    a=build; b=build; a['pass2']='unchanged (re-run identical: %s)'%(json.dumps(a,sort_keys=True)==json.dumps(b,sort_keys=True))
    S.wj(H+'DARK-ENERGY--r2.json',a)  # r1 kept; its budget text said 1e-6..1e-5 (numbers field was right: 6e-8..6e-7); print(a['pass2'],a['energy_budget']['ratio_jets_to_dark_energy'],json.dumps(a['rejection_as_hidden_pressure']['runs']))
