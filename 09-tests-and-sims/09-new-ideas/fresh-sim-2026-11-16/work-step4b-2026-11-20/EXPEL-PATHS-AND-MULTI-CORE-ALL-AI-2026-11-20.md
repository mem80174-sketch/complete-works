# Expel paths out of the endless core: reuse the update channels vs separate dedicated channels (project ,)

The words:  "Maybe also just use separates, I think" 


Compared: A = reuse the update/upgrade channels (one or many); B = separate dedicated expel-only one-way channels (one or many, diverse, with drills); C = separate first, update channel only as a fallback. Stand-in model (generic).

## Expel success, escape-through-the-channel, BACKFLOW and update-path-touched (worst / mid / best)

| design | success normal | success when the update channel is attacked | escape via channel (attacked) | backflow (normal) | update path touched (normal) | cost | parts |
|---|---|---|---|---|---|---|---|
| A1 reuse ONE update channel | 50.1% / 72.2% / 85.5% | 19.1% / 50.7% / 72.8% | 24.0% / 12.2% / 6.4% | 9.2% / 4.9% / 2.4% | 22.2% / 11.8% / 5.9% | 1.0 | 1 |
| A2 reuse MANY update channels (3) | 65.6% / 82.6% / 90.8% | 35.6% / 70.0% / 85.6% | 37.6% / 16.3% / 7.3% | 13.8% / 6.0% / 2.8% | 30.7% / 14.0% / 6.8% | 3.0 | 3 |
| B1 ONE separate expel-only channel (one-way, untested) | 69.2% / 83.8% / 91.7% | 69.2% / 83.8% / 91.7% | 1.2% / 0.7% / 0.3% | 0.8% / 0.4% / 0.2% | 0.8% / 0.4% / 0.2% | 3.0 | 3 |
| B2 ONE separate channel + scheduled drills | 79.8% / 89.7% / 94.9% | 79.8% / 89.7% / 94.9% | 1.2% / 0.6% / 0.3% | 0.8% / 0.4% / 0.2% | 0.8% / 0.4% / 0.2% | 3.4 | 3 |
| B3 MANY separate (3, same type) + drills | 90.9% / 95.5% / 97.8% | 90.9% / 95.5% / 97.8% | 1.4% / 0.7% / 0.3% | 1.0% / 0.4% / 0.2% | 1.0% / 0.4% / 0.2% | 10.2 | 9 |
| B4 MANY separate (3, diverse media/makes) + drills | 93.0% / 96.7% / 98.3% | 93.0% / 96.7% / 98.3% | 1.4% / 0.6% / 0.3% | 0.8% / 0.3% / 0.2% | 0.5% / 0.2% / 0.1% | 12.0 | 12 |
| C hybrid: 2 diverse separate + 1 update channel as fallback | 87.7% / 94.4% / 97.3% | 85.9% / 94.0% / 97.2% | 2.2% / 0.8% / 0.3% | 1.1% / 0.5% / 0.2% | 1.7% / 0.4% / 0.2% | 9.0 | 9 |

## Swarm (100 threats expelled at once): share expelled and legit-update disruption (mid)

| design | expelled within window | legit updates disrupted |
|---|---|---|
| A1 reuse ONE update channel | 1% | 20% |
| A2 reuse MANY update channels (3) | 4% | 60% |
| B1 ONE separate expel-only channel (one-way, untested) | 17% | 0% |
| B2 ONE separate channel + scheduled drills | 18% | 0% |
| B3 MANY separate (3, same type) + drills | 57% | 0% |
| B4 MANY separate (3, diverse media/makes) + drills | 58% | 0% |
| C hybrid: 2 diverse separate + 1 update channel as fallback | 39% | 20% |

## Recommendation (stand-in evidence)
- SEPARATE dedicated one-way expel-only channels are safer. Reusing the update channels makes the expel path two-way, so a hijack turns into an escape route (worst case attacked: 24-38% escape via channel vs ~1-2% separate), allows things to come BACK (backflow 9-14% worst vs about 1% separate) and touches the update path (22-31% worst vs about 1%).
- With separate channels the update/upgrade download-upload path stays untouched in this model (touched 0.1-1.0% from shared facilities/people only), so the 'always safe and untouched' goal holds to about 99%, not 100%.
- Best value: B3/B4, several separate channels with scheduled drills (untested dedicated channels rot: B1 0.69 vs B2 0.80 worst). B4 (diverse media/makes) is best (about 93% / 97% / 98% success); hybrid C adds fallback but re-opens the update path a little, so only use C if the update channel is itself isolated.
- Cost: separate channels cost 3-4x per channel and add parts; reuse is cheapest but rides the update path, which is the thing required kept clean. Expel is a one-way door, so endless depth does not slow it.
- Residual: human handling of the physical drive (the threat arrives in the real world: keep it air-gapped), common-mode flaws in shared keys or hardware, drills not done, fake acknowledgements, and a fast breakout before the expel lands.
- Tests passed: 30/30.

# Multiple separate endless-core boxes vs one (project)

The words: "Perhaps multiple endless core box things"


Stand-in model. Threats are distributed over M cores; breakout of one core can cascade to others with an isolation-dependent chance; cores above capacity weaken; threats in the same core collude; a swarm built on one template can correlate across cores through a leak. Cost: single core = 1.0.


## 100 threats: share of contained threats freed / P(any gets out) / P(systemic majority cracked)

| routing | M | worst | mid | best | cost | overload (mid) |
|---|---|---|---|---|---|---|
| R1 all in one core | 1 | 88.3% / 88% / 88% | 23.3% / 23% / 23% | 4.2% / 4% / 4% | 1.0 | 100% |
| R2 grouped by type | 1 | 87.3% / 87% / 87% | 21.1% / 21% / 21% | 2.9% / 3% / 3% | 1.0 | 100% |
| R2 grouped by type | 3 | 41.6% / 64% / 43% | 6.4% / 15% / 2% | 1.0% / 2% / 0% | 1.8 | 81% |
| R2 grouped by type | 10 | 26.3% / 53% / 7% | 3.3% / 11% / 0% | 0.5% / 2% / 0% | 4.6 | 22% |
| R2 grouped by type | 30 | 25.5% / 52% / 1% | 3.4% / 11% / 0% | 0.3% / 1% / 0% | 12.6 | 7% |
| R3 random per threat | 1 | 88.3% / 88% / 88% | 23.3% / 23% / 23% | 4.2% / 4% / 4% | 1.0 | 100% |
| R3 random per threat | 3 | 44.8% / 70% / 48% | 7.3% / 17% / 4% | 0.8% / 2% / 0% | 1.8 | 100% |
| R3 random per threat | 10 | 27.8% / 67% / 11% | 2.9% / 15% / 0% | 0.3% / 3% / 0% | 4.6 | 0% |
| R3 random per threat | 30 | 28.5% / 81% / 2% | 3.4% / 24% / 0% | 0.3% / 4% / 0% | 12.6 | 0% |
| R4 diverse core designs + random | 1 | 88.3% / 88% / 88% | 23.3% / 23% / 23% | 4.2% / 4% / 4% | 1.0 | 100% |
| R4 diverse core designs + random | 3 | 37.9% / 70% / 34% | 6.4% / 17% / 2% | 0.8% / 2% / 0% | 1.8 | 100% |
| R4 diverse core designs + random | 10 | 17.1% / 67% / 0% | 2.0% / 15% / 0% | 0.3% / 3% / 0% | 4.6 | 0% |
| R4 diverse core designs + random | 30 | 13.8% / 81% / 0% | 1.9% / 24% / 0% | 0.2% / 4% / 0% | 12.6 | 0% |

## 1000 threats: share of contained threats freed / P(any gets out) / P(systemic majority cracked)

| routing | M | worst | mid | best | cost | overload (mid) |
|---|---|---|---|---|---|---|
| R1 all in one core | 1 | 100.0% / 100% / 100% | 100.0% / 100% / 100% | 54.5% / 55% / 55% | 1.0 | 100% |
| R2 grouped by type | 1 | 100.0% / 100% / 100% | 100.0% / 100% / 100% | 55.4% / 55% / 55% | 1.0 | 100% |
| R2 grouped by type | 3 | 100.0% / 100% / 100% | 83.4% / 99% / 92% | 18.0% / 41% / 8% | 1.8 | 100% |
| R2 grouped by type | 10 | 99.9% / 100% / 82% | 56.5% / 97% / 4% | 9.2% / 36% / 0% | 4.6 | 50% |
| R2 grouped by type | 30 | 99.9% / 100% / 10% | 55.9% / 97% / 0% | 9.0% / 34% / 0% | 12.6 | 17% |
| R3 random per threat | 1 | 100.0% / 100% / 100% | 100.0% / 100% / 100% | 54.5% / 55% / 55% | 1.0 | 100% |
| R3 random per threat | 3 | 100.0% / 100% / 100% | 84.1% / 99% / 94% | 16.9% / 41% / 8% | 1.8 | 100% |
| R3 random per threat | 10 | 95.3% / 100% / 100% | 31.8% / 94% / 7% | 3.9% / 28% / 0% | 4.6 | 100% |
| R3 random per threat | 30 | 55.7% / 100% / 65% | 13.0% / 81% / 0% | 1.3% / 20% / 0% | 12.6 | 99% |
| R4 diverse core designs + random | 1 | 100.0% / 100% / 100% | 100.0% / 100% / 100% | 54.5% / 55% / 55% | 1.0 | 100% |
| R4 diverse core designs + random | 3 | 100.0% / 100% / 100% | 82.8% / 99% / 92% | 16.6% / 41% / 7% | 1.8 | 100% |
| R4 diverse core designs + random | 10 | 94.2% / 100% / 100% | 27.3% / 94% / 3% | 3.4% / 28% / 0% | 4.6 | 100% |
| R4 diverse core designs + random | 30 | 42.8% / 100% / 13% | 7.9% / 81% / 0% | 1.0% / 20% / 0% | 12.6 | 99% |

## Reading
- Many cores shrink the BLAST RADIUS a lot (worst, 100 threats: about 88% freed with one core, 17-28% with 10 cores; mid 23% -> 2-3%) because a crack frees only the threats inside that core, load per core stays under capacity, and colluders are split up. Diverse core designs help most because a crack transfers less.
- But P(ANY threat gets out) does not fall in proportion, and with 30 cores it can rise again (more independent cores = more chances for one crack, plus cross-core correlation by a template swarm). So multiple cores limit the damage of an escape, they do not prevent every escape; keep depth, the expel path and the human killswitch.
- Cost rises from 1.0x (one core) to about 1.8x at 3 cores, 4.5x at 10 and 12x at 30 (per-core fixed overhead + a small shared layer upkeep); in the middle case blast radius is already ~2% at 10 diverse cores, so more than about 10 buys little and costs a lot.
- Residual: shared hypervisor/hardware/keys (cascade), a side channel that lets an attacker correlate across cores, an orchestrator/router compromise, overload during a big swarm, and the admin plane that manages all cores.
- Tests passed: 21/21.
