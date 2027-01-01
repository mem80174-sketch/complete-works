import json,re,subprocess
FS="/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/"
W=FS+"work-match-2026-11-18/"
o=json.load(open(W+'docs_tables.json')); V2=json.load(open(W+'volley_check2.json')); IM=json.load(open(W+'improve_pass.json')); TT=json.load(open(W+'totaled_check.json'))
NOW=subprocess.run(["date","+%-I:%M %p"],capture_output=True,text=True).stdout.strip+" PT"
C3=("worst","mid","best")
def v(n,k,d=4,p=True): return " / ".join((f"{V2[c][n][k]*100:.{d}f}" if p else str(V2[c][n][k])) for c in C3)+("%" if p else "")
ALL="ALL the timing ideas on (volleys, shielded, moving)"
Q=[("1:11 PM","","",
    "read as: two keys enter the sealed zone, each tooth sits in a locked box with its own code, the lock opens when the key enters, and the two keys' teeth then mesh. Tested worst, middle and best; results are in the core report, Section 4.3f."),
   ("1:12 PM","","Also try multi 🔑","read as: more than two keys (the side, vendor side, a check key and more), all-must-mesh or a majority must mesh. Tested worst, middle and best in Section 4.3f of the core report."),
   ("1:12 PM",""," 👌","read as: combine all the translator results so far into the best end-to-end setup. Done worst, middle and best; ranking in Section 4.3k of the core report."),
   ("1:15 PM","","","read as: the vendor side gets the rounded total and the side keeps the exact difference as a whole number, so exact = rounded + difference. Tested worst, middle and best (match to vendor-style, the side exact, storage cost of the difference, overflow); results are in Section 4.3h of the core report and the setup is in the ranking."),
   ("1:18 PM","","?","read as: both sides exchange data in bursts (volleys) while shielded (encrypted) and constantly moving (path, position, colour and key shift every volley). Tested worst, middle and best for delivery, observer exposure, latency and cost; results in Section 4.3g of the core report. Moving-target defence and frequency hopping are known art; the combination may still be the; counsel judges."),
   ("1:19 PM","","","read as: add prism-like bouncing and long/short split paths to the volleys to compensate timing, and confirm that all the timing ideas, secret ones included, are in the final pass. Done; the timing ideas used are listed by name and date in Section 4.3g of the core report. Secret details are not written in this brief."),
   ("1:20 PM","","","read as: use all the ideas, trade secrets included, in the final pass; keep secret details only in the sealed or internal files and name them only here. Done: nothing secret is described in this brief or in the core report; names and dates only."),
   ("1:28 PM","","","read as: confirm the clock and gear ideas and every other timing or mechanism idea are in; add keys with an x-axis and a y-axis (a two-axis key grid meshing on both axes) and try every combination with the other keys, timing and matchers. Done worst, middle and best: Section 4.3i of the core report (the clock and gear confirmation is there, with dates)."),
   ("1:31 PM","","","read as: the physical principles of vanishing or invisible ink (a pattern that stays hidden until heat, light, a chemical or a voltage reveals it, and that fades or is erased) and of moving it with metals, electrons, charge or magnetic fields (electrochromic, electrophoretic, photochromic, thermochromic and magnetic-ink ideas), applied to data and keys in the sealed zone. Tested worst, middle and best and included in the combinations: Section 4.3j of the core report, with the earlier magnet and metal words and their dates."),
   ("1:21 PM","","","read as: the final pass draws on all the inventions and the newer ideas such as qubits, each marked as helping the translator or not. Done in Section 4.3k of the core report (marking from the tests; no new runtime for the other inventions)."),
   ("1:21 PM","","Improve all possible","read as: improve every part of the translator setup as far as possible using the ideas. Done in Section 4.3k of the core report (return fire, spare routes, the early gate, the latch); what could not be improved is stated there."),
   ("1:22 PM","","","read as: runtimes only for the translator setup for now; runtimes for all inventions come later only if the translator succeeds and cannot be improved. Followed: no runtime was started for any other invention.  message was not received verbatim by this agent; the scope is taken from ."),
]
# ---- core section 4 quote lines
core=open(FS+"CORE-QUBITS-SOFTWARE-FROM-the-IDEAS-2026-11-18.md",encoding='utf-8').read
ql="".join(f'- {t} ({k}): "{q}"\n- Status line ({NOW}): {s}\n' for t,k,q,s in Q)
anchor="### 4.1 Item by item"
assert anchor in core
core=core.replace(anchor,ql+"\n"+anchor,1)
# ---- core new sections
tm=lambda n:o[n]
TIMING=("HoldGate hold-until-changed latch (12 Nov 2026, ); TwinPath short and long path (12 Nov, 6:47 PM); bounces for delay (12 Nov, 6:53 PM); folding or bouncing the short path to equalise (12 Nov, evening); top-of-stack latch as the deskew buffer (12 Nov, 7:27 PM); per-layer colour coding (12 Nov, 7:41 PM); faster-firing laser for the short path (12 Nov, 8:07 PM); laser pulsed with the storage (13 Nov, 12:19 AM); latch placement, do all 3 (16 Nov, 5:24 PM); short and long paths on every lane (16 Nov, 5:25 PM); activity signal (16 Nov, 5:28 PM); shutters and lens-cycler gate timing (17 Nov, 11:52 AM); open the gate one step early (17 Nov, 12:32 PM); keys, locks and clocks (escapement beat, balance-wheel and grandfather regulators, tourbillon) (18 Nov, 1:46 AM and 6:43 AM); the sealed-zone two-key mesh (18 Nov, 1:11 PM)")
sec=f"""### 4.3f Two keys with per-tooth locks () and multi-key () (work-match-2026-11-18/keys_check.py, keys_check.json; assumptions (A) are mine)

**Model.** Each key has one tooth per bit of the instruction ID; each tooth sits in a box with its own 8-bit lock code. The lock opens as the key enters the sealed zone; the keys mesh when every tooth of every key fits. Variants: 2 to 5 keys; all must mesh (AND) or a majority (any t of k, so the check key can outvote one bad key); sent one after another on one channel, or at once on one channel per key (the light is split, so each key loses 10 log10 k dB). Lock false-reject per tooth (A): 1e-4 / 1e-6 / 1e-8 (worst / middle / best); timing uses the latch-deskew figures of 4.3e and the link margins of the digital carrier. Run for 300, 2,000 and 20,000 instructions; the 20,000 table is shown, the others move the same way (slightly better for fewer instructions).

{tm('keys')}

**Plain reading.** All must mesh: each extra key lowers the chance that a wrong key is accepted by read errors by many orders of magnitude and raises the work for a guesser who lacks the lock codes (270 bits for two keys, 675 bits for five keys at 20,000 instructions, counting 8 lock bits per tooth, (A)), but lowers success and, in the worst case with one channel per key, collapses it (five keys all-must-mesh: 72.3% worst at 20,000). A majority rule (any 3 of 5, any 2 of 3) keeps success at 99.77% to 100% in the worst case and is the best protected choice. One channel per key is 5 times faster (13.6 ns against 67.6 ns for five keys, worst) and costs the worst-case margin; the same energy is spent either way. No setup was found that is both the cheapest and the most protected; two keys is the cheapest protected setup (59.4 pJ, 27.1 ns worst).

**Prior-art note (known art; counsel judges).** Dual-control and multi-key locks, m-of-n and threshold schemes, secret sharing (Shamir, 1979), multi-signature, wavelength- or pattern-keyed optical locks and tamper-evident enclosures are known. The combination (keys entering a sealed zone, per-tooth locks in boxes, teeth meshing, a check key that can outvote a bad key, on the translator path) may still be the; counsel judges that.

**Caveats.** Guess work counts lock bits only; it is not a security proof. Lock reject rates are (A).

### 4.3g Space-defenders volleys (), prism bounce and long/short compensation (), and all the timing ideas () (work-match-2026-11-18/: volley_check.py, volley_check2.py; assumptions (A) are mine)

**Model.** Both sides send data in bursts (volleys) of 16 words of 32 bits. Shielded: the volley is encrypted (a 128-bit key; cost 0.05 pJ per bit and 0.2 to 1 ns, (A)). Moving: every volley hops to a new path, position and colour among 128 positions (the 16 colours per column times the 8-way veins paths), the key ratchets each volley, a full key mesh (4.3f, three keys, any two) renews it every 1,000 volleys, and a pilot resyncs the two sides every 1,000 volleys. Hop settle time (A): 10 / 2 / 0.5 ns; clock drift (A): 20 / 5 / 1 ppm; an observer needs 1 / 10 / 100 ns to find and follow a hop. One return-fire retry is allowed (both sides shoot at once, so the ack rides the next volley). Path lengths differ across the 128 positions (spread (A) 40 / 20 / 8 mm, 5 ps per mm), which skews arrivals.

{tm('volley')}

**Plain reading of exposure.** Moving cuts what a narrow observer captures (0.78% of volleys for one detector, 6.25% for eight, because the hop is among 128 positions); it does nothing against a wideband observer, who sees every volley, but only as ciphertext. The shield is what protects the content. If one key leaks, a static shielded link is fully read; the ratcheted volleys expose at most the 1,000 volleys until the next mesh (0.1% of a million-volley session); a fresh mesh before every volley exposes one volley in a million but costs 42 times the plain energy and 14 ns more latency. Bursts show that something is being sent (10% duty, (A)); decoy volleys that fill the idle time hide that, at 10 times the energy. Moving costs 3 to 7 times the plain static energy and 7% to 16% of throughput (hop settle); shielding adds 3 to 5 times. No setup was found that is protected, cheap and fast at once.

**: prism-like bounce and long/short split paths for timing compensation, and all the timing ideas.** The skew between hop positions is removed by padding every path to the longest (the bounce for delay, equal path length) with the common bit on the short path (TwinPath) so the extra light loss lands only on the uncommon bits. Ablation, worst / middle / best, 16-word volleys, key mesh included:

{tm('volley2')}

{tm('sweep')}

**Plain reading of the timing ideas.** (1) The top latch deskew is the one that matters most: without it a 16-word volley arrives exact {v('no top latch deskew','delivery_first',1)} of the time, with it {v(ALL,'delivery_first',3)}. (2) The prism-like bounce and long/short padding matters only when the latch is absent: without latch and without padding {v('no latch and no compensation','p_skew_fail',0,False)} (share of hop positions outside the window, worst / middle / best 0.83); with the latch it is not needed, which is the "if need be". It costs 0.07 / 0.03 / 0.01 dB of padding loss and one path-length of latency (0.2 / 0.1 / 0.04 ns). (3) Opening the gate one step early lifts throughput from {v('no gate-one-step-early','throughput_efficiency',1)} to {v(ALL,'throughput_efficiency',1)} and the sync failure from 4.4e-5 to 1.6e-12 in the worst case. (4) HoldGate with the pulsed laser cuts energy per word from {v('no HoldGate / laser pulsed with storage','energy_pJ_per_word',2,False)} to {v(ALL,'energy_pJ_per_word',2,False)} pJ, provided the hold test is made before the shield (an encrypted stream never repeats, so a hold after the cipher saves nothing). (5) TwinPath changes energy by under 0.2%. (6) A slow regulator beat as the only sync lowers delivery to {v('slow regulator beat as the only sync (no pilot)','delivery_first',1)} (a pilot is better; the beat remains a fallback). (7) The lens-cycler as the hop switch cuts throughput to {v('lens-cycler stepping as the hop switch','throughput_efficiency',1)} (mechanical stepping is too slow per volley; kept for slow setup only). Volley length: longer volleys raise throughput and lower delivery (256 words arrive exact 24% in the worst case), so 16 to 64 words is the working range.

**Timing ideas of the used in the final pass (names and dates only; secret details are not written here):** {TIMING}. No timing idea of the in the files was left out; trade-secret timing items are used and are named only here (details are in the sealed file).

**Prior-art note (known art; counsel judges).** Moving-target defence, frequency-hopping spread spectrum (Lamarr and Antheil, US 2,292,387, 1942), key ratcheting, cover traffic, burst-mode and time-division links, optical true-time-delay lines, equal-length routing and deskew latches are known. The volleys-while-shielded-and-moving combination, tied to the paths, latch and key mesh, may still be the; counsel judges that.

**Caveats.** Settle times, drift, observer speed, path spread, duty cycle, cipher costs and the 128-bit key are (A). The mesh success is counted once in the mesh stage and again inside the volley, so volley figures are very slightly low. No observer was built; exposure is modelled.

### 4.3h Rounding totaled to their side, the side keeps the whole difference () (work-match-2026-11-18/totaled_check.py, totaled_check.json; assumptions (A) are mine)

**Model.** The vendor side gets the rounded total; the side keeps the difference (exact minus rounded) as a whole number in the smallest unit, so exact = rounded + difference. Variant B: the vendor side runs its own per-step rounding (sequential float32, round half to even), and every step's rounding error is caught exactly (an error-free two-sum) and totalled; the total is the difference. Variant A: the vendor side gets the exact total rounded once. Data as in 4.3e (1,500 sums of 1,024 numbers; 60,000 unfused multiply-adds per case). Vendor-style means numpy proxies, not Nvidia hardware.

{tm('totaled')}

**Plain reading.** Variant B passes all three tests: the vendor side is the vendor-style result by construction (100%), the side recovers the exact sum in every one of the tested sums (100% in all three cases), and the difference is a smaller number than the exact total (worst case: 49 bits at most against 69; the exact total overflows 64 bits in 87.5% of the worst-case sums, the difference never does). It overflows 32 bits in 99.9% of the worst-case sums, so a 64-bit (or 49-bit) whole number is needed there. The cost is catching every step's rounding: 6 float operations per add instead of 1, or a wide exact accumulator. Variant A keeps the side exact but the vendor side matches the vendor-style sequential sum only 6.0% / 5.7% / 7.1%. Multiply-add: the difference needs 24 / 40 / 26 bits at most. This removes the rounding item of OS-A only as far as the vendor's per-step rounding and operation order are known and reproduced; the proxy is not a chip test.

**Prior-art note (known art; counsel judges).** Error-free transformations (Møller 1965, Knuth 1969, Dekker 1971), compensated summation (Kahan), double-double arithmetic, long exact accumulators (Kulisch), exact and reproducible summation libraries and residual tracking are known. The version (the vendor side keeps its rounding, the side keeps the whole difference, inside a sealed zone) may still be the; counsel judges that.

### 4.3i Keys on an x-axis and a y-axis (), and the clock and gear confirmation (work-match-2026-11-18/xy_check.py, keys_xy.json; assumptions (A) as in 4.3f)

**Model.** A key carries a row of teeth on the x-axis and a column of teeth on the y-axis, and keys mesh on both axes. Three versions: (XY split) the ID bits are split across the two axes, both axes run at once on two channels (3 dB split loss, half the slots); (XY full, both axes must mesh) each axis carries the whole ID, so twice the teeth and both must fit; (XY full, either axis may mesh) either axis may cover for a bad one. Each version is combined with every key rule of 4.3f (2 to 5 keys, all-must-mesh or a majority, one channel or one channel per key), and every one of these meshes is then combined with every matcher, arithmetic and transport in the final pass (4.3k). Worst / middle / best.

{o['xy_20000']}

Best by each measure over all 1D and XY options whose success is at least 99.9% in all three cases (20,000 instructions; {o['ncand_20000'][0]} of {o['ncand_20000'][1]} options qualify):

{o['crit_20000']}

**Plain reading.** (1) XY split halves the key time on one channel (3 keys, any 2: 21.7 ns against 40.6 ns worst) at the same energy and guess work, and keeps the worst-case success at 99.999%; with one channel per key it halves the time again but the split loss drops the worst-case success to 96% for three keys and to 72% for five, so it qualifies only in the middle and best cases. (2) XY full, both axes must mesh doubles the guess work (540 bits against 270 for two keys; 1,290 bits against 645 for five keys) and cuts false accepts by a factor of 1e8 or more, at twice the energy and a lower worst-case success when parallel. (3) XY full, either axis may mesh gives the highest worst-case success (99.999% to 100%) and the same guess work as one axis; it protects against read errors, not against forgery. (4) The chain rate does not move (97.452% at 20,000 instructions in the worst case for all of them, within 0.002 points); the XY choice changes only latency, energy and guess work. No option is best at everything; the fastest overall is three keys any two, one channel per key, in one dimension (13.6 ns), and the most guess work is five keys with XY both axes (1,290 bits, 297 pJ).

**Confirmation: the clock, gear and other timing or mechanism ideas, with dates (names only; secret details are not written here).** Clocks and gears: keys, locks and clocks with Swiss lever escapement and balance wheel, hairspring, grandfather pendulum and anchor escapement, verge, remontoire and tourbillon (18 Nov 2026, 1:46 AM and ; KEYS-LOCKS-CLOCKS-2026-11-18.md); overlapping rotating keys including three in a triangle, spinning or stationary (18 Nov, 1:46 AM); a centre gear with radiating keys, locks and gears, an open centre with smaller perimeter gears, junk-boat-style meshing, welding and locking, touching bearings carrying heat (18 Nov, 6:43 AM, ); the shutters and lens-cycler wheel (17 Nov, 11:52 AM); TwinPath with its gear-ratio picture of a fast and a slow path (12 Nov, 6:47 PM); spinning parts and magnets (17 Nov, 1:25 to 1:43 AM). Other timing ideas: the list in 4.3g. How they were used: the mechanical clock and gear ideas are too slow for per-bit work (the best mechanical window is about 45 ns, the lens-cycler as a hop switch cuts throughput to 55% / 37% / 19%), so they enter as a slow reference (the regulator beat as a fallback sync, 4.3g), as the stepping of a gate (cycler) and as the logic of the key mesh (lock, tooth, meshing, 4.3f and here); the gear-ratio picture is carried by TwinPath, where the x and y axes can use the long path as a delay line to arrive together. Nothing of the in the timing or mechanism family was left out.

**Prior-art note (known art; counsel judges).** Two-dimensional codes and row-and-column addressing, crossbar and matrix keypads, multi-axis keys and dimple-and-bitting locks, 2-D barcodes and error-correcting product codes are known. The keys meshing on both axes in a sealed zone, with per-tooth locks and a majority rule, may still be the; counsel judges that.

**Caveats.** Same (A) assumptions as 4.3f; guess work counts lock bits only; the axes are modelled as independent channels.

### 4.3j Ink principles: vanishing ink and steering with metals, electrons and fields () (work-match-2026-11-18/ink_check.py, ink_check.json; every device figure is (A), in the range of published devices)

**Physical principles used.** (1) Vanishing or invisible ink: a pattern that stays hidden until a reaction or activation (heat, light, a chemical, a voltage) reveals it, and that fades or is erased after use. (2) Photochromic: light switches molecules between two forms; the form relaxes back by itself or with heat. (3) Thermochromic: heat changes the colour. (4) Electrochromic: a voltage moves ions and electrons and changes the colour (a redox change). (5) Electrophoretic: charged pigment particles in a fluid are moved by an electric field, which shows or hides the pattern (the principle of electronic-paper displays). (6) Magnetic ink and ferrofluid: magnetic particles are moved by a magnet or coil, so the pattern is steered to another place. (7) Metals and electrodes: reversible metal plating and stripping by charge, and conductive metal inks, move or form the pattern; electromigration (electrons pushing metal atoms) is a wear risk. Applied to the sealed zone: the key pattern is written as ink, hidden at rest, armed (readable) only for the key mesh, then erased; with steering the pattern also sits at a different place each time (a moving key store, the physical version of the moving volleys of 4.3g).

**The past metals, electrons, magnet and material words (with dates).** 17 Nov 2026, : "Or magnets?"; 17 Nov, : options for lowering, dispersing or absorbing magnetic fields; 17 Nov, between 1:29 and : magnetic fields stored or converted into energy, and electric charges acting as gunpowder, or sound, vibrations or frequency, with magnets spun fast; 16 Nov: materials, metal bits, dust, gas, liquid and water, and organic to metals to powders; 17 Nov, 11:52 AM: flood gates with gases, liquids, solids or powders; 18 Nov, 12:32 PM (): tags that find each other "by magnetic"; 18 Nov, 1:46 AM: rotating keys that pass bits, energy or heat. No earlier word of the about ink was found in the files;  is logged as a new idea of the, and "remember" may point to a conversation that is not in the files read.

**Test.** The ink stores the key; a key store captured at a random moment is readable for the share of time it is armed. Arm and erase times, wear cycles, energy, a ghost of the erased key (1e-2 / 1e-3 / 1e-4) and stray reveal at rest (1e-3 / 1e-5 / 1e-7) are (A) (worst / middle / best). The ink may re-key only as fast as it can arm and erase, with the key readable at most 1% of the time; steered inks (electrophoretic, magnetic) also move the pattern among 16 places, so a fixed probe sees it 1/16 of the time. The keys are three, any two, in the final pass; every ink type is combined with every key rule, XY version, matcher, arithmetic and transport in 4.3k.

{o['ink']}

**Plain reading.** (1) The chain rate is unchanged (arming succeeds 99.9% to 99.999% per key and any two of three must arm), the extra energy is under 1 pJ per volley and the extra latency under 1%: the ink is cheap in the chain. (2) It hides the key: a key store captured at a random moment is readable 1% to 2% of the time with a static ink, and 0.06% to 0.13% with a steered ink, against 100% for electronic keys. (3) The price is the re-key cadence: arm and erase take 0.1 to 100 ms in these devices, so the ink can re-key only every 5,000 volleys (photochromic, best case) to 160 million volleys (electrochromic, worst case), against 1,000 for the electronic mesh; if the key store leaks, the share of the session read rises from 0.1% to 0.5% (photochromic best), 19.9% (photochromic middle) and up to the whole session (100%) for all the others. (4) Wear: 1.5 hours (photochromic, worst) to 2,780 hours (steered), at the cadence the ink needs; the photochromic wears fastest because it cycles most. (5) Ink cannot gate individual teeth at nanosecond speed; it only arms and erases keys. Only the best-case photochromic ink approaches the electronic cadence; every other row trades hiding at rest for slow re-keying. No hybrid is assumed here.

**Prior-art note (known art; counsel judges).** Invisible and vanishing inks (ancient, with heat, light or chemical reveal), photochromic, thermochromic and electrochromic materials, electrophoretic displays (electronic paper), ferrofluid and magnetic-particle displays, electrowetting, reversible metal electrodeposition, UV-reactive security inks and physically unclonable inks, and self-erasing media are known. The use of ink-like hidden, armed and erased, field-steered key patterns inside a sealed zone, tied to the keys, teeth and volleys, may still be the; counsel judges that.

**Caveats.** All device times, cycles, energies, ghost and stray rates are (A). No chemistry was run; nothing here is a measured device. The wear life assumes continuous operation at the cadence shown.

### 4.3k Final combined pass (), all inventions marked helped or not (), improvement pass (); translator only () (work-match-2026-11-18/: combined_final.py, improve_pass.py)

**What was combined.** Matcher (the veins matcher, the exact codes: primes, 1s/0s, Roman numerals, Braille, alphabet; and the colour/flash mix) x key mesh (none, or 2 to 5 keys, serial or parallel) x arithmetic (rounding on their side only; exact then round once; zero-and-restamp every 8 or 32; fixed-point; and the two  versions) x transport (no latch, latch deskew, and three volley versions: all the timing ideas, no top latch, no latch and no path compensation). {o['count_20000']:,} setups per size (the key mesh now also includes the x/y-axis keys of 4.3i and the ink-armed keys of 4.3j) at 300, 2,000 and 20,000 instructions, worst / middle / best. The chain rate is the product of: instruction found, keys mesh, 32-bit value arrives exact, arithmetic matches the vendor-style sequential result (numpy proxy).

**Best setup at 20,000 instructions (ranked by worst, then middle, then best chain rate, then exactness on the side, then latency):**

{tm('top_20000')}

**Best setup that is shielded and moving (volleys):**

{tm('volley_20000')}

**Best per arithmetic (protected setups, 20,000 instructions):**

{tm('perarith_20000')}

**Same table for 2,000 and 300 instructions (best protected, then best volleys):**

{tm('top_2000')}

{tm('volley_top_2000')}

{tm('top_300')}

{tm('volley_top_300')}

**Plain reading.** (1) The chain rate is set by identifying the instruction, not by the keys: every key option ties to within 0.002 points, so the mesh is chosen on latency, energy and guess work (criteria table in 4.3i). The best setup at all three sizes uses the veins matcher (steered tag, 8-way, spare routes, HoldGate, TwinPath), a majority key mesh (any 3 of 5, or any 2 of 3 when energy matters; x/y-axis keys when guess work or one-channel speed matters), the  arithmetic (the vendor side runs its own per-step rounding and the side keeps the whole difference), and latch-deskewed transport. It is the only arithmetic that is both the vendor-style result (100% by construction) and exact on the side (100%) at once; all other arithmetic choices give 4% to 8% match to the vendor-style sequential result. (2) The volley version (shielded and moving) costs about 0.01 points of chain rate in the worst case (97.439% against 97.452% at 20,000), 7 to 8 ns more latency worst case and about the same energy, and cuts a narrow observer's capture from 100% to 0.78% and the share read after a key leak from 100% to 0.1%. (3) Without the top latch, volleys fail in the worst and middle cases (0%) and reach 77.9% in the best case: the latch is required. (4) Worst-case chain rate falls with the number of instructions (99.08% at 300, 98.61% at 2,000, 97.44% at 20,000) because one-channel identification gets harder; the other two cases stay above 99.9%.

**: improvement pass.** Lever tested: return fire. The volley's own return shot repeats a chain that the key mesh found failed; errors are assumed independent between attempts (A) and the mesh misses a wrong key only at its false-accept rate. Spare routes, the early gate, the latch and the  arithmetic were already in the best setup. Chain rate with 0 / 1 / 2 repeats, worst / middle / best, 20,000 instructions: {" ; ".join(f"{n} repeat(s): "+" / ".join(f"{IM['20000'][f'retries={n}'][c]['bit_identical']*100:.5f}" for c in C3)+"%" for n in (0,1,2))}. Mean latency and energy rise only in the worst case (41.7 ns against 40.7 ns and 109.9 pJ against 107.1 pJ with one repeat). At 300 instructions one repeat gives {IM['300']['retries=1']['worst']['bit_identical']*100:.3f}% worst case. What could not be improved with the ideas alone: the arithmetic match is to a numpy proxy, not a chip; whether the vendor's real per-step order and fused behaviour can be reproduced stays open (OS-A item 3).

**: all inventions and newer ideas, marked helped or not (marking from the tests above; no new runtime for other inventions).** HELPED = a measured gain in the tests above; NO EFFECT = in the model, no change; NOT HELPING = tested and worse, or does not touch the translator; NOT TESTED = no model of the to test.

| Invention or piece | Mark | Evidence |
|---|---|---|
| Optical memory chip line: prism optical stack, HoldGate, TwinPath, bounce for delay, laser pulsed with storage, top latch, activity signal, per-layer colour | HELPED | Each is a switch in the ablation of 4.3g: the top latch is required for volleys; HoldGate with the pulsed laser cuts energy per word by 16% to 52%; padding and TwinPath remove path skew only when the latch is absent |
| CPU package optical links (around a core) | HELPED | The link margins and hop energy set every transport number |
| Tree, roots, veins, helices, magnet | HELPED | The best matcher is a steered tag on veins 8-way paths (4.3b) |
| Spare lanes and reroute (A6 pick) | HELPED | Repair term of the matcher; keeps 20,000 instructions reachable in the middle and best cases |
| Keys, locks, Swiss and grandfather clocks | HELPED | Per-tooth locks and key meshing (4.3f); the clock beat works as a fallback sync only (worst-case delivery 89.9% against 99.99% with a pilot) |
| Keys on an x-axis and y-axis () | HELPED | Halves key time on one channel at the same energy and guess work; both-axes version doubles guess work at twice the energy (4.3i) |
| Ink principles: vanishing ink, electrochromic, electrophoretic, photochromic, magnetic ink steered by metals, electrons and fields () | HELPED (hides keys at rest), with a cost | Key store readable 1% to 2% of the time (0.06% to 0.13% steered) instead of 100%; re-keying slows to 5,000 volleys or more (4.3j) |
| Magnets for power, spinning magnets, magnetic-field absorbers (17 Nov) | NOT HELPING | Power and heat ideas; only the magnetic tag of the 18 Nov 12:32 PM routing idea matters here, and it was tested as a route in 4.3b |
| Open the gate one step early | HELPED | Throughput up from 83.7% to 88.3% (worst), sync failure 4.4e-5 to 1.6e-12 |
| Shutters and lens-cycler gate | NOT HELPING (per volley) | As the hop switch it cuts throughput to 55% / 37% / 19%; mechanical stepping suits slow setup only |
| Towers and tiers | NO EFFECT | They carry the unlock and tier map of the software plan, not the translator numbers |
| Path monitor, radiation-hard and cold latches | NOT TESTED | No model of the translator uses them; the path monitor could serve as the alarm for the key mesh |
| Pumps, flood gates, hollow core, fan space, heating and cooling media, superfluids, places and climates | NOT HELPING | Thermal and mechanical; no effect on matching, timing or numbers in these tests |
| Qubits and quantum control racks; quantum beyond qubits | NOT HELPING / NOT TESTED | the owner has no qubit of the to model (Section 3); control racks would be users of compute, not part of the translator; secure-link ideas outside qubits stay open (OQ7) |
| Original six (vehicle, ice module, hull, power and compute campus, orbital compute, fab park) | NOT HELPING (they would use it) | The campus and orbital compute would run translated code; no runtime was started for them (). Nuclear is kept separate and not included |
| Software plan (tiers, unlock, sealed zone, decoys, shuffle) | HELPED | The translator sits inside it; the key mesh and the shielded volleys are its sealed-zone transport |
| New this session: colour-light matcher and reverses, exact codes, restamp, timing-encoded values, multi-key, volleys, totaled rounding | HELPED | Results of 4.3b to 4.3h |

**Status.** OS-A stays PARTLY addressed. Open (hint-free), item 3 of the translator list, rounding, conversion and overflow: Goal: results identical to the original, number for number, including after vendor updates, with exact conversion of float inputs and outputs and defined behaviour at division, shifting and overflow. Limits: the side, the ideas only; performance not compromised. Beat: with  arithmetic the chain reaches 97.44% / 99.94% / 99.999% (worst / middle / best at 20,000 instructions) bit-identical to a numpy vendor-style sequential float32 sum, and 99.93% / 99.99996% / 100% with one repeat; a chip-level match, the multiply-add fused or not, division, square root and shifts are not tested.

**Caveats.** Everything marked (A) is mine; the vendor-style results are numpy proxies, not Nvidia match rates; the ranking is a model, not a measurement.

"""
a2="### 4.4 Public-facts note (known art; not the; counsel judges)"
assert a2 in core
core=core.replace(a2,sec+a2,1)
open(FS+"CORE-QUBITS-SOFTWARE-FROM-the-IDEAS-2026-11-18.md","w",encoding='utf-8').write(core)
# ---- brief
br=open(FS+"SOFTWARE-DESIGN-BRIEF-2026-11-18.md",encoding='utf-8').read
bl="".join(f'**{t} PT (chat id {k}), the message:**\n\n> "{q}"\n\n**Status line ({NOW}):** {s}\n\n' for t,k,q,s in Q)
b8g="### 8G. The five problems the owner was asked (plain words), status after these answers"
assert b8g in br
br=br.replace(b8g,bl+b8g,1)
# source integrity rows
row_anchor="|  | The message on rounding and timing () | **Verbatim** (Section 8F). |"
assert row_anchor in br
rows=row_anchor+"\n"+"\n".join(f"| Nov 18, {t} | The message ({k}) | **Verbatim** (Section 8F). |" for t,k,q,s in Q if k!="")
br=br.replace(row_anchor,rows,1)
br=br.rstrip("\n")+f"\n- Added {NOW} 18 Nov:  to , , , ,  and  messages logged verbatim in Section 8F with status lines ( was not received verbatim). Results are in the core report, Sections 4.3f to 4.3k: two-key and multi-key meshing, shielded moving volleys, prism bounce and long/short timing compensation with all the timing ideas (named, secret ones named only), rounding totaled to their side with the side keeping the whole difference, and the final combined ranking with every invention marked helped or not. Scope: translator only (); no runtime was started for other inventions. OS-A stays PARTLY addressed. Nothing filed, paid for, sent or published; claims untouched.\n"
open(FS+"SOFTWARE-DESIGN-BRIEF-2026-11-18.md","w",encoding='utf-8').write(br)
print("ok",NOW)
