# — wall-feed, hex-tile channels, and store-next-to-path options

PRIVATE. NOT A FILING. 100% the project. review is not a co-inventor.
No invented ev. No over-unity. Headlines unchanged.

Self-tests: **PASS** (9 passed, 0 failed).

## (i) Wall-feed power delivery (HWALLFD1)

Mounting racks, or rackless self-contained parts, to the factory or container walls so the outside source feeds in more, or directly to all or the relevant pieces, is a power-DELIVERY / topology improvement. Shorter or parallel wall feeds can cut delivery I2R and bottlenecks and can let more of the already-supplied watts reach the pieces. It does NOT manufacture watts. The supply still comes from the outside source, after losses. Always under 100%. Hardware and any conversion still cost energy. Does not close 1.875 vs 2.8 or store-feed 1.198 / 1.258 without a measured close.

Row #39 is the DMZ / mesh-keys row, not a rack-power row. Wall-feed was folded into the actual rack / container / power-delivery rows #12, #85, #152, and #153, not into #39.

Needs measurement: the wall-feed versus aisle/rack-end feed: length, current, cross-section, number of hops, and delivered watts at the pieces. How much of the outside source actually arrives after the new topology, including conversion and protection losses.

## (ii) Hexagon-tile layout with cooling channels (HHEXTILE1)

Arranging pieces as hexagon tiles, with cooling fluid, gel, mat, or other-state channels running between them like a honeycomb, is a packing-plus-cooling layout. Hex packing can raise neighbor count and channel regularity versus a square grid; channels can wet more of the inter-piece surface (ties  geometry, HIMMERS1, and system-wide cooling #104, and the existing #72 honeycomb rack idea). Public: honeycomb packing and inter-cell cooling channels already exist. The patentable-candidate angle is the combo with the reuse / recapture / Syldrun and compatible media. Always under 100%. Pumping and pressure drop cost energy. Packing versus dP is needs_measurement. Does not manufacture watts and does not close 1.875 vs 2.8, 1.167, or store-feed 1.198 / 1.258.

Needs measurement: Packing fraction, inter-tile channel K/W or heat rejected, flow, and pressure drop versus a square or other layout, with gel/mat/fluid/gas options. Compatibility of the channel media with the tiles, and pumping power.

## (iii) Store-room options (keep all three)

- (a) New semi better than silicon: A new semiconductor way better than silicon is a patentable-CANDIDATE direction only. It needs a prior-art check and real fab synthesis plus characterization. It is NOT a claimed invented material from this wrap or from simulation. Keep tiers and hard/easy supply notes. Even a better-than-silicon store material would still be under 100% and would not by itself close 1.198 / 1.258 without a measured leftover result.
- (b) Catch-and-shoot-back (HCATCH1): A piece at the store that catches and shoots back out is a buffer or repeater. It only passes through energy or tokens already supplied, always under 100%, and adds its own insertion loss, delay, and energy cost. Useful for retiming or reach; it does not manufacture watts or bits and does not close store-feed 1.198 / 1.258 by itself.
- (c) Move or combine store with the pathways (HSTOADJ1): Moving the store right up next to, or combining it with, the pathways shortens (or removes) the store-feed run. On paper, length-proportional feed loss falls with L, and dropping a hop removes a fixed interface loss; latency's length term also falls. That is a direction toward better store-feed delivery, not a measured close of the adopted leftover 1.198 / generous 1.258.

All three stay on the table as options, with tiers and hard/easy supply notes. No worth-it gate .

## Option (c) sim — store next to or combined with the pathways

On paper, moving or merging the store adjacent to the pathways can raise the delivered fraction of an already-supplied feed and can cut latency, versus a remote store room, because ohmic or other length-proportional loss scales with L and a combine can drop a hop. Always under 100%. The store still only buffers energy or tokens already supplied. If the feed is already short, ohmic help is small; a hop removal can still help a little. If length and hops do not change, there is no gain. This POINTS A DIRECTION only.

**Does this touch store-feed 1.198 / 1.258 on paper?** No. It points a direction for how the store-feed run could lose less and arrive faster. It does not change the on-record leftover 1.198 / 1.258 and must not be reported as a headline move. A measured unique-worst leftover store-feed result would be required before 1.198 / 1.258 could move.

Formula: eta = (1 - loss0 * L1/L0) * (1 - iface_loss)**n_interfaces; ohmic (or other length-proportional) loss scales with L; combining can drop a hop. Always under 100%.

Illustrations (scenarios, not the measurements):

- mid_half_length_drop_one_hop: L_ratio=0.5, ohmic0=0.2, hops 2→1, iface=0.02 → eta0=0.76832, eta1=0.88200, delta=0.11368.
- merge_almost_zero_length_one_joint: L_ratio=0.05, ohmic0=0.2, hops 2→1, iface=0.02 → eta0=0.76832, eta1=0.97020, delta=0.20188.
- already_short_feed_little_ohmic_help: L_ratio=0.5, ohmic0=0.02, hops 2→2, iface=0.02 → eta0=0.94119, eta1=0.95080, delta=0.00960.
- already_short_but_drop_one_hop: L_ratio=0.5, ohmic0=0.02, hops 2→1, iface=0.02 → eta0=0.94119, eta1=0.97020, delta=0.02901.
- unchanged_length_and_hops: L_ratio=1.0, ohmic0=0.2, hops 2→2, iface=0.02 → eta0=0.76832, eta1=0.76832, delta=0.00000.
- wallfeed_shorter_parallel_analogy: L_ratio=0.5, ohmic0=0.2, hops 2→1, iface=0.02 → eta0=0.76832, eta1=0.88200, delta=0.11368.

Mid example: a remote feed that loses 20% ohmically with two 2% interfaces (eta0=0.76832) can rise to eta1=0.88200 if the run is halved and one hop is dropped — a direction, not a measured 1.198 / 1.258 close.

Unchanged length and hops: eta1=eta0=0.76832 (no gain).

Needs measurement: the store-to-path feed length, current or optical power, cross-section or mode, and interface/hop count, versus a wall-adjacent or combined layout. Delivered fraction and latency on the unique-worst leftover store-feed (still 1.198 / generous 1.258 on record).

: Not in this dispatch; not marked never-issued.

Nothing filed.
