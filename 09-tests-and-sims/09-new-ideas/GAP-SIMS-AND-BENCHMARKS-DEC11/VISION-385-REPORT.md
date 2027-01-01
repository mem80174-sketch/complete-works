# #385 AI VISION (CHANGE-DRIVEN SELECTION OF WHAT A VISION MODEL SEES) - bandwidth, latency, compute, detection quality, informal prior-art check, and world-best benchmark

Run: Fri Dec 11, 2026, PT (America/Los_Angeles). Public physics and published figures only. No claim work and no claim text. Nothing was built, bench-tested, filed, sent or posted. Existing packets and master files were read only.
Tags: [PUBLISHED] = figure printed by a source named below; [DERIVED] = arithmetic on published relations; [MODELED] = output of the sim in this folder; [ASSUMED] = input chosen for a sweep. No measured or published value is rounded; computed values are printed to 5 significant digits (full values are in results/).
Scripts: sims/vision_385_sim.py and sims/vision_385_calib_check.py. Numbers: results/vision_385_results.json and results/vision_385_calibration_check.json. The sim compares a frame-difference gate, a tile-difference gate and an event-camera emulation, feeding a vision-language model only when a gate fires. Test frames are synthetic: 160x90 gray frames, Gaussian noise sigma 2.0 gray levels [ASSUMED], 6000 null and 800 trial samples per cell, reference averaged over 1 or 8 frames.

## 1. Findings in brief (hard limits first)

1. **Change-driven selection is public prior art.** Frame-difference token pruning, streaming video models that decide when to answer, and event cameras are all published (see section 7). Any value here is in a specific, tested combination, not in the idea of "only look when something changes".
2. **The false-alarm rate, not the detector, sets the token budget at low activity.** At duty 0.05 (an event present 5 percent of the time), 1 selected frame per second, a per-check false-alarm probability of 0.001 gives 3340.8 tokens/min, which is 0.096667 of a fixed 1 frame per second sampler at 576 tokens per frame (34,560 tokens/min [DERIVED]) [MODELED]. At 0.01 the same case costs 12672 tokens/min (0.36667 of fixed) because 18 false frames per minute are forwarded when checking at 30 Hz. At duty 0.15 and 0.001: 6796.8 tokens/min (0.19667 of fixed) [MODELED].
3. **Selecting more frames when active can cost more than the fixed sampler.** At duty 0.4, 5 selected frames per second and the full frame, tokens reach 70733 per minute, 2.0467 times fixed 1 fps [MODELED]. Savings need a low duty or cropping to tiles (tile share 0.25 or 0.05).
4. **A 15 percent event-camera threshold misses low-contrast objects.** With a log-intensity threshold of 0.15 the emulated event camera fired for 0.0025 of trials at 16 gray levels of contrast and area 0.002 of the frame, against 0.755 at threshold 0.05 [MODELED]; its false-alarm behaviour with background-noise events was calibrated to the same per-frame false-alarm target. Event cameras trade low-contrast sensitivity for speed and dynamic range.
5. **A fixed 1 fps sampler misses short events.** It misses 0.95, 0.9, 0.8 and 0.5 of events lasting 0.05, 0.1, 0.2 and 0.5 s; a 5 fps sampler misses 0.75 and 0.5 of the first two [MODELED]. A 30 Hz change check misses none of these when noise is ignored, which is the benefit of the gate.
6. **Global gain changes defeat a plain frame difference.** A 1 percent gain step shifts the mean by 1.28 gray levels, 156.04 noise standard deviations, so an uncompensated L1 gate alarms every time (also at 3, 10 and 20 percent). With median compensation the alarm rate equals the null rate (0.0006667 to 0.002 at nominal 0.001 [MODELED]).
7. **Latency is set by the model, not by the gate.** One selected frame through a 7B model costs 28.464 ms on one GPU at 0.30 utilization [MODELED: 381.2 GFLOPs vision tower + 8.064 TFLOPs prefill over 296.7 TFLOPs effective]. The frame-difference check costs about 1 in 45253 of one model frame per second [DERIVED]. A 30 fps camera adds up to 33.333 ms before the first check; an event pixel reacts in under 100 us at 1000 lux [PUBLISHED, Prophesee IMX636] and 15 us in the DVS128 [PUBLISHED, Lichtsteiner 2008].
8. **Event data is not always smaller.** An event stream at 32 bits per event is 0.021433 of raw 1080p30 RGB8 (1.492992 Gbit/s [DERIVED]) at 1 Mev/s and 22.719 times raw at the IMX636 peak of 1.06 Gev/s [PUBLISHED] [DERIVED]. It wins only when few pixels change.
9. **Calibration caveat.** The tile detector's realized false-alarm rate was 0.013675 at nominal 0.01 and 0.001575 at nominal 0.001 (global L1: 0.010325 and 0.001075) [MODELED]. Its detection numbers are slightly flattered by that excess and are not directly comparable at the same nominal level. An earlier draft that fitted a Gaussian to the maximum statistic gave 0.023075 and 0.006175 and was replaced.

## 2. Detection probability at false-alarm probability 0.001 per frame [MODELED]

Object area as a fraction of the frame and contrast in gray levels; noise sigma 2.0 [ASSUMED]; reference frames averaged: 1 or 8. DVS columns are event-camera emulation thresholds on log intensity.

| Reference frames | Area fraction | Contrast gray | L1 global | Tile max | DVS 0.05 | DVS 0.10 | DVS 0.15 | DVS 0.25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.002 | 8 | 0.045 | 0.98875 | 0.44625 | 0.00125 | 0 | 0.0025 |
| 1 | 0.002 | 16 | 0.56875 | 1 | 0.755 | 0.6975 | 0.0025 | 0 |
| 1 | 0.002 | 32 | 1 | 1 | 0.75375 | 0.78125 | 0.775 | 0.00125 |
| 1 | 0.002 | 64 | 1 | 1 | 0.7525 | 0.75625 | 0.75 | 0.76 |
| 1 | 0.005 | 8 | 0.6975 | 1 | 1 | 0.00125 | 0 | 0 |
| 1 | 0.005 | 16 | 1 | 1 | 1 | 1 | 0.0025 | 0.00125 |
| 1 | 0.005 | 32 | 1 | 1 | 1 | 1 | 1 | 0.0025 |
| 1 | 0.005 | 64 | 1 | 1 | 1 | 1 | 1 | 1 |
| 1 | 0.01 | 8 | 1 | 1 | 1 | 0.00125 | 0.0025 | 0 |
| 1 | 0.01 | 16 | 1 | 1 | 1 | 1 | 0.00125 | 0 |
| 1 | 0.01 | 32 | 1 | 1 | 1 | 1 | 1 | 0.0025 |
| 1 | 0.01 | 64 | 1 | 1 | 1 | 1 | 1 | 1 |
| 1 | 0.05 | 8 | 1 | 1 | 1 | 0.00125 | 0 | 0.00125 |
| 1 | 0.05 | 16 | 1 | 1 | 1 | 1 | 0 | 0.00125 |
| 1 | 0.05 | 32 | 1 | 1 | 1 | 1 | 1 | 0.00125 |
| 1 | 0.05 | 64 | 1 | 1 | 1 | 1 | 1 | 1 |
| 8 | 0.002 | 8 | 0.1275 | 1 | 0.57 | 0.00125 | 0.0025 | 0 |
| 8 | 0.002 | 16 | 0.9375 | 1 | 0.7475 | 0.75 | 0.0025 | 0.0025 |
| 8 | 0.002 | 32 | 1 | 1 | 0.74625 | 0.74875 | 0.73875 | 0 |
| 8 | 0.002 | 64 | 1 | 1 | 0.755 | 0.76375 | 0.7575 | 0.75625 |
| 8 | 0.005 | 8 | 0.9825 | 1 | 1 | 0.00375 | 0 | 0.00125 |
| 8 | 0.005 | 16 | 1 | 1 | 1 | 1 | 0 | 0.00125 |
| 8 | 0.005 | 32 | 1 | 1 | 1 | 1 | 1 | 0.00125 |
| 8 | 0.005 | 64 | 1 | 1 | 1 | 1 | 1 | 1 |
| 8 | 0.01 | 8 | 1 | 1 | 1 | 0 | 0 | 0.00125 |
| 8 | 0.01 | 16 | 1 | 1 | 1 | 1 | 0 | 0 |
| 8 | 0.01 | 32 | 1 | 1 | 1 | 1 | 1 | 0 |
| 8 | 0.01 | 64 | 1 | 1 | 1 | 1 | 1 | 1 |
| 8 | 0.05 | 8 | 1 | 1 | 1 | 0 | 0.00125 | 0 |
| 8 | 0.05 | 16 | 1 | 1 | 1 | 1 | 0.00125 | 0.00125 |
| 8 | 0.05 | 32 | 1 | 1 | 1 | 1 | 1 | 0 |
| 8 | 0.05 | 64 | 1 | 1 | 1 | 1 | 1 | 1 |

Analytic Gaussian whole-frame energy-detector reference for 160x90 (a different statistic from the simulated L1 global gate, so the two are not expected to match; it is a whole-frame detector with no localization): area 0.002 and contrast 8 gives 0.51004 at 0.01 and 0.23004 at 0.001 [DERIVED]. At 1280x720 and 1920x1080 the same small objects reach detection probability 1 at 0.001 (160x90 area 0.005 contrast 8: 0.99735) because noise averages over more pixels [DERIVED].

## 3. Tokens per minute for a selecting system [MODELED]

Fixed samplers [PUBLISHED token counts: LLaVA-1.5 576 per frame; Gemini 258 per frame high resolution and 66 low, 1 frame per second default]: fixed 1 fps at 576 is 34560 tokens/min; Gemini high 15480; Gemini low 3960; naive 30 fps at 576 is 1036800 [DERIVED].

| Per-check false-alarm | Duty | Selected fps when active | Tile share | Tokens per min | Ratio to fixed 1 fps | False frames per min |
|---|---|---|---|---|---|---|
| 0.01 | 0.02 | 1 | 1 | 11635 | 0.33667 | 18 |
| 0.001 | 0.02 | 1 | 1 | 2304 | 0.066667 | 1.8 |
| 0.01 | 0.02 | 1 | 0.25 | 3340.8 | 0.096667 | 18 |
| 0.001 | 0.02 | 1 | 0.25 | 1008 | 0.029167 | 1.8 |
| 0.01 | 0.02 | 1 | 0.05 | 1129 | 0.032667 | 18 |
| 0.001 | 0.02 | 1 | 0.05 | 662.4 | 0.019167 | 1.8 |
| 0.01 | 0.02 | 5 | 1 | 14400 | 0.41667 | 18 |
| 0.001 | 0.02 | 5 | 1 | 5068.8 | 0.14667 | 1.8 |
| 0.01 | 0.02 | 5 | 0.25 | 4032 | 0.11667 | 18 |
| 0.001 | 0.02 | 5 | 0.25 | 1699.2 | 0.049167 | 1.8 |
| 0.01 | 0.02 | 5 | 0.05 | 1267.2 | 0.036667 | 18 |
| 0.001 | 0.02 | 5 | 0.05 | 800.64 | 0.023167 | 1.8 |
| 0.01 | 0.05 | 1 | 1 | 12672 | 0.36667 | 18 |
| 0.001 | 0.05 | 1 | 1 | 3340.8 | 0.096667 | 1.8 |
| 0.01 | 0.05 | 1 | 0.25 | 3600 | 0.10417 | 18 |
| 0.001 | 0.05 | 1 | 0.25 | 1267.2 | 0.036667 | 1.8 |
| 0.01 | 0.05 | 1 | 0.05 | 1180.8 | 0.034167 | 18 |
| 0.001 | 0.05 | 1 | 0.05 | 714.24 | 0.020667 | 1.8 |
| 0.01 | 0.05 | 5 | 1 | 19584 | 0.56667 | 18 |
| 0.001 | 0.05 | 5 | 1 | 10253 | 0.29667 | 1.8 |
| 0.01 | 0.05 | 5 | 0.25 | 5328 | 0.15417 | 18 |
| 0.001 | 0.05 | 5 | 0.25 | 2995.2 | 0.086667 | 1.8 |
| 0.01 | 0.05 | 5 | 0.05 | 1526.4 | 0.044167 | 18 |
| 0.001 | 0.05 | 5 | 0.05 | 1059.8 | 0.030667 | 1.8 |
| 0.01 | 0.1 | 1 | 1 | 14400 | 0.41667 | 18 |
| 0.001 | 0.1 | 1 | 1 | 5068.8 | 0.14667 | 1.8 |
| 0.01 | 0.1 | 1 | 0.25 | 4032 | 0.11667 | 18 |
| 0.001 | 0.1 | 1 | 0.25 | 1699.2 | 0.049167 | 1.8 |
| 0.01 | 0.1 | 1 | 0.05 | 1267.2 | 0.036667 | 18 |
| 0.001 | 0.1 | 1 | 0.05 | 800.64 | 0.023167 | 1.8 |
| 0.01 | 0.1 | 5 | 1 | 28224 | 0.81667 | 18 |
| 0.001 | 0.1 | 5 | 1 | 18893 | 0.54667 | 1.8 |
| 0.01 | 0.1 | 5 | 0.25 | 7488 | 0.21667 | 18 |
| 0.001 | 0.1 | 5 | 0.25 | 5155.2 | 0.14917 | 1.8 |
| 0.01 | 0.1 | 5 | 0.05 | 1958.4 | 0.056667 | 18 |
| 0.001 | 0.1 | 5 | 0.05 | 1491.8 | 0.043167 | 1.8 |
| 0.01 | 0.15 | 1 | 1 | 16128 | 0.46667 | 18 |
| 0.001 | 0.15 | 1 | 1 | 6796.8 | 0.19667 | 1.8 |
| 0.01 | 0.15 | 1 | 0.25 | 4464 | 0.12917 | 18 |
| 0.001 | 0.15 | 1 | 0.25 | 2131.2 | 0.061667 | 1.8 |
| 0.01 | 0.15 | 1 | 0.05 | 1353.6 | 0.039167 | 18 |
| 0.001 | 0.15 | 1 | 0.05 | 887.04 | 0.025667 | 1.8 |
| 0.01 | 0.15 | 5 | 1 | 36864 | 1.0667 | 18 |
| 0.001 | 0.15 | 5 | 1 | 27533 | 0.79667 | 1.8 |
| 0.01 | 0.15 | 5 | 0.25 | 9648 | 0.27917 | 18 |
| 0.001 | 0.15 | 5 | 0.25 | 7315.2 | 0.21167 | 1.8 |
| 0.01 | 0.15 | 5 | 0.05 | 2390.4 | 0.069167 | 18 |
| 0.001 | 0.15 | 5 | 0.05 | 1923.8 | 0.055667 | 1.8 |
| 0.01 | 0.4 | 1 | 1 | 24768 | 0.71667 | 18 |
| 0.001 | 0.4 | 1 | 1 | 15437 | 0.44667 | 1.8 |
| 0.01 | 0.4 | 1 | 0.25 | 6624 | 0.19167 | 18 |
| 0.001 | 0.4 | 1 | 0.25 | 4291.2 | 0.12417 | 1.8 |
| 0.01 | 0.4 | 1 | 0.05 | 1785.6 | 0.051667 | 18 |
| 0.001 | 0.4 | 1 | 0.05 | 1319 | 0.038167 | 1.8 |
| 0.01 | 0.4 | 5 | 1 | 80064 | 2.3167 | 18 |
| 0.001 | 0.4 | 5 | 1 | 70733 | 2.0467 | 1.8 |
| 0.01 | 0.4 | 5 | 0.25 | 20448 | 0.59167 | 18 |
| 0.001 | 0.4 | 5 | 0.25 | 18115 | 0.52417 | 1.8 |
| 0.01 | 0.4 | 5 | 0.05 | 4550.4 | 0.13167 | 18 |
| 0.001 | 0.4 | 5 | 0.05 | 4083.8 | 0.11817 | 1.8 |
| 0.01 | 1 | 1 | 1 | 45504 | 1.3167 | 18 |
| 0.001 | 1 | 1 | 1 | 36173 | 1.0467 | 1.8 |
| 0.01 | 1 | 1 | 0.25 | 11808 | 0.34167 | 18 |
| 0.001 | 1 | 1 | 0.25 | 9475.2 | 0.27417 | 1.8 |
| 0.01 | 1 | 1 | 0.05 | 2822.4 | 0.081667 | 18 |
| 0.001 | 1 | 1 | 0.05 | 2355.8 | 0.068167 | 1.8 |
| 0.01 | 1 | 5 | 1 | 183744 | 5.3167 | 18 |
| 0.001 | 1 | 5 | 1 | 174410 | 5.0467 | 1.8 |
| 0.01 | 1 | 5 | 0.25 | 46368 | 1.3417 | 18 |
| 0.001 | 1 | 5 | 0.25 | 44035 | 1.2742 | 1.8 |
| 0.01 | 1 | 5 | 0.05 | 9734.4 | 0.28167 | 18 |
| 0.001 | 1 | 5 | 0.05 | 9267.8 | 0.26817 | 1.8 |

Bandwidth forwarded as a share of the raw stream when only a share of the frames is active and only a share of each frame is cropped [DERIVED]:

| Duty | Tile share | Forwarded over raw | Reduction factor |
|---|---|---|---|
| 0.05 | 1 | 0.05 | 20 |
| 0.05 | 0.25 | 0.0125 | 80 |
| 0.05 | 0.05 | 0.0025 | 400 |
| 0.15 | 1 | 0.15 | 6.6667 |
| 0.15 | 0.25 | 0.0375 | 26.667 |
| 0.15 | 0.05 | 0.0075 | 133.33 |
| 0.4 | 1 | 0.4 | 2.5 |
| 0.4 | 0.25 | 0.1 | 10 |
| 0.4 | 0.05 | 0.02 | 50 |

## 4. Compute and latency [MODELED unless tagged]

| Item | Value | Tag |
|---|---|---|
| Vision tower ViT-L/14 at 336 px | 381.22 GFLOPs | [DERIVED] |
| 7B language-model prefill of 576 tokens | 8.064 TFLOPs | [DERIVED] |
| H100 dense BF16 | 989 TFLOPS | [PUBLISHED] |
| Utilization | 0.30 | [ASSUMED] |
| Effective throughput | 296.7 TFLOPS | [DERIVED] |
| Latency per selected frame | 28.464 ms (vision tower alone 1.2849 ms) | [MODELED] |
| Frame-difference ops at 1080p30, 3 ops per pixel | 186624000 ops/s | [DERIVED] |
| Event pixel latency, IMX636 at 1000 lux | under 100 us | [PUBLISHED] |
| Event pixel latency, DVS128 | 15 us | [PUBLISHED] |

## 5. Data rates [DERIVED]

Raw 1080p30 RGB8 is 1.493 Gbit/s. Event stream at 32 bits per event: 0.1 Mev/s is 3.2 Mbit/s (0.0021433 of raw), 1 Mev/s 32 Mbit/s, 10 Mev/s 320 Mbit/s, 100 Mev/s 3.2 Gbit/s, 1.06 Gev/s 33.92 Gbit/s (22.719 times raw).

## 6. World-best benchmark for this niche (published bars, comparison words only)

| Bar | Published figure | Source | Level | Modeled here vs the bar |
|---|---|---|---|---|
| Event camera latency | under 100 us at 1000 lux; peak 1.06 Gev/s; resolution 1280x720; pixel 4.86 um | Prophesee IMX636 / Sony | listing | different niche (sensor, not a selector); the modeled gate runs at frame rate, 33.333 ms worst case at 30 fps |
| Event camera, first demonstrations | 15 us latency, 120 dB dynamic range | Lichtsteiner et al. 2008 (DVS128) | listing | different niche |
| Fixed-rate video model input | 1 frame per second, 258 or 66 tokens per frame | Google Gemini API documentation | listing | different niche (a fixed sampler); on a same-tokens-per-frame basis the modeled selector uses fewer tokens at duty 0.05 with 1 selected fps (0.09666666666666666 of fixed at 576 tokens per frame) and more at duty 0.4 with 5 selected fps full frame (2.0467 times fixed) |
| Token pruning for video models | training-free pruning using frame differences or token similarity | arXiv 2501.17391, 2411.05222, 2510.14624 | listing | matches in kind; this sim does not measure model accuracy |
| Streaming video model that decides when to speak | a model that learns to stay silent until needed | VideoLLM-online, arXiv 2406.11816 | listing | different niche (learned gate inside the model) |
| Event-camera review | applications and limits | PMC7915618 | listing | different niche |

## 7. Informal prior-art check (not a legal opinion, not a search)

Published work shows each element: frame-difference pruning for video language models (three arXiv entries above), learned or rule-based gating in streaming video models (VideoLLM-online), and hardware change detection (event cameras). The searched sources do not show the specific combination of gate statistics, calibrated false-alarm control, cropping to changed tiles, and the token accounting reported here, but the searches were listing-level and short. Treat the idea as crowded.

## 8. Not modeled, and leftovers to watch (exact gaps kept)

- Real camera noise, compression artifacts, rolling shutter, and moving cameras (all frames here are static-background synthetic).
- Model accuracy after cropping or skipping frames; only token counts and gate statistics were computed.
- Object tracking across gated frames and multi-object scenes.
- Near-miss kept: DVS 0.05 detected area 0.002 contrast 8 in 0.44625 of trials against 0.045 for the global gate at reference 1, and 0.57 against 0.1275 at reference 8; the tile gate reaches 0.98875, but with the realized false-alarm rate of 0.001575 noted above.
