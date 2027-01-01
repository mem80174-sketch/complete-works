"""/: remaining sims + fixes ONLY (no run, no combine, no loop). Item-specific where the words give the structure;
public math; example inputs labelled NOT the; rule checks are NOT physics. E_out <= E_in. Nothing into #386/#385. BT-2/rockets out."""
import math,json,os,re,sys,collections
from pathlib import Path
sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4')
from kernels_t4030u import W,r,g,RHO_W
R_='/workspace/legal/09-new-ideas/full-run-/'; G='/workspace/legal/'
REG_PATH=Path(G+'09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json')
NOTHIS='EXAMPLE input, NOT the'
STAMP='2026-12-02 / remaining sims + fixes (no run; executed first-order; not a loop)'
# ---------- #61 / #64 pocket triggers (: "") ----------
def mm1k(rho,K):
    if abs(rho-1)<1e-9: P=[1/(K+1)]*(K+1)
    else: P=[(1-rho)*rho**n/(1-rho**(K+1)) for n in range(K+1)]
    L=sum(n*p for n,p in enumerate(P)); return P[K],L
def pocket_speeds:
    K=8; out={}
    for s in (0.5,1.0,2.0):
        for rho0 in (0.6,0.9,1.2):
            pb,L=mm1k(rho0/s,K); out[f'speed x{s}, load {rho0}']={'blocked_share':r(pb,4),'mean_in_pocket':r(L)}
    return W(out['speed x0.5, load 0.9']['blocked_share'],out['speed x1.0, load 0.9']['blocked_share'],out['speed x2.0, load 0.9']['blocked_share'],
      'share of arrivals blocked at a pocket (M/M/1/K, K=8 slots, %s) when the pocket runs at 0.5x / 1x / 2x speed at load 0.9 (%s); trigger modes: at capacity, every pass, various speeds all kept'%(NOTHIS,NOTHIS),
      'PARTIAL: item-specific queue model of the trigger modes (); real pocket sizes/speeds are the to give or measure (needs_sim for numbers); faster pockets cost power (E_out <= E_in)',note=json.dumps(out),better='lower')
def pocket_storing:
    K=8; out={}
    for hold in (0.0,0.5,0.9):
        pb,L=mm1k(0.9/(1-hold) if hold<1 else 9,K); out[f'storing share {hold}']={'blocked_share':r(pb,4),'mean_in_pocket':r(L)}
    return W(out['storing share 0.9']['blocked_share'],out['storing share 0.5']['blocked_share'],out['storing share 0.0']['blocked_share'],
      'blocked share when the pocket stores (holds) 90 / 50 / 0%% of its service time (M/M/1/K, K=8, load 0.9, %s); storing mode vs pass-through'%NOTHIS,
      'PARTIAL: storing trades pass-through for holding; it helps only if there is spare capacity; numbers need the pocket size (needs_sim)',note=json.dumps(out),better='lower')
# ---------- #126 volumetric light/pixel/colour store ----------
def store_volumetric:
    out={}
    for lam in (405,532,650):
        for col in (2,8,256):
            per=math.log2(col)/((lam/2e3)**2); out[f'{lam} nm, {col} colours']={'bits_per_um2_per_layer':r(per),'layers_to_match_DRAM_500':math.ceil(500/per)}
    return W(out['650 nm, 2 colours']['layers_to_match_DRAM_500'],out['532 nm, 8 colours']['layers_to_match_DRAM_500'],out['405 nm, 256 colours']['layers_to_match_DRAM_500'],
      'layers needed to match ~500 bits/um2 (DRAM areal pointer from the existing LIB sim) with diffraction-limited pixels (lambda/2) and log2(colours) bits each; lambda and colour count are %s (the words: light, pixels, colours only)'%NOTHIS,
      'PARTIAL: closes the "needs_sim for volumetric" gap on paper: a few to tens of layers are needed; colour separation, crosstalk, read speed need bench (needs_sim)',note=json.dumps(out),better='lower')
# ---------- rule checks (not physics) ----------
def master_rows:
    rows={}
    for l in open(G+'INVENTIONS-MASTER.md',encoding='utf-8'):
        m=re.match(r'^\| *(\d+) *\|',l)
        if m and int(m.group(1)) not in rows: rows[int(m.group(1))]=[c.strip for c in l.strip.strip('|').split('|')]
    return rows
def rc_44:
    T=json.load(open(R_+'step4/TIERS-ALL-ITEMS-.json')); ok=0; bad=[]
    for k,v in T.items:
        C,M,P=set(v.get('C',[])),set(v.get('M',[])),set(v.get('P',[])); s=v.get('score_C_M_P',[0,0,0])
        if C<=M<=P and s[0]<=s[1]<=s[2]: ok+=1
        else: bad.append(k)
    return W(ok,len(T),len(bad),'items whose tiers follow C then M then P (C within M within P, scores C <= M <= P) / items tiered / exceptions',
      'RULE CHECK (not physics): '+('PASS' if not bad else 'PARTIAL: exceptions listed'),note=json.dumps(bad[:20]),better='label')
def rc_88:
    rows=master_rows; five=[n for n,c in rows.items if len(c)>=5 and c[4]]; 
    return W(len(five),len(rows),max(rows),'master rows with 5 cells and a non-empty source cell / rows / highest row number',
      'RULE CHECK (not physics): inventorship preserved = every row keeps the words and a source; '+('PASS' if len(five)==len(rows)==394 else 'PARTIAL'),better='label')
def rc_120:
    REG=json.load(open(REG_PATH)); served=set
    for e in REG['sims']:
        for s in e.get('serves',[]):
            m=re.match(r'(?:INV-?0*|#)(\d+)$',str(s))
            if m: served.add(int(m.group(1)))
    miss=[n for n in range(1,395) if n not in served]
    return W(394-len(miss),394,len(miss),'master rows mapped to at least one registry sim/test / rows / unmapped',
      'RULE CHECK (not physics): standing ingest rule '+('PASS' if not miss else 'FAIL: unmapped '+str(miss[:10])),better='label')
def rc_124:
    REG=json.load(open(REG_PATH)); T=json.load(open(R_+'step4/TIERS-ALL-ITEMS-.json'))
    n122=sum(1 for e in REG['sims'] if any(str(s) in ('INV122','#122','INV123','#123') for s in e.get('serves',[])))
    used=sum(1 for v in T.values if any(x in ('INV122','INV123') for x in v.get('best',[])))
    return W(n122,used,len(T),'registry entries serving #122/#123 / tiered items whose best partners include #122 or #123 / tiered items',
      'RULE CHECK (not physics): apply-all for #122/#123 is applied as knobs across the combine; '+('PASS' if n122>0 else 'FAIL'),better='label')
# ---------- item-structure sims from the words ----------
def iq(V,S): return 36*math.pi*V*V/S**3
def spheroid(a,b):  # prolate, a>b
    e=math.sqrt(1-(b/a)**2); S=2*math.pi*b*b*(1+a/(b*e)*math.asin(e)); V=4/3*math.pi*a*b*b; return iq(V,S)
def s21:
    phi=(1+5**.5)/2
    q={'sphere':1.0,'egg ~ prolate 1.25:1 (NOT the)':r(spheroid(1.25,1)),'golden-ratio prolate 1.618:1 (the "golden ratios")':r(spheroid(phi,1)),'prolate 2:1':r(spheroid(2,1))}
    return W(q['prolate 2:1'],q['golden-ratio prolate 1.618:1 (the "golden ratios")'],q['sphere'],'isoperimetric quotient 36 pi V^2/S^3 (1 = sphere; higher = more volume per skin) for egg / golden-ratio / sphere shell shapes',
      'PASS as a geometry ranking of the named shapes (t "egg shaped and any shell shapes ... golden ratios"); strength per mass needs material (needs_sim)',note=json.dumps(q),better='higher')
def s56:
    q={'cube':r(iq(1,6)),'capsule L=2D':r(iq(math.pi*0.25*1+4/3*math.pi*0.125,math.pi*1*1+math.pi*1)),'sphere':1.0}
    return W(q['cube'],q['capsule L=2D'],q['sphere'],'isoperimetric quotient for the "power cube or whatever shaped" store: cube / capsule / sphere (skin per volume sets heat loss and casing mass)',
      'PASS as geometry; store supplies only what was charged in (E_out <= E_in); cube packs with no gaps, sphere has the least skin: both kept',note=json.dumps(q),better='higher')
def s152:
    q={'cube / box':1.0,'hexagonal prism':1.0,'cylinder (hex packing)':r(math.pi/(2*3**.5)),'sphere (FCC)':r(math.pi/(3*2**.5))}
    return W(q['sphere (FCC)'],q['cylinder (hex packing)'],q['hexagonal prism'],'packing fraction of racks/boxes by shape (public): sphere / cylinder / hexagonal prism (cube also 1.0); : start tests with hexagonal, not locked',
      'PASS as geometry for the optimal-shape rack/box; flow through the gaps (the #151 plumbing) favours some gap: trade-off needs_sim',note=json.dumps(q),better='higher')
def s78:
    out={}
    for nm,d in (('CD 1.6 um',1.6),('DVD 0.74 um',0.74)):
        for lam in (0.405,0.532,0.65):
            x=lam/d; out[f'{nm}, {int(lam*1e3)} nm']=r(math.degrees(math.asin(x)),3) if x<=1 else 'no first order'
    return W(out['CD 1.6 um, 405 nm'],out['CD 1.6 um, 650 nm'],out['DVD 0.74 um, 650 nm'],'first-order diffraction angle (deg), d sin(theta) = lambda, for the named CD/DVD-style gratings (public track pitches) at 405/532/650 nm',
      'PASS as a closed geometry result for the grating named; split efficiency and fluid "bounce-jump" use need bench (needs_sim)',note=json.dumps(out),better='label')
def s81:
    out={}
    for nm,Rf in (('aluminium 0.90 (public)',0.90),('silver 0.95 (public)',0.95),('dielectric 0.999 (public)',0.999)):
        out[nm]={f'{n} coated-face bounces':r(Rf**n,4) for n in (1,3,10,100)}
    return W(out['aluminium 0.90 (public)']['10 coated-face bounces'],out['silver 0.95 (public)']['10 coated-face bounces'],out['dielectric 0.999 (public)']['10 coated-face bounces'],
      'light kept after 10 bounces off coated prism faces (R^n) for public mirror coatings; the "any or all of a prism\'s different surfaces"; bounce count is %s'%NOTHIS,
      'PASS as closed loss math: coating choice dominates long bounce paths; which faces to coat is a run choice (not locked)',note=json.dumps(out),better='higher')
def s97:
    w=s81; w['unit']=w['unit'].replace("the \"any or all of a prism's different surfaces\"",'the "in all the right places, or everywhere"'); return w
def s127:
    out={}
    for c in (0.5,0.9,0.99):
        out[f'catch per wall {c} ({NOTHIS})']={'one wall':r(1-c,6),'the double wall':r((1-c)**2,6)}
    return W(out[f'catch per wall 0.5 ({NOTHIS})']['the double wall'],out[f'catch per wall 0.9 ({NOTHIS})']['the double wall'],out[f'catch per wall 0.99 ({NOTHIS})']['the double wall'],
      'escape probability through the double-wall bubble (2 walls) vs one wall, for catch per wall 0.5/0.9/0.99',
      'PARTIAL: assumes the walls fail independently; an adaptive attacker erodes this (red-team needs_sim); wall count 2 is the',note=json.dumps(out),better='lower')
def s148:
    out={}
    for k in (2,4,8):
        for slow in (5,20):
            t_single=slow; t_split=slow/k**0.5+0.2*math.log2(k)+0.5  # pieces pass clutter faster ~ 1/sqrt(k) of the jam delay, split+rejoin overhead (NOT the)
            out[f'k={k}, jam slowdown x{slow}']=r(t_split/t_single)
    return W(out['k=2, jam slowdown x5'],out['k=4, jam slowdown x5'],out['k=8, jam slowdown x20'],'time with the split-into-smaller-faster-forms-then-rejoin / time staying whole, through a jam (split count k, jam slowdown, piece speed-up and rejoin overhead are %s)'%NOTHIS,
      'PARTIAL: splitting wins only when the jam is bad enough to pay the split/rejoin overhead; real numbers need the path data (needs_sim)',note=json.dumps(out),better='lower')
# ---------- ship / boat gaps ----------
MATS={'mild steel (public; the "common mats", )':(200e9,0.30,250e6,7850),'titanium alloy (public common)':(110e9,0.32,880e6,4430),'aluminium alloy (public common)':(70e9,0.33,275e6,2700)}
def hull_shapes(h=15.0,SF=1.5,kd=0.25):
    p=RHO_W*g*(200+h)*SF; out={}
    for nm,(E,nu,sy,rho) in MATS.items:
        tR_b=math.sqrt(p*math.sqrt(3*(1-nu*nu))/(2*E*kd)); tR_y=p/(2*sy); tR=max(tR_b,tR_y)
        out[nm]={'sphere/capsule end t_over_R':r(tR),'governs':'buckling' if tR_b>=tR_y else 'yield','shell_mass_over_displaced':r(3*rho/RHO_W*tR)}
    ks=list(out)
    return W(out[ks[0]]['shell_mass_over_displaced'],out[ks[2]]['shell_mass_over_displaced'],out[ks[1]]['shell_mass_over_displaced'],
      'spherical / capsule-end shell under the 200 m top + example 15 m hull (%s), safety factor 1.5, public knockdown 0.25: shell mass / displaced mass for steel / aluminium / titanium (the "common mats plus all mine options")'%NOTHIS,
      'PARTIAL: sphere/capsule (the candidate shapes) carry the pressure at much less shell mass than a long unstiffened cylinder; the mats have no property data here (needs_sim); stacked egg/pinecone () geometry not invented (needs_sim)',note=json.dumps(out),better='lower')
def wave_making_200m:
    out={}
    for v in (3,6,10,15):
        k=g/v**2; out[f'v={v} m/s ({NOTHIS})']={'exp(-2 k h) at the 200 m top':float('%.3g'%math.exp(-2*k*200)),'at 20 m (for contrast)':float('%.3g'%math.exp(-2*k*20))}
    a=out[f'v=15 m/s ({NOTHIS})']['exp(-2 k h) at the 200 m top']; b=out[f'v=3 m/s ({NOTHIS})']['exp(-2 k h) at the 200 m top']
    return W(a,out[f'v=6 m/s ({NOTHIS})']['exp(-2 k h) at the 200 m top'],b,'wave-making decay factor exp(-2 g h / v^2) for a body at the 200 m (top) vs 20 m, speeds 3-15 m/s (%s)'%NOTHIS,
      'PASS as closed first-order: at the 200 m the submerged mode makes essentially no surface waves, so powering there is friction + form drag; surface mode wave-making still needs the size/speed (needs_sim)',note=json.dumps(out),better='lower')
def kg_ceiling:
    sys.path.insert(0,R_+'step4'); import sims_t4047u as S7
    out={f'n={n},{o}':S7.float_poly(n,o)['KM_over_R'] for o in ('vertex_down','edge_down') for n in range(3,10)}
    return W(min(out.values),sorted(out.values)[len(out)//2],max(out.values),'passive-upright ceiling: KG must stay below KM; KM/R for the walnut n-gon sections (n=3-9, both orientations) at half-area waterline',
      'PARTIAL: gives the KG limit for passive stability without inventing KG; the gyro (#390, "stays upright at all times") can add active righting above that limit at a power cost (E_out <= E_in); the KG and Cd still needs_sim',note=json.dumps(out),better='label')
DEFS=[('sim_q61_pocket_speeds_',pocket_speeds,'item_specific_first_order',['#61','INV061','']),
 ('sim_q64_pocket_storing_',pocket_storing,'item_specific_first_order',['#64','INV064','']),
 ('sim_q126_store_volumetric_',store_volumetric,'item_specific_first_order',['#126','INV126']),
 ('sim_q44_rulecheck_cmp_tiers_',rc_44,'rule_check',['#44','INV044','','']),
 ('sim_q88_rulecheck_inventorship_',rc_88,'rule_check',['#88','INV088']),
 ('sim_q120_rulecheck_ingest_',rc_120,'rule_check',['#120','INV120','']),
 ('sim_q124_rulecheck_applyall_',rc_124,'rule_check',['#124','INV124','#122','#123']),
 ('sim_q21_shapes_golden_',s21,'item_specific_first_order',['#21','INV021']),
 ('sim_q56_powercube_shape_',s56,'item_specific_first_order',['#56','INV056','']),
 ('sim_q152_rack_box_packing_',s152,'item_specific_first_order',['#152','INV152','']),
 ('sim_q78_grating_cd_dvd_',s78,'item_specific_first_order',['#78','INV078','']),
 ('sim_q81_prism_coating_bounces_',s81,'item_specific_first_order',['#81','INV081','']),
 ('sim_q97_coating_everywhere_',s97,'item_specific_first_order',['#97','INV097','']),
 ('sim_q127_double_wall_bubble_',s127,'item_specific_first_order',['#127','INV127']),
 ('sim_q148_split_rejoin_',s148,'item_specific_first_order',['#148','INV148']),
 ('sim_q392_hull_sphere_capsule_',hull_shapes,'item_specific_first_order',['#392','#394','','','']),
 ('sim_q394_wave_making_at_200m_',wave_making_200m,'closed_first_order',['#394','#392','']),
 ('sim_q392_kg_ceiling_walnut_',kg_ceiling,'item_specific_first_order',['#392','#394','#390',''])]
def main:
    REG=json.loads(REG_PATH.read_text); res={}
    ids={d[0] for d in DEFS}; REG['sims']=[e for e in REG['sims'] if e['id'] not in ids]
    for sid,fn,clo,serves in DEFS:
        w=fn; res[sid]={**w,'id':sid,'closure':clo,'serves':serves,'executed':True}
        REG['sims'].append({'id':sid,'function':w['unit'][:300],'serves':serves,'added':STAMP,'needs_sim':'needs_sim' in (w['verdict']+w.get('note','')).lower or clo!='closed_first_order','kind':'sim',
          'cases':{'worst':w['worst'],'middle':w['mid'],'best':w['best']},'executed':True,'executed_in':'/ remaining-sims pass (not a run)',
          'loop_status':'executed (on-paper first-order; '+clo+'; example inputs NOT the where marked; not a loop)','loop_verdict':w['verdict'][:300],'unit':w['unit'],'closure':clo})
        print(sid,clo,'|',w['worst'],'/',w['mid'],'/',w['best'],'|',w['verdict'][:70])
    REG_PATH.write_text(json.dumps(REG,indent=1)); os.chmod(REG_PATH,0o600)
    et=sum(1 for e in REG['sims'] if e.get('executed') is True)
    out={'stamp':STAMP,'run_started':False,'combine_started':False,'loops_started':False,'registry_n':len(REG['sims']),'registry_executed_true':et,'sims':res}
    p=Path(R_+'REMAINING-SIMS-.json'); p.write_text(json.dumps(out,indent=1,default=str)); os.chmod(p,0o600)
    print('registry',len(REG['sims']),'executed_true',et)
if __name__=='__main__': main
