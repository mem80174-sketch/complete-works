import json,math,csv,sys,statistics
sys.path.insert(0,'/workspace/legal/09-new-ideas/run-pick5-/scratch'); from docgen import topdf
B='/workspace/legal/09-new-ideas/run-pick5-/bench/'
ND=statistics.NormalDist(); ZA=ND.inv_cdf(0.975); ZB=ND.inv_cdf(0.80)
def nreq(cv,delta): return max(2,math.ceil((ZA+ZB)**2*cv*cv/(delta*delta)))
CVS={'worst':0.10,'mid':0.06,'best':0.03}
SHAPES=['plate','louvered','wavy','offset-strip','round pin','hex pin','elliptical pin','hex honeycomb']
# design inventory: key -> (description, [(test,delta)], count_of_designs, kind)
D=[]
def add(key,desc,tests,count=1,kind='fin coupon'): D.append({'key':key,'desc':desc,'tests':tests,'count':count,'kind':kind})
add('A1','8 plate / pin / honeycomb shapes x 2 gap-wall variants (0.2 mm and 0.5 mm), Al, 100 mm tall, 100 x 100 mm footprint, water',[('B1',0.10),('B2',0.10),('B8',0.10)],16)
add('A2','gyroid lattice x 3 cell sizes and open-cell foam x 3 pore sizes, Al, 100 mm, water (extrapolated correlations: wide window)',[('B5',0.20),('B1',0.20),('B2',0.20)],6)
add('A3','copper copies of the three default shapes (louvered, wavy, elliptical pin), 100 mm, water',[('B1',0.10),('B2',0.10),('B10',0.05)],3)
add('A4','hybrid wall-flow fin, holes 0.2 mm at 10 and 20 % porosity, Al, 100 mm',[('B11',0.10),('B1',0.10)],2)
add('A5','default shapes in dielectric (wavy) and oil (elliptical pin, wavy, plate): Al, 100 mm; separate coupons per fluid family',[('B2',0.10),('B4',0.05)],4)
add('A6','elliptical pin multiplier check: two pin designs (Euler 0.6 and Nusselt 0.9 are ASSUMED), water and oil',[('B4',0.05)],2)
add('A7','tall copies 150 mm and 300 mm, Al and Cu, default water shape',[('B10',0.05),('B1',0.10)],4)
add('A8','real flow-length coupons: 13 L options of the four builds, default water shape, Al',[('B14',0.10),('B3',0.10)],13)
add('A9','aging set: the three fluid defaults, tested at start and after 1,000 h',[('B12',0.10)],3)
add('A10','clogging screen: 3 gaps (0.2, 0.3, 0.5 mm) x 2 particle loads (destructive)',[('B6',0.0)],6)
add('H1','header sets: 3 widths (5, 10, 20 mm) x 2 arrangements (U, Z) x 2 block widths (0.1, 0.45 m)',[('B11',0.10)],12,'header set')
add('S1','wall strips 0.2 mm: Al and Cu x water, dielectric, oil x 3 exposure times (corrosion / erosion)',[('B7',0.0)],18,'strip')
add('R1','reference product supplied by the tester (a thin Cu cold plate of the class compared in section 4 of RESULTS)',[('B13',0.20)],1,'reference')
FIXED={'B6':3,'B7':3}     # practical replicate counts for destructive / screening tests (not power based)
def units(cv,sel=None):
    tot={'fin coupon':0,'header set':0,'strip':0,'reference':0}; detail=[]
    for d in D:
        ns=[]
        for t,dl in d['tests']:
            n=FIXED[t] if t in FIXED else nreq(cv,dl)
            ns.append(n)
        n=max(ns); u=n*d['count']; tot[d['kind']]+=u; detail.append((d['key'],n,d['count'],u,d['kind']))
    return tot,detail
res={k:units(v) for k,v in CVS.items()}
TESTS=[
('B1','Pressure drop against flow for every shape and gap (checks Shah-London and the ASSUMED compact-fin multipliers: louver j 1.7 f 2.2, wavy 1.35 / 1.6, offset 2.0 / 3.5)','A1 A2 A3 A4 A7','water','6 flow points from 0.25 to 2 x design flow','model dP within +/-10 % (+/-20 % for gyroid and foam)'),
('B2','Heat removed at 20 K base-to-inlet for each fluid, shape and pump class (C 2 kPa, M 10 kPa, P 50 kPa)','A1 A2 A3 A5','water, dielectric, oil','3 pump heads x 3 repeats of each','q within +/-10 % of the model value'),
('B3','Fluid temperature rise along the flow length (capacity-rate cap)','A8','water','4 heater powers','outlet-inlet rise within +/-10 % of the model'),
('B4','Elliptical-pin Euler and Nusselt multipliers (0.6 and 0.9 ASSUMED)','A5 A6','oil, water','6 flow points','multipliers within +/-5 %; else the pin rank in RESULTS is re-run'),
('B5','Gyroid and open-cell foam correlations (extrapolated; test before use)','A2','water','6 flow points, 3 sizes each','q and dP within +/-20 %; outside that, drop the mode from the defaults'),
('B6','Gap clogging and strainer mesh with real particles; fouling over time','A10','water, dielectric','3 particle loads x 24 h','dP rise under 20 % at the rated load (screening rule, ASSUMED)'),
('B7','Corrosion and erosion of 0.2 mm walls in water, dielectric and oil','S1','all three','3 exposure times (100, 500, 1,000 h)','wall loss under 10 % of 0.2 mm at 1,000 h (screening rule, ASSUMED)'),
('B8','Pump power against the model (flow times pressure)','A1','water','from the B1 data','within +/-10 %'),
('B9','Orientation and air-bubble sensitivity','A1 (three defaults)','water','4 orientations x 3 repeats','q change under 10 % between orientations'),
('B10','Al against Cu fin efficiency at 100 mm, 150 mm and 300 mm height','A3 A7','water','3 heights x 2 metals','efficiency within +/-5 % of the fin formula'),
('B11','Header and manifold: total pressure split, flow spread across the block, hybrid wall gain against plain fins at 0.5, 1, 2 and 5 kPa; replaces the ASSUMED header K values (1.0 per port, 1.0 regain, 1.0 momentum)','H1 A4','water','4 heads x 2 arrangements','header loss within +/-10 % of the model; spread (worst-channel / mean) within +/-5 %'),
('B12','Repeat each default after 1,000 hours','A9','water, dielectric, oil','before and after','q change under 10 % (screening rule, ASSUMED)'),
('B13','Equal-terms comparison with a named product (the model is an ideal base-to-liquid value): same footprint, flow and head as the product datasheet, G = q / 20 K per footprint','A1 (matching size) R1','water','3 flow points','report ratio ours / reference with spread; no claim unless the interval excludes 1.0'),
('B14','Real flow lengths: the 13 L options of the four builds, default water shape','A8','water','3 pump heads','q(L) / q(0.1 m) within +/-10 % of the model ratios 0.45 to 0.75'),
('B15','Tier ladder spot check: C, M and P heads on each fluid default','A1 A5','water, dielectric, oil','3 heads','the ranking C < M < P holds and each step is within +/-10 %')]
rows=[]
for t in TESTS:
    rows.append(t)
with open(B+'BENCH-TEST-MATRIX-.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['test','question','article sets','fluids','points per unit','pass rule','units needed at mid CV (6 %)'])
    for t in TESTS: 
        ks=[d for d in D if any(x[0]==t[0] for x in d['tests'])]
        u=sum(max([FIXED[x] if x in FIXED else nreq(0.06,dl) for x,dl in d['tests']])*d['count'] for d in ks)
        w.writerow(list(t)+[u])
with open(B+'BENCH-INVENTORY-.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['set','what','kind','designs','tests (window)','replicates/design worst CV10','mid CV6','best CV3','units worst','units mid','units best'])
    for d in D:
        ns=[]
        for cv in (0.10,0.06,0.03): ns.append(max([FIXED[x] if x in FIXED else nreq(cv,dl) for x,dl in d['tests']]))
        w.writerow([d['key'],d['desc'],d['kind'],d['count'],'; '.join('%s +/-%d%%'%(x,round(dl*100)) if dl else '%s (screen)'%x for x,dl in d['tests']),ns[0],ns[1],ns[2],ns[0]*d['count'],ns[1]*d['count'],ns[2]*d['count']])
with open(B+'BENCH-DATASHEET-TEMPLATE-.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['test','unit_id','set','fluid','fluid_inlet_C','flow_L_min','dP_kPa','heater_W','base_T_C','outlet_T_C','q_W_m2_footprint_at_20K','pump_W','operator','date','notes (leaks, bubbles, odd behaviour)'])
st={'units':{k:v[0] for k,v in res.items()},'total':{k:sum(v[0].values()) for k,v in res.items()},'n_tests':len(TESTS),'nreq':{'%s_d%d'%(k,round(d*100)):nreq(c,d) for k,c in CVS.items() for d in (0.05,0.10,0.20)},'z':[ZA,ZB],'n_sets':len(D)}
json.dump(st,open(B+'bench-stats.json','w'),indent=1)
md=['# BENCH-TEST PLAN — standard fin block and the new tiers ( pick 3) — CONTENT, nothing bought, nobody contacted\n']
md.append('Prepared Sat Nov 28, 2026, Pacific time, for **the project**. Ready to hand to a **buyer** or to a **free, trustworthy and secure tester**. **No purchase is made or priced here** (no dollar figures); this is a count of articles and runs.\n')
md.append('**What the tests are for.** The fin model (RESULTS-, RESULTS-) uses ASSUMED compact-fin multipliers, ASSUMED pump classes (C 2 kPa, M 10 kPa, P 50 kPa) and ASSUMED header loss coefficients. These tests replace each ASSUMED number with a measured one, or show it is wrong. Until then every fin number is "model, not measured". project said () that real-world tests cannot be done by the owner alone; a buyer or a trusted free tester does them.\n')
md.append('## 1. How the sample counts were set\n')
md.append('For each article the plan asks: how many identical units must be built and run to tell, with 95 %% confidence and 80 %% power, whether the model is right within a window (a one-sample test of the measured mean against the model value). **n = (z(0.975) + z(0.80))^2 x CV^2 / window^2**, rounded up, at least 2 (z sum = %.3f, squared = %.2f). CV = unit-to-unit spread plus measurement spread, **ASSUMED** at three levels: worst 10 %%, mid 6 %%, best 3 %% (to be replaced by the first measured spread). Windows: +/-10 %% (standard), +/-5 %% (a multiplier we want pinned down), +/-20 %% (extrapolated gyroid / foam, and the product comparison). Destructive or screening tests (B6, B7) use a practical **n = 3** per condition, not a power count.\n'%(ZA+ZB,(ZA+ZB)**2))
md.append('| Window | n at CV 10 %% | n at CV 6 %% | n at CV 3 %% |\n|---|---|---|---|')
for d in (0.05,0.10,0.20): md.append('| +/-%d %% | %d | %d | %d |'%(round(d*100),nreq(0.10,d),nreq(0.06,d),nreq(0.03,d)))
md.append('\n## 2. Article inventory (what must be built)\n')
md.append('| Set | What | Designs | Test windows | Replicates per design (CV 10 / 6 / 3 %) | Units (worst / mid / best) |\n|---|---|---|---|---|---|')
for d in D:
    ns=[max([FIXED[x] if x in FIXED else nreq(cv,dl) for x,dl in d['tests']]) for cv in (0.10,0.06,0.03)]
    md.append('| %s | %s | %d | %s | %d / %d / %d | %d / %d / %d |'%(d['key'],d['desc'],d['count'],'; '.join('%s +/-%d%%'%(x,round(dl*100)) if dl else '%s screen'%x for x,dl in d['tests']),ns[0],ns[1],ns[2],ns[0]*d['count'],ns[1]*d['count'],ns[2]*d['count']))
T=lambda k:res[k][0]
md.append('\n**Totals (units to build; units shared by several tests are counted once, at the highest replicate count any test needs):**\n')
md.append('| Case | Fin coupons | Header sets | Wall strips | Reference products (tester supplies) | All units |\n|---|---|---|---|---|---|')
for k in ('worst','mid','best'): md.append('| %s (CV %d %%) | %d | %d | %d | %d | %d |'%(k,round(CVS[k]*100),T(k)['fin coupon'],T(k)['header set'],T(k)['strip'],T(k)['reference'],sum(T(k).values())))
md.append('\n## 3. The 15 tests (B1 to B12 from , plus B13 to B15 new)\n')
md.append('| ID | Question | Article sets | Fluids | Points per unit | Pass rule (ASSUMED windows) |\n|---|---|---|---|---|---|')
for t in TESTS: md.append('| %s | %s | %s | %s | %s | %s |'%t)
md.append('\n## 4. Run order (cheapest information first)\n')
md.append('1. **B1 + B8** on the 16 plate / pin / honeycomb coupons (water): pressure drop and pump power. If the louver, wavy and offset multipliers fail by more than 20 %, stop and re-run the shape ranking before building anything else.\n2. **B2 + B15** on the same coupons: heat at 20 K at three heads. This is the central number for C, M and P.\n3. **B4** (elliptical pin) in oil and water: the oil default depends on it.\n4. **B11** headers and the hybrid wall: this decides whether the hybrid mode keeps its flag or is dropped (the model says the gain exists only below about 1 kPa).\n5. **B14 + B3** real flow-length coupons: tells which L options are real.\n6. **B5** gyroid and foam; **B10** tall and copper; **B13** product comparison.\n7. Long tests last: **B6, B7, B9, B12**.\n')
md.append('## 5. Measurements and instruments (classes ASSUMED, to be replaced by the tester\'s calibrated values)\n')
md.append('Flow: calibrated meter, about 1-2 % of reading. Differential pressure: transducer across the inlet and outlet ports of the block, about 0.5 % of full scale; separate taps on the header and across the fin field for B11. Temperature: RTD or fine thermocouples in the base (at least 4 sites) and at inlet and outlet, about 0.2 K. Heater: electric heater of the footprint size on the base with a copper spreader; heater power by a power meter, about 0.5 %. Steady state = base temperature drift under 0.1 K per minute for 5 minutes. Record every run on `BENCH-DATASHEET-TEMPLATE-.csv`. Safety: pressure test every unit to 1.5 x the highest head before use; follow the fluid\'s own safety sheet; this plan adds no safety claim.\n')
md.append('## 6. What a tester must be, and what is shared\n')
md.append('**A buyer or a free, trustworthy, secure tester.** Before any design file is handed over, project and counsel (counsel intake is Dec 7) decide: (1) a written agreement on confidentiality, ownership of any new result and who may publish; (2) that the tester returns raw data, not only a summary; (3) that no unit is kept, copied or reverse-engineered beyond the test; (4) whether the test should wait until the relevant provisional is filed (a disclosure to a tester before filing can start the one-year US clock and lose foreign rights). **Nothing in this plan contacts anyone.**\n')
md.append('**Share only:** the mode ID, fin geometry (shape, gap, wall, height, flow length), fluid, pump head, and the measurement list above. **Never share:** any sealed, secret, military or nuclear item; the Syldrun control layer; making methods held as trade secrets. The bench units are plain fin coupons and headers, which need none of these.\n')
md.append('## 7. What each result changes\n')
md.append('Pass: the number moves from "model" to "measured within the window" and the mode stays in the ladder. Fail: the mode is re-ranked with the measured multiplier (the simulator takes the measured value) and any filed or draft sentence that quotes the model number is reworded as an example. A measured number never raises or lowers a tier on its own: C < M < P stays by pump class.\n')
open(B+'BENCH-TEST-PLAN-.md','w').write('\n'.join(md))
topdf(B+'BENCH-TEST-PLAN-.md')
print(st)
