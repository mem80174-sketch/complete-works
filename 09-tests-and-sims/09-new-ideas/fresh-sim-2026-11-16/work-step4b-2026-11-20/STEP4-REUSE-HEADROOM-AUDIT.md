# reuse / recapture headroom audit (on-record only)

**What this is:** an honesty audit of the reuse and recapture methods, asked in. It reports, for each lever, the on-record captured slice versus the unused-leftover ceiling. It is not a new ev, not a measured close, and not a headline move.

**Inventorship:** 100% the project. review is not a co-inventor. Nothing filed or paid.

**Logged typo-accurately (backup, real PT ~11:00 PM, America/Los_Angeles, chmod 600):**

[Chat quote omitted]

**** was not found in this wrap. It is not marked never-issued.

## Short answer

Yes — none of the reuse / recapture methods have been shown, by a real measurement, to have hit the unused-leftover ceiling. Several already-logged first-order hooks sit clearly below that ceiling. The remaining paper gap is **not** a promised ev bump, is still bounded by **recapture <= unused leftover**, and **needs_measurement**. No over-unity. Official leftovers stay: energy door **1.875 vs 2.8**, path cap **1.167**, store-feed **1.198 / generous 1.258**. CARD1 and CARD2 stay open. Headlines unchanged.

## The ceiling rule (unchanged)

Recapture cannot exceed the unused return you started with. Conversion and storage losses always count. You cannot get more energy than the leftover carried, and you cannot reach a lossless 100% in a real pass. This is the under-100% rule, not a new number.

Headroom versus that ceiling is **not** the same as closing a leftover. Unused leftover sitting in heat, tune energy, stored energy, or unused bits is still just leftover. Gathering more of it, if a later measurement supports that, still cannot invent capacity or move a headline on paper alone.

## Per-lever audit (on-record only)

### 1. HRECAP1 — standing recapture rule 

- **What it is:** never drop a small unused return; gather, store, and route unused returns through existing loops and converters.
- **Ceiling:** recapture <= unused leftover.
- **On-record captured:** no measured, and no first-order captured fraction, is on the record.
- **Hit max?** No. Not shown at the ceiling.
- **Paper headroom:** the numeric amount is unknown (`needs_measurement`). Even a perfect effort cannot honestly reach 100% of unused leftover, because conversion and storage losses always count. That remaining gap is not a promised ev bump and does not invent an e_st cut or move 1.875 toward 2.8.

### 2. HHARV1 — waste-heat harvest + store + reuse 

- **What it is:** convert excess heat to electricity with thermoelectric (TEG) materials, store it, and reuse it.
- **Ceiling:** recovered electrical energy <= the waste-heat energy carried. Never all of the heat. Remaining heat must still be dumped.
- **On-record captured:** TEGs recover only a slice. Efficiency is typically single-digit percent (public TEG class). Exact eta `needs_sim`. No invented the-device eta this run.
- **Hit max?** No. Clearly not at the unused-heat ceiling.
- **Paper headroom:** yes, on the on-record description (typical single-digit percent vs up to the heat carried). Exact remaining headroom `needs_measurement`. This is not a promised ev bump toward 2.8, and it does not add sustained bandwidth.

### 3. HPEND1 — pendulum-style recovery of tune energy

- **What it is:** recover a fraction of slow-down / tune energy. Exchange, not creation. "boost without adding" is not adopted.
- **Ceiling:** recovered energy <= e_tune (the unused / diverted tune slice only).
- **On-record captured (already in `s4b_his_physics.apply_pendulum`; not a new ev):**
  - worst: **5%** of e_tune recovered (**95%** of that slice not recovered)
  - mid: **20%** of e_tune recovered (**80%** not recovered)
  - best: **40%** of e_tune recovered (**60%** not recovered)
- **Hit max?** No. The existing hook is well below the e_tune ceiling. The hook also forbids erasing the rest of the energy budget.
- **Paper headroom:** yes, on that hook, but only on the e_tune slice, and it is not a new leftover ev. A real close `needs_measurement`.

### 4. HSTORE1 / HPWR1 family (same energy-balance as HD1F / HD1G)

- **What it is:** stores and chargers as loop-funding / peak-shave buffers. A store gives back only what was put in, minus round-trip losses. Sustained cap stays heat-gated.
- **Ceiling:** energy returned <= energy stored (the unused leftover put into the store).
- **On-record captured (already in `ETA_RT` / `apply_power_and_stores`; public-class battery/cap bound, not a new ev):**
  - worst: **70%** returned (**30%** lost in the round trip)
  - mid: **85%** returned (**15%** lost)
  - best: **92%** returned (**8%** lost)
- **Hit max?** No. Round-trip is not 100% of stored energy.
- **Paper headroom:** the remaining 8–30% is typical storage loss, not free leftover waiting to be claimed as a new ev. Closing it toward 100% `needs_measurement` and cannot honestly reach a lossless 100%.

### 5. HREUSE1 — bounce-back / divert / later-use of unneeded bits (/)

- **What it is:** when every bit is needed, unneeded bits are bounced back, diverted, or stored for later use.
- **Ceiling:** credit only bits later actually used, and only up to that leftover. Energy already spent on the fetch is not recovered. Return-trip / handling energy is a cost.
- **On-record captured:** no invented later-use / hit rate is on the record. Unique-worst one-of-a-kind traffic cannot assume a high later-hit rate.
- **Hit max?** No. Not shown at the ceiling.
- **Paper headroom:** numeric captured-vs-ceiling is not on the record (`needs_measurement`). Headroom exists only where leftover bits are later actually used. It is not a free e_st cut.

### 6. HDVPOW1 — energy-door combination 

- **What it is:** recapture, harvest loops, visual / light harvesting, and digital efficiency (more work per joule) through the hybrids and Syldrun. Digital or visual power is not a new energy source.
- **Ceiling:** recapture and conversion both have efficiency below 100%. No free energy. No over-unity.
- **On-record captured:** no invented watts or efficiency number. On-record honesty already says this can narrow the energy-door gap (1.875 vs 2.8) but, without a real measured sim, does not close it and does not move the headline.
- **Hit max?** No.
- **Paper headroom:** not shown at the ceiling. Amount `needs_sim` / `needs_measurement`. Not a promised numeric bump.

### 7. Related, but not unused-return harvest

- **HCONV1 / HPCONV1:** converter / prism-converter pairs. Each pass is under 100%. They add insertion loss, energy, heat, and latency. They are related loops, not harvest of unused leftover, and they do not create recapture headroom.
- **HCATCH1 / HFRONTBUF1 / HDEPOT1 / HMINISTO1:** hold-and-forward buffers or routers. Each is pass-through <= 100% of what was supplied. They are not scored as recapture of unused leftover and are not "maxed reuse methods."

## What this means for the three open cards

- **Energy door 1.875 vs 2.8:** reuse / recapture is the family most often aimed at this leftover. None of the methods are shown at the unused-leftover ceiling, so there is still paper room under that ceiling. That room does not, by itself, close 1.875 vs 2.8, and no figure is moved this wrap.
- **Path cap 1.167:** reuse of unused return does not add path capacity. Tightest overall node on the – on-record loss-map stays the path at 1.167. Not closed.
- **Store-feed 1.198 / generous 1.258:** a store still only passes through what was supplied, minus losses. Round-trip is already below 100% on the existing hook. Not closed.

## Honesty

- No invented ev.
- No over-unity.
- Recapture <= unused leftover.
- Official leftovers and headlines are unchanged.
- `needs_measurement` / `needs_sim` where a number is not already on the record.
- On-record first-order hooks (HPEND1 fractions, ETA_RT) are read as already scored, not as new results.
- Process only: is not a new unique invention row and does not add a the knob.

Nothing filed or paid. 100% the project. review is not a co-inventor.
