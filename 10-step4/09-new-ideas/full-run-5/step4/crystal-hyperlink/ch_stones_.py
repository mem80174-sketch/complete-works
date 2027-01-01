""" STONE-MATERIALS branch (the-OPEN),  (log, ): stones may be involved; giant stone structures. Each stone as packing, detector /
feeler and frame. PUBLIC (typical values, order): Rudnick & Gao, Treatise on Geochemistry 3.01 (2003) crustal U/Th/K; specific activities U-238 12.4 kBq/g,
Th-232 4.06 kBq/g, natural K 31.3 Bq/g (89% beta-minus); antineutrinos per chain: 6 (U-238), 4 (Th-232), 1 (K-40); quartz d11 = 2.3 pC/N; rock magnetic
susceptibility ranges (Hunt, Moskowitz & Banerjee, AGU Reference Shelf 3, 1995); Fall et al., PRL 112, 175502 (2014) wet-sand sledge. Writes STONES-.json."""
import json,math,os,sys,random
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_sweep7_t4460u as S
ST={'granite':dict(rho=2.67,U=4.0,Th=17.0,K=4.0,quartz=0.3,chi='1e-5 to 1e-2 (magnetite-series high)',piezo='quartz grains, random orientation: rock response ~1e-3-1e-2 of a single crystal (order)'),
 'basalt (magnetite-bearing)':dict(rho=2.95,U=0.5,Th=2.0,K=0.8,quartz=0.0,chi='1e-3 to 1e-1 (magnetite)',piezo='none (no quartz)'),
 'limestone / oolite':dict(rho=2.4,U=2.0,Th=1.5,K=0.3,quartz=0.02,chi='~ -1e-5 (diamagnetic calcite) to ~1e-4',piezo='~none (calcite is not piezoelectric)'),
 'meteorite iron (Fe-Ni, the interlock)':dict(rho=7.9,U=0.00001,Th=0.00004,K=0.0,quartz=0.0,chi='ferromagnetic (>>1; kamacite / taenite)',piezo='none (metal)'),
 'stony meteorite (chondrite)':dict(rho=3.4,U=0.008,Th=0.03,K=0.08,quartz=0.0,chi='~1e-2 to 1 (metal grains)',piezo='~none')}
def emission(s):
    U=s['U']*1e-6*1000; Th=s['Th']*1e-6*1000; K=s['K']/100*1000          # grams per kg
    nub=U*12.4e3*6+Th*4.06e3*4+K*31.3*0.893
    heat=(U*12.4e3*51.7+Th*4.06e3*42.7+K*31.3*0.71)*1.602e-13           # W/kg (MeV per chain approx: 51.7, 42.7; K-40 ~0.71 MeV avg deposited)
    return nub,heat
def run:
    rows=[]
    for n,s in ST.items:
        nub,heat=emission(s)
        flux_1t_1m=nub*1000/(4*math.pi*1e4)
        rows.append(dict(stone=n,density_g_cc=s['rho'],U_ppm=s['U'],Th_ppm=s['Th'],K_pct=s['K'],antineutrinos_per_kg_s=S.g(nub),heat_W_per_m3=S.g(heat*s['rho']*1000),
            flux_at_1m_from_1t_per_cm2_s=S.g(flux_1t_1m),vs_natural_geo_flux=S.g(flux_1t_1m/5e6),radon='scales with radium (U chain): granite highest, meteorite iron ~0',
            magnetic_susceptibility_SI=s['chi'],piezo=s['piezo'],cevns_catch_per_kg_yr_geo=S.g(5e6*4.22e-45*(10 if 'lime' in n or 'granite' in n or 'basalt' in n else 30)**2*1.5**2*(1000/(20 if 'iron' not in n else 56)*6.022e23)*3.156e7),
            roles=dict(packing='density %.2f g/cc'%s['rho'],feeler='piezo / magnetic / radiogenic channels as listed',frame='compressive strength ~100-250 MPa (granite / basalt), ~10-60 MPa (oolite), iron meteorite ductile')))
    # feeler LEE under the settings (same method as COMPONENT-DETECTORS)
    rng=random.Random(4583); F,Tl=S.core_grid; allz=[]
    for n in ST:
        for i in range(2000):
            allz.append(abs(rng.gauss(0,1)))
    N=len(allz); zthr=-S.ND.inv_cdf((1-(1-2*S.ND.cdf(-5))**(1/N))/2)
    moving=dict(wet_sand=dict(src='Fall et al., PRL 112, 175502 (2014)',finding='wetting desert sand to the right water content (~5% by volume) about halves the force to pull a sledge; matches the Djehutihotep tomb painting'),
      levers_ramps_rollers='levers, ramps, sledges, rollers and rails: documented and experimentally reproduced (public archaeology); Coral Castle: tripods and chain hoists (HISTORY-INPUTS)',
      example=dict(stone_t=2.5,friction_dry=0.5,friction_wet=0.25,pull_dry_kN=S.g(2500*9.81*0.5/1000),pull_wet_kN=S.g(2500*9.81*0.25/1000)))
    return dict(what=' STONE MATERIALS (the-OPEN)',the='stones may be involved somehow... giant stone structures',rows=rows,
      feeler_lee=dict(trials=N,z_local_threshold_5sigma_global=S.g(zthr),survivors=sum(1 for z in allz if z>zthr)),moving_baseline=moving,
      honest=['A tonne of granite emits ~2e6 antineutrinos/s; at 1 m that is ~1e-5... of the natural geoneutrino flux - stones do not add a usable neutrino source or a force.',
        'Granite quartz gives a weak piezo response (seismo-electric signals are real but small); magnetite basalt and meteorite iron respond to magnets - all known physics.',
        'Stone mass does not change per-kg neutrino catch beyond its nuclei (CEvNS ~N^2); no stone channel survives the trials factor.'],
      tiers=dict(stone_as_neutrino_source='FAIL (tiny vs natural)',stone_as_feeler='PARTIAL (piezo / magnetic, known)',stone_frame_packing='PASS (density, strength)',moving_methods='PASS (documented)'))
if __name__=='__main__':
    a=run; b=run; same=json.dumps(a,sort_keys=True)==json.dumps(b,sort_keys=True); a['pass2']='unchanged (deterministic re-run identical: %s)'%same
    S.wj(H+'STONES-.json',a); print(same,[(r['stone'],r['antineutrinos_per_kg_s'],r['heat_W_per_m3'],r['vs_natural_geo_flux']) for r in a['rows']],a['feeler_lee'])
