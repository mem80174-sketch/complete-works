SINGLE
| Code | Longest word (slots) at 300 / 2,000 / 20,000 | Average word, common instructions short (slots) | Covers 300 (worst/mid/best) | Covers 2,000 | Covers 20,000 | Average time at 20,000, ns (worst / mid / best) |
|---|---|---|---|---|---|---|
| primes | 11 / 15 / 18 | 5.9 / 7.6 / 9.5 | yes/yes/yes | yes/yes/yes | yes/yes/yes | 0.951 / 0.475 / 0.19 |
| odds/evens | 9 / 11 / 15 | 9.0 / 11.0 / 15.0 | yes/yes/yes | yes/yes/yes | yes/yes/yes | 1.5 / 0.75 / 0.3 |
| 1s/0s | 9 / 11 / 15 | 9.0 / 11.0 / 15.0 | yes/yes/yes | yes/yes/yes | yes/yes/yes | 1.5 / 0.75 / 0.3 |
| alphabet | 10 / 15 / 20 | 10.0 / 15.0 / 20.0 | yes/yes/yes | yes/yes/yes | yes/yes/yes | 2 / 1 / 0.4 |
| tally lines | 360 / 2400* / 4096* | 57.8 / 293.9 / 470.5 | no/yes/yes | no/no/yes | no/no/no | does not cover alone |
| Roman numerals | 12 / 20 / 36 | 5.9 / 8.1 / 12.3 | yes/yes/yes | yes/yes/yes | yes/yes/yes | 1.229 / 0.615 / 0.246 |
| dots | 301 / 2001* / 4096* | 48.8 / 245.5 / 461.4 | no/yes/yes | no/no/yes | no/no/no | does not cover alone |
| Braille | 12 / 12 / 18 | 12.0 / 12.0 / 18.0 | yes/yes/yes | yes/yes/yes | yes/yes/yes | 1.8 / 0.9 / 0.36 |

*Word length shown is the one needed in the first case where the code can cover; a star means the middle case cannot cover, so the figure is for the best (longer-word) case.

EXACT
| Test (exact arithmetic with no rounding, versus vendor-style float32) | Worst / middle / best |
|---|---|
| Integer or fixed-point sum, order changed (forward, reversed, running total): same answer | 100% / 100% / 100% |
| Integer multiply-add, fused versus unfused: same answer | 100% / 100% / 100% |
| Exact sum (rounded once) versus the vendor-style sequential float32 sum: exact match | 5.275% / 5.4% / 7.475% (largest gap 33,690 / 91,068 / 22 units in the last place) |
| Exact sum versus a pairwise float32 sum: exact match | 28.7% / 27.95% / 70.95% |
| Exact multiply-add (rounded once) versus the vendor-style unfused float32 multiply-add: exact match | 83.95% / 78.2% / 78.525% |
| Fixed-point sum at scale 2^24 versus the exact sum: exact match (the input conversion itself rounds) | 99.825% / 58.3% / 100% |
| Fixed-point sum at scale 2^32 versus the exact sum: exact match | 99.975% / 99.9% / 100% |
| Largest running total at scale 2^32 (needs a 64-bit accumulator; 32-bit holds about 2.1 billion) | 195,271,773,922,517 / 293,977,482,537 / 6,727,444,736,512 |
| Share of sums that overflow a 32-bit integer at scale 2^16 | 0.475% / 0% / 0% |
| Integer divide: floor versus truncate agree (so a rounding choice returns) | 49.48% / 49.915% / 50.4% |


RANK
**Need 300.** Combinations per case: 28,320. Cover the need in all three cases: 28,288. Also reach 90% / 99% / 99.9% success (worst / middle / best): 13,824.

| Ranked by | Codes | Layout | Routing | Modifiers | Success % (worst / mid / best) | Light margin dB | Latency ns |
|---|---|---|---|---|---|---|---|
| 1. success first: the prior best, no code | none (the prior best alone) | none | veins8-steer | HoldGate+TwinPath | 99.09 / 99.96 / 100.00 | -5.2 / +2.6 / +9.7 | 1.22 / 0.066 / 0.00333 |
| fastest that still reaches 90 / 99 / 99.9% | P | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.24 / 0.0649 / 0.0131 |
| primes alone, best routing | P | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.24 / 0.0649 / 0.0131 |
| odds/evens alone, best routing | O | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.365 / 0.099 / 0.02 |
| 1s/0s alone, best routing | B | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.365 / 0.099 / 0.02 |
| alphabet alone, best routing | A | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.406 / 0.11 / 0.0222 |
| tally lines alone, best routing | T | ser | veins2-steer | HoldGate+TwinPath | 95.71 / 99.00 / 99.90 | -2.8 / +4.5 / +10.5 | 2.17 / 0.635 / 0.128 |
| Roman numerals alone, best routing | R | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.24 / 0.065 / 0.0131 |
| dots alone, best routing | D | ser | veins2-steer | HoldGate+TwinPath | 95.71 / 99.00 / 99.90 | -2.8 / +4.5 / +10.5 | 2.14 / 0.536 / 0.108 |
| Braille alone, best routing | K | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.487 / 0.132 / 0.0266 |

**Need 2,000.** Combinations per case: 28,320. Cover the need in all three cases: 28,288. Also reach 90% / 99% / 99.9% success (worst / middle / best): 13,696.

| Ranked by | Codes | Layout | Routing | Modifiers | Success % (worst / mid / best) | Light margin dB | Latency ns |
|---|---|---|---|---|---|---|---|
| 1. success first: the prior best, no code | none (the prior best alone) | none | veins8-steer | HoldGate+TwinPath | 98.62 / 99.95 / 100.00 | -6.4 / +2.0 / +9.5 | 1.62 / 0.088 / 0.00444 |
| fastest that still reaches 90 / 99 / 99.9% | P | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.307 / 0.0831 / 0.0168 |
| primes alone, best routing | P | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.307 / 0.0831 / 0.0168 |
| odds/evens alone, best routing | O | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.447 / 0.121 / 0.0244 |
| 1s/0s alone, best routing | B | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.447 / 0.121 / 0.0244 |
| alphabet alone, best routing | A | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.609 / 0.165 / 0.0333 |
| tally lines alone, best routing | T | ser | veins4-steer | HoldGate+TwinPath | 95.32 / 98.99 / 99.90 | -4.0 / +3.9 / +10.5 | 2.58 / 1.56 / 0.652 |
| Roman numerals alone, best routing | R | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.33 / 0.0895 / 0.0181 |
| dots alone, best routing | D | ser | veins8-steer | HoldGate+TwinPath | 95.71 / 98.99 / 99.90 | -2.8 / +3.9 / +10.5 | 2.14 / 1.53 / 0.545 |
| Braille alone, best routing | K | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.487 / 0.132 / 0.0266 |

**Need 20,000.** Combinations per case: 28,320. Cover the need in all three cases: 28,064. Also reach 90% / 99% / 99.9% success (worst / middle / best): 13,536.

| Ranked by | Codes | Layout | Routing | Modifiers | Success % (worst / mid / best) | Light margin dB | Latency ns |
|---|---|---|---|---|---|---|---|
| 1. success first: the prior best, no code | none (the prior best alone) | none | veins8-steer | HoldGate+TwinPath | 97.45 / 99.94 / 100.00 | -7.6 / +1.4 / +9.2 | 2.03 / 0.11 / 0.00555 |
| fastest that still reaches 90 / 99 / 99.9% | P | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.386 / 0.105 / 0.0211 |
| primes alone, best routing | P | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.386 / 0.105 / 0.0211 |
| odds/evens alone, best routing | O | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.609 / 0.165 / 0.0333 |
| 1s/0s alone, best routing | B | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.609 / 0.165 / 0.0333 |
| alphabet alone, best routing | A | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.812 / 0.22 / 0.0444 |
| tally lines alone, best routing | T | ser | veins8-steer | HoldGate+TwinPath | 93.68 / 98.98 / 99.90 | -5.2 / +3.2 / +10.2 | 2.98 / 1.59 / 1.05 |
| Roman numerals alone, best routing | R | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.499 / 0.135 / 0.0273 |
| dots alone, best routing | D | ser | veins8-steer | HoldGate+TwinPath | 93.68 / 98.98 / 99.90 | -5.2 / +3.2 / +10.2 | 2.95 / 1.55 / 1.03 |
| Braille alone, best routing | K | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.731 / 0.198 / 0.04 |
