# Inputs and sources
- MOT17 training set (Milan et al., arXiv 1603.00831), first 600 frames of each of 7 sequences.
- YOLOX-S ONNX (Ge et al., arXiv 2107.08430).
- Reducto (Li et al., SIGCOMM 2020), simplified to its pixel-change filter. Glimpse (Chen et al., SenSys 2015), simplified to trigger plus optical-flow propagation.
- Refresh timer 2 s assumed. Scene log 4 entries and 30 percent tile match from the filing. CUSUM settings are my implementation.
- Supplementary clips are the public videos used in the first pass, at 10 frames per second.
