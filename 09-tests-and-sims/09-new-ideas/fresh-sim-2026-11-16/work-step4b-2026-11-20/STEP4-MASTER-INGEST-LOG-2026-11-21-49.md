# Step-4 master ingest log — 

, America/Los_Angeles. NOT A FILING.

## Words

- logged typo-accurately into WORDS-MASTER.txt, including the thinking-face emoji, "catch a and shoot them back out", and "Uber efficiency".
- was not in this dispatch and is not marked never-issued.
- Backup:
- Inventions backup:

## Folds (not a new unique row)

- HWALLFD1 wall-feed folded into #12 / #85 / #152 / #153. Racks, or rackless self-contained parts, connected to factory or container walls so the outside source can feed in more, or directly to all or the relevant pieces. Power-DELIVERY / topology only — can cut delivery loss and bottlenecks and let more already-supplied watts reach the pieces; does NOT manufacture watts. Row #39 is the DMZ / mesh-keys row, not a rack-power row, so wall-feed was not folded there.
- HHEXTILE1 hex-tile cooling channels folded into #72 / #104 / #152 / #153 / #154. Pieces as hex tiles with fluid/gel/mat/other-state channels between them, tying, HIMMERS1, #104, and #72. Packing vs pressure-drop is needs_measurement. Pumping costs energy.
- Store-room options, all kept, with tiers and hard/easy supply notes and no worth-it gate:
  - (a) A new semiconductor way better than silicon: patentable-CANDIDATE only (prior-art + real fab), NOT a claimed invented material. Folded into #32 / #122 / #126 / #147.
  - (b) HCATCH1 catch-and-shoot-back: buffer/repeater, always under 100%, adds its own loss. Folded into #85 / #86 / #126 / #147.
  - (c) HSTOADJ1 move or combine the store with the pathways. Folded into #86 / #108 / #114 / #147 / #149.

## Option (c) sim (self-tests PASS)

Write-up: STEP4--WALLFEED-HEXTILE-STOREADJ.md /.json

Public model: eta = (1 - loss0 * L1/L0) * (1 - iface_loss)**n. Length-proportional feed loss falls with L; combining can drop a hop. Always under 100%. The store still only buffers energy or tokens already supplied.

- Mid illustration (scenario, not a the measurement): a remote feed with 20% ohmic loss and two 2% interfaces (eta0=0.76832) can rise to eta1=0.882 if the run is halved and one hop is dropped.
- Unchanged length and hops: no gain. Already-short feeds get little ohmic help; dropping a hop can still help a little.

This POINTS A DIRECTION only. It does NOT move or close leftover store-feed 1.198 / generous 1.258. Path cap 1.167 and energy door 1.875 vs 2.8 also stay open. needs_measurement (the feed length, current or optical power, cross-section, hop count, and a re-measure of the unique-worst leftover store-feed). No invented ev. No over-unity.

## Checker

- check_master_ingest: PASS — rows 156/156 mapped; the knobs 124 (HWALLFD1, HHEXTILE1, HCATCH1, HSTOADJ1 added, folded, not a new unique row); word tags 444; unmapped 0
- ev mid-edge 1.609 / 1.609 (generic mid geometry, not the unique-worst leftover); each new knob alone leaves mid-edge unchanged
- soft-check: 4x adjust_keep (CARD2, CARD1, SYL-S1, SYL-S2)
- Claim md5s unchanged: v9 66a68b41822707b683d1d50b45e4b952; v10 1db53e092f737cdc07fc9c4b201daad5; v11 bf97ece11552815f8a1fc79c07d5f85e
- Perms 600/700
- Headlines unchanged: store-feed 1.198 / 1.258 still OPEN; path cap 1.167 still OPEN; energy door 1.875 vs 2.8 still open
- Nothing filed, paid, or sent. No prior-art or drawings work.

