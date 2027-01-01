# SAFE-SUMMARY . Plain, no claim text.

All results are model-only and need bench tests. Nothing was filed or sent.

- **Against NVIDIA's TriAttention**, the combined CUDA approach comes out ahead on paper:
  - About 1.8 times less memory and about 1.18 times faster at no measurable accuracy loss.
  - About 3.3 times less memory and about 1.31 times faster if about 1 point of accuracy loss is allowed.
  - Up to about 4.5 times less memory with the divert tier, at about the same speed.
- **Most of that gain comes from public number-packing methods.** Against the best public stack, the clear edge is the divert mode, about 40% more memory saved, and it needs a bench test. Getting 3-bit packing to work with the catch-net (at least 83% of the loss recovered) is the clearest way to pull ahead further.
- **Rubik's-cube light-trap rooms:** they catch about half to over four-fifths of stray light. The best room is a capsule with a clear core, a mirror shell and a light funnel at the PIN catch point. Clear uncoated walls catch almost nothing. The energy recovered is tiny; the value is identification and keeping light out of neighbouring rooms.
- **Physically moving cubes** are too slow for anything per token. They fit only second-scale reconfiguration. Switched (virtual) doors do the data work, including KV compaction.
- **Shapes:**
  - Capsule is best for trapping light.
  - Hex / honeycomb / hex-capsule with a 15% hollow core is best for cooling.
  - Slot tunnels are best for coolant.
  - Hex rooms need about 10% fewer hops than cube rooms.
  - Cube is the only shape that can do Rubik turns.
  - All other options are kept as tiers.
