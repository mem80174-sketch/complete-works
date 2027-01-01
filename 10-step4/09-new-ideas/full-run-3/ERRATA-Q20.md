# ERRATA — Q20 table, loops

 (America/Los_Angeles).

This errata is a **new file**. It is not inside RESULTS--LOOPS.pdf, and that already-sent PDF was **not rewritten**.

## What was wrong

The first Q20 table (`Q20-TABLE--LOOPS.md`, sha256 `823f24bdcf39449b6bf5cf2b49ffd7c5fc91f6e21e57d9508ce16f32bc65912d`; backup `full-run-/backups/Q20-TABLE--LOOPS.md.bak-20261202-214448-pre-correction`) often used another item's sim or a shared/standing lever as a row's "best pick" (for example `LIB-creature_apply_across_376` as best for #1/#2/#4/#5; `LIB-creature_attach_money_376` on selling-tiers #44; `LIB-climate_78` and `LIB-queue_lever` via Syldrun; `gpu_short_hop_light_` shared as best for both #8 TwinPath and #9 HoldGate). Options sometimes led with combine-tag partners (`C:HSPILL2`, `C:PICK197`), which are not physics and are not the pick. Some family-kernel generics were presented as if they were item-specific results.

## What was not changed

- RESULTS--LOOPS.pdf — unchanged, sha256 `522e32243eab91322cb8193cc8acf6405dbd610de3ec647056d5c0053da1783b`
- RESULTS--PRELOOP.pdf — unchanged, sha256 `0ac4c53c4b86c2a8f42353bfec12ff0390f31ebebf4766d186b270b62a61b1d9`
- ADDENDUM--PRELOOP.pdf — unchanged, sha256 `3509bd7d51a5f18104b91cf6725a7174d6f0a6d54f90a489a6a2dce8c46928a0`
- RESULTS--PRELOOP.pdf — unchanged, sha256 `0e9913202660a45cfde398be3f9ea9260231968068f7642d7c05604a251223e0`
- ADDENDUM--PRELOOP.pdf — unchanged, sha256 `f8417e3702ee408154f6e867924b9ae56f97ff5bb22455763c5c3b514e63b174`
- The inventions master, claim/filed packets, and #385/#386 files were not changed by this Q20 correction.
- The loops were **not rerun**. At the time this corrected table was built, registry `executed_true` was still 3,763 / 3,805.

## Corrected file (use this)

- `full-run-/Q20-TABLE--LOOPS-CORRECTED.md`
- `full-run-/Q20-TABLE--LOOPS-CORRECTED.pdf` (28 pages, stamped America/Los_Angeles; sha256 `eeb458b0bd7e282af8b8670bfd78805d7efc40f52693bcb8ddbf2ea05906d990`)

Rule : each of the 394 rows uses only sims/tests that belong to that row (its own id, its own `sim_qN` / `sim_item_INVN` defs, or a sim whose serves list is actually about this item). Shared levers and another row's results are not used as this row's best. Combine-tag partners are not shown as options. If the only executed sim is a generic family kernel: "generic public pointer, item-specific still needs_sim." If none of the row's own sims ran: needs_sim — not guessed, not borrowed. Every best / option / placement / spec is the **run's candidate, not the locked pick**. Lesser and matching are kept .

## Counts (exclusive; sum 394)

| bucket | n |
|---|---|
| own best (a sim that belongs to that row) | 138 |
| generic public pointer, item-specific still needs_sim | 94 |
| needs_sim / not run (no row-specific sim executed) | 144 |
| private (named only) | 18 |
| application-only (not used as a full-item best after the classify tightening) | 0 |
| **sum** | **394** |

## Spot checks (before → after)

- **#1** Original 6 tow/service vehicle: was a shared creature-apply best → **own** `LIB-noil_vehicle_range_344` (split-open / splitbay sims kept as this row's options; creature-apply listed as shared, not best).
- **#2** Pykrete-X: was a shared lever → **own** `LIB-pykrete_flex_freeze_343` (0.5 / 0.6 / 0.75 share of freezing cost cut on cheap hours).
- **#4** Sunreach: stays **own** `LIB-orbital_integrate_198` (first-time dock/QD success 0.763 / 0.987 / 1.0). This is this item's own dock/QD sim, not a borrowed family application.
- **#5** Swiftforge: was a shared lever → **needs_sim / not run** (only shared sims exist; they are listed under options, not as this row's best).
- **#8** TwinPath and **#9** HoldGate: both had previously shown `gpu_short_hop_light_` as best (a GPU sim serving both). That is a **shared** application, not either row's own sim. Both rows are now **needs_sim / not run**, with the GPU sim listed as related shared, not best.
- **#44** Tiers for selling: `LIB-creature_attach_money_376` is a creature-family money model listed on INV44; it is **not** a general selling-tiers model of this item. Row is now **needs_sim / not run**, with that sim listed as related shared, not best.
- **#390** Gyro: **own** `sim_q390_gyro_power_` (gyro torque / general uses kept as options).
- **#391** Sea-wave counter / split / weaken: **own** `sim_q391_weaken_budget_` (the "weaken" words; split/motion/power/sea-state table kept as options).
- **#392** Inner-gyro shape-within-ship: **own** `sim_q392_inner_shape_fit_` (shape ranking; helix is a fallback/lesser attachment mode in order, not the best pick). All existing shapes stay as modes.
- **#393** Sea-salt: **own** `sim_q393_route_fuel_` (other salt/fuel routes and the every-route-twice sim stay as options; E_out ≤ E_in; no over-unity).
- **#394** Submarine-ship hybrid: **own** `sim_q394_depth_vs_rogue_` (public decay curve; **not** the locked depth). Options still include **all sizes from massive cargo down to smaller ships and boats, including underwater small-boat versions** (the run says small boats gain little from submerging; they are kept, not dropped), with-shell and without, surface and subsurface, deep water ways then surface, shell attachment order, and safer-seas / won't-sink as goals to test, not proven.

Live-add words from – (200 m at the top, walnut shape, hard-to-sink, hex/hexcomb layers, flush/reuse/filter, "must test it then and apply") were logged after this table was built and are **not** back-filled into this corrected Q20. They are in the – addendum and in the new first-order sims executed after this correction.
