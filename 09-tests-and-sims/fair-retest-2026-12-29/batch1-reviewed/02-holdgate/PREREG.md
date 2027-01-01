# HoldGate tensor engine check, written before running
The first pass measured the claimed benefit against standard exact accumulators. This check tests whether the area result depends on synthesis noise or on the 26-bit width.
Cases: 8-bit operands with the 22-bit width needed for the filing's 64-step chain, and 4-bit operands with 14 bits.
Each design is synthesized with three ABC settings; the median is reported.
Pass: HoldGate at least 10 percent smaller than the equal-width standard accumulator.
Validation: RTL outputs equal the exact integer sum.
