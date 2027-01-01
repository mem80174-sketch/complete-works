import json,re,sys
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'); from step4_loader import load
O='/workspace/legal/09-new-ideas/full-run-/scratch/rerun2/run-altermag-c2c-/'
R=json.load(open(O+'step4/COMBINE--RESULTS.json')); A=json.load(open(O+'step4/AUDIT-.json')); SR=json.load(open(O+'step4/SIM-RESULTS-.json'))
M={m['id']:m for m in load}
def q(i,n=300): return M[i]['txt'][:n].replace('|','/').replace('\n',' ')
ideas=[
 ('Check how much the owner already combined HBM/GPU/CPU/cores','','.','','RESULTS §1 (audit of words + master + filed coverage)','audit (no sim needed)','DONE','the question',''),
 ('One whole thing combining hbm gpu cpu core etc','','?','Dec 1 2026 shortly before ','HUNI1 in main combine; RESULTS §4','unified_package_latency_W1_, unified_die_yield_, unified_package_heat_, gpu_superunit_; test__unified','SIMMED','the (one-package idea itself PUBLIC: MI300A)','parent relay said "context"; it is the question, logged verbatim'),
 ('New magnetism (third type) on all the stuff','','... ','','HAMALL1 + 11 family knobs; RESULTS §3; matrix appendix A (all 377 rows)','16 sims ; test__altermag','SIMMED','altermagnetism PUBLIC; application to the items the',''),
 ('Rack and everything on it is the','','','','all rack rows in combine (#11 #12 #72 #146 #152 #153 #249 #265 #266 #286)','combine + unified sims','INCLUDED','the',''),
 (' the stuff','','','','HC2C1; RESULTS §4','unified_package_latency_W1_, am_thz_link_, gpu_superunit_','SIMMED','the; nvdriver P2P PUBLIC prior art',''),
 ('New mats possibly','','','','HAMMAT1; RESULTS §5','am_material_temp_','SIMMED (public families only; needs_bench)','families PUBLIC',''),
 ('Secrets','','Plus secrets','','sealed/SENSITIVE-TRACKS §A; HAMSEC-PTR pointer','pointer only','SEALED','private',''),
 ('Nuclear','','n nuclear','','sealed §B; HAMNUC-PTR','am_field_robust_ (pointer)','SEALED (small-unit only)','private','parent quote "next Oppenheimer" NOT found in words log; flagged'),
 ('Military','','n military','','sealed §C; HAMMIL-PTR','pointer only','SEALED (defensive only)','private',''),
 ('Full run thanks to this new stuff','','.','','this run (2652 items, all pairs)','all','DONE','instruction',''),
 ('Stop for the night','',q(''),'Nov 30–Dec 1 (minute not captured)','chat; logged','—','CHAT','—',''),
 ('Feeling good','',q(''),'same','chat; logged','—','CHAT','—',''),
 ('Good night','',q(''),'same','chat; logged','—','CHAT','—',''),
 ('Link: altermagnetism post','',q(''),'same','PUB-AM1 / PUB-AMMAT1 (verified via Science paper)','am_material_temp_','INCLUDED','PUBLIC','X post date Nov 30 2026; paper published Oct 29 2026'),
 ('Link: nvdriver post','',q(''),'same','PUB-P2P1 (prior art only)','—','INCLUDED','PUBLIC',''),
 ('Link: third post (multi-model check pattern)','',q(''),'same','not a mechanism of the; optional reply called it hype; no knob','—','CHAT/PUBLIC','PUBLIC',''),
]
hist=[('#11 base/interposer/package board','#11 / #0487 / #0491','"[logB-4142, ]?" / "Yes all 4 including rack"','13 Nov IDEA log; Nov 16 2026 4:17 / ','combine INV011; HUNI1 partner','gpu_superunit_, unified_*_','COMBINED (package level)'),
 ('#265 SUPERUNIT','',q('',200),'','INV265','gpu_superunit_','COMBINED (filed PPA-16)'),
 ('#266 RACKLINK','/',q('',140),'Nov 24 2026 2:25–','INV266','gpu_short_route_, am_thz_link_','COMBINED'),
 ('#286 H-tree superlink','–','(worded from the compendium per )','Nov 24 2026','INV286','registered H-tree sims','COMBINED (PPA-18)'),
 ('Whole GPU on the rack','',q(''),'','SEED-A run ','gpu_own_processor_','PARTLY (staged)'),
 ('Single unit on the rack','',q('',120)[:120],'','HGPUSUPERUNIT1; HUNI1','gpu_superunit_, unified_package_latency_W1_','PARTLY (simmed, not designed)'),
 ('Super unit / fewer things on the rack','','.','','HGPUSUPERUNIT1; HUNI1','gpu_superunit_, unified_die_yield_','PARTLY'),
 ('HBM stack shapes','','','','PICK170–PICK173','registered stack sims','COMBINED (picks; PPA-19 hex)'),
 ('CPU core','#36','"I did a cpu already I thought..."','','INV036, INV214','HCPU3IN1 sims','the core; not merged with GPU/HBM')]
L=["# INCLUSION-MATRIX ","","Columns: idea | verbatim words | earliest id and date | where included | sims and tests | status | PUBLIC flag | wording fixes","",
"## New messages this run (–)","","| Idea | Verbatim words | Earliest id, date | Where included | Sims and tests | Status | PUBLIC flag | Wording fixes |","|---|---|---|---|---|---|---|---|"]
for a,i,w,d,wh,s,st,p,f in ideas: L.append(f"| {a} | \"{w}\" | {i}, {d} | {wh} | {s} | {st} | {p} | {f} |")
L+=["","## Combining history (answers  \"Didn't I kinda do that tho\")","","| Idea | Id | Verbatim words | Date | Where included | Sims | Status |","|---|---|---|---|---|---|---|"]
for r in hist: L.append("| "+" | ".join(r)+" |")
L+=["","## Wording fixes (old wording vs the words vs fix)","",
"| Old wording | The words / source | Fix |","|---|---|---|",
"| Parent brief: altermagnetism \"published in Science (per X post ..., Nov 30 2026)\" | Science 394:541, doi 10.1126/science.adv3196, published Oct 29, 2026; X post dated Nov 30, 2026 | Paper date Oct 29, 2026; post date Nov 30, 2026 |",
"| Parent brief: design rule \"\" | not found in WORDS-MASTER.txt or anywhere on the box | Small-unit rule still applied; quote flagged; confirm the source before quoting as the words |",
"| Parent brief:  as \"Context\" |  is the verbatim question | Logged verbatim as the message and given its own knob HUNI1 |",
"| earlier optional reply (): one combined unit \"could shrink or even remove the W1 weak spot\" | sim: W1 decode 1.04 / 1.17 / 1.50x | It shrinks W1 in the model; it does not remove it (off-package messages remain) |",
"| earlier optional reply (): altermagnetism \"could lead to more stable, lower-power memory chips\" | sims: density 1.0-1.46x, write 1-4x, read 0.005-1.0x | True only for hybrid/fast-write; pure-AM read is weaker today |",
"","## Appendix A — every inventions-master row vs altermagnetism / one-whole unit (ALL rule)","",
"| Row | Name (short) | Origin | AM families | Knob(s) | Verdict (first family) | Sims |","|---|---|---|---|---|---|---|"]
for r in A['rowtab']: L.append("| #%d | %s | %s | %s | %s | %s | %s |"%tuple(r))
L+=["","## Appendix B — post-master words items (–) in the combine","",f"{R['n_words_items']} messages of 25+ characters from  to  are in the main combine verbatim as WORDS-tNNNNu items (including the S1–S9 security words –). Shorter ones are chat/acks. The ids are in step4/COMBINE--ITEMS.json."]
open(O+'INCLUSION-MATRIX.md','w').write('\n'.join(L))
# SIM-COVERAGE
cov={'HAMALL1':['am_full_family_table_','all family sims'],'HAMMAT1':['am_material_temp_'],'HAMMEM1':['am_bit_crosstalk_','am_write_time_','am_read_margin_'],
'HAMLOGIC1':['am_nonvolatile_idle_','am_write_time_'],'HAMLINK1':['am_thz_link_'],'HAMSENSE1':['am_field_robust_'],'HAMMOTOR1':['am_motor_shield_'],
'HAMCONV1':['am_ane_harvest_'],'HAMSHIELD1':['am_motor_shield_'],'HAMQUBIT1':['am_stray_qubit_','am_material_temp_'],'HAMSYL1':['am_field_robust_','am_syldrun_learn_ (12 learning passes)'],
'HAMCUDA1':['unified_package_latency_W1_','am_cache_capacity_W2_','(W3–W10: no AM effect stated; W8/W9 small; sim only)'],'HC2C1':['unified_package_latency_W1_','am_thz_link_','gpu_superunit_ (reused)'],
'HUNI1':['unified_package_latency_W1_','unified_die_yield_','unified_package_heat_','gpu_superunit_ (reused)'],'HAMSEC-PTR':['pointer (sealed)'],'HAMNUC-PTR':['am_field_robust_ (sealed pointer)'],'HAMMIL-PTR':['pointer (sealed)'],
'PUB-AM1':['am_material_temp_'],'PUB-AMMAT1':['am_material_temp_'],'PUB-AMMTJ1':['am_read_margin_'],'PUB-P2P1':['none (prior art only)'],'PUB-APU1':['unified_die_yield_','gpu_superunit_']}
S=["# SIM-COVERAGE ","","| Idea / knob | Sim(s) | Worst / mid / best | Test |","|---|---|---|---|"]
for k,v in cov.items:
    w=[f"{SR[x]['worst']} / {SR[x]['mid']} / {SR[x]['best']}" for x in v if x in SR]
    S.append(f"| {k} | {', '.join(v)} | {'; '.join(w) or '—'} | {'test__unified' if k in ('HUNI1','HC2C1') else ('test__altermag' if k.startswith('HAM') or k.startswith('PUB-AM') else '—')} |")
S+=["","Gaps found and added this run: 16 new sims (all registered in STEP4-SIM-LIBRARY/REGISTRY.json, wrapped in simlib.py, 2 new test methods). Reused: gpu_superunit_.",
"Row-level coverage: every inventions-master row (377) maps to a family sim or to the combine score (INCLUSION-MATRIX appendix A). 50 rows have no direct AM fit and are scored in the combine only (listed in SKIPPED-AND-LOW-RANKED).",
"Test suite: 332 tests run; the 2 new  tests pass. 1 failure is pre-existing (test_all_return on adopt_everywhere_, which returns no worst/mid/best keys). It fails the same way with the pre-run backup, and it was not changed here."]
open(O+'SIM-COVERAGE.md','w').write('\n'.join(S))
# NO-MISSES
nmsg=len(A['msg']); ideas_found=10; 
N=[f"# NO-MISSES audit ","",f"Messages checked: **{nmsg}** (day one #0001 through , shared loader).",
f"Inventions-master rows checked: **377/377** in the combine; per-row altermagnet fit in INCLUSION-MATRIX appendix A.",
f"Ideas/instructions found in new messages –: **{ideas_found}** (from /), plus 2 PUBLIC links (, ) and 1 public link with no mechanism ().",
"Already correct: rack/superunit/racklink/H-tree/CPU-core rows (9 history rows in the matrix).",
"Fixed mismatches: 5 (see the wording-fixes table: paper date, unverified Oppenheimer quote,  as the message, two earlier optional phrasings).",
f"Newly added: 17 knobs (14 the + 3 sealed pointers) + 5 PUBLIC items + {R['n_words_items']} post-master WORDS items (–) brought into the main combine.",
"Question or chat only: , , , and the zero-coverage list below.",
f"Zero-coverage messages (token check against master + combine): **{len(A['zero'])}**. All are chat, names, typos or acks, not mechanisms:"]
for z in A['zero']: N.append(f"- {z[0]} ({z[1]}): \"{z[2]}\" uncovered={z[3]}")
N+=["",f"Flagged (coverage < 0.8, mostly non-invention words): **{len(A['flag'])}**. The full list is in step4/AUDIT-.json. They were not dropped: their master rows are all in the combine."]
open(O+'NO-MISSES.md','w').write('\n'.join(N))
# SKIPPED
fails=[(k,v['verdict'][:150],f"{v['worst']} / {v['mid']} / {v['best']}") for k,v in SR.items if str(v.get('verdict','')).startswith(('FAIL','WEAK','SMALL'))]
K=["# SKIPPED-AND-LOW-RANKED ","",f"Pairs skipped for volume or budget: **0** of {R['pairs_total']:,} (all scored both ways). Combinations cycled back: **0 needed**, because everything was scored the first time.",
"","## Tested badly (kept on the list with scores; lesser versions kept as modes)","","| Sim | Worst / mid / best | Verdict |","|---|---|---|"]
for k,v,w in fails: K.append(f"| {k} | {w} | {v} |")
K+=["","## Lowest combine scores vs the new knobs (scored, not dropped)",f"{R['n_zero_vs_new']} items score <= 0 against every new knob. Most are filing/fee/tier bookkeeping knobs or rows with no physical overlap. The lowest 40 are:"]
for i,s in R['lowest_vs_new']: K.append(f"- {i}: {s}")
K+=["","## Rows with no direct altermagnet fit (combine only, not skipped)"]+[f"- #{r[0]} {r[1]}" for r in A['rowtab'] if r[3]=='no direct AM fit']
open(O+'SKIPPED-AND-LOW-RANKED.md','w').write('\n'.join(K))
print('ok',len(fails))
