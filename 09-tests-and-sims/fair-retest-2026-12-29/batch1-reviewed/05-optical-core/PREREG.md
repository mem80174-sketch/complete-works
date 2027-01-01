# Color-coded optical processor core retest, written before running
Features: k-of-M color identifiers, optical broadcast of instructions, hold-until-change registers, shorter path for frequent instructions.
Coding: compare energy per bit when unlit channels are free (directly modulated sources) and when every channel carries a continuous laser (typical WDM). Baseline: binary with parity, SECDED, and binary with bus inversion. Also asymmetric errors where only lit channels drop out.
Broadcast: split transmitter and receiver energy. Electrical wire 200 aF/um (Miller, JLT 2017) at 0.8 V. Optical transmitter 0.78 pJ/bit (arXiv 2506.04820), receiver 1.2 pJ/bit (160 Gbit/s 3D receiver), and an optimistic 0.05 pJ/bit receiver.
Register: sweep the share of cycles in which the value changes, using gate-level toggles.
Fetch: frequent instructions on a short path compared with a standard instruction cache.
Pass: at least 10 percent lower energy per instruction bit than the best standard at equal reliability.
Validation: C(16,2)=120; wire energy 0.2 pF/mm * 0.64 / 2.
