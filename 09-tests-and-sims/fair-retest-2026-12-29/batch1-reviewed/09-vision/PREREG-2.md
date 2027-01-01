# Supplementary vision set, written before running this set
MOT17 has continuous pedestrian motion, which favors fixed sampling. To be fair to change-driven selection, a second set uses the public clips from the first pass, which include pauses and cuts.
Metric: agreement F1 at IoU 0.5 between held detections and the same detector run on every frame, over all COCO classes. This is fidelity to the full-rate model, not ground truth.
Same methods, budgets and pass mark as PREREG.md.
