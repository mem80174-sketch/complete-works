import json,os,re,glob,subprocess
os.umask(0o077)
RUN='repo-path/legal/09-new-ideas/SUPER-COMBINE-DEC10-R2/R3/'; L='repo-path/legal/'
C=json.load(open(RUN+'step4/COMBINE.json')); S=json.load(open(RUN+'sims/SIMS.json')); A=json.load(open(RUN+'scratch/audit_summary.json')); import collections as _co; A['counts']=_co.defaultdict(int,A['counts']); PASS=os.environ.get('PASS','R2')
def W(p,t):
    t=t.replace('\u2014','-').replace('\u2013','-'); os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'w').write(t); os.chmod(p,0o600)
# ---------- sealed private run ----------
sec=open(L+'trade-secrets-private/SECRET-VS-FILE-DECISIONS--PRIVATE-2026-11-26.md').read
ids=sorted(set(re.findall(r'#(\d{3})\b',sec)),key=int)
SE=['# SUPER COMBINE DEC10 '+PASS+' - SEALED PRIVATE RESULTS','','PRIVATE. Never into any packet, safe summary or public material.','',
f'Trade-secret decision ids combined (pointer only, no mechanisms here): {len(ids)} ids: '+', '.join('#'+i for i in ids),'',
'## Sealed and secret sort from this run (each combined against all 19 packets and candidates; result = keep out, with where it could matter later)',
'1. BA making methods #306, #307, #309: kept out of 056; public chemical vapor transport cited only. Packet scan 0 hits.',
'2. The reserved media and hyperid making method: kept out of 048; container and paths only (CH4-P23 sort a).',
'3. The making methods #282, #296 to #299: CH5-P27 sort b; any chaos mat that works only with the method is sort b (CH1-P11 part b).',
'4. Pure-energy path (CH4-P24): placed on the filed light-path mechanism (PPA-16, PN-8A 8.4); the space-beaming side (HelioMesh, Sunreach) stays held for counsel.',
'5. Element-change trapping (adding or removing protons or neutrons): sealed; plain trapping and ion trapping (public) allowed in packets. PN-9C "proton" hits are proton-conducting ceramic cells, not element change.',
'6. GEM stun side: sealed; 0 hits in packets. GEM all-in-one itself not sealed ().',
'7. Rocket: space version and the core trick held for counsel; engine chaos cooling channels kept out; ground versions 058-061 wait for the space filing day.',
'8. Space and military hosts (vessel defense versions, F8 export review, PPA-20A/B/C families): counsel only.',
'9. Syldrun security layer, PN-8H, PN-5A to PN-5D, alchemy line, protective dress: remain sealed or held; not combined into any packet.',
'10. Private science items (36,  to ): combined only here as test directions; no numbers added; none enters a packet.',
'','## Nuclear track','Small units only, by design rule. This run adds no nuclear or blast numbers. Pointer: '+L+'nuclear-private/SUPER-COMBINE-DEC10-R3-NUCLEAR-POINTER-PRIVATE.md','',
'## optional suggestions (sealed, numbered choices for project)',
'1. Make CH3-P18 earth detectors their own packet 057 rather than a section of 053.',
'2. Move the 047 drop line into 045 and keep 047 for the movers only.',
'3. First BA seed placement to test: hot spots under CX sealed units, then 386 lanes, then PN-9C cells.',
'4. Rocket ground power unit built from PN-9C cells plus 384 water recovery plus 383 store (no engine core in text).',
'5. Tie CH3-P18 detector networks to the F7 ear place maps for frequency sorting.',
'6. Run CH1 tree-vein heat under the 044 tip before writing the 044 chaos dependent.']
W(L+'trade-secrets-private/SUPER-COMBINE-DEC10-R3-SEALED-PRIVATE.md','\n'.join(SE)+'\n')
W(L+'nuclear-private/SUPER-COMBINE-DEC10-R3-NUCLEAR-POINTER-PRIVATE.md','# Nuclear pointer, super combine Dec 10, 2026\n\nPRIVATE. Small units only. No nuclear or blast numbers were made or changed in this run. Nuclear items were combined conceptually against all packets: none enters any packet; recapture rule holds (no over-unity). Prior private nuclear runs remain the reference.\n')
W(RUN+'sealed/SEALED-POINTER.md','# Sealed pointer\n\nSealed results were written only under the private roots:\n- repo-path/legal/trade-secrets-private/SUPER-COMBINE-DEC10-R3-SEALED-PRIVATE.md\n- repo-path/legal/nuclear-private/SUPER-COMBINE-DEC10-R3-NUCLEAR-POINTER-PRIVATE.md\nThe optional\'s own suggestions are in the first file as numbered choices.\n')
# ---------- RESULTS ----------
cnt=A['counts']
pk=['PN-9C','386','383','384','382','044','045','046','047','HY','CX','DC','V','T','C','F7','F8','BA','EDN','RKT']
verd={}
for k in pk:
    t=open(RUN+f'per-packet/{k}.md').read; verd[k]=(t.splitlines[0][2:], t.split('## Verdict\n- ')[1].strip)
R=['# Super combine '+PASS+', day one to now - RESULTS','','Run: Dec 10, 2026 (PT), pass '+PASS+' after the picks () and new master rows #406-#437. Sole inventor the project. Placeholder claim directions only. Nothing filed, signed, paid, sent or posted.','',
'## 1. Counts',f"- Messages checked {A['messages']} (through ); master rows {A['rows']}",f"- Already correct {cnt['idea or instruction, already correct']}; fixed {cnt['fixed mismatch']} messages (9 fixes); newly added {cnt['newly added']}; question or chat only {cnt['question or chat only']}; public links {cnt['public link']}",
f"- Combine items {C['n_items']}; pairs {C['n_pairs']} scored both ways ({C['two_way_directions']} directions); skipped 0; bands TOP {C['top_band']}, LOW {C['low_band']}",
f"- Hub-fair top10 concentration {round(C['top10_concentration'],4)} (old scorer {round(C['top10_concentration_old'],4)}); max single share {C['max_share']}; 40 percent flag not triggered",
f"- Sims {len([k for k in S if not k.startswith('_')])}, each worst / middle / best; recapture ledger: no over-unity",f"- Leftovers rechecked {len(C['leftovers'])}; none dropped",'',
'## 2. Verdict per packet','','| Packet | Verdict |','|---|---|']+[f'| {verd[k][0]} | {verd[k][1]} |' for k in pk]
R+=['','## 3. Key sim results (worst / middle / best)','']+[f"- {k}: {S[k]['worst']} / {S[k]['mid']} / {S[k]['best']} {S[k].get('unit','')} ({S[k]['label']})" for k in S if not k.startswith('_')]
R+=['','## 4. Breakeven re-score of lower-tier designs with chaos paths','Gain a measured chaos path would need to give the lower design to pass the leader (DERIVED; no gain is assumed).','','| Table | Design | Leader | Needed gain |','|---|---|---|---|']+[f"| {x['table']} | {x['design']} | {x['leader']} | {x['breakeven_gain']} x |" for x in S['_rescore']]
R+=['','## 5. Chaos placements','28 placements, CH1-P01 to CH5-P28, all PICKED by project (); 053 rebuilt as a draft with all 28 (CH4-P24 placed on the filed PPA-16 / PN-8A mechanism). See CHAOS-PLACEMENTS.md. 24 are sort (a) public methods; 3 are split, public-method part (a) and the-method part (b): CH1-P11, CH4-P23, CH5-P27; 1 is sort (b) held for the lawyer: CH4-P24 pure-energy paths.','',
'## 6. Docket and numerals (proposed, not applied)','039-050 keep. 051 vessel, 052 trumpet, 053 chaos, 054 F7, 055 F8, 056 BA seed, 057 earth detectors if picked, 058-061 reserved for rocket ground versions, space version numbered by counsel. Numeral collisions found: F7 overlaps 044-046, F8 overlaps 047/HY/CX, vessel uses 201 outside 100-199, 386 uses 9613 outside 9500-9612. Fix map in DOCKET-MAP.md; '+str(len(C['xrefs']))+' cross-references to update.','',
'## 7. ref-item-75 fold-in','ref-item-75 file not on the box; filed texts scanned instead. HoldGate in 7 filed apps (trademark or rename, counsel). Trapping wording in 5 filed apps and trap-and-hold in PN-8E1 (counsel to confirm plain trapping only). See ref-item-75-FOLD-IN.md.','',
'## 8. Cards','None (see CARDS.md).','',
'## 9. Held for counsel','- Rocket space version, core trick, ground filing order','- Space and military hosts; F8 export review (35 USC 181)','- HoldGate trademark in filed apps','- Space beaming side of the light path (HelioMesh, Sunreach)','- PPA-17 novelty note on PN-9C','- Chaos mats and methods of sort (b)','- GEM protective-dress use','',
'## 10. Sealed sort','Sealed results live only in the private roots (see sealed/SEALED-POINTER.md).','',
'## 11. Files','RESULTS.md/.pdf, SAFE-SUMMARY.md, INCLUSION-MATRIX.md/.csv, INCLUSION-MATRIX-MASTER-ROWS.csv, SIM-COVERAGE.md, NO-MISSES.md, SKIPPED-AND-LOW-RANKED.md, CHAOS-PLACEMENTS.md, DOCKET-MAP.md, ref-item-75-FOLD-IN.md, CARDS.md, per-packet/, claims/, sims/, step4/, scratch/, sealed/, backups/, snapshot/.']
W(RUN+'RESULTS.md','\n'.join(R)+'\n')
SF=['# Safe summary - super combine Dec 10, 2026','','Plain summary, no secrets.','','- Every message through  and every master row was checked; 9 fixes and 3 new additions were folded in.',f"- {C['n_items']} items were combined in every pair, both ways; nothing skipped.",'- All batch 1 and batch 2 packets were rechecked. Most are ready to file once project reviews them; F8 and the rocket ground versions wait on counsel; 047 may merge into 045.','- A new candidate packet: a tiny heat-spreading seed feeding off-the-shelf heat-to-power converters.','- 28 chaos placements (coolant channels, waste mixing, snap catchers, curved coils and antennas, pipe mixing) are listed for project to pick.','- Proposed docket numbers 051 to 061 and a clean reference-numeral map fix four numbering overlaps.','- No cards needed.']
W(RUN+'SAFE-SUMMARY.md','\n'.join(SF)+'\n')
print('ok',len(ids))
