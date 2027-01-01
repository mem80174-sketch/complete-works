# BAIT / DEMO DESIGN KNOB FOR SYLDRUN (step 4b), 2026-11-20 10:25 (America/Los_Angeles)

The words: (Syldrun is the bait that brings people to the owner), ".", "......", .

**Status: the bait concept WAS already in step 4b** (demo tiers D0-D3 in the Syldrun tier catalog, row Y43 'Syldrun as flagship / world's best / demo bait ', and the demo-readiness section of the swarm report, which is embedded in the full write-up). **Newly added in this pass:** an explicit design-knob model (`bait/s4b_bait.py`, 6/6 tests pass) with a hard gate for design rule, plus this section.

**Framing.** Stand-in scores (lure = interest drawn, exposure = how much unfiled or not-yet-published detail could be learned, claim risk = exposure weighted by whether a filing is on record), worst / middle / best. They are judgement-based inputs, not measurements, and not legal advice; whether any public release affects a filing is for counsel.

## Knob and hard gate

- Knobs: demo tier (D0 public challenge / benchmark, D1 public-methods sample detector, D2 hosted black-box scoring, D3 closed-door NDA screening); scope (Syldrun only, or Syldrun plus an AI sample); content source (free public things only, or includes the material); filing state (none, or on record); clean-room review before release (yes / no).
- Hard gate (design rule, enforced in the model and tested): nothing is released before a filing is on record; a public bait may use ONLY free public things. D2 and D3 run the real stack, so they are NOT bait under this rule; D3 (NDA screening) and D2 can only be considered after filing, with counsel. 52 of 64 knob combinations are blocked by the gate.

## Results (lure / exposure / net good)

| Setting | worst | mid | best |
|---|---|---|---|
| D0, syldrun, public-only, filed, cleanroom | 0.21 / 0.022 / 0.16 | 0.35 / 0.011 / 0.31 | 0.45 / 0.003 / 0.42 |
| D1, syldrun, public-only, filed, cleanroom | 0.30 / 0.052 / 0.23 | 0.50 / 0.030 / 0.45 | 0.65 / 0.015 / 0.61 |
| D1, syldrun+ai, public-only, filed, cleanroom | 0.34 / 0.066 / 0.26 | 0.57 / 0.037 / 0.52 | 0.75 / 0.017 / 0.70 |
| D1, syldrun, public-only, filed, no-review | 0.30 / 0.105 / 0.22 | 0.50 / 0.055 / 0.46 | 0.65 / 0.022 / 0.63 |
| D0, syldrun, public-only, unfiled, cleanroom | BLOCKED (blocked: no filing on record) | BLOCKED (blocked: no filing on record) | BLOCKED (blocked: no filing on record) |
| D1, syldrun, includes-the, filed, cleanroom | BLOCKED (blocked: public tier may use only free public things) | BLOCKED (blocked: public tier may use only free public things) | BLOCKED (blocked: public tier may use only free public things) |
| D2, syldrun, includes-the, filed, cleanroom | BLOCKED (blocked: public tier may use only free public things) | BLOCKED (blocked: public tier may use only free public things) | BLOCKED (blocked: public tier may use only free public things) |
| D3, syldrun, includes-the, filed, cleanroom | 0.51 / 0.225 / 0.30 | 0.85 / 0.150 / 0.70 | 1.00 / 0.090 / 0.90 |

Best PUBLIC bait in every case: worst: D1, syldrun+ai, public-only, filed, cleanroom; mid: D1, syldrun+ai, public-only, filed, cleanroom; best: D1, syldrun+ai, public-only, filed, no-review.

## Choice the owner delegated ('Your choice'): just Syldrun

The model gives 'Syldrun + AI sample' slightly more lure (an ASSUMED +15%) but a higher chance that the material slips into a 'public-only' build (assumed 1.6x). The difference is inside the assumptions. Recommended bait: **Syldrun only, D1 public-methods sample plus the D0 swarm challenge, built only from free public things, clean-room reviewed, released only after a filing is on record.** That is the smallest exposure surface and matches (Syldrun first out). D3 NDA screenings can follow after filing for serious parties.

## Demo readiness: what can be shown publicly vs what must be withheld until filing

**Can be shown (free public things only, after a filing is on record):** the problem statement and a synthetic swarm-traffic generator (generic threat classes); a public scoring script and leaderboard; a sample detector built only from public methods (rate limits, near-duplicate hashing, graph clustering, rank calibration); the honest public finding that per-item detection is blind to swarms and that cross-account evidence plus identity separation changes the answer; a free public text corpus (not the repo text).
**Must be withheld until filing (and longer if counsel says so):** the Syldrun architecture and its combination (main / sub / observer / shadow / temp brains, layered filters, temp clouds and temp shadow clouds, parallel worlds and mirror-houses, DMZ keys and the lock stack, mazes, the deep endless core and its layers, auto pre-stage over 3, separate expel channels, multiple cores, refreshed encasing, attracting marks, compute knob, quarantine erase / scramble / falsify, translator / matcher, separate safety compute, observer multi-pass learning); tuned knob values and thresholds; any benchmark numbers produced by the stack; the open-problem couplings (A1, A2, A4, A5).
**What a public bait honestly proves:** that the problem is real and measurable and that the owner framed it. It does NOT prove any real-world catch rate or anything about the combination.

Prior-art caution (from the additions research): Radware US 12,688,284 B2 covers AI-agent traps in general; counsel must compare Syldrun filings with it before filing and before any demo that shows trap behaviour.
