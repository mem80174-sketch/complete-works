# — scorer fix, rerun, picks keyed gaps
PRIVATE.. The words: . Nothing filed or sent.

## 1. Scorer fix (hub-fair) and full rerun
| Measure | Before | After |
|---|---|---|
| Share of all top-10 lists taken by the 10 biggest hubs | 44.8% | 20.9% |
| Items with #317 in their top-10 | 69.8% | 44.6% |
| Average tag count of top-10 partners (catalog average 4.1) | 9.9 | 7.4 |

- Fix: the old score is divided by each item's average score (a "lift" correction), with a small shrink term so 1-tag items are not over-lifted. Tested shrink 0–2 and picked 0.2. Unit test T20 added. #317 is still the top hub, partly because it really is broad.
- Combine both ways: 1,618 items (324 rows, 160 picks), 2,616,306 pairs, 0 skipped; 43,486 old pairs revived. Private nuclear: 343,016 pairs, 0 skipped (counts only).

**New cross-wins that surfaced (the pieces only), simmed:**
- Carrier #324 × the tower dispenser #116 + container-as-rack #153 (rack-cassette bay): small spiders per hour at a 100 km hop, mid, 53.3 → 63.6 (50 km best: 114 → 169).
- Carrier #324 × pick #64 hex raft: a working 6-section raft 100 km offshore in ~3.6 h vs ~10.2 h by barge (mid).
- Pick #13 trunk arm (#262) as climber anti-fall: one wrap gives ~23x grip, so a 50 kg climber hangs on ~21 N at ~0 W. It beats fan stick on poles, beams, rebar and branches, but not on flat walls.

**New sealed choices:**
- #168 Pre-staged regional spider depots: response 104.8 → 14.8 h mid on the test loads.
- #169 Hover-drop wind gate: the airship loses ~13% of hours vs ~0.5% for rotors.

## 2. Picks #1–#72 keyed one by one
- 65 picks keyed (#28 and #34–#39 were never picks): 42 to library sims, 12 to earlier-run sims (cited, not yet ported), 11 rule or method items.
- Registry now 271 sims, all re-run with 0 errors; 25 tests OK; **needs_sim 0**.

## 3. gaps
- Searched the bot store.
- Recovered ("No screenlock ?") and logged it.
- and were already logged, so the earlier list was wrong for them.
- Still missing: 29 ids, plus 5 relay-only entries. The full list is in MISSING-WORDS-IDS-.md.
