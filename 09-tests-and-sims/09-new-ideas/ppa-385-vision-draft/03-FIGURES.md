# FIGURE LIST AND BLOCK-DIAGRAM DESCRIPTIONS (draft, not filed)

All figures are simple labelled boxes with arrows. Drawings to be prepared after counsel review.

**FIG. 1 — plug-in system 100.** Visual input 110 → change-detection stage 120 → frame-selection stage 130 → perception module 160 (contains perception model 140) → safeguard stage 170 → control layer 150. A two-way arrow between control layer 150 and perception module 160 labelled "request / scene representation".

**FIG. 2 — built-in system 200.** One large box, control layer 150, containing in order: visual input 110, stages 120 and 130, perception model 140, safeguard stage 170, and the reasoning/action part of the control layer.

**FIG. 3 — change detection and selection.** Incoming frames and retained reference 121 enter change-detection stage 120, which outputs change measure 122 to frame-selection stage 130. Stage 130 has two outputs: "below criterion: hold scene representation" and "meets criterion: forward changed frames or regions". A box "refresh timer" feeds 130. A box "criterion set by control layer" feeds 130.

**FIG. 4 — safeguard stage 170.** Four boxes in parallel between the perception model and the control layer: privacy by design 171, no military use 172, deepfake safeguards 173, limited surveillance 174. All feed an AND gate 175 labelled "all active" controlling a gate 176 on the path to the control layer.

**FIG. 5 — flow chart.** S1 receive visual input → S2 compute change measure → decision "below criterion?" (yes: S3 hold, loop to S1; no: S4 select changed frames or regions) → S5 apply four safeguards → S6 update scene representation → S7 provide to control layer → S8 control layer acts → back to S1.

**FIG. 6 — deployment.** Three boxes: user's device; local computer; remote computing resources. Safeguard stage 170 drawn on the user side with an arrow "redacted selected frames only" to the remote box.
