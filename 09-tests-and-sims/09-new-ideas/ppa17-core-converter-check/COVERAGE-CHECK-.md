# CPU core / converter coverage check vs FILED text (//) — Tue Nov 24 2026, PT
Check only. Read-only on filed packets (10-filing-packet/PPA-*/ upload PDFs + ppa-16-packet). No numbers invented.

## Coverage (filed upload text)
| Item | Filed where | Verdict |
|---|---|---|
| #36 the "CPU core" = optical CPU package around a core (HoldGate, TwinPath, towers, gating) | FS-A 64/205,038 claims 1-7 (claim 4 processor site + unequal-delay paths; claim 7 memory tower); FIG 1-56 incl. FIG 43 "Optical CPU package v2 — NOT a new processor core", FIG 30/34 towers, FIG 33 shutters/cycling element | YES (package). Written text thin; shutters, one-step-early gate, reroute/spare lanes, fan-space only in drawings or not at all = PARTIAL |
| A decode/execute core of the | none; FIG 43 itself says "no CPU core, instruction set, or pipeline of the was in the files" | NO — and no the-words exist to file (CPU-FINDING, 17 Nov) |
| The core in SerDes/DAC/ADC (#214) | FS-A [S06] | YES (spec only) |
| #138 hypervisor, #139 virtual cores, #140 hybrid on the core | FS-F [S02] virtual/digital cores boost converters only | NO / PARTIAL |
| #33 redesigned internal clock (optical timing ref, sun gear) | PPA-14 [0032] clock-and-gear for key mesh only | NO |
| #125 leave-on instead of clock-gating | PPA-14/15 idle rerouting (software) | PARTIAL |
| Converter itself: nested conversion core #238, prism/optics-lens converter #216, HoldGate-converter #197, prism-in-HoldGate #235 | FS-A [S02][S03], claims 27-29, FIG 71 | YES (structure) — no enabled mechanism of form change (the #220 "unsure how to actually make them change forms"); FS-C cl.49 "without a raised conversion-rate core" |
| #92 converter pair before/after gate + reinstater | not found | NO |
| #96 prism-converter pair (split to smaller colours, recombine) | FS-A [S03] prism converter, [S04] reverse prism refocus, cl.12 wavelength-split | PARTIAL (pair-around-gate not stated) |
| #242 new fibre medium (silk, mats) | FS-C [S05] | YES (spec) |
| #245 time crystals | none | NO |
| #247 silicon on store-feed/core/converter | FS-E [S02] | YES (spec) |
| #248 pin-periscope probe | FS-C [S05], claim 41, FIG 75 | YES |
| #250 radio for core/converter | FS-A [S06]; FS-E FIG 77 optional radio | YES (spec) |
| #251 ionizing | FS-A [S06]; FS-E claim 27 | YES |
| #252 semi core stack | FS-E [S02], claims 27-28, FIG 77 | YES |
| #253 dots per conversion step | FS-A [S05] | YES (spec) |
| #257 capsule degradation jumps/pins | FS-C [S08], claims 42-44, FIG 80 | YES |
| #186-#237 others | FS-A S01-S06 cl.26-34; FS-B S02 cl.27-28; FS-C S02-S07; FS-D S02 cl.20; FS-E S01; FS-F S02 cl.26-27; PPA-16 cl.33 | YES except: #194 artillery into SerDes/DAC/ADC (PARTIAL), #202 light attractor at joints (NO), #208 larger/more efficient converter (PARTIAL), #212/#215/#222 ADC minus analog / new analog front (PARTIAL: only piano-key analog stage + photodiode inputs) |

## New core/converter material since first filing (Nov 23-24)
Words master Nov 23-24 has no new core/converter rows. Only PPA-16 pieces (#258-#266, super cable carrying SerDes/DAC/ADC cl.33, rack links #266), all already FILED 64/205,358.
