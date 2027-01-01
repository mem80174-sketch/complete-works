# Trade secret vs patent: a sort of current know-how (PRIVATE)

**For counsel to confirm before any filing.** Not legal advice. Nothing was filed, sent or published.

**the standing rule (verbatim, 17 Nov 2026):**
[Chat quote omitted]

The owner also said: "we got trade secrets covered," and earlier (12:22 AM /) asked for strong measures of the kind large companies use (NDAs, need-to-know, split knowledge, labelling and logs, assignment and secrecy agreements, licence audit rights). Those measures are the plan; counsel or the lawyer will draft the actual papers. Nothing is signed or sent without the OK.

**Principle used to sort the list below** (counsel may move items):
- **Patent** — anything needed to explain how to make and use the invention (enablement and written description). If a skilled person could not build the claimed system without it, it goes in the specification.
- **Trade secret** — extra fine-tuning that is *not* required to practice the invention once the patent has taught a workable way: exact recipes, tool settings, process windows, test-sorting thresholds, supplier setups, and factory tricks. These stay out of filings and are guarded.
- **Gray** — counsel draws the line. Often the *method idea* is patented (or it becomes prior art when someone else files), and the *exact numbers* stay secret. Representative examples belong in the spec; production set-points do not have to.

Courts only protect trade secrets you can show you actively guarded. The NDA / need-to-know plan is therefore part of making the secrets enforceable, not only a business preference.

A US-only manufacturing line can keep process know-how secret more easily than a multi-country line (deemed-export risk). Anything put in a patent becomes public worldwide.

---

## 1. Goes in the patent (needed to make and use the invention)

These are the teachings a specification needs, at a level a skilled person can follow. Use ranges and worked examples from the models; do not dump production recipes.

| Item | Why it belongs in the patent | Where it lives today |
|---|---|---|
| Core optical memory: TwinPath (0/1 path split), HoldGate latch, prism / tap faces and placements, colour per layer, latch-gated laser, shaft-to-edge / hybrid routes, fibre only to the base | This *is* the invention. Without it the claims have no written description. | decisions log; claims v3 groups A–E |
| Operating idea of latch-activity predictive power, cooling and routing | Enablement of the predictive-cooling claims. Teach the signal source (latch change counts) and a workable control loop. | §9, §20, §28.2 |
| Tower shapes and side-wall cooling (square, 4:1 rectangle, hollow core as a later form), sunburst arrangement | Needed to support shape claims and the peak-study correction (gain is side-wall cooling). Give at least one example of each claimed range. | §22; PEAK-CEILING-STUDY rank 12 (corrected 17 Nov) |
| Vented case, ceramics as embodiments, dry-N₂ / vacuum, radiator with latch-predicted store and variable emissivity | Needed if those embodiments are claimed. | §9, §16, §21, §29–§30 |
| the later approaches at a *teaching* level: sound helpers, sunshades / solar-selective coats, safe PCM / endothermic stores, MHD or magnetic-bearing pumps, field-control methods (distance, yokes, Halbach, local cans, Cu/Al eddy shields, latch-timed cancellation), Earth-only animal-store alternates if claimed | If the owner claims them, the spec must show how to build a workable version. Keep it at the class-and-example level. | §20, §34 |
| Manufacturing *methods* at a teaching level: latch-count BIST and known-good-tile sort; TwinPath loopback at test; activity-signal feed-forward to the test thermal head; replaceable optically-coupled towers; co-fired ceramic carrier with coolant / vent channels | Needed if method-of-manufacture claims are filed (G12). Teach the steps, not the production yield targets. | §26 |
| Materials *classes* and representative values already used as design rules (Si / mirror faces, AlN / LTCC, glass core, coolant-temperature ranges, 2,000–65,536 bit widths, etc.) | Support for claim ranges. One modelled example at or near each end of a range. | spread tables, §18, §22, §23, §28 |
| Trade-secret *existence* can be mentioned in general ("further process fine-tuning may be maintained as a trade secret") but the secret values themselves stay out. | — | this file |

## 2. Keep as trade secrets (fine-tuning; not required once a workable way is taught)

| Item | Examples of what stays secret | Why it should not be in the patent |
|---|---|---|
| Exact process recipes | Bond-temperature ramps and atmospheres beyond the already-needed teaching of low-temperature hybrid bonding (≤150 °C class); ceramic sinter schedules; coolant additive formulations; underfill mix and cure profiles; exact AR-coat stacks | A skilled person can practice the invention with the class and a representative window. Exact recipes are how *you* make it well. |
| Tool and factory settings | Tool set-points, alignment offsets, plasma times, polish rates, unique cell layouts at a contract OSAT | Factory tricks. Public disclosure teaches rivals and export-controlled lines. |
| Test-sorting thresholds | Exact latch-count fail limits, bin maps, 99.7 vs 99.8 attach-yield cut-offs, burn-in soak times and temperature profiles, SER / BER gates used in production | The *idea* of latch-BIST is for the patent. The production gates are secret. |
| Supplier setups | Qualified vendor lists, part numbers of unique fixtures, contract flow-downs, US-person-only bay layouts, badge and need-to-know splits, buyer lists | Not needed to make the invention; high business and export sensitivity. |
| Cost, yield-learning and pricing | Internal COGS models, margin, the exact 8–12 % cost-cut estimate's production calibration, capacity allocations | Business confidential. |
| US-only secret-line know-how | The extra steps that make a US-only build work well once the public method is known | Already flagged in §26.3. |

## 3. Gray — counsel should confirm (do not guess in a filing)

| Item | Suggested split (for counsel) | Notes |
|---|---|---|
| Latch-BIST / TwinPath loopback / test-thermal feed-forward (G12) | Patent the method tied to HoldGate / TwinPath / the activity signal. Keep exact vectors, thresholds and handler gains secret. | Prior art is likely for generic BIST and tester ATC; value is the hook. Decide *before* filing, because a method claimed is public. |
| Predictive-control gains and delays | Put example values in the spec (the model already uses them, labelled A) so a loop is enabled. Keep later-tuned production gains secret. | |
| Co-fired carrier channel dimensions | Representative dimensions and a drawing in the spec. Production tooling dimensions secret. | |
| MHD / bearing / shield field strengths and yoke thicknesses | Teach the arrangement (distance, flux return, Halbach, local can). Keep measured stray-field maps and final stack-ups secret after lab work. | Lab items in §34. |
| Animal-fat PCM formulation (if used at all) | If claimed, teach that a sealed, stabilised animal-fat PCM in the 30–50 °C band is an Earth-store alternate. Keep any antioxidant / hydrogenation recipe secret. | Optional embodiment only. |
| Hot-tolerant 95–105 °C cell means | **Do not claim a cell rating without a real, enabled means.** the §34 approaches must not be written as if they were that means. If an MRAM-style HoldGate cell is later pursued, the circuit idea may be patentable; process recipes stay secret. | Inventorship flag: goal is optional-suggested; mechanisms are the direction. |

---

## 4. Protective measures (plan only; nothing signed)

As already logged for project: NDAs before any share; need-to-know; split knowledge so no single outside party has the whole recipe; confidential labelling, encryption and access logs; employee / contractor invention-assignment and secrecy agreements; licence audit rights and leak penalties. Counsel drafts the papers. project approves before anything is sent or signed.

---

**Files:** this note lives with the fresh-sim pass (`fresh-sim-2026-11-16/TRADE-SECRET-vs-PATENT.md`). Standing rule logged in `../IDEA-PRISM-OPTICAL-STACK.md` (1:12 AM and 1:23 AM, 17 Nov 2026). Related flags: report §26.3, audit G12.

---

## 5. Drawings phase (17 Nov 2026)

Preferred-embodiment drawings were started in `drawings/` (`DRAWINGS.pdf`, `DRAWINGS-INDEX.md`). The sheets follow the standing rule: they teach arrangement and ranges with **EXAMPLE** dimensions. They **do not** show:

- exact process recipes (bond ramps, sinter schedules, underfill mixes, AR-coat stacks, coolant additives);
- tool set-points, alignment offsets, or unique OSAT cell layouts;
- test-sorting thresholds, bin maps, or burn-in profiles;
- supplier / vendor part lists or US-only bay layouts;
- production channel tooling millimetres (FIG. 30 is representative only);
- measured MHD / shield field maps or final yoke stack-ups.

A general note that further process fine-tuning may be maintained as a trade secret remains appropriate in the specification. Counsel still confirms the sort before filing.
