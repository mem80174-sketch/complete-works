c=open('CORE-QUBITS-SOFTWARE-FROM-the-IDEAS-2026-11-18.md').read
sec=open('work-match-2026-11-18/SEC_43l.md').read
if "### 4.3l" in c:
    i=c.index("### 4.3l"); j=c.index("## 5. Open problems"); c=c[:i]+c[j:]
c=c.replace("## 5. Open problems",sec+"\n## 5. Open problems",1)
rows=["| Game boards, rules and mazes as routes, codes, keys and checks ( to ) | NOT HELPING on match rate; one cheap check helps | None beat the veins routing; grid route 92% worst case as a route alone (the veins 8-branch 97%); the domino end-match check is cheapest at 11 slots; the Dos pair-sum key is fastest and weakest; mazes cost latency for forgery work (4.3l) |",
"| Golden ratio, pi and nautilus designs ( to ) | NOT HELPING (ties) | Golden spacing cuts spur crosstalk but loses delivery at the same period; pi spacing fails; nautilus path layouts change nothing measurable; Fibonacci and pi key patterns tie on match rate (4.3l) |",
"| Periodic table, molecules and assigned weights as codes and keys (, ) | NOT HELPING (ties) | Valid and compact (molecule key: 95 bits of forgery work at 12 ns worst) but the match rate ties with plain keys (4.3l) |",
"| Bypassing the DMZ () | FASTER, LESS SAFE | About 1 ns faster in the middle case and 0.00005 points more accurate; the wire is fully readable and the other side sees plaintext (4.3l) |",
"| One-way relay with wipe to placeholder and takeover () | HELPED (residue) | Residue chance 100% to 3e-5 worst case; match above 99.98% worst case; full overlap of wipe and takeover breaks matching (about 82%) (4.3l) |"]
k=c.index("| Ink principles: vanishing ink"); e=c.index("\n",k)
c=c[:e+1]+"\n".join(rows)+"\n"+c[e+1:]
open('CORE-QUBITS-SOFTWARE-FROM-the-IDEAS-2026-11-18.md','w').write(c)
b=open('SOFTWARE-DESIGN-BRIEF-2026-11-18.md').read
b=b.replace("**Status line ():**","**Status line ():**")
open('SOFTWARE-DESIGN-BRIEF-2026-11-18.md','w').write(b)
c=open('CORE-QUBITS-SOFTWARE-FROM-the-IDEAS-2026-11-18.md').read.replace("Status line ()","Status line ()"); open('CORE-QUBITS-SOFTWARE-FROM-the-IDEAS-2026-11-18.md','w').write(c)
# sealed addendum
s=open('SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md').read
s+="""
## Addendum,  18 Nov: final all-combinations pass ( to ), optional side only
- Result on the model: a translator solution exists at all three sizes: 99.998% (20,000), 99.9997% (2,000), 99.99991% (300) worst case, 100% middle and best, the side exact, with two repeats; it is veins routing (8 branches, steered) plus HoldGate and TwinPath, the  rule (vendor total, the whole difference), latch-deskew timing and a fast two- or three-key DMZ mesh. Without repeats the worst case is 97.5% to 99.1%. These are model numbers with my assumptions (A), not measurements and not Nvidia hardware.
- Games, mazes, Dos, periodic table, molecules, weights, golden ratio, pi and nautilus did not beat the pieces on match rate (ties within 1e-6 in the mesh stage). Optional reading: their value would be as extra ways to describe the same keys and routes (for the patent text), not as performance gains. Counsel could judge whether claiming them as alternatives adds breadth; not my call.
- DMZ versus direct: bypassing the DMZ costs nothing in match rate worth noting and saves about 1 ns; the DMZ buys readable-share 100% to 0.00078% and key-forgery work of 72 to 1,290 bits. the optional read: keep the DMZ; the case for bypass would be only latency.
- One-way relay: the order works in the model; the only unsafe option is starting the takeover before the wipe ends. The two-pass wipe control (mine) adds latency for residue far below any plausible need.
- Method caveat for counsel: the exhaustive search prunes setups that are beaten on all six numbers by another setup (exact for the rankings used); every other stage is fully crossed. Counted combinations: 18.4 trillion per size.
- Bug fixed during this pass: game routes lacked the low-light error term, which made the Connect-4 stack route look like a winner at 20,000. Fixed and all results rerun.
- Prior art to hand counsel: board-game-derived coding (chess/go notation, Zobrist hashing), domino/linked-chain checks (chained checksums), grid parity (two-dimensional parity, Elias 1954), Minesweeper-style neighbour counts (neighbour checksum), maze routing (Lee algorithm, 1961), Fibonacci coding (Zeckendorf 1972), golden-ratio hashing (Knuth), spiral waveguide delay lines, secure erase and overwrite (Gutmann 1996), data diodes and one-way gateways.
"""
open('SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md','w').write(s)
l=open('CORRECTIONS-LOG.md').read
l=l.rstrip("\n")+"\n| 61 | 1:45–2:25 PM 18 Nov | `SOFTWARE-DESIGN-BRIEF-2026-11-18.md/.html/.pdf` (8F, status); `CORE-QUBITS-SOFTWARE-FROM-the-IDEAS-2026-11-18.md/.html/.pdf` (4.3l added, helped-or-not rows, Section 4 quotes); `SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md` (addendum appended); `work-match-2026-11-18/` (engine.py, engine_codes.py, codes.py, xy_check.py, ratios_check.py, relay_check.py, volley_check2.py, full_space2.py, final_tables.py) | (1) ,  to ,  to , , ,  logged verbatim ( taken from the parent's journal memory;  and  were not received). (2) Game routes were missing the low-light error term (Connect-4 stack scored 99.5% at -31 dB); added and everything rerun. (3) The first full-space run ranked 'rounding on their side only' first (the side only 5% exact); rankings now require the side exact. (4) The full search now keeps the front of setups not beaten on all six numbers (exact for the rankings), so the earlier no-pruning statement applies only to the previous version. (5) Tie-break between setups within 1e-6 is exposure then latency. (6) : all-inventions pass NOT started here. |\n"
open('CORRECTIONS-LOG.md','w').write(l)
