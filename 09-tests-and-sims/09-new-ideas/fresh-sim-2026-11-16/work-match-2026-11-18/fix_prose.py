p="/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/CORE-QUBITS-SOFTWARE-FROM-the-IDEAS-2026-11-18.md"
s=open(p,encoding='utf-8').read
import re
R=[("without latch and without padding 0.8255 / 0.8255 / 0.8255 (share of hop positions outside the window, worst / middle / best 0.83)","without the latch and without padding, 83% of the hop positions (82.6% in all three cases) fall outside the timing window; with padding the share is 0"),
("(256 words arrive exact 24% in the worst case), so 16 to 64 words is the working range.","(64 words arrive exact 94.7% of the time in the worst case, 256 words 38% worst and 79.5% middle), so 16 words is the working length here; 64 words suits the middle and best cases."),
("Moving costs 3 to 7 times the plain static energy and 7% to 16% of throughput (hop settle); shielding adds 3 to 5 times.","Moving costs 3 to 7 times the plain static energy and 5% to 16% of throughput (hop settle); shielding alone costs 8 to 11 times the plain energy (cipher cost, (A))."),
("HoldGate with the pulsed laser cuts energy per word by 16% to 52%","HoldGate with the pulsed laser cuts energy per word by 14% to 54%"),
("about the same energy, and cuts","slightly lower energy (hold gating), and cuts"),
("the extra energy is under 1 pJ per volley and the extra latency under 1%","the extra energy is under 1 pJ per volley and the extra latency about 2% of the mesh time"),
("arm and erase take 0.1 to 100 ms in these devices","arm and erase take from 0.1 microsecond to 100 ms in these devices (photochromic, best case, to electrochromic, worst case)"),
("(100%) for all the others","(93% to 100%) for all the others"),
("and up to the whole session (100%) for all the others.","and 93% to 100% for all the others."),
("(4) Wear: 1.5 hours (photochromic, worst) to 2,780 hours (steered), at the cadence the ink needs; the photochromic wears fastest because it cycles most.","(4) Wear: from 55 seconds (photochromic, best case, the fastest cadence) and 9 minutes (photochromic, middle) up to 2,780 hours (steered inks), at the cadence the ink needs; the photochromic wears out fastest because it cycles most often with the fewest cycles available.")]
for a,b in R:
    if a in s: s=s.replace(a,b)
    else: print("MISSING",a[:50])
open(p,"w",encoding='utf-8').write(s)
