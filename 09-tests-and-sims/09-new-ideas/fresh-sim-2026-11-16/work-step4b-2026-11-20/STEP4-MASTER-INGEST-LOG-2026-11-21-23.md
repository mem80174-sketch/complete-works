# Step-4 master ingest log — 

, America/Los_Angeles. NOT A FILING.

## Words

- logged typo-accurately into WORDS-MASTER.txt, including "or others iirc" ?"
- Backup:
- Inventions backup:

## Folds (not a new unique row)

- HSOLIDWG1 (solid integrated/planar waveguide or free-space-in-solid vs optical-fiber cables) folded into #7 / #8 / #10 / #108 / #148 / #155 / #156.
- HCAMPATH1 (camera/pixel) folded into #111 / #112 / #113 / #126 and also #7 / #10 / #108 / #155, tied to SYLDRUN-CAM-PIXEL-PRINCIPLES--2026-11-21.md.

## Compare (self-tests PASS)

Write-up: STEP4--SOLIDWG-CAMPATH.md /.json
All figures are public order-of-magnitude illustrations, not the measurements.

(a) Solid vs fiber, short-reach coupling and insertion loss. Solid can beat fiber on short dense docks when it avoids chip-to-fiber hops, or when a lower-loss solid (polymer/glass PLC class) over a short length beats the connector stack a jumper would pay (illustration: 1 cm polymer 0.1 dB vs two-connector jumper 0.6 dB). A mid silicon-strip centimeter can still lose to that same jumper (2 dB vs 0.6 dB) because dB/cm adds up. If the fiber path must leave a PIC and re-enter, staying in the 1 cm Si solid can win (2 dB vs a 4.6 dB chip-to-fiber stack in this illustration). Fiber still wins for long runs (10 m silica ~0.6 dB vs mid polymer 100 dB and mid Si 2000 dB). Keep tiers: silica fiber mature for long reach; polymer/glass PLC mid board-scale; Si/SiN PIC denser and fab-heavier for short reach.

(b) Camera/pixel along the path is a sensing and read-out option, not new bits or watts. A monitor tap taxes the main path (illustration: 5% tap). Parallel pixel read can help many moderate-rate channels or a monitor, including free-space detection without a fiber connector, and can feed Syldrun; public camera rates are typically much slower than dedicated telecom photodiodes, so it is usually not a faster replacement for a max-rate single link.

Neither comparison moves or closes leftover path cap 1.167. needs_measurement. No invented ev. No over-unity.

## Checker

- check_master_ingest: PASS — rows 156/156 mapped; the knobs 128 (HSOLIDWG1, HCAMPATH1 added, folded, not a new unique row); word tags 446; unmapped 0
- ev mid-edge 1.609 / 1.609; each new knob alone leaves mid-edge unchanged
- soft-check: 4x adjust_keep (CARD2, CARD1, SYL-S1, SYL-S2)
- Claim md5s unchanged: v9 66a68b41822707b683d1d50b45e4b952; v10 1db53e092f737cdc07fc9c4b201daad5; v11 bf97ece11552815f8a1fc79c07d5f85e
- Perms 600/700
- Headlines unchanged: path cap 1.167 still OPEN; store-feed 1.198 / 1.258 still open; energy door 1.875 vs 2.8 still open
- Nothing filed, paid, or sent. No prior-art or drawings work.

