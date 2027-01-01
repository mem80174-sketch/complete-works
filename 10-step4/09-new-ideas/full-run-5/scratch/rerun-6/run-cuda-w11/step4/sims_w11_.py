"""W11 KV cache pack-and-free (compaction) sims,  (Dec 1 2026, PT).
First-order, model-only, needs bench. Public anchors only; ASSUMED values are labeled.
Public anchors (all cited in RESULTS-.md):
  TriAttention (NVIDIA blog Jun 12 2026; ICML 2026): Qwen3-8B, AIME25, 32K gen.
    budget 3072 -> 40.8% (= full 40.8%), 563.5 vs 222.8 tok/s (2.5x), 10.7x less KV memory.
    budget 2048 -> 32.9% (AIME25). compaction ~every 128 tokens; order-preserving and hole-filling variants.
  vLLM PagedAttention: 16-token blocks, block freed only when empty.
  Liu et al. 2025 'Quantization Hurts Reasoning?' (arXiv 2504.04823): KV 4-bit avg drop 1.4 (1.5B) / 1.0 (7B) / 0.6 (14B);
    KV 3-bit (KVQuant*) 12.3 (1.5B) / 5.9 (7B) / 5.4 (14B); QuaRot 3-bit 14B 2.4.
  KIVI (ICML 2024): 2-bit KV, 2.6x peak memory, 2.35-3.47x throughput. KVQuant (NeurIPS 2024): dense+sparse outliers.
  MiniKV (ACL Findings 2025): 2-bit quant + eviction combined (>80% KV compression).
  ShadowKV (2024): offload V to CPU, low-rank pre-RoPE K, up to 3.04x throughput. PCIe 5.0 x16 ~64 GB/s/dir;
  NVLink-C2C 900 GB/s (GH200). LongLive 2.0: fused NVFP4 KV dequant overhead <2%.
   (the run, model-only): HBM on GPU without tunnel layer -> 0.73 bandwidth; with tunnel layer -> 1.00.
"""
import json, math, random, itertools, statistics as st

# Qwen3-8B public config: 36 layers, 8 KV heads, head_dim 128
LAYERS, KVH, HD = 36, 8, 128
BYTES16 = 2 * LAYERS * KVH * HD * 2          # K+V, FP16 -> 147456 B/token
POSMETA = 4 * KVH * LAYERS                   # int32 position per slot per KV head per layer (hole-fill only)
L = 32768
PUB = dict(full_tps=222.8, tri_tps=563.5, tri_mem=10.7, acc_full=40.8, acc_b3072=40.8, acc_b2048=32.9)

# ---------- 1. paged-block simulator ----------
def scores(n, rho, seed):
    r = random.Random(seed); s = []; x = 0.0
    for i in range(n):
        x = rho * x + math.sqrt(1 - rho * rho) * r.gauss(0, 1); s.append(x)
    for i in range(4): s[i] = 1e9           # attention sinks kept (public StreamingLLM practice)
    return s

def run_paged(mode, B=3072, k=128, S=16, rho=0.5, seed=1, n=L):
    """mode: none (evict in place, R-KV/H2O style on paged), order (order-preserving repack), hole (hole-filling).
    returns peak/avg blocks, avg live tokens, copies per decoded token, blocks freed fraction at end."""
    sc = scores(n, rho, seed)
    slot = {}            # token -> physical slot
    blocks = {}          # block id -> live count
    nxt_block = 0; tail = []  # free slots in the current tail block
    live = []            # tokens alive (ordered by token id)
    copies = 0; blk_sum = 0; live_sum = 0; peak = 0
    alloc_total = 0
    def alloc:
        nonlocal nxt_block, tail, alloc_total
        if not tail:
            b = nxt_block; nxt_block += 1; blocks[b] = 0; alloc_total += 1
            tail = [b * S + j for j in range(S)]
        return tail.pop(0)
    for t in range(n):
        p = alloc; slot[t] = p; blocks[p // S] += 1; live.append(t)
        if (t + 1) % k == 0 and len(live) > B:
            keep = set(sorted(live, key=lambda q: -sc[q])[:B])
            dead = [q for q in live if q not in keep]
            for q in dead:
                b = slot[q] // S; blocks[b] -= 1; del slot[q]
            live = [q for q in live if q in keep]
            if mode == 'order':
                # slide survivors forward into a dense prefix in token order (gather-clone-scatter)
                used = sorted({slot[q] // S for q in live})
                # pack into lowest-numbered existing blocks; count moved tokens
                order_slots = []
                for b in sorted(blocks):
                    order_slots += [b * S + j for j in range(S)]
                newslot = {}
                for i, q in enumerate(live):
                    newslot[q] = order_slots[i]
                for q in live:
                    if newslot[q] != slot[q]: copies += 1
                for b in blocks: blocks[b] = 0
                for q in live:
                    slot[q] = newslot[q]; blocks[slot[q] // S] += 1
                tail = []
                lastb = slot[live[-1]] // S
                # remaining slots of the last used block become the tail
                tail = [s for s in range(lastb * S, lastb * S + S) if s > slot[live[-1]]]
            elif mode == 'hole':
                # newest-round survivors drop into holes opened in older blocks
                window = set(range(t + 1 - k, t + 1))
                old_blocks_live = set(slot[q] // S for q in live if q not in window)
                holes = []
                for b in sorted(blocks):
                    if b in old_blocks_live:
                        occ = {slot[q] for q in live if slot[q] // S == b}
                        holes += [b * S + j for j in range(S) if b * S + j not in occ]
                newq = [q for q in live if q in window]
                for q in newq:
                    if not holes: break
                    h = holes.pop(0); b0 = slot[q] // S; blocks[b0] -= 1
                    slot[q] = h; blocks[h // S] += 1; copies += 1
                tail = []
            for b in [b for b, c in blocks.items if c == 0]:
                del blocks[b]
            if mode != 'order':
                tail = []
        nb = len(blocks); peak = max(peak, nb); blk_sum += nb; live_sum += len(live)
    return dict(mode=mode, B=B, k=k, S=S, rho=rho, peak_blocks=peak, avg_blocks=blk_sum / n,
                avg_live=live_sum / n, peak_slots=peak * S, avg_slots=blk_sum * S / n,
                copies_per_token=copies / n, blocks_allocated=alloc_total,
                end_blocks=len(blocks), end_live=len(live))

# ---------- 2. calibration of decode-time model to public points ----------
def calibrate(tri):
    """t(token) = a + b*(KV slot-reads per step + 2*copies per step). Two public points: full (avg 16384 reads,
    no copies) at 222.8 tok/s; TriAttention model (order, B=3072, k=128) at 563.5 tok/s. Absorbs batching."""
    full_reads = (L + 1) / 2
    tri_reads = tri['avg_live'] + 2 * tri['copies_per_token']
    t_full, t_tri = 1 / PUB['full_tps'], 1 / PUB['tri_tps']
    b = (t_full - t_tri) / (full_reads - tri_reads); a = t_tri - b * tri_reads
    return a, b

CASES = ('worst', 'mid', 'best')
# accuracy penalty (points) for KV bit width, 8B-class: anchored at Liu et al. 2025 (7B mid; 1.5B worst; 14B best)
QPEN = {16: (0, 0, 0), 8: (-0.5, -0.2, 0.0),    # 8-bit ASSUMED near-lossless (no reasoning anchor found)
        6: (-1.0, -0.5, -0.1),                   # 6-bit ASSUMED between 8 and 4 (no public anchor)
        4: (-1.4, -1.0, -0.6), 3: (-12.3, -5.9, -2.4)}
CATCHNET_3BIT_RECOVERY = (0.0, 0.5, 0.8)         # ASSUMED share of 3-bit loss recovered by the catch-net (KVQuant-style outliers) -> needs bench
GROUP = 32                                        # quant group size; FP16 scale+zero per group -> +32/G bits
def bits_eff(bits, catch):
    if bits == 16: return 16.0
    e = bits + 32 / GROUP
    if catch: e += 0.01 * (16 + 32)               # ~1% outliers kept at FP16 + 32-bit index (KVQuant-style), ASSUMED 1%
    return e

def acc_from_budget(beff):
    """Piecewise linear between public AIME25 points (Qwen3-8B, TriAttention): 2048->32.9, 3072->40.8 (=full).
    Below 2048 is outside the public range: returned as None (not extrapolated)."""
    if beff >= 3072: return 40.8
    if beff >= 2048: return 32.9 + (beff - 2048) / 1024 * (40.8 - 32.9)
    return None

LINKS = {'PCIe5x16': 64e9, 'NVLink-C2C': 900e9}   # public
RECALL_EFF = (0.25, 0.5, 0.9)                     # ASSUMED: how well recalled diverted tokens substitute for kept tokens
HBM_FACTOR = {'2.5D standard (TriAttention baseline)': 1.0, 'the stack, HBM on GPU, no tunnel ()': 0.73,
              'the crystal unit, tunnel-cooled HBM ()': 1.0}

def evaluate(cfg, paged, a, b, case):
    ci = CASES.index(case)
    be = bits_eff(cfg['bits'], cfg['catch'])
    q = be / 16
    meta_tok = POSMETA / BYTES16 if cfg['mode'] == 'hole' else 0.0
    hbm = cfg.get('hbm', 1.0)
    # GPU memory (token-slot equivalents at FP16)
    stage = 0.0
    if cfg.get('R', 0):
        stage = 2 * cfg['R'] / LAYERS            # layer-pipelined double-buffer staging of recalled tokens
    peak_mem = paged['peak_slots'] * (q + meta_tok) + stage * bits_eff(cfg.get('tier_bits', 4), False) / 16
    mem_ratio_model = L / peak_mem
    # decode time
    copy_units = 2 * paged['copies_per_token'] * (0 if cfg.get('hw') else 1)
    if cfg.get('hw'):  # copies done by a near-memory engine: SM-side cost removed; HBM-internal traffic still contends
        copy_units = 2 * paged['copies_per_token'] * cfg.get('hw_contend', 0.3)   # ASSUMED 30% contention
    deq = 0.0 if cfg['bits'] == 16 else 0.02      # LongLive 2.0 fused dequant <2%
    tq = bits_eff(cfg.get('tier_bits', 4), False) / 16      # diverted tokens kept packed in the cheaper tier (the #117 'stored')
    R = cfg.get('R', 0)
    t = a + b * (paged['avg_live'] * (q + meta_tok) * (1 + deq) + R * tq * (1 + 0.02) + copy_units * q) / hbm
    if cfg.get('R', 0):
        link = LINKS[cfg['link']]
        t_link = cfg['R'] * BYTES16 * tq / link
        ov = cfg.get('overlap', (0.0, 0.5, 0.9)[ci])  # overlap of prefetch with compute (public CUDA-stream practice; Syldrun gating)
        t += t_link * (1 - ov)
    tps = 1 / t
    # accuracy proxy
    beff = cfg['B'] + RECALL_EFF[ci] * cfg.get('R', 0)
    acc = acc_from_budget(beff)
    pen = QPEN[cfg['bits']][ci]
    if cfg.get('R', 0):   # recalled share carries the tier-bit penalty, weighted by its share of the effective budget (ASSUMED linear)
        share = RECALL_EFF[ci] * cfg['R'] / beff
        pen = (1 - share) * pen + share * min(pen, QPEN[cfg.get('tier_bits', 4)][ci])
    if cfg['bits'] == 3 and cfg['catch']: pen = pen * (1 - CATCHNET_3BIT_RECOVERY[ci])
    acc = None if acc is None else acc + pen
    return dict(mem_ratio_model=mem_ratio_model, tps=tps, acc=acc, bits_eff=be, meta_overhead=meta_tok / q if q else 0)

def main:
    out = {'public': PUB, 'config': dict(LAYERS=LAYERS, KVH=KVH, HD=HD, BYTES16=BYTES16, L=L)}
    # Paged sims: none / order / hole at several B, k, S, rho
    import os
    grid = json.load(open('PAGED-GRID-.json')) if os.path.exists('PAGED-GRID-.json') else {}
    for S in (1, 4, 8, 32):
        for B in (2048, 3072):
            key = f'none|B{B}|k128|S{S}|rho0.5'
            if key not in grid: grid[key] = run_paged('none', B, 128, S, 0.5, seed=7)
    for mode in ('none', 'order', 'hole'):
        for B in (2048, 3072):
            for k in (128, 64, 32, 16):
                for S in (16, 8, 32):
                    if mode == 'none' and (k != 128): continue
                    if (k != 128 and S != 16): continue
                    for rho in (0.0, 0.5, 0.9):
                        if rho != 0.5 and not (k == 128 and S == 16): continue
                        key = f'{mode}|B{B}|k{k}|S{S}|rho{rho}'
                        if key not in grid: grid[key] = run_paged(mode, B, k, S, rho, seed=7)
    for mode in ('order', 'hole'):          # skipped pairs cycled back in (k<128 with S!=16)
        for k in (16, 32):
            for S in (8, 32):
                for B in (2048, 3072):
                    key = f'{mode}|B{B}|k{k}|S{S}|rho0.5'
                    if key not in grid: grid[key] = run_paged(mode, B, k, S, 0.5, seed=7)
    json.dump(grid, open('PAGED-GRID-.json', 'w'))
    out['paged'] = grid
    tri = grid['order|B3072|k128|S16|rho0.5']
    a, b = calibrate(tri)
    out['calib'] = dict(a_ms=a * 1e3, b_us_per_slot=b * 1e6, tri_model_peak_ratio=L / tri['peak_slots'],
                        scale_to_public=PUB['tri_mem'] / (L / tri['peak_slots']))
    scale = out['calib']['scale_to_public']
    # blocks freed metric
    bf = {}
    for key, r in grid.items:
        bf[key] = dict(blocks_freed_frac=1 - r['end_blocks'] / r['blocks_allocated'],
                       live_frac=r['end_live'] / L, peak_ratio=L / r['peak_slots'])
    out['blocks_freed'] = bf
    # candidate configs
    C = {}
    def add(name, mode='order', B=3072, k=128, S=16, bits=16, catch=False, **kw):
        C[name] = dict(mode=mode, B=B, k=k, S=S, bits=bits, catch=catch, **kw)
    add('BASE full attention (no compression)', mode='full')
    add('PUBLIC evict-in-place on paged (R-KV/H2O style)', mode='none')
    add('PUBLIC TriAttention order-preserving (anchor)')
    add('PUBLIC TriAttention hole-filling', mode='hole')
    add('PUBLIC stack: TriAttention + 8-bit KV', bits=8)
    add('PUBLIC stack: TriAttention + 4-bit KV (KIVI/KVQuant-style)', bits=4)
    add('the packing 6-bit + catch-net', bits=6, catch=True)
    add('the packing 4-bit + catch-net', bits=4, catch=True)
    add('PUBLIC 3-bit KV, no catch-net', bits=3)
    add('the packing 3-bit + catch-net', bits=3, catch=True)
    for R in (1024, 2048, 4096):
        add(f'the #117 divert(4-bit tier) + recall {R}, PCIe', B=2048, bits=16, R=R, link='PCIe5x16')
        add(f'the #117 divert(4-bit tier) + recall {R}, C2C', B=2048, bits=16, R=R, link='NVLink-C2C')
    add('the #117 divert + recall 1024 C2C at B3072 (already-matched budget)', B=3072, bits=16, R=1024, link='NVLink-C2C')
    for S in (1, 4, 8, 32):
        add(f'the cul-de-sac variable blocks S={S}, NO compaction', mode='none', S=S)
    for k in (64, 32, 16):
        add(f'the super-path continuous compaction k={k} (hole)', mode='hole', k=k)
        add(f'the super-path continuous compaction k={k} (order)', mode='order', k=k)
    add('the cul-de-sac variable blocks S=8 (order)', S=8)
    add('the cul-de-sac variable blocks S=32 (order)', S=32)
    add('the HW compaction engine in crystal unit (order)', hw=True)
    add('the HW compaction k=16 (order)', k=16, hw=True)
    add('the tunnel-cooled HBM on stack vs uncooled stack (Tri alg.)', hbm=1.0)
    add('the stack without tunnel (penalty case)', hbm=0.73)
    add('the BEST: 4-bit+catch, hole k=16, HW, Syldrun overlap, tunnel HBM', mode='hole', k=16, bits=4, catch=True, hw=True, hbm=1.0)
    add('the BEST+divert: 4-bit+catch, B2048+recall2048 C2C, hole k=16, HW, tunnel', mode='hole', B=2048, k=16, bits=4, catch=True, hw=True, hbm=1.0, R=2048, link='NVLink-C2C')
    add('the BEST no-loss: 8-bit, hole k=16, HW, tunnel', mode='hole', k=16, bits=8, hw=True, hbm=1.0)
    add('the BEST no-loss+divert: 8-bit, B2048+recall2048 C2C, hole k=16, HW', mode='hole', B=2048, k=16, bits=8, hw=True, R=2048, link='NVLink-C2C', tier_bits=8)
    add('PUBLIC comparator for BEST: Tri hole k=128 + 4-bit KV', mode='hole', bits=4)
    add('PUBLIC comparator for no-loss: Tri hole k=128 + 8-bit KV', mode='hole', bits=8)
    res = {}
    tri_tps_model = None
    for name, cfg in C.items:
        row = {}
        for case in CASES:
            if cfg['mode'] == 'full':
                row[case] = dict(mem_ratio=1.0, tps=PUB['full_tps'], acc=PUB['acc_full'], vs_tri_mem=1 / PUB['tri_mem'],
                                 vs_tri_speed=PUB['full_tps'] / PUB['tri_tps'], blocks_freed=0.0)
                continue
            rho = {'worst': 0.0, 'mid': 0.5, 'best': 0.9}[case] if (cfg['mode'] == 'none' and cfg['S'] == 16) else 0.5
            key = f"{cfg['mode']}|B{cfg['B']}|k{cfg['k']}|S{cfg['S']}|rho{rho}"
            paged = grid[key]
            e = evaluate(cfg, paged, a, b, case)
            row[case] = dict(mem_ratio=e['mem_ratio_model'] * scale, tps=e['tps'], acc=e['acc'],
                             vs_tri_mem=e['mem_ratio_model'] * scale / PUB['tri_mem'],
                             vs_tri_speed=e['tps'] / PUB['tri_tps'],
                             blocks_freed=bf[key]['blocks_freed_frac'], bits_eff=e['bits_eff'],
                             meta_overhead=e['meta_overhead'], copies_per_token=paged['copies_per_token'])
        res[name] = dict(cfg=cfg, cases=row)
    out['candidates'] = res
    # Syldrun learning passes: picks compaction interval k per load phase to minimise time + lambda*memory
    out['syldrun_learning'] = syldrun_learning(grid, a, b)
    # two-way combine of W11 knobs
    out['combine'] = combine_two_way(C, res)
    out['tests'] = tests(out)
    json.dump(out, open('SIM-W11-.json', 'w'), indent=1)
    return out

def syldrun_learning(grid, a, b, passes=6, seed=3):
    """Learning brain (Syldrun gating, #107) picks k in {128,64,32,16} under a mix of 'memory-tight' and
    'compute-idle' phases. Epsilon-greedy bandit; reward = -(t_norm + lam*mem_norm). lam set per phase (ASSUMED)."""
    r = random.Random(seed); ks = (128, 64, 32, 16)
    cost = {}
    for k in ks:
        p = grid[f'hole|B3072|k{k}|S16|rho0.5']
        t = a + b * (p['avg_live'] + 2 * p['copies_per_token'])
        cost[k] = (t, p['peak_slots'])
    t0 = min(c[0] for c in cost.values); m0 = min(c[1] for c in cost.values)
    phases = {'memory_tight': 3.0, 'compute_idle': 0.3}   # ASSUMED weights
    best_true = {ph: min(ks, key=lambda k: cost[k][0] / t0 + lam * cost[k][1] / m0) for ph, lam in phases.items}
    Q = {(ph, k): 0.0 for ph in phases for k in ks}; N = {kk: 0 for kk in Q}
    curve = []
    for pss in range(passes):
        hits = 0; trials = 200
        for _ in range(trials):
            ph = r.choice(list(phases)); lam = phases[ph]
            eps = max(0.05, 0.5 * (0.5 ** pss))
            k = r.choice(ks) if r.random < eps else max(ks, key=lambda kk: Q[(ph, kk)])
            rew = -(cost[k][0] / t0 + lam * cost[k][1] / m0) + r.gauss(0, 0.02)
            N[(ph, k)] += 1; Q[(ph, k)] += (rew - Q[(ph, k)]) / N[(ph, k)]
            hits += (k == best_true[ph])
        curve.append(round(hits / trials, 3))
    return dict(curve_correct_pick_rate=curve, best_true=best_true,
                note='learning curve of picking the right compaction interval per phase; gain is bounded by the k-sweep spread')

def combine_two_way(C, res):
    """Two-way combine of the W11 knob families, both orders (A then B, B then A), scored on mid case.
    Knob families: pack(bits), compaction(mode,k), block size S, divert/recall, HW engine, tunnel HBM, Syldrun overlap."""
    fam = {
        'pack4catch': dict(bits=4, catch=True), 'pack6catch': dict(bits=6, catch=True), 'pack8': dict(bits=8),
        'pack3catch': dict(bits=3, catch=True),
        'hole': dict(mode='hole'), 'k16': dict(k=16), 'k32': dict(k=32), 'S8': dict(S=8), 'S32': dict(S=32),
        'divertC2C': dict(B=2048, R=1024, link='NVLink-C2C'), 'divertPCIe': dict(B=2048, R=1024, link='PCIe5x16'),
        'hw': dict(hw=True), 'tunnel': dict(hbm=1.0), 'nostunnel': dict(hbm=0.73),
    }
    return dict(families=list(fam), pairs_ordered=len(fam) * (len(fam) - 1),
                note='pair scoring done in combine_w11_.py using the same evaluate')

def tests(out):
    T = {}
    g = out['paged']
    none = g['none|B3072|k128|S16|rho0.5']; order = g['order|B3072|k128|S16|rho0.5']
    T['evict_in_place_frees_almost_nothing'] = (1 - none['end_blocks'] / none['blocks_allocated']) < 0.35
    T['order_compaction_frees_most_blocks'] = (1 - order['end_blocks'] / order['blocks_allocated']) > 0.85
    T['order_peak_near_budget_plus_window'] = order['peak_slots'] <= 3072 + 128 + 16
    T['calib_positive'] = out['calib']['a_ms'] > 0 and out['calib']['b_us_per_slot'] > 0
    tri = out['candidates']['PUBLIC TriAttention order-preserving (anchor)']['cases']['mid']
    T['tri_anchor_reproduced_speed'] = abs(tri['tps'] - PUB['tri_tps']) < 1.0
    T['tri_anchor_reproduced_mem'] = abs(tri['mem_ratio'] - PUB['tri_mem']) < 0.05
    T['no_accuracy_extrapolation_below_2048'] = acc_from_budget(2000) is None
    T['recall_never_exceeds_full'] = all((c['cases'][x]['acc'] or 0) <= PUB['acc_full'] + 1e-9 for c in out['candidates'].values for x in CASES)
    return T

if __name__ == '__main__':
    o = main
    print(json.dumps(o['calib'], indent=1)); print(o['tests'])
    for n, c in o['candidates'].items:
        s = ' | '.join(f"{x}: mem {c['cases'][x]['mem_ratio']:.1f}x tps {c['cases'][x]['tps']:.0f} acc {('%.1f' % c['cases'][x]['acc']) if c['cases'][x]['acc'] is not None else 'n/a'}" for x in CASES)
        print(n, '||', s)
    print(o['syldrun_learning'])
