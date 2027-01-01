# Honesty — (store-feed levers applied to CARD1 as well as CARD2)

As of | America/Los_Angeles. Illustration only. Not official ev. No headline moved. CARD1 and CARD2 stay open (softcheck: both adjust_keep). Control and scheduling cannot invent capacity or exceed u = 1. 100% the project. review is not a co-inventor. Nothing filed, paid, or sent.

 was logged typo-accurately at: "Use this one card1 also". It is an apply-to-CARD1 request, not a new unique invention row. At log time, was not present in WORDS-MASTER.txt; no verbatim is invented here. The eight levers named in the same-run apply instruction were simulated on both leftover doors.

Leftovers unchanged: path cap 1.167; store-feed 1.198 / generous 1.258; CARD1 mid 4.888 vs 5.000; CARD1 best 18.476 vs 21.238; energy door 1.875 vs 2.8. CARD2 still carries the pre-existing path-capped adopted result 1.167 (not introduced or moved this run).

Setup: each door normalized to C=1. Path persistent λ=1.15. Store-feed persistent λ=1.20. Horizon 200 slots. Bursty trace alternates 5 high / 5 low. u = useful_per_slot / modeled cap, capped at 1.

## CARD1 — The Path

- Baseline persistent: useful/slot 1.0000, u=1.0000, end-queue 30.0. Baseline bursty: useful/slot 1.0000, u=1.0000, end-queue 24.25.
- Parallel servers/ports, if two real ports exist (8% split tax, C_eff=1.84): useful/slot 1.1500 (all demand). u vs the new combined cap=0.6250. This would exceed the old single-door C; it is not a measured ev() close of 1.167.
- Pipeline / stagger, 4 stages: persistent useful/slot 0.9900 (hurts slightly, fill tax). Bursty 0.9900 (does not help). Higher-order stall tax 0.9309. A pipeline does not raise the bottleneck stage rate.
- Insertion-loss baseline 15%: 0.8500. Thicker (8% loss): 0.9200. Shorter (half length): 0.9250, latency ratio 0.50. Thicker and shorter: 0.9600. Cuts loss and (for shorter) latency; does not invent a new door.
- Direct conveyor bypass with a real spare (0.40 C, 5% tax): useful/slot 1.1500. No spare: 1.0000. Helps overflow only if the spare is real.
- Side-extender as real added C=0.25: useful/slot 1.1500, u vs new C=0.9200. Buffer-only persistent: no help (served 200 either way; u stays 1). Buffer-only bursty: 0.9025 → 1.0000 (helps by carrying the high slots into the low slots, still u≤1).
- Tags off (8% mis-delivery): 0.9200. Tags on (2% mis, 5% overhead): 0.9310 (helps). Heavy tags (12% overhead): 0.8624 (hurts). Tags help only when the error saving beats the overhead.
- Prefetch on overload bursty (mean > C): useful stays 1.0000 with or without prefetch, because the backlog eats low-slot slack. Underload bursty (mean 0.80 < C): useful already equals offered (0.8000) with a queue, so prefetch does not raise delivered useful; misses still waste service (hit 80% waste 11.7 over 200 slots; hit 20% waste 23.7). Prefetch is a latency or drop-avoidance tool here, not a new door.
- Four balanced banks at C/4: useful 1.0000, same as one window. Imbalanced 55/25/15/5: 0.7300. Plus 10% conflict tax: 0.6800. Banking does not invent C; imbalance and conflicts can hurt.

## CARD2 — store-feed door

Same qualitative pattern, with λ=1.20:
- Baseline persistent useful/slot 1.0000, end-queue 40.0.
- Two real ports: useful/slot 1.2000, u vs new cap=0.6522. Not an ev() close of 1.198 / 1.258.
- Pipeline persistent 0.9900; stall 0.9309.
- Loss baseline 0.8500; thicker 0.9200; shorter 0.9250; both 0.9600.
- Bypass with spare: useful/slot 1.1999; no spare 1.0000.
- Side-extender real added C: 1.2000. Buffer-only persistent: no help. Buffer-only bursty: 0.9200 → 1.0000.
- Tags: 0.9200 → 0.9310; heavy tags 0.8624 (hurts).
- Prefetch: same as the path. Overload, no slack, useful stays 1.0000. Underload, useful already 0.8000; misses waste service.
- Balanced banks 1.0000; imbalanced 0.7400; plus conflict 0.6900.

## Coupled store-feed into path (series, λ=1.20, each door C=1)

Useful is what exits the path, and is limited by the tighter door.
- Baseline: useful/slot 1.0000, both doors at u=1.
- Widen feed only: still 1.0000 (path stays the cap). The extra feed just queues on the path.
- Widen path only: still 1.0000 (feed stays the cap).
- Widen both: useful/slot 1.2000 (all demand). Each door u vs its new cap=0.6522. Not an official ev() close.
- Path bypass spare only: still 1.0000, because the feed door still admits only 1.00.
- Path insertion-loss 15% baseline: 0.8500. Thicker+shorter path (4% loss): 0.9600 (helps versus the lossy baseline).

Honest read: the same levers can help the path and the store-feed door, and in the same ways. Real added channels, a real spare bypass, or a real loss cut can raise useful toward demand, with u≤1 on the new cap. Pipelining, buffer-only extenders, and prefetch do not invent C; they can even hurt, or only help a burst or a latency case. In series, widening only one door does nothing for exit useful if the other door is just as tight. Official leftovers are not moved.
