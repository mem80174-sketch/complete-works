import json,csv,re,os,datetime,collections
B='repo-path/legal/09-new-ideas/filed-check-'
NI='repo-path/legal/09-new-ideas'
pdfs={l.split('\t')[0]:l.rstrip('\n').split('\t') for l in open(f'{B}/work/pdfs.tsv')}
drw={l.split('\t')[0]:l.rstrip('\n').split('\t') for l in open(f'{B}/work/drawings.tsv')}
items=json.load(open(f'{B}/work/items-auto.json'))
nums=json.load(open(f'{B}/work/numbers.json'))
txt={n:open(f'{B}/work/txt/{n}.txt',errors='ignore').read for n in pdfs}
def pages(n,rx):
    ps=txt[n].split('\f'); return [i+1 for i,p in enumerate(ps) if re.search(rx,p)]
# ---------- receipt data ----------
R={
'PPA-1':('JX-PPA-001','not on disk','85107990',' (receipt text 11/23/2026 3:53:22 PM; zone not printed, inbox arrival )'),
'PPA-2':('JX-PPA-002','not on disk','85111391',' (receipt text 4:26:07 PM)'),
'PPA-3':('JX-PPA-003','not on disk','85113270',' (receipt text 4:40:00 PM)'),
'PPA-4':('JX-PPA-004','not on disk','85113934','Nov 23, 2026; time of day not on disk (no receipt email in INBOX-REVIEW-2026-11-26; Patent Center list shows receipt date 11/23/2026)'),
'PPA-5':('JX-PPA-005','not on disk','85115074',' (receipt text 5:11:26 PM)'),
'PPA-6':('JX-PPA-006','not on disk','85115932',' (receipt text 5:23:18 PM)'),
'PPA-FS-A':('typed "JK-PPA-FS-A" at filing (log); packet docket JX-PPA-FS-A','not on disk','85117014',' (receipt text 5:38:38 PM)'),
'PPA-FS-B':('JX-PPA-FS-B','not on disk','85117834',' (receipt text 5:46:22 PM)'),
'PPA-FS-C':('JX-PPA-FS-C','not on disk','85118312',' (receipt text 5:54:01 PM)'),
'PPA-FS-D':('JX-PPA-FS-D','not on disk','85118730',' (receipt text 6:00:12 PM)'),
'PPA-FS-E':('JX-PPA-FS-E','not on disk','85119072',' (receipt text 6:07:55 PM)'),
'PPA-FS-F':('JX-PPA-FS-F','not on disk','85119235',' (receipt text 6:13:58 PM)'),
'PPA-FS-G':('JX-PPA-FS-G','not on disk','85119553',' (receipt text 6:20:25 PM)'),
'PPA-14':('JX-PPA-014','not on disk','85119838',' (receipt text 6:26:51 PM)'),
'PPA-15':('JX-PPA-015 (Patent Center list shows "JX-PPA-15")','not on disk','85120432',' (receipt text 6:34:19 PM)'),
'PPA-16':('JX-PPA-016','3012','85143791',' (receipt 6:59:51 AM ET)'),
'PPA-17':('JX-PPA-017','3662','85187471',' (receipt 7:51:45 PM ET)'),
'PPA-18':('JX-PPA-018','not on disk','85197070',' (receipt text 11/25/2026 12:18:24 AM, zone not printed, inbox arrival  Nov 24; Patent Center list shows receipt date 11/24/2026; counsel to confirm official date)'),
'PPA-20C':('JX-PPA-020C','not in log','not in log',''),
'PPA-19':('JX-PPA-019','4627','not in log',''),
'PPA-20A':('JX-PPA-020A','1507','not in log',''),
'PPA-20B':('JX-PPA-020B','8448','not in log',''),
'PN-4':('JX-PPA-021','6304','not in log',''),
'PN-3':('JX-PPA-022','4141','not in log',''),
'PN-6':('JX-PPA-028','7281','not in log',''),
'PPA-20D':('typed "JX-PPA-20D" (log)','6750','not in log',''),
'PN-7':('JX-PPA-029','5188','not in log',''),
'PN-8A':('JX-PPA-030','5272','85443611',' ( ET; USPTO date Dec 1)'),
'PN-8BC':('JX-PPA-031','9960','85443891',' ( ET; short title used)'),
'PN-8D':('JX-PPA-033','5321','85444032',' ( ET)'),
'PN-8E1':('JX-PPA-034','8938','85444270',' ( ET)'),
'PN-8E2':('JX-PPA-035','3190','85444274',' ( ET; includes H5 spacer)'),
'PN-9A':('JX-PPA-037','4029','85503290',''),
'PN-9B':('JX-PPA-038','5889','85503390',''),
}
RSRC={}
for n in ['PPA-1','PPA-2','PPA-3','PPA-4','PPA-5','PPA-6','PPA-FS-A','PPA-FS-B','PPA-FS-C','PPA-FS-D','PPA-FS-E','PPA-FS-F','PPA-FS-G','PPA-14','PPA-15']:
    RSRC[n]='standing/STANDING-2026-11-26.md (app no.); 09-new-ideas/screenshots-/t3296ua1-submissions.pdf (the Patent Center "18 Submissions" print: PC#, receipt date, app no.); inbox-review/INBOX-REVIEW-2026-11-26.md (receipt email times)'
RSRC['PPA-16']='ppa-16-packet-2026-11-24/README.md status line; t3296ua1-submissions.pdf'
RSRC['PPA-17']='ppa-17-packet-2026-11-24/README.md STATUS; 10-filing-packet/FILING-PACKET-INDEX.md line 292; t3296ua1-submissions.pdf'
RSRC['PPA-18']='t3296ua1-submissions.pdf; inbox-review/INBOX-REVIEW-2026-11-26.md; counsel/COUNSEL-DEC7-QUESTIONS.md lines 360-370 (packet README still says DRAFT, NOT FILED)'
for n in ['PPA-20C','PPA-19','PPA-20A','PPA-20B','PN-4','PN-3','PN-6','PPA-20D','PN-7']: RSRC[n]='09-new-ideas/run-file-packets-/FILED-LOG.md (packet README still says "Nothing filed")'
for n in ['PN-8A','PN-8BC','PN-8D','PN-8E1','PN-8E2']: RSRC[n]='09-new-ideas/chain-coverage-/FILED-LOG-.md (packet README still says "Nothing filed")'
RSRC['PN-9A']='packet-JX-PPA-037-PN-9A/README.md "## FILED" section; receipts/USPTO-receipt-record-PN-9A-64210233.pdf'
RSRC['PN-9B']='packet-JX-PPA-038-PN-9B/README.md "## FILED" section; receipts/USPTO-receipt-record-PN-9B-64210235.pdf'
# upload-file status notes
U={}
for n in ['PPA-1','PPA-2','PPA-3','PPA-4','PPA-5','PPA-6','PPA-FS-A','PPA-FS-B','PPA-FS-C','PPA-FS-D','PPA-FS-E','PPA-FS-F','PPA-FS-G','PPA-14','PPA-15']:
    U[n]='Named as the upload file in 10-filing-packet/FILING-PACKET-INDEX.md; SHA matches 10-filing-packet/SHA256SUMS.txt. File mtime (Nov 26 13:26-13:27 PT) is the box-restore time, so mtime cannot show it predates filing. Byte-for-byte identity with the USPTO copy is not proven on disk.'
U['PPA-16']='README: "Upload PDFs frozen at the  build (see SHA256SUMS)"; SHA matches packet SHA256SUMS.txt. The folder also has PPA-16-COMBINED-upload-set.pdf (single-file option); which of the two was uploaded is not recorded. Unclear.'
U['PPA-17']='FILING-PACKET-INDEX line 292 records the filed spec+claims SHA c5c28429... and says spec+claims 56 pp + drawings 61 were filed. Local SHA matches.'
U['PPA-18']='SHA matches packet SHA256SUMS.txt. README still says "DRAFT, NOT FILED". Folder also has PPA-18-COMBINED-upload-set.pdf; which file was uploaded is not recorded. Unclear.'
for n in ['PPA-19','PN-4','PN-3','PN-6','PN-7','PPA-20D']:
    U[n]='Only spec PDF in the packet folder; mtime before filing; FILED-LOG does not name the file or record a SHA. Inferred, not recorded.'
U['PPA-19']+=' Same SHA as ppa-19-packet-2026-11-27/PPA-19-specification.pdf.'
U['PPA-20A']='FILED-LOG says "v2 spec 28pp + drawings 53"; local v2 spec is 28 pp. v1 spec also in folder (not filed per log). No SHA in log.'
U['PPA-20B']='FILED-LOG says "v2 spec 26pp + drawings 35"; local v2 spec is 26 pp. v1 also in folder. No SHA in log.'
U['PPA-20C']='FILED-LOG does not say v1 or v2; it records the size fee 3085 "not offered", which fits the 106-sheet v2 set (v1 = 52 sheets). MASTER-SUMMARY- says to upload v2. Not recorded directly. Unclear.'
for n in ['PN-8A','PN-8BC','PN-8D','PN-8E1','PN-8E2']:
    U[n]='Only spec PDF in the packet folder; mtime Nov 30 8:18-, before filing; FILED-LOG- does not name the file or record a SHA. Inferred, not recorded.'
U['PN-9A']='Only spec PDF in folder; mtime  before filing; README FILED section does not record a SHA.'
U['PN-9B']='Only spec PDF in folder; mtime  before filing; README FILED section does not record a SHA.'
# ---------- per-filing the words (what it was supposed to be) ----------
H={
'PPA-1':['Row #1 words: "..." (; src/starhitch.txt)','SPLITBAY Project-tooling share logged at  (Nov 6 msg 1): "FSD trailer mobile mechanic, two humanoid robots + robot arms, splits in two revealing a hydraulic ramp lift, stocked with parts, split tech like a launch-tower arm" (quoted in run-file-ready-phase5-/CLAIM-REVIEW-SHEETS--v4.md line 388)'],
'PPA-2':['Row #2 words: " ... unsinkable" (; #0082)',' (, folded into row #2): waste heat may be reused to melt pykrete to add water'],
'PPA-3':['Row #2 (same pykrete/hull line, Nov 9; src/pykrete*.txt; PPA-2, PPA-3)'],
'PPA-4':['#0060 (): "."'],
'PPA-5':['#0080 (): "... ."','#0085 (): "."',' (): ""',' (): ""',' (): "?"','Aug 18, 2026 Project-tooling share (logged at ): "Combine with satellites to make work for optimal non stop sunlight to power the satellites and Texas hub to market energy."'],
'PPA-6':['Row #5 words: "" (Nov 9; src/swiftforge.txt)'],
'PPA-FS-A':['FS family built from the fresh-sim words Nov 16-22 (packet index: optical memory hold-until-change, value-dependent path; Nov 22 supplement claims 26-34). Row-level words: CHAIN-LEDGER- rows assigned to FS-A (see item table).'],
'PPA-FS-B':['Packet index: intake cone, inner door, indexing release (+ Nov 22 supplement claims 25-28). Row-level words: ledger rows assigned to FS-B.'],
'PPA-FS-C':['Packet index: multi-lane path family, loss-map placement, branching (+ Nov 22 supplement claims 28-59 from -). Row-level words: ledger rows assigned to FS-C.'],
'PPA-FS-D':['Packet index: edge-length store, front buffer, local recycle. Row-level words: ledger rows assigned to FS-D.'],
'PPA-FS-E':['Packet index: function-placed material regions, sectioned unit, functional rack frame. Row-level words: ledger rows assigned to FS-E.'],
'PPA-FS-F':['Packet index: control layer coordinating the apparatus (no product name). Row-level words: ledger rows assigned to FS-F.'],
'PPA-FS-G':['Packet index: container and rack enclosures, wall-and-floor racks, flood / empty / seal.',' (): ""',' (): ""'],
'PPA-14':['Packet index "What it covers" (added Nov 22, ): the CUDA-replacement side - hybrids, sealed matching zone, tier unlocks, whole-difference rounding, four-piece ladder.'],
'PPA-15':['Added Nov 22 on the  go; marking, one-way containment, sealed-bubble hand-off, owner-controlled stopping (packet index).'],
'PPA-16':[' (): "... ..."; : ""','Item words per section: ppa-16-packet-2026-11-24/private-notes/PPA-16-SOURCE-TRACE-AND-CHECKS.md (, - and others)',' (): "."'],
'PPA-17':['Item words per section: ppa-17-packet-2026-11-24/private-notes/PPA-17-SOURCE-TRACE-AND-CHECKS.md (the PICK , , #33, #92, #96, #125, #138-140, #194, #202, #208, #267, /, merges -)'],
'PPA-18':['ppa-18-packet-2026-11-24/private-notes/PPA-18-SOURCE-TRACE-AND-CHECKS.md: #286 (-), #287 (-), #288 (), #289 (). Trace notes the exact - texts were not relayed; wording built from the words log per .'],
'PPA-19':['Authority  /  (packet README); rows #295, #300, #301, #302, #305 (standing/STANDING-2026-11-26.md section 2).'],
'PPA-20A':[' (Nov 28): "... "; : "."',' (Dec 3): ""'],
'PPA-20B':['Same parts/assembly words as PPA-20A (-; ).'],
'PPA-20C':['Same parts/assembly words (-);  (Nov 30): 20C to be ready to file that day (MASTER-SUMMARY-).'],
'PPA-20D':['Build detail for PPA-19 (run-ppa20d-); ledger rows assigned to 20D.'],
'PN-4':['Improvements across the 18 filed (MASTER-SUMMARY-);  license-chain modes; ledger rows assigned to PN-4.'],
'PN-3':['Pumped thin-fin cooling block (MASTER-SUMMARY-); ledger rows assigned to PN-3.'],
'PN-6':['Steam-riser-preserving heating retrofit (MASTER-SUMMARY-).'],
'PN-7':[' (Nov 29, P53): "..."; ; held sewage combination omitted ( "not sure").'],
'PN-8A':[' (): "Go thru catalogs and log everything... Then figure out what isn\'t covered."; ;  approval: "". Rows sent to 8A: GAP-LIST-.'],
'PN-8BC':['Same //. #366 carrier:  quoted in filed p.17;  (Dec 3): ""; : "...."; : "."'],
'PN-8D':['Same //; rows sent to 8D: GAP-LIST-.'],
'PN-8E1':['Same ; 752 version gaps placed (GAP-LIST- "Version gaps"); picks from the  combine.'],
'PN-8E2':['Same ; versions; H5 prism-face spacer from .'],
'PN-9A':[' (): "I approve pn9a claims."; #380 Rubik rooms (/); #381 altermagnet layers; P-max to ceiling (design rule ).'],
'PN-9B':[' (): ""; go recorded in packet-JX-PPA-038-PN-9B/PN-9B-claim-review.md line 128: "" (tNu not found in the words log).'],
}
# ---------- hand-checked facts per filing (spec contents / missing) ----------
F={
'PPA-1':'Title: self-propelled long-body service and care vehicle with interlocked deployable work bay; claim 1 vehicle with lift interlocks; robot arm 54 in work bay (pp.3,6-8,10-11). "Split in two / down the middle": not found in the PPA-1 text (my search;  same). First appears in PPA-20A p.6 "The body splits in two down the middle" (filed Nov 30, 2026, own date).',
'PPA-5':'Title: "ORBITAL SOLAR COMPUTE BLOCKS IN A DAWN-DUSK ORBIT THAT OFFLOAD GROUND COMPUTING LOAD, AND RECHARGEABLE ENERGY RETURN PACKS". p.2 [0006] and claim 1 (p.5): "wherein no electric power is transmitted from the spacecraft to the ground." p.4 [0018]: "Only data crosses the atmosphere; no electric power is beamed from the compute block 100 to the ground." p.6 Abstract: "...no electric power is beamed to the ground." Energy reaches the ground only by return packs ([0007], [0019], claims 7-16). HelioMesh, Sunreach, Texas: 0 hits. Ground station 160 receives data only. The words (-) say PPA-5 is supposed to have power to Earth and that the packs were something else. The spec text and the words differ on this point; that is the fact recorded here.',
'PPA-FS-G':'Container/rack enclosures, flood/empty/seal; p.1 uses "test" only as "test shape ... tests with that shape, not that hexagon is best". No test results or numbers with units in the filed text (0 numeric-with-unit tokens).',
'PN-8BC':'p.17 section 8.20 quotes  carrier words [#366]; parts 5200-5202 in FIG. 20. None of the 13 optional claims uses "carrier" / "deployable pack" / #366 (, re-checked: "#366" appears on p.17 only). HelioMesh rows #322/#323/#365/#369/#375 and #354/#370 were moved to held PN-8H before filing ().',
'PN-9B':'Plug-in memory stick family; p.3 "Figures in this section are first-order model estimates (sim) ... They are not measurements. Ranges are worst / mid / best."; p.4 "Duty values are assumed." (Syldrun duty 0.7 / 0.5).',
'PN-9A':'Single-unit stacked processor ("crystal unit"); p.3 "All figures below are illustrative model estimates from first-order calculations. They are not measurements ... worst / mid / best"; p.11 "first-order model estimates ... with assumed inputs"; p.12 "A mechanical room turn or slide is assumed to take 10-100 ms."',
'PPA-16':'Chambered energy/signal cable paths, full-volume carrier packing, superunit; p.7/p.17/p.18 FIG. 34 comparisons "under worst, middle, and best example assumptions ... geometry from example sizes and known packing math, not measurements"; p.20 link-loss values "illustrative values from known formulas, not measurements". optional note at  (words log) lists what the spec does contain (packed path, both-side ports, superunit, pile-in container/room/wall/flooding, short light/radio); the word RACKLINK is not in the spec, the arrangement is described.',
'PPA-14':'p.10 [section]: "Model parameters were assumptions, the vendor side was simulated, and the cryptography used in the model was a stand-in. These were internal tests, not hardware measurements, and no performance figure is asserted in this application."',
}
# ---------- batch-level: pre-filing max record, gaps, held-out ----------
BATCH={}
nov23=['PPA-1','PPA-2','PPA-3','PPA-4','PPA-5','PPA-6','PPA-FS-A','PPA-FS-B','PPA-FS-C','PPA-FS-D','PPA-FS-E','PPA-FS-F','PPA-FS-G','PPA-14','PPA-15']
for n in nov23:
    BATCH[n]=dict(
max="""No record on disk says the content of this filing was maxed to the P ceiling before the Nov 23 filing. Records before it (dated in file name / "Written" line; folder mtimes are the Nov 26 restore time):
- 09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/STEP4-READY-TO-MAX-2026-11-20.md (as of ): "Status: READY-TO-MAX. The full max has not been run." Also: "Mid ceiling about 5.0; 5.6 mid was not reached."
- same folder BANDWIDTH-LEVERS-MAX-STEP4-2026-11-20.md and CRUSH-2.8TBS-MAX-STEP4-SWEEP-2026-11-20.md (Nov 20): bandwidth max sweeps, model values; mid did not beat 2.8; doubling (5.6) not reached in mid.
- The words:  () "";  (3:41 PM) ".";  (8:46 PM) " 🤔";  (7:19 PM) "Let's file";  (11:09 PM) "Oh ok 👍 let's file review ☺️".
- same folder STEP4-SUPER-COMBINE--2026-11-22.md (Written ): ingest 260/260 rows mapped; "New quantified ev sims this run: 0"; 3,828 pairwise new-knob tests, "Pairs that moved headline ev: 0"; CARD1, CARD2, SYL-S1, SYL-S2 "adjust_keep, still open". It is a combine over the bandwidth ev model, not a per-filing improve-to-P of this spec's content.""",
gaps="""Open before filing: STEP4-SUPER-COMBINE--2026-11-22.md (CARD1, CARD2, SYL-S1, SYL-S2 still open); STEP4-READY-TO-MAX-2026-11-20.md ("Still waiting on a new answer on record: C1, C6, and D2-D6, D8-D10, plus public-lever cards PL2-PL10. Private still open: TC1, TC2, X2"). Parts lists / assembly not in the 18 (, Nov 28).""",
held="""10-filing-packet/FILING-PACKET-INDEX.md notes 3-6: PPA-4 nuclear/SMR wording held out of the packet PDF only (source draft not edited); PPA-3 "nuclear-plant walls" written as "heavy protective walls"; no trade-secret recipes or sealed-card content in any packet file. PPA-14: trade-secret tuning/settings, tier-to-chip mapping, secret timing, prices, code and modeled numbers not in it. PPA-15: product names, kill/duress code mapping, key material, timings, trade secrets, nuclear, demo/marketing strategy kept out.""")
BATCH['PPA-14']['max']+="\n- 09-new-ideas/translator-provisional-/ (Nov 22): packet build; spec p.10 itself records the translator model used assumed parameters and was not a hardware measurement."
BATCH['PPA-15']['max']+="\n- 09-new-ideas/syldrun-safety-provisional-/STEP4-QUICKTEST-.json (): Boolean scenario check of stop routes, \"no invented catch rates or probabilities\"."
BATCH['PPA-16']=dict(max="""No record on disk says PPA-16 content was maxed to the P ceiling before filing. Before filing ():
- fresh-sim-2026-11-16/work-step4b-2026-11-20/STEP4-LOSSCUT--2026-11-24.md (12:07 AM): "Official leftover numbers did not move."
- STEP4-HOSESNAKE--2026-11-24.md (12:22 AM): ev stays 1.609, needs_sim True.
- BEST-TIERS--2026-11-24.md (1:15 AM): "Official leftovers sit below their own bars. Energy door 1.875 is still below the 2.8 pass bar (about 0.670 of that bar). CARD1 mid 4.888 vs 5.000 and best 18.476 vs 21.238 ..."
- RACKLINK--2026-11-24.md (2:31 AM): "Official leftovers not moved."
- The words  (~1:46 AM): "." and  (2:52 AM): " 😄 ... , ..." (recorded verbatim; not read here as a ceiling result).""",
gaps="Official leftovers below their bars (BEST-TIERS-); open cards as in the Nov 23 batch.",
held="Not separately recorded in the packet README; private-notes marked DO NOT UPLOAD.")
BATCH['PPA-17']=dict(max="""No record on disk says PPA-17 content was maxed to the P ceiling before filing (). Before filing, eight step-4 runs on Nov 24 fed it: coreconv-step4- (12:00 PM), energyconv-step4- (12:28 PM; e.g. "photon ceiling 0.928 / 0.938 / 0.961; laser wall-plug OPEN"), flint-step4- (2:05 PM), latch-step4- (2:10 PM), vacuum-step4- (2:25 PM), vortex-step4- (2:45 PM), materials-accel-step4- (2:55 PM), bait-step4- (3:05 PM). Each is a scoped step-4 run on one family. None states the filing's content reached P / at limit.""",
gaps="energyconv: laser wall-plug OPEN; BEST-TIERS- leftovers below bars.",
held="README: no separate held list. Spec p.18 numbers are \"public physics limits computed from published constants. They are not measured values\". Size fee 3085 ($90) not paid per log (117 sheets).")
BATCH['PPA-18']=dict(max="""No record on disk says PPA-18 content was maxed to the P ceiling before filing (). Before filing: 09-new-ideas/ref-item14-run/ref-item14-RESULTS.md (header ""): "Sims are first-order pointers, not proof. Unknowns OPEN."; #287 "per-unit savings OPEN"; #288 "converter fraction of ceiling OPEN". CHECKPOINT.md (7:42 PM): "OPEN for later: paste verbatim - into words log and re-check PPA-18 §6.1 against it." H-tree reach sims () are dated after filing (master row #286).""",
gaps="ref-item14-run/CHECKPOINT.md OPEN items; ppa-18-packet private-notes/PRIOR-ART-PPA18.md says a full search is still OPEN.",
held="README: \"NOT in this packet: repo-path/legal/09-new-ideas/ref-item14-run/sealed/\".")
nov30=['PPA-20C','PPA-19','PPA-20A','PPA-20B','PN-4','PN-3','PN-6','PPA-20D','PN-7']
for n in nov30:
    BATCH[n]=dict(max="""The go (, Nov 29): "." Records before the Nov 30 filings:
- 09-new-ideas/run-full-phase1-/RESULTS-.md (; mtime 5:40 PM): Phase 1 full step-4 combine. Has a section "What can still be improved, and what remains open" ("Still improvable in a later improve pass (not done now): ..."). FILING-READINESS-.md: "Neither the 18 filed provisionals nor the extras are file-ready."
- 09-new-ideas/run-file-ready-phase5-/FILE-READY-CHECK-PHASE5-.md (Nov 29 after ): "Result: NOT file ready." Lists items still needing the OK or a drop (PN-4 "level enough" card P57 unanswered; PN-7 sewage ride-through; mark bands).
- 09-new-ideas/run-file-packets-/MASTER-SUMMARY-.md (Nov 30 morning): "They are not a claim that the 10-line file-ready checklist is fully checked. Counsel has not reviewed."
- big-run-/STRENGTHEN-PASS-.md (Nov 27) tags filed items MAXED / HEADROOM (it covers the earlier 18, not these packets).
No record says these packets' content reached P / at limit before filing.""",
gaps="FILE-READY-CHECK-PHASE5-.md items; run-pick5-/PARTS-ASSEMBLY-GAP-LIST-.md (Nov 28); 09-new-ideas/HOLD-LIST-.md (held cards; P20 held); run-55-problems- (problem cards, the owner was to finish the remaining cards).",
held="MASTER-SUMMARY- \"What is excluded\": card P20 (held, ); sewage ride-through + solar trickle + spider dock ( not sure); military sealed B-series (53) and C-series (3); five sealed Syldrun options; nuclear specifics; owner-stop keys/codes/timings; ref-item-14 sealed lanes; trade-secret rows #296-#299, sealed #303/#304; PN-5A-D held for export check.")
pn8=['PN-8A','PN-8BC','PN-8D','PN-8E1','PN-8E2']
for n in pn8:
    BATCH[n]=dict(max="""No improve-to-P run is recorded between  () and these filings (9:06-). chain-coverage- is a catalog/ledger coverage pass; its "chosen by" column cites the  full combine (Nov 29) and registered sims. README-.md calls the packets "file-ready provisional packets". The  record it relies on has "What can still be improved, and what remains open". No record says this content reached P / at limit before filing.""",
gaps="chain-coverage-/GAP-LIST-.md (): \"Remaining gaps after these five packets are filed\": #320 (HOLD), sealed items, version H5 held for verification (later placed in PN-8E2 from ).",
held="Packet READMEs: #320 hurricane stoppers on HOLD; sealed, military, nuclear and PN-5 not in packet;  export/secrecy screen moved space power beaming, space platforms, launch and return, qubit/trapped-ion, rocket/propulsion and shield-type entries to held PN-8H (JX-PPA-036), including HelioMesh rows #322, #323, #365, #369, #375 and #354, #370, #36, #58, #318, #341.")
BATCH['PN-9A']=dict(max="""Already recorded tonight (kept as is): Dec 1 MAXED-AUDIT- (09-new-ideas/maxed-audit-/MAXED-AUDIT-.md, mtime ) did not call PN-9A maxed. It treated reproduced numbers (run-fullrun- re-ran 797 sims, "reproduced the old numbers exactly"; RESULTS-.md mtime ) plus approved claims as the ready note. Its own limits line: "Almost everything is a model with ASSUMED inputs". Rubik rooms #380 added before filing (README update /).""",
gaps="09-new-ideas/run-gpu-block-/GAP-LIST-.md () still had open paper items.",
held="packet-JX-PPA-037-PN-9A/HELD-FOR-COUNSEL.md: wafer-scale crystal P-max (about 43-47 kW, 328 / 538 / 1,000 PF); altermagnet next to qubits; altermagnet cache for CUDA W2; military-tier variants; nuclear-instrument compute; military records/defensive sensors; making recipes and tier-to-chip map (trade secrets). : \"\".")
BATCH['PN-9B']=dict(max="""Already recorded tonight (kept as is): 09-new-ideas/file-ready-/ (the ask  ; outputs/maximprove_.json mtime 7:08 PM; FILE-READY-.md 7:18 PM). One closed-form sim. It records "Bandwidth: AT LIMIT - each path is capped by its slot link". Tower height under 31.25 mm and capacity per stick were not modelled. Syldrun duty 0.7 / 0.5 was optional-assumed. The go (PN-9B-claim-review.md line 128, verbatim): "".""",
gaps="Same GAP-LIST- items for the memory line; MAXED-AUDIT- row #378: \"sims use ASSUMED Syldrun duty; counsel coverage open (ref-item-42)\".",
held="packet-JX-PPA-038-PN-9B/HELD-FOR-COUNSEL.md: bridge/controller part choices, board stack-up and outline (sealed options OI-M5-OI-M7, OI--1-3); tower recipes and tier-to-chip map (trade secrets); military / rad-tolerant / secure-domain variants (sealed).")
# ---------- later related filings ----------
LATER={}
for n in ['PPA-1','PPA-2','PPA-3','PPA-4','PPA-5','PPA-6','PPA-FS-A']: LATER[n]='PPA-20A 64/209,196 (Nov 30, 2026, own date): parts / sub-assemblies / proposed assembly order for PPA-1-6 and FS-A (FIG. 1-7 order charts). PN-4 64/209,213 (Nov 30): improvement families applied to the earlier filings. PN-8A/8BC/8D/8E1/8E2 (Dec 1 USPTO date): chain versions with the earlier filings as hosts.'
for n in ['PPA-FS-B','PPA-FS-C','PPA-FS-D','PPA-FS-E','PPA-FS-F','PPA-FS-G']: LATER[n]='PPA-20B 64/209,206 (Nov 30, 2026, own date): parts / assembly for FS-B to FS-G. PN-4 64/209,213 (Nov 30). PN-8 series (Dec 1).'
for n in ['PPA-14','PPA-15','PPA-16','PPA-17','PPA-18']: LATER[n]='PPA-20C 64/209,170 (Nov 30, 2026, own date): parts / assembly for PPA-14 to PPA-18. PN-4 64/209,213 (Nov 30). PN-8 series (Dec 1).'
LATER['PPA-1']+=' The split body first appears in PPA-20A p.6.'
LATER['PPA-5']+=' PPA-20A p.12 repeats "no electric power is beamed to the ground". PN-8E1 part 5923 (1550 nm receiver strips) and PN-8E2 part 6143 (beacon-locked beams) came from the HelioMesh v2 run, in generic wording, no space/HelioMesh/Texas (). HelioMesh relay chain and ground hub are in held PN-8H (not filed).'
LATER['PPA-19']='PPA-20D 64/209,236 (Nov 30, 2026, own date): build detail for PPA-19. PN-8D (Dec 1) carries rows #111, #147, #316, #345 versions.'
for n in ['PPA-20A','PPA-20B','PPA-20C','PPA-20D','PN-4','PN-3','PN-6','PN-7']: LATER.setdefault(n,'PN-8A/8BC/8D/8E1/8E2 (Dec 1 USPTO date) carry versions of rows first assigned here (CHAIN-LEDGER- "bundle" column).')
for n in pn8: LATER[n]='PN-9A 64/210,233 and PN-9B 64/210,235 (Dec 1, 2026, own dates). Held PN-8H not filed.'
LATER['PN-9A']='None filed after it on disk. PN-9C (JX-PPA-039) held, not filed.'
LATER['PN-9B']='None filed after it on disk. PN-9C held, not filed.'
# ---------- cards / questions (hint-free) ----------
Q={
'PPA-5':['Which of the held PN-8H items (HelioMesh relay chain, ground hub, sun ring, station power) do you want in an upcoming filing, given your  hold for the lawyer?'],
'PPA-16':['What real enclosure sizes (container, room, wall unit, rack cabinet) do you want used for the superunit vs rack comparison?'],
'PPA-18':['What per-unit savings do you want stated for unit energy accounting (#287)?','What converter share of the Carnot ceiling do you want used for the loss-path follower (#288)?'],
'PN-3':['What pump head do you want for each of C, M and P?','What fin-base material and default plate shape per liquid do you want in the claims?'],
'PN-6':['What heat-pump COP curve, power prices, radiator exponent and leak-rate limits do you want used?'],
'PN-7':['What store hours, vault heat-sink size and ice-store size do you want for C, M and P?','What hydro-wheel output do you want stated?'],
'PN-4':['Card P57: what counts as "level enough" for the vehicle?'],
'PN-9A':['What room turn / slide time do you want used for the Rubik rooms?','The wafer-scale P-max is held for counsel; do you want it in an upcoming filing after counsel?'],
'PN-9B':['What tower height do you want modelled?','How much should each stick hold?','What duty does Syldrun run at on each path?'],
'PN-8BC':['Do you want the #366 carrier as its own claim in an upcoming filing, and with which of your engines / batteries / fuels?'],
'PPA-1':['None from this check. The split body is in PPA-20A.'],
}
FIRST_IN_ORDER=['PPA-1','PPA-2','PPA-3','PPA-4','PPA-5','PPA-6','PPA-FS-A','PPA-FS-B','PPA-FS-C','PPA-FS-D','PPA-FS-E','PPA-FS-F','PPA-FS-G','PPA-14','PPA-15','PPA-16','PPA-17','PPA-18','PPA-20C','PPA-19','PPA-20A','PPA-20B','PN-4','PN-3','PN-6','PPA-20D','PN-7','PN-8A','PN-8BC','PN-8D','PN-8E1','PN-8E2','PN-9A','PN-9B']
import csv as _c
BUNDLE={r['row']:r['bundle'].strip for r in _c.DictReader(open(NI+'/chain-coverage-/CHAIN-LEDGER-.csv')) if r['kind']=='ROW'}
HAND={
'PPA-1':[('Body splits in two (SPLITBAY share,  log)',False,'PPA-20A p.6 (Nov 30, 2026)')],
'PPA-5':[('Rechargeable packs that ride up, collect energy and come back down (#0080)',True,''),('Sun power to Earth / Sunreach = HelioMesh / Texas hub (#0085, Aug 18 share; restated -)',False,'not in a filed spec; HelioMesh relay chain and ground hub are in held PN-8H (not filed). PN-8E1 part 5923 and PN-8E2 part 6143 have generic beam/receiver parts (Dec 1 USPTO date)')],
'PPA-FS-G':[('Test results from the full combine ()',False,'no filed spec found with FS-G test results by this check')],
'PN-8BC':[('#366 carrier described ()',True,''),('#366 carrier in the claims (, )',False,'no filed claim found using it')],
'PN-9A':[('#380 Rubik rooms',True,''),('#381 altermagnet layers',True,''),('Wafer-scale crystal P-max',False,'held in HELD-FOR-COUNSEL.md, not filed')],
'PN-9B':[('#378 plug-in memory stick family',True,''),('Tower height under 31.25 mm and capacity per stick (modelled)',False,'not modelled; no filed spec has it')],
}
# tNu date map for "words dated after filing"
BOUND={**{n:2489 for n in nov23},'PPA-16':2759,'PPA-17':2839,'PPA-18':2870,**{n:3599 for n in nov30},**{n:3660 for n in pn8},'PN-9A':3866,'PN-9B':3866}
def after(n,cite):
    m=re.search(r't(\d{4})u',cite)
    return bool(m and int(m.group(1))>BOUND[n])
def labels(n):
    out=[]
    for lab,rx in [('UNFILED DRAFT',r'UNFILED DRAFT'),('optional design choice',r'optional design choice')]:
        ps=pages(n,rx)
        if ps: out.append(f'"{lab}" on pages {ps}')
    return '; '.join(out) or 'none'
rows=[]
md=[]
md.append('# FILED-CHECK-: every filed application, maxed / assumed / ready-note / held-out / coverage check\n')
md.append(f'Written Thursday, Dec 3, 2026, about {datetime.datetime.now.strftime("%-I:%M %p")} PT (America/Los_Angeles). Read-only. Nothing filed, paid, sent, unheld, rewritten, moved or deleted. Patent Center / IFW not opened. Only this folder was written.\n')
md.append('The ask (, ): "". Added (, ): "..."\n')
md.append('Rule used for "maxed" (): , step 4 and max to ceiling are the same thing. Maxed means the paper/PC full combine of the words and options kept going until P would not go further (: real-world results are not the test). Reproduced numbers plus approved claims are not that record. A one-sim run called "at limit" is not that unless the work reached P.\n')
md.append('USPTO rule: 37 CFR 1.53(c) - a provisional application cannot be amended after filing other than to make it comply with the statute and regulations. A later provisional is a new application with its own filing date (35 U.S.C. 111(b)); it does not change an earlier one.\n')
md.append('## 0. Inventory (34 filed) and not filed\n')
md.append('Sources: standing/STANDING-2026-11-26.md; 09-new-ideas/screenshots-/t3296ua1-submissions.pdf (the "18 Submissions" print); inbox-review/INBOX-REVIEW-2026-11-26.md; 09-new-ideas/run-file-packets-/FILED-LOG.md; 09-new-ideas/chain-coverage-/FILED-LOG-.md; PN-9A/9B README FILED sections and receipts/. PN-1 = PPA-19 and PN-2 = PPA-20 build detail (filed as 20A/20B/20C) per run-pn2-fix-/CHANGE-LOG-.md and run-source-check-. No other application is marked filed in any FILED log on disk.\n')
md.append('| # | Filing | App no. | Docket | Conf | PC # | Filed (PT) | Local filed spec PDF | Pages | SHA-256 (spec) | Drawings PDF (pages, SHA-256) | Upload-file status |')
md.append('|---|---|---|---|---|---|---|---|---|---|---|---|')
for i,n in enumerate(FIRST_IN_ORDER,1):
    p=pdfs[n]; d=drw[n]; r=R[n]
    md.append(f'| {i} | {n} | {p[1]} | {r[0]} | {r[1]} | {r[2]} | {r[3]} | `{p[2]}` | {p[3]} | `{p[4]}` | `{d[1]}` ({d[2]} pp, `{d[3]}`) | {U[n]} |')
md.append('\nReceipt sources per filing are in the CSV column receipt_source. Only PN-9A and PN-9B have receipt records in repo-path/legal/receipts/; those two were built from the USPTO email and the screenshots. The other 32 are recorded in logs, READMEs, the inbox review and the Patent Center print.\n')
md.append('**Not filed (listed only, not audited as filed):** PN-9C / JX-PPA-039 (held for counsel, ); PN-8H / JX-PPA-036 (held, HELD-DO-NOT-FILE.txt, ); JX-PPA-040 (#386 lanes; the owner files the owner; not edited); PN-5A-5D / JX-PPA-024A-D (packets exist, no FILED-log entry, export check first); #385 vision draft; NP-1 to NP-6 nonprovisional drafts.\n')
md.append('## 1. Inputs and limits of this check\n')
md.append('- Every spec PDF in the table was read with pdftotext (text in work/txt/). Drawings PDFs were hashed but not read.\n- ref-item-74: no file named ref-item-74 was found on disk. The closest on-disk result of tonight\'s "filed specs vs what noted they cover" check is 09-new-ideas/filings-vs-the-words-/FINDINGS.md (). It is used as one input. It did line-by-line comparison only for PPA-5, the PN-8BC #366 carrier and PPA-1\'s split body.\n- "The items for this filing" (item table per filing) = rows of 09-new-ideas/chain-coverage-/CHAIN-LEDGER-.csv assigned to that filing (filed_app column, or the PN-8 "bundle" column) plus the hand items in the words cited above. Presence was checked by a keyword search of the filed text (scripts/analyze.py). "Not found by keyword" is a pointer for a hand read, not a final finding; the ledger itself marks 155 rows "auto term-match (counsel to confirm)". Items whose words are dated after the filing are marked as such: those words did not exist when it was filed.\n- Numbers (item 5): a number is called assumed here only where the filed text or the pre-filing sim labels it assumed and it is not found in the words log. Other numbers were not called assumed. scripts/numbers.py counts number-with-unit strings in each spec and how many appear verbatim in the words log; not finding a number string there does not make it assumed (the drawings, Project-tooling shares and screenshots were not searched number by number).\n- File mtimes before Nov 26 13:26-13:27 PT were reset by a box restore; dates for those records come from file names and "Written / As of" lines.\n')
md.append('## 2. Where noted to assume or estimate (verbatim; full words log searched for assum / estimat / approximat / ballpark / guess)\n')
md.append('- #0346 (): ""\n-  (): "";  (): ""\n-  (): "Yes". Log note (parent relay, not the words): yes to a physics-estimate sim using published, cited loss figures for public materials applied to the shapes, kept separate from the-only headlines.\n-  (): full verbatim not in the log. Log note (parent relay): where provided no real dimension, size the shapes with public engineering math and published material data.  (), verbatim: ""\n-  (): ""\n- Not counted: "Launch assumption: Starship..." (words log line 8627) is text inside a pasted Project-tooling share, not an instruction on record. Other "guess" hits are the guesses in questions, not instructions to assume.\n- This list is what the log shows. It is not labelled "the 3".\n')
md.append('## 3. Per filing\n')
for n in FIRST_IN_ORDER:
    p=pdfs[n]; r=R[n]; it=items.get(n,[])
    held_moved=[]
    useit=[]
    for x in it:
        bun=BUNDLE.get(x['row'],'')
        if n in pn8 and (bun.startswith('PN-8H') or bun.startswith('HOLD')): held_moved.append(x); continue
        useit.append(x)
    pre=[x for x in useit if not after(n,x['cite'])]
    post=[x for x in useit if after(n,x['cite'])]
    fnd=[x for x in pre if x['found']]; nf=[x for x in pre if not x['found']]
    nm=nums[n]
    md.append(f'### {n} - {p[1]}\n')
    md.append(f'1. **App / conf / docket / filed:** {p[1]}; conf {r[1]}; PC # {r[2]}; docket {r[0]}; filed {r[3]}. Source: {RSRC[n]}. Spec read: `{p[2]}` ({p[3]} pp, SHA-256 `{p[4]}`).')
    md.append('2. **What noted it was supposed to be:** ' + ' | '.join(H.get(n,['(see ledger items below)'])))
    first=re.sub(r'\s+',' ',txt[n])[:0]
    md.append('3. **What the filed spec contains (fact):** ' + F.get(n, f'See title and claims in work/txt/{n}.txt.') + f' Labels on filed pages (fact only): {labels(n)}.')
    b=BATCH[n]
    md.append('4. **Recorded max to P before filing:** ' + b['max'].replace('\n','<br>'))
    lab=nm['near_assumed_label']
    labtxt=', '.join(f"{d['num']} ({'in the words' if d['in_his_words'] else 'not found in the words'})" for d in lab[:14]) or 'none'
    md.append(f"5. **Assumed numbers:** Numbers near an \"assumed\" label in this spec: {labtxt}. Number-with-unit strings in spec: {nm['numeric_with_unit_unique']}; found verbatim in the words log: {nm['found_as_string_in_his_words']} (not found does not mean assumed).")
    md.append('6. **Open paper gap lists before filing:** ' + b['gaps'])
    md.append('7. **Held out of this filing:** ' + b['held'])
    md.append('8. **Later filed applications with related matter (fact; each has its own date):** ' + LATER.get(n,'None found.'))
    hd=HAND.get(n,[])
    hin=sum(1 for h in hd if h[1]); hout=len(hd)-hin
    if hd:
        md.append(f'9a. **Hand-checked items from the words:** in spec {hin}, not in spec {hout}. ' + ' | '.join(f"{h[0]}: {'in this spec' if h[1] else 'not in this spec; '+h[2]}" for h in hd))
    if held_moved:
        md.append('9b. **Rows moved out before filing (, held PN-8H / HOLD, not filed):** ' + ', '.join('#'+x['row'] for x in held_moved))
    md.append(f'9. **The items for this filing vs the filed text (count only):** items on record with words dated before filing: {len(pre)}; found by keyword in this spec: {len(fnd)}; not found by keyword: {len(nf)}. Items assigned here whose words are dated after this filing: {len(post)}.' + (' Hand items: see 2-3.' if n in F else ''))
    for x in nf:
        md.append(f"   - not found by keyword: #{x['row']} {x['name'][:110]} (cite: {x['cite'][:60]}; keywords {x['keywords']}); keyword hits in other filed specs: {', '.join(x['elsewhere'][:5]) or 'none'}")
    for x in post:
        md.append(f"   - words dated after this filing: #{x['row']} {x['name'][:100]} (cite {x['cite'][:50]})")
    md.append('10. **Questions / cards for the owner (hint-free, no values suggested):** ' + (' | '.join(Q[n]) if n in Q else 'None raised by this check.') + '\n')
    rows.append(dict(filing=n,app_no=p[1],docket=r[0],conf=r[1],patent_center_no=r[2],filed_PT=r[3],receipt_source=RSRC[n],spec_pdf=p[2],spec_pages=p[3],spec_sha256=p[4],drawings_pdf=drw[n][1],drawings_pages=drw[n][2],drawings_sha256=drw[n][3],upload_file_status=U[n],his_words=' | '.join(H.get(n,[]))[:600],spec_fact=F.get(n,'')[:600],labels_on_pages=labels(n),recorded_max_to_P_before_filing='none on disk' if n not in ('PN-9A','PN-9B') else 'none on disk (already recorded tonight)',max_record_paths=re.sub(r'\s+',' ',b['max'])[:900],assumed_labelled_numbers=labtxt[:500],num_with_unit=nm['numeric_with_unit_unique'],num_found_in_his_words=nm['found_as_string_in_his_words'],gap_lists=b['gaps'][:400],held_out=b['held'][:500],later_related=LATER.get(n,'')[:500],items_pre=len(pre),items_found=len(fnd),items_not_found=len(nf),items_words_after_filing=len(post),not_found_rows=';'.join('#'+x['row'] for x in nf),hand_items_in_spec=hin,hand_items_not_in_spec=hout,hand_items=' | '.join(f"{h[0]}: {'in' if h[1] else 'not in; '+h[2]}" for h in hd),rows_moved_to_held_before_filing=';'.join('#'+x['row'] for x in held_moved),questions=' | '.join(Q.get(n,[]))))
md.append('## 4. Already checked tonight and kept as recorded\n- PN-9A 64/210,233 and PN-9B 64/210,235: facts as recorded above. This check keeps those facts as recorded and does not reverse them.\n')
md.append('## 5. SHA-256 of every filed PDF read\nSee the inventory table (spec column). Drawings SHA-256 values are listed for the IFW match; drawings were not read.\n')
open(f'{B}/FILED-CHECK-.md','w').write('\n'.join(md))
with open(f'{B}/FILED-CHECK-.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys)); w.writeheader; w.writerows(rows)
with open(f'{B}/SHA256-FILED-PDFS-READ.txt','w') as f:
    for n in FIRST_IN_ORDER: f.write(f'{pdfs[n][4]}  {pdfs[n][2]}\n')
print('ok')
