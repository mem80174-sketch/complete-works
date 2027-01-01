# Step-4 stripped thick-path / light-cable variant — — #261 HSTRIPATH1

As of, America/Los_Angeles. 100% the project. review is not a co-inventor. Nothing filed. No drawings or claims changes. New unique row #261.

## Verdict

Not uniformly way better. Better on simplicity (no store, no feed) and on capsule throughput when the path is thickened and fully filled. Worse on buffering and store-feed capability. It does not close official leftovers or raise the cable cap of 20.

The new ideas are not automatically 'way better' on every metric. Combined with the rest and older ideas, as the owner also said, they are a strong variant: a stripped, thick, fully filled path with the light-cable and coupling-can links. They are better where fewer stages and a larger cross-section help, and worse where a store or a feed was doing a real job.

**Winner mode:** Capsules-only or both, as a full-volume #258 fill of a thickened path, with the coupling cans as inter-tunnel handoffs and, if energy is also sent, light in parallel or in the same cable plus the energy-door coupling at the receiver. Light-only wins simplicity when the job is only a light/energy link and no capsules are needed, but it does not carry the capsule λ and remains under cable cap 20.

Where better:

- Simplicity / parts count: no store, no feed.
- Possible cut in store/feed stage losses (unquantified, needs_sim, always under 100%).
- Capsule throughput: λ scales with path cross-section. Reused hypothetical full-FCC Q/v: 4D×10D×4D best/mid/worst 17.40 / 10.20 / 9.60; 10D×10D×10D 118.60 / 87.00 / 70.40. Thicker than that stays a formula (area ~ k²); real cable size is OPEN.
- Handoff between tunnels: a dedicated coupling can (the lying-down can as default) can do drop-in, hop, and light relay without a store.

Where worse:

- No store buffer: a break, a dark interval, or a jam has nothing sitting in reserve (#259 fuel-on-top and #260 store-feed docks are not functions of this variant).
- Store-feed leftover 1.198 / 1.258 is omitted, not closed.
- Energy door 1.875 vs 2.8 remains at the receiving-end coupling; 'proper energy door coupling' does not close it.
- Coupling-can insertion loss and light absorption; more joints can mean more loss.
- Light-only does not inherit capsule λ and does not raise cable cap 20.
- Reverse polar  stays a weak optional capsule lift, not a new official number.
- Cost of very thick paths and many prism/laser/diode couplings is OPEN (not invented as cheaper).

## Three modes

### light-only

Thick light cable (#242/#201/#216/#96/#190 + diodes + #243 hops where no cable is better) + coupling cans + energy-door coupling at the receiver. No capsules, no store, no feed.

Better: Simplest BOM; no capsule jam modes; fewer store/feed conversion stages.

Worse: No capsule throughput λ; official cable cap 20 is not raised; light absorption and coupling-can insertion loss; no store buffer; reverse-polar lift does not apply (that assist is for path carriers).

Energy door still 1.875 vs 2.8 at the receiver. Store-feed 1.198/1.258 is not a function of this mode (omitted, not closed). Path cap 1.167 not automatically a light-cable close. Cable cap 20 unchanged.

No invented optical watts or η. Light throughput stays needs_sim and is capped by the official cable cap of 20; this mode does not inherit the capsule λ figures.

### capsules-only

Thick paths filled as the #258 full-volume FCC/HCP winner (4-cup tiled to the sky), no store, no feed; coupling cans are handoff / drop-in / hop chambers to the next tunnel. Reverse polar  is the optional charge-assist lift already scored on #258/#251.

Better: Capsule λ scales with path cross-section (reused hypothetical windows). Same packing winner as –, now in a thicker cable-like path. No store/feed stage losses.

Worse: No store buffer; a break or a jam can drop delivery until cleared. Coupling cans add handoff losses and can shrink usable packed length. Reverse polar remains weak (Earnshaw; not the official hold) and is not a λ multiplier.

Energy door still present if this path also delivers energy. Store-feed omitted, not closed. Path cap 1.167: thickening can help utilization toward the cap, not above it, needs_sim, no measured close.

{
  "4Dx4D_best_mid_worst": [
    17.4,
    10.2,
    9.6
  ],
  "4Dx4D_trough": [
    2.5,
    1.8518518518518516,
    1.4705882352941178
  ],
  "10Dx10D_best_mid_worst": [
    118.6,
    87.0,
    70.4
  ],
  "scale_g0": [
    {
      "W": 4,
      "H": 4,
      "fcc_lambda": 17.4,
      "fcc_total": 174,
      "sc_total": 160
    },
    {
      "W": 6,
      "H": 6,
      "fcc_lambda": 42.0,
      "fcc_total": 420,
      "sc_total": 360
    },
    {
      "W": 8,
      "H": 8,
      "fcc_lambda": 71.5,
      "fcc_total": 715,
      "sc_total": 640
    },
    {
      "W": 10,
      "H": 10,
      "fcc_lambda": 118.6,
      "fcc_total": 1186,
      "sc_total": 1000
    },
    {
      "W": 12,
      "H": 12,
      "fcc_lambda": 175.2,
      "fcc_total": 1752,
      "sc_total": 1440
    }
  ],
  "unit": "Q/v=\u03bb, carriers per D of path, hypothetical windows, v OPEN"
}

### both

Light and capsules in the same thick path or in parallel, plus coupling-can relays and the energy-door end, plus reverse polar on the capsule part. Combined with the rest/older, as noted.

Better: Can serve both jobs (energy/light link and capsule traffic) in one stripped layout. Capsule λ as in capsules-only if the fill still occupies the window; light is an added function, not a second copy of the same official number.

Worse: Most complex of the three modes; possible interference between light and capsules (needs_sim). Do not double-count λ and an invented optical wattage. Still no store buffer; still the energy door; still cable cap 20 for the light part.

Same as the other modes: no leftover door is closed. Official numbers stay unless a later measured close moves them.

## Reverse polar

**** (America/Los_Angeles): “.” Exact phrase: reverse polarization. Rows: #258 HSTACKCUP1 (charge-assist lift) and #251 HIONCV1 (electron add / knockoff). Charged lanes #173 are related (pos/neg) but not the same phrase.

Reverse prism (#96 / #190 HREVPRISM1) and reverse-mode heating (#22) are different recorded phrases, useful in the light cable, but they are not 'the reverse polar.'

On capsules-only and both: the same optional lift already scored on #258 — static charge in air is weak versus a macroscopic weight in the prior illustration (not official ev); Earnshaw: passive charge or maglev alone is not stable; the cup and walls remain the official hold. It does not multiply λ and does not move leftovers. On light-only: that lift does not apply. Reverse prisms may still help a light cable (refocus / recombine), which is a different tool.

## Coupling shapes

- **lying-down can / cylinder (the named default):** Aligns two path axes; simple handoff tunnel; dead volume at the sides of the can.
- **upright can:** Shorter along the path, taller; may fit a vertical relay stack; less natural axial flow.
- **sphere / ball joint:** No preferred axis; can take a turn; more unused volume for a given connection diameter.
- **box / rectangle:** Easy packing of internals; corners are unused for a round path.
- **cone / funnel / hourglass:** Useful if path thickness changes at the joint; adds a taper loss unless designed carefully.
- **torus / elbow:** For a bend between tunnels; bend radius and mode/capsule loss are OPEN.
- **hex can:** Tiles in a bundle of several paths; public honeycomb packing, the use is the handoff.

## Losses and the counters

- **No store buffer.** Worst: A path break or a dark interval drops delivery to ~0 until repaired. Mid: Syldrun paces the stream; drop-in and hops repair local holes. Best: A short coupling-can reservoir is still not a store; do not relabel it as one. Counter: If buffering is required, keep a store (older build). This variant chooses not to.
- **Coupling-can misalignment or insertion loss.** Worst: Joint blocks light or jams capsules. Mid: Sized ports and Syldrun timing; some loss counted. Best: Over-capped geometric pass, still under 100%. Counter: #248 pin-periscope for loss; port priming; the per-size entry/exits from 
- **Light absorption / scatter in a long thick cable.** Worst: Little useful light reaches the energy door. Mid: The #242 medium, #201 prism/diamond rifling, #239 anti-escape coating, leftover recapture. Best: Still not 100%; cable cap 20 not raised. Counter: The fiber and coating rows; #243 bounce/boost or a shorter hop
- **Capsule jam in a thick fill.** Worst: The whole tunnel stalls. Mid: drop-in, hops, walls. Best: Timed hops in the pitch gap, still not 100%. Counter: Same #258 counters; coupling cans as hop chambers
- **Energy door still short of the pass bar.** Worst: Delivered energy stays at the official 1.875 vs 2.8. Mid: Proper door coupling uses everything up to this point; no invented close. Best: Utilization toward the door, not above it, needs_sim. Counter: Do not claim a close; recapture leftover only
- **Reverse polar assist fades or is weak.** Worst: Treat as ~0; geometry holds the cups. Mid: Optional leftover assist. Best: Still stored energy, never new energy. Counter: Do not rely on it for the official hold

## Leftovers and flags

Unchanged. Path 1.167, store-feed 1.198/1.258 (omitted in this variant, not closed), energy door 1.875 vs 2.8, CARD1 mid 4.888 vs 5.000 and best 18.476 vs 21.238, ev 1.609, stack 1.969, #238 29.792 of 32. Caps 32 and 20 respected; light cable does not raise 20.

CHOICE 1 (analysis, not a second row): default the inter-path coupling to the lying-down can when two tunnels are in line.

CHOICE 2: use a funnel/hourglass can if thickness changes, or a torus/elbow if the path turns — shapes are PUBLIC; the use is the handoff internals.

CHOICE 3: pick light-only when the job is only a light/energy link; pick capsules-only or both when capsule traffic matters. Do not run an empty sky or a store-less design if a buffer is actually required.

- #261 HSTRIPATH1 (this row)
- #258 HSTACKCUP1
- #242 HNEWFIB1
- #243 HNOCABLE1
- #201 prism/diamond along fiber
- #216 / #96 / #190 prism converters and reverse prism
- #251 / reverse polarization
- #173 charged lanes (related)
- #239 anti-escape coating
- #248 pin-periscope
- #164 / #177 / #257 hops and walls
- energy door
- HSYLCTL1

- No claims or drawings were changed. A later provisional supplement may be needed if the owner claims this stripped no-store no-feed thick-path / light-cable / coupling-can architecture as a distinct arrangement — not drafted.
- Path carriers and light cables, not stacked highway cars or a claim to have invented ordinary power cables.
- No new destructive-payload issue. Standing security-stack dual-use flag unchanged.

## Cards


Official leftovers unchanged. Nothing filed.