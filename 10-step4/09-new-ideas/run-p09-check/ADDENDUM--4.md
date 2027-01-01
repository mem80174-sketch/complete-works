# ADDENDUM- — P09 problem 1: fail-safe closed / open / both, with a kept-back store/reuse reserve

To: `RESULTS-.md` (unsafe-state still open after). The answer: (Sunday, November 29, 2026).
This file written the same afternoon PT. Nothing was filed, sent, or edited in claims, drafts, or the answers log.
Start checksums: protected 54/54, packets 132/132. End checksums in `CHECKSUMS-END-.txt`.
Sim registered: `LIB-latch_failsafe_reserve_` and four companions in STEP4-SIM-LIBRARY (`needs_sim=0`). CSV: `scratch/LATCH-FAILSAFE-RESERVE-.csv`. Tests: `T3421UFailsafeReserve` OK.

**Words-first.** The words master was grepped for Syldrun, CUDA, storing/reuse, backup power, latch, HoldGate, and before the sim was described. The verbatim:

[Chat quote omitted]

## 1. What is the answer vs what is an optional design choice

**the answer (do not reword as an optional idea):**

- Closed seems better (from what had been said). If the right safe state is open, the owner would .
- There would be backup power.
- The storing and reuse could be the emergency click-into-place.
- Syldrun could always save enough reuse , whichever tests say is best.

**optional design choices (labelled; not the invention; mechanism specifics only):**

- How the reserved energy is delivered to the latch (solenoid pulse, spring release, piezo, contact, etc.).
- The “pre-armed snap” row (a spring already cocked, reserve is only a release pulse).
- Treating big+small mid energy as 1.2 units (a small pilot trips a stored move of the large one).
- The “both (enough to click and then correct)” row as 2× reserve.
- The ladder type itself (unfiled PN-4 F6; noted “yes to all” at  — acceptance of an option, inventorship for counsel).

Closed / open / both, and every latch type below, are **kept as modes**. Nothing was pre-selected as the only mode.

## 2. Earlier words this sits on (not new inventions invented here)

- **Syldrun:** main point a better CUDA to replace CUDA, plus safety / protection as another side.: include things in Syldrun if they help with CUDA or safety.: brains / observers / workers on all hardware functions for efficiency. (hedged): Syldrun plus standard power-off for safety. Switchoff is the name for the owner kill switch — **named only**.
- **Storing / reuse:** absorb and reuse heat as an energy source (#0142 / early heat-reuse words); feed storage units (#0715, also “adding more latches”); capture and reuse heat (and later path words); “cooling channels and the reuse things”; cooling and heat reuse at the hottest things. is the first time the owner ties that store/reuse to an **emergency click** of a latch on power-off.
- **Latch / hold:** zero-hold bistable stays in its last state when power is cut (L1; filed PPA-17 claim 75). That is why a reserve click is needed if the last state is not the safe state.

## 3. Sim (model-only, ASSUMED inputs, bench test required)

Registered functions: `latch_failsafe_reserve_`, `latch_failsafe_modes_`, `syldrun_reserve_rule_consistency_`, `sealed_choices_` (none issued), `adopt_everywhere_`.

**ASSUMED inputs (flagged):**

- Switch energy E_sw worst / mid / best = **5 / 1 / 0.2 J** per unit actuation. Mid **1 J** is the same ASSUMED E_sw as L1, not a measured flood-gate.
- Store/reuse-to-click conversion η = **0.25 / 0.50 / 0.80**.
- Safety margin on the reserved energy = **2.0 / 1.5 / 1.2**.
- E_open = E_close (symmetric click) ASSUMED.
- Strips: n=8 from; each strip **0.25** of a full unit (ASSUMED, smaller pieces).
- For *needed reserve*, worst = largest joules (hardest case), best = smallest.

Reserve (J) = n_eff × E_unit × margin / η, times 1 for one emergency move, or 2 for the analysis “click and correct” sub-mode.

### Reserve needed, one emergency move (closed, open, and both-as-one-move are the same if E_open = E_close)

| Type | Whose idea / test | n_eff w/m/b | Reserve J worst / mid / best |
|---|---|---|---|
| snap-gate | test FoM winner; family | 1 / 1 / 1 | **40 / 3.0 / 0.30** |
| snap-gate, pre-armed spring | **optional design choice** (L4 spring + release pulse) | 1 / 1 / 1 | **1.6 / 0.15 / 0.015** |
| bistable | the / filed cl. 75; L1 stay-put | 1 / 1 / 1 | **40 / 3.0 / 0.30** |
| strips | /; n=8 | 8 / 8 / 8 | **80 / 6.0 / 0.60** |
| big+small |; seal winner | 2 / 1.2 / 1.2 | **80 / 3.6 / 0.36** |
| diverse pair | test option | 2 / 2 / 2 | **80 / 6.0 / 0.60** |
| same-shape pair | test option, kept as a lesser mode | 2 / 2 / 2 | **80 / 6.0 / 0.60** |
| 2-of-3 vote | test option (three bodies, not a double) | 3 / 2 / 2 | **120 / 6.0 / 0.60** |
| ladder | **optional design choice** (F6); / I2 | 3 / 3 / 2 | **120 / 9.0 / 0.60** |

“Both (enough to click and correct)” is **2×** those numbers (assistant model choice): bistable mid **6 J**, ladder mid **18 J**.

Headline (bistable, both as one move): **40 / 3.0 / 0.30 J** reserved. Mid 3 J is 1 J × 1.5 / 0.50. A 0.15 kJ/kg steel spring store (library `spring_store`, mid, itself a short-buffer figure) would cover that mid 3 J with a very small mass in the model — that is **not** a bench result and does not size a flood gate.

Backup power (the words) is modelled as a **second source** of the same reserved amount, not as a reason to keep less, and not as a lockable energy-isolating device.

## 4. Is “Syldrun always keep reserve” consistent with the Syldrun words?

**Yes as a requested safety-side rule; not as something already built, and not as a substitute for physical isolation.**

- It matches itself, (“Syldrun is Cuda and safety”), (safety is one of the other sides), (include things in Syldrun if they help with CUDA or safety), and (the owner would imagine Syldrun handles safety). It is not in conflict with the CUDA-replacement main point: that is the other side of the same thing.
- It was **not** found as an already-specified Syldrun feature in the earlier words (no prior “always save enough reuse for a latch click”). is hardware-function control for **efficiency**, not a fail-safe reserve rule.
- “Control layer” is still **not** the phrase (see ADDENDUM-.md). This rule is attributed to **Syldrun**, which is the name.
- Sealed names only: Switchoff (owner kill of Syldrun) is not treated here as the gate actuator. Other sealed lanes stay named only.

Consistency check in the library returns mid=1 (consistent as a requested rule, not a bench result).

## 5. Problems, not answers (do not treat as finished)

1. **OSHA 29 CFR 1910.147** still requires a physical **energy-isolating device** that can be locked in a safe position (breaker, disconnect, line valve, block, or similar), then verification and relief of stored energy. Push buttons, selector switches, and **control-circuit relays are not** energy-isolating devices. A Syldrun “always keep reserve” rule, backup power, and an emergency click are **not**, by themselves, LOTO. Link: https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.147
2. Fail-safe **direction** is still a set of modes: the owner leans closed, will pick open if that is the right state, and wants tests to decide “or both.” The card is not finished until the owner points the rule and the part for a given use (flood vs seal vs release may differ).
3. How this sits next to ’s optional hard-wired release-inhibit relay (not through the control layer) is still unreconciled.
4. Filed PPA-17 claim 75 already has a bistable latch moved by recaptured heat / light / flow / contact, a switching pulse, and (claim 80) releasing a local energy store in a pocket-trigger mode. That is a **related hook**, not the same sentence as “Syldrun always keeps a reuse reserve to click a gate closed or open on power loss.” Whether is new matter on the 18 filed packets is for counsel. No filing was edited.

P09 remains unfinished on the drawing-pointable part and on a single pointed unsafe-state rule. (double latch / shapes / placements) is in `ADDENDUM-.md` and is an open question, not a pick.

Sources: words master (and the Syldrun / reuse / latch tags above); L1 / L4;, I2; PPA-17 claims 75–84 and 80; ADDENDUM-.md; OSHA 1910.147; sims_.py.

---

## 8. addendum — “Syldrun controls everything it can,” and a fallback if it is not in the unit

The verbatim:

[Chat quote omitted]

**Words-first: where noted Syldrun controls everything it can.** The exact six words “controls everything it can” were not found before. The closest, and the one the owner is pretty sure noted, is **** (verbatim):

[Chat quote omitted]

That message is about the super cables / units, chambers or paths, vacuums, ionized air, and reuse of excess — the same family as energy paths and chambers. Related earlier words (not the same sentence): (“”); (“managing and adjusting all that and more”); (Syldrun “handles all of it” for hacks/bots); (hedged: Syldrun handles safety plus power-off); (“Syldrun is Cuda and safety”); (“Syldrun would execute the step”).

**What adds to the fail-safe rule (the, not an optional design choice):**

- When Syldrun **is** in the unit: it controls everything it can (including, in this thread, the latch fail-safe and the always-save-enough reserve).
- When Syldrun **is not** in the unit: use the method the owner already suggested — store enough energy so that when power goes out the latches are set **. “Mixed” is the word here for a mix of states, alongside closed and open; it stays a mode with “both” from. Tests still decide which is best. This fallback is the reserve-click path **without** a Syldrun instance on that unit.
- The reserve-energy sim in §§3–5 above is already registered (`LIB-latch_failsafe_reserve_`, needs_sim=0). It was not re-run. Mid bistable one-move reserve remains **3.0 J** (40 / 3.0 / 0.30 J worst/mid/best, ASSUMED). Closed, open, both/mixed stay modes.

**Still a problem, not an answer:** OSHA 1910.147 physical isolation is not met by Syldrun-when-present, or by a stored-energy click when Syldrun is absent. Backup power and a kept-back reserve are still not a lockable energy-isolating device. Mechanism of delivery remains an optional design choice, labelled in §1.

Setting of the latches themselves (sausage links and energy paths, and every other place they appear in the words) is in `ADDENDUM-.md`, updated for. No filing was edited.
