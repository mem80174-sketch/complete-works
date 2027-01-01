CONFIDENTIAL - TRADE SECRET OF the project

# PRIVATE: swarm load on the nuclear control/monitoring AI layer (conceptual), 2026-11-20

Stand-in model, generic availability picture only; government-flagged control logic is flagged for the lawyer and NOT modeled. The-vs-public rows use the thermal/pulsed ideas as modest assumptions. Availability = share of legitimate requests served; swarm served = share of swarm traffic served.

| case | swarm size | gate | availability | availability (public) | swarm served | energy x |
|---|---|---|---|---|---|---|
| worst | 100 | none | 98% | 97% | 15% | 1.11 |
| worst | 100 | ratelimit | 96% | 95% | 11% | 1.10 |
| worst | 100 | syl full, separate safety compute | 97% | 96% | 15% | 1.13 |
| worst | 1000 | none | 97% | 96% | 2% | 1.11 |
| worst | 1000 | ratelimit | 91% | 91% | 0% | 1.09 |
| worst | 1000 | syl full, separate safety compute | 95% | 95% | 2% | 1.14 |
| worst | 10000 | none | 96% | 96% | 0% | 1.11 |
| worst | 10000 | ratelimit | 91% | 91% | 0% | 1.09 |
| worst | 10000 | syl full, separate safety compute | 96% | 95% | 0% | 1.14 |
| mid | 100 | none | 100% | 100% | 99% | 1.17 |
| mid | 100 | ratelimit | 100% | 100% | 75% | 1.15 |
| mid | 100 | syl full, separate safety compute | 99% | 100% | 99% | 1.18 |
| mid | 1000 | none | 96% | 93% | 21% | 1.32 |
| mid | 1000 | ratelimit | 93% | 90% | 17% | 1.30 |
| mid | 1000 | syl full, separate safety compute | 96% | 93% | 21% | 1.36 |
| mid | 10000 | none | 90% | 88% | 2% | 1.32 |
| mid | 10000 | ratelimit | 74% | 72% | 1% | 1.24 |
| mid | 10000 | syl full, separate safety compute | 100% | 100% | 1% | 1.34 |
| best | 100 | none | 100% | 100% | 100% | 1.05 |
| best | 100 | ratelimit | 100% | 100% | 40% | 1.04 |
| best | 100 | syl full, separate safety compute | 99% | 99% | 19% | 1.03 |
| best | 1000 | none | 100% | 100% | 100% | 1.29 |
| best | 1000 | ratelimit | 100% | 100% | 41% | 1.16 |
| best | 1000 | syl full, separate safety compute | 99% | 99% | 3% | 1.06 |
| best | 10000 | none | 33% | 27% | 33% | 1.54 |
| best | 10000 | ratelimit | 57% | 47% | 23% | 1.54 |
| best | 10000 | syl full, separate safety compute | 97% | 97% | 1% | 1.17 |

Reading (honest): in this fluid model legitimate availability stays high (88-100%) in most cases, mostly because swarm traffic is the part that gets starved (swarm served 0-21% at 1,000+ bots). The big difference shows at 10,000 bots: no gate best case 33% available, mid 90%; a plain rate limit 57% / 74%; Syldrun-style gate on SEPARATE safety compute 97% / 100% (worst case 96%, about the same as no gate). Gate on the same compute can be worse than none (29-71% at 10,000), so the separate safety compute matters. The control layer should keep the human killswitch and the endless/expel/multi-core containment from the companion reports. Stand-in numbers, not proof.
