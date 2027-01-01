# Inputs and sources
- Mooncake FAST25 conversation (12,031 requests) and toolagent (23,608 requests) traces, 512-token blocks (Qin et al., FAST 2025, arXiv 2407.00079).
- Llama-3-70B: 80 layers, 8 KV heads, head dim 128, bf16, 327,680 bytes per token.
- Recompute: 2 x 70e9 FLOP per token on 4 H100 at 989 TFLOPS each and 40 percent utilization (assumed).
- Pool link 64 GB/s (PCIe 5.0 or CXL x16). SSD tier 7 GB/s.
- 16 hosts (filing normal case), 2,000 local blocks per host (assumed).
- Baselines: Mooncake, LMCache (arXiv 2510.09665), TraCT CXL rack-scale KV cache (arXiv 2512.18194).
- Mode B: Patel et al., ASPLOS 2024, Characterizing Power Management Opportunities for LLMs in the Cloud (POLCA).
- Arbiter traffic mix and sizes are assumed.
