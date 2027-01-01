""" SCALE-MIRROR branch (the-OPEN),  (): 'As above, so below' - solar system mirrors the atom. Known physics + PUBLIC history only.
Writes MIRROR-.json (new, 600)."""
import json,math,os,sys
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_sweep7_t4460u as S
g=S.g
G=6.674e-11;k=8.988e9;e=1.602e-19;me=9.109e-31;mp=1.673e-27;a0=5.29e-11;c=2.998e8
def shared:
    ratio=k*e*e/(G*me*mp)
    Tn=lambda n:2*math.pi*(n**2*a0)/(2.188e6/n)
    bohr=[dict(n=n,r_m=g(n*n*a0),T_s=g(Tn(n)),T2_over_r3=g(Tn(n)**2/(n*n*a0)**3)) for n in (1,2,10,100)]
    tau=a0**3/(4*(k*e*e/(me*c*c))**2*c)
    return dict(inverse_square='gravity F=GMm/r2 and Coulomb F=ke2/r2: same 1/r2 form, so closed ellipses and T2 proportional to a3 in both (Kepler 3rd law holds for Bohr orbits: column constant)',
        bohr_kepler=bohr,coulomb_over_gravity_e_p=g(ratio),
        history=dict(rutherford_1911='nuclear atom from alpha scattering; planetary picture',classical_collapse_s=g(tau),why_replaced=['an orbiting charge radiates: classical atom collapses in ~1.6e-11 s (planets barely radiate: Earth GW inspiral time ~1e30+ yr)',
            'Bohr 1913 fixed it by fiat (quantized angular momentum), got H lines right','Bohr-Sommerfeld failed for helium, anomalous Zeeman, and got ground-state angular momentum wrong (Bohr L=hbar, real L=0)',
            'QM 1925-26: no trajectories; orbitals are standing waves; ground state stationary with zero-point motion'],
            sommerfeld_note='Sommerfeld\'s relativistic precessing ellipses (the Mercury-perihelion analog) gave the H fine-structure formula exactly - a real, partly lucky, win for the mirror'),status='PUBLIC')
def bridges:
    n=100
    return dict(rydberg=dict(n=n,size_um=g(n*n*a0*1e6),period_s=g(1.52e-16*n**3),notes='Rydberg atoms near the classical limit: Kepler wavepackets that orbit and spread/revive; circular and elliptic Rydberg states (Gallagher, Rydberg Atoms 1994; Stroud; Kleppner). Correspondence principle: the mirror becomes literal at high n.',status='PUBLIC'),
        walking_droplets=dict(what='bouncing oil droplets guided by their own wave field (Couder & Fort PRL 2006; Bush Annu. Rev. Fluid Mech. 2015)',shows=['quantized orbits in rotating frames / harmonic wells','tunneling-like crossing','Friedel-like statistics in corrals'],
            limits=['single-slit/double-slit claims not reproduced (Andersen et al. PRE 2015; Pucci et al. JFM 2018)','no entanglement / Bell violation; the bath is a real, local medium'],status='PUBLIC',
            tie='closest physical picture to the "flow drives the particles" idea: a medium (the mist/flux) steering particles - but the droplet bath is driven by a 40-80 Hz shaker with strong coupling, unlike neutrinos'))
def mapping:
    rho_sun=1.5e5; rho_nuc=2.3e17
    return [dict(solar='Sun flux (light + neutrinos)',atom='nucleus as a source: stable nuclei emit nothing; the static Coulomb field is the binding, not a flux. Unstable nuclei emit (decay): the "mini sun" fits radioactive nuclei only',
                 up_to_down='a "nuclear flux" driving electrons: absent in stable atoms (clocks bound eps < 1.5e-16, TWO-LEVEL r2)',down_to_up='atom binding is static field, so solar flux should not be what holds planets: true, gravity holds them, flux push is 1e-14 class (PATHWAY)'),
            dict(solar='orbital windows (solstice, perihelion, resonances)',atom='discrete transition lines and selection rules; resonant driving at exact frequencies',
                 up_to_down='timing windows -> atom only responds at its line frequencies (sharp windows: 1e-15 relative for 1S-2S)',down_to_up='atoms suggest discrete allowed orbits; solar orbits are not quantized (Titius-Bode / Nottale claims not supported), but mean-motion resonances (Kirkwood gaps, Laplace 1:2:4) are real "windows"'),
            dict(solar='dense core (Sun 1.5e5 kg/m3)',atom='nucleus (2.3e17 kg/m3)',density_ratio=g(rho_nuc/rho_sun),size_ratio_sun_to_1AU=g(6.96e8/1.496e11),size_ratio_nucleus_to_atom=g(0.84e-15/a0),
                 up_to_down='dense center holds 99.9%+ of mass in both (Sun 99.86%, nucleus 99.95%)',down_to_up='nucleus is 300x more compact relative to its system than the Sun: scale factors differ, so the mirror is not a uniform zoom'),
            dict(solar='night-side flux (neutrinos up through Earth)',atom='flux through the atom shadowed by the nucleus',up_to_down='nuclear shadow fraction ~ sigma/area ~ 1e-43 / 1e-16 cm2 = 1e-27: no atomic "night side"',down_to_up='Earth night-side neutrino shadow 7e-10: also essentially none (TWO-LEVEL)'),
            dict(solar='lunar tides',atom='hyperfine / quadrupole / polarizability shifts (neighbor fields deform the electron cloud: Stark, van der Waals)',up_to_down='tidal analog is real: external field gradients shift atomic levels (measured in clocks: blackbody Stark, lattice light shifts)',down_to_up='atomic level shifts by neighbors ~ tide-like gravimeter signals (1e-7 g lunar): both are known, calculable, removable backgrounds')]
def limits:
    return ['Strengths differ: Coulomb/gravity = 2.3e39 for e-p',
            'Atoms are quantum: no trajectories, stationary ground state, discrete energies; planets are classical (action ~1e74 hbar for Earth orbit)',
            'Like charges repel; gravity only attracts: no electron-electron analog among planets (planet-planet pulls are attractive)',
            'Electrons are identical (Pauli exclusion, shells); planets are not',
            'Scale factors differ per quantity (density 1.5e12, relative size 300x): not one zoom',
            'Rydberg atoms and walking droplets show where the mirror is literally useful: high quantum numbers and medium-guided particles',
            'As a design heuristic it suggests real tests (resonant windows, shielding, tides); as a law it is not supported beyond the shared 1/r2 and correspondence limit']
if __name__=='__main__':
    def build: return dict(what=' SCALE-MIRROR branch (the-OPEN)',the='"As above, so below" - solar system mirrors the atom; a huge clue',shared_structure=shared,bridges=bridges,mapping_both_ways=mapping,honest_limits=limits,tier='the-OPEN',
        verdict='shared: 1/r2, ellipses, Kepler 3rd law, dense center, resonant windows, tide-like external shifts. Not shared: quantization vs classical, radiation stability, force strength, repulsion, identical particles. Useful clue for where to look (resonance windows, Rydberg / correspondence regime), not proof of one mechanism.')
    a=build; b=build; a['pass2']='unchanged (re-run identical: %s)'%(json.dumps(a,sort_keys=True)==json.dumps(b,sort_keys=True))
    S.wj(H+'MIRROR-.json',a); sh=a['shared_structure']; print(a['pass2'],sh['coulomb_over_gravity_e_p'],sh['history']['classical_collapse_s'],[r['T2_over_r3'] for r in sh['bohr_kepler']],a['mapping_both_ways'][2]['density_ratio'])
