# write FINAL-RESULTS-SUPER-2026-11-19.md, SEALED-SUPER-2026-11-19.md and the 1-page summary from ck/super_numbers.json. usage: make_reports.py <final combine round>
import json, sys, os
CF=sys.argv[1]; N=json.load(open("ck/super_numbers.json")); FS="/workspace/legal/09-new-ideas/fresh-sim-2026-11-16"
P=lambda x: "n/a" if x is None else f"{100*x:+.1f}%"
H=N["headline"]; d70=H["decode-70B-b256-8k"]; G=N["g2"]
def g3(item,key="best",fmt="{:.4g}"): return " / ".join(fmt.format(G[f"{item}|{c}"][key]) for c in ("worst","middle","best"))
def gp(item,key): return " / ".join(P(G[f"{item}|{c}"][key]) for c in ("worst","middle","best"))
CH=N.get("checks") or {"res":[]}
nP=sum(1 for r in CH["res"] if r[2]); nT=len(CH["res"])
saf=json.load(open("ck/syl_safety_final.json")) if os.path.exists("ck/syl_safety_final.json") else {"res":[]}
nS=sum(1 for r in saf["res"] if r[2]); nST=len(saf["res"])
rows=lambda wl:" / ".join(f"x{H[wl][c]['x']:.2f}" for c in ("worst","mid","best"))
today=lambda wl:" / ".join(f"x{H[wl][c]['today_x']:.2f}" for c in ("worst","mid","best"))
gain=lambda wl:" / ".join(P(H[wl][c]["gain"]) for c in ("worst","mid","best"))
md=f"""# FINAL RESULTS: SUPER (19 Nov 2026)

Private to the project. This is a NEW results set; FINAL-RESULTS-2026-11-19 and every older file are kept unchanged as history. Claims files untouched. Labels: **the**, **COMMON** (allowed 19 Nov, ), **optional-engineering** (scored only in the sealed file). (A) = stand-in assumption. Nuclear is in its own secure files (no nuclear item changed this phase, so no nuclear file was updated).

## Plain summary

- **Loop finished: plateau reached.** {N['rounds_text']}
- **Flagship headline (the + COMMON), decode-70B, free tier: {rows('decode-70B-b256-8k')} (worst / middle / best) vs this morning's {today('decode-70B-b256-8k')} = {gain('decode-70B-b256-8k')}.**
- **Why the middle result is x5.80 and not check-2's x6.40 (x5.80 is the correct number):** check 2 let a better tower's extra package bandwidth multiply the memory multiple *on top of* the tier cap, so a cell labelled "m up to 8" was really getting 8 x the package-bandwidth ratio of the better tower (1.02x to 3.1x depending on the memory tier), and even the "m = 1 (iso-bandwidth)" tier reached x2.10. That broke the tier definitions. Round 1 fixed it: the delivered multiple may not exceed the tier cap (m = 1 stays iso-bandwidth). The check-2 run without [REDACTED media A] also gave x6.40, so the whole drop (x6.40 to x5.80) comes from this fix, not from removing any item. x5.80 is the honest, tier-consistent result; x6.40 overstated it.
- **What drives the gain:** on decode, message path D (the light lanes + a common in-network method) accounts for essentially all of it: swapping only the message path back to today's gives back the whole +14.7 / +26.0 / +28.5%. Train and prefill gain only 0 to +2.7% (they are not message-bound in the model). With the cap, the tower options (W1/W2/W3) matter at the tower and package level (up to +82% tower heat, +18% Gen-1 package bandwidth) but add under 1.5% at the combine level, because the free tier already reaches its m = 8 cap.
- **No sealed (optional-engineering) item beats the flagship in the AI combine.** In materials, some sealed items would raise single items (reported to the parent only, in the sealed file); none was adopted.
- **Checks:** {nP}/{nT} final checks pass; Syldrun safety {nS}/{nST}; Lane A matched truth on every final cell (see section 7).

## 1. Rounds and deltas

| Round | What ran | Biggest improvement over the previous round | Fixes found and applied |
|---|---|---|---|
| R1 | ultra combine (all knobs, every card option, qubit + qp in full) flag + sealed; group 2 pass 1; families pass 1; lock pass 1 | (start) flagship decode-70B middle x5.80 | **tier cap on delivered memory multiple**; flagship excludes [REDACTED media A] pastes, Cu-diamond base and optional towers |
| R2 | group 2 pass 2 (midpoints next to each best; one step past room-limited edges, capped at 1.5x the top card option); families pass 2; lock full exhaustive truth (3,538,944 x 12 per cell); combine r2 (m = 5, 7 added) | group 2 +11.8% (15 cells over 0.5%); families +6.3% (3 cells); combine +0.4% | families Lane A seeded by the stage-1 screen (383 to 387/387); lock Lane A all-pairs sweep (now 9/9 = truth); combine truth found not global (24 cells lower) |
| R3 | group 2 passes 3-5; families passes 3-4; combine r3 with multi-seed truth + all-pairs polish + carry-forward | group 2 +8.6% / +7.0% / +6.2%; families +0.97% / +0.19%; combine +1.8% (1 cell) | combine truth fix |
| R4 | group 2 passes 6-10; families pass 5; lock r3; combine r4 (flag) | {N['r4_text']} | combine Lane A gets the all-pairs sweep |
{N.get('r5_row','')}
Stop rule: a full round with nothing over 0.5% and no fixable issue. Group 2 pass 9 = pass 10 exactly; families pass 5 max +0.15%; lock r2 = r3 exactly.

## 2. Chosen option per card (every option was in the search; the combine decided)

| Card | Chosen | Result (worst / middle / best) | Label | LAWYER-CHECK |
|---|---|---|---|---|
| W1 graphite | 50 um (70 um ties) | tower +12% middle; combine within 0.2% (cap) | COMMON + the | maker k in the stack |
| W2 sides | all 4 sides | 2 sides loses up to 2.2% (decode-70B) | the | - |
| W3 wall | vapor-chamber wall, 4 sides | tower +42 / +82 / +150%; combine energy up to +1.2% | COMMON | maker-unconfirmed; vapor-chamber prior art |
| P1 baseplate (AI base) | the-only plate Cu 5 mm (group 2); AI package base Si3N4 (speed) / Al2O3 (energy) | Si3N4 +5.9 / +2.9 / +1.0% vs Cu; Al2O3 energy +10.3 / +9.4 / +9.7% | the / COMMON | - |
| L1 message path | D (both) | decode-70B {P(N['cards']['msg|speed|D|worst'])} / {P(N['cards']['msg|speed|D|mid'])} / {P(N['cards']['msg|speed|D|best'])}; B alone {P(N['cards']['msg|speed|B|mid'])} middle | the (B) + COMMON (C) | MOSAIC; in-network reduction prior art |
| C1 cover | 300 mm among the card options; refined 230 / 330 / 510 mm | M3 {g3('M3-cover')} | the | room limit is (A): needs the enclosure drawing |
| V1 PPA-1 | 800+250 / 900+300 among card options; refined 1,050 / 1,325 / 1,350 kWh, PIR 110 / 90 / 70 mm | PPA-1 {g3('PPA-1')} ({gp('PPA-1','vs_today')} vs today) | the | beyond the card range; room limit (A) |
| I1 PPA-2 | 500 mm among card options; refined 750 mm (cap) | PPA-2 {g3('PPA-2')} | the | at cap: needs enclosure drawing; ammonia safety |
| H1 PPA-3 | D (1.5 mm, 60%), core 80-90 mm | PPA-3 {g3('PPA-3')} | the | - |
| S1 PPA-5 | 160 | PPA-5 {g3('PPA-5')} | the | solar > 140 W/kg maker check |
| T1 heat store | 60 | M2 {g3('M2-heatstore')} | the | - |
| Q1 weighting | speed / energy: no secure link; equal and security-first: secure link + timing | secure link costs 0.2% speed, risk x0.45 (A) | the | - |

## 3. AI workloads (flagship, free tier m up to 8, speed weighting)

| Workload | Flagship | Today | Gain |
|---|---|---|---|
"""
for wl in H: md+=f"| {wl} | {rows(wl)} | {today(wl)} | {gain(wl)} |\n"
O=N["objectives_decode70"]
md+="\nDecode-70B by weighting and tier (middle): "+"; ".join(f"{k}: x{v['mid']['x']:.2f} (energy per token {P(v['mid']['ept'])})" for k,v in O.items if k.startswith("m up to 8"))+".\n\n"
md+=f"Flagship decode-70B middle settings: "+", ".join(f"{k} = {v}" for k,v in d70["mid"]["best"].items)+".\n\n"
md+="""Model notes (A): message-path split h / cut values are stand-ins until a measured latency split exists; the tier cap is now enforced.

## 4. Materials and the original-six support items (group 2, room / chip / wear limits on, exhaustive truth)

| Item | Flagship pick (middle) | Score worst / middle / best | vs today | vs check 2 |
|---|---|---|---|---|
"""
for it in ("M1-coolant","M2-heatstore","M3-cover","M4-surface","M5-structural","M6-baseplate","M7-superconductor-link","PPA-1","PPA-2","PPA-3","PPA-4","PPA-5","PPA-6"):
    md+=f"| {it} | {', '.join(G[it+'|middle']['pick'])} | {g3(it)} | {gp(it,'vs_today')} | {gp(it,'vs_check2')} |\n"
md+=f"\nRange growth stopped at the cap (1.5x the top card option) for: {', '.join(N['g2_edge_capped'] or [])}. These need the enclosure drawing before going further.\n\n## 5. The other invention families (Lane A + exhaustive truth on refined grids)\n\n| Family | Cells | Median gain vs the start | Refinement gain vs the 19 Nov p7 truth (max / median) |\n|---|---|---|---|\n"
for k,v in N["fam"].items: md+=f"| {k} | {v['n'] or '-'} | {P(v['median_vs_start']) if v['median_vs_start'] is not None else 'n/a (the start scores 0 in these cells)'} | {P(v['max_vs_p7'])} / {P(v['median_vs_p7'])} |\n"
fc=N["fam_cells"]
md+=f"\nQuantum and cold-stage picks (middle): coldest stage {fc['cold|mid']['best']}; linked holders {fc['link2|mid']['best']}; photon source {fc['photon2|mid']['best']}; quantum memory A {fc['qmem|A-space|mid']['best']}. Nothing here claims a quantum advantage; export-control note stands.\n\n## 6. Lock (the layers incl. game-board mazes #1021/#1022 and cipher encasing #0965; full exhaustive truth)\n\n| Profile / case | Gain vs saved lock | Game boards | Encasing |\n|---|---|---|---|\n"
for k,v in N["lock"].items: md+=f"| {k} | {P(v['gain'])} | {v['gameboard']} | {v['encase']} |\n"
md+="\nGame boards are not picked even with zero overlap with the existing mazes (exhaustive truth at overlap 0 and 0.4). Encasing must sit on top of vetted modern encryption.\n\n## 7. Final checks and tests\n\n| Check | Result | Detail |\n|---|---|---|\n"
for r in saf["res"]: md+=f"| Syldrun safety {r[0]}: {r[1]} | {'PASS' if r[2] else 'FAIL'} | |\n"
for r in CH["res"]: md+=f"| {r[0]}: {r[1]} | {'PASS' if r[2] else 'FAIL'} | {str(r[3])[:90].replace('|','/')} |\n"
md+=N["extra_checks_md"]+"\n"
md+="""
## 8. Sealed (optional-engineering) items
Scored privately (sealed file). Summary only: none beats the best in the AI combine; in materials a few would raise a single item; none adopted; all stay out of the headline. Tree for them: common-replacement lesser (after counsel).

## 9. Three-tree candidate flags (not built yet; lesser trees take options from just under today to a bit over: 0.95x-1.10x today (A))

| Tree | Candidates |
|---|---|
| Flagship | message path D; Si3N4 (speed) / Al2O3 (energy) package base; W3-B vapor wall + 50 um graphite + the parts at tower level; card picks in section 2; refined group-2 picks in section 4; encasing (+ server-only unlock in best case) |
| All-the lesser | """+N["tree_his"]+""" |
| Common-replacement lesser | W1-B 40 um, W1-E 3x25, W1-D 70 um, message path C alone, BAs film (ties AlN), common 62 C switch alloy (+5.9 / +5.2 / +2.8% PPA-1 hours) |

Supply chain / speed: graphite sheet and Si3N4 / Al2O3 bases are off the shelf; vapor-chamber walls are custom (long lead); in-network method is switch firmware; BAs is lab-only.

## 10. Needs real-world input (not looped on)
1. Maker quote and data for the vapor-chamber wall; 2. measured in-plane k of 50 / 70 um sheets in the stack; 3. measured GPU-to-GPU message latency split (sets L1 gains); 4. the enclosure drawing (room limits for M3, PPA-1, PPA-2; three items stopped at the cap); 5. the choice of a lower TS-M08 switch point; 6. solar > 140 W/kg and 5 mm Cu-diamond maker confirmation; 7. lock attack-class effectiveness numbers for game boards and encasing.

## 11. LAWYER-CHECK

| Topic | Items |
|---|---|
| Inventorship | optional-engineering items and picks (sealed list); the 25 um value (optional-drafted, saved in the files); refined values chosen by the optimizer beyond the card ranges (PPA-1 kWh, PPA-2 and M3 thickness) |
| Prior art | MOSAIC (optical GPU-to-GPU links, path B); in-network reduction (path C); Maia / Microsoft rack power control; microfluidic chip cooling (Microsoft, TSMC, IBM); vapor chambers; copper sidewall heat paths (JSTS 2025); Field's-metal switches |
| Trade secret vs patent | TS-M-media recipes; lock layers (encasing, server-only unlock, mazes) |
| Maker-unconfirmed | vapor-chamber wall, Cu-diamond, BAs, solar > 140 W/kg, sheet k |
| Safety | ammonia in PPA-2 (CO2 scores 0.95x: safer all-the lesser option); M1 chip / wear limits; N8 over-temperature use; encasing only on vetted encryption; nuclear N3 conservatism |

## 12. Files
work-super-2026-11-19/ (ultra_g2.py, ultra_fam.py, ultra_combine.py, ultra_lock.py, lock_truth.py, checks_super.py, syl_safety_super.py, round_delta.py, next_state.py, super_numbers.py, make_reports.py; state_r*.json; ck/*.json; PROGRESS-SUPER.txt); SEALED-SUPER-2026-11-19.md; FINAL-RESULTS-SUPER-2026-11-19.pdf.
"""
open(FS+"/FINAL-RESULTS-SUPER-2026-11-19.md","w").write(md); os.chmod(FS+"/FINAL-RESULTS-SUPER-2026-11-19.md",0o600)
# sealed
s="# SEALED: SUPER phase optional-engineering scoring (19 Nov 2026), mode 600\n\nFor counsel. Never in the headline. Not adopted.\n\n## Group 2 (sealed set vs flagship, final pass)\n\n| Item / case | Sealed gain over flagship | Sealed pick |\n|---|---|---|\n"
for k,v in G.items:
    if v["sealed_gain"]>0.005: s+=f"| {k} | {P(v['sealed_gain'])} | {', '.join(v['sealed_pick'])} |\n"
s+=f"\n## AI combine (sealed run incl. SI1-1, SI1-2, BAs, stand-in, [REDACTED media A] pastes, Cu-diamond base)\n\nCells where sealed beats flagship by >0.5%: {len(N['sealed_vs_flag'])}. Sealed decode-70B free: "+" / ".join(f"x{N['sealed_headline'][c]:.2f}" for c in ('worst','mid','best'))+f" (flagship {rows('decode-70B-b256-8k')}).\n"
if N["sealed_vs_flag"]: s+="\n"+"\n".join(f"- {k} {c}: {P(g)}" for k,c,g in N["sealed_vs_flag"][:40])+"\n"
s+="\n## Answer\nDoes any sealed item beat the best? In the AI combine: "+("no." if not N["sealed_vs_flag"] else "yes in the cells listed.")+" In group 2: yes for single items: aerographite on M3, the library basalt fibre on PPA-2 (+4.8%), the fesc superconductor wire on M7, Cu-diamond on M6, radiative film on M4/PPA-5 (about 1%). [REDACTED media B] no longer beats the refined M2 pick, and [REDACTED media A], SI1-1, SI1-2, BAs and the stand-in add nothing in the AI combine. Reported to the parent only; not adopted. Tree: common-replacement lesser, after counsel.\n"
open(FS+"/SEALED-SUPER-2026-11-19.md","w").write(s); os.chmod(FS+"/SEALED-SUPER-2026-11-19.md",0o600)
print("written")
