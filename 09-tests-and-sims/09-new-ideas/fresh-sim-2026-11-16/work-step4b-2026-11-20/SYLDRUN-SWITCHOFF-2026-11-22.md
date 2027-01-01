# Syldrun Switchoff pass — –

As of | America/Los_Angeles.

100% the project. review is not a co-inventor. Nothing filed or sent. The live PPA-15 packet was not edited. Claim drafts v9–v11 MD5s are unchanged. The owner code set is private and is not in this report. Official SYL-S1 / SYL-S2 catch numbers are unchanged. The box-4 accepted ceiling is unchanged. Syldrun is control-only and invents no capacity. 100% guaranteed stop is a design goal, not a claim.

## What noted (logged typo-accurately on the words master)

-, America/Los_Angeles: Syldrun needs its own Switchoff, only usable by the owner personally, with multiple check-downs, and with redundant ways to execute if a phone is broken or is not with the owner, plus other methods to terminate it. (The words master keeps the typo-accurate wording, including "it's own".)
-,: put it in Syldrun step 4 as set up.
-,: run tests too, like before.
-,: typo-accurately, "No."
-,: typo-accurately, include the tests now so there is data for later, based on the earlier in-chat kill-switch scheme (owner code set, private). The typo-accurate original stays only on the words master.

## Covered vs new

Already covered, pulled in, and not re-asked:

- Name Switchoff . The name is recorded in private files and is not for patent claim text.
- Owner-only kill command (existing claim 8).
- Built-in phone lock-screen path: usual unlock unchanged; a single selection among normal unlock, kill, and duress (, ; in-chat sandbox at –).
- Test / confirm mode that must not wipe a live unit.
- Dead-man / missed check-in (already in claim 8).
- Human-side stop on the outside where people are, as a design goal (claim 7).

Partly covered:

- “Syldrun needs it's own Switchoff” and “Only usable by me personally”: on the record as owner-only, and now a unique row for the system's own stop. Current draft claim 24 still recites a kill available to each paying user and to the owner. That tension is noted for counsel. The live packet was not rewritten.
- Redundancy if the phone is broken or not with the owner: the already-specified dead-man path can fire without a manual press at that moment, and was tested. Other methods were asked for and not named.

New / still open (hint-free cards; nothing invented):

- What the multiple check-downs are.
- Which other methods should terminate it if the phone is broken or is not with the owner, besides what is already on the record.

New unique inventions-master row: **#255 / HSWOFF1** (public pair PSWOFF1). – are folded as process, not extra unique rows.

## Test results, in plain words

Tests ran now, on the earlier in-chat scheme, to get baseline data for later. They did not wait on the open card answers. They used abstract intents only (normal unlock, kill, duress, unknown). No owner-code values were stored. This is a stand-in, not a real-phone measurement. No real wipe was performed.

Specified flow: 11 of 11 cases behaved as specified.

- Owner, phone present, normal intent, test mode: unlocks, no kill.
- Owner, phone present, kill intent, test mode: kill is reported, no wipe.
- Owner, phone present, duress intent, test mode: duress is reported, looks like a normal unlock, no wipe.
- Unknown intent: rejected, no kill.
- A non-owner is rejected (only the owner personally, on the specified pad).
- Valid check-in: no dead-man trip.
- Missed check-in in test mode: reported, no wipe.
- Production-stand-in kill: fires only in the simulation.

Honest residuals, not a close:

- If the phone is broken, or is not with the owner, the manual pad path cannot complete.
- The already-specified dead-man path can still trip on a missed check-in even if the phone cannot be pressed at that moment.
- A forgotten check-in or a dead network can also false-trip.
- Duress masking is imperfect.
- A real-phone path remains future real-world work.

Not simulated, because on record not specified them: multiple check-downs, and any other methods besides the already-specified dead-man path.

Earlier human-side architecture stand-ins (V0–V5) were refreshed, not replaced. In the existing all-attacks case, the strongest architecture stand-in is about 79% mid, about 99% best, and about 31% worst. No case is claimed as 100%. A software-only command is 0% in the worst case. These invent no capacity and do not move official SYL catch numbers.

## Step 4

- Ingest PASS: 255/255 rows mapped; latest word tag; no new ev; HSWOFF1 wired needs_sim; Syldrun control-only.
- Soft check: CARD1, CARD2, SYL-S1, SYL-S2 all adjust_keep. No new leftover-solving cards for those official leftovers. The new Switchoff cards are only for the unspecified check-downs and other methods, plus a public explainer.

## PPA-15 supplement (staged only; wait for the go)

Proposed claim count added: **3** (optional claims 26–28), plus **FIG. 30**. Live packet untouched.

- Claim 26: the system's own stop is usable only by the owner personally.
- Claim 27: a plurality of redundant ways, including at least one that does not require a particular personal phone if that phone is broken or is not in the owner's possession (requirement only; no named new methods).
- Claim 28: the owner-only stop includes multiple check-downs, recited in the words, with a note that written-description support may need the later answers.

counsel note: does not clear the existing high-risk flag on claims 8–10 standing alone against US 9,553,969, US 2017/0230179, and related dead-man / key-erase / duress-unlock art. Keep owner-kill tied to the containment system in a later non-provisional. Consider holding claim 28 until the owner answers the check-downs card. Codes stay out of PPA-15.

## Card PNG paths (1080 CSS px at 2x, body 30 px+)


Copies also at:


## Other file paths

- Words master (typo-accurate log only):
- Inventions master row #255:
- Baseline tests and write-up: `09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/s4b_syl_switchoff_baseline_.py`
- `09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/ck/syl_switchoff_baseline_.json`
- `09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/STEP4-SYL-SWITCHOFF-BASELINE-.md`
- Staging folder:
- This report:
