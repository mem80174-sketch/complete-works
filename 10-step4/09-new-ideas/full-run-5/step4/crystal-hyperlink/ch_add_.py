""" Crystal hyperlink addendum: (1) engineered internal geometry (metamaterial principle, PUBLIC) for body, gel layer, edge couplers, and the crystal monitor,
scored against plain material with PUBLIC physics; (2) PUBLIC 9x-reticle package comparison done on like-for-like measures; (3) corrected x_L=0.75 sides/under crossover re-run.
Writes CRYSTAL-HYPERLINK-ADD-.json (O_EXCL, 600); pass 2 = fresh re-run, P compared."""
import math, json, os, sys, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ch_model_t4460u as M
from ch_inputs_t4460u import BODY, VERS
C_L={'silicon':8433.0,'copper':4760.0,'aluminium':6420.0,'diamond':17500.0}   # PUBLIC longitudinal sound speed m/s (approx.)
RETICLE=26*33
def meta:
    out={}
    # (a) phononic / acoustic: Bragg gap needs period a = c/(2f); compare with the crystal width (the hex 81.6 mm for 5,773 mm2)
    w=M.hexw(5773); rows=[]
    for f in [10*2**e for e in range(0,21)]:   # 10 Hz doubled up to ~10.5 MHz
        a=C_L['silicon']/(2*f); rows.append(dict(f_Hz=f,bragg_period_mm_in_silicon=M.R4(a*1e3),fits_in_crystal=(a*1e3*3<=w)))
    fmin=[r['f_Hz'] for r in rows if r['fits_in_crystal']][0]
    out['phononic_body']=dict(rows=rows,lowest_walked_frequency_with_3_periods_inside_crystal_Hz=fmin,
        verdict='a Bragg phononic lattice in the body only acts above ~%d Hz (3 periods inside an 81.6 mm crystal, silicon sound speed PUBLIC); fan / pump vibration bands (the-OPEN / PUBLIC-unknown spectrum) below that are untouched -> ties plain body there; locally resonant pockets (the filed PPA-17 vibration pocket arrays) can act below the Bragg limit in a narrow band set by pocket mass and stiffness (the-OPEN)'%fmin)
    # (b) thermal lattice body: effective conductivity of a stretch-dominated lattice k_eff ~ k_s * phi / 3 (PUBLIC Gibson-Ashby), phi walked 1 -> 0.05
    th=[]
    for phi in [1.0,0.8,0.6,0.4,0.3,0.2,0.1,0.05]:
        th.append(dict(solid_fraction=phi,k_eff_over_solid=M.R4(1.0 if phi==1 else phi/3)))
    out['thermal_lattice_body']=dict(rows=th,P_conduction='solid (phi = 1, plain) at every phi < 1',verdict='hurts conduction (k_eff <= phi/3 of solid) unless coolant flows through the lattice; convective gain vs the slot tunnels (the model: slot tunnel ranks first on heat per pumping power) not quantified here -> plain solid with the tunnels kept ahead, lattice kept visible ranked lower; thermal metamaterial SKINS that steer heat are in the filed PPA-17')
    # (c) photonic / optical: photonic-crystal period ~ lambda/(2 n) for a Bragg stop band; faces vs plain Fresnel
    n_si=3.48; n_g=1.45
    out['photonic_faces']=dict(period_nm_silicon_1550=M.R4(1550/(2*n_si)),period_nm_glass_1550=M.R4(1550/(2*n_g)),plain_glass_air_reflect=M.R4(((n_g-1)/(n_g+1))**2),plain_si_air_reflect=M.R4(((n_si-1)/(n_si+1))**2),
        verdict='helps confinement: a Bragg / photonic-crystal face reflects strongly inside its stop band (sub-micron period, PUBLIC silicon-photonics scale) where a plain glass face reflects ~3.4 % at normal incidence and leaks above the critical angle; the reflected share outside the band and its loss are PUBLIC-unknown here; opposite direction to the gel-on-face option (gel lets more light out). Pairs with the light-trap rooms (PN-9A) and PIN catch.')
    # (d) gel layer with engineered structure; (e) edge couplers as compliant / auxetic lattices
    out['gel_layer_structured']=dict(verdict='ties plain gel on heat (same k at equal fill) and on burst capacity (same cp x volume); structure can set acoustic damping bands (local resonance) - size the-OPEN; no change to electrical leakage (set by the medium)')
    out['edge_coupler_lattice']=dict(verdict='a compliant lattice coupler sets its stiffness by geometry: for the tiny-motion mode it gives a defined stiffness without sliding wear, but bridge fatigue still follows the same strain law (N_f ~ strain^-1/c, PUBLIC c 0.5-0.7) -> ties plain flexible couplers on fatigue, ranks above sliding / play couplers on wear; fixed mode unchanged')
    out['crystal_monitor']=dict(verdict='metasurface / structural colour splitters are the PUBLIC metamaterial route to the same 3x filter-stage bound as the prism split -> tie with the prism option on light use; the filed PPA-17 already names a metasurface replacing a dispersive element (core light path, not a screen)')
    out['his_words_tie']='the shape rule (""), the hex and hollow-core shapes (PN-9A 6.2) and the Rubik\'s-cube light-trap rooms (PN-9A, hex-prism room lattice 5.38 vs 6.0 hops) are geometry-set behaviour of the same kind'
    out['filed_already']=[dict(app='64/206,028 (PPA-17, filed 11/24/2026)',where='section 10.18 [0105], FIG. 49, claim 115',text='graded spreader (AlN with copper pillars, boron arsenide skin), phase-change fill in metal foam, graded foam walls, metasurface replacing the dispersive element, thermal metamaterial skins that steer or radiate heat, acoustic or vibration pocket arrays acting as resonators, frequency-selective skins'),
        dict(app='64/210,233 (PN-9A, filed 12/01/2026)',where='6.2 body shapes; 6.14 rooms (hex-prism room lattice, doors and hops)',text='hex / hex-capsule / hollow core body shapes; lattice of hex-prism light-trap rooms'),
        dict(app='64/209,179 (PPA-19, filed 11/30/2026)',where='[0052]',text='hexagonal plan lets units pack edge-to-edge in a honeycomb')]
    return out
def package_compare:
    PUB=dict(intel_9x_outline_mm=(120,120),intel_label_reticles=9,industry_outline_mm=(80,80),industry_label_reticles=(4,5),tsmc_cowos_production_reticles=5.5,tsmc_9x='in development (TrendForce via Chosun 2026-12-04)',reticle_mm2=RETICLE,panel_mm=(510,515))
    the=dict(PPA20A_T3_outline_mm=(120,150),PPA20A_T4_outline_mm=(150,180),PPA20A_panel28_mm=(300,400),PN9A_95ret_silicon_mm2=8151,PN9A_14ret_silicon_mm2=12012)
    o=lambda t:t[0]*t[1]
    rows=dict(
      outline_vs_outline={'Intel 9x package':o(PUB['intel_9x_outline_mm']),'industry 4-5x package':o(PUB['industry_outline_mm']),'the PPA-20A T3 outline (example)':o(the['PPA20A_T3_outline_mm']),'the PPA-20A T4 outline (example)':o(the['PPA20A_T4_outline_mm']),'the PPA-20A panel 28 sheet (example)':o(the['PPA20A_panel28_mm'])},
      reticle_label_vs_reticle_label={'Intel (label)':PUB['intel_label_reticles'],'industry (label)':'4-5','TSMC CoWoS in production':PUB['tsmc_cowos_production_reticles'],'the PN-9A crystal':'9.5 and 14 (silicon area 8,151 and 12,012 mm2 = 858 mm2 x 9.5 / x 14)'},
      ratios_outline={'the T3 / Intel 9x':M.R4(o(the['PPA20A_T3_outline_mm'])/o(PUB['intel_9x_outline_mm'])),'the T4 / Intel 9x':M.R4(o(the['PPA20A_T4_outline_mm'])/o(PUB['intel_9x_outline_mm'])),'Intel 9x / industry 80x80':M.R4(o(PUB['intel_9x_outline_mm'])/o(PUB['industry_outline_mm']))},
      ratios_reticle={'the 9.5-reticle crystal / Intel 9x label':M.R4(9.5/9),'the 14-reticle crystal / Intel 9x label':M.R4(14/9)},
      do_not_mix='Intel 120 x 120 mm = 14,400 mm2 package OUTLINE (16.8 reticle areas of outline) called "9x reticle" by Intel (silicon / interposer-class measure); the 8,151 and 12,012 mm2 are SILICON areas; the T3/T4/panel are OUTLINES. Outline is compared only with outline, reticle label only with reticle label.',
      post_vs_press='post says "volume production"; press (Chosun, MoneyToday, Neoteo) says initial production begun, full ramp 2027; no Intel press release seen (INTELWIRE notes none).')
    return dict(PUBLIC=PUB,his_filed=the,compare=rows)
def crossover_fix:
    out=[]
    for xL,hstar in ((0.75,1/(2*(1-0.75))),(0.25,1/(2*0.25))):
        for hw in (hstar*(1-1e-6),hstar,hstar*(1+1e-6)):
            rows=[M.join_metrics(o,p,b,xL,hw,'4P single crystal package (improved P)') for o in M.ORI for p in M.PLC for b in M.BRG]
            out.append(dict(x_L=xL,h_over_w=hw,P_link=M.P_of({r['name']:{'x':r['logic_link_mm']} for r in rows},'x',-1)))
    return dict(note='exact sides-vs-vertical crossover is h/w = 1/(2 x_L) for cap-to-cap (x_L < 0.5) and h/w = 1/(2(1 - x_L)) for base-to-base (x_L > 0.5); the main file re-ran x_L = 0.75 at 1/(2 x_L) by mistake (no crossover there, P unchanged); corrected re-run here',rows=out)
def run: return dict(metamaterial=meta,package_compare=package_compare,crossover_fix=crossover_fix)
if __name__=='__main__':
    R1=run; importlib.reload(M); R2=run
    R1['pass2']='unchanged' if json.dumps(R1,sort_keys=True,default=str)==json.dumps(R2,sort_keys=True,default=str) else 'moved'
    s=json.dumps(R1,indent=1,default=str); fd=os.open('CRYSTAL-HYPERLINK-ADD-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,s.encode); os.close(fd)
    print(R1['pass2'], R1['metamaterial']['phononic_body']['lowest_walked_frequency_with_3_periods_inside_crystal_Hz']); print(json.dumps(R1['package_compare']['compare']['ratios_outline'])); print(json.dumps(R1['crossover_fix']['rows'])[:900])
