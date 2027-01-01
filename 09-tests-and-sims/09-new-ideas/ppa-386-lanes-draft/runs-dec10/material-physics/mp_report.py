import mp_run as r
import mp_core as m
from pathlib import Path
HERE = Path(__file__).resolve().parent
f4 = r.f4
L = []; A = L.append
P = r.P; R = r.R; CN = m.C3
def tn(t): return t
A('# JX-PPA-040 (#386 lanes) material-physics six-tier run for the shaper bars')
A('')
A('Run on  (America/Los_Angeles). Scripts: runs-dec10/material-physics/mp_core.py (model), mp_run.py (runs), mp_report.py (this file). Full numbers: runs-dec10/material-physics/MATERIAL-PHYSICS-RESULTS.json. Source copies: runs-dec10/material-physics/sources/.')
A('No spec, claim, drawing, filing card, original script or original result was edited (SHA-256 of runs_dec10.py, RUNS-DEC10-RESULTS.json and PPA-386-spec-v4-dec10.md are listed at the end). Nothing was built or bench-tested. Scores are ranking indexes, not dollars or days, and are not for the claims.')
A('')
A('Labels: PUBLIC = a published figure with its source (section 11); DERIVED = arithmetic on published figures; ASSUMED = not from a source, stated plainly in section 2 and swept in section 8.')
A('')
A('## 0. Short answer')
w = r.winners
mixwins = [(cn, t) for cn in CN for t in m.TIERS if w[cn][t]['best_mix']['t'][t] > w[cn][t]['best_single']['t'][t]]
A(f'- In the main run (all published figures, all assumptions at their stated values) a mixed bar wins {len(mixwins)} of the 18 case-tier cells. A single-material bar wins every cell: carbon steel in worst tiers 1-3, UHMW-PE in worst tiers 4-6 and in every mid and best tier.')
A('- Material now matters in every tier, through four physical terms: wear life (replacement count and downtime), drag and drive energy, bar thickness needed for stiffness and heat (mass and material cost), and joining. The size of these terms is small next to the part counts of the original model, so the winner is often decided by gaps of a few thousandths. Exact gaps are in sections 4 and 9.')
A('- The mix that comes closest is MIX-A: a carbon steel core with a UHMW-PE facing locked to it (not bonded), which wins 9 of 18 cells if its extra made parts (the facing piece and the locking feature) are counted at 0 and loses all 18 once they are counted at 0.25 or more of the original made-part weight. Break-even weights are in section 7.')
A('')
A('## 1. Scoring formula (stated plainly)')
A('Same grid as the Dec 10 run: bars 1, 2, 3, 4, 6, 8; fixed teeth or pins with 4, 8 or 16 levels; no sensing, Si photodiodes or LEDs on tips. The original performance function P0 (completed rebuilds per turn x width match x sensing credit) and the original made and bought part counts are reused unchanged. 79 bar designs in all (4 single materials and 4 mix families, each mix with its joint types and face thicknesses), times 72 configurations, times 3 cases.')
A('')
A('Per bar, the physics (section 2 gives every input):')
A('1. Drag. Coulomb passive thrust of the sand on the bar face per metre of bar: q = 0.5 x Kp x gamma x d^2, with Kp = cos^2(phi) / (cos(delta) x (1 - sqrt(sin(phi+delta) x sin(phi) / cos(delta)))^2) and delta the wall friction angle of the face material. At delta = 0 this gives 3.0 for phi = 30 deg, the Rankine value. Drag per bar F = q x L; mean face pressure p = 0.5 x Kp x gamma x d.')
A('2. Wear. Depth rate of a face = k_s,PE x (relative abrasion of the material / 100) x p x v, with k_s,PE the UHMW-PE specific wear rate. Life = wear allowance (1.0 mm, ASSUMED) / depth rate. A thin face of thickness t_f below the allowance wears through to what is under it: life = t_f/rate_face + (allowance - t_f)/rate_under.')
A('3. Stiffness. The bar is a simply supported beam of span L and section depth b = d + clearance. Deflection = 5 q L^4 / (384 EI) plus, for a bonded stack, the thermal bow kappa x L^2 / 8 from the free thermal strains of the layers (exact two-unknown solve for a multilayer, zero for a symmetric stack). Bending and thermal stresses are added in absolute value and must stay under strength / 2 at the peak bar temperature, with the published loss of UHMW-PE strength with temperature. The thickness is walked up in 0.5 mm steps from 3 mm until deflection is at most 0.5 mm and stress and temperature pass; that is the bar thickness used for mass and cost.')
A('4. Heat. Peak bar temperature = case temperature + f_heat x q x v x L^2 / (8 x k x A), the end-clamped conduction rise from a share f_heat of the drag power, with k x A of the structural section; UHMW-PE parts must stay at or under 82.2 C and under the published limiting pressure-velocity of 0.105 MPa m/s.')
A('5. Mass and cost. Mass = volume x density. Material cost = mass x published price per kg. Joining adds published fastener or adhesive cost and made-part features.')
A('')
A('Per configuration (k bars), with wm the made-part weight of the case (3 / 2 / 1 as in the Dec 10 run), U = dollars per index unit (ASSUMED 20.0):')
A('- events per year = k x hours / bar life; availability = max(0, 1 - events x replacement downtime / hours); downtime 2 h for a swapped piece, 8 h for a whole bar (ASSUMED).')
A('- P = P0 x availability (and 0 if the bar design is infeasible).')
A('- dollars per year = k x (material + joining) + drive energy + replacements x (replacement material + replacement made-part effort), drive energy = k x F x v / 0.5 x hours x 0.0952 dollars per kWh.')
A('- Cost = made x wm + bought + (extra made parts of a mix) x wm + dollars / U. Speed S = made + extra made parts. Supply factor sc = 1 + highest USGS net import reliance among the materials used (as before).')
A('- Tier 1 = P / Cost. Tier 2 = 1 / (Cost + S), and 0 unless P is at least P of the single carbon steel bar with fixed teeth and no sensing in that case. Tier 3 = P / (Cost x S). Tiers 4, 5, 6 = tiers 1, 2, 3 divided by sc.')
A('- Cases: worst, mid, best keep the Dec 10 values for fill time constant (0.5 / 0.2 / 0.05) and wm (3 / 2 / 1) and now also set the duty, ASSUMED: bed depth d = 0.05 / 0.03 / 0.02 m, bar speed v = 1.0 / 0.5 / 0.2 m/s, service hours per year = 6000 / 4000 / 2000, bar and coolant temperature 70 / 50 / 30 C. Worst is the hardest duty.')
A('')
A(f"Regression check: with every physics term switched off, the new code reproduces all 18 original tier winners and performances (all match = {r.reg_ok}).")
A('')
A('## 2. Inputs')
A('| Input | Value | Label and source |')
A('|---|---|---|')
for k_, v_, s_ in [
 ('Carbon steel (AISI 1018 cold drawn)', 'density 7.87 g/cc, E 200 GPa, yield 370 MPa, k 51.9 W/m-K, CTE 11.5 um/m-C, Brinell 126, U.S. net import reliance 13 %', 'PUBLIC: MatWeb 1018 cold drawn and 1018 hot rolled sheets; USGS MCS 2026 Iron and Steel'),
 ('Stainless steel 304', 'density 8.00 g/cc, E 193 GPa, yield at least 205 MPa, k 16.2 W/m-K, CTE 17.3 um/m-C, reliance 79 % (chromium)', 'PUBLIC: MatWeb 304 annealed sheet; USGS MCS 2026 Chromium'),
 ('Aluminum 6061-T6', 'density 2.70 g/cc, E 68.9 GPa, yield 276 MPa, k 167 W/m-K, CTE 23.6 um/m-C, Brinell 95, UTS 310 MPa at 24 C and 290 MPa at 100 C, reliance 60 %', 'PUBLIC: MatWeb 6061-T6; USGS MCS 2026 Aluminum'),
 ('UHMW-PE (TIVAR 1000)', 'specific gravity 0.930, flexural modulus 0.600 GPa, flexural strength 24.1 MPa, tensile strength 40.0 MPa at room temperature and 2.76 MPa at 65 C, CTE 198 um/m-C, k 0.409 W/m-K, long-term service limit 82.2 C, limiting PV 0.105 MPa m/s, reliance 0 (no USGS figure)', 'PUBLIC: TIVAR 1000 sheet'),
 ('Price per kg (small quantity retail)', f"carbon steel {f4(m.MAT['CS']['price'])}, stainless {f4(m.MAT['SS']['price'])}, aluminum {f4(m.MAT['AL']['price'])}, UHMW-PE {f4(m.MAT['PE']['price'])} dollars per kg", 'DERIVED from published vendor prices: Online Metals 0.5 x 2 in bars, 24 in length, price over weight (36.35 dollars / 6.9 lb; 83.27 / 6.9 lb; 35.75 / 2.36 lb); ePlastics 1.000 x 24 x 48 in UHMW sheet 358.41 dollars at 0.930 g/cc'),
 ('Sand', 'bulk weight 90 lb/ft3 = 14137.8717 N/m3 (dry sand 80-100 lb/ft3)', 'PUBLIC: Engineering Toolbox densities (bulk figure, its page cautions bulk versus solid density)'),
 ('Sand internal friction angle phi', '30 deg', 'ASSUMED (inside the 30 to 35 deg repose range used in the Dec 10 sandpile runs)'),
 ('Wall friction angle of sand on the face', 'carbon steel 23.0, stainless 20.5, UHMW-PE 26.5 deg; aluminum set equal to carbon steel (23.0) deg', 'PUBLIC but read off a chart: Lanzerstorfer et al. 2021, Figure 4, silica sand F38 at a wall normal stress of about 2000 Pa (S235JR, 1.4301, PE-UHMW), reading uncertainty about 1 deg. The paper states in words that for the coarser silica sand the UHMW-PE wall friction was higher than the steel. Aluminum: ASSUMED equal to carbon steel, no figure found'),
 ('Relative sand abrasion volume loss, UHMW-PE = 100', 'carbon steel 160 (published); stainless 360 (DERIVED: 316 stainless about 36 mm3 against UHMW-PE about 10 mm3 read off the Budinski dry sand rubber wheel chart, 3.6 x 100); aluminum 212.2105 (ASSUMED: Archard wear inversely proportional to Brinell hardness, 160 x 126 / 95)', 'PUBLIC: Redco UHMW engineering data (sand slurry); Curbell white paper Figure 9 after Budinski 1997 (chart read, reading uncertainty about 3 mm3). The TIVAR sheet gives a different sand slurry index: 1018 steel = 100, UHMW-PE = 10; that scale is run in section 8'),
 ('Absolute wear coefficient of UHMW-PE k_s', f"{m.KS_PE:.6e} m3/(N m)", 'DERIVED: about 10 mm3 (chart read) over 130 N and 4309 m, which are the ASTM G65 procedure A load and distance (6000 revolutions of a 228.6 mm wheel); the procedure used in the Curbell figure is not stated, so procedure A is ASSUMED. Swept x10 and x0.1 in section 8'),
 ('Wear allowance before a bar is replaced', '1.0 mm', 'ASSUMED'),
 ('Bar geometry', 'span L = 0.30 m, section depth b = d + 0.02 m, allowed deflection 0.5 mm, minimum thickness 3 mm, safety factor 2, end supports simply supported, thermal reference 20 C, edge strip width 10 mm', 'ASSUMED'),
 ('Frictional heat share into the bar f_heat', '0.01 of the drag power, end-clamped conduction', 'ASSUMED; swept 0.001 and 0.05'),
 ('UHMW-PE strength at temperature', 'straight line from 40.0 MPa at 23 C to 2.76 MPa at 65 C, held at 65 C value above that up to 82.2 C; modulus not reduced', 'PUBLIC end points; the line and the held value are ASSUMED; modulus at temperature not found'),
 ('Joining: bolted', 'M5 flat head socket screws at 8.77 dollars per 100, two per piece; slotted, so the face carries no bending; minimum face 10 mm (published range 10-12 mm for countersunk bolts)', 'PUBLIC: AFT Fasteners M5 x 20 flat socket caps; OKD Polimer UHMW-PE installation guide. Two screws per piece: ASSUMED (published spacing 250-400 mm on a 0.30 m piece)'),
 ('Joining: bonded', 'epoxy at 42.09 dollars per 50 mL cartridge, bond line 0.2 mm, one face or two faces; the face is then part of the bending stack and the thermal mismatch stress is checked; lap shear of epoxies on flame-treated UHMW-PE to cold rolled steel 650-750 psi', 'PUBLIC: Hillas 3M DP460 price (DP460 is not on the Garland adhesive list, its use on UHMW-PE is ASSUMED); Garland bonding page for the lap shear. Bond line: ASSUMED'),
 ('Joining: locked', 'dovetail or captured groove, no consumables, face free to slide, minimum face 2 mm', 'ASSUMED (no published cost, minimum or behavior found); treated as the bolted case without fasteners'),
 ('Extra made parts of a mix', '2 per bar (the facing, edge or zone piece, and the joining feature) in bolted, bonded and locked, counted at the made-part weight of the case', 'DERIVED from the original model terms; weight swept from 0 to 1 in section 7'),
 ('Replacement downtime', '2 h for a swapped piece, 8 h for a whole bar', 'ASSUMED'),
 ('Dollars per index unit U', '20.0', 'ASSUMED; swept 1, 5 and 80'),
 ('Drive efficiency', '0.5', 'ASSUMED'),
 ('Electricity', '0.0952 dollars per kWh (U.S. industrial, Sept 2026)', 'PUBLIC: EIA Electric Power Monthly Table 5.6.A'),
 ('Supply (USGS net import reliance)', 'as in the Dec 10 run: carbon steel 13 %, stainless 79 %, aluminum 60 %, UHMW-PE 0, Si photodiodes 50 %, LEDs 100 %', 'PUBLIC: USGS MCS 2026 (files in runs-dec10/usgs/)'),
 ('Mix zone shares', 'MIX-C steel smooth zone and UHMW-PE notched zone each half of the length, zones sized separately and spliced; MIX-D steel teeth on half the length', 'ASSUMED')]:
    A(f'| {k_} | {v_} | {s_} |')
A('')
A('Not found, not used: a published bonded-joint cost of UHMW-PE to steel beyond the adhesive price; a published wear rate of aluminum or stainless in sand against UHMW-PE in the same test; a published wall friction angle of sand on aluminum; UHMW-PE modulus at 50 C or above. Where a number was needed it is labeled ASSUMED above.')
A('')
A('## 3. What each bar is, per case (bar level)')
A('Columns: structural thickness (mm; for MIX-C steel zone / UHMW-PE zone), mass of one bar (kg), material dollars, joining dollars, extra made parts, life (hours of service to the wear allowance), drag of one bar (N), peak temperature (C), deflection (mm), highest import reliance of the bar materials (%). Infeasible means no thickness met deflection, stress, temperature or PV.')
A('')
A('| Case | Bar | Thickness mm | Mass kg | Material $ | Join $ | Extra made | Life h | Drag N | Peak C | Defl mm | Reliance % |')
A('|---|---|---|---|---|---|---|---|---|---|---|---|')
for cn in CN:
    for i, b in r.bar_tbl[cn].items():
        if not b['feasible']:
            A(f'| {cn} | {i} | infeasible: {b["why"]} | | | | | | | | | |'); continue
        ts = b['t_struct']; tstr = (f'{ts[0]*1000:.1f} / {ts[1]*1000:.1f}' if isinstance(ts, tuple) else f'{ts*1000:.1f}')
        A(f"| {cn} | {i} | {tstr} | {f4(b['mass'])} | {f4(b['mat_cost'])} | {f4(b['join_cost'])} | {b['extra_custom']} | {b['life_h']:.1f} | {f4(b['F'])} | {b['T_peak']:.2f} | {b['defl']*1000:.4f} | {b['nir_pct']} |")
A('')

pe_t = {cn: R[cn]['bars']['PE']['t_struct']*1000 for cn in CN}
kr = m.coulomb_kp(m.PHI, m.MAT['PE']['wall_deg'])/m.coulomb_kp(m.PHI, m.MAT['CS']['wall_deg'])
bondfail = [cn for cn in CN if all(not R[cn]['bars'][i]['feasible'] for i in R[cn]['bars'] if i.startswith('MIX-A bonded'))]
bondsome = [cn for cn in CN if any(R[cn]['bars'][i]['feasible'] for i in R[cn]['bars'] if i.startswith('MIX-A bonded'))]
A(f"Reading: the carbon steel, stainless and aluminum bars are set by the 3 mm minimum thickness or close to it (stiffness is no limit); UHMW-PE needs {pe_t['best']:.1f} / {pe_t['mid']:.1f} / {pe_t['worst']:.1f} mm (best / mid / worst) for the same deflection and, in the worst case, is set by the 82.2 C limit (peak {R['worst']['bars']['PE']['T_peak']:.2f} C), so heat conduction through a plastic bar is a real size driver. The list of bonded steel-core stacks with a UHMW-PE face has no feasible variant in: {', '.join(bondfail) or 'none'} (the thermal mismatch stress of the face exceeds the strength left in the plastic at that temperature) and has at least one feasible variant in: {', '.join(bondsome)}. UHMW-PE faces draw {kr:.4f} times the drag of steel faces, because its wall friction angle in sand is higher (26.5 against 23.0 deg), the opposite of the dry sliding friction on steel quoted on the sheets (0.12 on the TIVAR sheet, kinetic 0.12-0.20 on the Redco sheet).")
A('')
A('## 4. Winners per tier, full grid of 72 configurations and 79 bar designs')
A('Gap = best mix minus best single material. A negative gap means the single material wins.')
A('')
A('| Case | Tier | Winner (score) | Best single material | Best mix | Gap |')
A('|---|---|---|---|---|---|')
for cn in CN:
    for t in m.TIERS:
        x = w[cn][t]
        A(f"| {cn} | {t} | {r.desc(x['winner'], t)} | {r.desc(x['best_single'], t)} | {r.desc(x['best_mix'], t)} | {f4(x['best_mix']['t'][t]-x['best_single']['t'][t])} |")
A('')
A('### 4.1 What drives each cell, in 1 bar fixed teeth no sensing')
A('Components of Cost in index units: base = made x wm + bought; extra = extra made parts x wm; mat+join = (material + joining dollars) / U; energy = drive energy dollars / U; replace = replacement dollars / U. Availability multiplies P.')
A('')
A('| Case | Bar | P0 | Availability | P | base | extra | mat+join | energy | replace | Cost | Reliance % |')
A('|---|---|---|---|---|---|---|---|---|---|---|---|')
cfg1 = (1, 'fixed teeth', 'none')
for cn in CN:
    wm = m.CASES[cn]['wm']
    for cid in ('CS', 'SS', 'AL', 'PE', 'MIX-A locked 1-sided face 2 mm', 'MIX-C locked steel smooth zone + UHMW-PE notched zone'):
        rr = [x for x in R[cn]['rows'] if x['cand'] == cid and x['cfg'] == cfg1]
        if not rr: A(f'| {cn} | {cid} | infeasible | | | | | | | | | |'); continue
        s = rr[0]['s']; k, nt, se = cfg1; made, bought = m.counts_orig(k, nt, se); base_ = made*wm+bought
        bar = R[cn]['bars'][cid]; extra = k*bar['extra_custom']*P['extra_custom_w']*wm
        matjoin = (s['dollars']-s['energy']-s['repl'])/P['U']
        A(f"| {cn} | {cid} | {f4(s['P_orig'])} | {f4(s['avail'])} | {f4(s['P'])} | {f4(base_)} | {f4(extra)} | {f4(matjoin)} | {f4(s['energy']/P['U'])} | {f4(s['repl']/P['U'])} | {f4(s['cost'])} | {s['nir']} |")
A('')
A('## 5. Requested configurations, six tiers, worst / mid / best')
A('Columns: P (with availability), Cost, custom parts, reliance %, then the six tier scores. Best mix = the highest scoring mix in that cell, with its name in the line below the table.')
for cfg, d in r.req.items():
    A('')
    A(f'**{cfg[0]} bar(s), {cfg[1]}, sensing: {cfg[2]}**')
    A('')
    A('| Material | Case | P | Cost | Custom | Reliance % | T1 | T2 | T3 | T4 | T5 | T6 |')
    A('|---|---|---|---|---|---|---|---|---|---|---|---|')
    for g in ('CS', 'SS', 'AL', 'PE'):
        for cn in CN:
            x = d[(g, cn)]
            A(f"| {m.MAT[g]['name']} | {cn} | {f4(x['P'])} | {f4(x['cost'])} | {x['custom']} | {x['nir']} | " + ' | '.join(f4(x['t'][t]) for t in m.TIERS) + ' |')
    for cn in CN:
        bm = d[('MIX', cn)]
        A(f"| best mix per tier | {cn} | | | | | " + ' | '.join(f4(bm[t][1]) for t in m.TIERS) + ' |')
    A('')
    for cn in CN:
        bm = d[('MIX', cn)]
        A(f"- best mix per tier, {cn}: " + '; '.join(f"T{i+1} {bm[t][0]}" for i, t in enumerate(m.TIERS)))
A('')
A('## 6. Face thickness walk for MIX-A (steel core, UHMW-PE facing)')
A('Face thickness walked over 0.5, 1, 2, 3, 5, 8, 10, 12, 15, 20 and 25 mm for each joint. Scores in tier 1 and tier 4 are shown for two configurations. A dash means no steel core thickness met the limits, or the face was thinner than the joint minimum (bolted 10 mm published; locked 2 mm ASSUMED; bonded 0.5 mm ASSUMED).')
for cfg in ((1, 'fixed teeth', 'none'), (8, 'pins 16', 'Si photodiodes on tips')):
    A('')
    A(f'**{cfg[0]} bar(s), {cfg[1]}, sensing: {cfg[2]}**')
    A('')
    A('| Variant | worst T1 | mid T1 | best T1 | worst T4 | mid T4 | best T4 |')
    A('|---|---|---|---|---|---|---|')
    ids = [c['id'] for c in m.candidates() if c['kind'] == 'A']
    for i in ids:
        cells = []
        for t in (m.TIERS[0], m.TIERS[3]):
            for cn in CN:
                rr = [x for x in R[cn]['rows'] if x['cand'] == i and x['cfg'] == cfg]
                cells.append(f4(rr[0]['t'][t]) if rr else '-')
        A(f'| {i} | ' + ' | '.join(cells) + ' |')
A('')
bests = []
for cfg in ((1, 'fixed teeth', 'none'), (8, 'pins 16', 'Si photodiodes on tips')):
    for cn in CN:
        for t in m.TIERS:
            rows = [x for x in R[cn]['rows'] if x['kind'] == 'A' and x['cfg'] == cfg]
            b = max(rows, key=lambda x: x['t'][t]); bests.append(f"{cfg[0]} bar(s) {cfg[1]} {cfg[2]} | {cn} | {t}: {b['cand']} ({f4(b['t'][t])})")
A('Best MIX-A variant per cell:')
for x in bests: A(f'- {x}')
A('')
A('Reading: where a MIX-A variant is best, the best facing thickness is the thinnest the joint allows (2 mm locked, the ASSUMED minimum), because life depends on the face being at least the 1.0 mm wear allowance and extra plastic only adds mass and cost. The thickness is set by the allowance and the joint minimum, not by a physical optimum between them; the locked minimum of 1 mm is run in section 8.')
A('')
A('## 7. Does a mix ever win? Break-even weight of the extra made parts')
A('If a mix is credited with fewer than 2 extra made parts per bar (weight 1.0 = counted in full at the made-part weight of the case), it can win. Weight at which the best mix ties the best single material, per cell (none = the mix does not win even at weight 0):')
A('')
A('| Case | Tier | Mix wins at weight 0 | Gap at weight 0 | Best mix at weight 0 | Best single at weight 0 | Break-even weight |')
A('|---|---|---|---|---|---|---|')
for k_, v_ in r.be_out.items():
    cn, t = k_.split(' | ')
    A(f"| {cn} | {t} | {'yes' if v_['mix_wins_at_w0'] else 'no'} | {f4(v_['gap_at_w0'])} | {v_['best_mix_at_w0']} | {v_['best_single_at_w0']} | {v_['break_even_w'] if v_['break_even_w'] is None or isinstance(v_['break_even_w'], str) else f4(v_['break_even_w'])} |")
A('')
A('## 8. Sensitivity of the winner to the ASSUMED inputs')
A('Cells (of 18) where the best mix beats the best single material, and the largest gap (best mix minus best single, over the 18 cells):')
A('')
A('| Change | Mix wins (of 18) | Largest gap | Cells where a mix wins |')
A('|---|---|---|---|')
for lab, v in r.SENS.items():
    res = v['results']; wins = [k_ for k_, x in res.items() if x['gap'] > 0]
    A(f"| {lab} | {len(wins)} | {f4(max(x['gap'] for x in res.values()))} | " + ('; '.join(f"{k_.split(' | ')[0]} T{k_.split(' | ')[1][0]}" for k_ in wins) if wins else 'none') + ' |')
A('')
A('Single-material winners under each change (worst / mid / best, tier 1 and tier 4):')
A('')
A('| Change | worst T1 | mid T1 | best T1 | worst T4 | mid T4 | best T4 |')
A('|---|---|---|---|---|---|---|')
A('| main run | ' + ' | '.join(w[cn][t]['best_single']['cand'] for t in (m.TIERS[0], m.TIERS[3]) for cn in CN) + ' |')
for lab, v in r.SENS.items():
    res = v['results']
    A(f'| {lab} | ' + ' | '.join(res[f'{cn} | {t}']['best_single'].split(' @ ')[0] for t in (m.TIERS[0], m.TIERS[3]) for cn in CN) + ' |')
A('')
A('## 9. Leftovers to watch (near-misses with exact gaps)')
A('Best of each material or mix family per cell, as gap to the cell winner (score of the family best minus the winner score; 0.0000 means it is the winner):')
A('')
A('| Case | Tier | winner | CS | SS | AL | PE | MIX-A | MIX-B | MIX-C | MIX-D |')
A('|---|---|---|---|---|---|---|---|---|---|---|')
for cn in CN:
    for t in m.TIERS:
        x = w[cn][t]; ws = x['winner']['t'][t]
        cells = []
        for g in r.GROUPS:
            pg = x['per_group'][g]
            cells.append(f4(pg['t'][t]-ws) if pg else '-')
        A(f"| {cn} | {t} | {x['winner']['cand']} {f4(ws)} | " + ' | '.join(cells) + ' |')
A('')
A('Leftovers, in words:')
be = r.be_out

bw = [(k_, v_) for k_, v_ in be.items() if v_['mix_wins_at_w0']]
gmin = min(v_['gap_at_w0'] for _, v_ in bw); gmax = max(v_['gap_at_w0'] for _, v_ in bw)
bemin = min(v_['break_even_w'] for _, v_ in bw if not isinstance(v_['break_even_w'], str)); bemax = max(v_['break_even_w'] for _, v_ in bw if not isinstance(v_['break_even_w'], str))
def gaprange(cn):
    g = [w[cn][t]['best_mix']['t'][t]-w[cn][t]['best_single']['t'][t] for t in m.TIERS]
    fam = sorted({' '.join(w[cn][t]['best_mix']['cand'].split()[:2]) for t in m.TIERS})
    return f"{f4(min(g))} to {f4(max(g))} ({', '.join(fam)})"
A(f"- MIX-A locked (steel core, UHMW-PE facing): beats the single-material winner in {len(bw)} of 18 cells when its two extra made parts are not counted (weight 0), by {f4(gmin)} to {f4(gmax)}; those cells are {'; '.join(k_ for k_, _ in bw)}. With the extra parts counted in full, the best mix is behind in every cell; gap range of the best mix: worst {gaprange('worst')}, mid {gaprange('mid')}, best {gaprange('best')}. Break-even weights of the extra parts, where the mix wins at weight 0, run from {f4(bemin)} to {f4(bemax)} (section 7). A bench count of the real work of cutting a facing strip and a locking groove would settle it.")
bar = R['worst']['bars']
A(f"- Why MIX-A is physically attractive: its steel core is {R['mid']['bars']['MIX-A locked 1-sided face 2 mm']['t_struct']*1000:.1f} mm (the minimum) while a UHMW-PE-only bar has to be {pe_t['best']:.1f} to {pe_t['worst']:.1f} mm thick, the steel core carries the heat away (peak {bar['MIX-A locked 1-sided face 2 mm']['T_peak']:.2f} C in the worst case against {bar['PE']['T_peak']:.2f} C for plain UHMW-PE), and the plastic face keeps the longest wear life ({bar['MIX-A locked 1-sided face 2 mm']['life_h']:.1f} h worst-case life against {bar['CS']['life_h']:.1f} h for carbon steel). This needs the free-sliding (bolted or locked) joint: bonded faces fail the thermal mismatch check in the worst case.")
A('- Steel edge or tips on a UHMW-PE body (MIX-B, MIX-D): the steel edge wears 1.6 times faster than the plastic on the Redco figures, so it shortens bar life; its other possible uses (carrying photodiodes or pins, a tougher tip against impact) are not terms of this model. Gap to the winner is listed in the table above. Leftover: no published test of a steel tip in a plastic body in sand.')

cwin = [(cn, t) for cn in CN for t in m.TIERS if w[cn][t]['best_mix']['cand'].startswith('MIX-C')]
A(f"- Steel smooth zone plus UHMW-PE notched zone (MIX-C): the best mix in {len(cwin)} of 18 cells, never a winner; its gaps are in the MIX-C column above. The splice is assumed to carry bending: ASSUMED.")

A(f"- Stainless steel and aluminum never win a cell. Stainless costs {m.MAT['SS']['price']/m.MAT['CS']['price']:.4f} times the carbon steel per kg and its sand wear figure is 3.6 times the UHMW-PE chart value; aluminum is lightest but costs {m.MAT['AL']['price']/m.MAT['CS']['price']:.4f} times carbon steel per kg and has 60 % import reliance. Their gaps are in the table above. Leftover: aluminum wear and wall friction in sand have no published figure found (ASSUMED).")
A(f"- The published sand wall friction chart (Lanzerstorfer 2021) shows UHMW-PE with the higher wall friction angle than steel in silica sand. This reverses the usual low-friction advantage of UHMW-PE; in this model it costs UHMW-PE {(kr-1)*100:.4f} percent more drag per bar than carbon steel. Leftover: the chart was read by eye (about 1 deg), and the sand tested was a 155 micron silica sand.")
A('- Not modelled, leftovers to watch: notch teeth and pin geometry in the drag and wear; lane-forming edge wear concentration; impact and jamming of pins; UHMW-PE creep under sustained load; modulus of UHMW-PE at temperature; longitudinal thermal mismatch at the MIX-C splice; coolant mode with a real coolant temperature; real dollar prices at volume (the prices used are small-quantity retail; USGS gives a bulk aluminum ingot price of 180 cents per pound for 2025, estimated).')
A('')
A('## 10. Claim 76')
A('No mix (and no material other than the winners above) earns a place in the main run, so no claim 76 is proposed. Carbon steel and UHMW-PE, the two materials of claim 71, are exactly the two single-material winners across the 18 cells, which supports leaving claim 71 as written. The bar of claim 57 already covers any combination or hybrid of materials.')
A('')
A('Held, NOT earned, NOT proposed: the only mix that wins any cell does so only if its extra made parts are not counted. If project still wants a mixed-bar claim for breadth (a choice, not a result of this run), the text in the style of claims 67-75 would be:')
A('')
A('- Claim 76 (held): "76. The lane apparatus of claim 67, wherein each shaper has a core of carbon steel and a facing of ultra-high-molecular-weight polyethylene on the face that meets the loose carrier, the facing being held to the core by a locking groove or a fastener so that the facing can expand and be replaced without replacing the core."')
A('- Supporting sentence (held): "As an option, the shaper may have a core of carbon steel that carries the bending load and conducts heat, and a replaceable facing of UHMW-PE on the face that meets the loose carrier, the facing being locked or bolted to the core so that it can expand freely with temperature."')
A('')
A('## 11. Sources')
for s_ in [
 'TIVAR 1000 UHMW-PE ASTM product data sheet (MatWeb copy): https://qcprecision.com/wp-content/uploads/2020/03/UHMW-DS.pdf (specific gravity 0.930, flexural modulus 0.600 GPa, flexural strength 24.1 MPa, tensile strength 40.0 MPa and 2.76 MPa at 65 C, CTE 198 um/m-C, k 0.409 W/m-K, service limit 82.2 C, limiting PV 0.105 MPa m/s, sand slurry abrasion 10 with 1018 steel = 100, dynamic friction 0.12 dry on steel).',
 'Redco UHMW engineering data: https://www.redwoodplastics.com/wp-content/uploads/2010/03/uhmw-engineering-data.pdf (sand slurry relative volumetric abrasion: UHMW-PE 100, carbon steel 160; kinetic friction mild steel on UHMW-PE .12-.20, mild steel on mild steel .25-.35).',
 'Curbell Plastics, Plastic Materials for Friction and Wear Applications, Figure 9 after Budinski 1997 (dry sand rubber wheel wear volume): https://www.curbellplastics.com/wp-content/uploads/2022/11/Friction-and-Wear-White-Paper.pdf (chart, values read by eye; copy in sources/curbell-friction-wear.pdf and page image sources/curbell-10.png).',
 'Lanzerstorfer C., Forsich C., Heim D., Reduction of Wall Friction of Fine Powders by Use of Wall Surface Coatings, Coatings 2021, 11, 427: https://doi.org/10.3390/coatings11040427 (Figure 4 read by eye; copy in sources/lanzerstorfer-2021-wall-friction.pdf and sources/lanz-6.png). Context only: https://www.nature.com/articles/s41598-025-04592-2/tables/6 gives 16.92 deg (coefficient 0.30) for a different silica sand on stainless steel 1.4301.',
 'MatWeb AISI 1018 cold drawn: https://www.matweb.com/search/datasheet_print.aspx?matguid=3a9cc570fbb24d119f08db22a53e2421 (density, Brinell, yield, modulus, k); MatWeb AISI 1018 hot rolled for the CTE of 11.5 um/m-C: https://www.matweb.com/search/datasheet_print.aspx?matguid=e589db903f884e619e18888723fa0ebd',
 'MatWeb 304 annealed sheet: https://matweb.com/search/datasheet_print.aspx?matguid=4b43bf1211e84673bae1b2b81c7a2c01&n=1',
 'MatWeb 6061-T6: https://www.matweb.com/search/datasheet_print.aspx?matguid=b8d536e0b9b54bd7b69e4124d8f1d20a',
 'Online Metals prices fetched Dec 10, 2026: https://www.onlinemetals.com/en/buy/carbon-steel/0-5-x-2-carbon-steel-rectangle-bar-1018-cold-finish/pid/7505 (24 in, 36.35 dollars, 6.9 lb); https://www.onlinemetals.com/en/buy/stainless-steel/0-5-x-2-stainless-rectangle-bar-304-304l/pid/4435 (24 in, 83.27 dollars, 6.9 lb); https://www.onlinemetals.com/en/buy/aluminum/0-5-x-2-aluminum-rectangle-bar-6061--extruded/pid/1168 (24 in, 35.75 dollars, 2.36 lb).',
 'ePlastics UHMW sheet: https://www.eplastics.com/UHMWNAT1-000X24X48 (1.000 x 24 x 48 in, 358.41 dollars for 1-2 sheets).',
 'Garland GAR-DUR bonding: https://garlandmfg.com/uhmw-plastics/bonding/ (epoxy lap shear to cold rolled steel 650-750 psi; clean, roughen, flame-oxidize).',
 'Hillas 3M Scotch-Weld DP460 50 mL: https://www.hillas.com/Categories/Epoxy-Adhesives/3M-Scotch-Weld-Epoxy-Adhesive-DP460-Off-White-50-ml.html (42.09 dollars).',
 'AFT Fasteners M5-0.80 x 20 mm flat socket caps, 100 per package: https://www.aftfasteners.com/m5-0-80x20-mm-fully-threaded-flat-socket-caps-coarse-alloy-zinc-bake-cr-3-100-pkg/ (8.77 dollars).',
 'OKD Polimer, Installing UHMW-PE sheet: https://okdotomasyon.com/en/blog/installing-uhmw-pe-sheet/ (sheet at least 10-12 mm for countersunk bolts, bolt spacing 250-400 mm, one fixed point and slotted holes).',
 'EIA Electric Power Monthly Table 5.6.A: https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_6_a (U.S. industrial 9.52 cents per kWh, September 2026).',
 'Engineering Toolbox, densities of common products: https://www.engineeringtoolbox.com/density-materials-d_1652.html (sand dry 80-100 lb/ft3).',
 'Lateral earth pressure with wall friction (Coulomb, Mayniel): https://en.wikipedia.org/wiki/Lateral_earth_pressure',
 'USGS Mineral Commodity Summaries 2026, net import reliance (2025 estimates): files in runs-dec10/usgs/ (Iron and Steel 13 %, Aluminum 60 %, Chromium 79 %, Silicon, Gallium).']:
    A('- ' + s_)
A('')
import subprocess
hs = subprocess.run("cd " + str(HERE.parent) + " && sha256sum runs_dec10.py RUNS-DEC10-RESULTS.json ../src/PPA-386-spec-v4-dec10.md", shell=True, capture_output=True, text=True).stdout.strip().split('\n')
A('Unchanged files (SHA-256):')
for h in hs: A('- ' + h)
txt = '\n'.join(L) + '\n'
(HERE/'MATERIAL-PHYSICS-RESULTS.md').write_text(txt)
print(len(txt), 'chars')
