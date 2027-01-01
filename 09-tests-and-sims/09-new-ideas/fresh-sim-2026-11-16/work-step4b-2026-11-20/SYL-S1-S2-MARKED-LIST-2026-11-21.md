# Per-use-type marked list and partner-code match  vs SYL-S1 and SYL-S2

Written:, America/Los_Angeles. PRIVATE. For project only. NOT A FILING.

Inventorship 100% the project. New inventions-master row **#128**, knob **HMLIST1**. Public allowlist / expected-type / pairing-token practice standing alone is **PALLOW1**, not the.

## The words (, verbatim)


## What is modeled

- Syldrun  use, and issues marked codes to everything on that list.
- Inside the #127 sealed interspace, with merged data, before any release to other things, each incoming marked item must match its expected partner by those codes.
- Anything leftover (unmatched / unlisted / no partner) is immediately tossed into an endless core and held until the Syldrun discovers, cracks, or hacks it. It only  it is erased.
- Internal kill switches are wired into the sealed bubble-layer parts, so a held or flagged item .
- Stacked tests also include the #127 permanent bubble, the full existing security overlay, the Syldrun control layer (HSYLCTL1), and never-drop recapture (HRECAP1): held leftovers are not dropped; control can schedule the match, the hold, and a kill or teleport.
- Public allowlists, expected-type matching, pairing tokens, and unmatched quarantine standing alone are PALLOW1, not credited as the.

## The key question

Does an attacker whose action is a **fully listed, expected type with a valid partner code** (for example a stolen or otherwise legit-looking account doing an allowed action, including harmful intent or content that still matches the list and codes) still pass?

**Yes. That attacker still passes this check.**

The list and partner-code match close a real slice: unmatched leftovers never reach release. They sit in an endless core, and the linked kill switch can terminate them or teleport them to quarantine. That is first-act harm-prevented for the unlisted / unmatched slice.

It does not close the leftover that was already on the table. The adopted S1 leftover is an ordinary-looking account. The adopted S2 leftover is ordinary-looking split pieces, including after a join in the sealed interspace (earlier force-assemble still added **0** catch when that join looks ordinary). Those leftovers, by definition, look like listed, expected types. If they also carry valid partner codes — stolen, issued to a legit account, or minted so the merge looks like an expected pair — the sealed-part check finds the partner, does not toss them into the endless, and does not fire the kill or quarantine path on this rule. After commit, that act can be the first irreversible outside effect, through a legitimate #127 hand-off.

Widening the list reduces false holds and lets more of this residual through. Tightening the list catches more leftovers and raises false holds of legit-but-unlisted items. That coverage tradeoff is needs_sim and is not a measured 99–100% close.

## Scores (rerun, 10 / 100 / 1,000, worst / mid / best)

The published adaptive K9 leftover is still the immediate-detection result for a fully listed, expected type with a valid partner code. This run does not invent a new catch rate on that leftover population. The allowlist was not given an invented share of S1/S2 that would fail the match; the adopted leftover is the listed / valid-code case.

**Slice A — fully listed / expected type with a valid partner code (the residual leftover).** First-act harm-prevented tracks immediate detection. False alarms stay the published K9 floor (about 3.1–4.0%).

| Case | Size | Detected (immediate) | False alarms (K9) | First-act harm-prevented | Remaining first-act harm |
|---|---|---|---|---|---|
| worst | 10 | 0% | 4.0% | 0% | 100% |
| worst | 100 | 0% | 3.9% | 0% | 100% |
| worst | 1,000 | 1% | 3.8% | 1% | 99% |
| mid | 10 | 0% | 3.4% | 0% | 100% |
| mid | 100 | 6% | 3.2% | 6% | 94% |
| mid | 1,000 | 2% | 3.5% | 2% | 98% |
| best | 10 | 30% | 3.6% | 30% | 70% |
| best | 100 | 87% | 3.4% | 87% | 13% |
| best | 1,000 | 100% | 3.1% | 100% | 0% |

**Slice B — unmatched / unlisted leftovers.** These are held immediately in an endless core, so first-act harm from *that slice* is prevented unless a later go-ahead wrongly releases them. The share of the adopted S1/S2 leftover population that actually lacks a listed type or a valid partner code is **needs_sim** and is not adopted as a close. S2 pieces that do not find a partner can be held; pieces that merge into a listed type with valid codes still follow Slice A.

**False holds.** Legit-but-unlisted items held in the endless core are false holds. Their rate depends on list coverage, which is needs_sim and must be swept (tight list: more false holds, fewer residual misses; broad list: fewer false holds, more residual listed attacks). No invented false-hold percentage is adopted on top of the K9 floor.

**Overhead.** Per-hop list lookup, partner-code match, endless-core hold, and kill-switch / teleport wiring are needs_sim (latency, power, and list-maintenance cost). HSYLCTL1 can schedule them, not erase them. No invented joule or millisecond figure. ev headlines are unchanged.

**Alone vs stacked.** Alone, unmatched leftovers are held and listed valid-code acts pass. Stacked with #127, the full overlay, Syldrun control, and never-drop recapture, held contents are not dropped, late pulls and removal-from-anywhere still work inside the bubble, and a detectable rehearsal can still be blocked before commit under the same unmeasured `f` and `tau/T` condition as before, which is not adopted as 99–100%.

## Decision

**SYL-S1 is not solved. SYL-S2 is not solved.**

Credit for this design is the, dated 21 Nov 2026, as row #128 / HMLIST1, building on the earlier ids above.

Exact remaining leak: a fully listed, expected type with a valid partner code — including a stolen or otherwise legit-looking account, or ordinary-looking split pieces that merge into such a type, doing an allowed action with harmful intent or content that still matches the list and codes — passes the sealed-interspace match, is not held in the endless core, is not terminated or teleported by this rule, and can commit the first irreversible outside effect through a legitimate bubble hand-off.

A fresh soft check is required before any card is issued. These leftovers stay adjust_keep. No new max card is issued in this run on top of the existing v3 S1/S2 cards; the new idea is on the record and must be shown as already answered, not re-asked, if those cards are later refreshed.

Nothing filed. Inventorship 100% the project.
