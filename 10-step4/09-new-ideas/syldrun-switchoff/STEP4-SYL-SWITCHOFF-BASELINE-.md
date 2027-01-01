# Syldrun Switchoff — step-4 baseline tests (–)

As of | America/Los_Angeles. 100% the project. review is not a co-inventor. Nothing filed. No real wipe. The owner code set is private and is not in this file.

## What was tested, and why now

project typo-accurately asked (America/Los_Angeles) for Syldrun to have its own Switchoff, usable only by the owner personally, with multiple check-downs, and with redundant ways to execute if a phone is broken or is not with the owner, plus other methods to terminate it. asked to put it in Syldrun step 4 as set up. asked to run tests like before. typo-accurately was "No." typo-accurately directed that the tests be included now so there is data for later, using the earlier in-chat kill-switch scheme (owner code set, private).

These tests are a stand-in baseline for later. They do not wait on the open card answers. They do not invent the unspecified check-downs or the unnamed other methods. A real-phone path remains future real-world work. 100% guaranteed stop is a design goal, not a claim.

## Method, traced to the words

The method is the earlier in-chat owner-only lock-screen pad and dead-man path, not a newly invented scheme:

- (20 Nov 2026): a kill command solely the owner can give.
-: punch-in at screen unlock.
- / (20 Nov 2026, 2:11–): built in on the phone; usual unlock unchanged; a single selection among normal unlock, kill, and duress.
- – (20 Nov 2026, about 3:13–): the owner ran the safe sandbox of that pad, one intent at a time. The sandbox only printed a result and wrote a log line. It did not wipe, brick, or touch a real device. The owner also said the owner will need it on the phone so the owner can use it for real when or if need be.
- (20 Nov 2026): all the AI able to kill itself on human command, with a killswitch on the outside where people are (design goal).
- (22 Nov 2026): named it Switchoff. The name is recorded; it is not for patent claim text.

Tests use abstract intents only: normal unlock, kill, duress, and unknown. The owner code set stays private.

## Specified-flow results (11 of 11 cases behaved as specified)

These are pass/fail checks of the already-specified flow in a stand-in. They are not a 100% close and not a real-phone measurement.

1. Owner, phone present, normal intent, test mode — normal unlock, no kill. Pass.
2. Owner, phone present, kill intent, test mode — kill is reported, no wipe. Pass.
3. Owner, phone present, duress intent, test mode — duress is reported, it looks like a normal unlock, no wipe. Pass.
4. Owner, phone present, unknown intent — rejected, no kill. Pass.
5. A non-owner tries kill — rejected. Pass. This is the “only the owner personally” rule on the already-specified pad.
6. Owner, phone broken, manual kill intent — the manual pad path cannot complete. This is recorded as specified behavior, not a close. Pass as an honest residual.
7. Owner, phone not present, manual kill intent — same: manual pad path cannot complete. Pass as an honest residual.
8. Phone broken, missed check-in — the already-specified dead-man path can still trip in the stand-in. Pass for that path only. This is not a newly invented backup method.
9. A valid check-in — no dead-man trip. Pass.
10. Missed check-in in test mode — reported, no wipe. Pass.
11. Owner, phone present, kill intent, production stand-in — kill fires in the simulation only. Pass. A real production path was not run.

## Honest residuals (already on the record)

- The manual pad needs the phone. If the phone is broken or is not with the owner, that path cannot complete until the owner specifies other methods (open card).
- Test mode must never wipe a live unit.
- Duress must look like a normal unlock; masking is imperfect.
- A forgotten check-in or a dead network can false-trip a dead-man timer. An untested timer is a residual failure.
- 100% is a design goal, not a certainty.

## Not simulated (open; not invented)

- Multiple check-downs : requested for them and has not said what they are.
- Other methods to terminate when the phone is broken or is not with the owner: requested for them; no method beyond the already-specified dead-man path (and the general external human-side stop as a design goal) was named, so none was invented or simulated.

## Architecture stand-ins already on the record (reused, not replaced)

The earlier external human-side kill-switch architectures (V0 through V5) and the layered internal/external layouts were already tested. They were refreshed this pass. They are stand-in probabilities, not a claim of a guaranteed stop. In the existing all-attacks case, V5 mid success is about 79%, V5 best is about 99%, and V5 worst is about 31%. No case is claimed as 100%. A software-only command (V0) is 0% in the worst case. Adding independent human-side cutoff, dead-man, and redundant diverse cutoffs raises the stand-in; residual failure modes remain. Internal-only remains the weakest layout. These numbers do not close SYL-S1 or SYL-S2 catch leftovers and invent no capacity.

Machine-readable baseline: `ck/syl_switchoff_baseline_.json`.
