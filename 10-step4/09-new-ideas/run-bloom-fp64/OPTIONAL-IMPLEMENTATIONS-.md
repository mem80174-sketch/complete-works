# OPTIONAL-IMPLEMENTATIONS- (SEALED: mine, not the; nothing here is accepted, filed or built)

PRIVATE. Tue Dec 1 2026. review ideas only. project accepts or rejects each. If accepted, any claim could only sit on the combination, because the Ozaki II method (arXiv 2609.37693, ETH Zurich) and SOFC fuel cells (Bloom Energy, 380 US patents) are public.

## GPU block + FP64 emulation (Comparison B)

| ID | Option | Why it might help | Needs |
|---|---|---|---|
| OI-B1 | Keep INT8 at the full FP8 rate in the block (NVIDIA cut it on B300) so the 16-multiply INT8 scheme runs at full speed | About 1.84x the FP4 path per peak (1/16 vs 2/59) | Bench; accumulator width of at least INT32 for K up to 2^14 |
| OI-B2 | Block-scaled E2M1 unit with accumulator wide enough for the paper's K limit | Needed for the 59-multiply FP4 scheme; fits the block-shared scale | Bench for exactness |
| OI-B3 | A Syldrun dispatcher that picks INT8, FP8 or FP4 scheme per matrix size and inner dimension (the paper picks the fewest multiplies that still fit K) | Always the cheapest exact scheme | Sim, then bench |
| OI-B4 | Stage the residue planes in the tower memory next to the compute | The method is memory-heavy (many planes) | A cycle-level sim (none yet) |
| OI-B5 | Ship no FP64 matrix silicon; use emulation only | Frees area for FP4/FP8 units | Customer check: some codes need true FP64, not truncated emulation |

## Power items (Comparison A)

| ID | Option | Why it might help | Needs |
|---|---|---|---|
| OI-A1 | Treat a Bloom-class SOFC as the public source and keep the pieces (router #82, heat loops #106/#26, battery-to-grid + DC unit #353, grid-tapped backup #348) as the add-on system around it | Plays to what the owner owns; avoids claiming the fuel cell | counsel on prior art and freedom to operate |
| OI-A2 | Route digester biogas from the spider garbage loop (#305) to a SOFC | Biogas is a listed Bloom fuel; the loop already makes biogas CO2 and methane | Sim of biogas volume and clean-up |
| OI-A3 | Re-run the #73 SOFC section with a mobile SOFC datasheet for the specific power | The assumption (0.05-0.3 kW/kg) is above Bloom's stationary 0.025 kW/kg | A public mobile SOFC datasheet |
