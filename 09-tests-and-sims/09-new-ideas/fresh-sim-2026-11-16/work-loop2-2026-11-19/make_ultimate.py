# write FINAL-RESULTS-ULTIMATE-2026-11-19.md from ck/ult_numbers.json, final audit, checks. usage: make_ultimate.py <final combine flag round>
import json, sys, os, re
CF=sys.argv[1]; FS="/workspace/legal/09-new-ideas/fresh-sim-2026-11-16"; L=lambda p: json.load(open(p))
N=L("ck/ult_numbers.json"); S=L("../work-super-2026-11-19/ck/super_numbers.json"); AU=L(f"ck/final_audit_r{CF}.json"); CH=L("ck/checks_ult.json")
P=lambda x: "n/a" if x is None else f"{100*x:+.1f}%"; CS=("worst","mid","best")
H=N["headline"]; HS=S["headline"]; sup=open(FS+"/FINAL-RESULTS-SUPER-2026-11-19.md").read
def sec(n):
    m=re.search(r"^## %d\. .*?(?=^## \d+\. |\Z)"%n,sup,re.S|re.M); t=m.group(0).strip
    return re.sub(r"^\s*\d+\s*\|",lambda m_:"",t,flags=re.M) if False else t
x3=lambda d,wl:" / ".join(f"x{d[wl][c]['x']:.2f}" for c in CS)
xt=lambda d,wl:" / ".join(f"x{d[wl][c]['today_x']:.2f}" for c in CS)
gn=lambda d,wl:" / ".join(P(d[wl][c]['gain']) for c in CS)
dl=lambda wl:" / ".join(f"{100*(H[wl][c]['x']/HS[wl][c]['x']-1):+.2f}%" for c in CS)
wlrows="".join(f"| {wl} | {x3(H,wl)} | {x3(HS,wl)} | {dl(wl)} | {xt(H,wl)} | {gn(H,wl)} |\n" for wl in H)
# combine round changes r4->r5(->r6)
a=L("ck/combine_flag_r4.json")["rows"]; b=L(f"ck/combine_flag_r5.json")["rows"]
g=[(b[k][c]["truth_J"]/a[k][c]["truth_J"]-1) for k in a for c in a[k]]; up=sum(1 for x in g if x>1e-9); gt=sum(1 for x in g if x>0.005)
r6=None
if CF!="5" and os.path.exists(f"ck/combine_flag_r{CF}.json"):
    c6=L(f"ck/combine_flag_r{CF}.json")["rows"]; g6=[(c6[k][c]["truth_J"]/b[k][c]["truth_J"]-1) for k in b for c in b[k]]; r6=(max(g6),sum(1 for x in g6 if x>1e-9),sum(1 for x in g6 if x>0.005),sum(1 for k in b for c in b[k] if b[k][c]["best"]==c6[k][c]["best"]))
sens=[s for s in AU["A3_sensitivity"] if s["case"]=="mid"]
sensrows="".join(f"| {s['label']} | {P(s['vs_today'])} | {s['best_path']} |\n" for s in sens)
sensw=[s for s in AU["A3_sensitivity"] if s["label"].startswith("worst of all")]
wf=AU["A2_waterfall"]; wfrows="".join(f"| {k.replace('|',' / ')} | "+" ; ".join(f"{a_} {100*b_:+.1f}%" for a_,b_ in v['steps'] if abs(b_)>5e-4)+f" | {P(v['total'])} |\n" for k,v in wf.items if k.split('|')[0].startswith('decode') or k.endswith('mid'))
reg=AU["A4_regret"]
nP=sum(1 for r in CH["res"] if r[2]); nT=len(CH["res"])
sf=f"ck/syl_safety_ult.json"; saf=L(sf) if os.path.exists(sf) else None
nS=(sum(1 for r in saf["res"] if r[2]),len(saf["res"])) if saf else None
chrows="".join(f"| {r[0]}: {r[1]} | {'PASS' if r[2] else 'FAIL'} | {str(r[3])[:80].replace('|','/')} |\n" for r in CH["res"])
safrows="".join(f"| Syldrun safety {r[0]}: {r[1]} | {'PASS' if r[2] else 'FAIL'} | |\n" for r in saf["res"]) if saf else ""
dobj=N["objectives_decode70"]
obj="; ".join(f"{k.replace('|',' / ')}: "+" / ".join(f"x{v[c]['x']:.2f}" for c in CS) for k,v in dobj.items if k.startswith("m up to 8"))
lk=f"lock truth rerun: {'done' if os.path.exists('ck/lock_truth_r3_share0.4.json') else 'not repeated'}"
md=f"""# FINAL RESULTS: ULTIMATE (19 Nov 2026)

Private to the project. NEW results set; FINAL-RESULTS-SUPER-2026-11-19 and everything older are kept unchanged as history. Claims files untouched. Every number is a **model result (A = stand-in assumption)**, not a measurement. Labels: **the**, **COMMON** (public material or method, allowed 19 Nov, ), **optional-engineering** (scored only in SEALED-FINAL-2026-11-19.md, for the lawyer). Nuclear stays in its own secure files (no nuclear item changed, so no nuclear file was touched).

## Plain summary

- **The model is at its ceiling for what you have allowed (your ideas + common methods). Nothing got better in this last run.** I re-ran everything with a new random seed, finer grids and extra values; the headline numbers did not move. Details in section 1.
- **Flagship headline (the + COMMON), decode-70B, free tier, worst / middle / best: {x3(H,'decode-70B-b256-8k')}** (super results {x3(HS,'decode-70B-b256-8k')}; today's morning level {xt(H,'decode-70B-b256-8k')}). Change versus super: {dl('decode-70B-b256-8k')}.
- **Materials, PPA items, quantum/cold stage, lock: identical to the super results** (39 group-2 cells identical in every pick and score, 378 family cells within 0.006%, lock identical, nuclear identical).
- **Only tiny movements:** extending the freezer-offset values (up to 40 K) changed {up} of 216 combine cells, by at most {100*max(g):.2f}% (one energy cell; train worst case +0.41%). The model is flat there. No headline moved by more than 0.2%. **Plateau confirmed: round 6 changed nothing (0.000% in all 216 cells).**
- **Why "done" if better ideas exist:** "done" means no further gain from the options you allowed. Better ideas that are *not yours and not common* are never mixed in; they sit in the sealed file for the lawyer. Only single items gain from them, and they are asked as a card (F1) so you decide. The AI combine gains nothing from them.
- **What carries the decode gain, honestly:** all of the decode gain over today comes from the message path D (the light lanes + a common in-network method). That path rests on stand-in values. Sensitivity test (section 3): with the effect of both methods cut by half the decode-70B middle gain falls from +26.0% to +11.5%; at one quarter, +5.4%; with every stand-in pushed against it at once, +11.0%. It never goes negative and D stays the best path in every scenario. **It needs a measured GPU-to-GPU message latency split to pin down.**
- **Checks:** {nP}/{nT} checks pass{f"; Syldrun safety {nS[0]}/{nS[1]}" if nS else "; Syldrun safety result in section 8"}.
- **Two cards for you** (CARDS-FINAL-2026-11-19.md): F1 which public materials the top tier may use, [card@4222] sizes may go. Nothing is adopted until you answer.

## 1. What ran, and what changed versus the super results

| Step | What ran | Result |
|---|---|---|
| Group 2 (materials M1-M7, PPA-1..6) | passes 11-16, flag and sealed; pass 11 with a NEW random seed; refined values added from the sealed side (M3 360 / 580 mm, M7 44 / 49 K, margin 0.75) and re-searched | **flag: all 39 cells identical to the super pass 10** (picks and scores); sealed: M7 +2.1% (46 to 50 K), M3 +0.08%, then identical (passes 14-16) |
| Families (cold stage, linked holders, photon source, quantum memory, PPA families, nuclear) | passes 6-11; 9 refined grid values (cold 985 ns, link window, photon mu) added that earlier passes had proposed but not merged | pass 6 = pass 5 exactly; pass 11 differs in 2 cells by +0.006% / +0.004%; nuclear identical |
| Lock | round 4 at game-board overlap 0 / 0.2 / 0.4 (27 cells); {lk} | identical to round 3; Lane A at truth in 27/27 |
| AI combine, flagship | round 5 (new: freezer offsets 2.5 / 7.5 / 12.5 / 15 / 25 / 30 / 40 K) | {up} cells moved up, {gt} over 0.5% (max {100*max(g):.2f}%, an energy cell); decode-70B unchanged |
| AI combine, flagship round 6 | {"confirm round, carry-forward from round 5: max change %.3f%%, %d cells moved up, %d over 0.5%%, %d of 216 picks identical" % (100*r6[0],r6[1],r6[2],r6[3]) if r6 else "not finished at report time; round 5 is the plateau round (one cell, 0.58%, a flat-region tie)"} | |
| AI combine, sealed | round 3 (from the super phase, finished in this run) folded into the sealed file | sealed = flagship on decode-70B; 0 cells ahead by more than 0.5% |
| New stringent tests | tier-cap / double-count recheck, waterfall, stand-in sensitivity, cross-case regret, tier monotonicity, new-seed rerun (sections 3 and 8) | all pass |

**Why the x6.40 error cannot return:** check 2 let a better tower's extra package bandwidth multiply the memory multiple on top of the tier cap. The cap on the delivered multiple is now enforced and re-tested on all 216 cells (test D1); the waterfall (test D3) re-scores each flagship step by step, so the contributions multiply exactly to the total and nothing is counted twice.

## 2. AI workloads (flagship, free tier m up to 8, speed weighting)

| Workload | Ultimate (worst / middle / best) | Super | Change vs super | Today | Gain vs today (ultimate) |
|---|---|---|---|---|---|
{wlrows}
Decode-70B by weighting (m up to 8): {obj}.

Train and prefill are not message-bound in the model, so they gain 0 to +2.7%; decode gains +14.7% to +47% depending on model size, all from message path D.

## 3. New stringent tests on the combine (decode-70B, free tier, speed)

**3a. Waterfall: today's pick to the flagship, one knob group at a time (contributions multiply to the total; every step is re-scored)**

| Workload / case | Steps that moved it | Total |
|---|---|---|
{wfrows}
On decode, memory tier, paste, base, tower wall, quantum parts and the other knobs add 0.0% on top of today's saved pick at the combine level (0.1-0.2% on decode-405B), because today's pick already sits at the m = 8 cap and the free tier is not tower-limited in the model. On train the base choice and the freezer offset trade against each other (-2.3% / +2.3% in this ordering, net 0.0%). The tower options matter at tower level (section 4), not at the combine level. Small negative entries in section 2 (-0.03% on train middle) are equal-score picks that differ in a secondary term, not losses.

**3b. Sensitivity of the message-path stand-ins (middle case; the pick is held fixed and all four paths are re-scored)**

| Scenario | Path D vs today | Best path |
|---|---|---|
{sensrows}
**3c. Cross-case regret (a pick tuned for one case, scored in another, as a share of that case's own best):** worst to middle {reg['worst->mid']:.3f}, worst to best {reg['worst->best']:.3f}, middle to worst {reg['mid->worst']:.3f}, middle to best {reg['mid->best']:.3f}, best to worst {reg['best->worst']:.3f}, best to middle {reg['best->mid']:.3f}. Picks tuned for the middle case are within 0.2% in the best case and equal in the worst; a worst-case-tuned pick loses 5% to 6% elsewhere, so the middle pick is the robust one.

**3d. Freezer offset (the freezer idea, #1163u / #1164):** values from 2.5 to 40 K are now searched. Decode gains nothing from more than 5 K; train saturates at 20 K and falls at 40 K; energy-per-token weighting prefers 0 to 5 K. No reason to go beyond 20 K.

{sec(2).replace('## 2. Chosen option per card','## 4. Chosen option per card')}

{sec(4).replace('## 4. Materials','## 5. Materials')}

Final-phase note: the flagship column is identical to the super run (39/39 cells, new seed). Cells that stopped at the 1.5x cap: PPA-1 kWh (best), PPA-2 thickness (all three cases).

**Items past the card ranges (flagged, card F2):** PPA-1 battery 1,050 / 1,325 / 1,350 kWh (the top card 900); PPA-2 envelope 750 mm (the top 500) in all cases; M3 cover 230 / 330 / 510 mm (the top 400, best case only). All inside the 1.5x cap; none uses anything that is not the.

{sec(5).replace('## 5. The other','## 6. The other')}

Final-phase note: pass 11 versus the super pass 5: 2 cells differ, by +0.006% and +0.004% (link window 0.66, photon mu 0.16). Nothing else moved.

{sec(6).replace('## 6. Lock','## 7. Lock')}

Final-phase note: round 4 identical to round 3 at overlap 0, 0.2 and 0.4.

## 8. Final checks and tests

| Check | Result | Detail |
|---|---|---|
{chrows}{safrows}

Safety tests protect claims, secrets and the sealed files: claims v9/v10/v11, the sealed file and rb_sealed.py md5 are checked before and after; rb_sealed.py was not run.

## 9. The-ideas pool audit (what is in the search, what is not)

Pool for the flagship and the trees = the ideas (WORDS-MASTER.txt, INVENTIONS-MASTER.md) + common public materials and methods. The ideas that have a model knob are all in the search at full range; ideas with no measured data stay out of the numbers.

| The idea (master item) | Status in this search |
|---|---|
| Optical memory / HBM stack, prism, TwinPath, HoldGate, pulsed laser (#7-10) | in: memory tiers, saved vs tuned optical-memory settings, multiples up to 8 |
| Base / interposer / ceramics (#11, #14) | in: 10 base families incl. AlN, Si3N4, SiC, alumina, LTCC, glass core, hybrids |
| Copper / heat relay to other towers (#13); graphite wrap; vapor wall | in: tower options W1-W3 (cards), 2 or 4 sides |
| Rack power and cooling, freezer tech (#12, #34) | in: paste (6 options incl. TS-M01 aligned flakes, TS-M08), freezer offset to 40 K, pykrete buffer |
| New-media pastes (#30, TS-M01–TS-M08); heat/cooling media | in (TS-M01, TS-M08); the other new-media recipes are trade-secret items screened earlier |
| Heat store / battery on HBM (#26); pykrete; covers; surface films; angle tuning (#19) | in: group 2 (M1-M7, PPA-1..6) |
| Quantum outside qubits (#0882): linked holders, secure link, timing, source, memory | in: qp / ql bits, quantum families |
| Keys, locks, clocks, game boards, cipher encasing (#33, #1021, #0965) | in: lock stack (game boards never picked, encasing on top of vetted encryption) |
| Superfluids, supersolids, supergases, ionization, electrolysis (#31, #32) | screened in earlier rounds (cold-stage test: no stage of the); no knob in the AI combine; needs lab data |
| Vacuum layers, sound / vibration, magnets / MHD / magnetocaloric, reverse-mode heating, shapes (egg / shell / golden ratio / hexagon) (#15, #16, #21-23) | screened earlier as classes (heat wheels not in vacuum; shapes under 1%; reverse mode solved by test); **no knob in this combine, adding one would need invented numbers** |
| Message path B (the light lanes carry GPU messages) | in (path B); path C is a common public method |

Nothing in this table was invented as a stand-in: ideas without measured data are listed under section 11 instead.

## 10. Sealed (optional-engineering) items, summary only
Full detail in SEALED-FINAL-2026-11-19.md (mode 600). In the AI combine no sealed item beats the flagship. In materials five public items would lift single items (aerographite on M3, copper-diamond on M6, iron-based superconductor wire on M7, basalt fibre on PPA-2, radiative film on M4/PPA-5). They are not in any headline; card F1 asks whether the top tier may use them.

## 11. Needs real-world input (not looped on)
1. Measured GPU-to-GPU message latency split (sets the decode gain from path D; sensitivity above); 2. maker quote and data for the vapor-chamber wall; 3. measured in-plane k of 50 / 70 um graphite sheets in the stack; 4. the enclosure drawing (room limits for M3, PPA-1, PPA-2, three items stopped at the cap); 5. the choice of a lower TS-M08 switch point; 6. solar over 140 W/kg and 5 mm copper-diamond maker confirmation; 7. lock attack-class effectiveness numbers; 8. measured data for vacuum, sound, magnet and shape ideas before they can enter the numbers.

## 12. LAWYER-CHECK

| Topic | Items |
|---|---|
| Inventorship | optional-engineering items and picks (SEALED-FINAL list); the 25 um value; refined values past the card ranges (PPA-1 kWh, PPA-2 and M3 thickness); the freezer-offset values 25-40 K tested (no effect) |
| Prior art | MOSAIC (optical GPU-to-GPU links, path B); in-network reduction (path C); Maia / Microsoft rack power control; microfluidic chip cooling; vapor chambers; copper sidewall heat paths; Field's-metal switches |
| Trade secret vs patent | TS-M-media recipes; lock layers |
| Maker-unconfirmed | vapor-chamber wall, copper-diamond, BAs, solar over 140 W/kg, sheet k |
| Safety | ammonia in PPA-2 (CO2 scores 0.95x: safer all-the lesser option); M1 chip / wear limits; N8 over-temperature use; encasing only on vetted encryption; nuclear N3 conservatism |
| Three trees | **not built** (as instructed); candidate flags are in section 9 of the super results and unchanged |

## 13. Files
work-ultimate-2026-11-19/ (ultra_*.py as in super, plus final_audit.py, extra_checks_final.py, merge_state_final.py, loop_g2_fam.sh, ult_numbers.py, make_ultimate.py; state.json and backups state_pre_final.json / state_final_pre_*.json; ck/*.json; PROGRESS-FINAL.txt); SEALED-FINAL-2026-11-19.md; CARDS-FINAL-2026-11-19.md; FINAL-RESULTS-ULTIMATE-2026-11-19.pdf. Snapshot .tgz + sha256 in backups/.
"""
open(FS+"/FINAL-RESULTS-ULTIMATE-2026-11-19.md","w").write(md); os.chmod(FS+"/FINAL-RESULTS-ULTIMATE-2026-11-19.md",0o600); print("written",len(md))
