# Tiny negative-exponent scaling and power jumps, written before running
System: signed mantissa below 1 with a signed exponent, renormalization, aligned addition, rescale at exit, and exponent jumps.
Baseline: IEEE-style floating point with the same mantissa and exponent widths, and a barrel shifter for scaling.
Metric: bits carried, multiplications needed, and cycles to rescale.
Pass: at least 10 percent fewer bits or cycles than floating point at equal precision.