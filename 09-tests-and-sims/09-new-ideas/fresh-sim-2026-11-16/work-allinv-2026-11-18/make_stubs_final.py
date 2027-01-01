import json,subprocess,re
subprocess.run(["python3","make_stubs_doc.py"],check=True)
P='../STUBS-VS-the-IDEAS-2026-11-18.md'
md=open(P).read.split("\n")
O=json.load(open('overflow_check.json')); R=json.load(open('item23_rerun.json')); TS=json.load(open('twin_shadow.json'))
AP=json.load(open('all_applied.json')); C=("worst","mid","best")
def f(x,d=2): return f"{x:.{d}f}"
def sci(x): return f"{x:.1e}"
# --- Section 1 rows
for i,l in enumerate(md):
    if l.startswith("| 2 | What each listed"):
        cells=l.split(" | ")
        cells[-1]=cells[-1].rstrip(" |")+"  (3:19 PM): load and store go to the memory plus a direct cloud server, then add, subtract, multiply, divide or conversion to the codes; tested in Section 16. Still the: commands that are none of these, whose cloud, which code when. |"
        md[i]=" | ".join(cells)
for i,l in enumerate(md):
    if l.startswith("| 18 | The pure"):
        cells=l.split(" | ")
        cells[2]="PARTLY (moved from STILL OPEN at 3:15 PM, , Section 15)"
        cells[-1]=cells[-1].rstrip(" |")+" : layer priority 5 6 4 1 2 3 (runtime/driver, hardware floor, compiler, apps, libraries, language) and ''; tested in Section 15. Still the: what is in each layer of the pure version, extra layers, whether the lowest layer may jump the queue.  (3:20 PM): layers act as a filtering device, tested in Section 17; what each layer checks is still the. |"
        md[i]=" | ".join(cells)
for i,l in enumerate(md):
    if l.startswith("| 4 | Division"):
        cells=l.split(" | ")
        cells[2]="PARTLY ( answer, Section 11; the overflow and non-number parts now answered, three gaps left)"
        cells[-1]=cells[-1].rstrip(" |")+" : too big splits into equal parts, by 0 or 1 works, not-a-number uses the codes, too small grows to optimal size (Section 11). Still the: how many equal parts the chip may use, what 'optimal size' is, what a divide by zero gives. |"
        md[i]=" | ".join(cells)
    if l.startswith("| 12 | Short-path"):
        cells=l.split(" | ")
        cells[2]="SOLVED-BY-the-IDEAS for the size (, 3:08 PM, Section 13); timer length still the"
        cells[-1]=cells[-1].rstrip(" |")+" : '' removes the size number: every command gets a shadow on the short side (hit rate 90.2% / 91.5% / 96.0% worst / middle / best at 20,000 kinds, 99.5% at 1,000 kinds, against 5.9% / 31.8% / 66.5% for the old fixed 16). Gap: how long a shadow stays (the 'if need be'). |"
        md[i]=" | ".join(cells)
md=[l.replace("## 5. Is it a new CUDA? Layer by layer ()","## 5. Is it a new CUDA? Layer by layer (; superseded by Section 14)") for l in md]
L=md; A=L.append
# ---------- Section 11 overflow
A("");A("## 11. The answer to overflow and exceptions (, 3:00 PM) tested")
A("")
A(" (verbatim): \"\". Run in `work-allinv-2026-11-18/overflow_check.py` (20,000 random values per case, exponent ranges and part limits are my stand-ins (A)).")
A("")
b=O['big']
A("**11a. Too big: split into equal parts.**")
A("")
A("| | worst | middle | best |"); A("|---|---|---|---|")
A("| Median number of equal parts needed | "+" | ".join(f"{b[c]['parts_median']:,}" for c in C)+" |")
A("| Every part fits the format | "+" | ".join(f(b[c]['each_part_fits_pct'],1)+"%" for c in C)+" |")
A("| Integer value splits into exactly equal parts (rest is the remainder the owner keeps whole under ) | "+" | ".join(f(b[c]['integer_split_exactly_equal_pct'],1)+"%" for c in C)+" |")
A("| Remainder fits the format | "+" | ".join(f(b[c]['integer_remainder_fits_pct'],1)+"%" for c in C)+" |")
A("| Difference (the whole difference) fits one double | "+" | ".join(f(b[c]['float_difference_fits_one_double_pct'],1)+"%" for c in C)+" |")
A("")
A("Reading: splitting always fits, so nothing is lost; the cost is the number of parts (about 2 in the best case, 5 in the middle, over half a million in the worst case, where the model's values are far beyond the format). Equal parts are exact only when the count divides the value (0% / 24% / 50%); the rest is the whole difference the owner already keeps (), so nothing is rounded away. The words give no limit on how many parts the chip may use.")
A("")
A("**11b. Operations by 0 or 1, and not a number.**")
z=O['zero_one']['worst']
A(f"- x+0, x-0, x*1, x/1, x*0, 0/x, x-x: exact in 100% of 20,000 tries, all three cases. x/0, 0/0 and inf*0 have no number answer, so they fall under the next sentence (not a number).")
A("- Not a number: eight cases to name (quiet NaN, signalling NaN, +infinity, -infinity, divide by zero, too big, too small, invalid). Codes already tested at 20,000-name scale: primes, odds and evens, 1s/0s, alphabet, Roman numerals and Braille cover it (worst-case 15 to 36 slots, error 2.9e-08 to 7.0e-08); tally lines and dots do not cover 20,000 names at the slot cap (naming 8 cases is far fewer; not measured separately).")
cs=O['carriers']
A("- Carriers (8 labels): "+"; ".join(f"{k} {f(v['worst']['success']*100,1)}% / {f(v['mid']['success']*100,1)}% / {f(v['best']['success']*100,1)}%" for k,v in cs.items)+" (worst / middle / best; the magnetic tag is 0% in the worst case because its worst-case time is too long, the bounce bins cannot hold 8 labels in the worst case).")
A("- Checked all, as requested: every code and carrier that covers the case works; the shortest are 1s/0s and odds/evens (15 slots). noted 'use one of my ideas'; which one is the choice, the test shows seven families that do not fail.")
A("")
s=O['small']
A("**11c. Too small: increase to optimal size.**")
A("")
A("| | worst | middle | best |"); A("|---|---|---|---|")
A("| Vendor format flushes to zero | "+" | ".join(f(s[c]['vendor_lost_to_zero_pct'],1)+"%" for c in C)+" |")
A("| Vendor mean relative error | "+" | ".join(sci(s[c]['vendor_mean_rel_error']) for c in C)+" |")
A("| The scaled-up value, max relative error | "+" | ".join(sci(s[c]['his_max_rel_error']) for c in C)+" |")
A("| Scaled value rebuilt in vendor format equals vendor's answer | "+" | ".join(f(s[c]['his_rebuilt_in_vendor_format_equals_vendor_pct'],2)+"%" for c in C)+" |")
A("| Largest scale shift needed (bits) | "+" | ".join(f"{s[c]['scale_bits_max']:,}" for c in C)+" |")
A("")
A("Reading: growing a tiny value before it is lost removes the flush to zero (the error stays at double rounding, 1.1e-16). Re-rounding to the vendor's format matches the vendor's own answer in 99.58% to 99.94% of cases; the rest is double rounding and is covered by the whole difference (). 'Optimal size' is not defined in the words; the test used a power-of-two shift.")
A("")
A("**11d. Status.** Stub 4 stays PARTLY: too big (split), by 0 or 1, not a number (the codes) and too small (grow) are all answered by the words and pass; three things are still the and are a hint-free question with a picture (`open-04-overflow-exceptions.png`): how many equal parts the chip may use before it stops, what size 'optimal' is, and what a divide by zero gives (read here as 'not a number', which is my reading of the two sentences, not the statement).")
# ---------- Section 12 
A("");A("## 12. Item 23 rerun with encrypted-on-entry layouts and shadows (, 3:04 PM)")
A("")
A(" (verbatim): \"?\" Option A:  kept, shadows sealed and never opened. Option B: 'only keep yours' dropped, everything hidden and encrypted, shadows opened only inside the sealed unit. Run in `item23_rerun.py` (encryption on entry adds job time 0.04 / 0.02 / 0.01 per hop, B adds the same again to open; (A) stand-ins).")
A("")
A("| | Option A (sealed, never opened) worst / mid / best | Option B (rule dropped, opened only in the sealed unit) worst / mid / best |"); A("|---|---|---|")
def rr(opt,key,fmt):
    return " / ".join(fmt(R[c]['options'][opt][key]) for c in C)
for lab,key,fmt in [("Match","match",lambda x:f(x*100,4)+"%"),("Link latency (ns)","latency_ns",lambda x:f(x,2)),("Wrong-word rate","wrong_word_rate",sci),("Plaintext window inside the sealed unit (ns)","plaintext_window_ns",lambda x:f(x,1)),("Plaintext seen by the other side","plaintext_seen_by_other_side",lambda x:f(x,1)),("Forgery work, recommended mesh (bits)","forgery_work_bits_mesh",lambda x:f"{x:.0f}"),("Availability when the other side is down","availability_when_other_side_down",lambda x:f(x*100,2)+"%")]:
    A(f"| {lab} | {rr('A',key,fmt)} | {rr('B',key,fmt)} |")
A("")
A("Best layout under encryption on entry (job mean time, pull): "+"; ".join(f"{c}: {R[c]['best_layout']['A']['layout']} {f(R[c]['best_layout']['A']['mean_time'],2)} (A), {R[c]['best_layout']['B']['layout']} {f(R[c]['best_layout']['B']['mean_time'],2)} (B)" for c in C)+". Without encryption, boxes were the only no-sharing layout but 57% slower in the worst case (10.40 against 6.52); encrypted on entry, pooled and sphere keep their speed and nothing readable is shared. Pooled is fastest by under 1%; the sphere holds ciphertext on 19% to 21% of shared units against 100% for pooled, so the sphere is the pick if ciphertext at rest counts.")
A("")
A("**Which option is best:** Option A. Same match, latency and wrong-word rate; no plaintext window at all; and no rule of the is broken at read level. B is better only on availability (it keeps running from the shadow when the other side is down: 100% against 99% / 99.9% / 99.99%) and costs a plaintext window inside the sealed unit (5 / 1 / 0.1 ns). One conflict stays plain: under the literal reading of 'only keep yours', holding the other side's sealed copy still counts as keeping it; it passes only if the rule means readable data. That reading is the to confirm (hint-free: does 'only keep yours' include a sealed copy nobody can open?).  (never cheat steal or lie) depends on both sides agreeing to the copies. **The winner (full DMZ link) does not change;** the layout choice changes from boxes (needed before) to the sphere or pooled with pull. No stub is closed; stub 7 moves forward (layout settled by the words 'best possible'; plus-or-times still open).")
# ---------- Section 13 
A("");A("## 13. The answer to the short-path size (, 3:08 PM) tested")
A("")
A(" (verbatim): \".\" The link is modelled as a sealed, encrypted, key-locked internal link only the side can use (an open backdoor is run only as a control, because it breaks  and ). Run in `twin_shadow.py`: 200,000 lookups, Zipf popularity over 1,000 and 20,000 commands, drift of popularity per case; lookup time short 0.3, long 1.0, link move 0.2 plus 0.05 for the sealed link (all (A)).")
A("")
A("| 20,000 commands | worst hit / time / peak memory | middle | best |"); A("|---|---|---|---|")
for name in ['static top-16 (old TwinPath, stand-in size)','static top-256','infinite shadows, no timers','infinite shadows, expire after 1,000 lookups','infinite shadows, expire after 10,000 lookups','infinite, return-after-timer 10 lookups (no expiry)','infinite, return-after-timer 100 + expire 10,000','capped 1,024 shadows, expire 10,000 (control)','infinite shadows, no timers, OPEN backdoor link (control, breaks /)']:
    row=[TS['U20000|'+c][name] for c in C]
    A(f"| {name} | "+" | ".join(f"{r['hit']*100:.1f}% / {r['lookup_time']:.2f} / {r['mem_kbit_peak']:,.0f} kbit, tap {r['exposure_per_transfer']:.1e}" for r in row)+" |")
A("")
r1=[TS['U1000|'+c]['infinite shadows, no timers'] for c in C]
A("With 1,000 commands the unbounded shadows hit "+" / ".join(f"{r['hit']*100:.1f}%" for r in r1)+" at "+f"{r1[0]['mem_kbit_peak']:.0f} kbit peak.")
A("")
A("Reading: unbounded shadows win on speed and hit rate in every case (lookup time 0.39 / 0.38 / 0.34 against 0.96 / 0.78 / 0.54 for the fixed 16 of the old TwinPath); the only misses are the first use of each command and the drift. They cost memory (about 1.26 / 1.08 / 0.52 Mbit peak at 20,000 commands: 64 bits an entry is my stand-in) and the sealed link adds 0.25 per first use. Timers only save memory and cost hits (expire after 10,000 lookups: memory down 64% (worst) and 73% (middle), hit rate down by 28 and 16 points); a timer is worth having only if memory is short. 'Instant' is read as short-path speed (0.3 of the long path), not zero. The linking channel keeps exposure at the tap share of 7.8e-6 per move when sealed; the open backdoor control reads 100% and is not allowed under the rules.")
A("")
A("**Status: SOLVED-BY-the-IDEAS for the size** (the answer is 'all of them', no number needed). Still the, only if memory is short: the timer length and whether the long side's items come over after a delay (my reading of 'return to the short side'). Hint-free question and picture: `open-12b-shadow-timer.png`. The winner does not change; the TwinPath default of 16 in `swstack/translator/routing.py` is replaced by the shadow table.")
# ---------- Section 14 all applied
A("");A("## 14. Everything settled applied across the software stack (, )")
A("")
A(" (verbatim): \"Apply all this to everything software please\".  (verbatim): \"And all combos\". Method (`all_applied.py`): every settled answer and rule of today ( to ) applied together, then crossed: shadow option (A, B) x layout (pooled, boxes, Venn, sphere) x direction (pull, push down, send up) x key mesh (fastest, recommended, most guess work) x short-path policy (fixed 16, infinite, infinite with expiry, capped with expiry) x link (sealed, open backdoor) x case (worst, middle, best) = 1,152 setups (384 per case).")
tot=len(AP);ok=sum(r['passes_all'] for r in AP)
sealed=[r for r in AP if r['link']=='sealed'];opn=[r for r in AP if r['link']!='sealed']
A("")
A(f"- {tot} setups run; {ok} pass every rule ( read-level, , practical perfect-run bar of under 1e-9 wrong words); all {sum(r['passes_all'] for r in sealed)} of the {len(sealed)} sealed-link setups pass, **0 of {len(opn)} open-backdoor setups pass**. These rule checks are conditions that hold by construction for every sealed setup (and fail for every open link), so they filter rather than rank; the ranking below is the informative part.")
A("- Wrong-word rate with the full stack (latch, check, retries, monitor, self diagnostic, shadow compare): 1.7e-21 / 1.1e-23 / 5.7e-26 per word; failsafe stack alone 7.4e-13 / 4.9e-16 / 2.5e-19; speed cost of the failsafe stack 3.8% / 3.0% / 4.6%.")
best=[r for r in AP if r['option']=='A' and r['layout']=='pool' and r['direction']=='pull' and r['mesh'].startswith('recommended') and r['short_path']=='infinite shadows' and r['link']=='sealed']
best={r['case']:r for r in best}
A("")
A("**Best setup (all rules, worst-case first, forgery work of at least 300 bits):** Option A (sealed shadows never opened), pooled or sphere layout with idle units pulling from the 3 brains, jobs encrypted on entry, recommended key mesh (3 keys, any 2, parallel), unbounded short-path shadows over a sealed key-locked link, the full-DMZ translator (veins8, HoldGate, TwinPath as shadows,  arithmetic, latch-deskew), the failsafe stack, the interference cutoff and self-diagnosis.")
A("")
A("| | worst | middle | best |"); A("|---|---|---|---|")
for lab,key,fm in [("Match","match",lambda x:f(x*100,4)+"%"),("Link latency (ns)","latency_ns",lambda x:f(x,2)),("Short-path lookup time (long path = 1)","lookup_factor",lambda x:f(x,2)),("Short-path hit rate","hit",lambda x:f(x*100,1)+"%"),("Shadow memory (kbit peak)","short_mem_kbit",lambda x:f"{x:,.0f}"),("Job mean time","job_mean_time",lambda x:f(x,2)),("High-priority job time","hp_time",lambda x:f(x,2)),("Forgery work (bits)","forgery_bits",lambda x:f"{x:.0f}"),("Availability if the other side is down","availability",lambda x:f(x*100,2)+"%")]:
    A(f"| {lab} | "+" | ".join(fm(best[c][key]) for c in C)+" |")
A("")
A("Link latency is higher than the old 14.9 / 3.0 / 0.93 ns winner because the shadows ride the link (41 / 6 / 1.2 ns) and the recommended mesh costs more than the fastest (45 vs 41 ns worst case); the fastest mesh is 72 bits of forgery work against 390 for the recommended mesh and 1,290 for the most-guess-work mesh (67.8 ns worst). The trade is the; the table lets the owner pick any.")
A("")
A("### 14a. Every stub with all answers applied")
A("")
A("| # | Stub | Status now | What settles it (the words) | Still the |"); A("|---|---|---|---|---|")
S=[("1","Command list and IDs","PARTLY"," class answer; numbering by primes or odds and evens","Which commands exist (the chip's list)"),
("2","What a command becomes","PARTLY"," load/store to memory plus sealed cloud, then arithmetic or code (Section 16);  'their instruction will turn into my answers';  overflow answer; ","Commands that are not load, store, arithmetic or conversion (compare, jump, wait); whose cloud; which code when. Compare: vendor and the exact answer differ in 33% of compares"),
("3","Vendor list changes","PARTLY","/ sealed shadows carry the other side's list encrypted; failsafe cutoff on mismatch ()","How an update is trusted"),
("4","Division, overflow, conversion","PARTLY"," (Section 11)","Number of parts allowed; 'optimal size'; divide by zero answer"),
("5","Shielding","PARTLY"," cutoff,  everything encrypted; tap 7.8e-6","Which shield pieces on the real wire"),
("6","OS-B what the coder sees","PARTLY"," filtering and locked rooms;  polite;  shown a cutoff or fix","What the coder sees"),
("7","OS-C jobs to the brain","PARTLY"," 3 brains;  best layout (pooled or sphere, pull, encrypted on entry);  priority","Plus or times; how strength and duration are known"),
("8","OS-D unlock","PARTLY"," unlock from main servers;  update and learn","The unlock check; update trust"),
("9","OS-E what runs where","PARTLY"," hybrids carry all CUDA and pure;  backup under 90% load","What runs where per tier"),
("10","Prices","STILL OPEN","none","Everything (stays the)"),
("11","Key-mesh family","PARTLY","/; ranked by forgery work and speed","Which family and reading of 3 keys"),
("12","Short-path size","SOLVED-BY-the-IDEAS (size)"," ''","Timer length, only if memory is short"),
("13","Veins loop topology","PARTLY","","Exact wiring"),
("14","Domino and mahjong tile rules","PARTLY","","Exact tile rules"),
("15","Relay placeholder and erase","PARTLY"," (not used in the best setup: fails  in the worst case)","Placeholder pattern, real erase"),
("16","Test kits","PARTLY","10:30 AM answers","Which suite in which kit"),
("17","Tool beyond front end","PARTLY"," self diagnostic and fixes (detect 99.9999988%, fix 98.8% / 100% / 100%)","What the tool shows"),
("18","Pure version","PARTLY (was open)"," layer priority 5 6 4 1 2 3 (Section 15);  layers as filters (Section 17)","What is in each layer; whether the lowest layer may jump the queue; extra layers"),
("19","Platform name","STILL OPEN","none","The name")]
for r in S: A("| "+" | ".join(r)+" |")
A("")
A("Counts: **1 solved (12), 16 partly, 2 open (10, 19)**; it was 0 solved, 15 partly, 4 open before today's answers.")
A("")
A("### 14b. CUDA coverage table, updated")
A("")
A("| CUDA-equivalent layer | Covered by the design? | What changed today | Still open |"); A("|---|---|---|---|")
A("| Language and programming interface | Open | polite and helpful rules (, ) are tone only | The language, calls and model of the pure version (stubs 6, 18) |")
A("| Compiler and translator | Partly, now the best-covered | command classes (), overflow and not-a-number answer (), short-path shadows (), encrypted shadows (); match 99.9983% worst, 100% middle and best | The command list and what each command becomes (stubs 1, 2); vendor list update trust (3) |")
A("| Runtime and scheduler | Partly | priority sort, backup under 2% below 90% load, 3 brains, best layout (sphere or pooled, pull, encrypted on entry), idle reroute (), learning, self-update () | Plus or times; what runs where per tier (7, 9) |")
A("| Libraries | Open | nothing | Contents of kits and libraries (16) |")
A("| Driver and hardware interface | Partly | not touched | The interface to the chips (2, 18) |")
A("| Tools and debugger | Partly (was Open) | self diagnostic and fixes with the domino and mahjong checks: detect 99.9999988%, fix 98.8% / 100% / 100% () | What the tool shows to a coder (17) |")
A("| Security and access | Partly, the strongest layer | , , , , sealed shadows, interference cutoff, sealed link, key meshes to 1,290 bits | Real wire shielding, unlock check (5, 8) |")
A("")
A("Tally: 0 layers fully covered, 5 partly (compiler/translator, runtime/scheduler, driver, tools/debugger, security), 2 open (language/API, libraries). Whether this is a new CUDA: the translator, security and runtime layers now have a tested design from the words; the language, libraries and the chip interface (the parts a programmer touches) are not set out, so it is not yet a complete CUDA alternative.")

# ---------- Section 15 
LY=json.load(open('layers_check.json'))
A("");A("## 15. The layer priority for the pure version (, 3:15 PM)")
A("")
A(" (verbatim): \"\". The numbers are the parent's example of the public CUDA stack: 1 apps, 2 libraries, 3 language, 4 compiler, 5 runtime/driver, 6 hardware floor. So the order, most important first: **runtime/driver, hardware floor, compiler, apps, libraries, language**, with extra layers allowed if beneficial (a quick-dump layer is the example). Run in `layers_check.py`: 60,000 jobs per case over 8 units, job mix and times are stand-ins (A) (apps 35%, libraries 15%, language 5%, compiler 20%, runtime/driver 15%, hardware floor 10%); load 85% / 80% / 50% worst / middle / best; a state save () every 30 / 40 / 80 jobs costing 4.0 / 2.0 / 0.5 time units inline; the quick-dump layer takes saves at 4x / 8x / 10x speed into a buffer of 3 / 6 / 12 that drains on its own lane (stand-in). Same job stream for every policy.")
A("")
A("Mean wait (time units) by layer, worst / middle / best:")
A("")
A("| Policy | Layer: runtime/driver | hardware floor | compiler | apps | libraries | language (max wait) | all jobs | save stall |"); A("|---|---|---|---|---|---|---|---|---|")
def lrow(pol,q):
    k=f"{pol} | {'quick-dump layer' if q else 'no dump layer'}"
    cells=[]
    for nm in ('runtime/driver','hardware floor','compiler','apps','libraries','language'):
        cells.append(" / ".join(f(LY[c][k]['per_layer'][nm]['mean_wait'],2) for c in C)+(" ("+" / ".join(f(LY[c][k]['per_layer'][nm]['max'],0) for c in C)+")" if nm=='language' else ""))
    cells.append(" / ".join(f(LY[c][k]['mean_wait_all'],2) for c in C)); cells.append(" / ".join(f(LY[c][k]['dump_stall_pct'],1)+"%" for c in C))
    return f"| {pol}, {'with quick-dump' if q else 'no dump layer'} | "+" | ".join(cells)+" |"
for pol in ('the order 5 6 4 1 2 3','first come first served','top-down as shown 1 2 3 4 5 6','reverse (3 2 1 4 6 5)','bottom-up 6 5 4 3 2 1'):
    for q in (False,True): A(lrow(pol,q))
A("")
w,m=LY['worst'],LY['mid']
hk='the order 5 6 4 1 2 3 | no dump layer'; fk='first come first served | no dump layer'; hq='the order 5 6 4 1 2 3 | quick-dump layer'
A(f"Reading: the order does what requested for the top layers: in the worst case runtime/driver waits {f(w[hk]['per_layer']['runtime/driver']['mean_wait'],2)} and the hardware floor {f(w[hk]['per_layer']['hardware floor']['mean_wait'],2)}, against about {f(w[fk]['per_layer']['runtime/driver']['mean_wait'],1)} for first come first served (about 95% less). The price is paid by the bottom: language waits {f(w[hk]['per_layer']['language']['mean_wait'],1)} on average and {f(w[hk]['per_layer']['language']['max'],0)} at most in the worst case ({f(m[hk]['per_layer']['language']['mean_wait'],1)} / {f(m[hk]['per_layer']['language']['max'],0)} in the middle case; no effect in the best case where the load is low), and the mean wait over all jobs rises from {f(w[fk]['mean_wait_all'],2)} to {f(w[hk]['mean_wait_all'],2)} (+{(w[hk]['mean_wait_all']/w[fk]['mean_wait_all']-1)*100:.0f}%) because the longer apps jobs go before the short language jobs. Bottom-up 6 5 4 3 2 1 gives the same protection to the top two layers with a lower all-job wait ({f(w['bottom-up 6 5 4 3 2 1 | no dump layer']['mean_wait_all'],2)}); it differs from the only by putting language and libraries above apps, which the owner did not choose (a fact for the owner, not a recommendation).")
A("")
A(f"**Quick-dump layer (the 'if beneficial'):** yes in the worst and middle cases: save stalls fall from {' / '.join(f(LY[c][hk]['dump_stall_pct'],1)+'%' for c in C)} of unit time to {' / '.join(f(LY[c][hq]['dump_stall_pct'],1)+'%' for c in C)}, the all-job wait falls from {' / '.join(f(LY[c][hk]['mean_wait_all'],2) for c in C)} to {' / '.join(f(LY[c][hq]['mean_wait_all'],2) for c in C)}, and the language layer's worst wait falls from {f(w[hk]['per_layer']['language']['max'],0)} to {f(w[hq]['per_layer']['language']['max'],0)} (worst case). In the best case it changes nothing (saves are rare and cheap). It matches  ''. Stand-in lane size and speed are mine (A); how the dump layer is built is the.")
A("")
A("**Status of stub 18 (the pure version): PARTLY (was STILL OPEN).** The words now give a layer stack with an importance order and openness to extra layers. They do not say what is inside any layer, what the hardware floor is made of (the chips are tested elsewhere but not mapped to this layer), what the extra layers are, or whether the lowest layer may jump the queue after a long wait (the order alone starves it under heavy load). Hint-free an open question: when the language layer has waited a long time, should it ever go ahead of the layers above it? Another: besides the six layers, what else is in the stack? The CUDA coverage table (14b) is unchanged in counts; the six layers map onto it as runtime/driver and hardware floor to 'driver and hardware interface', compiler to 'compiler and translator', apps and libraries and language to the three open top layers.")

# ---------- Section 16 , 17 
MC=json.load(open('mem_check.json')); LF=json.load(open('layers_filter.json'))
A("");A("## 16. The answer to what a command becomes: load/store with a cloud server, then arithmetic or codes (, 3:19 PM)")
A("")
A(" (verbatim): \"\". Run in `mem_check.py` with the real code in `10-software-code/swstack` (4,000 words or pairs per test; flip rates, access times, loss rates are stand-ins (A)). Readings: 'add 2' = add two numbers; 'multiple numbers' = several small numbers packed in one word as prime powers (my reading); the cloud copy is encrypted on the sealed key-locked link and holds only the owner's own data (, ).")
A("")
A("| Part | worst | middle | best |"); A("|---|---|---|---|")
for code in ('binary','oddeven','braille','alphabet','roman','prime'):
    v=MC['codes'][code]
    A(f"| Word (4 bytes) to {code} slots and back, exact after 2 retries (gave up and cut off) | "+" | ".join(f"{v[c]['round_trip_exact_pct']:.3f}% ({v[c]['gave_up_pct']:.3f}%), {v[c]['mean_slots_per_word']:.0f} slots" for c in C)+" |")
mn=MC['multi_number']
A(f"| 4 small numbers packed as prime powers and unpacked | {mn['round_trip_exact_pct']:.1f}% (word up to {mn['max_packed_bits']} bits) | same | same |")
for nm,v in MC['arith'].items:
    A(f"| {nm}: design rule matches the vendor float32 bit for bit / the exact value rebuilds | {v['vendor_bit_match_pct']:.1f}% / {v['his_exact_rebuild_pct']:.1f}% | same | same |")
sl=MC['sealed_cloud_link']
A(f"| Sealed cloud link round trip / damaged copy accepted | {sl['round_trip_exact_pct']:.1f}% / {sl['damaged_blob_accepted_pct']:.1f}% (500 tries) | same | same |")
A("")
A("Memory paths, latency (ns) load / store, survival of a stored word, and exposure (share readable by a tapper per cloud move):")
A("")
A("| Path | worst | middle | best |"); A("|---|---|---|---|")
for k in MC['paths']['worst']:
    A(f"| {k} | "+" | ".join(f"{MC['paths'][c][k]['load_ns']:,.0f} / {MC['paths'][c][k]['store_ns']:,.0f}; survive {MC['paths'][c][k]['survive']:.9f}; exposure {MC['paths'][c][k]['tap']:.1e}" for c in C)+" |")
A("")
A("Reading: arithmetic after load matches the vendor bit for bit in every tested pair and keeps the exact value, and all of the codes carry a stored word back exactly (the worst-case give-up of 0.1% to 0.45% is a cut-off and resend, not a wrong value: no wrong word seen in 4,000). The cloud is 1 to 2.5 million times slower than local memory (50 ms / 10 ms / 1 ms against 20 / 5 / 1 ns), so a direct cloud round trip on every load is not usable for speed; the best path under the words is 'store to both, load local, cloud as fallback': store time stays local (20 / 5 / 1 ns), the average load is 5,020 / 15 / 1.01 ns (the fallback is used 1e-4 / 1e-6 / 1e-8 of the time) and a word survives with 0.9999999 / 0.99999999999 / 0.999999999999999. Exposure on the sealed link is the tap share 7.8e-6 per move; the cloud server holds only ciphertext it cannot open (tested), so nothing of anyone else's is taken ( at read level); an open link would read 100% and fails .")
A("")
A("**Status of stub 2: PARTLY (unchanged label, much more answered).** The words now say what load, store, add, subtract, multiply, divide and conversion become; all pass. Not covered: every other command (compare, jump, wait, format conversion, special ones), whose cloud server it is (the, or shared; sharing would bring in ), and which code converts when (listed them with 'or'). Hint-free question and picture: `open-02-what-each-becomes.png` (remaining commands only).")
A("");A("## 17. Layers as a filtering device (, 3:20 PM), under the pure-version stub 18")
A("")
A(" (verbatim): \" \U0001F600\". Each layer checks, sorts or blocks before passing on. Run in `layers_filter.py` (analytic; bad-input mix per case, filter time per layer and the miss correlation between layers are stand-ins (A): bad inputs 2% / 0.5% / 0.05% malformed, 3% / 0.3% / 0.02% corrupted, 0.5% / 0.1% / 0.01% each foreign and forged; filter time 0.01 to 0.05 of one job's service). Tested inputs: sealed-link forged copies accepted 0 of 500 (miss bound 0.6%), code-decode catch of malformed words 90% to 93%, the check coverage 99.9999988%, false-block and retry figures from the failsafe tests.")
A("")
A("| Set-up (the order 5 6 4 1 2 3; monitor on; failsafe retries on) | bad input caught worst / middle / best | filter time per input (job = 1.0) | bad reaching service (worst) |"); A("|---|---|---|---|")
def lf(c,ord_,rho,lay): return LF[c][f"{ord_} | {rho} | {lay} | monitor | failsafe retries"]
H='the order 5 6 4 1 2 3'
for rho in ('same check in every layer','a different one of the checks or codes per layer'):
    for lay in ('wire only (hardware floor)','six layers','six layers + quick-dump layer'):
        r=[lf(c,H,rho,lay) for c in C]
        A(f"| {lay}; {rho} | "+" / ".join(f"{x['catch_overall']*100:.4f}%" for x in r)+" | "+" / ".join(f"{x['filter_cost']:.3f}" for x in r)+f" | {r[0]['bad_reaching_service']:.1e} |")
A("")
o=lambda c,n:LF[c][f"{n} | a different one of the checks or codes per layer | six layers | monitor | failsafe retries"]['filter_cost']
A(f"Reading: (1) the same check repeated in every layer adds nothing (a word that slips past one slips past all); layers help only when each uses a different one of the checks or codes, and that is where the catch rises from about 94% to 96% (the wire alone) to 99.9986% to 99.9992% with six layers, and 99.9997% to 99.9998% with the quick-dump layer filtering saves (bad saves fall from 3e-2 / 3e-3 / 2e-4 to 3.6e-10 / 3.6e-11 / 2.4e-12 per word). (2) The layers' order barely changes anything: filter time worst case {o('worst','the order 5 6 4 1 2 3'):.4f} for the order against {o('worst','top-down 1 2 3 4 5 6'):.4f} top-down and {o('worst','bottom-up 6 5 4 3 2 1'):.4f} bottom-up (under 2% apart); catch is identical. (3) The interference monitor changes no catch rate here (corruption is already caught at 100% by the different checks); it matters at the wire (Section 8c). (4) The price is filter time of about 17% to 18% of a job (throughput about 15% lower), with the retries keeping good words lost at 1.3e-9 / 6.7e-16 / 0 against 3.6e-3 / 2.4e-5 / 1.2e-7 without them. (5) The weakest type is malformed input (99.9975% with six different checks); foreign and forged are 99.99999%.")
A("")
A("**Status: stub 18 stays PARTLY.** The idea (layers filter) combines cleanly with the layer order, the quick-dump layer, the interference cutoff and the failsafes and raises the catch a great deal, but only when different layers check different things, and which checks go in which layer is not in the words. Hint-free question: what should each layer look for and block? (I did not assign checks to layers; the model gave every layer a different one of the checks.) The mechanics are in `swstack/layers.py` (`LayerFilter`, `FilterChain`) with no default check.")
open(P,'w').write("\n".join(L)+"\n")
print("ok",len(L))
