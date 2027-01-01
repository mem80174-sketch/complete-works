CONFIDENTIAL - TRADE SECRET OF the project

# Compute power knob on the PRIVATE nuclear control/AI layer (conceptual)

The words : ""


PRIVATE, conceptual only. Same engine and stand-in numbers. Government-flagged items: flagged for lawyer, not modeled.

Stand-in model. A finite compute budget is shifted on the fly between throughput (speed), learning (observers) and security (counters, containment, filters, endless layers). Boost = borrow idle compute or clock up within a heat budget. Attacker modes: honest attack waves vs waves plus fake alarms meant to force surges.

## Time-averaged results (worst / mid / best). Throughput 1.00 = all compute on work. Harm = missed real attack load (lower is better). Learning 0-1.

| policy | throughput (honest) | harm (honest) | learning level | throughput when attacker forces surges | harm when forced | energy (mid) | starvation share (mid, forced) |
|---|---|---|---|---|---|---|---|
| P0 fixed split (speed-heavy 70/10/20) | 1.00 / 1.00 / 1.00 | 0.241 / 0.117 / 0.042 | 0.32 / 0.32 / 0.32 | 1.00 / 1.00 / 1.00 | 0.241 / 0.117 / 0.042 | 1.00 | 0% |
| P1 fixed split (security-heavy 40/10/50) | 0.57 / 0.57 / 0.57 | 0.195 / 0.090 / 0.029 | 0.32 / 0.32 / 0.32 | 0.57 / 0.57 / 0.57 | 0.195 / 0.090 / 0.029 | 1.00 | 0% |
| P2 dynamic reallocation | 0.78 / 0.81 / 0.84 | 0.182 / 0.077 / 0.027 | 0.53 / 0.54 / 0.55 | 0.73 / 0.78 / 0.83 | 0.181 / 0.077 / 0.027 | 1.00 | 8% |
| P3 dynamic + boost/slow-down | 0.79 / 0.81 / 0.84 | 0.177 / 0.071 / 0.025 | 0.53 / 0.54 / 0.55 | 0.75 / 0.79 / 0.83 | 0.176 / 0.071 / 0.025 | 1.03 | 7% |
| P4 P3 + surge guard (corroborate, credits, cool-down, jitter) | 0.79 / 0.81 / 0.85 | 0.177 / 0.071 / 0.025 | 0.53 / 0.54 / 0.55 | 0.80 / 0.81 / 0.85 | 0.181 / 0.072 / 0.026 | 1.03 | 6% |
| P5 P4 + learned anticipation (pre-surge) | 0.79 / 0.81 / 0.84 | 0.175 / 0.071 / 0.021 | 0.52 / 0.53 / 0.55 | 0.80 / 0.81 / 0.84 | 0.180 / 0.071 / 0.022 | 1.03 | 6% |

## Reading
- Compute is finite, so every shift is a trade. Fixed speed-heavy gives full throughput but misses the most attack load (harm 0.24 worst) and learns least (0.32); fixed security-heavy cuts harm to 0.195 but throughput falls to 0.57. Dynamic reallocation reaches harm 0.18 / 0.077 / 0.027 (about 25% below speed-heavy) with throughput 0.78-0.84, and raises learning to about 0.53-0.55 (+65%): it spends compute where the need is, and learns during quiet periods.
- Boost/slow-down adds a little more (harm -3 to -8% relative) at an energy cost (boost is superlinear in energy and limited by heat), so it is a surge tool, not a free lunch.
- ATTACK ON THE KNOB: an attacker who forces surges with fake alarms can starve throughput of an unguarded dynamic policy (worst 0.79 -> 0.75; more fake alarms means more loss). The surge guard (a second independent signal, surge credits, cool-down, jitter) recovers it (0.80), at a small catch cost. Learned anticipation helps real waves modestly (harm 0.025 -> 0.021 best case).
- Residual: the allocator is itself a target (needs the human override and a protected control path); thermal limits; learning drift when attackers change; slow reallocation latency in the worst case; compute taken by the attacker's fake load is never refunded.
- Tests passed: 18/18. All numbers are stand-ins.

Confirmation : every recent addition (onward) is applied to ALL the AI and, in the private folder only, to the nuclear side (conceptual). See the applicability matrix in the write-up.
