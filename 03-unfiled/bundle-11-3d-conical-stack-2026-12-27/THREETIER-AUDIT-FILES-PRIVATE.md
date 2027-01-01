# Inclusion / coverage / no-misses / low-ranked summary -- - (PRIVATE)

| Idea | Verbatim words | Earliest id | Where included | Sims | Status |
|---|---|---|---|---|---|
| Flashpoint energy source question | "?" |, | Bundle 10 Sec. 8C.7 honest note (supply-powered, creates no energy) | n/a | Answered in spec |
| Wire energy issue question | "?" | | Sec. 8C.7 (savings are interconnect energy) | sim_3tier_optical_wave_maxloops.py | Answered |
| Copper wire question | "Question, copper wire?" | | Sec. 8C.7 Tier 1, Claim 97 | tier1 cladding model | Included |
| Laser prism crystal, new mats + copper, waves hop past | "?" | | Sec. 8C.7 Tiers 1-3, Claims 97-99, Table 15 | tier2 optical, tier3 wireless, acoustic | Included |
| Space, CUDA/new CUDA security, Syldrun, Step4 | " 😀" |, | Sec. 8C.7 integration (CUDA/replacement CUDA, no Syldrun name), Part VII Sec. 8D.3B, Claims 100-101 | Step 4 max loops | Included |

## Sim coverage
- B10_TIER1_CU_GEM_LOCAL: tier1 cladding resistance model.
- B10_TIER2_LASER_PRISM_OPT: optical vs copper by distance, crossover, WDM.
- B10_TIER3_WAVE_HOP_PAST: wireless delay with transceiver overhead, acoustic transit.
- B10_3TIER_CUDA_SECURITY: loop 6 isolation/fallback/scheduling/recapture.

## No-misses
- 5 new messages checked; 5 found; 5 included; 0 missing.

## Low-ranked / honest limits
- Cladding lowers copper resistance only ~0.6%-1.4%.
- Wireless hop-past loses to copper at 0.1 mm because of transceiver latency, and costs more energy than copper at 1 mm.
- Acoustic waves are ~500-1,080x slower than repeatered copper; sensing only.
- Optical crossover (1.92-3.45 mm) depends on assumed overheads.
- Loop 6 marginal gain +0.324% relative, so sustained convergence only at Loop 7.
