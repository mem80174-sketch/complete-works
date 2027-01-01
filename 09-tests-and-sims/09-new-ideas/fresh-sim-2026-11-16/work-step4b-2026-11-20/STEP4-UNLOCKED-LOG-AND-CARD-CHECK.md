# — log all unlocked to step 4, then quick-check whether the cards are solved

**project send time:**, America/Los_Angeles (logged typo-accurately, registry tag, 100% the project).

**Verbatim (typo-accurate):** 

**What this is:** a process request, not a new unique invention row and not a new the knob. After the – run: (1) confirm all unlocked folds are logged into step 4 (inventions master and official registry), and (2) run a fresh softcheck against the updated step-4 master and report, honestly, whether CARD1, CARD2, SYL-S1, or SYL-S2 are now solved/closed or still open. The recollection of the 1st / 2nd / 3rd cards is checked against the on-record leftovers; it is not used to invent a close or a new leftover number.

review is not a co-inventor. Nothing filed. Nothing paid. No recipes. No nuclear details. No claim text. Soft check does not invent a close.

---

## (1) All unlocked folds are logged to step 4

Confirmed on this wrap, after the ingest and the official-registry copy:

| Tag | Words master (typo-accurate) | Inventions master heading | Knob folds (s4b_bwlevers.py) | Official registry |
|---|---|---|---|---|
| (more drivers/amps; capture/reuse of extra heat) | yes | yes | yes — HPLCOPT1 / HLOSSSPOT1 / HMATSEL1 + HHARV1 / HRECAP1 / HREUSE1 | yes |
| (amps for return/fade; drivers the other direction) | yes | yes | yes — HPLCOPT1 / HLOSSSPOT1 / HMATSEL1 | yes |
| (as many or as few as needed, with materials figured in) | yes | yes | yes — HPLCOPT1 / HLOSSSPOT1 / HMATSEL1 | yes |
| (take shapes into account as well) | yes | yes | yes — HPLCOPT1 / HLOSSSPOT1 / HMATSEL1 | yes |
| (this process request) | yes | yes | n/a — process request, not a new unique row or the knob | yes, latest_word_tag **** |

the knobs stay **178** (no new unique knob). Invention rows stay **156/156**. was not found and is not marked never-issued (same for the already-noted earlier gaps: –, –, –).

The – honesty already on the record is unchanged: more drivers/amps can fight loss over distance but cost power and add heat, and do not invent capacity; capture/reuse of that heat can reclaim at most unused leftover, each conversion under 100%, and cannot fully cancel the added heat or make the amps free; role-by-direction placement, optimal count plus best materials, and best shapes are placement / loss / geometry optimization and do not close leftovers without measurement.

---

## (2) Fresh softcheck — none of the four official cards are solved

Fresh softcheck against the updated step-4 master, as_of Sunday, Nov 22, 2026, ****, America/Los_Angeles.

**Headline:** CARD1, CARD2, SYL-S1, and SYL-S2 are all still **adjust_keep** and **open**. All four are **partly_answered**. **solved = false** on every card. **must_drop** is empty. **issueable** is unchanged: CARD2, CARD1, SYL-S1, SYL-S2. Soft check does not invent a close. Headlines are unchanged. Nothing in – closed a leftover.

### CARD1 — adjust_keep / open (not closed)

- Pass bar: worst **1.198**, mid **5.000**, best **21.238**.
- Result: worst **1.167**, mid **4.888**, best **18.476**.
- Gaps still open: worst **0.031** (internal ratio ≈0.974, just under); mid **0.112** (≈0.978); best **2.762** (≈0.870).
- The-only leftovers remain. The worst case is tightest to its bar; the best case still has the larger official CARD1 remaining gap. needs_measurement. Headlines unchanged.

### CARD2 — adjust_keep / open (not closed)

- Pass bar: **2.8**.
- Softcheck result field: **1.167**. That 1.167 is the **path-capped overall** result, not a new energy-door leftover. The energy / inner door leftover itself is still **1.875 vs 2.8** (internal ratio ≈0.670) and is not closed.
- The owner already has on-record answers that fit (shown as already on the record; not re-asked as new questions). The card stays open.

### SYL-S1 — adjust_keep / open (not closed)

- Pass bar: **99–100% catch** at the 10 / 100 / 1000 size cases, worst and mid, with false alarms no worse than ~3–4%.
- Result: small sizes far below, especially ~0–1% / ~2% at 1000 worst/mid; real-world needs_sim.
- Already partly answered (a large stack and a known first-act general limit are on the record). The remaining measured close is not done. The card stays open.

### SYL-S2 — adjust_keep / open (not closed)

- Pass bar: **99–100% added catch**, false alarms no worse than ~3–4% swarm or ~1–3% per item.
- Result: **added catch 0**.
- Already partly answered. Added catch is still 0. The card stays open.

### Leftovers (unchanged)

- Path cap **1.167** — tightest / binding. Not closed.
- Store-feed **1.198** / generous **1.258** — second. Not closed.
- Energy door **1.875 vs 2.8** — not the binding overall cap, and not closed.
- CARD1 mid **4.888 vs 5.000** and best **18.476 vs 21.238** — not closed.

No invented ev. Each pass under 100%. No over-unity. Recapture ≤ unused leftover. needs_measurement.

---

## The recollection, checked against the on-record leftovers ("Iirc")

The owner remembered, typo-accurately: ; the 1st had the big gap.

That memory is **directionally consistent** with leftovers already on the record. It does **not** close any card, and this wrap does not invent a leftover or a close to make the memory fit perfectly. Two on-record framings are both useful, and both still leave every official card open:

**If "1st / 2nd / 3rd" tracks the leftover teaching set (energy door, then path, then store-feed):**

- The **1st** leftover in that teaching set is the energy / inner door **1.875 vs 2.8**. That is the **big gap** among those three leftovers (internal ratio ≈0.670). Official CARD2 stays open; the softcheck result field showing 1.167 is the path cap on the overall headline, not a door close.
- The **2nd** is the path cap **1.167**, which is already **partly answered** and sits just under the CARD1 worst bar 1.198 (only **0.031** short). Official CARD1 stays open: mid is also just under (4.888 vs 5.000), and best still has a sizable remaining gap (18.476 vs 21.238).
- The **3rd** is the store-feed leftover **1.198** / generous **1.258**. It is the second-tightest overall leftover, so it honestly has **little remaining wiggle** versus the binding path cap. It is still open. It is not a separate official fourth card in the softcheck issueable list; it is a leftover already carried inside the CARD1 / feed landscape.

**If "1st / 2nd / 3rd" tracks the official easiest-first ranking (CARD1, then CARD2, then SYL-S1):**

- Official **CARD1** (tackle first) still has the **big remaining official CARD1 gap** on the best case, **18.476 vs 21.238**. The worst case is the opposite shape: almost at the bar (little remaining room on worst).
- Official **CARD2** is **partly answered** and still open (door leftover 1.875 vs 2.8; overall result path-capped at 1.167).
- Official **SYL-S1** (3rd in that ranking) is also **partly answered** and still open. Its pass bar is very tight (**99–100% catch**, little room to *pass* once measured), while current small-size results are still **far below** that bar, so the remaining work is not "almost closed."

Either reading leaves the same honest status: **none of CARD1, CARD2, SYL-S1, or SYL-S2 is solved.** project was right that the cards were still open, that some were already partly answered, and that the leftover sizes are not all the same. The "little wiggle room" line is closest to the tight leftovers already on record (path just under 1.198; store-feed 1.198 / 1.258; SYL pass bars of 99–100%), not to a newly closed card.

---

Inventorship 100% the project. review is not a co-inventor. Sealed catalogs covered by a private pointer only.

---

## Counts, md5s, and paths

**Ingest (ok):** rows 156/156 mapped; the knobs 178 (unmapped 0); materials 11; word tags unique **538**; cards 176; new quantified ev sims **0**. Row status unchanged: n/a_non_metric 10, needs_sim 122, quantified 20, private_pointer 1, standing_rule 3. Quantified physics hooks 16. Official registry latest word tag: ****.

**Softcheck:** CARD1, CARD2, SYL-S1, and SYL-S2 remain **adjust_keep** and **open** (solved false; partly_answered true). must_drop empty. issueable unchanged. Soft check does not invent a close. Cards stay hint-free. Nothing filed. Softcheck as_of:, America/Los_Angeles.

**Claim-draft md5s (unchanged):**

- CLAIMS-DRAFT-v9.md  `66a68b41822707b683d1d50b45e4b952`
- CLAIMS-DRAFT-v10.md `1db53e092f737cdc07fc9c4b201daad5`
- CLAIMS-DRAFT-v11.md `bf97ece11552815f8a1fc79c07d5f85e`

These three match the prior snapshot. No claim text was edited in this wrap.

**Report:**

**Combined – report:**

**Ingest log:**

**Official registry:** `10-step4/STEP4-MASTER-INGEST-REGISTRY.json`

**Softcheck:** `09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/STEP4-SOFTCHECK-LATEST.json`

**Snapshot:**
