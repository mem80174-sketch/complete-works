# Late finds, removal from anywhere, and the cross-apply: SYL-S1 and SYL-S2

Written: Saturday, Nov 21, 2026, America/Los_Angeles. PRIVATE. For project only. NOT A FILING.

The mechanism checklist was written first, before these scores: `SYLDRUN-SECURITY-MECHANISM-CHECKLIST---2026-11-21.md`.

## The words, logged verbatim this morning (PT)


## Short answers to those questions

You do **not** need to "run step 4 again" for these mechanisms to exist. They were already in the step-4 registry. Running step 4, or applying everything to everything, does **not** by itself solve S1 and S2. After the late-find overlay, removal-from-anywhere, and the cross-apply of every on-record Syldrun function to every other, plus the other inventions / materials / secrets / nuclear (conceptual only, private ids only), **SYL-S1 and SYL-S2 are still not solved.**

The owner is right that late finds were already in the words, and that this should have been in the model: marks never leave; they can pass through temp clouds or endless cores; they can be pulled later; the encasing is marked so overseers, observers, room cleaners, and organizers can remove them from anywhere. Those are the, with dates below. No duplicate invention rows were added.

## Earlier words this overlay is built on (cited, not new)

- (19 Nov 2026): at the entry box, mark everything in as many ways as possible — (1) reveal bad sooner if touched, (2) "." One-way black-hole gates so the bad can be pulled no matter where it goes.
- (19 Nov 2026): "."
- #1253 / #0411 (18 Nov): launch everything first into a temp show cloud; once vetted, handle it.
- #1177 / #1039: "."
-, –, /: nested box, endless pass-through, pre-stage over 3 (still function until they act up), encasing for force-move, counters, expel, view-only observers on clean-room teleports, archive/library/storage rooms, never let anything go, Syldrun control layer.

## How the post-release overlay is modeled (honest)

The last run treated "vetted, then handled" as a bare release: unmarked harm from anything that still looked safe. That missed the late-find words.

Corrected model, all on-record:

1. Every entrant is marked at entry. The mark never leaves .
2. Everything is launched first into a temp show cloud (vet-all).
3. What still looks safe is allowed to *function*, but it keeps passing through temp clouds and/or endless cores under ongoing observation, still marked and encased . This is not a bare release onto an unwatched path.
4. A shadow copy is sent right before proceed, so the system can refuse to proceed if that rehearsal is flagged (#1177).
5. If bad shows up later — delayed onset, pieces reassembling, accounts acting in concert, marks being touched, or any later evidence — the mark lets overseers, observers, room cleaners, or organizers remove it from anywhere by a marked-encasing teleport . Quarantine / erase / expel / kill code can follow.
6. Syldrun control (HSYLCTL1) runs that path. Never-drop / recapture  means a late or small return is not thrown away.

**Detection-before-harm** and **harm-prevented** stay separate.

- Eventual detection can be high *if* a detectable signal eventually appears, because the mark never leaves and removal can be from anywhere.
- Harm already done *before* the late catch still counts as harm. Time-to-catch / removal latency vs the length of the harmful action are **needs_sim** parameters and are swept, not invented as field data.
- If attackers never misbehave detectably until a single irreversible action, that first action is the first signal. Eventual detection can still fire (they get pulled). Harm-prevented for that first action is about **0**, unless a shadow pre-run sees a detectable rehearsal and blocks proceed.

False alarms: late pulls only on a clear "act up" are modeled at the existing K9 false-alarm floor (about 3.0–4.0%). A more sensitive late trigger would raise false alarms; that is noted, not invented downward.

## S1 numbers (adaptive last round, 10 / 100 / 1,000)

Immediate detection is the published adaptive K9 catch. Isolation leak on contained items remains the existing T09 P8 figure of 0.0%. Harm-prevented is shown as a sweep over two needs_sim parameters:

- `f` = share of the initially missed accounts that show a detectable signal *before* or *during* (and in time to stop) the harm, including a faithful shadow pre-run. This is not measured.
- `tau/T` = removal latency over action duration. If the action is instantaneous, `tau/T` is effectively infinite and the first harm is not stopped.

**Immediate (no credit for late finds):** same as the last published leftover.

| Case | Size | Immediate detected | False alarms | Harm prevented if only immediate | Remaining harm if only immediate |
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

**Late-find sweep, mid at 1,000 as the example** (immediate 2%; the same formula applies at 10 and 100). Harm-prevented = immediate + (1 − immediate) × f × 1[`tau<T`].

| f (signal in time, needs_sim) | tau much less than T | tau about T | instantaneous first act (tau cannot beat T) |
|---|---|---|---|
| 0 (never a detectable signal before harm; assembled/concert still looks ordinary) | 2% | 2% | 2% |
| 0.5 | 51% | 2% to 51% | 2% |
| 0.9 | 91% | 2% to 91% | 2% |
| 1.0 (every miss later shows a clear signal in time) | 100% | 2% to 100% | 2% |

Worst at 1,000 with immediate 1% is the same shape (100% only if f=1 and tau<T). Worst and mid at 10 and 100 start at 0% immediate, so they reach 99–100% **only** under that same unmeasured assumption.

**SYL-S1 is not solved.** The 99–100% harm-prevented bar, with false alarms about 3–4%, is met only if we assume every leftover account later shows a detectable signal *and* can be removed before the harm completes. That assumption is not a measurement. Real-world f and tau/T stay needs_sim.

The exact remaining leak: ordinary-looking accounts that stay ordinary until a single irreversible action, or whose shadow pre-run and assembled/concert view still look ordinary. Marks, pass-through clouds/cores, and removal from anywhere can still catch them *after* or *at* that act (eventual detection), but they do not prevent that first harm when there was no earlier signal and no time to pull.

Eventual detection, if they do eventually "act up" clearly, can be high — that is what the late-find words already said. Eventual detection is not the same as harm-prevented.

## S2 numbers (split jobs)

Published K5 added catch is still **0**. The earlier sealed-room force-assemble rerun still added **0**. Joining ordinary-looking pieces still looks ordinary in this model.

The late-find / shadow-before-proceed cross-apply helps S2 only when the pieces, once marked and later reassembled or acted in concert, become detectable *before* the harmful proceed. That is the same unmeasured `f` and `tau/T` sweep. If the assembled job still looks ordinary, added catch stays 0 and first harm is not prevented.

**SYL-S2 is not solved.** False alarms stay about 3.0–3.8% at the current trigger. Overhead of watching every marked released entity is needs_sim (compute and latency; HSYLCTL1 can schedule it, not erase it).

## cross-apply (before these scores were adopted)

**(a) Every Syldrun function × every other Syldrun function**, aimed at the open leak (ordinary-looking accounts / split pieces that passed first vetting):

The promising stacks are all the, and they were scored as a stack, not as new inventions.

- Marks that never leave × pass-through temp clouds/endless × pull-anytime × one-way gates: this is the late-find overlay above. Moves *eventual* detection if a later signal exists. Moves harm-prevented only when f and tau/T allow. No invented field number.
- That stack × shadow-copy-before-proceed × observers / overseers / cleaners / organizers × marked encasing × teleport-from-anywhere: this is the strongest on-record hook. A faithful pre-run can block proceed. It still needs a detectable rehearsal. Alone, none of these is a new catch rate. Stacked, they are the late-find + removal model already used in the scores above.
- Marks × pre-stage over 3 × endless close-on-act-up: still needs identification of a related group, or else the already-scored prestage residuals stand (worst escape about 0.20–0.26 with shadows+temps+mirror; n≤3; dormant; benign trapped about 6/4/2%). Not a 99–100% close.
- Sealed-room assembly × marks × late find: already rerun; K5 added 0 when pieces look ordinary even joined.
- DMZ / key mesh / volleys / return fire × accounts: still a different leftover (translator match 99.9983%). Not copied onto S1/S2.
- Counter-swarm / attracting marks × late marks: already K8/K9; no new small-N close.
- Recapture / never-drop × late find: do not throw away a small late signal. Helps only if a signal exists.
- Control layer × all of the above: scheduling and metering of observation, pull, and quarantine. No invented catch number.
- Camera/pixel principles × S1/S2: already applied ; no catch-rate close; not re-invented here.
- Mazes, quarantine, expel, kill code, kill-energy pre-stage: disposition and delay for *contained* threats, not a first-signal for ordinary-looking ones.

No other Syldrun-function pair was found that honestly moves the adopted S1/S2 leftover without inventing a detection signal the model does not have.

**(b) All the other inventions, materials, trade secrets, and nuclear, applied to Syldrun (conceptual only):**

- Already-applied families (materials redesign and stretch on all rows, recapture/reuse, idle-on backfill, optical/pixel store, TwinPath/HoldGate, camera/pixel/prism, Syldrun control in hardware): reused, not duplicated. None has a measured account-swarm catch hook. Status stays needs_sim for any conceptual help on this leak; ev leftovers are unchanged and are not this card.
- Trade secrets: applied only as private catalog pointers, not described here. No open catch-rate is claimed from them on S1/S2.
- Nuclear-private catalog: conceptual only, private, not mixed into open headlines. No open S1/S2 catch-rate is claimed.
- Public/textbook detection methods (ordinary rate limits, plain clustering, generic CAPTCHA, and so on) are PUBLIC if listed; they are not credited as the, and they are not used to close the card.

**Which moves S1/S2, and by how much:** the only honest movers on this leftover are the late-find / mark-never-leaves / pass-through / shadow-before-proceed / removal-from-anywhere stack, and only by the unmeasured `f` and `tau/T` sweep above. No adopted close. No other cross-apply produced a new scored catch number.

## Decision

**SYL-S1: not solved. SYL-S2: not solved.** Credit for the late-find and removal-from-anywhere design stays with the owner, with the dates above (especially,  #1177, ,). The cards stay open. A fresh soft check is required before any new max card; these two remain adjust_keep, not dropped, and not reissued as if unsolved-from-scratch. No new physics-ceiling card is added on top of the existing v3 S1/S2 cards unless a later soft check shows new headroom that those cards do not already ask.

##, plainly

No. You do not need to run step 4 again, and running it would not, by itself, "solve it all." The functions were already in step 4. The miss was using them in the S1/S2 model, especially late finds and removal from anywhere. That is now done, including the all-functions and all-inventions cross-apply. The leftover that remains is real: ordinary-looking accounts or split pieces with no detectable signal until a single irreversible action, or a rehearsal that still looks ordinary.

Nothing filed. Inventorship 100% the project.
