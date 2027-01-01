# #17 + #18 pipe protection and sensing (JX-PPA-046) RUNS, Dec 10, 2026

Run Thursday, Dec 10, 2026, after (America/Los_Angeles). Script:../packet-B2-runs/runs_b2.py; numbers:../packet-B2-runs/RUNS-B2.json; drawings and PDFs:../packet-B2-runs/b2_build.py; checks:../packet-B2-runs/leak_audit_b2.py. Labels: PUBLIC (cited, not rounded), DERIVED, MODELED, ASSUMED. Nothing was built or measured. the project is the sole inventor; the AI assistant is not a co-inventor.

## Walks from where the owner started
The owner started at tiny pins using the water and waste electrons, reversible to make a barrier; anodes or diodes under a protective layer; cheap inflatable liners that stick and later flush out; rods to the side with DC or AC (Dec 7, 1:30-); and paired electric-lead and magnetic-coil sensing for the city-center pipes and pipes in general .
- **Bare-steel current (DERIVED from PUBLIC 2 mA/ft2):** 0.0215278 A per m2.
- **Pin life walk, 5 / 20 / 50 / 100 g (DERIVED):** see RUNS-B2.json pin_life_years; e.g. 20 g zinc 0.07823 y bare, 0.7823 y coated; 20 g Al Type I 0.2991 y bare, 2.9907 y coated.
- **Reach of one pin (MODELED):** worst zinc: spacing 0.00499 m; worst Mg standard: spacing 0.02801 m; worst Mg high potential: spacing 0.03363 m; worst Al Type I: spacing 0.00499 m; mid zinc: spacing 0.03156 m; mid Mg standard: spacing 0.1772 m; mid Mg high potential: spacing 0.2127 m; mid Al Type I: spacing 0.03156 m; best zinc: spacing 0.08642 m; best Mg standard: spacing 0.4852 m; best Mg high potential: spacing 0.5825 m; best Al Type I: spacing 0.08642 m.
- **Liner life (DERIVED):** 0.1 kg/m2 zinc: 0.39113 y; 0.1 kg/m2 Al Type I: 1.4953 y; 0.1 kg/m2 Mg standard: 0.58412 y; 0.3 kg/m2 zinc: 1.1734 y; 0.3 kg/m2 Al Type I: 4.486 y; 0.3 kg/m2 Mg standard: 1.7524 y; 0.6 kg/m2 zinc: 2.3468 y; 0.6 kg/m2 Al Type I: 8.9721 y; 0.6 kg/m2 Mg standard: 3.5047 y; 1 kg/m2 zinc: 3.9113 y; 1 kg/m2 Al Type I: 14.953 y; 1 kg/m2 Mg standard: 5.8412 y.
- **Coil field (DERIVED):** 10 mA at r 0.1 m: 20 nT; 10 mA at r 0.2 m: 10 nT; 100 mA at r 0.1 m: 200 nT; 100 mA at r 0.2 m: 100 nT; 1000 mA at r 0.1 m: 2000 nT; 1000 mA at r 0.2 m: 1000 nT. Lead voltage (ASSUMED steel 1.6e-7 ohm m): 0.01 A pipe current: 0.42441 uV/m; 0.1 A pipe current: 4.2441 uV/m; 1 A pipe current: 42.441 uV/m.
- **Wall loss to resistance rise (DERIVED):** 5 % 0.05263, 10 % 0.1111, 20 % 0.25, 30 % 0.42857.

## Cross-combinations (filed 34, batch 1, batch 2; sealed items excluded)
| Combo | Link | Result | In the packet |
|---|---|---|---|
| #17 x #18 | same pipes | coil and leads read pin current and wall loss; insulating liner makes a flow section | claims 1, 9, 15 |
| #17/#18 x PN-8E2 64/209,410 and PPA-19 64/209,179 (filed) | the inspection and work units | units place pins and liners and read sensors | claim 11; P3 |
| #17/#18 x PN-8D 64/209,407 (filed) | gravity and aqueduct plumbing loops | host for P4 | 6.7 |
| #17/#18 x #20 gravity | drop lines | flow section measures drop-line mass | JX-PPA-047 claim 9 |
| #17/#18 x #14 hubs | waste-water lines into hubs | host only | not claimed here |
| #17/#18 x #383, #382, #386, PN-9C | none direct | not computed | not added |

## Six tiers
| Tier | Pick | Performance | Cost index | Custom parts | Max import reliance | C/M/P |
|---|---|---|---|---|---|---|
| 1 cheapest-best | magnesium HP pins; no liner; no sensing | 0.2127 | 1 | 1 | 75 % | C |
| 2 cheapest-fastest | magnesium HP pins; no liner; no sensing | 0.2127 | 1 | 1 | 75 % | C |
| 3 cheapest-fastest-best | magnesium HP pins; no liner; no sensing | 0.2127 | 1 | 1 | 75 % | C |
| 4 cheapest-best U.S. supply | magnesium HP pins; no liner; no sensing | 0.2127 | 1 | 1 | 75 % | C |
| 5 cheapest-fastest U.S. supply | aluminum pins; no liner; no sensing | 0.0316 | 1 | 1 | 60 % | C |
| 6 cheapest-fastest-best U.S. supply | magnesium HP pins; no liner; no sensing | 0.2127 | 1 | 1 | 75 % | C |
| ceiling (performance only) | impressed-current rods; inflatable zinc-bearing liner; paired leads + coil | 0.9572 | 7 | 4 | 100 % | P |

Grid: 32 configurations. Basis: performance = mid-case pin spacing (m, MODELED) x (1 + 0.5 liner) x (1 + sensing weight); impressed rods ASSUMED 1.5 x Mg HP reach; all weights ASSUMED.

**Presented in C, M, P order:**
- C (Commercial): cheapest-best, cheapest-fastest, cheapest-fastest-best, cheapest-best U.S. supply, cheapest-fastest U.S. supply, cheapest-fastest-best U.S. supply
- M (second of the c m p tiers; its hosts stay held for counsel and none is described): no tier pick lands here; the spec grade list names its M or P parts
- P (Private / top grade): ceiling (performance only)

## Leftovers to watch (exact gaps, kept, not tossed)
- Magnetic field from the pins (the words): no published mechanism found by which a static field stops corrosion in protection practice; protection here is by current. Gap: untested; recheck with any new data.
- Reverse the pins to make a barrier: used as barrier mode with a diode. The other reading (reversed polarity) would make the pipe anodic and corrode it, so it is not used. Gap: the intended meaning not confirmed; the run fills barrier mode, so not a card.
- Charges caught and held from natural processes: modeled as galvanic current; no charge storage is claimed.
- AC on the rods: used for sensing only; AC for protection is not supported (AC corrosion risk).
- Reach model inputs ASSUMED; half the driving voltage at the pin ASSUMED.
- Steel resistivity 1.6e-7 ohm m ASSUMED.
- Drinking-water approval of a zinc-bearing liner (NSF/ANSI 61 or the local rule) not checked.
- Breakdown rate of the liner tube materials named (PVA, PLA, PHA) in pipe flow: no source read; not claimed.
- Pressure rating with pins through the wall: not run.

## Card questions
None. The run fills every required part from the words and published protection practice.
## Checks
- Dash scan (em, en, figure dash, minus sign) of every file in the packet: see FINISH line at the end; must be 0 outside the official USPTO form.
- 7-word overlap scan of the spec text and drawing text against 122 sealed, private and trade-secret roots (2,038 files; the root list is in ../packet-B2-runs/leak_audit_b2.py): 0 hits. Positive control in ../packet-B2-runs/CONTROL.txt.
- 7-word overlap scan against (to catch verbatim quotes of the notes; line 512 skipped and never read out): 0 hits after paraphrasing four phrases.
- Term scan of the spec and drawings for the sealed and held word list (build_common.LEAK plus the extra list in leak_audit_b2.py): 0 hits (the only hits of the space-host word are inside the word spaced).
