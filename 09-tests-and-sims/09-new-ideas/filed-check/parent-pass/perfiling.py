# Per-filing content for FILED-CHECK--PARENT (written Dec 3, 2026, PT)
C23 = ("Records before the Nov 23 filings, shared by all 15: "
 "(1) fresh-sim-2026-11-16/work-step4b-2026-11-20/STEP4-READY-TO-MAX-2026-11-20.md, \"As of 20 Nov 2026, \": \"Status: READY-TO-MAX. The full max has not been run.\" "
 "(2) full-max-/STEP4-FULL-MAX--2026-11-20.md, \"Full max step 4 ( GO)\", Nov 20: one main-combine bandwidth model; \"the quantified stack alone still does not clear mid 2.8\"; the unquantified knobs \"still need a proper architecture sim before any new number\". "
 "(3) STEP4-SUPER-COMBINE--2026-11-22.md, \"Written: \": 260/260 rows, 3828 pairwise tests, 0 moved the headline; \"New quantified ev sims this run: 0\"; \"Headlines unchanged\"; CARD1, CARD2, SYL-S1, SYL-S2 \"Still needs a real measured close\". "
 "What these records are: a ready-to-max status note saying the max was not run, then one full-max run in one bandwidth model, then a combine pass with no new quantified sims. No line in them says P was improved until it would go no further, or that the content was at its limit.")
C6 = (" Extra records for PPA-1 to PPA-6: REDO-ALL-INVENTIONS-2026-11-18.md (): \"the original six (PPA-1 to 6) are all here\"; "
 "C3-BEST-VERSIONS-2026-11-19.md, titled \"C3: Max improvements pass and best versions — 19 Nov 2026\": \"Both lanes, worst / middle / best, exhaustive ground truth\", best-version gain per invention in that model, maturity \"M2 modelled + application text on file\"; FINAL-RESULTS-2026-11-19: \"model results [A] (stand-in values)\". "
 "What this is: an exhaustive best-version search inside a model run on stand-in [A] inputs. The record does not say P would go no further.")
C30 = ("The go (, Nov 29): \".\" "
 "Record: 09-new-ideas/run-full-phase1-/RESULTS-.md, \"\", \"Phase 1 full step-4 super-combine\": 2,536 items, 6,428,760 pairs scored once; \"Combine scores are a tag model, not measured performance. Sim numbers are first-order, with assumed inputs\"; \"This job did not run a deep screen\"; section \"What can still be improved, and what remains open\": \"Still improvable in a later improve pass (not done now): ...\". "
 "Later the same night: Phase 2 prior art (), Phase 3 drawings, Phase 4 claims (), Phase 5 check ( and after): \"Result: NOT file ready.\" (record's words). run-file-packets-/MASTER-SUMMARY-.md (Nov 30): \"They are not a claim that the 10-line file-ready checklist is fully checked. Counsel has not reviewed.\" "
 "No improve pass between Phase 1 and the 4:27- filings is on disk (run folders -: full-phase1, prior-art-phase2, drawings-phase3, claims-phase4, file-ready-phase5, audit-, file-packets-, ppa20d-). "
 "What this is: one full combine pass, which itself lists improvements \"not done now\". It does not say P would go no further.")
C8 = ("Record: chain-coverage- (Nov 30, from ; filings 9:06-). A catalog/ledger coverage pass of 2,474 entries. Its \"Chosen by\" column cites the  combine (Nov 29) and registered sims. README-.md calls them \"file-ready provisional packets\" (record's words). "
 "The  record it rests on has \"Still improvable in a later improve pass (not done now)\". No improve-to-P run is on disk between 7:05 PM and the filings. What this is: a coverage pass resting on one combine pass.")
F = {}
def add(k, **v): F[k]=v
NONE_LAB="none found in local text (searched UNFILED DRAFT, optional design choice/PROPOSAL, ASSUMPTION FLAG, PROPOSED, NOT FILED, DRAFT, TODO/TBD)"
add("PPA-1",
 a="Row #1 (, src/starhitch.txt): \"...\" -> service and care vehicle with interlocked work bay and robot arm 54 (pp.3, 6-8, 10-11).",
 b="Split body. The SPLITBAY Project-tooling share, msg 1 (chat dated Nov 6, 2026; relayed , Nov 27): \"Make the trailers split in two revealing a hydraulic ramp...\";  (Nov 27): \"?\". Not in the PPA-1 local text. It is in PPA-20A p.6 and p.28 (filed Nov 30, 2026, own date).",
 c=C23+C6, d="No ASSUMED-labelled value in the local text.", e=NONE_LAB)
add("PPA-2",
 a="#0082 (): \" ... unsinkable\" -> fibre-ice composite, wood pulp/sawdust band 2-14% (p.1, p.3).",
 b=" (): \"....\" Not in PPA-2. Melting to add water is in no filed spec. PN-7 p.2 (Nov 30, own date) has a fibre-ice store that absorbs rejected heat by melting.",
 c=C23+C6, d="No ASSUMED-labelled value in the local text.", e=NONE_LAB)
add("PPA-3",
 a="Row #2 pykrete hull words (Nov 9) -> lightweight hull. Item #20: A (domestic) and B (allied) supply sets at p.2 [0009] and p.5.",
 b="#20 world/global supply (#0697, ; #0798): not in PPA-3 and not in any filed spec.",
 c=C23+C6, d="No ASSUMED-labelled value in the local text.", e=NONE_LAB)
add("PPA-4",
 a="#0060 (): \".\" -> power and compute campus (p.2-4). #17: closed loop and dry coolers at p.4 [0019].",
 b="#17 radiator with the methods: the word radiator is not in PPA-4. PN-4 FIG. 3/4 (Nov 30, own date) list PPA-4 among host applications. Nuclear/SMR wording was held out of this packet PDF (packet index).",
 c=C23+C6, d="No ASSUMED-labelled value in the local text.", e=NONE_LAB)
add("PPA-5",
 a="#0080 (): \"......\" -> return packs: p.2 [0007], p.4 [0019], claims 7-16 (parachute or propulsive landing, claim 12 p.6). Orbital solar compute blocks, 100 MW block (p.3).",
 b="Power beamed to Earth. Local spec text: p.2 [0006] and claim 1 (p.5) \"wherein no electric power is transmitted from the spacecraft to the ground\"; p.4 [0018] \"Only data crosses the atmosphere; no electric power is beamed from the compute block 100 to the ground\"; abstract p.6 the same. The words HelioMesh, Sunreach, Texas, hub, rectenna and receiver are not in it. The words: #0085 () \".\";  () \"\";  \"\";  \"...Sunreach was the new name for HelioMesh ... .\" Earlier record of the beam idea: the Aug 18, 2026 Project-tooling share \"HelioMesh: Texas Beam Constellation Utility\" (saved on the box Nov 27 at private-log/project-tooling-share-heliomesh-texas-nov11/), human turn: \"Start with one beam into Texas\" ... \"One receiver in West Texas\" ... \"make the first option a workable utility not just a demo\". Where filed: no filed spec has HelioMesh, Sunreach-as-beam or Texas. PN-8E1 p.39 part 5923 (1550 nm receiver strips at solar farms) and PN-8E2 p.25 part 6143 (beacon-locked beams) are generic parts (USPTO date Dec 1, own date). PN-8E1 p.48 names \"item #4 (Sunreach orbital compute and return packs (PPA-5))\" as a host name only. The HelioMesh rows #322, #323, #365, #369, #375 were moved to held PN-8H (not filed). Words after filing: #354 (, Nov 29) hitch a ride / return on its own: not in any filed spec; #370 (/) built on Earth, completed in space: not in any filed spec.",
 c=C23+C6, d="No ASSUMED-labelled value in the local text.", e=NONE_LAB)
add("PPA-6",
 a="Row #5 (Nov 9, src/swiftforge.txt): \"\" -> fab park. #22 foil and volcanic glass covers at p.7.",
 b="#22 reverse-mode heating: PN-7 p.4 (Nov 30) and PN-8D p.6 §8.2 (USPTO Dec 1), both own dates.",
 c=C23+C6, d="No ASSUMED-labelled value in the local text.", e=NONE_LAB)
FS={"PPA-FS-A":("#224 pill-capsule fade layer at p.6 [S05] (); #227 filaments only as a conversion-stage alternative p.6 [S06] (); #206 lens-like refocus p.6 [S03]; #213 C-shape path p.6 [S06], claim 34 p.7 (); #225 C-shape with diodes p.5-7 ().","#227 filaments anywhere: only as conversion-stage alternative here and in FS-C p.7, PN-8D p.9."),
"PPA-FS-B":("#221 shaped entry spots by type p.5 [S02] (); #149 feed door p.5 [S01].","#149 'as many as possible', outside distribution and exit roads (): not found in any filed spec."),
"PPA-FS-C":("#108 road system in part p.5-6 (); #148 fuel reserve p.6, p.8 and break/reassemble [S04]; #183 small circles at road sides p.6 [S02] (); #209 ports p.6; #213 p.7 and claim 39 p.10.","#108 cul-de-sacs, autobahn styling, V stacks: only PN-8D p.21 §8.25 and PN-8E1 p.6 (USPTO Dec 1). #148 split-rejoin, front/behind, pit stops: only PN-8D p.25 §8.30."),
"PPA-FS-D":("#117 bounce back / divert at p.1 and p.4 (); #209 heat-assisted conversion p.4.","#117 'stored for other uses': only PN-8D p.8 and PN-8E1 p.21 (USPTO Dec 1)."),
"PPA-FS-E":("#247 silicon feed at p.5 [S02] ().","#247 storecell concept itself and 360-degree periscope: not found in any filed spec; pin-periscope is in FS-C p.5."),
"PPA-FS-F":("#209 codes and jitter p.5-6 ().","-"),
"PPA-FS-G":("Container and rack enclosures, flood/empty/seal (packet index)."," (): \"\". The local text has no test result and no number with a unit; p.1 uses 'test' only as 'test shape'.")}
for k,(a,b) in FS.items:
    add(k,a=a,b=b,c=C23,d="No ASSUMED-labelled value in the local text.",e=NONE_LAB)
add("PPA-14", a="The CUDA-replacement side (packet index, ). #44 tiers, contracts, sold/rented/licensed at p.4-5 [0027].",
 b="#44 component-to-full-equipment tiers (#0744, #1221, #1246): not in PPA-14.",
 c=C23+" Extra: translator-provisional- (Nov 22); the spec itself says p.10 \"Model parameters were assumptions, the vendor side was simulated, and the cryptography used in the model was a stand-in.\"",
 d="p.10 model parameters were assumptions (no values stated in the text). No source in the words found.", e=NONE_LAB)
add("PPA-15", a="Marking, one-way containment, sealed-bubble hand-off, owner stopping (packet index). #131 per-device correct-behavior list at p.32 [0117] and claim 14 p.39 (). Observer brains that observe only to learn, p.2 and p.5.",
 b="Words after filing: #302 (, Nov 26) ask-first, all-undoable observer: not in PPA-15; in PPA-19 p.4 [0012] and p.7 FIG. 9, PPA-20D p.1/p.3 (Nov 30) and PN-8E1 p.19 part 4880 (USPTO Dec 1). #336 (, Nov 27) noise-dampening in reverse: not in PPA-15 (ledger quote is an auto term-match); in PN-8D p.4 FIG. 51 and p.41 §8.51.",
 c=C23+" Extra: STEP4-QUICKTEST-.json (), a Boolean check.",
 d="No ASSUMED-labelled value in the local text.", e=NONE_LAB)
add("PPA-16", a=" () and  \"\"; chambered cable paths, full-volume packing, superunit. #266 RACKLINK at p.5 [0011] (, ).",
 b=" (): \"?\" Not answered by this check beyond the items listed.",
 c="Records before the  filing: STEP4-LOSSCUT- (12:07 AM) \"Official leftover numbers did not move.\"; STEP4-HOSESNAKE- (12:22 AM) ev stays 1.609, needs_sim True; BEST-TIERS- (1:15 AM) \"Official leftovers sit below their own bars. Energy door 1.875 is still below the 2.8 pass bar\"; RACKLINK- (2:31 AM) \"Official leftovers not moved.\"; STEP4-SUPER-COMBINE-- () keeps the official leftover headlines. The words:  \"......\" and  (2:52 AM) \"... , ...\" (the quotes). What these are: scoped single runs that did not move the headlines. No line says P would go no further.",
 d="p.7, p.17-18: worst/mid/best \"example assumptions\" for rack aisles, depths, channel and access space (geometry from example sizes).  (): \"\" (the quote). The example sizes are not from the words; they remain assumed paper inputs.", e=NONE_LAB)
add("PPA-17", a="Sections traced in ppa-17-packet private notes (,  and others). #54 short-lived temps p.22 (); #64 three modes p.22 (); #93 coolants p.10, p.14, p.19 in part (); #103 gate p.6, p.18-19 in part (); #209 converter p.1, p.15-16 (); #92 converter pair p.6, p.8, p.17 [0055] (); #119 small returns p.18 and p.21 (); #279 unified cell p.32 §10.23; bait layer p.30 [0109]-[0112].",
 b="#64 'try storing' mode: not in any filed spec. #93 'supers' and heat-stretch: only PN-8A p.16, PN-8BC p.44, PN-8D p.18. #103 gate encased in pykrete: not in any filed spec. #327 inflated baits (/, Nov 27, after filing): not in any filed spec; PN-8E1 p.5 has only the tag HBAITMARK. Words after filing #347 (, Nov 29) dimples and diodes along a beam: not in PPA-17; in PN-8D p.5 FIG. 54 and p.43 §8.54.",
 c="Records before the  filing (from the earlier pass, not reopened here): eight scoped step-4 runs that day (-), e.g. energyconv \"laser wall-plug OPEN\". Spec p.18: numbers are \"public physics limits computed from published constants. They are not measured values\". No line says P would go no further.",
 d="No ASSUMED-labelled value in the local text.", e=NONE_LAB)
add("PPA-18", a="#286-#289 (-). #245 time crystals p.6 ( is a question); #288 energy-degradation cleaner p.5-6 §6.3 and the p.12 claim ().",
 b="Trace notes say the exact - texts were not relayed; wording built from the words log ().",
 c="Record before the  filing (from the earlier pass): ref-item14-run/ref-item14-RESULTS.md (): \"Sims are first-order pointers, not proof. Unknowns OPEN\"; #287 and #288 OPEN. No line says P would go no further.",
 d="No ASSUMED-labelled value in the local text.", e=NONE_LAB)
N30a={"PPA-20C":("Parts/assembly words (-); : 20C ready to file that day. #279 unified one-or-few cell p.1-3 (, ).","-","No ASSUMED-labelled value; 'not stated in filed text' notes on many pages.","\"optional design choice\" (with \"PROPOSED\") p.1, 4, 8, 9, 10, 24, 25, 29, 30, 31, 42, 43, 47, 49; \"not stated in filed text\" p.6, 26-29, 31-42, 44-47."),
"PPA-19":("Authority /; rows #295, #300-#302, #305. #295 food-security rider p.5 [0018]; #302 learning observer p.4 [0012], p.7 FIG. 9.","#295 self-sufficient farms (): only PN-8A p.35 part 4810. #345 shock dampening / vibration use (, Nov 29): not in PPA-19; in PN-8D p.43 (PPA-18 p.6 vibration harvesters are older).","No ASSUMED-labelled value in the local text.",NONE_LAB),
"PPA-20A":("Parts, sub-assemblies and order for PPA-1-6 and FS-A. Split body p.6 and p.28 (SPLITBAY share; ).","Qubit: p.23 and p.26 say no qubit, core or setting is in filed text.","No ASSUMED-labelled value in the local text.","\"optional design choice\" p.1, 4, 5, 7-13, 16, 19, 24, 26, 27; \"PROPOSED\" p.4, 7-13, 19; \"UNFILED DRAFT\" p.1."),
"PPA-20B":("#149 feed door p.4.","#149 'as many as possible', outside distribution, exit roads: not found in any filed spec.","No ASSUMED-labelled value in the local text.","\"optional design choice\" p.3-7, 19-25; \"PROPOSED\" p.4-7, 21, 22; \"UNFILED DRAFT\" p.1."),
"PN-4":("Improvements across the 18 filed;  license-chain modes. #362 F12 dot ledger p.2-4 (, ).","Not in PN-4: #92 (in PPA-17 p.6/p.8/p.17, PPA-20C p.35, PN-8D p.17); #155 pinhole lasers (; PN-4 pinholes are air/fluid only p.3, claim 96 p.12; in no filed spec); #206 (FS-A p.6 [S03], PN-8D p.31); #213 (FS-A p.6, FS-C p.7, PN-8D p.32-33); #225 (FS-A p.5-7, PN-8D p.35); #349 heat by ions/polarization (; PN-8D p.44 §8.55, PN-8E1 p.7/p.56); #362 Syldrun counting, guessing the next item, HoldGate: not found. Card P57 'level enough': the word level is not in PN-4.","p.1 and p.6: model numbers from ASSUMED inputs.","\"ASSUMPTION FLAG\" p.13: the label says the part names, where-it-goes and what-it-does entries are the optional proposals and that each needs the sign-off before filing; \"PROPOSED\" p.13."),
"PN-3":("Pumped thin-fin cooling block;  () \"\" (the quote; 1.5 mm is in the spec).","-","p.1, 3, 4, 6: pump classes about 2/10/50 kPa, loss coefficients, copper +1/4 to 1/3, sizes (chip 63 mm, tray 190 x 235 mm, rack 450 mm, campus 1 m), default shapes per liquid: ASSUMED. Claims 2-3 and 13 rest on ASSUMED values that the spec flags for the sign-off. RESULTS- line 3: \"All performance numbers are model-only with ASSUMED inputs (pump classes C 2 / M 10 / P 50 kPa, loss coefficients K, fin multipliers)\". Not found in the words (searched kPa, pump head/pressure, 63 mm, copper, pump class).  () \".\" (the quote; which 19 is not recorded).","\"ASSUMPTION FLAG\" p.6 (same wording as PN-4 p.13)."),
"PN-6":("Steam-riser-preserving heating retrofit;  () \"......\".","Domestic hot water: no words of the found (searched hot water, DHW).","p.1, 4, 6, 7: COP curve, prices, radiator exponent 1.3, leak-rate limits, 0.25-0.75 bar range, DHW options: ASSUMED / optional design choices. Prices: the #1245 () \".\" Other values not found in the words.","\"optional design choice\" p.1, 3, 4, 8 (p.1: \"DHW options: ASSUMED optional design choices\")."),
"PPA-20D":("Build detail for the self-building factory (title p.1).","Not in PPA-20D: #22 (PPA-6 p.7, PN-7 p.4, PN-8D p.6 §8.2; #0715 ); #119 (PPA-17 p.18, p.21); #148 (FS-C p.6, p.8 [S04]; split-rejoin, pit stops only PN-8D p.25 §8.30); #183 (FS-C p.6 [S02], PN-8D p.29); #340 denser batteries (; PN-8D p.42, PN-8E1 p.60, PN-8BC p.23).","No ASSUMED-labelled value in the local text.","\"PROPOSED\" p.1, 3, 9, 12 (sub-assembly grouping and assembly order)."),
"PN-7":(" (): \"The ice stores should always be above...\" -> p.2 'Always above (, )'. #22 reverse mode p.4.","Sewage ride-through combination held out ( 'not sure').","p.1, 4, 7: store about 4/16/60 h, vault 1/3/10 kW, ice store 0.5/1/..., hydro wheel 0/40/120 W: ASSUMED. Not found in the words.  () \"\" (the quote). Claim 26 p.7 says the size is \"test-chosen\" ();  itself says \"\".","\"optional design choice\" p.3, 4; \"optional PROPOSAL\" p.7 (\"the earlier assumed cubic-metre figures are not claimed\")."),
}
for k,(a,b,d,e) in N30a.items:
    extra=""
    if k=="PN-3": extra=" Extra for PN-3: run-pick5- RESULTS- (Nov 28), a fin/pump mode sweep on ASSUMED inputs."
    add(k,a=a,b=b,c=C30+extra,d=d,e=e)
N8={"PN-8A":(" (): \"Go thru catalogs and log everything... Then figure out what isn't covered.\"; : \"\". Many items quoted inline as '[#N] The words'. #295 farms p.35 part 4810; #93 supers p.16.","Moved to held PN-8H before filing: #58 rocket-engine/nozzle (, ): not found in any filed spec; #341 trapped ion (): not found in any filed spec."),
"PN-8BC":("#366 carrier described p.4 FIG. 20 and p.17 §8.20 (); #340 p.23; #93 p.44.","#366 is not in the optional claims 1-13 (p.53-55).  (): \"...  (): \".\" Moved to held PN-8H before filing: #322, #323, #365, #369, #375 (HelioMesh rows): HelioMesh, sun ring, ground hub and on-board comms are in no filed spec; PN-8E1 p.50 names 'item #365' only as a combine source."),
"PN-8D":("Many items quoted inline, e.g. #108 p.21 §8.25, #148 p.25 §8.30, #336 p.41 §8.51, #340 p.42, #345 p.43, #347 p.43 §8.54, #349 p.44 §8.55.","Moved to held PN-8H before filing: #36 CPU core and qubits (PPA-17 core only; PPA-20A p.23/p.26 say no qubit in filed text); #318 space version (PPA-19 p.2-3 and PPA-20D p.1-2 name a space-capable cluster; shapes sweep not found); #354 and #370: not found in any filed spec."),
"PN-8E1":("752 version gaps placed (GAP-LIST-); #117 p.21; #302 part 4880 p.19; #349 p.7/p.56; part 5923 p.39 receiver strips.","HelioMesh name: not in it. 'DRAFT' on p.56 is inside the quoted words (: \"...PPA-19 DRAFT (v3)\")."),
"PN-8E2":("Part 6143 p.25 beacon-locked beams; p.27 the words on ask-first.","HelioMesh name: not in it. 'DRAFT' on p.26 is inside the quoted words ()."),}
for k,(a,b) in N8.items:
    e="none of the searched labels outside the quotes" if k in("PN-8E1","PN-8E2") else NONE_LAB
    if k=="PN-8E1": e="\"DRAFT\" p.56 only inside the quote ()"
    if k=="PN-8E2": e="\"DRAFT\" p.26 only inside the quote ()"
    add(k,a=a,b=b,c=C8,d="No ASSUMED-labelled value found in the local text.",e=e)
add("PN-9A", a=" (): \"I approve pn9a claims.\" #380 Rubik's-cube rooms p.1, p.3 FIG. 17, p.10 §6.14 (: \"Sliding cubes, spinning, doors opening...\"); #381 altermagnetic layers p.1, p.3, p.6 §6.9.",
 b="Wafer-scale crystal P-max (about 43-47 kW, 328/538/1,000 PF), altermagnet next to qubits, altermagnet cache for CUDA W2, military variants, recipes and tier-to-chip map: held in packet HELD-FOR-COUNSEL.md, not filed.",
 c="Record: maxed-audit-/MAXED-AUDIT-.md (Dec 1): \"is each of the 381 items at its limit, improvable, or waiting on real testing\"; \"Only 33 rows are at a limit and 278 are waiting on real tests\"; for PN-9A its numbers were \"re-run in the Dec 1 full run and reproduced exactly\" and the claims approvals are quoted. What this is: reproduced numbers plus approved claims; it does not say PN-9A content was improved until P would go no further.",
 d="p.3 and p.11: first-order model estimates \"with assumed inputs\"; p.12 a mechanical room turn or slide is assumed at 10-100 ms. No time in the words (,  give shapes and moves, no time).", e=NONE_LAB)
add("PN-9B", a=" card answer (): \"\"; A/B/C answer (): \"Test all three in the full run and keep them as tiers\";  (): \".\" -> plug-in memory stick family (#378), whole spec.",
 b="Tower height: p.4 \"Tower height in this application is a design choice. It is not yet modelled and is set by test.\" Capacity per stick: not modelled. Bridge/controller choices, board stack-up (OI-M5-M7, OI--1-3), tower recipes, tier-to-chip map, military/rad-tolerant variants: held in HELD-FOR-COUNSEL.md, not filed.",
 c="Record: file-ready-/scripts/s1_maximprove.py, one closed-form sim; output line \"Bandwidth: AT LIMIT - each path is capped by its slot link\" (record's words).  (): \"...\" and go \"\" (the quotes, packet claim-review line 128). What this is: one sim with ASSUMED duty, capped by public slot links.",
 d="p.4 \"Duty values are assumed\" (Syldrun 0.7 / 0.5; s1_maximprove.py line 10 '# ASSUMED duty'). Not found in the words (searched duty and Syldrun near -). The \"inventor's tower energy of about 3.47 pJ/bit\" is derived from an earlier sim (128 W / 4.61 TB/s, PRODUCT-LADDER s19; improve-sizing-) with \"Assumes tower power scales with bandwidth (ASSUMED)\"; 128 W and 4.61 TB/s are not in the words. 31.25 mm / 30 mm module heights and 4.4/11.6/27.7 pJ/bit are public figures.", e=NONE_LAB)
HELDCOMMON15="10-filing-packet/FILING-PACKET-INDEX.md notes 3-6: PPA-4 nuclear/SMR wording held out of the packet PDF; PPA-3 'nuclear-plant walls' written as 'heavy protective walls'; no trade-secret recipes or sealed-card content in any packet file (PPA-14 and PPA-15 trade-secret settings, codes, timings held)."
HELD30="MASTER-SUMMARY- 'What is excluded': card P20 (held, ); sewage ride-through + solar trickle + spider dock ( 'not sure'); military sealed B-series (53) and C-series (3); five sealed Syldrun options; nuclear specifics; owner-stop keys/codes/timings; ref-item-14 sealed lanes; trade-secret rows #296-#299, sealed #303/#304; PN-5A-D held for export check."
HELD8="Packet READMEs: #320 hurricane stoppers on HOLD; sealed, military, nuclear and PN-5 not in packet;  export/secrecy screen moved space power beaming, space platforms, launch and return, qubit/trapped-ion, rocket/propulsion and shield-type entries to held PN-8H (JX-PPA-036), including HelioMesh.  (): \"\"."
for k in F:
    if k in ("PPA-1","PPA-2","PPA-3","PPA-4","PPA-5","PPA-6","PPA-14","PPA-15") or k.startswith("PPA-FS"): F[k]['f']=HELDCOMMON15
    elif k=="PPA-16": F[k]['f']="Private notes marked DO NOT UPLOAD; no separate held list in README."
    elif k=="PPA-17": F[k]['f']="No separate held list in README. Size fee 3085 ($90) not paid per log (117 sheets)."
    elif k=="PPA-18": F[k]['f']="README: 'NOT in this packet: repo-path/legal/09-new-ideas/ref-item14-run/sealed/'."
    elif k.startswith("PN-8"): F[k]['f']=HELD8
    elif k=="PN-9A": F[k]['f']="HELD-FOR-COUNSEL.md (see b)."
    elif k=="PN-9B": F[k]['f']="HELD-FOR-COUNSEL.md (see b)."
    else: F[k]['f']=HELD30
Q={"PN-3":"Q1","PN-6":"Q2, Q3","PN-7":"Q4","PN-9A":"Q5","PN-9B":"Q6, Q7, Q8","PN-4":"Q9"}
for k in F: F[k]['g']=Q.get(k,"none survived the words search")
UP={"PPA-16":"Folder also has PPA-16-COMBINED-upload-set.pdf, PPA-16-specification.pdf and PPA-16-specification-and-claims.pdf; which file was uploaded is not recorded. Uncertain.",
"PPA-18":"Folder also has PPA-18-COMBINED-upload-set.pdf, PPA-18-specification.pdf and PPA-18-specification-and-claims.pdf; which file was uploaded is not recorded. Uncertain.",
"PPA-20C":"v1 (PPA-20C-specification.pdf, 9:04 AM) and v2 (PPA-20C-specification-v2.pdf, 9:19 AM) both in the folder; FILED-LOG does not say which was uploaded. Uncertain."}
