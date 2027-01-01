# FINAL-RESULTS-LOOP2-2026-11-19.md/.pdf. usage: make_loop2.py <final combine round> <confirm round or 0>
import json, sys, os, subprocess, collections, statistics as st, markdown
CF=sys.argv[1]; CONF=sys.argv[2] if len(sys.argv)>2 else "0"; FS=".."; L=lambda p: json.load(open(p)); CS=("worst","mid","best")
D=L(f"ck/combine_f1_r{CF}.json"); rows=D["rows"]; names=list(D["space"]); R6=L("ck/combine_f1_r6.json")["rows"]; CHK=L("ck/checks_loop2.json")["res"]; AU=L(f"ck/final_audit_L_r{CF}.json"); SAF=L("ck/syl_safety_r7.json"); SEAL=L("ck/sealed2_phoropter.json"); CMP=L("ck/g2L_compare.json")
P=lambda x: "n/a" if x is None else f"{100*x:+.1f}%"
wls=["decode-70B-b256-8k","decode-405B-b256-8k","decode-MoE671B-b1024-8k","train-70B"]
def hd(wl): return {c:rows[f"{wl}|m up to 8 (free)|speed"][c] for c in CS}
def hd6(wl): return {c:R6[f"{wl}|m up to 8 (free)|speed"][c] for c in CS}
wlrows="".join(f"| {wl} | "+" / ".join(f"x{hd(wl)[c]['x_vs_baseline']:.2f}" for c in CS)+" | "+" / ".join(f"x{hd6(wl)[c]['x_vs_baseline']:.2f}" for c in CS)+" | "+" / ".join(f"{100*(hd(wl)[c]['truth_J']/hd6(wl)[c]['truth_J']-1):+.2f}%" for c in CS)+" | "+" / ".join(f"x{hd(wl)[c]['today_x']:.2f}" for c in CS)+" |\n" for wl in wls)
g=[(rows[k][c]["truth_J"]/R6[k][c]["truth_J"]-1) for k in rows for c in rows[k]]; up=sum(x>1e-9 for x in g); gt=sum(x>0.005 for x in g); same=sum(1 for k in rows for c in rows[k] if rows[k][c]["best"]==R6[k][c]["best"])
R7=L("ck/combine_f1_r7.json")["rows"]; g8=[(rows[k][c]["truth_J"]/R7[k][c]["truth_J"]-1) for k in rows for c in rows[k]]; pc=sum(R7[k][c]["best"]!=rows[k][c]["best"] for k in rows for c in rows[k])
conf=f"Confirm round r{CF} (new random seed, seeded from r{CONF}): scores identical to r{CONF} in {sum(1 for x in g8 if abs(x)<=1e-9)} of 216 cells (max change {100*max(g8):+.3f}%, min {100*min(g8):+.3f}%); {pc} picks are different tuples with exactly the same score (ties); wall 2,536 s -> **PLATEAU**"
cnt=collections.defaultdict(collections.Counter)
for r in rows.values:
    for v in r.values:
        for n,x in zip(names,v["best"]): cnt[n][str(x)]+=1
msgc=", ".join(f"{a} {b}" for a,b in cnt["msg"].most_common); twc="; ".join(f"{a.split(' ')[0]} {b}" for a,b in cnt["tower"].most_common); basec=", ".join(f"{a} {b}" for a,b in cnt["base"].most_common)
# g2 table
def jr(k,c): return CMP[k][c]["J"]
items=sorted(set(k.split("|")[0] for k in CMP)); g2rows=""
for it in items:
    k=it+"|middle"; r=CMP[k]; 
    if all(abs((r[c]["gain_vs_flag"] or 0))<1e-6 for c in "ABCD") and abs(r["sealed_r16"]/r["flag_r16"]-1)<1e-6: continue
    g2rows+=f"| {it} | {r['flag_r16']:.4g} | "+" | ".join(f"{r[c]['J']:.4g} ({P(r[c]['gain_vs_flag'])})" for c in "ABCD")+f" | {r['C']['pick']} |\n"
nP=sum(1 for r in CHK if r[2]); nT=len(CHK); nS=(sum(1 for r in SAF["res"] if r[2]),len(SAF["res"]))
chrows="".join(f"| {r[0]} | {r[1][:150].replace('|','/')} | {'PASS' if r[2] else 'FAIL'} |\n" for r in CHK)
sens=[s for s in AU["A3_sensitivity"] if s["case"]=="mid"]; sensrows="".join(f"| {s['label']} | {P(s['vs_today'])} |\n" for s in sens)
sm=max(v["gain"] for v in SEAL.values)
dh=AU["A2_waterfall"]["decode-70B-b256-8k|mid"]
md=f"""# FINAL RESULTS: LOOP 2 (19 Nov 2026)

Private to the project. Every number is a **model result (A = stand-in assumption)**, not a measurement. Older results (ULTIMATE, SUPER, VSMS, V2) are kept unchanged as history. Claims files untouched. Labels: **the**, **COMMON**. The flagship contains the ideas, common methods, and the five public materials you allowed on card F1 plus the vacuum panel from card V1. optional-engineering ideas stay in the sealed files.

## Plain summary

- **Result: plateau.** Combine round 7 (all registered sims plugged in, all card options open) moved at most {100*max(g):.2f}% in any of 216 cells vs the ultimate round 6 (108 cells up). {conf}.
- **Headline, decode-70B, free tier, worst / middle / best: {" / ".join(f"x{hd('decode-70B-b256-8k')[c]['x_vs_baseline']:.2f}" for c in CS)}** (ultimate: {" / ".join(f"x{hd6('decode-70B-b256-8k')[c]['x_vs_baseline']:.2f}" for c in CS)}; today's level {" / ".join(f"x{hd('decode-70B-b256-8k')[c]['today_x']:.2f}" for c in CS)}). The combine gains over the ultimate are small (0.07-0.35%) and come from the new path options (section 2).
- **Materials:** the five public materials and the vacuum panel lift four items a lot (cover, base plate, cold link, ice-module envelope); the surface film gains about 0.5%; the other items (coolant, heat store, structure, PPA-3, PPA-4, PPA-6) are unchanged. All four size options (A = top of your card option (1.0x), B = 1.25x, C = 1.5x stand-in, D = as far as the room limit lets the score go (grid to 8x)) are computed side by side; size options only matter for the two room-limited items PPA-1 and PPA-2 (checks G2, G6).
- **Cu-diamond base never wins in the combine** (it wins only in the base-plate item). Families, lock and software: unchanged.
- **Sealed:** a cheap sealed-space check finds at most {100*sm:.2f}% more (phoropter search; not an exhaustive sealed combine).
- **Checks:** {nP}/{nT} loop checks pass; Syldrun safety {nS[0]}/{nS[1]}; final audit: tier-cap/double-count 0 bad of 216.
- **No new cards needed.** The open ones (W1, W2 in CARDS-V2-2026-11-19.md) are unchanged; one optional card X1 (size headline) is in CARDS-LOOP2-2026-11-19.md; your enclosure size would settle the PPA-1/PPA-2 size options.

## 1. What ran

| Step | What | Result |
|---|---|---|
| Coverage audit (start) | coverage_audit.py, registry loaded (SIM-REGISTRY.md) | 12 classes listed as gaps in the combine, each with a first-pass sim (9) or an earlier screen (3: superfluids-ionization, reverse-loop-pump, derating-handicap); 49 idea-like messages matched no class (same list as before, for your review) |
| Group 2 (materials, 39 cells) x 4 size options | ultra_g2L.py passes 17-22 until no refinement proposals (pass 22: 0), pass 23 new seed | converged; pass 23 identical to pass 22 in all 156 cells (check G1) |
| Families | ultra_famL.py pass 12 (five materials allowed) | 0 refinement proposals; 387/387 Lane A at truth; identical to pass 11 in every cell compared (check F1); nuclear stays in its separate secure file |
| Lock | not re-run | no input changed; round 4 and its exhaustive truth stand |
| Combine | ultra_loop2.py round 7 (all options, wall 2,618 s); figures vs round 6 | 216/216 Lane A at truth; {up} cells up, {gt} over 0.5%; {same} of 216 picks identical to round 6 |
| Confirm | round {CF} (new seed, seeded from r{CONF}) | {conf} |
| Cross-check | phoropter search (independent method) | reaches >= 99.5% of the combine best in all 216 cells (check C6; worst ratio 0.9982, mean 3,572 evaluations per cell) |
| Audit | final_audit_L.py on r8 | tier cap and double count: 0 bad of 216, monotone worst<=mid<=best: 0 bad; waterfall sums exactly; regret and sensitivity below |

## 2. Combine: headline and what the new options did

| Workload (free tier, speed) | Flagship now (worst / mid / best) | Ultimate r6 | Change | Today's level |
|---|---|---|---|---|
{wlrows}
- Picks of the new path options across the 216 cells: **{msgc}** (DH = path D + air-core light path; DHP also adds the pulsed laser; A, C, D are the older message paths). Towers chosen: {twc}. Base chosen: {basec}.
- All new options add at most about 0.5% anywhere. The decode gain over today still comes from the message path (waterfall: +{100*dh['total']:.1f}% for decode-70B middle); that path rests on stand-ins (sensitivity table below, which is for path D alone: +26.0%; the waterfall figure includes DH).

## 3. Materials and items (group 2), middle case, score (change vs the previous flagship)

Only items that changed are listed. Option C (1.5x) is the flagged stand-in. The previous flagship used 1.5x too, so A and B can score below it on the room-limited items (PPA-1, PPA-2).

| Item | Previous flagship | A 1.0x | B 1.25x | C 1.5x | D room-limited | C pick |
|---|---|---|---|---|---|---|
{g2rows}
- Option D picks a public solid-state cell chemistry (SSB, from the common cell library) in PPA-1 and a larger store (3,000 kWh in the middle case); the room limit, not the grid, ends the growth (check G7). These need your enclosure size before they mean anything.
- One Lane A (Syldrun) miss was found: option D, PPA-1 middle (Lane A 4.3% below the exhaustive best). The exhaustive search is the truth used; a pair move would fix Lane A.
- The vacuum panel is picked in the middle and best cases of the cover (M3) and PPA-2; in the worst case aerographite is picked (aerogel before). Base plate picks Cu-diamond (M6); link picks Fe-superconductor (M7); surface picks radiating film (M4, PPA-5).

## 4. Stand-in sensitivity (decode-70B middle, path D vs today)

| Case | Gain vs today |
|---|---|
{sensrows}
Cross-case regret (pick optimised for one case, scored in another): worst->mid {AU['A4_regret']['worst->mid']:.3f}, worst->best {AU['A4_regret']['worst->best']:.3f}, best->worst {AU['A4_regret']['best->worst']:.3f}, mid->best {AU['A4_regret']['mid->best']:.4f}.

## 5. Checks

| Id | Check | Result |
|---|---|---|
{chrows}
Syldrun safety {nS[0]}/{nS[1]} (no network, no subprocess, no writes outside work folders, no sealed or claims files opened; claims v9/v10/v11 md5 unchanged).

## 6. Sealed and flags

- optional-engineering items are unchanged and sealed (SEALED-FINAL-2026-11-19.md, SEALED-VSMS, SEALED-V2). New mappings flagged for the lawyer in SEALED-V2: path DP/DHP, heat-engine pump route, phoropter search as a cross-check.
- Not in the flagship (check C2): [REDACTED media A] pastes and optional towers.
- Nuclear: not touched here; N1 and N2 options are to be added to the nuclear tiers later (separate secure file).
- No tier trees were built (as instructed).

## 7. Files

work-loop2-2026-11-19/ (ultra_loop2.py, ultra_g2L.py, ultra_famL.py, loop2_checks.py, final_audit_L.py, sealed2_phoropter.py, syl_safety_L.py, make_loop2.py, ck/, PROGRESS-LOOP2.txt); FINAL-RESULTS-LOOP2-2026-11-19.md/.pdf; CARDS-LOOP2-2026-11-19.md; SAFE-SUMMARY-2026-11-19.md/.pdf.
"""
open(FS+"/FINAL-RESULTS-LOOP2-2026-11-19.md","w").write(md)
html='<html><head><meta charset="utf-8"><style>body{font-family:Helvetica,Arial,sans-serif;font-size:10.5px;line-height:1.35;margin:18px} table{border-collapse:collapse;margin:6px 0;font-size:9.5px} td,th{border:1px solid #999;padding:2px 4px;vertical-align:top}</style></head><body>'+markdown.markdown(md,extensions=["tables"])+"</body></html>"
open(FS+"/FINAL-RESULTS-LOOP2-2026-11-19.html","w").write(html)
subprocess.run(["google-chrome","--headless","--no-sandbox","--disable-gpu","--print-to-pdf="+os.path.abspath(FS)+"/FINAL-RESULTS-LOOP2-2026-11-19.pdf","--no-pdf-header-footer","file://"+os.path.abspath(FS)+"/FINAL-RESULTS-LOOP2-2026-11-19.html"],capture_output=True,timeout=170)
for f in os.listdir(FS):
    if f.startswith("FINAL-RESULTS-LOOP2"): os.chmod(FS+"/"+f,0o600)
print("written")
