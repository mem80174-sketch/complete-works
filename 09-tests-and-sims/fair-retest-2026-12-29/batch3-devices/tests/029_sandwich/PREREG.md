# Sandwiched lanes and Collatz folding, written before running
System: sandwiched fast, fractional and wide lanes; in-lane width sensing; inverse path balancing; Collatz scale folding.
Baselines: a standard 16-bit fixed-point or bfloat16 lane for fractional values; a pipelined mixed-precision unit that decodes width in parallel; a standard placer that puts the widest buses on the shortest routes at the same total wire length; plain binary scaling (mantissa plus exponent) for folding.
Pass: at least 10 percent lower energy or fewer bits than the matching standard.