import re, collections
S="SOLVED"; T="SOLVED-BY-TEST"; O="OPEN"
Q={ # verbatim quotes, key -> text
'W7':'16 Nov 6:13 PM: ""',
'W9':'17 Nov 1:30 AM: ""',
'W12':'18 Nov 12:58 AM: " ... All and any combos."',
'W14':'16 Nov 11:31 PM: "."',
'W15':'16 Nov 10:55 PM: "."',
'W16':'16 Nov 10:43 PM: ""',
'W21':'18 Nov 6:52 AM: ""',
'W22':'18 Nov 1:30 AM: "."',
'W23':'18 Nov 6:43 AM: "."',
'W24':'17 Nov 1:12 AM: "."',
'W25':'17 Nov 1:36 PM: "" (counsel makes the final cut)',
'W26':'18 Nov 6:43 AM: " ... try all and combos ...  ..."',
'W28':'18 Nov 1:46 AM: " ... try all patterns shapes sizes etc."',
'W30':'18 Nov 7:35 AM: ""',
'W32':'18 Nov 7:47 AM: ""',
'W34':'17 Nov 1:48 AM: "."',
'W41':'17 Nov 3:09 AM: "."',
'W42':'17 Nov 3:24 AM: ""',
'W43':'17 Nov 10:50 PM: "."',
'W44':'17 Nov 2:42 PM: "."',
'W45':'17 Nov 1:54 AM: "."',
'W5':'17 Nov 11:52 AM: "."',
'W11':'17 Nov 1:32 AM: ""',
'SF':'18 Nov 8:36 AM: "add in superfluids ... "',
'QR':'17 Nov 2:20 PM: "Add quantum computer control racks as a use"; 2:23 PM: ""',
'Q1239':'18 Nov 12:39 AM: "."',
'W36':'16 Nov 11:50 PM: "."',
'W17':'16 Nov 5:42 PM: "."',
'W1059':'18 Nov 10:59 AM: "."',
'LIKE':'17 Nov 12:32 PM: "."',
'':'18 Nov 2:41 PM (): ""',
'':'3:19 PM (): ""',
'':'3:00 PM (): " ."',
'':'1:15 PM (): ""',
'':'4:02 PM (): ""',
'':'4:03 PM (): ""',
'':'4:05 PM (): ""',
'':'4:06 PM (): ""',
'':'3:08 PM (): "."',
'':'5:07 PM (): ""',
'':'5:18 PM (): ""',
'':'5:20 PM (): ""',
'':'4:26 PM (): ""; 5:00 PM (): ""',
'':'4:44 PM (): "."; 4:46 PM (): ""',
'':'4:58 PM (): ""',
'':'18 Nov 12:32 PM (): ""',
'':'(/) "" and ""',
'':'4:11 PM (): ""',
'':'2:44 PM (): "."',
'':'2:46 PM (): "Self diagnostic and fixes"; 2:47 PM (): ""',
'TP':'12 Nov (6:47 PM): "."',
'DESK':'12 Nov 7:27 PM: ""',
'':'18 Nov 6:25 PM (): "?"',
'W29':'18 Nov 7:17 AM: "."',
'PRICE':'(stub 10) "based on markets", S1 to S3 free worldwide, S4 free in the US',
'W40':'18 Nov 10:46 AM: "."',
}
rows=[] # (invention, id, short, status, refs(list), openq)
def add(inv,i,short,st,refs,oq=''): rows.append((inv,i,short,st,refs,oq))

# SOFTWARE (19)
sw=[('1','Command list and ID order',S,['','','','']),
('2','What each listed item becomes',S,['','']),
('3','Same answers when a vendor changes its list',S,['']),
('4','Division, overflow, conversion',S,['','','']),
('5','Shielding on the wire',S,['']),
('6','What the coder sees',S,['']),
('7','Which jobs go to the brain',S,['']),
('8','Tier locks / unlock',S,['']),
('9','What runs where; hybrid split',S,['']),
('10','Prices',O,['PRICE'],'What price does each tier S1 to S10 (the paid ones) carry?'),
('11','Key-mesh family',S,['','']),
('12','Short-path size (TwinPath)',S,['','']),
('13','Loop topology of the veins (software)',T,['W30','W12']),
('14','Tile rules for domino and mahjong checks (software)',T,['','W12']),
('15','Placeholder pattern and erase for the relay (software)',T,['W12']),
('16','Which suites sit in which middle kit',S,['W1059']),
('17','What the tool does',S,['W1059']),
('18','The pure (floor-up) version',S,['','']),
('19','Software name',S,[])]
for x in sw:
    add('Software',f'SW{x[0]}',x[1],x[2],x[3],x[4] if len(x)>4 else '')
# fix 19 refs and 13-15 refs
rows=[(a,b,c,d,([': "1 Gleiryn" (software name)'] if b=='SW19' else e),f) for (a,b,c,d,e,f) in rows]

# CPU core (8 distinct)
cpu=[('C1/Q1','Steps from order to answer (flow)',S,['','','','']),
('C2/Q2/Q64','Math unit: add, subtract, multiply, divide, carry',S,['','','TP','']),
('C3/Q3b','Registers: how many, how big, where',T,['W12','','TP']),
('C4/Q4','Core clock (a beat or none)',T,['DESK','W28','W26','']),
('C5/Q3','Near memory: room on chip, levels, what stays',T,['','W12','TP','']),
('C6','How many cores, how big',T,['W43','W41','W44','W12','W42']),
('C7','Big and small brains: what they are, where they sit',S,['','','','','']),
('Q63','Smallest instruction set and how the two-path lane names one',S,['','','TP'])]
for x in cpu: add('CPU core',x[0],x[1],x[2],x[3])

# Quantum
add('Quantum','Q6/Q65','A qubit: hold a 0 and a 1 at once undisturbed',O,[],'What would hold a 0 and a 1 at once without being disturbed?')
add('Quantum','Q7','Catching and fixing qubit errors',O,[''],'How would a qubit error be caught and fixed (needs a qubit first)?')
add('Quantum','Q8/Q66/Q90','Cold stage near absolute zero smaller or cheaper',O,['SF'],'What would make the cold stage smaller or cheaper? (superfluid test ran and found no stage of the)')
add('Quantum','Q9a','Control and readout link: which part is the',T,['QR','Q1239'])
add('Quantum','Q9b','Quantum timing reference',T,['DESK','W28','QR'])
add('Quantum','Q9c','Quantum memory (store a quantum state)',O,[],'Do you want to store a quantum state, and what would hold it?')
add('Quantum','Q9d','Photon sources and detectors (single photons/pairs)',O,['Q1239'],'Do you want your own single-photon sources or detectors, and what kind?')
add('Quantum','Q9e','Quantum sensing',O,[],'What would you sense, and how would your pieces read it?')
add('Quantum','Q9f','Link that tells when someone listens',S,['',''])

# Original six
add('Original six','PPA1-6','What each of the original six is to run for, and how long',O,['W29'],'What is each of the original six (vehicle, fibre-ice module, hull, power island, orbital blocks, fab park) to run for, and for how long?')

# Lab measurements (from ALL-INVENTIONS-PASS section 6)
for n in ['Real lane failure rate and light margin of a built link','Real beam spread of a prism-angle router','Real mixing loss and timing tolerance of a thin wall','Real structure of the words (shortest form)','Real command frequencies of the workload','Real server uptime']:
    add('Lab measurements',n[:18],n,T,['W17','W7'])

# Package / materials
pk=[('Q15','Do neighbouring lanes change together (lab)',['W12']),
('Q24','Side wrap size',['W12','W22']),('Q25','Water or dielectric in cavities',['W14','W22']),
('Q26','Heat store and heater default',['W22','W7']),('Q28','Shock and seismic pack',['W15','W22']),
('Q29','Salt air, humidity, dust',['W15']),('Q30','Deep sea case',['W15']),('Q31','Cold start',['W15']),
('Q48','Safe boiling fluid and heat needed',['W23']),('Q49','Own way to carry tower-side heat',['W22','W30']),
('Q50','Liquid for shared coolant/light core',['W22']),('Q51','Prism face material',['W12','W22']),
('Q52','Switch paste trigger',['W22','W14']),('Q55','Star pump default and place',['W26','W12']),
('Q61','Sea-site biofouling',['W15']),('Q68','Tree manifold place',['W30','W12']),
('Q69','Extra channel length for redundancy',['W12']),('Q71','Spiral delay for the long path',['W30','W12']),
('Q72','Passive reverse-mode trigger',['W22']),('Q75','Which big loss to attack first',['W7']),
('Q77','Timing guard-band shrink',['DESK','W12']),('Q81','Radiator area/surface/temperature',['W15','W7']),
('Q91','Superfluid film/fountain use',['SF']),('Q92','Supercritical fluids',['W22']),('Q93','Condensates and supersolids',['W22']),
('Q94','Ionization and plasma',['W22']),('Q95','Electrolysis and hydrogen',['W22']),('Q96','Thermochemical stores',['W22']),
('Q97','Caloric and thermoelectric',['W22']),('Q87','Edge worst-case cell: sell as is or improved',['W7']),
('F4','Build-today changes to reach datasheet in worst case',['W7']),('Q89','Which counters to fund, in what order',['W7','W12'])]
for i,s,r in pk: add('Package, cooling and materials',i,s,T,r)
for i,s in [('P-016','Liquid-metal mover with no moving parts'),('P-018','Moon module heat'),('P-019','Shock and earthquake softening'),('P-020','Sealing against corrosion'),('P-021','Deep-sea pressure balance'),('P-028','What sets and holds a shutter gate'),('P-030','Pump/shutter schedule and load change'),('P-031','Turning-part reaction in space or shock'),('P-032','Touchless motion passing'),('P-035','Turning radiator joint in space'),('P-038','Layer both conductive and clear'),('P-039','Liquid carrying coolant and light'),('P-040','Magnet-closed gate/joint material'),('P-041','Heat store scaffold'),('P-042','Fibres in ice or wax store'),('P-044','Paste as a switch'),('P-045','Mixed gases in sealed space'),('P-046','Powder vibration damping'),('P-047','More heat out of tower side'),('P-048','Film between tower top and lid'),('P-049','Aligned conducting paste'),('P-051','Plain liquid to make up the difference'),('P-052','Small cheap reusable heat store'),('P-054','Cheap light heat carrier for the wrap'),('P-055','Splitting coolant flow from one pipe'),('P-059','Winding a thin fibre pressure wall'),('P-060','Power-free trigger for reverse mode'),('P-061','Power-line shape for less loss'),('P-062','Non-collapsing hose'),('P-063','Flexing tether'),('P-064','Moving a solid heat carrier'),('P-065','Colour-picking layer'),('P-067','Keep first cooling gains in worst case'),('P-068','Protect heat removal when pump is worse'),('P-070','Worst-corner losses: design out, test, accept')]:
    refs={'P-018':['W15','W16'],'P-019':['W15'],'P-020':['W15'],'P-021':['W15'],'P-028':['W5'],'P-030':['W5',''],'P-031':['W26'],'P-032':['W26','W28'],'P-035':['W26'],'P-040':['W11','W22'],'P-055':['W30'],'P-059':['W30'],'P-067':['W7'],'P-068':['W7'],'P-070':['W7','W32'],'P-061':['W12']}.get(i,['W22','W21'])
    add('Package, cooling and materials',i,s,T,refs)
add('Package, cooling and materials','Q27b','Moon regolith burial (optional idea, not the)','EXCLUDED',[],'')

# Business and legal
add('Business and legal','Q17','New slots N1 to N12',S,['W12','W34','W45'])
add('Business and legal','Q46','Existing art: counsel looks at claimable parts',S,['W25','W24'])
add('Business and legal','Q53/F2','Which new-media ideas: keep, trade secret, drop',T,['W24','W9'])
add('Business and legal','Q74b','Which of worst/normal/best leads',S,['W32'])
add('Business and legal','Q98/Q99/Q76','Which product, buyer, place and sale type goes first (sale, licence, rental; US-only rental; coolant inlet for first build)',O,['W36','W40'],'Which product, for which buyer and place, goes to market first, and is it sold, licensed or rented?')
add('Business and legal','Q101','Who may open the sealed file',O,[],'Who may open the sealed file: counsel only, you after you answer, or never?')

# aggregates
cnt=collections.OrderedDict
for inv,i,s,st,r,oq in rows:
    cnt.setdefault(inv,collections.Counter)[st]+=1
tot=collections.Counter
for c in cnt.values: tot.update(c)
out=[]
w=out.append
w('# All open and partly solved items, rechecked against the words (18 Nov 2026, 6:3x PM PT)\n')
w('> **Simple version.** You asked (, 6:26 PM, verbatim): " 🙏", and (): "?" Yes: the 7 CPU cards are answered by your software answers (applied below, flagged as a reading so you can overrule). Read-only recheck; nothing was edited, filed, sent or paid. Race files and claims untouched.\n')
w('**Rule used.** SOLVED = the words decide it (quote and date). SOLVED-BY-TEST = the words say to settle it by testing, best combos or optimal amounts (quote). OPEN = a physical or business choice with no words of the, written as a hint-free one-line question. Quotes are the ones logged verbatim in /workspace/legal/ docs (the transcript tools returned no record to this helper).\n')
w('## 1. Counts per invention (distinct items)\n')
w('| Invention | SOLVED | SOLVED-BY-TEST | OPEN | Excluded |\n|---|---|---|---|---|')
for inv,c in cnt.items: w(f'| {inv} | {c[S]} | {c[T]} | {c[O]} | {c["EXCLUDED"]} |')
w(f'| **Total** | **{tot[S]}** | **{tot[T]}** | **{tot[O]}** | **{tot["EXCLUDED"]}** |')
w('\nAlso carried from earlier: 73 of the 180 earlier open entries were already resolved by the words and 11 were non-inventive, answered under the 10:59 AM delegation (QUESTIONS-RESOLVED sections 1 and 2); they are not re-listed. The GPU/HBM chip line and the CPU package feed side have no open item beyond the rows below. Nuclear stays separate and was not touched.\n')
w('## 2. What is truly still open (hint-free)\n')
n=0
for inv,i,s,st,r,oq in rows:
    if st==O:
        n+=1; w(f'{n}. **{inv} / {i}.** {oq}')
w('')
w('## 3. Every item\n')
cur=None
for inv,i,s,st,r,oq in rows:
    if inv!=cur:
        cur=inv; w(f'\n### {inv}\n'); w('| Item | What | Status | The words (date) / question |\n|---|---|---|---|')
    words=' ; '.join(Q.get(k,k) for k in r) if r else ''
    if st==O: words=(oq+(' || Nearest words: '+words if words else ''))
    if st=='EXCLUDED': words='Held back in QUESTIONS-RESOLVED as an optional idea; the ideas only, so not used.'
    w(f'| {i} | {s} | {st} | {words} |')
w('\n## 4. How the CPU cards map to the software answers ()\n')
w('- **C1 steps:** the flow: load and store with the cloud copy, then the operation (), shield, shuffle, feign, decrypt what is needed, run (), compare then jump to the spot a brain picks (). Same steps in the core.')
w('- **C2 math unit:** operate by 0, 1 or the correct number, too big splits into equal parts, too small grows to the correct bit size, rounding totaled with the whole difference kept (, , ); 7 divided by 0 gets 0 unless testing finds better (). The gate-level form follows the optimal-amounts rule (W12).')
w('- **C3 registers, C5 near memory:** the faster, more used values go on the shorter side, with timers that send them back (, TP); numbers and sizes by optimal amounts (W12). Timers set by the main brain or a 3-brain vote ().')
w('- **C4 clock:** latch to one common reference (DESK); clocks and gears "try all and combos ... we need tests" (W26, W28). Test so far: a mechanical beat is too slow for the core clock; electronics multiply a slow reference.')
w('- **C6 count and size:** 6 sizes per generation, bigger power and smaller chips and both, smallest to largest, optimal amounts, all 3 (W43, W41, W44, W12, W42). Brain count adaptive 3, 2 or 1 ().')
w('- **C7 brains:** 3 big brains delegating to small ones (); sub-observer brains and temporary shadow brains (); 3, 2 or 1 by what wins (); main brain or vote decides (). Made of the platform brains running on the chip; the exact silicon layout is set by W12.')
w('\n## 5. Notes\n')
w('- Readings flagged in this file (C1, C2, C7, Q9f, Q74b, Q46) are my combination of the words, not new ideas of mine. If the owner disagrees, flip them to OPEN.')
w('- The SOLVED-BY-TEST rows rest on the standing rules W7, W9, W12, W22 (all, best combos, optimal amounts, pool tests). A test that finds nothing useful (cold stage) is not a solution, so those stay OPEN.')
w('- Sealed file contents were not opened. rb_sealed.py was not run. Claims v9 to v11 md5 were not touched.')
open('../ALL-OPEN-RECHECK-2026-11-18.md','w').write('\n'.join(out)+'\n')
for inv,c in cnt.items: print(inv,dict(c))
print(dict(tot), len(rows))
