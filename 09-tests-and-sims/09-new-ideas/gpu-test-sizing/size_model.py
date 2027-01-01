"""GPU test sizing model (). Every input is either QUOTE (cited in the plan), MEASURED (this box) or ASSUMED (flagged)."""
import json
# ---- rates (QUOTE: runpod.io/pricing, fetched Dec 1 2026) ----
SECURE, COMM, SXM, H200 = 2.89, 1.99, 4.39, 5.29
STOR_NET = 0.07   # $/GB/month network volume <1TB (docs.runpod.io/pods/pricing)
# ---- throughput inputs ----
HF_MS = 18.47            # QUOTE: HF generate(), Llama-3.1-8B bf16, H100 SXM, bs1, 2k ctx (ayushgarg70/llm-decode-profiling)
HARNESS_MS = 19.5        # MEASURED upper bound: our CPU bench 1075.6 s / 55,121 gen tokens (GSM8K, 1 config) incl. 0.5B forward
PER_PROC_MS = HF_MS + HARNESS_MS          # 38 ms/token/process (derived)
CONC = 3                 # ASSUMED effective concurrent processes sharing one GPU (4 launched; 25% loss)
DEC_TPS = CONC * 1000 / PER_PROC_MS       # ~78 tok/s aggregate; round down to 75 (conservative)
DEC_TPS = 75.0
PREFILL_TPS_8B = 5000.0  # ASSUMED: ~25% of 40%-MFU roofline (16 GFLOP/tok / (756 TFLOPS*0.4) = ~18.9K tok/s) for HF eager chunked prefill
def pf_factor(n):        # derived: attention FLOPs add 2*L*d*N per token (causal avg) on top of 2*8e9 linear (L=32,d=4096)
    return 1 + (2*32*4096*n) / 16e9
GSM_TOK = 300            # ASSUMED gen tokens/question (CPU bench: 55,121/200 = 276 on Qwen-0.5B; +10% for a chattier 8B)
RULER_OUT = 64           # ASSUMED output tokens per RULER item
LB_OUT = 100             # ASSUMED avg output tokens per LongBench item
LB_IN = 9100             # derived: 6,711 words x 1.35 tok/word (ASSUMED ratio)
def h(x): return x
def dec_h(tokens): return tokens / DEC_TPS / 3600
def pre_h(runs, ctx): return runs * ctx * pf_factor(ctx) / PREFILL_TPS_8B / 3600
def ruler(tasks, ex, lens, cfgs, label=''):
    runs_per_len = tasks*ex*cfgs
    pre = sum(pre_h(runs_per_len, L) for L in lens)
    dec = dec_h(runs_per_len*len(lens)*RULER_OUT)
    return dict(item=f'RULER-style {tasks} tasks x {ex} ex x lengths {lens} x {cfgs} configs {label}', runs=runs_per_len*len(lens), hours=pre+dec, prefill_h=pre, decode_h=dec)
tiers = {}
def stage(t, name, hours, note=''): tiers.setdefault(t, []).append(dict(stage=name, hours=round(hours,2), note=note))
# ---------------- MINIMAL ----------------
t='minimal'
stage(t,'S0 shakeout: port harness to GPU, smoke tests, measure real tok/s',4.0,'ASSUMED engineering/debug time on the pod')
stage(t,'S1 predictor traces + training on 8B (200 GSM8K-train gens + 100x16K-token traces)', dec_h(200*GSM_TOK)/3*1+pre_h(100,16000)+0.3, 'derived; GBM fit on pod CPU ~0.3 h assumed')
tok=16*1024*2*6; stage(t,'S2 wikitext-2 ppl: 16 windows x 1,024 tok x 6 policies x 2 settings', dec_h(tok), f'{tok:,} tokens')
tok=1319*4*GSM_TOK; stage(t,'S3 GSM8K full test set n=1,319 x 4 configs (full cache, evict-only, public query-aware, best learned/gap)', dec_h(tok), f'{tok:,} gen tokens')
r=ruler(4,50,[8192,32768],3); stage(t,'S4 '+r['item'],r['hours'],f"{r['runs']} runs; prefill {r['prefill_h']:.2f} h + decode {r['decode_h']:.2f} h")
# ---------------- RECOMMENDED ----------------
t='recommended'
stage(t,'S0 shakeout + pilot measurement (re-quote gate)',6.0,'ASSUMED')
stage(t,'S1 predictor traces + training on 8B (400 GSM8K-train gens + 200x16K traces)', dec_h(400*GSM_TOK)/3+pre_h(200,16000)+0.5,'derived')
tok=24*1024*8*4; stage(t,'S2 wikitext-2 ppl: 24 windows x 1,024 x 8 policies x 4 settings', dec_h(tok), f'{tok:,} tokens')
tok=1319*8*GSM_TOK; stage(t,'S3 GSM8K n=1,319 x 8 configs (full, evict-only, static, public query-aware, learned, hybrid, gap, gap+KV3)', dec_h(tok), f'{tok:,} gen tokens')
r=ruler(6,100,[8192,16384,32768],4); stage(t,'S4 '+r['item'],r['hours'],f"{r['runs']} runs; prefill {r['prefill_h']:.2f} h + decode {r['decode_h']:.2f} h")
# ---------------- FULL ----------------
t='full'
stage(t,'S0 shakeout + pilot (two model families)',10.0,'ASSUMED (8 h Llama + 2 h Qwen port)')
stage(t,'S1 predictor traces + training, Llama-8B (600 gens + 300x16K) and Qwen2.5-7B (400 gens)', dec_h(1000*GSM_TOK)/3+pre_h(300,16000)+1.0,'derived')
tok=40*1024*12*4; stage(t,'S2 wikitext-2 ppl Llama-8B: 40 windows x 1,024 x 12 policies x 4 settings', dec_h(tok), f'{tok:,} tokens')
tok=1319*12*GSM_TOK; stage(t,'S3a GSM8K Llama-8B n=1,319 x 12 configs (adds KV3 pairs, RRF)', dec_h(tok), f'{tok:,} gen tokens')
tok=1319*8*GSM_TOK; stage(t,'S3b GSM8K Qwen2.5-7B-Instruct n=1,319 x 8 configs (second model family)', dec_h(tok), f'{tok:,} gen tokens')
r=ruler(8,100,[4096,8192,16384,32768],4); stage(t,'S4 '+r['item'],r['hours'],f"{r['runs']} runs; prefill {r['prefill_h']:.2f} h + decode {r['decode_h']:.2f} h")
runs=4750*3; pre=pre_h(runs,LB_IN); dec=dec_h(runs*LB_OUT); stage(t,'S5 LongBench all 4,750 items x 3 configs (full, public query-aware, best learned)',pre+dec,f'{runs} runs; prefill {pre:.2f} h + decode {dec:.2f} h')
# ---------------- 70B optional add-on (2x H200) ----------------
OPT = []
CONC70 = 2; PER_PROC70 = 100.0  # ASSUMED ms/token/process on 2 GPUs: vLLM TP=2 bs1 29.9 ms (QUOTE) x ~2.9 (HF vs vLLM ratio on 8B, QUOTE) + harness ~ +15 => ~100
tps70 = CONC70*1000/PER_PROC70
opt_h = {}
opt_h['S0 shakeout 70B (2xH200), load/shard, smoke'] = 2.0
opt_h['S1 predictor traces/training on 70B'] = 1.0
opt_h['S3 GSM8K 500-question subset x 3 configs'] = 500*3*GSM_TOK/tps70/3600
PREFILL70 = PREFILL_TPS_8B*8/70/ (1.0)  # ASSUMED scale by params (8B->70B), 2 GPUs compensate for nothing extra (naive pipeline)
runs=4*25*2*3; ctx=[8192,32768]
pre70 = sum(4*25*3*L*pf_factor(L)/PREFILL70/3600 for L in ctx); dec70 = runs*RULER_OUT/tps70/3600
opt_h['S4 RULER-style 4 tasks x 25 ex x {8K,32K} x 3 configs'] = pre70+dec70
out = {}
for t,rows in tiers.items():
    hrs = sum(r['hours'] for r in rows); cont = {'minimal':.30,'recommended':.30,'full':.35}[t]
    stor_gb = {'minimal':60,'recommended':120,'full':250}[t]
    out[t] = dict(rows=rows, hours=hrs, contingency=cont, hours_with_cont=hrs*(1+cont),
                  secure=hrs*(1+cont)*SECURE, community=hrs*(1+cont)*COMM, base_secure=hrs*SECURE, base_comm=hrs*COMM,
                  storage_gb=stor_gb, storage_usd=stor_gb*STOR_NET)
oh = sum(opt_h.values()); out['opt70'] = dict(rows=opt_h, hours=oh, hours_with_cont=oh*1.4, usd=oh*1.4*2*H200, gpus=2, storage_gb=300, storage_usd=300*STOR_NET)
json.dump(out, open('size_model_output.json','w'), indent=1)
print('DEC_TPS',DEC_TPS,'PER_PROC_MS',PER_PROC_MS,'prefill factors',{n:round(pf_factor(n),2) for n in (4096,8192,16384,32768)})
for t,v in out.items():
    print('\n==',t)
    for r in (v['rows'] if t!='opt70' else [dict(stage=k,hours=x) for k,x in v['rows'].items()]): print(f"  {r['hours']:7.2f} h  {r['stage']}")
    print({k:(round(x,2) if isinstance(x,float) else x) for k,x in v.items() if k!='rows'})
