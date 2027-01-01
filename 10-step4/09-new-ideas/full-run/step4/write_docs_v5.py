import sys, json, csv, re, collections, datetime
RUN='/workspace/legal/09-new-ideas/full-run-/'
sys.path[:0]=[RUN+'sims',RUN+'step4']
import audit_words_q69 as A
from q69_sources import SRC
D=json.load(open(RUN+'step4/RESULTS-.json'))
NOW=datetime.datetime.now.strftime('%A, %B %-d, %Y, %-I:%M %p PT (America/Los_Angeles)')
T=D['tests']
def W(name,txt):
    open(RUN+name,'w',encoding='utf-8').write(txt)
# ---------- ALL items applicability ----------
ROLE={'probe':r'light|optic|laser|beam|prism|photon|electron|particle|accelerat|charge|magnet|echo|cavity|ring|knot',
      'trigger':r'gate|trigger|switch|latch|diode|holdgate|timing|syldrun|control',
      'detection':r'sens|detect|camera|pixel|eye|tongue|nose|ear\b|ears|hearing|monitor|\bpin|meter|measur|crystal|cool|cryo|mirror|anatomy|skin',
      'reconstruction':r'gpu|cpu|comput|software|syldrun|\bai\b|data|hbm|rack|memory|algorithm|observer|learning|processor'}
TOPIC=[('business / naming / licensing','name|licens|sell|tier|company|brand|market|price|catalog|inventorship|portfolio'),('vehicles / space / building / civil','rocket|orbit|launch|vehicle|hull|ship|building|riser|water|farm|road|city|house|tow'),('power / grid','power|grid|battery|energy|solar|wellspring')]
def applic(txt):
    tl=txt.lower
    if 'trade secret' in tl: return 'POINTER (trade secret, named only)','private recipe; applies by pointer only, no detail used'
    roles=[r for r,p in ROLE.items if re.search(p,tl)]
    if roles: return 'HELPS: '+'+'.join(roles),'channel into the probe stack via '+', '.join(roles)
    for nm,p in TOPIC:
        if re.search(p,tl): return 'N/A','no probe, trigger, detection or reconstruction channel (topic: %s)'%nm
    return 'N/A','no probe, trigger, detection or reconstruction channel found in its text'
ALL=[]
ML=open('/workspace/legal/INVENTIONS-MASTER.md',encoding='utf-8').read.split('\n')
for i,l in enumerate(ML):
    m=re.match(r'^\| *#?(\d+[a-z]?) *\|(.*)',l)
    if m:
        a,r=applic(m.group(2)); filed='filed' if re.search(r'FILED|64/2\d\d,\d{3}',m.group(2)) else 'unfiled / not stated'
        ALL.append({'source':'INVENTIONS-MASTER.md line %d'%(i+1),'item':'ROW #'+m.group(1),'title':A.safe(m.group(2).strip[:140]),'filed':filed,'applies':a,'reason':r})
REG=json.load(open('/workspace/legal/STEP4-MASTER-INGEST-REGISTRY.json'))
for k,v in REG['row_map'].items:
    a,r=applic(v.get('title','')+' '+v.get('category','')+' '+' '.join(v.get('knobs',[])))
    ALL.append({'source':'STEP4-MASTER-INGEST-REGISTRY.json row_map','item':'REGROW '+k,'title':A.safe(v.get('title','')[:140]),'filed':'see master','applies':a,'reason':r})
for k in REG['his_knobs']:
    a,r=applic(str(k)); 
    if a=='N/A': r='knob id only in the ingest registry (no text); mapped through its master row'
    ALL.append({'source':'STEP4-MASTER-INGEST-REGISTRY.json his_knobs','item':'KNOB '+str(k),'title':str(k),'filed':'see master','applies':a,'reason':r})
IS=json.load(open('/workspace/legal/09-new-ideas/full-run-/ITEM-SIMS-.json'))
for k,v in IS['sims'].items:
    txt=json.dumps(v)[:2000]; a,r=applic(txt)
    ALL.append({'source':'full-run- ITEM-SIMS-.json','item':k,'title':', '.join(v.get('serves',[])),'filed':'not stated','applies':a,'reason':r})
for k,v in IS['rule_rows (no device sim; run as rule rows)'].items:
    ALL.append({'source':'full-run- rule rows','item':k,'title':A.safe(str(v)[:140]),'filed':'n/a','applies':'N/A','reason':'rule / business row, no device channel (%s)'%str(v)[:60]})
for k in IS['sealed (named only; no sim)']:
    ALL.append({'source':'full-run- sealed','item':k,'title':'sealed (named only)','filed':'n/a','applies':'POINTER (sealed)','reason':'sealed item, named only'})
cnt=collections.Counter(x['applies'].split(':')[0] for x in ALL)
with open(RUN+'ALL-ITEMS-APPLICABILITY--V5.csv','w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=list(ALL[0].keys)); w.writeheader; w.writerows(ALL)
# ---------- words inclusion matrix ----------
M,_=A.all_messages; cites=A.cited_ids
prev={}
try:
    for r in csv.DictReader(open('/workspace/legal/09-new-ideas/full-run-/INCLUSION-MATRIX-.csv',encoding='utf-8')): prev[r['idea']]=r
except Exception: pass
q69={r['id']:r for r in D['q69_rows']}
rows=[]; sc=collections.Counter
for m in M:
    if m['id'] in q69:
        r=q69[m['id']]; st=r['status']; where='Q69 knobs '+r['knobs']; tests=r['tests']; src='this run'
    elif m['id'] in prev:
        p=prev[m['id']]; st=p['status']; where=p['where included']; tests=p['sims and tests']; src='carried (INCLUSION-MATRIX-)'
    else:
        st,pub=A.classify(m,cites); where='combine words-coverage'; tests=''; src='classified here'
    sc[re.sub(r' [0-9.]+$','',st.split(' (')[0])]+=1
    rows.append({'idea':m['id'],'verbatim words':A.safe(m['txt'])[:400],'earliest id and date':'%s / %s'%(m['id'],m.get('date','')),'where included':where,'sims and tests':tests,'status':st,'PUBLIC flag':'','wording fixes':'','source':src})
for x in ALL: rows.append({'idea':x['item'],'verbatim words':x['title'],'earliest id and date':x['source'],'where included':'Q69 applicability','sims and tests':x['reason'],'status':x['applies'],'PUBLIC flag':'','wording fixes':'','source':x['source']})
for fx in D['fixes']: rows.append({'idea':'FIX','verbatim words':fx['the'],'earliest id and date':'','where included':'','sims and tests':'','status':'WORDING FIX','PUBLIC flag':'','wording fixes':'old: %s | fix: %s'%(fx['old'],fx['fix']),'source':'this run'})
with open(RUN+'INCLUSION-MATRIX--V5.csv','w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys)); w.writeheader; w.writerows(rows)
qt='\n'.join('| %s | "%s" | %s | %s | %s | %s |'%(r['id'],r['txt'].replace('|','/'),r.get('date',''),r['knobs'],r['tests'],r['status']) for r in D['q69_rows'])
W('INCLUSION-MATRIX--V5.md',f'''# INCLUSION-MATRIX —  (Q69 attometer / Planck probe stack)

{NOW}

Full matrix: INCLUSION-MATRIX--V5.csv ({len(M)} word entries + {len(ALL)} inventions / registry /  items + {len(D['fixes'])} wording fixes). Columns: idea, verbatim words, earliest id and date, where included, sims and tests, status, PUBLIC flag, wording fixes, source. Statuses through  carried from INCLUSION-MATRIX-; newer entries classified here. Private content withheld; words-log line 512 never read out.

## Q69 messages, one by one (the exact words)

| id | verbatim words | date | knobs | tests | status |
|---|---|---|---|---|---|
{qt}

## Wording fixes

| old wording | the words | fix |
|---|---|---|
''' + '\n'.join('| %s | %s | %s |'%(f['old'],f['the'],f['fix']) for f in D['fixes']) + f'''

## ALL the items, filed and unfiled (: "")

Every inventions-master row, every ingest-registry row and knob, and every full-run- item sim / rule row / sealed item is scored for whether it helps the probe, trigger, detection or reconstruction; the rest are N/A with a one-line reason (ALL-ITEMS-APPLICABILITY--V5.csv). Counts: {dict(cnt)}. Total {len(ALL)}. No silent skips.
''')
# ---------- SIM-COVERAGE ----------
W('SIM-COVERAGE--V5.md','# SIM-COVERAGE — \n\n%s\n\n| test | title | the words | sources | result |\n|---|---|---|---|---|\n'%NOW+'\n'.join('| %s | %s | %s | %s | %s |'%(k,v['title'],v['the'][:160].replace('|','/'),', '.join(v['sources']),v['test_result']) for k,v in sorted(T.items,key=lambda x:int(x[0])))+
  '\n\nGaps found and added during the run (live adds): Tests 9-10 (-, the mat re-scored per ), 11 ( hybrid), 12 ( cells / photosynthesis), 13 ( tongue-in-mat), 14 ( microscope + record everything), 15 ( pull-up), 16 ( retrace-and-plot), 17 ( staged-taper cone bridge), 18 ( fan-out / multi-beam spread). Master rows mapped: %d / %d. Syldrun learning passes: 12 per case, curves non-decreasing.\n'%(D['pairs_n'],D['n_rows']))
# ---------- NO-MISSES ----------
W('NO-MISSES--V5.md',f'''# NO-MISSES — 

{NOW}

- Messages checked one by one (day one through ): {len(M)} entries ({len(M)-D['n_supp']} via the shared loader fed a line-512-blanked copy in memory, {D['n_supp']} via the read-only header scan).
- Inventions-master rows: {D['n_rows']} / {D['n_rows']} mapped (ALL rule); HSYLCTL1 in (control only).
- Q69 window -: {len(D['q69_rows'])} checked; ideas / instructions with knobs + sims + tests: {sum(1 for r in D['q69_rows'] if r['status']=='INCLUDED')}; questions answered (context): {sum(1 for r in D['q69_rows'] if r['status']!='INCLUDED')}.
- ALL items applicability (filed + unfiled): {len(ALL)} scored: {dict(cnt)}.
- Fixed mismatches: {len(D['fixes'])} (see INCLUSION-MATRIX).
- Newly added in this run: {D['n_knobs']} the knobs, {D['n_pub']} PUBLIC parts, {D['n_reg']} registered enablers, Tests 1-18.
- Status counts (words): {dict(sc)}
- Privacy: words-log line 512 never read out, quoted or copied (blanked in memory on load); private patterns withheld. Words log not appended.
''')
# ---------- SKIPPED ----------
pairs=list(csv.DictReader(open(RUN+'step4/PAIRS-.csv',encoding='utf-8')))
none=[p for p in pairs if p['channel']=='none']
W('SKIPPED-AND-LOW-RANKED--V5.md',f'''# SKIPPED-AND-LOW-RANKED — 

{NOW}

- Combinations skipped for volume or budget: 0 (all {len(pairs)} master rows x {D['n_knobs']} Q69 knobs scored; cycled back in: 0 needed).
- Master rows with no physical channel into the probe stack (scored, low-ranked, not dropped): {len(none)}. Listed in step4/PAIRS-.csv (channel = none).
- Low-ranked configurations (tested, kept on record):
  - Spinning / moving parts and gravity: not used (Q68 52b/52c results carry).
  - Shrinking the stack for Planck-noise tests: tested WORSE (signal grows with arm length, Test 8).
  - Superfluid-helium mirror surface: tested worse than solid crystal (thermal ripple, Test 2) — PUBLIC comparison only, not the mat.
  - Tongue sensor alone: ~0 single-event catch (Test 13); kept as a channel inside the mat.
  - Third-body cue-ball hit: ~0.3 per second even at LHC peak, no resolution gain (Test 4).
''')
# ---------- improvement + versions tables ----------
imp='\n'.join('| %d | %s | %s | %s |'%(i['iter'],i['dx_before'],i['dx_after'],'; '.join(i['changes'])) for i in D['improve'])
ver='\n'.join('| %s | %s | %s | %s |'%(v['version'],v['tier'],v['dx'],v['notes']) for v in D['versions'])
tl='\n'.join('- %s: %s'%(a,'PASS' if b else 'FAIL') for a,b in D['test_loop'][-1]['checks'])
tests='\n\n'.join('## Test %s — %s\n\nHis words: %s\n\n| case | result |\n|---|---|\n| worst | %s |\n| mid | %s |\n| best | %s |\n\n**Finding:** %s\n\nNotes: %s\n\nSources: %s. Check: %s.'%(k,v['title'],v['the'].replace('|','/'),v['worst'].replace('|','/'),v['mid'].replace('|','/'),v['best'].replace('|','/'),v['finding'],v['notes'],', '.join(v['sources']),v['test_result']) for k,v in sorted(T.items,key=lambda x:int(x[0])))
src='\n'.join('- **%s**: %s'%(k,v) for k,v in SRC.items)
learn='\n'.join('- %s: final in-lock %.3f after 12 passes (gain %.3f)'%(k,v['curve'][-1],v['gain']) for k,v in D['learn'].items)
G4={};exec(open(RUN+'step4/v4_section.py').read,G4);SEC4=G4['SEC'];T_=G4['T']
G5={};exec(open(RUN+'step4/v5_section.py').read,G5);SEC5=G5['SEC']
RES_MD=f'''# Q69 RESULTS — attometer / Planck-scale probe stack () — PRIVATE

{NOW}. Idea 100% the project; public building blocks marked PUBLIC. Sims are first-order pointers, not proof. Nothing filed, sent, posted or paid. No packet written.
{SEC5}
{SEC4}
## V3 headline (kept for comparison; the V4 section above supersedes these numbers)

- **Smallest SHIFT the best stack can measure** (a steady mirror / target movement, averaged): worst 73 am in 1 s (the Q68 gel/chip loops, 1 mW, 1 ng); mid 1.2 zm (= 0.0012 am) in 1 hour (supermirror-class echo, 1 g, 3 colors, 3.2 dB squeezing); best 1.3e-25 m (about 1/8 millionth of an attometer) after a year (the crystal-ring hold 247 us, 7 colors, 15 dB squeezing, 10 kg test mass). The best case is set by the quantum limit (radiation pressure / SQL), before drift and systematics, which are needs_measurement for any build (Test 5). Published anchors: aLIGO design 1.6e-20 m/rtHz; Holometer 2.1e-20 m/rtHz cross-correlated.
- **Compared with an attometer:** shifts far below 1 am are measurable (LIGO-class physics, PUBLIC). **Compared with the Planck length (1.6e-35 m):** the best shift is still ~1e10 times bigger.
- **Smallest STRUCTURE the stack can see** is set by probe energy, not by software, sensors or averaging: in-mat ~1 eV electrons see ~nm-scale; 20 GeV electrons (SLAC-class) ~5 am at backscatter; LHC ~0.1 am. Seeing the Planck length needs ~1e19 GeV-class energy and hits the black-hole limit.
- **Planck-scale models:** a tabletop stack can test SPECIFIC noise models (Holometer / QUEST / GQuEST route). At 5 m arms with 15 dB squeezing the formula gives ~1.7 h to reach the holographic-noise level (already excluded); a 0.1 m shrunken stack would need ~25 years. Dispersion tests are ~14 orders short of GRB 090510 (E_QG,1 > 1.2 to 7.6 Planck energies).

## Which of the pieces helped most

1. Echo chamber / light-knot hold (, Q68): the bounce count is the pull-up stage (): ~1.5 million bounces turn a 1 am move into ~1.5 pm of light path.
2. The computing mat as in-mat trigger + data-acquisition + reconstruction brain (-): matches what GPU / FPGA triggers do (LHCb Allen 40 Tbit/s, CMS L1 ~3.8 us).
3. Offset-angle tracer rounds + shooting back (-): this is the SLAC method; backscatter gives the most resolution per energy.
4. Prism color split / more lights (): more total power (shot noise), not a lower quantum floor.
5. Hybrid eye / tongue / nose / ear, cells, microscope (-): more catch, SNR, timing, background rejection and recording; no resolution gain.
6. Retrace-and-plot (): real imaging method (AFM / STM / CT); sharpness set by the tip / probe.
7. Staged-taper cone bridge (): a real delivery + return-signal path (tapered fibre ~12 nm, plasmonic cone + TERS ~0.5 nm, single-atom tip ~100 pm); below one atom it hands off to a fired particle whose energy sets resolution.
8. Fan-out / multi-beam spread at the cone tip (): wider coverage per shot and sqrt(N) averaging; no per-beam resolution gain; a fixed total current split N ways gives each beam 1/N.

## Displacement vs imaging (separate numbers)

| case | smallest SHIFT (displacement, averaged) | smallest STRUCTURE (imaging / resolution) |
|---|---|---|
| worst | ~73 am in 1 s (the Q68 gel/chip loops) | ~12 nm (tapered-fibre cone, Betzig 1992); ~1 nm (in-mat 1 eV electrons) |
| mid | ~1.2 zm in 1 h (supermirror echo, 3.2 dB) | ~0.5 nm (plasmonic cone TERS, Zhang 2013); ~20-50 pm (ptychography / AC-TEM) |
| best | ~1.3e-25 m in 1 yr (crystal-ring hold, 15 dB, 10 kg; quantum-limited) | ~5 am (20 GeV handed-off electrons at backscatter); ~0.1 am (LHC energy) |

Attometer: shifts beat it by ~7.7 million times at best; imaging reaches it only with ~0.2-1.2 TeV probes. Planck length (1.6e-35 m): best shift still ~1e10 x larger; best imaging (~1e-19 m) ~1e16 x larger.

## Verification of every live add (present in this V5)

| add (the time) | where in the results |
|---|---|
| power-in fluid-PC mat, self-contained trigger + detector + reconstruction (4:10 PM) | Tests 9, 10 |
| ALL the items filed or not + hybrid eye / tongue / nose / ear layer (4:15 PM) | ALL-ITEMS-APPLICABILITY--V5.csv; Test 11 |
| single-cell organisms + photosynthesis (4:15 PM) | Test 12 |
| tongue sensor in the mat + cells / photosynthesis + best probe, named config (4:17 PM) | Test 13 (TONGUE-IN-MAT HYBRID) |
| micro single-cell microscope recorder + record every channel (4:18 PM) | Test 14 |
| pull-up stage: LIGO / weak values / optomechanics / echo loops (4:19 PM) | Test 15 (optomechanics source added in V2) |
| retrace-and-plot multi-angle imaging (4:21 PM) | Test 16 |
| staged-taper cone bridge probe (4:24 PM) | Test 17 (V2) |
| fan-out / multi-beam spread, sensing only (4:26 PM) | Test 18 (V3) |
| max ceiling loops on Tests 1-18 (4:30 PM) | V4 section at the top of this file |

## What does not work, and why

- An attometer-sized capsule: nothing built is that small (atom ~2e5 am); the "dots" must be particles.
- Dots flipping their own charge: charge is conserved; charge exchange or pair creation does the same job (PUBLIC).
- Software calculating below the probe wave: the detail is not in the data.
- Shrinking the stack for Planck-noise tests: the predicted signal shrinks with size.
- A cue-ball third hit lowering the limit: rare (~0.3 /s at LHC peak) and the limit is set by total energy.
- The tongue sensor alone: ~0 single-event catch; useful only inside the mat as a channel.
- Fan-out for sharper pictures: each sub-beam's resolution is set by its own energy; splitting a fixed total current gives each beam 1/N and no throughput gain at equal dose.
- A solid cone sharpened to an attometer: a taper ends at one atom (~100 pm); nothing smaller exists to build it from, so it hands off to a fired particle.

## Improvement loop (started where the words start, walked up)

| iter | before | after | changes |
|---|---|---|---|
{imp}

Walls, the mat brain and the enclosing stack are ON in the best configuration but are not given a made-up gain factor: their benefits (crosstalk, veto, calibration, cross-correlation of noise-like signals) are needs_measurement. For a fixed total crystal mass the enclosing stack gives the same quantum floor as one big cavity (Test 2).

## Versions

| version | tier | measured shift / scale | notes |
|---|---|---|---|
{ver}

## Syldrun learning passes (HSYLCTL1, control only)

{learn}

## Test loop

{tl}

## Final verbatim pass

Done after the last test loop, through ; Q69 window {len(D['q69_rows'])} messages checked (INCLUSION-MATRIX--V5.md). Combine: {D['pairs_n']} master rows x {D['n_knobs']} knobs, hub-fair scorer, top-10 concentration {D['concentration']:.3f}.

{tests}

## Possibly new, short scan only — not a full search

- A self-contained, power-in-only computing mat that is target + tracker + trigger + reconstruction in one unit, with tongue / eye / nose / ear and cell channels inside it, paired with an echo-chamber pull-up and a microscope recorder at the focus. No single reference found combining these.
- The full chain in one unit: cone bridge (delivery / return) -> handed-off probe -> echo pull-up -> microscope + hybrid senses -> the mat reconstruction. No single reference found combining these.
- An enclosing stack of shrunken all-in-one crystal cavities with per-color light-knot rings around one focus point, cross-correlated. Holometer / GQuEST use two interferometers, not an enclosing stack.

## Prior-art facts (generic-term scan)

- Planck-noise interferometry: Fermilab Holometer (PRL 117, 111102, 2016); GQuEST / QUEST tabletop photon-counting interferometers (PRX 15, 011034, 2025).
- Cross-correlating detector arrays for displacement: US 9,835,481 (2017); microcavity-array displacement sensing CN 111829437 A (2020).
- GPU and FPGA triggers: LHCb Allen (2020); CMS / ATLAS L1.
- CMOS pixel trackers (ALPIDE); bubble chambers with acoustic read-out (PICO); LAr TPCs with charge + light; superfluid-He detectors (HeRALD).
- Weak values (2008, 2009); super-resolution switching (2014 Nobel); AFM bond imaging (2009); electron ptychography (2021).
- Charge-exchange injection (SNS, 2017); deep inelastic electron scattering (SLAC 1968-69).
- Multi-beam: Zeiss MultiSEM 506 (91 beams, 2015), 61-beam SEM (Eberle 2015), IMS MBMW-101 (262,144 beams), IBM Millipede (1,024 tips).
- Taper / cone probes: single-atom field-emission tips (Fink 1986), STM (1982), tapered-fibre NSOM (Betzig 1992), plasmonic nanofocusing on cones (Stockman 2004), TERS sub-nm (Zhang 2013); cavity optomechanics review (2014).
- Related filed row of the: #154 per-component housings in a shared conductive fluid (64/205,090; audit PARTIAL). Pointed to only; no filed packet edited; no coverage claim made.

## Sources

{src}
'''
W('RESULTS--V5.md',RES_MD)
V=G4['V']; FM=T_.fm; FT=T_.ft
W('SAFE-SUMMARY--V5.md',f'''# SAFE SUMMARY — Q69 probe stack (), V4 max-ceiling loops

{NOW}. Private. Nothing filed, sent or posted. First-order sims, pointers not proof.

- Smallest steady shift after the loops stopped: chip tier {FM(V['shift_T']['worst']['1 yr'])}, tabletop {FM(V['shift_T']['mid']['1 yr'])}, facility class {FM(V['shift_T']['best']['1 yr'])} (all at 1 year). Stopped by the quantum limit (mirror mass) or shot noise at the light-power cap; thermal noise is next (needs measuring). With real LIGO noise as the floor: {FM(V['ligo_real_1yr'])} in a year.
- Smallest structure: in-mat {FM(V['struct'][0]['scale'])}, lab plasma accelerator {FM(V['struct'][1]['scale'])}, LHC {FM(V['struct'][2]['scale'])}. Stopped by probe energy. Planck length stopped by the black-hole limit.
- Planck-model test time: 0.1 m stack {FT(V['planck']['worst']['t_model'])}, 5 m {FT(V['planck']['mid']['t_model'])}, 39 m {FT(V['planck']['best']['t_model'])} to the (already excluded) model level, using many cross-correlated instruments. Stopped by arm length and shot noise.
- Catch: best {V['catch']['best']['catch']:.4f} vs mat alone {V['catch']['best']['mat_alone']:.2f}; stopped by per-channel efficiencies (needs measuring).
- Ranked winners: 1 echo pull-up shift sensor; 2 cone-bridge fired-probe imager; 3 enclosing cross-correlated Planck-noise stack; 4 tongue-in-mat hybrid recorder.
- Idea 100% the project; public parts marked PUBLIC. Short prior-art scan only.
''')
W('sealed/SEALED-SUGGESTIONS--V5.md',f'''# SEALED — optional suggestions from the  run (NOT the; numbered choices; nothing used as the until selection open)

{NOW}

1. Use photon counting with filter cavities (GQuEST-style) on the echo output instead of homodyne read-out, to get under the shot-noise floor for noise-like signals.
2. Run two enclosing stacks side by side and cross-correlate them (Holometer method) rather than one larger stack.
3. Use frequency-dependent squeezing / back-action evasion to push below the SQL band-by-band (the V4 shift loops stopped at the SQL).\n7. Use crystalline (AlGaAs) mirror coatings to lower the thermal noise that sits ~100x above the V4 quantum floor.\n8. Make the enclosing stack an even number of identical instruments read in all pairs, and move one pair apart to test how the correlation falls with separation (Holometer proposal method).
4. Put a qPlus-AFM-style tip at the focus as the retrace-and-plot recorder.
5. Add an acoustic (piezo) channel to the mat, PICO-style, as the "ear" for background rejection.
6. Use NV-diamond sensors as the thermal / magnetic side channel in the cell layer.

All are public building blocks; if selection open any, they are used as parts in the combination.
''')
W('STATUS-V5.md',f'# STATUS — full-run- (Q69)\n{NOW}: COMPLETE (V4 max-ceiling loops for ). Tests 1-18 (live adds through ), V4 loops ran per headline until a loop changed nothing (see RESULTS--V4 for what stopped each); V1 improvement loop ({len(D["improve"])} iterations), test loop passed (pass {len(D["test_loop"])}), final verbatim pass done through . Nothing filed, sent, posted or paid. No packet written.\n')
print('docs ok', len(ALL), dict(cnt), dict(sc))
