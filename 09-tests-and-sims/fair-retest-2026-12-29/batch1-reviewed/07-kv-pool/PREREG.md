# Shared KV pool retest, written before running
Design as filed: hosts keep their own memory and hold read copies. The pool is extra shared memory reached through host ports. Common prefixes are stored once, prefill-to-decode handover changes ownership, blocks age toward colder tiers. Heat score uses access count, age and sharer count. Four latency classes with per-host credits.
Workload: Mooncake FAST25 conversation and toolagent traces (public), 512-token blocks.
Model: Llama-3-70B geometry, 80 layers, 8 KV heads, 128 dim, bf16: 327,680 bytes per token.
Setup: 16 hosts. Each host keeps a local prefix cache of 2,000 blocks. The shared pool is extra memory, the same size for every pooled design. Requests go round robin to hosts, or to the host with the longest local prefix (cache-aware routing) as a second case.
Comparisons at equal memory:
 A. local caches only (no pool)
 B. Mooncake/TraCT style shared pool with LRU eviction
 C. shared pool with LFU-aging (2Q style frequency aware) eviction
 D. Mode D heat score: (1+count)*(1+sharers)/(1+age)
 E. Mode D with a second, slower tier of equal capacity against a two-tier LRU baseline
Metric: share of input tokens served from cache, and time to first token computed as fetch time plus recompute time.
Pass: Mode D reduces time to first token by at least 10 percent against the best pooled baseline on both traces at the middle pool size.
Arbiter: simulate a shared link with decode reads (class 0), prefill writes and background tier moves. Compare FIFO, standard strict priority QoS, and Mode D weighted round robin with per-host credits. Pass: class 0 99th percentile latency at least 10 percent lower than standard priority QoS.
Mode B admission: use measured points from Patel et al. ASPLOS 2024 (20 percent power saved for at most 7 percent performance loss in inference; 22 percent for 10 percent in training). Compare full-power-only admission and the filing's low-clock option with a standard power-capping controller under the same budget.
Validation: infinite pool hit rate equals the count of previously seen blocks; KV bytes per token 327,680.
