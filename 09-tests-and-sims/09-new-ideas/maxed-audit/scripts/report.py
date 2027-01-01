import csv,collections,re
OUT='repo-path/legal/09-new-ideas/maxed-audit-/'
R=list(csv.DictReader(open(OUT+'MAXED-AUDIT-ROWS-.csv')))
tc=collections.Counter(r['tech_tag'] for r in R)
cross=collections.Counter((r['tech_tag'],r['filing_tag']) for r in R)
def rr(tag,ft=None): return [r for r in R if r['tech_tag']==tag and (ft is None or r['filing_tag']==ft)]
def esc(s): return s.replace('|','/').replace('\n',' ')
L=[]
A=L.append
A('# MAXED AUDIT — : is each of the 381 items at its limit, improvable, or waiting on real testing, and is it filing time?')
A('')
A('**PRIVATE. the project, sole inventor (micro entity). NOT A FILING. Nothing filed, paid, sent, contacted or unsealed. No filed packet touched.** Written Tuesday, December 1, 2026 (America/Los_Angeles). Files are mode 600.')
A('')
A('The words (, Dec 1, 2026): "". The go (, Dec 1, 2026): "".')
A('')
A('## 1. Plain verdict: is it filing time now?')
A('')
A('- **Yes, for PN-9A (JX-PPA-037), the one draft still unfiled.** It holds the crystal unit and GPU build-chain parts, the new-magnetism layers (#381) and the Rubik\'s-cube rooms (#380). Its numbers were re-run in the Dec 1 full run and **reproduced exactly**, you approved claims 1–18 (: "I approve pn9a claims") and 19–29 plus the new title (Dec 1, 2026: "I approve PN-9A claims 19–29 and the new title"). Fee is $65 micro, 36 sheets, no size fee. Held items stay out (HELD-FOR-COUNSEL.md). Your note that 20–22 stay in "just in case" (, Dec 1, 2026) is recorded; the 2013 Penn State rotating-cube abstract is flagged for counsel on those three claims only.')
A('- **No other item is waiting on you to file.** Of 381 rows, 311 are already in a filed application, 28 are sealed (not for filing), 11 are rule/policy rows, and 2 are in PN-9A. The 29 rows still unfiled are either held for counsel (12: 11 in PN-8H plus #320), new sim-only rows (#378, #379), or 15 policy/security notes whose concept is already in filed text (see §4b). None is "ready but not yet filed" except PN-9A.')
A('- **More sims will not change this.** Only 33 rows are at a limit and 278 are waiting on real tests, so what would raise the numbers is a bench, a prototype or a buyer test under NDA, not another filing. Your GPU rental hold (, Dec 1, 2026: "") means the Syldrun/CUDA line stays at the small CPU bench.')
A('- **Next real clock is conversion, not new provisionals.** Earliest 12-month date is **Nov 23, 2027** (PPA-1 and 14 others, filed Nov 23, 2026). See §7.')
A('')
A('## 2. Counts per tag (381 rows, #1–#381)')
A('')
A('| Technical tag | Rows | Meaning |')
A('|---|---|---|')
A('| AT LIMIT | %d | Policy/rule rows (nothing to build) or physics-bound or failed in sims, with no further sim gain |'%tc['AT LIMIT'])
A('| ROOM TO IMPROVE | %d | A specific open lever is named in the run data (see "basis") |'%tc['ROOM TO IMPROVE'])
A('| WAITING ON REAL TESTING | %d | Sim-only or model-only; needs bench or prototype |'%tc['WAITING ON REAL TESTING'])
A('| SEALED (not assessed here) | %d | Trade-secret, military, nuclear or sensitive. Named only. Sealed - not for filing |'%tc['SEALED'])
A('')
A('| Filing tag | Rows |')
A('|---|---|')
ft=collections.Counter(r['filing_tag'] for r in R)
A('| FILED (app number in the table) | %d |'%ft['FILED'])
A('| - filed Nov 23–25, 2026 (PPA-1…18) | 158 |')
A('| - filed Nov 30, 2026 (PPA-19, 20A–D, PN-3, 4, 6, 7) | 36 |')
A('| - filed Dec 1, 2026 ET, Nov 30 PT (PN-8A, 8BC, 8D) | 117 |')
A('| IN TODAY\'S PN-9A (unfiled draft, claims approved) | %d (#380, #381) |'%ft['PN-9A'])
A('| UNFILED | %d |'%ft['UNFILED'])
A('| SEALED - not for filing | %d |'%ft['SEALED'])
A('| NOT A FILING ITEM (rule / policy / naming row) | %d |'%ft['NOTITEM'])
A('')
A('Cross-count (technical tag × filing tag):')
A('')
A('| | FILED | PN-9A | UNFILED | Rule row | SEALED |')
A('|---|---|---|---|---|---|')
for t in ['AT LIMIT','ROOM TO IMPROVE','WAITING ON REAL TESTING','SEALED']:
    A('| %s | %d | %d | %d | %d | %d |'%(t,cross[(t,'FILED')],cross[(t,'PN-9A')],cross[(t,'UNFILED')],cross[(t,'NOTITEM')],cross[(t,'SEALED')]))
A('')
A('## 3. How each row was tagged, and the limits of the evidence')
A('')
A('Sources read: the inventions master (rows 1–381), `run-fullrun-` (Q20-TABLE, HEAT-ALL-ROWS, REGISTRY-RERUN of 797 sims, FILED-IMPROVEMENTS-, SIM-COVERAGE), STRENGTHEN-PASS- (MAXED/HEADROOM), the allsims- library, big-run-, run-gpu-block- (CHAIN-LEDGER-, GPU/crystal results), CHAIN-LEDGER- with GAP-LIST (row-level filed status) and FILED-LOG- / run-file-packets FILED-LOG (application numbers and receipts).')
A('')
A('Rules, applied in this order:')
A('1. **SEALED** if the ledger marks it sealed, or it is #43, #303 or #304. Named only; no tag and no basis shown.')
A('2. **AT LIMIT** if it is a rule/policy/naming row; or a policy/security note kept out of packets; or STRENGTHEN-PASS names it MAXED (#264 super cable at equal copper; #286 H-tree shape alone); or the registered sim says it is physics-bound or failed with no further gain (#84, #150, #210, #293, #320). The full run re-ran 797 sims and reproduced the old numbers exactly, so a row that was already capped stays capped.')
A('3. **ROOM TO IMPROVE** if a registered sim says PARTIAL, MIXED, or FAIL-in-some-cases (the basis column quotes the limiting sentence), or the new #379 exhaust-heat model nets +12.375% mid (large exhaust rows only), or it is #378 (memory stick still needs a power cut). The 161 rows where heat recovery "pays only in best case" are NOT counted as room; their heat lane is in the CSV.')
A('4. **WAITING ON REAL TESTING** for everything else. 143 of these have registered sims that pass or help (sim-only); 2 have the small CPU bench (#40, #107); 133 have no row-specific sim and are covered only by the combine tag-model score and the model-wide #379/#380/#381 sims. Tag-model scores are pointers, not performance.')
A('')
A('**Honest limits.** (a) Sim-to-row linking uses each sim\'s own "serves" tags (INV/#row), after removing pick-number references; some sims are tagged to picks not rows, so some rows show "no row-specific sim" although a related sim exists. Read those as "not proven at row level," not "untested." (b) Almost everything is a model with ASSUMED inputs; the only measured numbers are one small CPU bench (0.5B model). (c) "FILED" comes from the ledger (manual check for 180 rows, auto term-match for 194, counsel to confirm) plus the GAP-LIST destination for rows now in PN-8A/8BC/8D. (d) "AT LIMIT" is rare on purpose: I did not call anything maxed without a source saying so.')
A('')
A('## 4. Filing readiness')
A('')
A('### 4a. Top 10 ready-to-file UNFILED items (all inside PN-9A, filed Dec 1 ET if you go)')
A('')
A('Criteria: the words logged, civilian, numbers stable (reproduced exactly in the Dec 1 run), claims approved, no pending improvement expected. PN-9A is built at part level, so ten are parts/rows. All figures are sim unless stated.')
A('')
A('| # | Item (number + plain name) | PN-9A place | Why ready | Caveat |')
A('|---|---|---|---|---|')
top=[
('1','D01 / D03: crystal single unit - one sealed hex-capsule unit with domed coolant caps (part of GPU build chain)','§7.1–7.2, claim 1','Core claim; sim "single unit" reproduced','Wafer-scale P-max (about 43–47 kW) held for counsel'),
('2','#381 New magnetism (third magnetic type, altermagnet): hold layer, idle-state hold, field-robust record and sensors (A01–A05)','§7.9, claims 10–13','Sims reproduced exactly: idle-hold 0.25 / 3.6 / 14.25 %, field-robust 10 / 167 / 2000x','Qubit-side and CUDA-cache uses held; real films not measured'),
('3','D13 / E09: lightly gelled water cube burst buffer, plus gel burst turbo (+10% for 4.6–46 s)','§7.4, claim 5','New matter, sim 4.6–46 s','Not the Rubik\'s cube; separate item'),
('4','E07: pre-tested sub-stacks plus 1–2 spare units with controller map-out (yield 0.966–0.9997 with one spare)','claim 9 and §7.15','The "perfect plus a spare" result (Dec 1, 2026: "Yes that\'s it. Love that")','Spare cores also filed earlier in PN-8E1'),
('5','C06: wide-and-slow reinvest of saved watts (1.15–1.28x perf per watt)','§7.13, claim 15','New lever, sim','Sim only'),
('6','D07: pimples and dimple-plus-pimple on the hottest layers','§7.3, claim 3','New matter; sims of surfaces','Sim only'),
('7','E01: power entry from several sides through the rack pads','§7.7, claim 8','New matter; 4-side power model (25 uOhm)','Sim only'),
('8','#380 Rubik\'s-cube rooms: sliding / spinning rooms with doors, prisms or HoldGates catching stray light','§ rooms, claims 19–29','Capsule rooms catch 52–83% of stray light, 20–42 dB less leakage (sim, reproduced exactly)','Claims 20–22 close to a 2013 Penn State abstract; claim 19 stands either way'),
('9','S01–S10: assembly steps (pre-test, bond, mount, fit caps, connect, burn-in and map spares, insert in rack)','§7.15, claim 18, FIG. 14','Method claim with drawing','Procedure, not a measured gain'),
('10','C08 / B03: light only beyond the 7.5–11 mm crossover with copper bonds inside the stack; one package or 3D stack, never one die (1.9–33x cost)','§7.5 and §7.12 rule','Rules backed by sims','Sim only'),
]
for t in top: A('| %s | %s | %s | %s | %s |'%t)
A('')
A('Not in the ten, left out on purpose: A07 (altermagnet THz link, sim FAIL), A11 (altermagnet motors/shields, sim FAIL), E04 backside power and E05 higher-voltage input (public options, not the words), and the held/sealed parts.')
A('')
A('### 4b. Everything else that is UNFILED, and the verdict')
A('')
A('| Rows | Why unfiled | Verdict |')
A('|---|---|---|')
A('| #378 plug-in memory stick | New buyer form; sims use ASSUMED Syldrun duty; counsel coverage open (ref-item-42) | WAIT. No measured gain; add via counsel if she says it is not covered |')
A('| #379 heat split cell | New sim-only row; mid-size/small chip heat does not pay at mid; ceramic cells below 100 °C not possible | WAIT. Check whether filed #106 and #210 already cover the exhaust skin |')
A('| #36, #58, #318, #322, #323, #341, #354, #365, #369, #370, #375 | Held in PN-8H (export / secrecy-order screen). , Nov 30, 2026: "" | WAIT for counsel |')
A('| #320 Cat 5 hurricane stoppers | Hold, counsel first; sims fail as stoppers | WAIT; likely drop |')
A('| 15 policy/security/strategy notes (#41, #44, #134 and 12 others in GAP-LIST "kept out") | Not build items; the concept is already in filed text in general wording | No filing needed |')
A('')
A('### 4c. Not yet ready, would move if tested')
A('')
A('Rows tagged ROOM TO IMPROVE that are also filed (39) should NOT be re-filed; any gain goes into the non-provisional (§7).')
A('')
A('## 5. Top items with room to improve (specific levers)')
A('')
A('| Row | Lever | Source |')
A('|---|---|---|')
roomtop=[
('#378 Plug-in memory stick','Power cut still needed at mid: 17.0x (A, DDR5 DIMM, with Syldrun; 24.2x without), 4.0x (B, E3.S 25 W), 1.3x (B, add-in card slot, 75 W; 1.9x without). Only path C (public DDR5 plus the towers on the package) fits at 1.0x.','SIM-RESULTS- (derived; Syldrun duty ASSUMED 50–70%)'),
('#260 Store-feed everywhere application of stacked-cup packing; #301 Self-building autonomous factory (and #330, #331, #348)','Exhaust-heat recovery (thermoelectric skin / heat split cell): net +12.375% of heat at mid, +19.893% best, vs 55.71% Carnot ceiling at mid. This is the largest new modeled number on filed items; counsel to check against filed #106 and #210.','FILED-IMPROVEMENTS- §3 (sim, ZT and overhead ASSUMED)'),
('#7 Optical memory / light-path stack; #81, #82, #97 prism coatings','Prism/periscope routing passes 60–95% of light but only over a narrow paraxial field; widen the field of view.','Registered sim verdict (PARTIAL)'),
('#10 Pulsed / change-only light source','Single-change firing loses at 10 Gb/s unless change is under about 9%; it saves energy when the storage latch batches bursts of 64.','Registered sim'),
('#126 Card 2 store redesign (volumetric optical store)','Fails vs DRAM density unless about 100 layers at short wavelength; a volumetric sim still has to be built.','Registered sim (FAIL as worded) / needs_sim'),
('#212 Removing the analog front end of an ADC/DAC','Fails as worded; passes if reworded as "minimal analog" (#222). Fix wording in the non-provisional.','Registered sim'),
('#224, #253, #254, #259 Capsules and dots with fade-timing','Pass at mid/best (under 3%); worst case 11% unless marks ride once per packet. Lever: once-per-packet marking.','Registered sim'),
('#1 Self-propelled service vehicle','Power per volume of electric drives beats diesel (about 3–10x), but separately routed safety channels fail at worst case; range sim mixed.','Registered sims (MIXED / FAIL at worst)'),
('#111, #112, #113 Cameras and pixels anywhere','Camera-plus-display skins match only for limited viewer angles and dim/indoor/overcast scenes; bright sky (5–10k nits) beats the outdoor panel.','Registered sim (PARTIAL)'),
('#201 Fiber optics with prisms / diffraction','Glass is near its Rayleigh floor; remaining gains are in hollow-core fiber, not shapes inside glass.','Registered sim (PARTIAL)'),
]
for t in roomtop: A('| %s | %s | %s |'%t)
A('')
A('**CUDA / Syldrun (#40 control layer, #107 Syldrun as control layer)** is tagged WAITING, not ROOM: on a 0.5B CPU model the gap-trained recall scored 41.0% (82/200) vs public 40.0% (80/200) on GSM8K, inside noise; the bigger-model test is the open lever and is on hold (, Dec 1, 2026).')
A('')
A('## 6. Rows tagged AT LIMIT (no further sim gain)')
A('')
A('| Row | Plain name | Basis |')
A('|---|---|---|')
for r in rr('AT LIMIT'):
    if r['filing_tag'] in('FILED','UNFILED') and 'Policy' not in r['basis']:
        A('| #%s | %s | %s |'%(r['row'],esc(r['name']),esc(r['basis'])[:200]))
A('')
A('Also AT LIMIT as policy/rule rows (no build, no sim): %s.'%', '.join('#'+r['row'] for r in rr('AT LIMIT') if 'Policy' in r['basis'] or 'policy' in r['basis']))
A('')
A('**Plain reading of "are all things maxed?"** No. Only 33 of 381 rows carry run evidence of being at a limit, and 26 of those are policy or rule rows with nothing to build. The truly physics-bound ones are the pendulum (#84), ambient harvest (#150), vibration transducers (#293) and low-grade heat reuse (#210). Spare-unit yield (0.966–0.9997 with one spare) is a part-level result inside PN-9A, near its ceiling, not a numbered row.')
A('')
A('## 7. Provisional dates and whether a continuation is warranted')
A('')
A('| Applications | Filed (USPTO receipt date) | 12-month date |')
A('|---|---|---|')
A('| PPA-1 (64/204,907, ), PPA-2, 3, 4, 5, 6, PPA-FS-A…G, PPA-14, PPA-15 (15 applications) | **Nov 23, 2026** | **Nov 23, 2027 (earliest)** |')
A('| PPA-16 (64/205,358), PPA-17 (64/206,028) | Nov 24, 2026 | Nov 24, 2027 |')
A('| PPA-18 (64/206,175; receipt 12:18 AM ET Nov 25) | Nov 25, 2026 ET | Nov 25, 2027 is Thanksgiving; the next business day is Nov 26. Treat Nov 24, 2027 as the working date |')
A('| PPA-19, 20A, 20B, 20C, 20D, PN-3, PN-4, PN-6, PN-7 (9) | Nov 30, 2026 ET | Nov 30, 2027 |')
A('| PN-8A, 8BC, 8D, 8E1, 8E2 (5; received 12:06–12:27 AM ET Dec 1 = 9:06– Nov 30) | Dec 1, 2026 ET | Dec 1, 2027 |')
A('| PN-9A (not filed) | if filed today, Dec 1, 2026 | Dec 1, 2027 |')
A('')
A('Earlier clocks that are not the 12-month date: #321 water tunnel, US bar date Sep 29, 2027 (v1 public on X Sep 29, 2026, per the bundling plan); PPA-1 vehicle, NP-1 should be filed before Nov 7, 2027 because of the SPLITBAY page (FILE-READY-CHECK-PHASE5-, conservative). Not legal advice; counsel to confirm every date.')
A('')
A('**Would the full-run improvements warrant a continuation before then?** A provisional cannot have a continuation; the vehicle is a non-provisional that claims priority to it (or a new provisional for new matter). On the evidence: **no filing is warranted now on the improvements alone.** Per FILED-IMPROVEMENTS-: no already-filed sim or bench improved (797 sims re-run, shared numbers reproduced exactly); the CUDA gains are inside noise; #378, #379, #380, #381 are new rows or add-on models, not better scores. What to carry to the non-provisional:')
A('- #260 and #301 exhaust-heat recovery (net +12.375% mid) if counsel finds it is not already covered by filed #106 and #210;')
A('- #212 rewording to "minimal analog" (#222);')
A('- the STRENGTHEN-PASS conversion stacks (HEADROOM for PPA-1…18 and 19): file one NP for PPA-16 + FS-E + FS-G, and one for PPA-17 + PPA-18 + FS-A, instead of many (the CHOICE 1 and 2 from Nov 27).')
A('New matter added later gets its own later date, so anything decision open to add (for example the #378 stick) should go in a new provisional soon after it is decided, not wait for the NP. Micro-entity note from STRENGTHEN-PASS: provisionals do not count toward the micro-entity application cap, but the sixth NP may not qualify; counsel to confirm.')
A('')
A('Suggested calendar (my suggestion, not a filed fact): ask counsel for a conversion plan by about Aug 2027 so every NP is filed with weeks to spare before Nov 23, 2027.')
A('')
A('## 8. Full table, all 381 rows')
A('')
A('Columns: row, plain name, technical tag, basis, filing status (+ application), first provisional date. Evidence kind and heat lane are in `MAXED-AUDIT-ROWS-.csv`. Sealed rows are named only.')
A('')
A('| # | Plain name | Tag | Basis | Filing | App / first date |')
A('|---|---|---|---|---|---|')
for r in R:
    app=r['app']+((' · '+r['first_prov_date'].split(' (')[0]) if r['first_prov_date'] and r['filing_tag']=='FILED' else '')
    A('| %s | %s | %s | %s | %s | %s |'%(r['row'],esc(r['name']),r['tech_tag'],esc(r['basis'])[:150] if r['tech_tag']!='SEALED' else 'sealed - not for filing',esc(r['filing_status'])[:70],esc(app)))
A('')
A('Nothing was filed, sent, paid or contacted. No filed packet was edited. Backups not needed (new files only).')
open(OUT+'MAXED-AUDIT-.md','w').write('\n'.join(L)+'\n')
print(len(L))
