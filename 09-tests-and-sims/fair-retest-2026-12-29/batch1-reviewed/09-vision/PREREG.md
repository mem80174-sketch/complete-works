# AI vision retest, written before running
Design tested: hold-until-change frame selection with refresh timer, plus the filed slow-creep cumulative-sum lane and shared scene log.
Data: MOT17 training sequences (public, human-labeled pedestrians), first 600 frames of each of the 7 sequences.
Detector: YOLOX-S ONNX (Megvii), person class, score 0.3, NMS 0.45.
Metric: F1 at IoU 0.5 against ground truth (class 1, flag 1, visibility >= 0.25) on every frame, holding the last computed detections between detector calls.
Budget: 20 percent and 10 percent of frames, matched per sequence within 5 percent by tuning each method's threshold on that sequence. All adaptive methods get the same tuning.
Methods:
- fixed rate
- hold-until-change (mean absolute difference to retained reference, refresh 2 s)
- hold-until-change with CUSUM slow lane (k 0.5, h 5 in noise units) and scene log (4 entries)
- Reducto-style adaptive (pixel difference to last processed frame, as published by Li et al. SIGCOMM 2020)
- Glimpse-style (trigger on frame difference plus optical-flow propagation of held boxes, Chen et al. SenSys 2015)
- cumulative motion sampling (process when accumulated consecutive-frame change reaches a budget)
- optical flow propagation on fixed rate
Pass: F1 at least 0.03 higher than the best established adaptive method at both budgets, averaged over sequences, and better on a majority of sequences.
Validation: full-rate detector F1 on each sequence; a budget of 100 percent must reproduce full-rate F1.
