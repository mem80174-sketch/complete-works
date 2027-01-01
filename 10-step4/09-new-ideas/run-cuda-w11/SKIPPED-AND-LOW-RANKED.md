# SKIPPED-AND-LOW-RANKED . Kept as tiered options; nothing dropped.

- W11 pairs: 210 ordered, 210 scored, skipped 0. The 8 first skipped (k<128 with S≠16) were cycled back in and tested.
- Low-ranked W11 pairs (worst-case accuracy < 38.8, out of the public range, or slower than TriAttention): 114.

| Pair (A then B) | memory vs Tri | speed vs Tri | acc mid | acc worst |
|---|---|---|---|---|
| pack3 → divertC2C | 5.52 | 1.22 | 34.9 | 24.5 |
| pack3 → divertPCIe | 5.52 | 0.83 | 34.9 | 24.5 |
| pack3catch → divertC2C | 4.96 | 1.21 | 37.8 | 24.5 |
| pack3catch → divertPCIe | 4.96 | 0.83 | 37.8 | 24.5 |
| divertC2C → pack3 | 5.52 | 1.22 | 34.9 | 24.5 |
| divertC2C → pack3catch | 4.96 | 1.21 | 37.8 | 24.5 |
| divertPCIe → pack3 | 5.52 | 0.83 | 34.9 | 24.5 |
| divertPCIe → pack3catch | 4.96 | 0.83 | 37.8 | 24.5 |
| pack8 → pack3 | 4.00 | 1.35 | 34.9 | 28.5 |
| pack8 → pack3catch | 3.57 | 1.33 | 37.8 | 28.5 |
| pack6catch → pack3 | 3.57 | 1.33 | 37.8 | 28.5 |
| pack6catch → pack3catch | 3.57 | 1.33 | 37.8 | 28.5 |
| pack4 → pack3 | 4.00 | 1.35 | 34.9 | 28.5 |
| pack4 → pack3catch | 3.57 | 1.33 | 37.8 | 28.5 |
| pack4catch → pack3 | 3.57 | 1.33 | 37.8 | 28.5 |
| pack4catch → pack3catch | 3.57 | 1.33 | 37.8 | 28.5 |
| pack3 → pack3catch | 3.57 | 1.33 | 37.8 | 28.5 |
| pack3 → hole | 3.88 | 1.35 | 34.9 | 28.5 |
| pack3 → k16 | 4.15 | 1.34 | 34.9 | 28.5 |
| pack3 → k32 | 4.12 | 1.35 | 34.9 | 28.5 |
| pack3 → S8 | 4.00 | 1.35 | 34.9 | 28.5 |
| pack3 → S32 | 4.00 | 1.35 | 34.9 | 28.5 |
| pack3 → hw | 4.00 | 1.35 | 34.9 | 28.5 |
| pack3 → nostunnel | 4.00 | 1.29 | 34.9 | 28.5 |
| pack3catch → pack3 | 3.57 | 1.33 | 37.8 | 28.5 |
| pack3catch → hole | 3.47 | 1.33 | 37.8 | 28.5 |
| pack3catch → k16 | 3.70 | 1.32 | 37.8 | 28.5 |
| pack3catch → k32 | 3.68 | 1.33 | 37.8 | 28.5 |
| pack3catch → S8 | 3.57 | 1.33 | 37.8 | 28.5 |
| pack3catch → S32 | 3.57 | 1.33 | 37.8 | 28.5 |
| pack3catch → hw | 3.57 | 1.33 | 37.8 | 28.5 |
| pack3catch → nostunnel | 3.57 | 1.27 | 37.8 | 28.5 |
| hole → pack3 | 3.88 | 1.35 | 34.9 | 28.5 |
| hole → pack3catch | 3.47 | 1.33 | 37.8 | 28.5 |
| k16 → pack3 | 4.15 | 1.34 | 34.9 | 28.5 |
| k16 → pack3catch | 3.70 | 1.32 | 37.8 | 28.5 |
| k32 → pack3 | 4.12 | 1.35 | 34.9 | 28.5 |
| k32 → pack3catch | 3.68 | 1.33 | 37.8 | 28.5 |
| S8 → pack3 | 4.00 | 1.35 | 34.9 | 28.5 |
| S8 → pack3catch | 3.57 | 1.33 | 37.8 | 28.5 |
| S32 → pack3 | 4.00 | 1.35 | 34.9 | 28.5 |
| S32 → pack3catch | 3.57 | 1.33 | 37.8 | 28.5 |
| hw → pack3 | 4.00 | 1.35 | 34.9 | 28.5 |
| hw → pack3catch | 3.57 | 1.33 | 37.8 | 28.5 |
| nostunnel → pack3 | 4.00 | 1.29 | 34.9 | 28.5 |
| nostunnel → pack3catch | 3.57 | 1.27 | 37.8 | 28.5 |
| pack4 → divertC2C | 4.47 | 1.20 | 39.8 | 35.4 |
| pack4 → divertPCIe | 4.47 | 0.82 | 39.8 | 35.4 |
| pack4catch → divertC2C | 4.10 | 1.19 | 39.8 | 35.4 |
| pack4catch → divertPCIe | 4.10 | 0.82 | 39.8 | 35.4 |
| divertC2C → pack4 | 4.47 | 1.20 | 39.8 | 35.4 |
| divertC2C → pack4catch | 4.10 | 1.19 | 39.8 | 35.4 |
| divertPCIe → pack4 | 4.47 | 0.82 | 39.8 | 35.4 |
| divertPCIe → pack4catch | 4.10 | 0.82 | 39.8 | 35.4 |
| pack6catch → divertC2C | 3.04 | 1.15 | 40.1 | 35.8 |
| pack6catch → divertPCIe | 3.04 | 0.80 | 40.1 | 35.8 |
| divertC2C → pack6catch | 3.04 | 1.15 | 40.1 | 35.8 |
| divertPCIe → pack6catch | 3.04 | 0.80 | 40.1 | 35.8 |
| pack8 → divertC2C | 2.54 | 1.12 | 40.3 | 36.2 |
| pack8 → divertPCIe | 2.54 | 0.78 | 40.3 | 36.2 |
| divertC2C → pack8 | 2.54 | 1.12 | 40.3 | 36.2 |
| divertPCIe → pack8 | 2.54 | 0.78 | 40.3 | 36.2 |
| hole → divertC2C | 1.44 | 1.01 | 40.5 | 36.6 |
| hole → divertPCIe | 1.44 | 0.72 | 40.5 | 36.6 |
| k16 → divertC2C | 1.52 | 1.00 | 40.5 | 36.6 |
| k16 → divertPCIe | 1.52 | 0.72 | 40.5 | 36.6 |
| k32 → divertC2C | 1.51 | 1.00 | 40.5 | 36.6 |
| k32 → divertPCIe | 1.51 | 0.72 | 40.5 | 36.6 |
| S8 → divertC2C | 1.45 | 1.01 | 40.5 | 36.6 |
| S8 → divertPCIe | 1.45 | 0.72 | 40.5 | 36.6 |
| S32 → divertC2C | 1.45 | 1.01 | 40.5 | 36.6 |
| S32 → divertPCIe | 1.45 | 0.72 | 40.5 | 36.6 |
| divertC2C → hole | 1.44 | 1.01 | 40.5 | 36.6 |
| divertC2C → k16 | 1.52 | 1.00 | 40.5 | 36.6 |
| divertC2C → k32 | 1.51 | 1.00 | 40.5 | 36.6 |
| divertC2C → S8 | 1.45 | 1.01 | 40.5 | 36.6 |
| divertC2C → S32 | 1.45 | 1.01 | 40.5 | 36.6 |
| divertC2C → divertPCIe | 1.45 | 0.72 | 40.5 | 36.6 |
| divertC2C → hw | 1.45 | 1.01 | 40.5 | 36.6 |
| divertC2C → nostunnel | 1.45 | 0.90 | 40.5 | 36.6 |
| divertPCIe → hole | 1.44 | 0.72 | 40.5 | 36.6 |
| divertPCIe → k16 | 1.52 | 0.72 | 40.5 | 36.6 |
| divertPCIe → k32 | 1.51 | 0.72 | 40.5 | 36.6 |
| divertPCIe → S8 | 1.45 | 0.72 | 40.5 | 36.6 |
| divertPCIe → S32 | 1.45 | 0.72 | 40.5 | 36.6 |
| divertPCIe → divertC2C | 1.45 | 1.01 | 40.5 | 36.6 |
| divertPCIe → hw | 1.45 | 0.73 | 40.5 | 36.6 |
| divertPCIe → nostunnel | 1.45 | 0.67 | 40.5 | 36.6 |
| hw → divertC2C | 1.45 | 1.01 | 40.5 | 36.6 |
| hw → divertPCIe | 1.45 | 0.73 | 40.5 | 36.6 |
| nostunnel → divertC2C | 1.45 | 0.90 | 40.5 | 36.6 |
| nostunnel → divertPCIe | 1.45 | 0.67 | 40.5 | 36.6 |
| hole → nostunnel | 0.99 | 0.89 | 40.8 | 40.8 |
| k16 → k32 | 1.03 | 0.99 | 40.8 | 40.8 |
| k16 → S8 | 1.04 | 0.99 | 40.8 | 40.8 |
| k16 → S32 | 1.03 | 0.99 | 40.8 | 40.8 |
| k16 → nostunnel | 1.04 | 0.87 | 40.8 | 40.8 |
| k32 → k16 | 1.04 | 0.99 | 40.8 | 40.8 |
| k32 → S8 | 1.03 | 0.99 | 40.8 | 40.8 |
| k32 → S32 | 1.03 | 0.99 | 40.8 | 40.8 |
| k32 → nostunnel | 1.03 | 0.88 | 40.8 | 40.8 |
| S8 → k16 | 1.04 | 0.99 | 40.8 | 40.8 |
| S8 → k32 | 1.03 | 0.99 | 40.8 | 40.8 |
| S8 → nostunnel | 1.00 | 0.89 | 40.8 | 40.8 |
| S32 → k16 | 1.03 | 0.99 | 40.8 | 40.8 |
| S32 → k32 | 1.03 | 0.99 | 40.8 | 40.8 |
| S32 → nostunnel | 1.00 | 0.89 | 40.8 | 40.8 |
| hw → nostunnel | 1.00 | 0.89 | 40.8 | 40.8 |
| nostunnel → hole | 0.99 | 0.89 | 40.8 | 40.8 |
| nostunnel → k16 | 1.04 | 0.87 | 40.8 | 40.8 |
| nostunnel → k32 | 1.03 | 0.88 | 40.8 | 40.8 |
| nostunnel → S8 | 1.00 | 0.89 | 40.8 | 40.8 |
| nostunnel → S32 | 1.00 | 0.89 | 40.8 | 40.8 |
| nostunnel → hw | 1.00 | 0.89 | 40.8 | 40.8 |

## W11 single candidates that rank low

- BASE full attention (no compression): mem 1.0×, 223 tok/s mid, acc worst 40.8
- PUBLIC evict-in-place on paged (R-KV/H2O style): mem 1.5×, 566 tok/s mid, acc worst 40.8
- PUBLIC TriAttention hole-filling: mem 10.6×, 565 tok/s mid, acc worst 40.8
- PUBLIC 3-bit KV, no catch-net: mem 42.8×, 760 tok/s mid, acc worst 28.5
- the packing 3-bit + catch-net: mem 38.2×, 749 tok/s mid, acc worst 28.5
- the #117 divert(4-bit tier) + recall 1024, PCIe: mem 15.6×, 496 tok/s mid, acc worst 34.7
- the #117 divert(4-bit tier) + recall 1024, C2C: mem 15.6×, 598 tok/s mid, acc worst 34.7
- the #117 divert(4-bit tier) + recall 2048, PCIe: mem 15.5×, 408 tok/s mid, acc worst 36.6
- the #117 divert(4-bit tier) + recall 2048, C2C: mem 15.5×, 566 tok/s mid, acc worst 36.6
- the #117 divert(4-bit tier) + recall 4096, PCIe: mem 15.2×, 301 tok/s mid, acc worst 40.3
- the #117 divert(4-bit tier) + recall 4096, C2C: mem 15.2×, 513 tok/s mid, acc worst 40.3
- the #117 divert + recall 1024 C2C at B3072 (already-matched budget): mem 10.6×, 536 tok/s mid, acc worst 40.7
- the cul-de-sac variable blocks S=4, NO compaction: mem 3.8×, 566 tok/s mid, acc worst 40.8
- the cul-de-sac variable blocks S=8, NO compaction: mem 2.3×, 566 tok/s mid, acc worst 40.8
- the cul-de-sac variable blocks S=32, NO compaction: mem 1.2×, 566 tok/s mid, acc worst 40.8
- the super-path continuous compaction k=64 (order): mem 10.9×, 563 tok/s mid, acc worst 40.8
- the super-path continuous compaction k=32 (order): mem 11.0×, 560 tok/s mid, acc worst 40.8
- the super-path continuous compaction k=16 (order): mem 11.1×, 555 tok/s mid, acc worst 40.8
- the stack without tunnel (penalty case): mem 10.7×, 499 tok/s mid, acc worst 40.8
- the BEST+divert: 4-bit+catch, B2048+recall2048 C2C, hole k=16, HW, tunnel: mem 45.1×, 671 tok/s mid, acc worst 35.4
- the BEST no-loss+divert: 8-bit, B2048+recall2048 C2C, hole k=16, HW: mem 27.6×, 579 tok/s mid, acc worst 36.3

## Cube-room configurations, bottom of 1,440 (combined score)

- capsule, hollow 0.0, opaque absorbing (black), corners only (corner-cube retro), channel 0.02: score 0.391, capture mid 0.024
- capsule, hollow 0.0, opaque absorbing (black), none (material only), channel 0.02: score 0.391, capture mid 0.024
- capsule, hollow 0.0, clear (glass/SiN, no coating), corners only (corner-cube retro), channel 0.02: score 0.391, capture mid 0.024
- capsule, hollow 0.0, clear (glass/SiN, no coating), none (material only), channel 0.02: score 0.383, capture mid 0.012
- capsule, hollow 0.0, clear (glass/SiN, no coating), none (material only), channel 0.0: score 0.383, capture mid 0.012

## Light-trap bottom 10 (capture mid)

- hex_capsule, hollow 0.15, clear (glass/SiN, no coating), none (material only), channel 0.02: capture 0.009
- cube, hollow 0.1, clear (glass/SiN, no coating), none (material only), channel 0.02: capture 0.009
- hex_capsule, hollow 0.15, clear (glass/SiN, no coating), none (material only), channel 0.0: capture 0.008
- cube, hollow 0.1, clear (glass/SiN, no coating), none (material only), channel 0.0: capture 0.008
- hex, hollow 0.15, clear (glass/SiN, no coating), none (material only), channel 0.02: capture 0.008
- honeycomb, hollow 0.15, clear (glass/SiN, no coating), none (material only), channel 0.02: capture 0.008
- hex, hollow 0.15, clear (glass/SiN, no coating), none (material only), channel 0.0: capture 0.008
- honeycomb, hollow 0.15, clear (glass/SiN, no coating), none (material only), channel 0.0: capture 0.008
- cube, hollow 0.15, clear (glass/SiN, no coating), none (material only), channel 0.02: capture 0.008
- cube, hollow 0.15, clear (glass/SiN, no coating), none (material only), channel 0.0: capture 0.008
