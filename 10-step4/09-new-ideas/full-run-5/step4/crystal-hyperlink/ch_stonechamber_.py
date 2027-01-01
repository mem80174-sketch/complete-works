""" STONE-CHAMBER (the-OPEN),  (): the stack inside a giant-stone enclosure, as a dark chamber and a flow-through path.
PUBLIC: UNSCEAR 2000 dose coefficients (0.462 U, 0.604 Th, 0.0417 K nGy/h per Bq/kg, half-space); CJPL marble in-situ U 3.69, Th 0.52, K 4.28 Bq/kg
(Dai, CJPL talk 2026); shallow cosmic-muon depth-intensity (PDG review, approx); hadronic attenuation ~160 g/cm2. Writes STONE-CHAMBER-.json."""
import json,math,os,sys
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_sweep7_t4460u as S
ACT={'granite (bait)':dict(rho=2.67,U=49.6,Th=69.0,K=1252.),'limestone / oolite':dict(rho=2.4,U=24.8,Th=6.1,K=94.),
 'CJPL marble (quiet shield)':dict(rho=2.8,U=3.69,Th=0.52,K=4.28),'basalt':dict(rho=2.95,U=6.2,Th=8.1,K=250.)}
MU=[(0,1.0),(1,0.9),(10,0.4),(30,0.12),(100,0.02)]
def mu_rel(x):
    for (a,fa),(b,fb) in zip(MU,MU[1:]):
        if x<=b: return math.exp(math.log(fa)+(math.log(fb)-math.log(fa))*(x-a)/(b-a))
    return 0.02*math.exp(-(x-100)/300)
def run:
    rows=[]
    for n,a in ACT.items:
        dose=2*(0.462*a['U']+0.604*a['Th']+0.0417*a['K'])
        q=(a['U']*6+a['Th']*4+a['K']*0.893)*a['rho']*1000
        for t in [0.5,1,2,5,10]:
            mwe=t*a['rho']; fl=q*t/1e4
            rows.append(dict(stone=n,wall_m=t,mwe=S.g(mwe),muon_rel_surface=S.g(mu_rel(mwe)),hadrons_rel=S.g(math.exp(-mwe*100/160)),gamma_dose_inside_nGy_h=S.g(dose),antineutrino_flux_centre_cm2_s=S.g(fl),vs_natural_geo=S.g(fl/5e6)))
    g=[r for r in rows if r['stone'].startswith('granite') and r['wall_m']==2][0]; m=[r for r in rows if r['stone'].startswith('CJPL') and r['wall_m']==2][0]
    x=g['gamma_dose_inside_nGy_h']/m['gamma_dose_inside_nGy_h']
    return dict(what=' STONE CHAMBER (the-OPEN)',the='the whole stack inside a giant-stone enclosure: dark chamber and flow-through path',rows=rows,
      signal_to_background=dict(bait_signal_gain=S.g(g['vs_natural_geo']),gamma_background_x_vs_marble=S.g(x),verdict='granite bait adds ~1e-4 to the geo flux but ~%dx more gamma background than quiet marble: S/B worse; quiet walls + inner copper / lead / water win'%round(x)),
      darkness='a few cm of stone blocks outside light; thermal IR from 295 K walls remains (cooling still needed)',flow_through='neutrinos pass stone and stack either way; stone adds target mass and its own radiogenic background; muon secondaries need inner shielding',
      radon='walls exhale radon in proportion to radium (U): seal / ventilate (CJPL ~15 Bq/m3 with positive pressure and Rn-proof layer)',
      tiers=dict(dark_chamber='PASS (light) / PARTIAL (thermal)',cosmic_shield='PARTIAL (10 m stone ~0.15 of surface muons)',granite_bait='FAIL (S/B)',quiet_stone_shield='PASS'))
if __name__=='__main__':
    a=run; b=run; same=json.dumps(a,sort_keys=True)==json.dumps(b,sort_keys=True); a['pass2']='unchanged (deterministic re-run identical: %s)'%same
    S.wj(H+'STONE-CHAMBER-.json',a); print(same,a['signal_to_background'])
