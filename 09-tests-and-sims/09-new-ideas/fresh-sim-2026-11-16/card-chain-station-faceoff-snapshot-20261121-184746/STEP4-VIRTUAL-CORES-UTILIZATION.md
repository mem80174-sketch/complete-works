# / — virtual / digital cores across the model

**Logged:**;, America/Los_Angeles
**Evaluated:**, America/Los_Angeles
**Credit:** 100% the project. review is not a co-inventor. Public vCPU / SMT / logical-core practice standing alone is PUBLIC (PVCPU1).
**Fold:** into existing **#139 / HVCORE1** (notes on #107, #125, #140). “Please” is approval to fold them in and sim the utilization gain, not a new unique row. never issued, not a miss.

## Direct answers

- **Virtual or digital cores:** yes, they can be added wherever they help utilization, parallel work, or scheduling — under Syldrun, on real hardware. They are the already-logged #139 cores, not a newly invented core type.
- **Virtual or digital energy:** no. A virtual core runs on real silicon and draws real watts. It is not a #1 supply lever and does not manufacture energy. That does not close 1.875 vs 2.8 by itself.

## Where they help

- Idle or under-used physical capacity (ties to #125 idle-on backfill): virtual cores can run useful work in idle slots, scheduled by Syldrun (#107).
- Parallelizable or wait-hidden work (I/O, path stalls, cooling cycles), including #148 throttle split-rejoin.
- Spawning software workers so endless cores are not limited to a physical core count, contained, healed, and recycled under Syldrun (already #139).

## Where they do not help

- Physical execution resources already fully used for useful work: adding vcores mainly adds context-switch, memory-pressure, and controller overhead and can reduce net throughput.
- Heat-limited units already at their power or thermal cap: more threads can raise heat and cause throttling.
- Memory-bandwidth or path / store-feed saturated work: extra logical cores cannot exceed those physical doors.
- As a source of energy / “digital energy.”

## Honest utilization / throughput bound

Formula (public arithmetic, not a the measurement): `new_u = min(1, max(0, u0 + (1-u0)*fill - overhead))`; `net_gain = new_u - u0`. Always at or under the physical ceiling of 1. Net gain ≤ max(0, utilization improvement minus overhead) when speaking of a positive win; a negative net is possible if overhead exceeds the fill.

Public SMT / vCPU gains are workload-dependent and can be near zero or negative under saturation, contention, or heat limits. No the percent is assigned.

Illustrations (not the):

| Baseline useful utilization u0 | Idle fill | Overhead | New u (capped at 1) | Net gain | Throughput uplift vs baseline |
|---:|---:|---:|---:|---:|---:|
| 50.0% | 50.0% | 5.0% | 70.0% | 20.0% | 40.0% |
| 90.0% | 50.0% | 5.0% | 90.0% | -0.0% | -0.0% |
| 100.0% | 50.0% | 5.0% | 95.0% | -5.0% | -5.0% |
| 50.0% | 50.0% | 30.0% | 45.0% | -5.0% | -10.0% |

Example reading: at 50% useful utilization, filling half the idle at 5% overhead raises useful utilization to 70% (net +20 percentage points, +40% vs that baseline). At 100% useful utilization, the same overhead is a net loss. If overhead exceeds the filled idle, net is zero or negative.

**Still needs a real-world test:** measured baseline useful utilization on the workload and silicon, the fill fraction, and overhead (context switch, memory pressure, Syldrun/controller energy, added heat). Then net after overhead.

**Self-tests:** PASS. ev mid-edge remains 1.609 / 1.609. Headlines unchanged. Does not move 1.875 vs 2.8, 1.167, or store-feed. CARD1 and CARD2 stay open.

Nothing filed.
