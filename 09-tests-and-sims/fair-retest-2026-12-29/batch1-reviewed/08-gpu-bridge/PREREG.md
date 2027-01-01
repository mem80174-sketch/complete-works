# GPU bridge retest, written before running
The sealed zone matches program representations, so the encryption cost belongs to translating code, not necessarily to every data matrix. The later runtime does put every host-to-module transfer through encrypted staging.
Baseline: hardware-encrypted GPU transfer as in NVIDIA H100 confidential computing (published overheads are small for large models and larger for small ones).
Metric: overhead of staging when encryption runs at link rate.
Pass: overhead below the published confidential computing overhead.
Validation: AES-GCM round trip.
