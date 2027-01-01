import json, sys
sys.path.insert(0,'.')
BRs=json.load(open('brain_check.json'))
import engine as E, codes as C
CASES=("worst","mid","best")
F=json.load(open('full_space.json')); FT=json.load(open('final_tables.json')); RL=json.load(open('relay_check.json')); RA=json.load(open('ratios_check.json')); V2=json.load(open('volley_check2.json')); KX=json.load(open('keys_xy.json'))
def pc(x): 
    return f"{x*100:.5f}%" if x<0.99999 else f"{x*100:.6f}%"
def f3(l,d=2): return " / ".join(f"{x:.{d}f}" for x in l)
def sci(x): return f"{x:.1e}" if x else "0"
L=[]
A=L.append
A("### 4.3l Final pass: all 17+ items and every past idea combined, games and mazes ( to ), the DMZ bypassed (), the one-way relay (), ratios and organic designs ( to ), ranked (, , ) (work-match-2026-11-18/: engine.py, engine_codes.py, codes.py, xy_check.py, ratios_check.py, relay_check.py, volley_check2.py, full_space2.py, final_tables.py; every parameter marked (A) is mine)")
A("")
A("**What was run (translator setup only, the ideas only).** Stage 1, the matcher: every carrier set, every route (the tree, roots, veins, table, plus nine new game and maze routes), every code set of one to three codes (19 codes now: the 8 exact codes, periodic table, molecules, assigned weights, golden-ratio code, pi code, and six game codes), series or parallel, with the spares, HoldGate and TwinPath on or off. Stage 2, the DMZ key mesh: 1,225 key setups (the two-key and multi-key rules, x/y-axis keys, 13 new key families from the periodic table, molecules, weights, golden ratio, pi, chess, checkers, go, mahjong, domino end-matching, Connect-4 stacking, mazes and Dos pair-sum, each with five ink kinds or none). Stage 3, arithmetic and rounding (7 policies including  totaled rounding with the whole difference). Stage 4, transport and timing (24 volley, timing, golden-ratio spacing and nautilus variants) crossed with six board checks (grid parity, Minesweeper-style neighbour count, domino end-match, mahjong set-completion, go liberty count, none). Stage 5, return fire (0, 1, 2 repeats). Stage 6, the one-way relay modes of  (8 modes, applied exactly to the winners of each class because the relay is a multiplier that cannot change which setup wins on match rate).")
A("")
A("**How 'all combinations' was done and counted ().** Every matcher row is enumerated and counted; rows with identical results in all three cases are merged and evaluated once with their multiplicity. Then the setups that are beaten on all six numbers (success and latency in worst, middle and best) by another setup cannot win any ranking built on those numbers, so only the non-beaten front is crossed with every mesh, arithmetic, transport, check and repeat in numpy. This is exact for the ranking by match rate, latency and exposure; it is not a sample. The counts are below.")
A("")
A("| Size (instructions) | Matcher rows | Unique outcomes | Not-beaten front | Meshes | Arithmetics | Transport x check | Repeats | Relay modes | Total combinations counted |")
A("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
for need,d in F.items: A(f"| {need} | {d['matcher_rows']:,} | {d['unique_outcomes']:,} | {d['dominance_front']} | {d['meshes']} | {d['arithmetics']} | {d['transports_x_checks']} | {d['repeats']} | 8 | {d['total_combinations']:,} |")
A("")
A("Exactness rule used in every ranking: the side must be bit-exact (at least 99.99% in all three cases). Without that rule, 'rounding on their side only' ties on vendor match and leaves the side at 4.7% to 6.8% exact, which is not a solution.")
A("")
A("**Result 1: the best overall setup (the solution, on the model).** Match rate = chance the right instruction is found x key mesh passes x the value is exact on the side x the result matches the vendor-style result, after retries.")
A("")
A("| Size | Class | Match rate worst / middle / best | Latency ns worst / middle / best | Eavesdropper (one detector) reads, worst | Key-forgery work, bits (worst) | Matcher (route / codes / carriers / mods) | Key mesh | Arithmetic | Transport | Board check | Repeats |")
A("|---|---|---|---|---:|---:|---|---|---|---|---|---:|")
for need,d in F.items:
    for cl,m in d['classes'].items:
        mm=m['matcher']
        A(f"| {need} | {cl} | {' / '.join(pc(x) for x in m['chain_worst_mid_best'])} | {f3(m['latency_ns'])} | {m['eavesdropper_one_detector_reads_share'][0]:.1e} | {m['key_forgery_guess_work_bits'][0]} | {mm['route']} / {mm['codes']} / {mm['carriers']} / {mm['mods']} | {m['mesh'].replace('|',';')} | {m['arithmetic']} | {m['transport']} | {m['board_check']} | {m['repeats']} |")
A("")
minw=min(d["classes"]["FULL DMZ (key mesh + shielded moving volleys)"]["chain_worst_mid_best"][0] for d in F.values)
A(f"**Plain reading.** On the model, a solution is reached at every size: the best DMZ setup finds the right instruction, passes the key mesh, is exact on the side and matches the vendor-style result in at least {minw*100:.4f}% of cases in the worst case and in 99.99999% or more in the middle and best cases, with two repeats allowed. The winning matcher is the veins routing (veins, 8 branches, steered) with the spare routes off, HoldGate and TwinPath on,  rule (vendor side rounded as it likes, totaled; the owner keeps the whole difference) and latch-deskew timing. The key mesh that wins is a fast two- or three-key mesh (Dos pair-sum at 300 and 20,000, molecule shape at 2,000); all meshes tie on match rate to within 1e-6, so that choice is a tie broken by exposure then latency (Result 6 separates them). Game and maze routes, game codes and game keys did not beat the veins routing on match rate; see Result 3. Repeats matter most: without any repeat the best worst-case rate is far lower (table below).")
A("")
A("| Repeats allowed | Best composite match (worst + 1e-6 middle + 1e-12 best), 300 / 2,000 / 20,000 |")
A("|---|---|")
for r in ("0","1","2"): A(f"| {r} | "+" / ".join(f"{F[n]['breakdown']['best_by_repeats'][r]:.9f}" for n in F)+" |")
A("")
A("**Result 2: DMZ versus bypassing the DMZ (), side by side.** Direct = no key mesh and an open wire. Shield only = no key mesh, shielded moving volleys. Key mesh only = open wire. Full DMZ = key mesh and shielded moving volleys. Exposure = the share of the session one eavesdropper detector reads.")
A("")
A("| Size | Direct (no DMZ): match / latency mid / exposure / other side sees plaintext | Full DMZ: match / latency mid / exposure / key-forgery bits | What the DMZ costs and buys |")
A("|---|---|---|---|")
for need,d in F.items:
    di=d['classes']["DIRECT (no DMZ: no key mesh, open wire)"]; fu=d['classes']["FULL DMZ (key mesh + shielded moving volleys)"]
    A(f"| {need} | {pc(di['chain_worst_mid_best'][0])} / {di['latency_ns'][1]:.2f} ns / {di['eavesdropper_one_detector_reads_share'][0]:.1f} / yes | {pc(fu['chain_worst_mid_best'][0])} / {fu['latency_ns'][1]:.2f} ns / {fu['eavesdropper_one_detector_reads_share'][0]:.1e} / bits {fu['key_forgery_guess_work_bits'][0]} | match rate down {(di['chain_worst_mid_best'][0]-fu['chain_worst_mid_best'][0])*100:.5f} points in the worst case; latency up {fu['latency_ns'][1]-di['latency_ns'][1]:.2f} ns (middle); exposure falls from 100% to {fu['eavesdropper_one_detector_reads_share'][0]*100:.5f}% |")
A("")
A("Every top DMZ combination was also run directly (same matcher, arithmetic, board check and repeats; best open wire, no key mesh); those pairs are in full_space.json under dmz_vs_direct_pairs. Plain reading: bypassing the DMZ is a little faster and a hair more accurate, but the wire is fully readable, the other side sees the plaintext during the match, and nothing checks who is on the other end. The DMZ's cost on match rate is tiny; its cost is latency.")
A("")
A("**Result 3: games, boards and mazes ( to ), extended any way that fit.** (a) As routes, scored the same way as the tree and veins (route only, no carriers, no spares), success worst / middle / best:")
A("")
A("| Route (20,000 instructions) | Success worst / middle / best | Covers | Note |")
A("|---|---|---|---|")
note={"grid":"rook or queen moves: pick the row then the column, two hops","bishop":"same-colour squares only, two hops","knight":"eight moves per hop, many hops","king":"adjacent squares only, very many hops","stack":"Connect-4 stacking: pick one of 7 columns, gravity fills; deep stacks lose too much light","maze":"junction turns are the key; wrong turn ends in a dead end","domino":"each tile end picks the next tile: no switch","mahjong":"suit, rank, copy hierarchy"}
for k in E.GAME_ROUTES+[('tree',4,'steer'),('veins',4,'steer')]:
    r=[E.evaluate(,k,(0,0,0),20000,c) for c in E.CASES]
    A(f"| {k[0]}{k[1] if k[0] in ('maze','tree','veins') else ''} | {' / '.join(f'{x['success']*100:.2f}%' for x in r)} | {'/'.join('yes' if x['covers'] else 'no' for x in r)} | {note.get(k[0],'the route for comparison')} |")
A("")
A("(b) As codes (instruction IDs written as wire slots; longest word and average word, slots):")
A("")
A("| Code | Longest word at 300 / 2,000 / 20,000 | Average word at 300 / 2,000 / 20,000 |")
A("|---|---|---|")
for c in "XYGJNU": A(f"| {C.NAMES[c]} | {C.lmax(c,300)} / {C.lmax(c,2000)} / {C.lmax(c,20000)} | {C.lavg(c,300):.1f} / {C.lavg(c,2000):.1f} / {C.lavg(c,20000):.1f} |")
A("")
A("(c) As keys in the DMZ (3 keys, any 2 mesh, serial, 20,000 instructions); guess work = bits a forger must guess; false accept = a wrong key passes only through errors:")
A("")
A("| Key family | Success worst / middle / best | Latency ns worst / middle / best | Guess work bits | False accept (best case) |")
A("|---|---|---|---:|---:|")
for nm,v in KX['20000'].items:
    if nm.endswith("3 keys, any 2 mesh") and not nm.startswith("XY"):
        s=v['ser']; A(f"| {nm.split(' | ')[0]} | {' / '.join(pc(s[c]['success']) for c in CASES)} | {' / '.join(f'{s[c]['latency_ns']:.1f}' for c in CASES)} | {s['worst']['guess_work_bits']} | {s['best']['false_accept_by_errors']:.1e} |")
A("")
A("(d) As placement checks folded into the transport (check slots; share of failures caught, worst / middle / best):")
A("")
A("| Board check | Check slots | Failures caught |")
A("|---|---:|---|")
for p in F['20000']['check_params']: A(f"| {p['name']} | {p['slots']} | {' / '.join(f'{x*100:.4f}%' for x in p['cov'])} |")
A("")
tm=F['20000']['breakdown']['top_matchers'][:4]
A("**Plain reading of the games.** Chess, checkers, go, mahjong, domino and Dos all give valid codes, keys and routes, and none beat the veins routing at full strength. As a route alone (no spares), the grid (rook or queen) route reaches 92% worst case at 20,000 against 65% for the tree and 75% for the veins with 4 branches, but below the veins with 8 branches (97%); domino end-matching and mahjong hierarchy are next (78%). Knight and king moves, and Connect-4 stacking, fail at 20,000 (0% worst case) because of too many hops or too much light lost down the stack; the 4-way maze covers 20,000 but reaches only 32% worst case, and the 2-way maze does not cover it. As keys, every family stays above 99.999% worst case; they differ in speed and forgery work: the Dos pair-sum rule is fastest and weakest in forgery work (72 bits, and a tolerant sum rule accepts many wrong pairs), the maze key needs 224 bits of forgery work at 24 ns worst case, the golden-ratio and pi keys 390 bits at 41 ns, and the x/y both-axes keys the most (see Result 6). All six board checks catch more than 99.9999% of failures in this model because nearly all failures are single-bit; they differ only in slot cost, and the domino end-match and mahjong set-completion checks are cheapest (11 slots). Mazes and Dos are ambiguous in the words: Dos was read as the number and colour matching card game; classic DOS-era games were considered, and only the Minesweeper-style neighbour count was run. Go territory behaves like the veins (regions with reclaimed stones are local loops), so it was not run as a separate row.")
A("")
A("**Result 4: golden ratio, pi, nautilus ( to ).** Golden-ratio spacing of the assigned timing delays reduces clock-spur crosstalk (margin gain 0.68 / 0.21 / 0.07 dB) but packs delays closer at the same period, so at the same 64-UI period it loses delivery in the worst case; at a 128-UI period (twice the word time) it is slightly worse than the plain spacing (99.970% against 99.987%) and costs twice the latency. Pi spacing packs too tightly and fails. Nautilus spirals (golden or pi) for the long path add 0.01 to 0.3 dB of bend loss and change delivery by less than 0.001%. Fibonacci-word and pi-digit key patterns have a guaranteed worst-case out-of-turn agreement of 11 of 15 teeth (a random key can reach 15). They were tied with the plain keys on match rate.")
A("")
for cname,key in (("worst",0),("middle",1),("best",2)): pass
A("| Timing variant (volley, worst case) | Delivery first try | Latency ns |")
A("|---|---:|---:|")
for n in ("ALL the timing ideas on (volleys, shielded, moving)","ALL + golden-ratio timing spacing","ALL + pi timing spacing","ALL + golden spacing over 128 UI (twice the word time)","ALL + nautilus (golden spiral) whole","ALL + nautilus (golden spiral) split pair","ALL + nautilus (golden spiral) sliced taps","ALL + nautilus (pi spiral) whole"):
    r=V2['worst'][n]; A(f"| {n} | {r['delivery_first']*100:.4f}% | {r['latency_ns']} |")
A("")
A("**Result 5: the one-way relay ().** Vendor (CUDA) to DMZ (wiped to placeholder bits) to the side taking over the placeholder while erasing the previous CUDA, then on to the app, with nothing sent back to their side. Word = 32 bits; all timings and residue rates are (A). Each mode is applied to the winning setup of its class; match rates include retries.")
A("")
def relrows(cl):
    out=[]
    for rn,m in F['20000']['relay'][cl].items: out.append((rn,m))
    return out
A("| Relay mode (20,000 instructions) | Uses DMZ | Match worst / middle / best | Latency ns worst / middle / best | Chance a word keeps CUDA residue worst / best | Time CUDA plaintext remains, ns worst / best |")
A("|---|---|---|---|---|---|")
for cl in ("FULL DMZ (key mesh + shielded moving volleys)",):
    for rn,m in relrows(cl):
        A(f"| {rn} | {'yes' if m['relay_uses_dmz'] else 'no'} | {' / '.join(pc(x) for x in m['chain_worst_mid_best'])} | {f3(m['latency_ns'])} | {sci(m['relay_p_any_residue'][0])} / {sci(m['relay_p_any_residue'][2])} | {('never erased' if m['relay_plaintext_window_ns'][0]>1e8 else f'{m['relay_plaintext_window_ns'][0]:g}')} / {('never erased' if m['relay_plaintext_window_ns'][2]>1e8 else f'{m['relay_plaintext_window_ns'][2]:g}')} |")
A("")
A("Plain reading: the order (wipe to placeholder in the DMZ, then the side takes over the placeholder while erasing the previous CUDA) works: the chance a word keeps CUDA residue falls from 100% (nothing erased) to about 3e-5 (worst) and under 1e-16 (best) because two erase events must both fail on the same bit; match rate stays above 99.98% in the worst case. The concurrent erase costs slightly more match rate than a separate erase afterwards (disturbance of neighbouring cells) but saves about 2 ns in the worst case. Starting the takeover before the wipe finishes (full overlap) breaks matching (about 82%). Without the DMZ (takeover erasing directly, no placeholder) the residue is about 3% (worst) because the old data is fully present while it is erased and rewritten. One-way also removes the return volley: I credited half the volley transport time for that (assumption (A)).")
A("")
A("**Result 6: mesh families at the winning setup (what differs once the match rate ties).** At the winning matcher, arithmetic and transport of the full-DMZ class, every key mesh keeps the match rate within 1e-6 of the best, so families are separated by speed and forgery work:")
A("")
A("| Size | Fastest mesh (latency mid, ns; guess bits) | Most forgery work (latency mid, ns; guess bits) | Best balance (most guess work within 1.5x of the fastest) |")
A("|---|---|---|---|")
for need in FT:
    fa=FT[need]['fastest'][0]; gu=FT[need]['most_guess_work'][0]; rc=FT[need]['recommended_by_guess_work_within_1.5x_fastest'][0]
    s=lambda r:f"{r['mesh'].replace('|',';')} ({r['latency_ns'][1]:.2f}; {r['guess_bits'][0]:.0f})"
    A(f"| {need} | {s(fa)} | {s(gu)} | {s(rc)} |")
A("")
A("**Result 7: item 21, the thin wall, with the two sides' codes bypassing each other or shooting through each other (, ).** Both sides' full codes cross a thin wall at the same time, encrypted once over the line, direct to the other side. Variant (a) bypass: separate lanes and two apertures, the codes never touch. Variant (b) shoot through: both cross the same space in opposite directions without interacting; the directions are split at each end by a circulator or directional coupler. Applied to the full-DMZ winner at each size, two-way (both sides send), word of 32 bits, retries included; every wall figure is (A).")
A("")
A("| Size | Variant | Crosstalk dB worst / middle / best | Match worst / middle / best | Latency ns worst / middle / best | Apertures | Cipher share one tap sees | Cipher share two taps see |")
A("|---|---|---|---|---|---:|---:|---:|")
for need,d in F.items:
    for wn,dd in list(d['wall'].items)[:3]:
        m=dd["two-way volleys as before (no relay)"]
        xt=m['wall_crosstalk_dB']; xs=" / ".join('n/a' if x is None else f"{x:.1f}" for x in xt)
        A(f"| {need} | {wn} | {xs} | {' / '.join(pc(x) for x in m['chain_worst_mid_best'])} | {f3(m['latency_ns'])} | {m['wall_apertures']} | {m['eavesdropper_one_tap_reads_share'][0]:.1e} | {m['eavesdropper_two_taps_read_share'][0]:.1e} |")
A("")
A("The same wall variants combined with each relay mode of Result 5 (20,000 instructions, match worst case / middle latency ns):")
A("")
A("| Relay mode | no wall model | (a) bypass | (b) shoot through |")
A("|---|---|---|---|")
wn=list(F['20000']['wall'].keys)[:3]
for rn in F['20000']['relay_names']:
    cells=[]
    for w in wn:
        m=F['20000']['wall'][w][rn]; cells.append(f"{pc(m['chain_worst_mid_best'][0])} / {m['latency_ns'][1]:.2f}")
    A(f"| {rn} | "+" | ".join(cells)+" |")
A("")
wa=F['20000']['wall'][wn[1]]["two-way volleys as before (no relay)"]; wb=F['20000']['wall'][wn[2]]["two-way volleys as before (no relay)"]
A(f"**Plain reading: which wins.** Either wall costs match rate in the worst case compared with no wall model (about 98% for bypass and 92% for shoot-through, against 99.998% without a wall, after retries) because the worst-case link has almost no light margin to spare; in the middle and best cases neither costs anything measurable. In this model, bypass wins on match rate in the worst case ({pc(wa['chain_worst_mid_best'][0])} against {pc(wb['chain_worst_mid_best'][0])} at 20,000) because shoot-through pays two circulator losses (3 dB worst, 1.6 dB middle, 0.8 dB best) at a link that has almost no margin in the worst case, and its crosstalk (own-transmit leakage and reflection, plus a tiny nonlinear term) is about as large as the lane-to-lane coupling of bypass (18.8 dB against 18 dB worst case). In the middle and best cases the two tie on match rate (differences under 1e-6) and on latency (the wall crossing itself adds under 0.03 ns; shoot-through is slower by the two circulator delays, about 0.02 ns; in the worst case the extra retries add about 4 ns for shoot-through and about 4.5 ns for bypass against no wall). On exposure they trade: bypass has two apertures, so one tap sees only half of the cipher traffic but there are two places to tap; shoot-through has one aperture, so one tap sees both directions. Winner by the wording: bypass, with shoot-through acceptable where the light budget has room (middle and best cases) or where a single aperture matters more than half-traffic exposure. Caveats: the lane coupling, circulator loss, reflection, nonlinear and mismatch figures are all my assumptions; shoot-through interaction is only linear superposition plus the small terms listed, and a real thin wall may add effects not modelled.")
A("**Result 8: items 14, 16 and 18 (puzzle pieces , prism-angle reflection , brains ). These were missed in the first report and are now run in every combination (the totals above include them).** Item 14, puzzle-piece keys (pieces join only where edge shapes match, the whole picture checks), is in the key-family stage: 2-D pieces 104 bits of forgery work and jigsaw pieces 128 bits at 20,000 instructions (worst case), 3.9 ns middle-case key latency; they tie with every other key family on match rate (within 1e-6) and do not change the winner. Item 16, reflecting the light by prism angles so it only reaches the right sensor, is a passive router in the routing stage (loss 0.3 dB per reflection, no switch):")
A("")
A("| Router (route only, the spares off, HoldGate and TwinPath on) | Endpoints | Success worst / middle / best | Route latency ns worst / middle / best |")
A("|---|---:|---|---|")
import engine as E_
for need in (300,2000,20000):
    for ro in (("veins",8,"steer"),("prism",16,"steer"),("prism",32,"steer")):
        r=[E_.evaluate(,ro,(0,1,1),need,c) for c in E_.CASES]
        A(f"| {ro[0]}{ro[1]} | {need:,} | {' / '.join(f'{x[chr(115)+chr(117)+chr(99)+chr(99)+chr(101)+chr(115)+chr(115)]*100:.2f}%' for x in r)} | {' / '.join(f'{x[chr(108)+chr(97)+chr(116)+chr(101)+chr(110)+chr(99)+chr(121)+chr(95)+chr(110)+chr(115)]:.3f}' for x in r)} |")
A("")
A("Plain reading for item 16: the prism-angle router is about 50 to 60 times faster than the veins routing in the worst case (0.03 ns against 2.0 ns at 20,000 endpoints) and needs no switching energy, but the angle spread of the beam leaves 85% worst-case success against 97%, so with two repeats it reaches about 99.7% and does not beat veins at 99.998%. It does not change the match-rate winner. It is the latency pick; narrower beams (the sigma figures are my assumption) would change that.")
A("")
A("Item 18, brain principles (sparse spikes, population vote, lateral inhibition, and storage spread over mirrored halves or many pieces so the table works when opened, halved or in pieces). Full-DMZ winner at 20,000 instructions, whole table or halved, worst-case match, middle-case latency ns and energy pJ per word:")
A("")
A("| Storage | Signalling | Whole: match / latency / energy | Halved: match / latency / energy |")
A("|---|---|---|---|")
for St in BRs["storage"]:
    for Sg in ("G0 dense level-coded (as before)","G1 sparse spikes","G3 lateral inhibition (strongest wins)","G4 spikes + vote of 5 + lateral inhibition"):
        a=F['20000']['brain'][f"{St} | {Sg} | whole"]; h=F['20000']['brain'][f"{St} | {Sg} | halved"]
        A(f"| {St} | {Sg} | {pc(a['chain_worst_mid_best'][0])} / {a['latency_ns'][1]:.2f} / {a['energy_pJ'][1]:.2f} | {pc(h['chain_worst_mid_best'][0])} / {h['latency_ns'][1]:.2f} / {h['energy_pJ'][1]:.2f} |")
A("")
A("Plain reading for item 18: a single copy of the table in 16 pieces falls to 99.93% worst-case match when one piece is opened, 98.0% when four pieces are lost, and 86.5% when halved; mirrored halves (two full copies, twice the area) lose nothing in any of those cases at no added latency; spreading it so any 8 of 16 pieces rebuild it (also twice the area) loses nothing at +0.1 ns and 1.5 times the energy. Lateral inhibition (the strongest answer wins) is the one signalling idea that raises the winner's worst-case match, from 99.9983% to 99.9998% at 20,000; sparse spikes cut energy about ten times for 0.2 ns; a vote of five adds nothing here (the word error is already tiny) and costs five times the energy. Item 18 does not change the winning matcher, mesh, arithmetic or transport; it adds three add-ons to the winner (lateral inhibition, sparse spikes, mirrored halves) as numbered choices for project.")
A("**Result 9: item 22 (), shooting through each other at different speeds and lengths, codes written as lines, dots and Braille in the shortest form, encrypted by the collision, then swapped or decrypted as they pass (and the reverse orders).** One aperture as in item 21(b). Each side picks its speed (equal, or the slower side at 1.5 times the bit time) and its code length (plain 32 bits, or the shortest of lines, dots and Braille cells: 1.10 times on random-looking words in the worst case, 0.90 and 0.70 on structured words in the middle and best cases, all my assumptions). Two mixing events per word (the encrypting collision, then the swap or decrypt), each costing light and needing the two pulses to meet within a quarter of a bit time. Different speeds and lengths shrink the time the two pulses overlap, so less crosstalk lands on the data. Four orders: (i) encrypt on collision then swap places (stays encoded throughout); (ii) encrypt then decrypt as they pass; (iii) swap first then encrypt (reverse); (iv) decrypt on collision then re-encrypt (reverse). 20,000 instructions, full-DMZ winner, 2 repeats:")
A("")
A("| Wall variant | Crosstalk dB worst / middle / best | Match worst / middle / best | Latency ns worst / middle / best | Plaintext window ps worst / middle / best |")
A("|---|---|---|---|---|")
W2=json.load(open('wall_check.json'))
for wn,dd in F['20000']['wall'].items:
    if wn.startswith("(c)") and "swap places (stays" not in wn: continue
    m=dd["two-way volleys as before (no relay)"]; xt=m['wall_crosstalk_dB']; xs=" / ".join('n/a' if x is None else f"{x:.1f}" for x in xt)
    wv=[W2[c][wn].get('plaintext_window_ps','n/a') for c in ('worst','mid','best')]
    A(f"| {wn.replace(' | encrypt on collision, then swap places (stays encoded)',' (order i)')} | {xs} | {' / '.join(pc(x) for x in m['chain_worst_mid_best'])} | {f3(m['latency_ns'])} | {' / '.join(str(x) for x in wv)} |")
A("")
A("Orders (ii) to (iv) have the same match, latency and crosstalk as order (i) in this model; they differ only in how long any plaintext exists inside the wall (order (ii) 8, 4, 1 ps; (iii) 8, 4, 1 ps; (iv) 20, 10, 3 ps; order (i) none). That difference is my assumption, not a measurement.")
best=F['20000']['wall']
bi=[k for k in best if k.startswith("(c)") and "different speeds and lengths" in k and "swap places (stays" in k][0]
bm=[k for k in best if k.startswith("(c)") and "equal speed, different lengths" in k and "swap places (stays" in k][0]
b1=best[bi]["two-way volleys as before (no relay)"]["chain_worst_mid_best"]; b2=best[bm]["two-way volleys as before (no relay)"]
A(f"**Plain reading: does item 22 change the winner?** No. The DMZ winner (veins8-steer routing-only, the Dos pair-sum 3-key mesh,  arithmetic, two repeats) is unchanged: item 22 is a wall variant and does not touch it. Among wall variants, item 22 with different speeds and different lengths is the best way to shoot through (worst-case match {pc(b1[0])} against {pc(wb['chain_worst_mid_best'][0])} for plain shoot-through) and it is the only variant where nothing is ever in plaintext (order i), but bypass still wins the worst case ({pc(wa['chain_worst_mid_best'][0])}) and is faster there (19.4 ns against 26.2 ns). In the middle and best cases every wall variant matches 100%; the equal-speed, different-length variant is the fastest of all of them ({b2['latency_ns'][1]:.2f} ns middle, {b2['latency_ns'][2]:.2f} ns best, against 3.02 and 0.93 for bypass) because the shortest form shortens the word, but that saving depends entirely on the words being structured (my assumption). Exposure: one aperture, so one tap sees both coded streams (share 1.0 of the coded signal); bypass leaves one tap with half. Verdict (A): bypass wins on worst-case match and on exposure with one tap; item 22 wins on speed in the middle and best cases and on never exposing plaintext, if the shortest-form saving is real.")
A("")
A("**Idea groups included ().** Colour-light matcher and the reverses; WDM carriers (colour, sound, flashes, vibration, magnets, 1s and 0s); tree, roots, veins, helices and magnetic routing; the spares, HoldGate, TwinPath; exact codes (primes, odds and evens, 1s and 0s, alphabet, tally, Roman, dots, Braille); weights, periodic table, molecules, golden-ratio and pi codes; rounding policies, zero and restamp, long/short timing paths, totaled rounding; two keys, multi-keys, x/y-axis keys, ink principles; volleys, prism bounce, all timing ideas (names only for the secret ones), clock and gear; nautilus and organic designs; games, boards, mazes and Dos; the DMZ and the DMZ bypass; the one-way relay; the thin wall with bypass or shoot-through. Secret timing details stay in the sealed files and are named only.")
A("")
A("**Caveats.** Every parameter marked (A) is mine; the vendor-style result is a numpy proxy, not Nvidia hardware; nothing here was built or measured. Many top setups differ by under 1e-6 in match rate, so those ranks are ties (the tie-break is exposure then latency). The best-in-class winner can change with assumptions (the stack route briefly won at 20,000 before a bug fix: game routes were missing the low-light error term; fixed and rerun, see the corrections log). The game-route, relay, check and ratio parameters are first guesses. Qubits did not enter the match path; see 4.3k. The all-inventions improvement pass () was not started.")
open('SEC_43l.md','w').write("\n".join(L)+"\n")
print(len(L),"lines")
