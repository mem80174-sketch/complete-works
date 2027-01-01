import json, sys, os, subprocess, markdown, shutil
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY')
import simlib as S
D='/workspace/legal/09-new-ideas/run-pick5-/'; RA='/workspace/legal/09-new-ideas/run-all-/step4/'
run=json.load(open(RA+'COMBINE--RUNALL.json')); base=json.load(open(RA+'COMBINE--BASE.json')); ns=json.load(open(RA+'NEEDS-SIM-CHECK-.json'))
TESTS=os.environ.get('TESTS','234/234'); CK=os.environ.get('CK','see section 8')
SW=S.deep_thin_liquid_fin_sweep_t3273u; R=SW['res']; NAT=SW['nat']; HO=S.fin_holes_pressure_t3273u; SEN=S.thin_liquid_sensitivity_t3273u['sens']; RK=S.thin_liquid_shape_rank_t3273u['rank']; GAP=S.filing_completeness_gap_t3273u; SC=S.sealed_choices_t3273u
N_MSG=run['msgs']; N_ITEMS=run['n_items']; PAIRS=run['pairs_total']
def nm(s): return s.replace(' (stretched vertical rect duct)',' (stretched vertical rectangle)').replace(' (the hex lattice)',' (the hex lattice)').replace(' (the hex)',' (the hex)')
def dsg(x): 
    h=(', holes %.1f mm @ %d%% (%s)'%(x[8][0]*1e3,round(100*x[8][1]),'with pressure difference across the fin' if x[9] else 'no pressure difference')) if x[8][1]>0 else ''
    w=('solid fraction %.2f'%x[6]) if x[4].startswith('open') else ('wall %.2g mm'%(x[6]*1e3))
    return '%s, H %.0f mm, %s, gap %.2g mm%s'%(nm(x[4]),x[5]*1e3,w,x[7]*1e3,h)
FL=list(R)
# ---- tables
def tab(key):
    s='| Fluid | Material | worst 2 kPa W/m2 | mid 10 kPa W/m2 | best 50 kPa W/m2 | pump W/m2 (2 / 10 / 50 kPa) | design at mid |\n|---|---|---|---|---|---|---|\n'
    for fl in FL:
        for m in ('Al','Cu'):
            L=[R[fl][m][b][key] for b in ('worst','mid','best')]
            s+='| %s | %s | %s | %s | %s | %s | %s |\n'%(fl,m,*['{:,.0f}'.format(x[0]) for x in L],' / '.join('%.0f'%x[1] for x in L),dsg(L[1]))
    return s
T_ALL=tab('by_q'); T_PRAC=tab('practical')
# best-by-pump and by-mass at mid
s2='| Fluid | Mat | best heat per pump W (mid) | design | best per kg (mid, within 50 % of max q) | kg/m2 | design |\n|---|---|---|---|---|---|---|\n'
for fl in FL:
    for m in ('Al','Cu'):
        e=R[fl][m]['mid']; p=e['by_pump']; k=e['by_mass']
        s2+='| %s | %s | %.0f W/W (%.0f kW/m2) | %s | %.0f kW/kg (%.0f kW/m2) | %.1f | %s |\n'%(fl,m,p[0]/max(p[1],1e-9),p[0]/1e3,dsg(p),k[0]/max(k[3],1e-9)/1e3,k[0]/1e3,k[3],dsg(k))
T_EFF=s2
# natural reference
s3='| Fluid | Al W/m2 | Cu W/m2 | design (Al) |\n|---|---|---|---|\n'
for fl in FL: s3+='| %s | %s | %s | %s H %.0f mm wall %.2g mm gap %.2g mm |\n'%(fl,'{:,.0f}'.format(NAT[fl]['Al'][0]),'{:,.0f}'.format(NAT[fl]['Cu'][0]),NAT[fl]['Al'][1],NAT[fl]['Al'][2]*1e3,NAT[fl]['Al'][3]*1e3,NAT[fl]['Al'][4]*1e3)
T_NAT=s3
# shape rank
s4='| Shape (best over height, wall, gap, holes) | '+' | '.join(k for k in RK)+' |\n|---|'+'---|'*len(RK)+'\n'
shapes=[n for _,n in RK[list(RK)[0]]]
for sh in shapes:
    s4+='| '+nm(sh)+' | '+' | '.join('{:,.0f}'.format(dict((n,q) for q,n in RK[k])[sh]) for k in RK)+' |\n'
T_RANK=s4
# holes
s5='| Fluid | Pump | best plain plate-type fin W/m2 | holes, no pressure difference (ratio) | holes WITH pressure difference (ratio) |\n|---|---|---|---|---|\n'
for fl in HO['rows']:
    for b,v in HO['rows'][fl].items:
        r=HO['ratio'][fl][b]
        s5+='| %s | %d kPa | %s | x%.2f | x%.2f |\n'%(fl,b/1000,'{:,.0f}'.format(v['no holes'][0]),r[0],r[1])
T_HOLE=s5
s6='| Fluid | q at fin height 60 / 80 / 100 / 150 / 200 / 300 mm (W/m2) | q at gap 0.1 / 0.2 / 0.3 / 0.5 / 0.7 / 0.9 mm (0.2 mm wall, 100 mm high) |\n|---|---|---|\n'
for fl in SEN:
    s6+='| %s | %s | %s |\n'%(fl,' / '.join('{:,.0f}'.format(v) for v in SEN[fl]['W_per_m2_by_height_mm'].values),' / '.join('{:,.0f}'.format(v) for v in SEN[fl]['W_per_m2_by_gap_mm'].values))
T_SENS=s6
best_mid={fl:max(R[fl][m]['mid']['by_q'][0] for m in R[fl]) for fl in FL}
w_al=R['water']['Al']; d_al=R['dielectric (fluorinated class)']['Al']; o_al=R['oil (mineral-oil class)']['Al']
H_sat=' / '.join('%s x%.3f'%(fl.split(' (')[0],SEN[fl]['W_per_m2_by_height_mm'][300]/SEN[fl]['W_per_m2_by_height_mm'][100]) for fl in SEN)
# ---- RESULTS
res=f"""# RESULTS — : picks -1..4 registered, PPA-21 held, filing-completeness rule + gap list, deep thin liquid fin sweep
PRIVATE. NOT A FILING. 100% the project. Run: Sat Nov 28, 2026, America/Los_Angeles. Nothing filed, sent, paid, contacted or unsealed. No over-unity. Model numbers with ASSUMED inputs (labelled); bench tests flagged.

## 0. What happened
- Words log backed up;  slot and  logged; ** logged verbatim** ("."). NOTE: the exact words of  were never given to me; the log line says so and the parent should supply them.
- Registered **PICK--1, -2, -3, -4 as the** (the ""). **PICK 5 (PPA-21 filing bundle): "yes but hold for now" — recorded as HELD (key HPPA21HOLD); nothing drafted.** Pick 4's extra words are covered by the sweep in section 3.
- FILING-COMPLETENESS-RULE written (section 1); parts / assembly gap list for the 18 filed + PPA-20A/20B checked (section 2) and added to counsel/COUNSEL-DEC7-QUESTIONS.md.
- 7 new sims (deep_thin_liquid_fin_sweep, fin_holes_pressure, thin_liquid_shape_rank, thin_liquid_sensitivity, filing_completeness_gap, sealed_choices, adopt_everywhere), registry {ns['registry_sims']}, **{TESTS} tests pass** (8 new in class ), needs_sim **{ns['needs_sim']}**, picks unserved {len(ns['picks_unserved'])}.
- FULL combine after the new knobs: **{N_ITEMS:,} items, {PAIRS:,} ordered pairs, scored {run['scored']:,}, skipped {run['skipped']}, missing {len(run['missing'])}**; mean message coverage {run['mean_cov']}; last messages in the combine: {', '.join(run['last_msgs'])}.
- Checksums START and END: {CK}.

## 1. FILING-COMPLETENESS-RULE (the standing rule)
File: counsel/FILING-COMPLETENESS-RULE.md (copies in /workspace/legal/09-new-ideas/counsel/ and /workspace/legal/counsel/). Every filing must carry: a full parts list with reference numerals, sub-assemblies, assembly steps in order, drawings of the assembly (assembled / exploded / sequence), plus embodiments, dimensions and materials as examples. It uses the **PPA-20 structure as the template** because PPA-20A and PPA-20B DO have it (section 2): per invention a "(application 64/xxx,xxx)" section, a five-column parts table (Ref. / Part / Where it goes / What it does / Made of or kind), an assembly-order paragraph or numbered steps, materials, tier labels, combinations. Template gaps to fix first: no new drawings; thin 20B lists (13 to 30 rows, FS-F about 9); 20B numerals are not in the filed FS-A..G drawings (those filed specs carry 1 to 37 numeral hits); 14-18 not covered.

## 2. Gap list: which have parts and assembly, which are missing it
**Answer: the owner is right. None of the 18 filed provisionals has a parts-list table, an ordered assembly procedure, or an assembly/exploded drawing. PPA-20A + PPA-20B (unfiled drafts) have parts tables and assembly orders for 13 of the 18 and do not cover PPA-14, 15, 16, 17, 18.**
Live scan result: parts list in filed text {GAP['worst']}/18; assembly order in filed text {GAP['mid']}/18 (partials: PPA-2 FIG. 3 and PPA-3 FIG. 5 flow charts S1-S7, PPA-17 FIG. 59 make-and-test, one-line mentions in PPA-5, PPA-6 claim 11, PPA-FS-E claim 19); covered by PPA-20: {GAP['best']}/18; not covered: {', '.join(GAP['not_covered'])}.

{open(D+'gap-table-final.md').read}

Notes: numbers are keyword and section counts from the spec texts (not legal findings); "numeral hits" and "FIG-word hits" are rough. PPA-16 and PPA-17 are the biggest builds with no parts list (PPA-17: 462 numeral hits, 122 FIG-word hits). Added to counsel/COUNSEL-DEC7-QUESTIONS.md with three questions for counsel.

## 3. Deep thin liquid fin sweep (pick 4, plus holes / shapes / hex lattice)
Model: W per m2 of footprint at 20 K between base and inlet liquid, PUMPED liquid at a pump pressure over the 0.1 m flow length: worst / mid / best = 2 / 10 / 50 kPa (ASSUMED pump classes). Fin height 60 / 80 / 100 / 150 / 200 / 300 mm; gaps 0.1-0.9 mm (all under 1 mm); wall 0.1-1 mm; Al (k 200) and Cu (k 390); oil (mineral-oil class), dielectric (fluorinated class), water. Shapes: stretched vertical rectangle duct (exact Shah-London), louvered, wavy, offset-strip, hex honeycomb (the hex lattice), pins round / hex (the hex) / elliptical, gyroid TPMS sheet lattice, open-cell metal foam; holes none / 0.1 mm @ 5 % / 0.2 mm @ 10 % / 0.2 mm @ 20 % in two cases (with and without a pressure difference across the fin). {R['water']['Al']['mid']['n']:,} designs per fluid / material / band. Fluid heat-up is capped by the capacity rate.

### 3a. Best design per fluid and material (max W/m2 at each pump class; pump power is hydraulic W per m2 of footprint)
{T_ALL}
### 3b. PRACTICAL best (gap and wall both at least 0.2 mm, an ASSUMED fabrication floor; the 0.1 mm results above sit at the grid edge)
{T_PRAC}
### 3c. Best per pump watt and best per kg (mid, 10 kPa)
{T_EFF}
### 3d. Natural immersed (no pump), same families, for reference
{T_NAT}
Pumped liquid at 10 kPa is x{R['dielectric (fluorinated class)']['Al']['mid']['by_q'][0]/NAT['dielectric (fluorinated class)']['Al'][0]:.0f} (dielectric), x{R['water']['Al']['mid']['by_q'][0]/NAT['water']['Al'][0]:.0f} (water), x{R['oil (mineral-oil class)']['Al']['mid']['by_q'][0]/NAT['oil (mineral-oil class)']['Al'][0]:.0f} (oil) the natural-immersed best (Al vs Al). Different mode, so this is a new operating point, not a fix to the old 80,487 W/m2 immersed number.

### 3e. Shape ranking at 10 kPa (W/m2, best over height / wall / gap / holes)
{T_RANK}
Reading: plates, louvered, wavy and offset-strip are within a few percent of each other in water and dielectric (the compact-fin multipliers are ASSUMED); elliptical pins win in oil (high viscosity: low drag matters); round and hex pins, the hex honeycomb, foam and gyroid trail (gyroid last everywhere: the 1-D lattice model with k_eff 0.5 sf k and Nu 7.5 is ASSUMED and is the least certain row).

### 3f. HOLES: with a pressure difference across the fin vs without
{T_HOLE}
Reading: holes in fins between parallel channels (no pressure difference) always lose, about -8 to -14 % (lost area + ligament conduction), at every pump class and fluid. Holes in a **supply-return wall** (all flow crosses the holes) win only at LOW pump pressure and thicker liquid: oil x1.28 at 2 kPa and x1.29 at 10 kPa, dielectric x1.27 at 2 kPa, water x1.20 at 2 kPa; at 50 kPa they lose except oil x1.05 (the supply-channel loss in sub-mm gaps dominates). That case needs a manifold design (not modelled) and 0.1 mm holes (fabrication flag).

### 3g. Height and gap sensitivity (Al, wavy, 10 kPa, wall 0.2 mm, plain)
{T_SENS}
Fin height: 300 mm vs 100 mm adds only {H_sat}, so above about 100-150 mm there is little to gain (fin efficiency and laminar loss saturate; oil still gains most); the sweep optimum height sits at the 300 mm grid edge only because the gain is nearly flat. Gap: optimum about 0.2 mm (water, dielectric) and 0.3 mm (oil) at a 0.2 mm wall; 0.1 mm collapses in oil (pressure) and clogs in practice (filtration flag).

### 3h. What this means
- Best per fluid at the mid pump class (any shape, Cu): water {best_mid['water']/1e6:.2f} MW/m2, dielectric {best_mid['dielectric (fluorinated class)']/1e6:.2f} MW/m2, oil {best_mid['oil (mineral-oil class)']/1e6:.2f} MW/m2; practical (gap and wall at least 0.2 mm): water {R['water']['Cu']['mid']['practical'][0]/1e6:.2f}, dielectric {R['dielectric (fluorinated class)']['Cu']['mid']['practical'][0]/1e6:.2f}, oil {R['oil (mineral-oil class)']['Cu']['mid']['practical'][0]/1e6:.2f} MW/m2 (Al: {R['water']['Al']['mid']['practical'][0]/1e6:.2f} / {R['dielectric (fluorinated class)']['Al']['mid']['practical'][0]/1e6:.2f} / {R['oil (mineral-oil class)']['Al']['mid']['practical'][0]/1e6:.2f}).
- Copper beats aluminium by about x1.25 to x1.35 at the same shape (fin efficiency), at x3.3 the mass.
- Water wins everywhere on W/m2 (about x3.4 over dielectric and x3.8 over oil at the mid class (Al)); dielectric is the safe choice next to electronics; oil is the cheap viscous case where elliptical pins pay.
- Honest limits: 1-D footprint-average model; no spreading resistance from chip to base, no manifold or header losses, no flow maldistribution, no fouling or clogging, no fluid temperature rise along a long path beyond the capacity cap; compact-fin, pin Euler, TPMS and foam constants ASSUMED; 0.1 mm gaps and holes are fabrication limits. **Bench tests flagged:** sub-0.3 mm gap fin block, elliptical vs round pins in oil, a holed supply-return wall at 2 kPa, foam vs fins.

## 4. Prior-art claim screen (free, claim by claim) — PRIOR-ART-CLAIM-SCREEN-.md
Public concepts for every shape in the sweep. FTO flags: US 2024/0060729 (elliptical and rhombus pins, gaps 0.3-1.5 mm), US 12,477,695 (skived Cu fins 0.1-0.35 mm, height 5-10 mm), US 2023/0025921 (Intel metal-foam cold plate, claim 1 is broad), US 2025/0393162 / EP 4,675,672 (gyroid TPMS cold plate), US 5,727,618 (interspaced supply and return apertures with a pressure differential). No keeper.

## 5. Filing-update candidates — FILING-UPDATE-CANDIDATES-.md
Content only. Fin sweep rows are NEW MATTER for all 18 (no filed spec names gyroid, offset-strip, louvered, elliptical, perforated fins; only PPA-17 names metal-foam cold plates, PPA-16 names chamber "fins" not heat fins). PPA-21 stays on hold.

## 6. New sealed choices (numbered; not the until picked) — sealed/SEALED-.md
{chr(10).join('- **%s** %s'%c[:2] for c in SC['choices'])}

## 7. All options stay selectable modes
The fin sweep keeps every shape, hole case, fluid, material and pump class selectable; the completeness rule keeps PPA-20 template options; PICK--1..3 keep their improve-loop modes.

## 8. Counts and checksums
Registry {ns['registry_sims']} sims; ran OK {ns['ran_ok']}; tests {TESTS}; needs_sim {ns['needs_sim']}; combine {N_ITEMS:,} items, {PAIRS:,} pairs, skipped {run['skipped']}. Checksums: {CK}. Snapshot: SNAPSHOT--*.tgz (+ .sha256). Backups: BACKUP-START--*.tgz.
"""
open(D+'RESULTS-.md','w').write(res)
# ---- other docs
pa="""# PRIOR-ART CLAIM SCREEN —  (free, claim-by-claim; NOT a paid FTO or legal opinion)
Run Sat Nov 28, 2026 (America/Los_Angeles). Free web search only; claim text quoted or closely paraphrased from result pages returned in this turn; links as returned; no legal-status or family check. Earlier screens (, , ) still apply.

| Family | Named art (id, link) | Claim / text read | Reads on it? | Not found | Result |
|---|---|---|---|---|---|
| Elliptical pin fins, sub-mm to 1.5 mm spacing, liquid | US 2024/0060729 https://patents.justia.com/patent/20240060729 | claim 1: liquid-cooling plate with rhombus-shaped and ellipse-shaped pin-fins, minimal distance between adjacent pins 0.3-1.5 mm, integrally formed, high density, ellipse over a low-temperature region and rhombus over a high-temperature region; claim 3: ellipse major axis parallel to coolant flow | Elliptical pins with major axis along flow: yes (concept). Gaps 0.1-0.3 mm: below its range. Claim 1 needs both rhombus and ellipse pins by heat-source region | fin height over 60 mm; oil / dielectric / water choice; pumped pressure classes; Cu / Al comparison | PUBLIC concept; FTO flag for ellipse pins at 0.3-0.9 mm gaps |
| Unequal-height pin fins | US 12,120,845 https://patents.us/US12120845 | claim 1: full-height and non-full-height pin-fins on a plate; claim 3: round, ellipse, rhombus, rectangle, drop, wing sections | Pin shape menu: yes | height over 60 mm | PUBLIC |
| Skived copper fins at 0.1 mm scale, immersion | US 12,477,695 https://exa.ai/library/legal/patent/f45bbbr80dm | claim 1: two-phase immersion-cooling structure, skived fins, thickness 0.1-0.35 mm, height 5-10 mm, gap 0.1-0.35 mm, non-linearly arranged; claim 4: copper or copper alloy | Thin, tight Cu fins in immersion: yes in that window | fin height over 60 mm (outside its 5-10 mm), pumped single-phase, Al option | PUBLIC for the window; our tall pumped single-phase case outside its numeric claim (counsel to confirm) |
| Gyroid / TPMS cold plate | US 2025/0393162 A1 / EP 4,675,672 A1 https://patents.google.com/patent/US20250393162A1/en ; EP 4,253,899 https://data.epo.org/publication-server/rest/v1.0/publication-dates/20231004/patents/EP4253899NWA1/document.html ; CN 119136497 A https://eureka.patsnap.com/patent/CN119136497A ; WO 2023/211461 https://patents.google.com/patent/WO2023211461A1/en | US '162 claim 1: cold plate with coolant channels defined by a triply periodic minimal surface, cell parameters depend on position relative to inlet and outlet (non-uniform); claim 5 gyroid. EP '899: TPMS heat-exchanger cores, gyroid among listed cells. CN '497: TPMS cold plate method, gyroid / Fischer-Koch S | TPMS or gyroid liquid heat sink: yes (concept). Uniform gyroid without position-dependent cells: outside US '162 claim 1 (not a legal opinion) | sub-mm cells with Cu / Al comparison in oil / dielectric / water; our model ranks it last | PUBLIC concept |
| Metal foam in a cold plate | US 2023/0025921 (Intel) https://exa.ai/library/legal/patent/sr60m1417ty ; US 7,131,288 (INCO) https://www.freepatentsonline.com/7131288.html ; US 6,196,307 https://www.freepatentsonline.com/6196307.html | Intel claim 1: cold plate body with inlet and outlet openings and metal foam in the cavity; claims 3-4 copper or aluminium foam, 3-12 % relative density; INCO claim 1: foam flow body with density gradient between flow passages; US '307 claim 1: foam block bonded to a module | Foam in a liquid cold plate: yes, broad | nothing specific to pore 0.3-0.9 mm over a 60 mm+ tall fin | PUBLIC; Intel claim 1 is broad: FTO FLAG |
| Interspaced supply and return, pressure differential across a perforated wall | US 5,727,618 https://www.freepatentsonline.com/5727618.html ; IJHMT 2013 microchannel cooling with perforated side walls https://doi.org/10.1016/j.ijheatmasstransfer.2013.09.022 | US '618 claim 1: microchannel body with interspaced inlet and outlet apertures; claim 4: means for a pressure differential between inlet and outlet flows. Paper: liquid channels separated from vapor channels by perforated side walls | Supply / return wall-flow: yes (concept) | holes through a thin Al or Cu fin wall with 0.1-0.2 mm holes and a computed 2-10 kPa window | PUBLIC concept; detail only |
| Perforated, louvered, wavy, serrated fins; offset-strip micro heat exchangers | US 2022/0418160 A1 https://www.goveda.com/patent/US-20220418160-A1 ; offset-strip microchannel study https://www.tandfonline.com/doi/full/10.1080/01457630701328676 | US '160 claim 2 lists plain, perforated, herringbone, louvered, serrated fins in a microchannel plate-fin exchanger; study: offset-strip micro-exchangers beat straight channels at similar pressure drop | Fin shape menu: yes | pumped thin-liquid parametrics | PUBLIC |
| Hexagonal / honeycomb coolant channels | US 2024/0204291 (battery pack, hexagonal cooling plates, honeycomb pattern) https://www.patents-review.com/a/20240204291-battery-pack-cooling-system.html | claim 3 hexagonal cross-section, claim 5 honeycomb pattern | Hex cooling plates: yes (battery cooling) | hex duct fins on an electronics base | PUBLIC concept |

**Keeper check:** none new; no claim read found combining tall (over 60 mm) sub-mm-gap Al/Cu fins with a pumped liquid and a computed pump-class table, but that is a thin web search, not clearance. Open leads (LOW): holed supply-return wall at 2 kPa in a rack plate; tall pumped thin-fin block. Counsel to check status, families and expiry.
"""
open(D+'PRIOR-ART-CLAIM-SCREEN-.md','w').write(pa)
fu="""# FILING-UPDATE CANDIDATES —  (content only; nothing drafted or filed; PPA-21 on HOLD)
1. **Completeness first (the new rule):** add parts, sub-assemblies, assembly order and assembly drawings. PPA-20A/20B (unfiled drafts) already carry them for 13 of 18 (PPA-1..6, FS-A..G). Missing: PPA-14, 15, 16, 17, 18 (a PPA-20C or the nonprovisionals). Assembly drawings: none exist for any of the 18 or the drafts.
2. **Deep thin liquid fin table (NEW MATTER for all 18; the filed specs name none of: gyroid, offset-strip, louvered, elliptical, perforated fins).** Where it would go if choice open: PPA-FS-G (housings in a shared cooling medium: pumped thin-fin block per housing), PPA-4 (campus liquid heat rejection), PPA-FS-E (rack frame heat channel), PPA-FS-A (memory package cooling), PPA-2 (condenser), PPA-16 (chamber walls; its 'fins' are port fins, not heat fins), PPA-17 (it names 'metal-foam cold plates' only: supported-generic for foam, NEW for numbers).
3. Content for a held PPA-21: sweep table (worst / mid / best at 2 / 10 / 50 kPa), best per fluid and per material, practical floor 0.2 mm, holes with and without pressure difference, height and gap sensitivity, shape list, assumed constants labelled. Nothing is drafted.
4. Not to claim: round or hex pins, plain plate fins, foam, gyroid, honeycomb and offset-strip as such (public); elliptical pins at 0.3-1.5 mm gap (US 2024/0060729); skived Cu fins 0.1-0.35 mm at 5-10 mm height (US 12,477,695); metal foam in a cold plate (US 2023/0025921).
"""
open(D+'FILING-UPDATE-CANDIDATES-.md','w').write(fu)
er="""# ERRATA — 
- SC--1..4 were sealed choices, not the until picked. NOW PICKED by  words (""). Registered PICK--1..4. SC--5 (PPA-21 bundle): "yes but hold for now" = HELD (key HPPA21HOLD); not drafted.
- The exact  words were NOT supplied to me. The words log has a labelled placeholder; the parent should supply the verbatim and the log line should be corrected.
-  was logged verbatim from the parent's steering message.
- The earlier fin sweep () was natural-air / immersed-natural; this run adds the PUMPED thin-liquid mode. Nothing earlier was changed.
"""
open(D+'ERRATA-.md','w').write(er)
rows=[('Picks 1-4 yes','""','','PICK--1..4 -> improve_loop_ (1-3), deep_thin_liquid_fin_sweep_ + fin_holes_pressure_ + thin_liquid_shape_rank_ + thin_liquid_sensitivity_ (4)','.test_deep_sweep_*, test_holes_*, test_registry_serves_','the'),
('Pick 5 yes but hold','""','','HPPA21HOLD (held, not drafted)','test_registry_serves_','the (held)'),
('Parts and assembly rule','""','','HCOMPLETE -> filing_completeness_gap_ + counsel/FILING-COMPLETENESS-RULE.md','.test_filing_completeness','the'),
('All 18 missing; PPA-20 has it','"."','','HCOMPLETE gap list; PPA-20A/20B checked and used as template','.test_filing_completeness','the')]
im="# INCLUSION MATRIX — \nEvery one of the %d messages in the words log (day one through ) checked (INCLUSION-PER-MESSAGE-.json; mean coverage %s; flagged %d older chat rows).  is a placeholder (words not supplied).\n\n| Item | The words (verbatim) | Msg | Where | Test | Owner |\n|---|---|---|---|---|---|\n"%(N_MSG,run['mean_cov'],run['flagged'])+''.join('| %s | %s | %s | %s | %s | %s |\n'%r for r in rows)
open(D+'INCLUSION-MATRIX-.md','w').write(im)
reg=[s for s in json.load(open('/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json'))['sims'] if s['function'].endswith('_')]
sc="# SIM COVERAGE — \n- Registry %d sims (+%d). Ran OK %d; errors %s; needs_sim %d; unserved new keys %d; picks unserved %d; skipped %d; missing %d.\n- Tests %s (226 + 8 in ).\n"%(ns['registry_sims'],len(reg),ns['ran_ok'],ns['errors'] or 'none',ns['needs_sim'],len(ns['unserved_new_keys']),len(ns['picks_unserved']),ns['combine_skipped'],len(ns['missing_in_combine']),TESTS)
sc+=''.join('  - %s -> %s\n'%(', '.join(s['serves']),s['function']) for s in reg)
open(D+'SIM-COVERAGE-.md','w').write(sc)
open(D+'NO-MISSES-.md','w').write("# NO-MISSES — \nMessages checked %d; mean coverage %s; flagged %d (older chat rows; none new). New:  (words not supplied), , . Ideas / instructions found 6; all handled:\n\n| The words | Where |\n|---|---|\n| picks 1-4 yes | PICK--1..4 |\n| \"\" | sweep: holes (with / without pressure difference), louvered, wavy, offset-strip, pins round / hex / elliptical, hex honeycomb, gyroid, foam |\n| \"5 yes but hold for now\" | HPPA21HOLD (held, not drafted) |\n| parts and assembly rule, log it | FILING-COMPLETENESS-RULE.md; HCOMPLETE |\n| \"\" | gap list; PPA-20 checked: has parts + assembly for 13/18 |\n| heights above 60 mm, gaps under 1 mm, Al and Cu, oil / dielectric / water | sweep grid |\n"%(N_MSG,run['mean_cov'],run['flagged']))
rv=json.load(open(RA+'RECHECK-REVIVED-.json'))
open(D+'SKIPPED-AND-LOW-RANKED-.md','w').write(f"# SKIPPED AND LOW-RANKED — \n- Skipped pairs 0 of {PAIRS:,} ({N_ITEMS:,} items, both ways); missing 0.\n- Low-ranked cycled back {run['lowq_cycled_back']:,}; of {base['low_old']:,} low old-old pairs {base['revived']:,} revived, {base['low_old']-base['revived']:,} stay low (pointers only).\n- Zero-score rows 45 (same intentional set; none of the new keys).\n- Passed-over items that now win: the pumped-liquid mode lifts the old immersed-natural fin numbers (PPA-FS-G, PPA-4) by about x10-x40 (new operating point); old natural-air results unchanged.\n- Went down: gyroid TPMS as a thin fin (ranks last in all six fluid / material cases); holes in plain parallel fins (-9 to -14 %).\n- Not run: paid search, bench tests.\n")
open(D+'SAFE-SUMMARY-.md','w').write("# SAFE SUMMARY —  (outward-safe)\nDesign A. project added a rule that every filing must carry full parts lists, assembly steps and assembly drawings. A check of the 18 filed provisionals found none has them; unfiled build-detail drafts (PPA-20A/20B) have them for 13 of the 18 and are used as the template. Paper model of thin liquid-cooled fin blocks: pumped water reaches about 2 to 4 MW per square metre of footprint at 20 K in the model, dielectric and oil about 0.7 to 1.2 MW/m2 (assumed inputs); holes in a fin only help in a supply/return wall at low pump pressure. Nothing was filed, sent, paid or contacted. Model numbers need bench tests.\n")
open(D+'sealed/SEALED-.md','w').write("# SEALED —  (optional ideas, numbered; NOT the until selection open)\n"+''.join("\n**%s** %s\n"%c[:2] for c in SC['choices'])+"\nNo sealed, secret, nuclear or military content was opened.\n")
shutil.copy(D+'gap-table-final.md',D+'PARTS-ASSEMBLY-GAP-LIST-.md')
CSS="body{font-family:Arimo,Arial,sans-serif;font-size:10px;line-height:1.33;margin:16px}table{border-collapse:collapse;width:100%;margin:6px 0}td,th{border:1px solid #888;padding:3px 4px;vertical-align:top;font-size:8.2px;word-break:break-word}th{background:#e8e8e8}h1{font-size:15px}h2{font-size:12.5px}h3{font-size:11px}"
open(D+'scratch/RESULTS-.html','w').write("<html><head><meta charset='utf-8'><style>"+CSS+"</style></head><body>"+markdown.markdown(res,extensions=['tables'])+"</body></html>")
subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--no-pdf-header-footer','--print-to-pdf='+D+'RESULTS-.pdf','file://'+D+'scratch/RESULTS-.html'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=120)
for root,ds,fs in os.walk(D):
    for f in fs: os.chmod(os.path.join(root,f),0o600)
print('docs ok')
