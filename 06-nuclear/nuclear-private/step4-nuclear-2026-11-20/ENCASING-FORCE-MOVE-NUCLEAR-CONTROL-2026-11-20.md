CONFIDENTIAL - TRADE SECRET OF the project

# Per-item refreshed encasing / force-move on the PRIVATE nuclear control/AI layer (conceptual)

The words : ""


PRIVATE, conceptual only. Same engine and stand-in numbers. Government-flagged items: flagged for lawyer, not modeled.

Stand-in model. Each contained threat has its own encasing; the threat tries to corrupt or pin it; refreshes re-seal it; a force-move (to another core, another box or an expel channel) needs an intact encasing, a movable state, a working mover and an available destination. Ties to (staged items are born encased), (many cores = many destinations) and - (the expel channels).

## Force-move success, corruption before the move, latency and maintenance cost (worst / mid / best)

| design | force-move success | encasing corrupted before the move | latency ms | cost per item per step |
|---|---|---|---|---|
| E0 no per-item encasing | 10.2% / 50.8% / 68.9% | 0.0% / 0.0% / 0.0% | 1500 | 0.000 |
| E1 encasing set once at entry (static) | 0.0% / 6.0% / 91.9% | 100.0% / 93.9% / 6.6% | 30 | 0.020 |
| E2 refreshed every 20 steps (fixed) | 9.7% / 92.2% / 98.2% | 89.4% / 3.6% / 0.0% | 30 | 0.070 |
| E2b refreshed every 5 steps (fixed) | 80.5% / 95.3% / 98.2% | 11.4% / 0.1% / 0.0% | 30 | 0.220 |
| E2c refreshed every 100 steps (fixed) | 0.0% / 49.9% / 98.0% | 100.0% / 47.3% / 0.0% | 30 | 0.030 |
| E3 refreshed at random intervals (mean 20) + re-keyed + shadow moved | 88.4% / 95.5% / 98.0% | 3.0% / 0.0% / 0.0% | 30 | 0.070 |
| E4 E3 + mover and keys held OUTSIDE the threat's reach | 92.8% / 97.5% / 98.6% | 0.0% / 0.0% / 0.0% | 25 | 0.070 |

Maintenance cost at scale (items x cost per item per step), E3 mid: 100 items = 7 units/step, 10,000 items = 700 units/step, 1,000,000 items = 70,000 units/step.

## Reading
- A per-item encasing that is NOT kept fresh is a trap: set once at entry it decays (worst case 100% corrupted over the horizon), so it can be worse than nothing. Continuous refresh is what makes 'teleport no matter what' real. The 'keep updating' is the right call.
- Faster refresh helps (every 5 steps: 0.81 worst vs every 20: 0.10 worst against an adaptive attacker who times its tamper to a fixed refresh), at higher cost (cost per item per step scales as 1/interval). Random refresh intervals + re-keying + moving the shadow copy removes the timing advantage (0.88 worst) at the same average cost as fixed 20.
- Best: keep the mover and keys OUTSIDE the threat's reach (0.93 / 0.98 / 0.99), force-move latency ~25-30 ms vs ~1500 ms for whole-process migration, and the destination chain (several cores/boxes/expel channels) carries the rest of the risk.
- Cost at scale is linear in items: a million items at a 20-step average refresh is ~70,000 units/step, so refresh budget must be tiered: tight refresh for the riskiest items, slower for low-risk ones.
- Residual: the encasing/mover control plane is itself a target; a threat that corrupts within one refresh window; state that cannot be checkpointed; destination capacity during a swarm; clock/timing leaks that reveal refresh moments; never 100%.
- Tests passed: 24/24.
